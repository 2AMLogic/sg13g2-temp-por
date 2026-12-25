"""The committed temp-core benches stay in step with the netlist and generator."""

import importlib.util
import sys
import unittest
from pathlib import Path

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
                if cmd.startswith("meas tran ") and " WHEN " not in cmd:
                    self.assertTrue(cmd.split()[2].startswith("m_"), cmd)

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


if __name__ == "__main__":
    unittest.main()
