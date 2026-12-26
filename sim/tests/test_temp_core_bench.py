"""The committed temp-core benches stay in step with the netlist and generator."""

import contextlib
import importlib.util
import io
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

        def submit(directory, pattern, backend, attempt, only):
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


if __name__ == "__main__":
    unittest.main()
