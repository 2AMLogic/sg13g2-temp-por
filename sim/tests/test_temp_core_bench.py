"""The committed temp-core benches stay in step with the netlist and generator."""

import contextlib
import gzip
import hashlib
import importlib.util
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SIM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SIM))


def _load(name: str, filename: str):
    # por-vref-startup also has modules called run/record, so load by path.
    spec = importlib.util.spec_from_file_location(name, SIM / "temp-core" / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


run = _load("temp_core_run", "run.py")
_saved = sys.modules.get("run")
sys.modules["run"] = run
record = _load("temp_core_record", "record.py")
breakdown = sys.modules["breakdown"]
if _saved is None:
    del sys.modules["run"]
else:
    sys.modules["run"] = _saved


def _place(out: Path, u, data, attempt: int = 0) -> None:
    """Write one unit's ngspice stdout under ``out``; None leaves it missing."""
    if data is not None:
        path = out / u.group / "artifacts" / u.uid / "stdout.bin"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        deck = run.deck(u, attempt)
        (path.parent / "unit.json").write_text(json.dumps({"result": {
            "id": u.uid, "status": "pass",
            "deck_sha256": hashlib.sha256(deck.encode()).hexdigest(),
            "stdout_sha256": hashlib.sha256(data).hexdigest()}}))
        _deck(out, u, deck)


def _deck(out: Path, u, text: str) -> None:
    path = out / u.group / "decks" / f"{u.uid}.spice"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def _stdout(to: float, value: float = 0.6) -> bytes:
    return f"m_ptat  =  {value} from=  1.0e-03 to=  {to:.10e}\n".encode()


class BenchTests(unittest.TestCase):
    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text,
                             f"{name} is stale: run.py generate")

    def test_grid_covers_every_point_and_waveform(self):
        full = {(u.wave, u.corner, u.temp, u.vdd) for u in run.units()
                if u.group in run.WAVES}
        self.assertEqual(len(full), 3 * 81)
        self.assertEqual(len({u.uid for u in run.units()}), len(run.units()))

    def test_no_deck_forces_the_bias(self):
        for u in run.units():
            text = run.deck(u).lower()
            for card in (".ic ", ".nodeset", "nodeset "):
                self.assertNotIn(card, text, u.uid)
            self.assertIn(" uic\n", text)

    def test_measurement_names_do_not_shadow_signals(self):
        for u in run.units():
            for cmd in run.measurements(u):
                if cmd.startswith("meas tran "):
                    self.assertTrue(cmd.split()[2].startswith("m_"), cmd)

    def test_no_deck_measures_a_crossing_time(self):
        for u in run.units():
            for cmd in run.measurements(u):
                self.assertNotIn(" WHEN ", cmd, u.uid)

    def test_insertions_edit_exactly_one_device(self):
        text = run.NETLIST.read_text()
        plain = run.dut_netlist("full", text)
        for variant, added, changed in (("off", 0, 0), ("off_vos", 1, 1),
                                        ("on_bvos", 1, 1), ("on_mm", 0, 1)):
            edited = run.dut_netlist(variant, text)
            self.assertEqual(len(edited) - len(plain), added, variant)
            self.assertEqual(len(set(plain) - set(edited)), changed, variant)

    def test_hand_error(self):
        self.assertAlmostEqual(run.hand_error(2e-3, -40), 2.37, delta=0.01)
        self.assertAlmostEqual(run.hand_error(2e-3, 125), -3.46, delta=0.01)
        self.assertEqual(run.hand_error(2e-3, 27), 0.0)

    def test_error_after_ideal_gain_trim(self):
        self.assertAlmostEqual(record.error_k(0.6, 0.6, 27), 0.0)
        self.assertAlmostEqual(record.error_k(0.6 * 398.15 / 300.15, 0.6, 125), 0.0)
        self.assertIsNone(record.error_k(None, 0.6, 125))

    def test_parse_strips_the_result_prefix(self):
        text = "m_ptat              =  6.0e-01 from= 1e-4 to= 2e-4\nt_active = 1.0e-5\n"
        self.assertEqual(record.parse(text), {"ptat": 0.6, "t_active": 1e-5})

    def test_parse_last_line_wins_for_a_plain_and_a_prefixed_name(self):
        text = "m_ptat = 6.0e-01 from= 1e-4 to= 2e-4\nptat = 5.0e-01 at= 1e-6\nm_ptat = 4.0e-01\n"
        self.assertEqual(record.parse(text), {"ptat": 0.4})
        self.assertEqual(record.parse("ptat = 5.0e-01\nm_ptat = 4.0e-01\n"), {"ptat": 0.4})

    def test_aborted_run_is_not_a_result(self):
        u = next(u for u in run.units() if u.wave == "fast10us")
        end = run.stop_time(u.wave, u.vdd)
        line = "m_ptat  =  {} from=  1.0e-03 to=  {:.10e}\n"
        self.assertTrue(record.completed(line.format(0.6, end), u))
        self.assertFalse(record.completed(line.format(0.0, end / 2), u))
        self.assertFalse(record.completed("", u))

    def test_settling_time(self):
        v = {f"cyc{k}": 0.6 for k in range(run.SETTLE_CYCLES)}
        v.update(ptat=0.6, cyc0=0.3, cyc1=0.5)
        self.assertAlmostEqual(record.settle_us(v), 30.0)
        v[f"cyc{run.SETTLE_CYCLES - 1}"] = 0.5
        self.assertIsNone(record.settle_us(v))

    def _retry(self, out: Path, units, submit, find_stdout) -> tuple[int, str]:
        """(exit code, last line) of run.retry with its inputs and reader replaced."""
        printed = io.StringIO()
        with mock.patch.dict(sys.modules, {"record": record}), \
             mock.patch.object(run, "units", return_value=units), \
             mock.patch.object(run, "submit", submit), \
             mock.patch.object(record, "find_stdout", find_stdout), \
             contextlib.redirect_stdout(printed):
            code = run.retry(out)
        return code, printed.getvalue().strip()

    def test_retry_reads_each_stdout_once_and_reruns_what_did_not_finish(self):
        units = [run.Unit(uid, "fast10us", "fc" if uid == "first-cut" else "full",
                          "fast10us", "tt", 27, 1.2)
                 for uid in ("missing", "empty", "complete", "truncated", "malformed", "error", "first-cut")]
        by = {u.uid: u for u in units}
        end = run.stop_time("fast10us", 1.2)
        first = {"missing": None, "empty": b"", "complete": _stdout(end),
                 "truncated": _stdout(end / 2, 0.0),
                 "malformed": b"m_ptat = 0.6 from=1e-3 to=invalid\n",
                 "error": b"Error: there aren't any circuits.\n", "first-cut": _stdout(end / 2)}
        unfinished = {"truncated", "malformed", "error"}
        submitted, reads = [], []
        real = record.find_stdout

        def submit(directory, pattern, backend, attempt, only):
            submitted.append((directory.name, backend, attempt, set(only)))
            for uid in only:
                _place(directory, by[uid], _stdout(end), attempt)
            return 0

        def counting(out_dir, u):
            reads.append((out_dir, u.uid))
            return real(out_dir, u)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for uid, data in first.items():
                if data == b"":
                    # No simulator entry and an empty stream supply no evidence of a run.
                    path = out / by[uid].group / "artifacts" / uid / "stdout.bin"
                    path.parent.mkdir(parents=True)
                    path.write_bytes(data)
                else:
                    _place(out, by[uid], data)
            code, printed = self._retry(out, units, submit, counting)
        self.assertEqual((code, printed), (0, "still without a schematic-model result: none"))
        self.assertEqual([uid for d, uid in reads if d == out], list(first))
        self.assertEqual(submitted, [("retry1", "local", 1, unfinished | {"first-cut"}),
                                     ("retry2", "local", 2, unfinished)])

    def test_retry_judges_one_read_of_a_stdout_that_changes(self):
        u = run.Unit("changing", "fast10us", "full", "fast10us", "tt", 27, 1.2)
        end = run.stop_time(u.wave, u.vdd)
        done, cut = _stdout(end), _stdout(end / 2, 0.0)
        for first, second, rerun in ((cut, done, True), (done, cut, False), (b"", cut, False)):
            with self.subTest(first=first, second=second, rerun=rerun):
                tmp = tempfile.TemporaryDirectory()
                self.addCleanup(tmp.cleanup)
                out = Path(tmp.name)
                if first:
                    _place(out, u, first)
                served, reads, submitted = [first, second], [], []

                def submit(directory, pattern, backend, attempt, only):
                    submitted.append(set(only))
                    return 0

                def changing(out_dir, unit):
                    reads.append(out_dir)
                    return served.pop(0) if out_dir == out and served else b""

                code, _ = self._retry(out, [u], submit, changing)
                self.assertEqual(code, 0)
                self.assertEqual([d for d in reads if d == out], [out])
                self.assertEqual(set().union(*submitted), {"changing"} if rerun else set())

    def test_first_cut_breakdown_experiments_match_their_decks(self):
        import breakdown
        base = breakdown.netlist("fc")
        self.assertEqual(hashlib.sha256(breakdown.NETLIST.read_bytes()).hexdigest(), breakdown.SHA256)
        lifted = breakdown.netlist("fc_cascode")
        # 16 mirror-domain devices, 18 stack gates and the lift source
        self.assertEqual(sum("vddm" in ln for ln in lifted), 16 + 18 + 1)
        self.assertIn(f"Vlift vddm vdd {breakdown.LIFT_V:g}", lifted)
        gain = breakdown.netlist("fc_gain")
        self.assertEqual(sum(ln.endswith(" vg_a vss sg13_lv_nmos w=2u l=0.3u ng=1 m=1") for ln in gain), 2)
        self.assertTrue(any(ln.startswith(f"Eboost vg 0 VALUE={{v(vg_a)+{breakdown.GAIN_BOOST:g}*(v(b)-v(a))}}")
                            for ln in gain))
        buffer = [ln for ln in breakdown.netlist("fc_buffer") if ln not in base]
        self.assertIn("Ebuf ptat 0 pt 0 1", buffer)
        switch = breakdown.netlist("fc_switch")
        dem = [ln for ln in base if re.match(r"XM[PN]D\d\d ", ln)]
        self.assertEqual(len(dem), 18)
        self.assertFalse(any(ln in switch for ln in dem))
        self.assertIn("XMND nbias nbias vss vss sg13_lv_nmos w=4u l=2u ng=1 m=1", switch)
        self.assertEqual(sum(ln.startswith("SSW") for ln in switch), 9)
        self.assertEqual(switch[-1], ".model ideal_sw SW(Ron=1 Roff=1e12 Vt=0.5 Vh=0)")
        for variant in breakdown.VARIANTS:
            self.assertEqual(breakdown.netlist(variant)[0], base[0])

    def test_first_cut_units_run_the_frozen_core_alone_and_the_rest_share_the_reference(self):
        first = next(u for u in run.units() if u.variant == "fc_cascode")
        self.assertIn("Xdut vdd 0 ptat ctat chop p1 p2 p3 ptat_ctat_core", run.deck(first))
        self.assertNotIn("Xref", run.deck(first))
        full = next(u for u in run.units() if u.uid == "full_fast10us_tt_27_120")
        deck = run.deck(full)
        self.assertIn("Xref vdd 0 vref nbias por_vref", deck)
        self.assertIn("Xdut vdd 0 ptat ctat chop p1 p2 p3 nbias ptat_ctat_core", deck)
        self.assertNotIn("selft", deck)
        self.assertEqual(run.deck(full, 1).count("selft=0"), 3)
        self.assertIn(".subckt por_vref vdd vss vref nbias", deck)
        self.assertEqual(run.units()[0].variant, "full")

    def test_si_suffix_and_aborted_message(self):
        self.assertAlmostEqual(record.si("1530u"), 1530e-6)
        self.assertAlmostEqual(record.si("0.5e-6"), 0.5e-6)
        mim, res = record.passive_area(breakdown.NETLIST.read_text())
        self.assertEqual(mim, 18352)
        self.assertEqual(res, 1660)
        text = "doAnalyses: TRAN:  Timestep too small; time = 0.00023, timestep = 6.25e-19: trouble with xdut.xq1\n"
        self.assertEqual(record.aborted(text), "timestep too small at 0.00023 s, trouble with xdut.xq1")
        self.assertEqual(record.aborted(""), "not run")
        self.assertEqual(record.aborted("Error: incomplete or empty netlist"), "Error: incomplete or empty netlist")

    def _unit(self, uid):
        return next(u for u in run.units() if u.uid == uid)

    def test_output_of_another_deck_is_neither_accepted_nor_retried(self):
        u = self._unit("full_fast10us_tt_27_120")
        data = _stdout(run.stop_time(u.wave, u.vdd))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out, u, data)
            self.assertEqual(record.collect(out)[0][u]["ptat"], 0.6)
            # A pre-port campaign: same unit id, a deck without the reference.
            old = run.deck(u).replace("Xref vdd 0 vref nbias por_vref\n", "")
            path = out / u.group / "artifacts" / u.uid / "unit.json"
            row = json.loads(path.read_text())
            row["result"]["deck_sha256"] = hashlib.sha256(old.encode()).hexdigest()
            path.write_text(json.dumps(row))
            values, streams = record.collect(out)
            self.assertNotIn("ptat", values[u])
            self.assertNotIn(u.uid, streams)
            self.assertIn("deck differs", values[u]["rejected"])
            # Even if the deck on disk was regenerated, the recorded hash is stale.
            self.assertEqual((out / u.group / "decks" / f"{u.uid}.spice").read_text(), run.deck(u))
            with mock.patch.dict(sys.modules, {"record": record}), \
                 mock.patch.object(run, "submit") as submit, \
                 self.assertRaisesRegex(SystemExit, "attempt 0: simulated deck differs"):
                run.retry(out)
            submit.assert_not_called()
            path.unlink()
            self.assertEqual(record.collect(out)[0][u]["rejected"],
                             "attempt 0: no deck hash recorded")

    def test_attempt_is_part_of_the_identity(self):
        u = self._unit("full_fast10us_tt_27_120")
        data = _stdout(run.stop_time(u.wave, u.vdd))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out / "retry2", u, data, attempt=1)
            self.assertNotIn("ptat", record.collect(out)[0][u])

    def test_retry_rejects_altered_complete_stdout_and_checks_new_attempt(self):
        u = self._unit("full_fast10us_tt_27_120")
        end = run.stop_time(u.wave, u.vdd)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out, u, _stdout(end, 0.50))
            stdout = out / u.group / "artifacts" / u.uid / "stdout.bin"
            stdout.write_bytes(_stdout(end, 0.55))
            values, streams = record.collect(out)
            self.assertIn("stdout differs", values[u]["rejected"])
            self.assertNotIn(u.uid, streams)

            def submit(directory, pattern, backend, attempt, only):
                _place(directory, u, _stdout(end, 0.60), attempt)
                return 0

            launch = mock.Mock(side_effect=submit)
            errors = io.StringIO()
            with contextlib.redirect_stderr(errors):
                code, printed = self._retry(out, [u], launch, record.find_stdout)
            self.assertIn("attempt 0: output not accepted (stdout differs", errors.getvalue())
            self.assertEqual([c.args[3] for c in launch.call_args_list], [1, 2])
            self.assertEqual((code, printed), (0, "still without a schematic-model result: none"))

    def test_diagnostic_result_stays_retryable_and_a_verified_schematic_result_wins(self):
        u = self._unit("full_fast10us_tt_m40_108")
        end = run.stop_time(u.wave, u.vdd)
        diagnostic = _stdout(end, 0.50) + b"m_ab = 0\nm_iq1 = 3e-7\n"
        schematic = _stdout(end, 0.51)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out / "retry1", u, diagnostic, 1)
            _place(out / "retry2", u, _stdout(end / 2), 2)
            values, streams = record.collect(out)
            self.assertEqual((values[u]["attempt"], values[u]["ptat"]), (1, 0.50))
            self.assertTrue(values[u]["diagnostic"])
            self.assertEqual(streams[u.uid], diagnostic.decode())
            report = record.markdown(out, values, "diagnostic", streams)
            self.assertIn("0 schematic-model results (S), 1 diagnostic results (D)", report)
            self.assertIn("| fast10us | 81 | 0 | 0 | 1 | 1 | none |", report)
            self.assertIn("| D/—/— (—) |", report)

            def submit(directory, pattern, backend, attempt, only):
                self.assertEqual(only, {u.uid})
                _place(directory, u, schematic, attempt)
                return 0

            launch = mock.Mock(side_effect=submit)
            self._retry(out, [u], launch, record.find_stdout)
            launch.assert_called_once_with(out / "retry3", "", "local", 3, {u.uid})
            values, streams = record.collect(out)
            self.assertEqual((values[u]["attempt"], values[u]["ptat"]), (3, 0.51))
            self.assertFalse(values[u]["diagnostic"])
            self.assertEqual(streams[u.uid], schematic.decode())
            earlier = values[u]["diagnostic_result"]
            self.assertEqual((earlier["attempt"], earlier["stdout"]), (1, diagnostic.decode()))
            self._retry(out, [u], launch, record.find_stdout)
            launch.assert_called_once()

    def test_unit_json_only_result_archives_verifiable_bytes(self):
        u = self._unit("full_fast10us_tt_27_120")
        data = _stdout(run.stop_time(u.wave, u.vdd)) + b"\xff\r\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            _place(out / "retry1", u, data, 1)
            baseline = record.first_cut_tt()
            with mock.patch.object(record, "HERE", Path(tmp)), \
                 mock.patch.object(record, "first_cut_tt", return_value=baseline):
                record.write_record(out, "from-unit-json")
            bundle = Path(tmp) / "records" / "from-unit-json"
            selected = json.loads(gzip.decompress((bundle / "selected.json.gz").read_bytes()))
            streams = json.loads(gzip.decompress((bundle / "stdout.json.gz").read_bytes()))
        self.assertEqual(set(selected), {u.uid})
        entry = selected[u.uid]
        self.assertEqual(entry["attempt"], 1)
        self.assertEqual(entry["deck"], run.deck(u, 1))
        self.assertEqual(entry["deck_sha256"], hashlib.sha256(entry["deck"].encode()).hexdigest())
        stdout = streams[u.uid].encode(errors="surrogateescape")
        self.assertEqual(stdout, data)
        self.assertEqual(entry["stdout_sha256"], hashlib.sha256(stdout).hexdigest())

    def test_corner_baselines_come_from_the_unmodified_first_cut(self):
        values = {u: {} for u in run.units()}
        for u in values:
            if u.variant == "fc":
                values[u] = {"ptat": 0.6 * (u.temp + 273.15) / 300.15}
        with tempfile.TemporaryDirectory() as tmp:
            text = record.markdown(Path(tmp), values, "x")
        for corner in ("ss", "ff"):
            for vdd in run.SUPPLIES:
                self.assertIn(f"| {corner} | {vdd} | 0.00 | 0.00 | 0.00 | rerun |", text)
        self.assertIn("| tt | 1.2 | -0.16 | 0.00 | 0.28 | recorded |", text)

    def test_every_unfinished_unit_is_listed_with_its_disposition(self):
        values = {u: {} for u in run.units()}
        u = self._unit("full_brownout_tt_m40_108")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "g").mkdir()
            (out / "g" / "report.json").write_text(json.dumps(
                {"units": [{"id": u.uid, "status": "interrupted", "diagnostics": []}]}))
            lines = record.unfinished(out, values, {})
        text = "\n".join(lines)
        for each in values:
            self.assertIn(f"`{each.uid}`", text)
        self.assertIn(f"**attempt status `interrupted`** (1): `{u.uid}`", text)

    def test_breakdown_shares_need_both_supplies_and_a_verified_boost(self):
        def table(points):
            values = {self._unit(f"{v}_fast10us_tt_125_{s}"): {"ptat": p, "ab": -5e-4}
                      for v, s, p in points}
            return "\n".join(record.breakdown_table(record.Grid(values), record.first_cut_tt()))

        text = table([("fc_buffer", 108, 0.80), ("fc_gain", 108, 0.80),
                      ("fc_gain", 120, 0.80)])
        self.assertIn("At a single supply", text)
        self.assertIn("Sum of isolated shares (0)", text)
        self.assertIn("No share is attributed to loop gain", text)

    def test_combined_rail_lift_is_excluded_from_the_individual_shares(self):
        values = {}
        for variant, lo, hi, alo, ahi in (("fc", 0.79, 0.80, -4.778e-5, 0.0),
                                          ("fc_cascode", 0.79, 0.795, -1.817e-5, 0.0)):
            for supply, ptat, ab in ((108, lo, alo), (120, hi, ahi)):
                values[self._unit(f"{variant}_fast10us_tt_125_{supply}")] = {"ptat": ptat, "ab": ab}
        text = "\n".join(record.breakdown_table(record.Grid(values), record.first_cut_tt()))
        self.assertIn("combined PMOS rail lift", text)
        self.assertIn("Sum of isolated shares (0): +0.00 K", text)
        self.assertIn("Unassigned to individual terms: -4.98 K", text)
        self.assertIn("combined rail lift accounts for -2.49 K", text)
        self.assertIn("leaving -2.49 K", text)
        self.assertIn("this contributes +0.26 K", text)
        self.assertIn("this contributes +0.10 K", text)

    def test_budget_conclusion_follows_the_measurement(self):
        say = record.budget_conclusion
        self.assertIn("no conclusion", say(None, None, 7.35e-6))
        self.assertIn("subtotal alone exceeds", say(None, 11e-6, 7.35e-6))
        low = say(None, 6.49e-6, 7.35e-6)
        self.assertNotIn("alone exceeds", low)
        self.assertIn("estimate exceeds", low)
        self.assertIn("25 C quoted point was measured", say(2e-6, None, 7.35e-6))
        self.assertIn("does not demonstrate", say(2e-6, None, 7.35e-6))
        diagnostic = say(None, 11e-6, 7.35e-6, diagnostic=True)
        self.assertIn("11.00 uA [D]", diagnostic)
        self.assertIn("schematic-model subtotal is still open", diagnostic)


if __name__ == "__main__":
    unittest.main()
