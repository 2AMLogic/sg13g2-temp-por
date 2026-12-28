"""The committed clock_gen benches stay in step with the netlist and generator."""

import importlib.util
import sys
import unittest
from pathlib import Path

SIM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SIM))


def _load(name: str, filename: str):
    # several benches have modules called run; load by path
    spec = importlib.util.spec_from_file_location(name, SIM / "clock-gen" / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run", "run.py")


class BenchTests(unittest.TestCase):
    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text,
                             f"{name} is stale: run.py generate")

    def test_netlist_is_the_schematic_export_with_the_core_clock_ports(self):
        text = run.NETLIST.read_text()
        self.assertTrue(text.startswith("** klt-netlist-inputs:"), text[:40])
        self.assertIn(".subckt clock_gen vdd vss chop p1 p2 p3", text)
        self.assertEqual(sum(line.startswith("X") for line in text.splitlines()), 123)

    def test_every_unit_starts_from_a_discharged_rail(self):
        for u in run.units():
            text = run.deck(u).lower()
            for card in (".ic ", ".nodeset", "nodeset "):
                self.assertNotIn(card, text, u.uid)
            self.assertIn(" uic\n", text)

    def test_measurement_names_do_not_shadow_signals(self):
        for u in run.units():
            for cmd in run.measurements(u):
                self.assertTrue(cmd.split()[2].startswith("m_"), cmd)

    def test_grid_is_tt_only_and_names_the_missing_ramp(self):
        waves = {u.wave for u in run.units() if u.variant == "clock"}
        self.assertEqual(waves, {"fast10us", "brownout"})
        self.assertNotIn("slow100ms", run.CLOCK_WAVES)

    def test_written_down_limits(self):
        self.assertEqual(run.DEAD_MAX_S, 5e-9)
        self.assertEqual(run.OVERLAP_MAX_S, 1e-9)
        self.assertEqual(run.CORE_TOL_V, 1e-3)
        self.assertEqual(run.CURRENT_BUDGET_A, 1e-6)

    def test_ideal_clock_reference_is_the_temp_core_one(self):
        lines = run.body(run.unit("stopped", "fast10us", "tt", 27, 1.2))
        self.assertIn("Bchop chop 0 V=v(vdd)*v(chop_raw)", lines)
        self.assertIn("Vp1 p1_raw 0 1", lines)    # stopped: p1 static high
        self.assertIn("Vchop chop_raw 0 0", lines)


if __name__ == "__main__":
    unittest.main()
