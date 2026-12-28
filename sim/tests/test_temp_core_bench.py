"""The committed temp-core benches stay in step with the netlist and generator."""

import contextlib
import gzip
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
if _saved is None:
    del sys.modules["run"]
else:
    sys.modules["run"] = _saved


def _place(out: Path, u, data) -> None:
    """Write one unit's ngspice stdout under ``out``; None leaves it missing."""
    if data is not None:
        path = out / u.group / "artifacts" / u.uid / "stdout.bin"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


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
        units = [run.Unit(uid, "fast10us", "full", "fast10us", "tt", 27, 1.2)
                 for uid in ("missing", "empty", "complete", "truncated", "malformed", "error")]
        by = {u.uid: u for u in units}
        end = run.stop_time("fast10us", 1.2)
        first = {"missing": None, "empty": b"", "complete": _stdout(end),
                 "truncated": _stdout(end / 2, 0.0),
                 "malformed": b"\xff\xfe m_ptat = \xff garbage\x00\n",
                 "error": b"Error: there aren't any circuits.\n"}
        unfinished = {"truncated", "malformed", "error"}
        submitted, reads = [], []
        real = record.find_stdout

        def submit(directory, pattern, backend, attempt, only, campaign=None):
            submitted.append((directory.name, backend, attempt, set(only)))
            for uid in only:
                _place(directory, by[uid], _stdout(end))
            return 0

        def counting(out_dir, u):
            reads.append((out_dir, u.uid))
            return real(out_dir, u)

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for uid, data in first.items():
                _place(out, by[uid], data)
            code, printed = self._retry(out, units, submit, counting)
        self.assertEqual((code, printed), (0, "still not finished: none"))
        self.assertEqual([uid for d, uid in reads if d == out], list(first))
        self.assertEqual(submitted, [("retry1", "local", 1, unfinished)])

    def test_retry_judges_one_read_of_a_stdout_that_changes(self):
        u = run.Unit("changing", "fast10us", "full", "fast10us", "tt", 27, 1.2)
        end = run.stop_time(u.wave, u.vdd)
        done, cut = _stdout(end), _stdout(end / 2, 0.0)
        for first, second, rerun in ((cut, done, True), (done, cut, False), (b"", cut, False)):
            with self.subTest(first=first, second=second, rerun=rerun):
                tmp = tempfile.TemporaryDirectory()
                self.addCleanup(tmp.cleanup)
                out = Path(tmp.name)
                served, reads, submitted = [first, second], [], []

                def submit(directory, pattern, backend, attempt, only, campaign=None):
                    submitted.append(set(only))
                    return 0

                def changing(out_dir, unit):
                    reads.append(out_dir)
                    return served.pop(0) if out_dir == out and served else b""

                code, _ = self._retry(out, [u], submit, changing)
                self.assertEqual(code, 0)
                self.assertEqual([d for d in reads if d == out], [out])
                self.assertEqual(set().union(*submitted), {"changing"} if rerun else set())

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

    def test_campaign_request_pins_one_simulator_thread_without_changing_decks(self):
        with tempfile.TemporaryDirectory() as tmp:
            request = run.write_campaign(Path(tmp), run.SWEEP_GROUP, run.sweep_units())
            payload = json.loads(request.read_text())
            self.assertEqual(payload["options"], {"ngspice_init": ["set num_threads=1"]})
            self.assertEqual({e["id"] for e in payload["decks"]}, {u.uid for u in run.sweep_units()})
            for entry in payload["decks"]:
                text = (request.parent / entry["deck"]).read_text()
                self.assertNotIn("num_threads", text, entry["id"])
                self.assertEqual(text.splitlines()[0], f"* ptat_ctat_core {entry['id']}")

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
                       stream(u, ptat * (1.02 if retried else 1.0), 0.72))
            values, _ = record.collect(out, run.sweep_units())
            (ref, attempt), = record.needed_controls(values)
            self.assertEqual((ref.chop_s, ref.temp, attempt), (run.CHOP_S, -40, 2))
            unmatched = record.sweep_markdown(out, values, "t")
            # the control moves too: only the rest of the 2 % is frequency
            _place(out / "control2", ref,
                   stream(ref, 0.6 * 233.15 / 300.15 * 1.01, 0.721))
            matched = record.sweep_markdown(out, values, "t")

        row = next(ln for ln in unmatched.splitlines() if ln.startswith("| -40 |"))
        self.assertIn("| n/a†/0.00 |", row)
        self.assertIn("no shift is stated", unmatched)
        row = next(ln for ln in matched.splitlines() if ln.startswith("| -40 |"))
        self.assertIn("| 2.33†/0.00 |", row)
        self.assertIn("| -1.00†/0.00 |", row)
        self.assertIn(f"matched control, the 200 kHz unit rerun on `{run.SOLVERS[2]}`", matched)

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
            text = record.sweep_markdown(out, values, "t")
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


if __name__ == "__main__":
    unittest.main()
