"""The committed por_vref benches stay in step with the netlist and generator."""

import sys
import unittest
from pathlib import Path

SIM = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(SIM), str(SIM / "por-vref-startup")]

import record  # noqa: E402
import run  # noqa: E402


class BenchTests(unittest.TestCase):
    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text,
                             f"{name} is stale: run.py generate")

    def test_parse_reads_meas_and_print_lines(self):
        text = ("vref_end            =  4.9e-01\nvref_peak           =  8.0e-01 at=  1.0e-06\n"
                "vdd_out_max = 9.2e-01\nError: measure t_active when(WHEN) : out of interval\n")
        self.assertEqual(record.parse(text),
                         {"vref_end": 0.49, "vref_peak": 0.8, "vdd_out_max": 0.92})

    def test_no_deck_forces_the_bias(self):
        decks = {uid: run.deck(v, k, c, t, s) for uid, v, k, c, t, s in run.units()}
        self.assertEqual(len(decks), 513)
        for name, text in decks.items():
            for card in (".ic", ".nodeset", "initial_conditions", "nodeset"):
                self.assertNotIn(card, text.lower().replace("@q.", ""), name)

    def test_nostartup_removes_exactly_the_startup_instances(self):
        text = run.NETLIST.read_text()
        full = run.variant_netlist("full", text).splitlines()
        cut = run.variant_netlist("nostartup", text).splitlines()
        self.assertEqual({ln.split()[0] for ln in set(full) - set(cut)}, set(run.STARTUP))

    def test_active_needs_current_and_tolerance(self):
        self.assertTrue(record.is_active({"ic1_end": 4e-7, "vref_end": 0.5}, 0.5))
        self.assertFalse(record.is_active({"ic1_end": 1e-12, "vref_end": 0.5}, 0.5))
        self.assertFalse(record.is_active({"ic1_end": 4e-7, "vref_end": 0.6}, 0.5))
        self.assertFalse(record.is_active({"ic1_end": None, "vref_end": None}, 0.5))

    def test_lowest_in_tolerance(self):
        self.assertEqual(record.lowest_in_tolerance(0.92), "0.925")
        self.assertEqual(record.lowest_in_tolerance(0.0), "<= 0.600")
        self.assertEqual(record.lowest_in_tolerance(1.32), "none")


if __name__ == "__main__":
    unittest.main()
