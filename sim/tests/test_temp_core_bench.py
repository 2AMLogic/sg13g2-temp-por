"""The committed temp-core benches stay in step with the netlist and generator."""

import contextlib
import gzip
import hashlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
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

        def submit(directory, pattern, backend, attempt, only, campaign=None):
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

                def submit(directory, pattern, backend, attempt, only, campaign=None):
                    submitted.append(set(only))
                    _place(directory, u, cut, attempt)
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
        # In series: the amplifier still drives everything that stays on vg.
        boost = f"Eboost vg vg_a VALUE={{{breakdown.GAIN_BOOST:g}*(v(b)-v(a))}}"
        self.assertIn(boost, gain)
        self.assertIn("Eboost vg vg_a VALUE={0*(v(b)-v(a))}",
                      breakdown.netlist("fc_gain", boost=0))
        # Merging vg_a back into vg (a shorted source) is the unmodified cut.
        self.assertEqual([ln.replace(" vg_a ", " vg ") for ln in gain if ln != boost], base)
        self.assertEqual(sum(ln.endswith(" vg_a vss sg13_lv_nmos w=2u l=0.3u ng=1 m=1") for ln in gain), 2)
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

    def test_frozen_decks_build_without_the_live_core(self):
        with tempfile.TemporaryDirectory() as tmp, \
             mock.patch.object(run, "NETLIST", Path(tmp) / "missing.spice"):
            for variant in breakdown.VARIANTS:
                with self.subTest(variant=variant):
                    body = run.body(variant, "fast10us", 1.2)
                    self.assertIn("\n".join(breakdown.netlist(variant)), body)
            second = run.body("sc", "fast10us", 1.2)
            self.assertIn("\n".join(run.plain(run.SECOND_NETLIST.read_text())), second)
            self.assertIn("Xref vdd 0 vref nbias por_vref", second)

    def test_si_suffix_and_aborted_message(self):
        self.assertAlmostEqual(record.si("1530u"), 1530e-6)
        self.assertAlmostEqual(record.si("0.5e-6"), 0.5e-6)
        mim, res = record.passive_area(breakdown.NETLIST.read_text())
        self.assertEqual(mim, 18352)
        self.assertEqual(res, 1660)
        _, limiter_area = record.passive_area("XRLIM copy_d nbias_c vss rhigh w=0.5e-6 l=300u")
        self.assertAlmostEqual(limiter_area, 150)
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

            def submit(directory, pattern, backend, attempt, only, campaign=None):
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

            def submit(directory, pattern, backend, attempt, only, campaign=None):
                self.assertEqual(only, {u.uid})
                _place(directory, u, schematic, attempt)
                return 0

            launch = mock.Mock(side_effect=submit)
            self._retry(out, [u], launch, record.find_stdout)
            launch.assert_called_once_with(out / "retry3", "", "local", 3, {u.uid}, None)
            values, streams = record.collect(out)
            self.assertEqual((values[u]["attempt"], values[u]["ptat"]), (3, 0.51))
            self.assertFalse(values[u]["diagnostic"])
            self.assertEqual(streams[u.uid], schematic.decode())
            earlier = values[u]["diagnostic_result"]
            self.assertEqual((earlier["attempt"], earlier["stdout"]), (1, diagnostic.decode()))
            self._retry(out, [u], launch, record.find_stdout)
            launch.assert_called_once()

    @unittest.skipUnless(shutil.which("ngspice"), "needs ngspice")
    def test_zero_boost_leaves_the_loaded_amplifier_output_unchanged(self):
        # A 1 V drive through 100 k into the 100 k load that stays on vg.
        source = next(ln for ln in breakdown.netlist("fc_gain", boost=0)
                      if ln.startswith("Eboost"))
        deck = ("* zero boost under load\nVdrv d 0 1\nVa a 0 0\nVb b 0 0\n"
                f"Rout d vg_a 100k\nRload vg 0 100k\n{source}\n"
                ".control\nop\nprint v(vg)\n.endc\n.end\n")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "load.spice"
            path.write_text(deck)
            out = subprocess.run(["ngspice", "-b", str(path)], cwd=tmp, check=True,
                                 capture_output=True, text=True, timeout=60).stdout
        value = float(re.search(r"v\(vg\) = (\S+)", out).group(1))
        self.assertAlmostEqual(value, 0.5, places=6)

    def test_failed_submission_consumes_no_attempt_and_is_reported(self):
        u = self._unit("full_fast10us_tt_27_120")
        end = run.stop_time(u.wave, u.vdd)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out / "retry1", u, _stdout(end / 2), 1)
            refused = mock.Mock(return_value=1)
            for _ in range(2):
                with contextlib.redirect_stderr(io.StringIO()):
                    code, _printed = self._retry(out, [u], refused, record.find_stdout)
                self.assertEqual(code, 1)
            self.assertEqual([(c.args[0], c.args[3]) for c in refused.call_args_list],
                             [(out / "retry2", 2), (out / "retry2" / "resume1", 2)])

    def test_interrupted_attempt_resumes_without_overwriting_finished_units(self):
        done = self._unit("full_fast10us_tt_27_120")
        cut = self._unit("full_fast10us_tt_27_108")
        self.assertEqual(done.group, cut.group)
        last = len(run.SOLVERS) - 1
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for n in range(1, last):
                _place(out / f"retry{n}", cut,
                       _stdout(run.stop_time(cut.wave, cut.vdd) / 2), n)
            directory = out / f"retry{last}"
            _place(directory, done, _stdout(run.stop_time(done.wave, done.vdd)), last)
            # Interrupted: a partial stream and a row without a deck hash.
            _place(directory, cut, _stdout(run.stop_time(cut.wave, cut.vdd) / 3), last)
            (directory / cut.group / "artifacts" / cut.uid / "unit.json").write_text(
                json.dumps({"result": {"id": cut.uid, "status": "interrupted"}}))
            kept = {p: p.read_bytes() for p in directory.rglob("*") if p.is_file()}

            def submit(where, pattern, backend, attempt, only, campaign=None):
                _place(where, cut, _stdout(run.stop_time(cut.wave, cut.vdd), 0.7), attempt)
                return 0

            launch = mock.Mock(side_effect=submit)
            code, printed = self._retry(out, [done, cut], launch, record.find_stdout)
            self.assertEqual((code, printed), (0, "still without a schematic-model result: none"))
            launch.assert_called_once_with(
                directory / "resume1", "", "local", last, {cut.uid}, None)
            self.assertEqual({p: p.read_bytes() for p in kept}, kept)
            values, _streams = record.collect(out, [done, cut])
            self.assertEqual((values[cut]["attempt"], values[cut]["ptat"]), (last, 0.7))
            self.assertEqual(values[done]["ptat"], 0.6)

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

    def test_sweep_is_three_clocks_by_three_temperatures_on_one_point(self):
        units = run.sweep_units()
        self.assertEqual(len({u.uid for u in units}), 9)
        self.assertEqual({u.chop_s for u in units},
                         {2 * run.CHOP_S, run.CHOP_S, run.CHOP_S / 2})
        self.assertEqual({u.temp for u in units}, set(run.TEMPS))
        self.assertTrue(all((u.group, u.variant, u.wave, u.corner, u.vdd)
                            == (run.SWEEP_GROUP, "full", "fast10us", "tt", 1.2)
                            for u in units))
        # the nominal-clock unit carries the campaign's id; the others name their clock
        self.assertEqual({u.uid for u in units if u.chop_s == run.CHOP_S},
                         {"full_fast10us_tt_m40_120", "full_fast10us_tt_27_120",
                          "full_fast10us_tt_125_120"})
        self.assertEqual({u.uid.rsplit("_", 1)[1] for u in units if u.chop_s != run.CHOP_S},
                         {"100k", "400k"})

    def test_sweep_decks_scale_clocks_and_windows_but_not_edges(self):
        end = run.stop_time("fast10us", 1.2)
        for chop_s in run.SWEEP_CHOPS:
            u = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2, chop_s)
            text = run.deck(u)
            seq = 3 * chop_s
            self.assertIn(f"PULSE(0 1 0 {run.EDGE_S:g} {run.EDGE_S:g} "
                          f"{chop_s / 2 - run.EDGE_S:.9g} {chop_s:g})", text)
            for k, phase in enumerate(("p2", "p3"), start=1):
                self.assertIn(f"V{phase} {phase}_raw 0 PULSE(0 1 {k * chop_s:.9g} "
                              f"{run.EDGE_S:g} {run.EDGE_S:g} {chop_s:g} {seq:g})", text)
            cap = f"{chop_s / 10 * 1e9:.7g}n"
            self.assertIn(f"tran {cap} {end:.9g} 0 {cap} uic", text)
            # every window is a whole number of this clock's sequences
            for cmd in run.measurements(u):
                if cmd.startswith("meas tran "):
                    lo, hi = (float(x) for x in
                              re.search(r"from=(\S+) to=(\S+)", cmd).groups())
                    self.assertAlmostEqual((hi - lo) / seq, round((hi - lo) / seq),
                                           places=6, msg=cmd)
        self.assertIn("tran 500n 0.00201 0 500n uic",
                      run.deck(run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2)))

    def test_sweep_step_cap_follows_the_clock_on_every_solver_attempt(self):
        for chop_s in run.SWEEP_CHOPS:
            u = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2, chop_s)
            for attempt, (_, step, _) in enumerate(run.SOLVERS):
                cap = f"{chop_s / (100 if step == 'fine' else 10) * 1e9:.7g}n"
                self.assertIn(f"tran {cap} ", run.deck(u, attempt))

    def test_sweep_retry_and_record_keep_diagnostic_results_labelled(self):
        u = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2, run.SWEEP_CHOPS[0])
        data = _stdout(run.stop_time(u.wave, u.vdd))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out / "retry1", u, data, 1)
            launch = mock.Mock(return_value=0)
            with mock.patch.dict(sys.modules, {"record": record}), \
                 mock.patch.object(run, "submit", launch), \
                 contextlib.redirect_stdout(io.StringIO()):
                run.retry(out, run.sweep_units())
            self.assertEqual(launch.call_args_list[0].args[3:],
                             (2, {u.uid}, run.sweep_units()))
            values, streams = record.collect(out, run.sweep_units())
            text = record.sweep_markdown(out, values, "t")
            with mock.patch.object(record, "HERE", out), \
                 contextlib.redirect_stdout(io.StringIO()):
                record.write_sweep_record(out, "sweep")
            selected = json.loads(gzip.decompress(
                (out / "records" / "sweep" / "selected.json.gz").read_bytes()))
        self.assertIn("**1 of 1 results are diagnostic (D):**", text)
        self.assertIn("| D/—/— |", text)
        self.assertEqual(selected[u.uid]["deck"], run.deck(u, 1))

    def test_a_hashless_output_needs_a_passing_run_of_its_own_circuit(self):
        cold, warm = (run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", t, 1.2, run.SWEEP_CHOPS[0])
                      for t in (-40, 27))
        deck = run.deck(cold, 0)
        row = {"deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "status": "pass"}
        own, other = (f"Circuit: {run.deck(u, 0).splitlines()[0]}\n".encode() for u in (cold, warm))
        verify = record.verify_allowing_no_stdout_hash
        evidence, reason = verify(deck, own, [row])
        self.assertEqual((evidence["stdout_hash_reported"], reason), (False, None))
        self.assertEqual(verify(deck, other, [row])[1], record.WRONG_TITLE)
        self.assertEqual(verify(deck, own, [{**row, "status": "error"}])[1], record.UNSUCCESSFUL)
        self.assertEqual(verify(deck, own, [row, {**row, "status": "error"}])[1], record.UNSUCCESSFUL)
        self.assertEqual(verify(deck, own, [{**row, "stdout_sha256": "0" * 64}])[1],
                         "stdout differs from the reported hash")

    def test_a_hashless_transcript_of_another_revision_is_not_accepted(self):
        # The first cut's sweep transcripts carry the same unit ids as today's.
        archive = run.HERE / "records" / "2026-12-28-tt-chop-sweep-pinned" / "stdout.json.gz"
        old = json.loads(gzip.decompress(archive.read_bytes()))
        u = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2)
        deck = run.deck(u, 0)
        row = {"deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "status": "pass"}
        self.assertEqual(record.verify_allowing_no_stdout_hash(deck, old[u.uid].encode(), [row])[1],
                         record.WRONG_TITLE)
        # a transcript of this deck on another solver setting is no better
        other = f"Circuit: {run.deck(u, 2).splitlines()[0]}\n".encode()
        self.assertEqual(record.verify_allowing_no_stdout_hash(deck, other, [row])[1],
                         record.WRONG_TITLE)
        # nor can a deck without a digest be tied to any transcript
        plain = f"* ptat_ctat_core {u.uid}\n" + deck.partition("\n")[2]
        row["deck_sha256"] = hashlib.sha256(plain.encode()).hexdigest()
        self.assertEqual(record.verify_allowing_no_stdout_hash(plain, old[u.uid].encode(), [row])[1],
                         record.UNBOUND)

    def test_sweep_rejects_mixed_circuits_before_parsing_measurements(self):
        u = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2)
        deck = run.deck(u)
        row = {"deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "status": "pass"}
        stop = run.stop_time(u.wave, u.vdd)
        own = f"Circuit: {deck.splitlines()[0]}\n".encode() + _stdout(stop, 0.6)
        other = f"Circuit: {run.deck(u, 2).splitlines()[0]}\r\n".encode() + _stdout(stop, 0.8)
        for data in (own + other, other + own):
            self.assertEqual(record.verify_allowing_no_stdout_hash(deck, data, [row])[1],
                             record.WRONG_TITLE)
            hashed = {**row, "stdout_sha256": hashlib.sha256(data).hexdigest()}
            self.assertEqual(record.verify_output(deck, data, [hashed])[1], record.WRONG_TITLE)

    def test_sweep_retry_selects_as_the_recorder_does_one_unit_at_a_time(self):
        units = run.sweep_units()
        failed = {units[0].uid, units[2].uid}
        submitted = []

        def place(directory, u, attempt, ok):
            data = f"Circuit: {run.deck(u, attempt).splitlines()[0]}\n".encode()
            data += _stdout(run.stop_time(u.wave, u.vdd)) if ok else b""
            _place(directory, u, data, attempt)
            path = directory / u.group / "artifacts" / u.uid / "unit.json"
            found = json.loads(path.read_text())
            found["result"].update(status="pass" if ok else "error", stdout_sha256=None)
            path.write_text(json.dumps(found))

        def submit(directory, pattern, backend, attempt, only, campaign=None):
            submitted.append(set(only))
            for u in campaign:
                if u.uid in only:
                    place(directory, u, attempt, True)
            return 0

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for u in units:
                place(out, u, 0, u.uid not in failed)
            with mock.patch.dict(sys.modules, {"record": record}), \
                 mock.patch.object(run, "submit", submit), \
                 contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                run.retry(out, units, record.verify_allowing_no_stdout_hash, one_at_a_time=True)
        # attempt 1 is a diagnostic-model setting for one of them, so both go on to attempt 2
        self.assertEqual(submitted, [{units[0].uid}, {units[2].uid}] * 2)

    def test_campaign_request_pins_one_simulator_thread_without_changing_decks(self):
        with tempfile.TemporaryDirectory() as tmp:
            request = run.write_campaign(Path(tmp), run.SWEEP_GROUP, run.sweep_units())
            payload = json.loads(request.read_text())
            self.assertEqual(payload["options"], {"ngspice_init": ["set num_threads=1"]})
            self.assertEqual({e["id"] for e in payload["decks"]}, {u.uid for u in run.sweep_units()})
            for entry in payload["decks"]:
                text = (request.parent / entry["deck"]).read_text()
                self.assertNotIn("num_threads", text, entry["id"])
                first, rest = text.rstrip("\n").split("\n", 1)[0], text.partition("\n")[2]
                self.assertEqual(first, run.title(entry["id"], rest))

    def test_settling_time_scales_with_the_unit_clock(self):
        v = {f"cyc{k}": 0.6 for k in range(run.SETTLE_CYCLES)}
        v.update(ptat=0.6, cyc0=0.3, cyc1=0.5)
        self.assertAlmostEqual(record.settle_us(v), 30.0)
        self.assertAlmostEqual(record.settle_us(v, run.CHOP_S / 2), 15.0)

    def test_solver_message_is_the_first_line_that_says_why(self):
        self.assertEqual(record.solver_message("Note: x\n\ntran simulation(s) aborted\nError: y\n"),
                         "tran simulation(s) aborted")
        self.assertEqual(record.solver_message(
            "doAnalyses: TRAN:  Timestep too small; time = 5e-06\ntran simulation(s) aborted\n"),
            "doAnalyses: TRAN:  Timestep too small; time = 5e-06")
        self.assertEqual(record.solver_message(""), "no solver message in stderr")

    def test_baseline_comes_from_the_committed_nominal_record(self):
        base = record.baseline_values()
        self.assertEqual(sorted(base), [-40, 27, 125])
        self.assertAlmostEqual(base[27]["ptat"], 0.6032, places=4)
        self.assertAlmostEqual(base[-40]["ctat"], 0.8251, places=4)

    def test_committed_sweep_record_finishes_every_unit_it_lists(self):
        bundle = record.HERE / "records" / "2026-12-28-tt-chop-sweep-pinned"
        streams = json.loads(gzip.decompress((bundle / "stdout.json.gz").read_bytes()))
        md = bundle.with_suffix(".md").read_text()
        self.assertIn("Every unit finished.", md)
        self.assertNotIn("PARTIAL RECORD", md)
        self.assertIn("27 C PTAT, `0.6032 V` from this run, held at every frequency", md)
        sha = re.search(r"sha256 `([0-9a-f]{64})`", md).group(1)
        self.assertIn(f"sha256 `{sha}`",
                      (record.BASELINE.parent / f"{record.BASELINE.name}.md").read_text())
        for u in run.sweep_units():
            self.assertTrue(record.completed(streams[u.uid], u), u.uid)
        for t in run.TEMPS:
            row = next(ln for ln in md.splitlines() if ln.startswith(f"| {t} |"))
            self.assertNotIn("n/a", row)
        # -40 C half ran on another cshunt: its shifts use the matched control
        self.assertIn("control2/full_fast10us_tt_m40_120", streams)
        self.assertIn("| -0.10†/0.21 |", md)
        self.assertIn("| 0.02†/-0.03 |", md)

    def test_sweep_record_holds_the_nominal_trim_and_names_unfinished_units(self):
        half, nominal, twice = run.SWEEP_CHOPS
        scale = {half: 1.01, nominal: 1.0, twice: 0.99}   # half reads 1 % high

        def stream(u, ptat, ctat, to=None):
            to = to or run.stop_time(u.wave, u.vdd)
            return (f"m_ptat  =  {ptat:.10e} from=  1.0e-03 to=  {to:.10e}\n"
                    f"m_ctat  =  {ctat:.10e} from=  1.0e-03 to=  {to:.10e}\n").encode()

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for u in run.sweep_units():
                if (u.chop_s, u.temp) == (half, -40):
                    continue                                   # never ran
                ptat = 0.6 * (u.temp + 273.15) / 300.15 * scale[u.chop_s]
                ctat = (0.72 - 1.6e-3 * (u.temp - 27)) * scale[u.chop_s]
                if (u.chop_s, u.temp) == (twice, 125):       # ran, did not finish
                    _place(out, u, stream(u, 0.0, 0.0, run.stop_time(u.wave, u.vdd) / 2))
                    stderr = out / u.group / "artifacts" / u.uid / "stderr.bin"
                    stderr.parent.mkdir(parents=True, exist_ok=True)
                    stderr.write_bytes(b"doAnalyses: TRAN:  Timestep too small; time = 5.7e-06\n"
                                       b"tran simulation(s) aborted\n")
                else:
                    _place(out, u, stream(u, ptat, ctat))
            values, _ = record.collect(out, run.sweep_units())
            text = record.sweep_markdown(out, values, "test-sweep")

        # one nominal-clock trim: the 27 C error is a measured number off nominal
        self.assertIn("| 27 | 0.6060/0.6000/0.5940 | 3.00/0.00/-3.00 | 3.00/-3.00 "
                      "| 0.7272/0.7200/0.7128 | 7.20/-7.20 |", text)
        self.assertIn("| 125 | 0.8039/0.7959/n/a | 3.98/0.00/n/a | 3.98/n/a "
                      "| 0.5688/0.5632/n/a | 5.63/n/a |", text)
        # an unfinished unit is n/a in its row, named with its solver message
        self.assertIn("| -40 | n/a/0.4661/0.4614 | n/a/0.00/-2.33 | n/a/-2.33 "
                      "| n/a/0.8272/0.8189 | n/a/-8.27 |", text)
        self.assertIn("**PARTIAL RECORD: 7 of 9 units have results.**", text)
        self.assertIn("| `full_fast10us_tt_125_120_400k` | ran, did not finish "
                      "| `doAnalyses: TRAN:  Timestep too small; time = 5.7e-06` |", text)
        self.assertIn("| `full_fast10us_tt_m40_120_100k` | not run | - |", text)
        self.assertIn("Gain trim: the nominal-clock (200 kHz) 27 C PTAT, `0.6000 V` "
                      "from this run, held at every frequency", text)
        self.assertIn("so all three columns describe one run.", text)
        self.assertIn("| 100 kHz | 10 | 30 | 1000 | 120 | 1200 |", text)
        self.assertIn("| 400 kHz | 2.5 | 7.5 | 250 | 30 | 300 |", text)

    def test_shift_of_a_unit_on_another_solver_setting_uses_a_matched_control(self):
        half = run.SWEEP_CHOPS[0]

        def stream(u, ptat, ctat):
            end = run.stop_time(u.wave, u.vdd)
            return (f"m_ptat  =  {ptat:.10e} from=  1.0e-03 to=  {end:.10e}\n"
                    f"m_ctat  =  {ctat:.10e} from=  1.0e-03 to=  {end:.10e}\n").encode()

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for u in run.sweep_units():
                retried = (u.chop_s, u.temp) == (half, -40)
                ptat = 0.6 * (u.temp + 273.15) / 300.15
                _place(out / "retry2" if retried else out, u,
                       stream(u, ptat * (1.02 if retried else 1.0), 0.72),
                       2 if retried else 0)
            values, _ = record.collect(out, run.sweep_units())
            (ref, attempt), = record.needed_controls(values)
            self.assertEqual((ref.chop_s, ref.temp, attempt), (run.CHOP_S, -40, 2))
            unmatched = record.sweep_markdown(out, values, "t")
            # the control moves too: only the rest of the 2 % is frequency
            _place(out / "control2", ref,
                   stream(ref, 0.6 * 233.15 / 300.15 * 1.01, 0.721), 2)
            matched = record.sweep_markdown(out, values, "t")

            def sweep_record(record_id):
                with mock.patch.object(record, "HERE", out), \
                     mock.patch.dict(sys.modules, {"record": record}), \
                     contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(run.main(["sweep-record", str(out), record_id]), 0)
                bundle = out / "records" / record_id
                load = lambda name: json.loads(gzip.decompress((bundle / name).read_bytes()))
                return ((bundle.parent / f"{record_id}.md").read_text(),
                        load("stdout.json.gz"), load("selected.json.gz"))

            name = f"control2/{ref.uid}"
            written, streams, selected = sweep_record("matched")
            self.assertIn("| 2.33†/0.00 |", written)
            self.assertIn(name, streams)
            self.assertEqual(selected[name]["deck"], run.deck(ref, 2))
            self.assertNotIn("V` [D]", written)
            with mock.patch.object(record, "HERE", out), \
                 mock.patch.dict(sys.modules, {"record": record}), \
                 mock.patch.object(run, "submit") as launch:
                run.sweep_controls(out)
            launch.assert_not_called()

            # stdout that the simulator's hash does not cover is not a control
            path = out / "control2" / ref.group / "artifacts" / ref.uid / "stdout.bin"
            path.write_bytes(path.read_bytes() + b"edited\n")
            written, streams, selected = sweep_record("tampered")
            self.assertIn("no accepted result (stdout differs from the reported hash)", written)
            self.assertIn("| n/a†/0.00 |", written)
            self.assertNotIn(name, streams)
            self.assertNotIn(name, selected)
            # the rerun goes beside the refused one, not over it
            with mock.patch.object(record, "HERE", out), \
                 mock.patch.dict(sys.modules, {"record": record}), \
                 mock.patch.object(run, "submit") as launch:
                run.sweep_controls(out)
            self.assertEqual(launch.call_args.args[0], out / "control2" / "resume1")

            shutil.rmtree(out / "control2")
            written, streams, selected = sweep_record("missing")
            self.assertIn("has no accepted result, so no shift is stated", written)
            self.assertIn("| n/a†/0.00 |", written)
            self.assertNotIn(name, selected)

        row = next(ln for ln in unmatched.splitlines() if ln.startswith("| -40 |"))
        self.assertIn("| n/a†/0.00 |", row)
        self.assertIn("no shift is stated", unmatched)
        row = next(ln for ln in matched.splitlines() if ln.startswith("| -40 |"))
        self.assertIn("| 2.33†/0.00 |", row)
        self.assertIn("| -1.00†/0.00 |", row)
        self.assertIn(f"matched control, the 200 kHz unit rerun on `{run.SOLVERS[2]}`", matched)

    def test_matched_control_on_a_diagnostic_setting_keeps_its_label(self):
        half = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", -40, 1.2, run.SWEEP_CHOPS[0])
        ref = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", -40, 1.2)
        data = _stdout(run.stop_time(ref.wave, ref.vdd))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out / "retry1", half, data, 1)
            _place(out, ref, data)
            _place(out / "control1" / "resume1", ref, data, 1)
            values, _ = record.collect(out, run.sweep_units())
            text = record.sweep_markdown(out, values, "t")
        self.assertIn("V` [D]", text)

    def test_sweep_record_falls_back_to_the_baseline_trim_and_names_a_timeout(self):
        twice = run.SWEEP_CHOPS[2]
        u = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 125, 1.2, twice)
        end = run.stop_time(u.wave, u.vdd)
        lines = f"m_ptat  =  8.0e-01 from=  1.0e-03 to=  {end:.10e}\n" \
                f"m_ctat  =  5.6e-01 from=  1.0e-03 to=  {end:.10e}\n"
        nom = run.unit(run.SWEEP_GROUP, "full", "fast10us", "tt", 27, 1.2)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            _place(out, u, lines.encode())
            # the nominal-clock 27 C unit: killed at its time limit, stderr empty
            _place(out, nom, b"Reference value :  1.0e-04\n")
            (out / nom.group / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                {"id": nom.uid, "status": "timeout", "diagnostics": [{"severity": "error", "code": "timeout", "message": "ngspice did not complete within 2400s, killed -- partial streams preserved"}]}]}))
            values, _ = record.collect(out, run.sweep_units())
            current = record.sweep_markdown(out, values, "t")
            with mock.patch.object(run, "NETLIST", breakdown.NETLIST):
                text = record.sweep_markdown(out, values, "t")
        # another netlist than the baseline's: nothing is borrowed from it
        self.assertIn("a missing nominal value is not borrowed", current)
        self.assertIn("No nominal-clock comparison with an earlier run", current)
        self.assertNotIn("PTAT baseline (V)", current)
        self.assertIn("PTAT baseline (V)", text)
        self.assertNotIn("*/", current)
        self.assertIn("27 C PTAT, `n/a V` from this run", current)
        # no nominal unit has a result, so the record must not claim one run
        self.assertNotIn("describe one run", text)
        self.assertIn("is borrowed from `2026-12-25-tt-local` and is not from this run.", text)
        base = record.baseline_values()[27]["ptat"]
        self.assertIn(f"27 C PTAT, `{base:.4f} V` from `2026-12-25-tt-local`, whose record "
                      "states this netlist sha256 (the rerun's nominal-clock 27 C unit has "
                      "no result), held at every frequency", text)
        # the nominal column borrows the baseline's value, marked, so shifts exist
        b125 = record.baseline_values()[125]
        e_nom, e_twice = run.T0 * b125["ptat"] / base - 398.15, run.T0 * 0.8 / base - 398.15
        self.assertIn(f"| 125 | n/a/{b125['ptat']:.4f}*/0.8000 | n/a/{e_nom:.2f}*/{e_twice:.2f} "
                      f"| n/a/{e_twice - e_nom:.2f} | n/a/{b125['ctat']:.4f}*/0.5600 "
                      f"| n/a/{(0.56 - b125['ctat']) * 1e3:.2f} |", text)
        self.assertIn("`*` nominal-clock value from `2026-12-25-tt-local`, the rerun having none.", text)
        self.assertIn(f"| `{nom.uid}` | ran, did not finish | `ngspice did not complete "
                      "within 2400s, killed -- partial streams preserved` |", text)

    def test_isolated_headroom_control_moves_only_the_pt_cascode_drain(self):
        plain, edited = breakdown.netlist("fc"), breakdown.netlist("fc_hr")
        changed = [ln.split()[0] for ln in plain if ln not in edited]
        self.assertEqual(changed, ["XMC3"])
        self.assertEqual(sorted(ln.split()[0] for ln in edited if ln not in plain), ["Vhr", "XMC3"])

    def test_batch_output_without_a_stdout_hash_is_marked_and_a_differing_one_rejected(self):
        with mock.patch.dict(sys.modules, {"run": run, "record": record}):
            remaining = _load("temp_core_remaining", "remaining.py")
        deck = f"{run.title('deck', 'body')}\nbody"
        data = f"Circuit: {deck.splitlines()[0]}\nout".encode()
        row = {"deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "stdout_sha256": None,
               "status": "pass"}
        evidence, reason = remaining.verify(deck, data, [row])
        self.assertIsNone(reason)
        self.assertFalse(evidence["stdout_hash_reported"])
        self.assertIsNotNone(remaining.verify(deck, data, [{**row, "stdout_sha256": "0" * 64}])[1])
        self.assertIsNotNone(remaining.verify("other deck", data, [row])[1])

class LockupTests(unittest.TestCase):
    """The issue #136 campaign: its units, its decks and its DC reading."""

    @classmethod
    def setUpClass(cls):
        saved = {n: sys.modules.get(n) for n in ("run", "record")}
        sys.modules["run"], sys.modules["record"] = run, record
        try:
            _load("remaining", "remaining.py")
            cls.lockup = _load("temp_core_lockup", "lockup.py")
        finally:
            for name, module in saved.items():
                if module is None:
                    del sys.modules[name]
                else:
                    sys.modules[name] = module

    def test_all_81_slow_units_are_in_the_campaign(self):
        slow = [u for u in self.lockup.units() if u.wave == "slow100ms"]
        self.assertEqual(len({u.uid for u in slow}), 81)

    def test_slow_ramp_euler_retry_keeps_reference_self_heating(self):
        unit = run.unit("all", "full", "slow100ms", "ss", -40, 1.08)
        deck = run.deck(unit, 6)
        self.assertIn("method=gear maxord=1", deck)
        self.assertIn("cshunt=1e-13", deck)
        self.assertIn("tran 1u 0.092 0 1u uic", deck)
        self.assertNotIn("selft=0", deck)

    def test_dc_decks_differ_only_in_the_netlist(self):
        pre = self.lockup.dc_deck("pre", "tt", -40, 1.08)
        fix = self.lockup.dc_deck("fix", "tt", -40, 1.08)
        self.assertIn("XAMT Atail nbias_c ", pre)
        self.assertIn("XMPC nbias_c vg vdd vdd ", pre)
        self.assertIn("XAMT Atail nbias_c ", fix)
        self.assertIn("XMPC copy_d vg vdd vdd ", fix)
        self.assertIn("XRLIM copy_d nbias_c vss rhigh ", fix)
        self.assertNotIn("XMPC nbias_c vg ", fix)
        for net, deck in (("pre", pre), ("fix", fix)):
            title, _, body = deck.partition("\n")
            self.assertEqual(title, run.title(self.lockup.dc_id(net, "tt", -40, 1.08), body))
            self.assertIn("Vforce vg 0 0", deck)
            self.assertNotIn("PWL", deck)

    def test_crossings_reads_stability_from_the_direction(self):
        text = "".join(f"{n}\t{n / 10}\t{i}\t0.8\t0.9\t0.3\t0.3\n"
                       for n, i in enumerate((1.0, -1.0, 1.0, -1.0)))
        found = self.lockup.crossings(self.lockup.parse_dc(text))
        self.assertEqual([c["stable"] for c in found], [True, False, True])
        self.assertAlmostEqual(found[0]["ab"], -0.1)


if __name__ == "__main__":
    unittest.main()
