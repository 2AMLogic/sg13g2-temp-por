#!/usr/bin/env python3
"""The clock_gen grid and the real-clock core comparison (issue #90)."""

import importlib.util
import unittest
from array import array
from pathlib import Path

SIM = Path(__file__).resolve().parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_grid_test", SIM / "clock-gen" / "run.py")
realclock = _load("realclock_test", SIM / "temp-core" / "realclock.py")


class GridTests(unittest.TestCase):
    def test_each_waveform_has_99_distinct_points(self):
        for wave in run.WAVES:
            units = run.grid_units(wave)
            self.assertEqual(len(units), 99)
            self.assertEqual(len({(u.corner, u.temp, u.vdd) for u in units}), 99)
        uids = [u.uid for u in run.KNOWN_UNITS]
        self.assertEqual(len(uids), len(set(uids)))

    def test_the_tt_bench_units_are_unchanged(self):
        u = run.Unit("fast10us", "max")
        self.assertEqual(u.uid, "fast10us_max")
        text = run.deck(u, f"{u.uid}.raw")
        self.assertIn(".temp 27", text)
        self.assertIn("Vdd vdd 0 PWL(0 0 1e-05 1.2)", text)
        self.assertEqual(u.stop, run.FAST_RAMP_S + run.SETTLE_S + run.HOLD_S)

    def test_a_grid_deck_carries_its_corner_temperature_and_supply(self):
        u = run.Unit("fast10us", "max", "full", "wcs", -40, 1.08, run.GRID_HOLD_S)
        text = run.deck(u, "x.raw")
        self.assertIn(".temp -40", text)
        self.assertIn("res_wcs", text)
        self.assertIn("Vdd vdd 0 PWL(0 0 9e-06 1.08)", text)
        back = run.unit_of({"wave": u.wave, "step": u.step, "corner": u.corner,
                            "temperature_c": u.temp, "vdd": u.vdd, "hold_s": u.hold_s})
        self.assertEqual(back, u)

    def test_brownout_dip_and_return_rate_do_not_scale_with_the_supply(self):
        u = run.Unit("brownout", "max", vdd=1.32)
        _, _, rise, back = u.dip
        self.assertEqual(u.supply[3][1], 0.30)
        self.assertAlmostEqual(back - rise, (1.32 - 0.30) / 0.12e6)

    def test_thresholds_scale_with_the_supply(self):
        y = {"chop": array("d", [0.0, 1.08]), "vdd": array("d", [1.08, 1.08])}
        n = run.normalised(y, 1.08)
        self.assertAlmostEqual(n["chop"][1], 1.2)
        self.assertEqual(list(n["vdd"]), [1.08, 1.08])
        self.assertIs(run.normalised(y, 1.2), y)


class RealClockTests(unittest.TestCase):
    def test_real_and_ideal_decks_differ_only_in_the_clocks(self):
        real, ideal = (realclock.deck(uid).splitlines()[1:] for uid in ("real", "nominal"))
        common = [ln for ln in real if ln.startswith((".options", "tran", "save", "Vdd", "Xdut", "Xref"))]
        self.assertEqual(len(common), 6)
        self.assertTrue(set(common) <= set(ideal))
        self.assertTrue(any(ln.startswith("Xclk ") for ln in real))
        self.assertFalse(any(ln.startswith("Xclk ") for ln in ideal))
        self.assertFalse(any(ln.startswith("XMLCP") for ln in real))   # no dummy gate load

    def test_mean_interpolates_the_window_ends(self):
        self.assertAlmostEqual(realclock.mean(array("d", [0, 1, 2]), array("d", [0, 1, 2]), 0.5, 1.5), 1.0)

    def test_tolerance_and_model_fallback(self):
        a, b = {"ptat_v": 0.5, "ctat_v": 0.6}, {"ptat_v": 0.5009, "ctat_v": 0.6}
        c = realclock.compare({"real_selft0": a, "matched_selft0": b})
        self.assertTrue(c["matched"]["within"])
        self.assertEqual(c["matched"]["model"], "selft0")
        self.assertIsNone(c["nominal"])
        c = realclock.compare({"real": a, "matched": {"ptat_v": 0.5, "ctat_v": 0.6011}})
        self.assertFalse(c["matched"]["within"])


if __name__ == "__main__":
    unittest.main()
