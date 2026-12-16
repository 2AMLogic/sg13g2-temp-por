"""Hermetic grader tests: synthetic waveforms that pass, and planted
negative controls that must fail (or stay unresolved).

Run from the repository root:

    python3 -m unittest discover -s sim/harness/tests

No simulator and no PDK are needed; every waveform here is built by
``testutil`` from known thresholds.
"""

from __future__ import annotations

import dataclasses
import math
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import testutil  # noqa: E402
from harness import graders as G  # noqa: E402
from testutil import brownout_waveform, ptat_curve, triangle_waveform, wrdata_text  # noqa: E402


def placeholder_limits(**overrides) -> G.Limits:
    """The limits file's values, with any field overridden by name.

    They are placeholders (``sim/limits.json``), not spec values; tests only
    rely on their relation to the synthetic waveforms' thresholds.
    """
    lim = G.load_limits(G.LIMITS_PATH)
    if overrides:
        lim = G.Limits(**{**lim.__dict__, **overrides})
    return lim


class WaveformTests(unittest.TestCase):
    def test_validates_shape(self):
        with self.assertRaisesRegex(G.WaveformError, "at least 2"):
            G.waveform([1.0], vdd=[1.0])
        with self.assertRaisesRegex(G.WaveformError, "not strictly increasing"):
            G.waveform([0.0, 2.0, 1.0], vdd=[0.0, 1.0, 2.0])
        with self.assertRaisesRegex(G.WaveformError, "non-finite"):
            G.waveform([0.0, 1.0], vdd=[0.0, math.nan])
        with self.assertRaisesRegex(G.WaveformError, "sample\\(s\\) for 2 time"):
            G.waveform([0.0, 1.0], vdd=[0.0, 1.0, 2.0])

    def test_missing_signal_names_it(self):
        w = G.waveform([0.0, 1.0], vdd=[0.0, 1.0])
        with self.assertRaisesRegex(G.WaveformError, "lacks the 'rst_n' signal"):
            w.signal("rst_n")

    def test_sample_gap_helpers(self):
        w = G.waveform([0.0, 1.0, 1.1, 1.2, 5.0], vdd=[0, 1, 1, 1, 1])
        self.assertAlmostEqual(w.max_sample_gap(), 3.8)
        self.assertAlmostEqual(w.max_sample_gap(t_from=0.5, t_to=2.0), 3.8)  # overlaps count
        self.assertAlmostEqual(w.max_sample_gap(t_from=1.05, t_to=1.15), 0.1)
        self.assertAlmostEqual(w.max_sample_gap(t_from=3.0), 3.8)  # the gap overlapping 3.0
        self.assertAlmostEqual(w.sample_gap_at(1.05), 0.1)
        self.assertAlmostEqual(w.sample_gap_at(0.0), 1.0)
        self.assertAlmostEqual(w.sample_gap_at(9.0), 3.8)
        # a point exactly on a sample belongs to the interval that ends there
        self.assertAlmostEqual(w.sample_gap_at(1.0), 1.0)
        self.assertAlmostEqual(w.sample_gap_at(1.1), 0.1)

    def test_load_wrdata_round_trip(self):
        text = wrdata_text(["v(vdd)", "v(rst_n)"], [[0.0, 0.0, 0.0], [1e-6, 1.2, 0.3]])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "w.txt"
            path.write_text(text)
            w = G.load_wrdata(path, ["vdd", "rst_n"])
        self.assertEqual(w.time, (0.0, 1e-6))
        self.assertEqual(w.signal("vdd"), (0.0, 1.2))
        self.assertEqual(w.signal("rst_n"), (0.0, 0.3))

    def test_load_wrdata_refuses_mismatched_shapes(self):
        cases = {
            "expected the scale plus 1 signal": wrdata_text(["v(vdd)", "v(rst_n)"], [[0.0, 1.0, 2.0]]),
            "line 3 has 3 value": "time v(a)\n0 1\n1 2 3\n",
            "non-numeric": "time v(a)\n0 1\n1 x\n",
            "no samples": "time v(a)\n",
            "empty waveform": "",
        }
        with tempfile.TemporaryDirectory() as tmp:
            for message, text in cases.items():
                with self.subTest(message=message):
                    path = Path(tmp) / "w.txt"
                    path.write_text(text)
                    with self.assertRaisesRegex(G.WaveformError, message):
                        G.load_wrdata(path, ["a"])
        with self.assertRaisesRegex(G.WaveformError, "cannot read waveform"):
            G.load_wrdata(Path(tmp) / "missing.txt", ["a"])

    def test_dc_sweep_scale_is_accepted(self):
        text = wrdata_text(["v(tset)", "v(ptat)"], [[-40.0, -40.0, 1.0], [125.0, 125.0, 1.7]],
                           scale_name="v-sweep")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "w.txt"
            path.write_text(text)
            w = G.load_wrdata(path, ["tset", "ptat"])
        self.assertEqual(w.signal("tset"), (-40.0, 125.0))


class PrimitiveTests(unittest.TestCase):
    def test_crossings_and_interp(self):
        t = [0.0, 1.0, 2.0, 3.0, 4.0]
        y = [0.0, 0.25, 1.0, 1.0, 0.0]
        self.assertEqual(G.crossings(t, y, 0.5, "rise"), [1.3333333333333333])
        self.assertEqual(G.crossings(t, y, 0.5, "fall"), [3.5])
        self.assertEqual(G.crossings(t, y, 0.5, "rise", t_from=2.0), [])
        self.assertAlmostEqual(G.interp_at(t, y, 1.5), 0.625)
        self.assertEqual(G.interp_at(t, y, -1.0), 0.0)
        self.assertEqual(G.interp_at(t, y, 9.0), 0.0)

    def test_schmitt_and_runts(self):
        t = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
        # a runt to 0.3 (below V_IH), then a full release to 1.0, then a dip to 0.5 (above V_IL), then a real assert
        y = [0.0, 0.3, 0.0, 1.0, 0.5, 1.0, 0.0]
        rises, falls = G.schmitt(t, y, 0.2, 0.8)
        self.assertEqual(rises, [2.8])  # interpolated between (2, 0) and (3, 1)
        self.assertEqual(falls, [5.8])
        self.assertEqual(G.runt_episodes(t, y, 0.1, 0.8), 1)
        self.assertEqual(G.runt_episodes(t, [0.0, 0.5, 1.0, 0.0], 0.1, 0.8), 0)

    def test_episodes_below(self):
        t = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
        y = [1.0, 0.5, 0.5, 1.0, 0.5, 0.5]
        eps = G.episodes_below(t, y, 0.9)
        self.assertEqual([round(e["t_start"], 6) for e in eps], [0.2, 3.2])
        self.assertEqual(eps[0]["t_end"], 2.8)
        self.assertIsNone(eps[1]["t_end"])
        self.assertAlmostEqual(eps[0]["duration"], 2.6)
        # the window only decides where to look; the bound is still interpolated
        self.assertAlmostEqual(G.episodes_below(t, y, 0.9, t_from=3.5)[0]["t_start"], 3.2)


class LimitsTests(unittest.TestCase):
    def test_repository_limits_load_and_are_placeholders(self):
        lim = G.load_limits()
        self.assertIsInstance(lim, G.Limits)
        text = G.LIMITS_PATH.read_text()
        self.assertIn("PLACEHOLDER", text)
        self.assertIn("NOT A RATIFIED SPECIFICATION", text)
        self.assertEqual(lim.rst_n_levels(1.2), (0.96, 0.24, 0.12))
        self.assertAlmostEqual(lim.valid_low_max_v(1.2), 0.12)
        self.assertAlmostEqual(lim.valid_low_max_v(1.0), 0.1)

    def test_validate_limits_accepts_the_file_and_rejects_bad_values(self):
        import json

        doc = json.loads(G.LIMITS_PATH.read_text())
        G.validate_limits(doc)
        bad = {
            "unknown section": {**doc, "threshold": {}},
            "unknown key\\(s\\) 'vpor_rise_typ'": {**doc, "thresholds": {**doc["thresholds"], "vpor_rise_typ": 1.0}},
            "missing section 'chatter'": {k: v for k, v in doc.items() if k != "chatter"},
            "is missing 'v_hys_min_v'": {**doc, "thresholds": {k: v for k, v in doc["thresholds"].items() if k != "v_hys_min_v"}},
            "vpor_rise_min_v must be below vpor_rise_max_v": {**doc, "thresholds": {**doc["thresholds"], "vpor_rise_min_v": 2.0}},
            "vpor_fall_max_v must be below vpor_rise_min_v": {**doc, "thresholds": {**doc["thresholds"], "vpor_fall_max_v": 0.97}},
            "must be finite": {**doc, "chatter": {**doc["chatter"], "max_sample_gap_s": 1e999}},
            "whole number": {**doc, "chatter": {**doc["chatter"], "max_false_chatter": 1.5}},
            "fraction in \\(0, 1\\)": {**doc, "levels": {**doc["levels"], "rst_n_vih_frac": 1.0}},
            "reject_max_s must be below dip_min_s": {**doc, "brownout": {**doc["brownout"], "reject_max_s": 3e-5}},
            "trim_c must lie within": {**doc, "temperature": {**doc["temperature"], "trim_c": 200.0}},
            "must be > 0": {**doc, "reset_floor": {**doc["reset_floor"], "vdd_min_v": 0.0}},
            "got bool True": {**doc, "levels": {**doc["levels"], "por_mid_frac": True}},
        }
        for message, broken in bad.items():
            with self.subTest(message=message):
                with self.assertRaisesRegex(G.LimitError, message):
                    G.validate_limits(broken)
        with self.assertRaisesRegex(G.LimitError, "must contain a JSON object"):
            G.validate_limits([1, 2, 3])

    def test_load_limits_refuses_duplicates_and_bad_json(self):
        text = G.LIMITS_PATH.read_text()
        dup = text.replace('"max_false_chatter": 0,', '"max_false_chatter": 0, "max_false_chatter": 1,')
        self.assertNotEqual(dup, text)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "limits.json"
            path.write_text(dup)
            with self.assertRaisesRegex(G.LimitError, "duplicate JSON object key 'max_false_chatter'"):
                G.load_limits(path)
            path.write_text("{not json")
            with self.assertRaisesRegex(G.LimitError, "not valid JSON"):
                G.load_limits(path)
        with self.assertRaisesRegex(G.LimitError, "cannot be read"):
            G.load_limits(Path(tmp) / "absent.json")

    def test_describe_and_worst(self):
        g = G.Grade("t", "FAIL", ["a"], {"x": 1.5e-3, "n": 3})
        self.assertEqual(G.describe(g), "t: FAIL (a) -- x=0.0015 n=3")
        self.assertEqual(G.worst(["PASS", "UNRESOLVED", "FAIL"]), "FAIL")
        self.assertEqual(G.worst(["PASS", "UNRESOLVED", "ERROR"]), "ERROR")
        self.assertEqual(G.worst(["PASS", "PASS"]), "PASS")
        self.assertFalse(g.passed)
        self.assertEqual(g.as_dict()["verdict"], "FAIL")


class ThresholdGraderTests(unittest.TestCase):
    def setUp(self):
        self.lim = placeholder_limits()

    def test_passing_triangle(self):
        g = G.grade_thresholds(triangle_waveform(), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        self.assertAlmostEqual(g.measurements["vpor_rise_v"], 1.0, places=3)
        self.assertAlmostEqual(g.measurements["vpor_fall_v"], 0.9, places=3)
        self.assertAlmostEqual(g.measurements["v_hys_v"], 0.1, places=3)
        self.assertEqual(g.measurements["n_rise"], 1)
        self.assertFalse(g.codes)

    def test_rise_out_of_window(self):
        g = G.grade_thresholds(triangle_waveform(vrise=1.08), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("vpor_rise_above_max", g.codes)
        g = G.grade_thresholds(triangle_waveform(vrise=0.9, vfall=0.8), self.lim)
        self.assertIn("vpor_rise_below_min", g.codes)
        self.assertIn("vpor_fall_below_min", g.codes)

    def test_insufficient_hysteresis(self):
        g = G.grade_thresholds(triangle_waveform(vfall=0.97), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("hysteresis_below_min", g.codes)
        self.assertIn("vpor_fall_above_max", g.codes)  # 0.97 is above the fall window

    def test_crossing_on_a_sample_uses_the_interval_that_produced_it(self):
        lim = dataclasses.replace(self.lim, thresholds_max_sample_gap_s=100e-6)
        mid = self.lim.por_mid_frac * 1.2
        # por_raw crosses its mid level exactly at the sample ending a 1 ms
        # interval; the next interval is 1 us, which must not stand in for it
        w = G.waveform([0.0, 1e-3, 1.001e-3, 2e-3], vdd=[0.0, 1.0, 1.2, 1.2],
                       por_raw=[0.0, mid, 1.2, 1.2])
        g = G.grade_thresholds(w, lim, expect_fall=False)
        self.assertEqual(g.verdict, "UNRESOLVED", g.codes)
        self.assertFalse([c for c in g.codes if "gap" not in c])
        fine = G.waveform([0.0, 1e-6, 2e-6, 3e-6], vdd=[0.0, 1.0, 1.2, 1.2],
                          por_raw=[0.0, mid, 1.2, 1.2])
        self.assertEqual(G.grade_thresholds(fine, lim, expect_fall=False).verdict, "PASS")

    def test_no_release_no_assert(self):
        w = triangle_waveform(vrise=5.0)  # never reaches the threshold
        g = G.grade_thresholds(w, self.lim)
        self.assertEqual(g.codes, ["no_release", "no_assert"])
        self.assertIsNone(g.measurements["vpor_rise_v"])
        self.assertIsNone(g.measurements["v_hys_v"])
        # an up-ramp that never comes back down: no assert to find, and the
        # caller that knows the stimulus says so
        t = testutil.time_grid(1e-3, 1e-6)
        vdd = testutil.triangle_vdd(t, 1.2, 1200.0, 2e-5)
        por, rst = testutil.por_response(t, vdd)
        vdd = [min(v, 1.2) for v in vdd]
        w = testutil.por_waveform(t, vdd, por, rst)
        g = G.grade_thresholds(w, self.lim, expect_fall=False)
        self.assertEqual(g.verdict, "PASS", g.codes)
        g = G.grade_thresholds(w, self.lim)
        self.assertEqual(g.codes, ["no_assert"])

    def test_comparator_chatter(self):
        w = triangle_waveform()
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        # a bounce of por_raw during the hold
        i = t.index(next(x for x in t if x >= 0.001005))  # inside the hold at 1.2 V
        for k in range(i, i + 3):
            por[k] = 0.0
        w = testutil.por_waveform(t, vdd, por, rst)
        g = G.grade_thresholds(w, self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("comparator_chatter", g.codes)
        self.assertGreaterEqual(g.measurements["n_rise"], 2)

    def test_coarse_sampling_near_a_crossing_is_unresolved(self):
        g = G.grade_thresholds(triangle_waveform(dt=1e-4), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("sample gap" in c for c in g.codes))

    def test_missing_signal_is_error(self):
        t = [0.0, 1.0]
        w = G.waveform(t, vdd=[0.0, 1.0], rst_n=[0.0, 1.0])
        g = G.grade_thresholds(w, self.lim)
        self.assertEqual(g.verdict, "ERROR")
        self.assertIn("por_raw", g.detail)


class ChatterGraderTests(unittest.TestCase):
    def setUp(self):
        self.lim = placeholder_limits()

    def test_clean_release_passes(self):
        g = G.grade_chatter(triangle_waveform(), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        self.assertEqual(g.measurements["false_chatter"], 0)
        self.assertEqual(g.measurements["n_release"], 1)
        self.assertEqual(g.measurements["n_assert"], 1)

    def test_false_assertion_during_hold(self):
        w = triangle_waveform(hold=4e-5)
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        i = t.index(next(x for x in t if x >= 0.0010))  # 1.2 V, RST_N released
        for k in range(i, i + 20):  # a 2 us drop to the low level at full supply
            rst[k] = testutil.vdd_level(vdd[k], 0.02, False)
        g = G.grade_chatter(testutil.por_waveform(t, vdd, por, rst), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("false_assertion", g.codes)
        self.assertIn("false_chatter_exceeds_limit", g.codes)
        self.assertEqual(g.measurements["false_chatter"], 1)

    def test_runt_release(self):
        w = triangle_waveform()
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        i = t.index(next(x for x in t if x >= 0.0002))  # 0.24 V, still asserted
        for k in range(i, i + 5):  # a 0.5 us runt to 0.3 V (between V_RUNT and V_IH)
            rst[k] = 0.3
        g = G.grade_chatter(testutil.por_waveform(t, vdd, por, rst), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("runt_release", g.codes)
        self.assertEqual(g.measurements["runt_releases"], 1)

    def test_early_release(self):
        w = triangle_waveform(vrise=0.5, vfall=0.45)
        g = G.grade_chatter(w, placeholder_limits(rst_n_vih_frac=0.4))
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("early_release", g.codes)

    def test_no_release(self):
        g = G.grade_chatter(triangle_waveform(vrise=5.0), self.lim)
        self.assertEqual(g.codes, ["no_release"])

    def test_coarse_waveform_is_unresolved_not_pass(self):
        g = G.grade_chatter(triangle_waveform(dt=5e-6), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("sample gap" in c for c in g.codes))

    def test_limit_allows_bounded_chatter(self):
        w = triangle_waveform(hold=4e-5)
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        i = t.index(next(x for x in t if x >= 0.0010))
        for k in range(i, i + 20):
            rst[k] = testutil.vdd_level(vdd[k], 0.02, False)
        g = G.grade_chatter(testutil.por_waveform(t, vdd, por, rst), placeholder_limits(max_false_chatter=1))
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("false_assertion", g.codes)
        self.assertNotIn("false_chatter_exceeds_limit", g.codes)


class ResetFloorGraderTests(unittest.TestCase):
    def setUp(self):
        self.lim = placeholder_limits()

    def test_ideal_low_is_valid_down_to_the_floor(self):
        g = G.grade_reset_floor(triangle_waveform(), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        self.assertEqual(g.measurements["n_violations"], 0)
        self.assertAlmostEqual(g.measurements["max_low_ratio"], 0.02, places=6)
        self.assertGreater(g.measurements["n_samples_covered"], 0)

    def test_asserted_at_nominal_supply_does_not_exercise_the_floor(self):
        t = testutil.time_grid(20e-6, 1e-7)
        rst = [0.024 if ti < 10e-6 else 1.2 for ti in t]
        g = G.grade_reset_floor(G.waveform(t, vdd=[1.2] * len(t), rst_n=rst), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED", g.codes)
        self.assertEqual(g.measurements["min_checked_vdd_v"], 1.2)
        self.assertFalse(g.measurements["floor_exercised"])

    def test_adjacent_settled_samples_bracket_the_floor(self):
        t = [0.0, 1e-6, 2e-6]
        vdd = [0.38, 0.42, 0.45]
        for rst_at_first_sample, expected in ((0.02, "PASS"), (0.09, "FAIL")):
            with self.subTest(expected=expected):
                g = G.grade_reset_floor(
                    G.waveform(t, vdd=vdd, rst_n=[rst_at_first_sample, 0.02, 0.02]),
                    self.lim,
                )
                self.assertEqual(g.verdict, expected, g.codes)
                self.assertTrue(g.measurements["floor_exercised"])
                self.assertEqual(g.measurements["min_checked_vdd_v"], 0.42)

    def test_weak_pull_down_fails(self):
        g = G.grade_reset_floor(triangle_waveform(vlo=0.25), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("invalid_low_above_floor", g.codes)
        self.assertGreater(g.measurements["n_violations"], 0)
        self.assertAlmostEqual(g.measurements["max_low_ratio"], 0.25, places=6)

    def test_below_the_floor_is_not_graded(self):
        # a 0.3 V offset low level is only invalid once VDD >= 0.4 V: min(0.1*VDD, 0.3) < 0.3 there
        w = triangle_waveform(vlo=0.0)
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        rst = [min(0.3, v) for v in vdd]
        g = G.grade_reset_floor(testutil.por_waveform(t, vdd, por, rst), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertEqual(g.measurements["n_violations"], g.measurements["n_samples_covered"])

    def test_no_asserted_sample_above_floor_is_unresolved(self):
        t = testutil.time_grid(1e-4, 1e-7)
        vdd = [1.2] * len(t)  # supply already up: RST_N released from the first sample
        w = testutil.por_waveform(t, vdd, [1.2] * len(t), [1.2] * len(t))
        g = G.grade_reset_floor(w, self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("no asserted sample" in c for c in g.codes))

    def test_coarse_asserted_span_is_unresolved(self):
        g = G.grade_reset_floor(triangle_waveform(dt=2e-4), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")

    def test_second_asserted_span_is_graded(self):
        g = G.grade_reset_floor(brownout_waveform(), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        w = brownout_waveform(vlo=0.3)
        g = G.grade_reset_floor(w, self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("invalid_low_above_floor", g.codes)


class BrownoutGraderTests(unittest.TestCase):
    def setUp(self):
        self.lim = placeholder_limits()

    def test_reject_short_dip_and_assert_long_dip(self):
        g = G.grade_brownout(brownout_waveform(), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        m = g.measurements
        self.assertEqual((m["n_dips"], m["n_qualifying"], m["n_rejectable"], m["n_asserted"]), (2, 1, 1, 1))
        first, second = m["dips"]
        self.assertTrue(first["rejectable"] and not first["asserted"])
        self.assertTrue(second["qualifying"] and second["asserted"])
        self.assertAlmostEqual(second["depth_v"], 0.6, places=6)
        self.assertGreater(second["dwell_below_assert_v_s"], 45e-6)
        self.assertLess(second["t_reassert_s"], self.lim.brownout_assert_max_s)
        self.assertGreaterEqual(second["pulse_s"], self.lim.brownout_pulse_min_s)

    def test_first_dip_from_a_released_start_is_graded(self):
        dt = 1e-7
        n = 1500
        t = [i * dt for i in range(n)]
        vdd = [1.2] * n
        for start, width in ((10e-6, 55e-6), (100e-6, 0.5e-6)):
            for i, ti in enumerate(t):
                if start <= ti < start + width:
                    vdd[i] = 0.6
        w = G.waveform(t, vdd=vdd, rst_n=list(vdd), por_raw=list(vdd))  # RST_N follows VDD
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "FAIL", g.codes)
        self.assertEqual(g.measurements["n_dips"], 2)
        self.assertEqual(g.measurements["n_qualifying"], 1)
        self.assertIn("dip1:missed_assertion", g.codes)

    def test_supply_collapse_is_not_evidence_of_a_valid_reset(self):
        base = brownout_waveform(dt=1e-7, dips=[(150e-6, 0.6, 0.5e-6), (200e-6, 0.15, 55e-6)])
        vdd = base.signal("vdd")
        rst = [vi if ti >= 140e-6 else ri
               for ti, vi, ri in zip(base.time, vdd, base.signal("rst_n"))]
        g = G.grade_brownout(G.waveform(base.time, vdd=vdd, rst_n=rst), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED", g.codes)
        self.assertIn("dip2:no_valid_low_samples", g.codes)
        self.assertEqual(g.measurements["n_asserted"], 0)
        self.assertEqual(g.measurements["dips"][1]["n_assert"], 1)

    def test_unfinished_supply_dip_is_unresolved_without_a_failure(self):
        t = testutil.time_grid(120e-6, 1e-7)
        for low, expected in ((1.05, "UNRESOLVED"), (0.6, "FAIL")):
            with self.subTest(low=low):
                vdd = [1.2 if ti < 40e-6 else low for ti in t]
                g = G.grade_brownout(G.waveform(t, vdd=vdd, rst_n=vdd), self.lim)
                self.assertEqual(g.verdict, expected, g.codes)
                self.assertIn("dip1:supply_recovery_not_observed", g.codes)
                row = g.measurements["dips"][0]
                self.assertIsNone(row["t_end_s"])
                self.assertIsNone(row["width_s"])
                self.assertFalse(row["rejectable"])
                if expected == "FAIL":
                    self.assertIn("dip1:missed_assertion", g.codes)

    def test_reset_level_is_checked_through_the_release_after_vdd_recovers(self):
        base = brownout_waveform()
        t, vdd, rst = base.time, base.signal("vdd"), list(base.signal("rst_n"))
        v_recover = self.lim.brownout_recover_frac * max(vdd)
        t_rec = next(ti for ti, v in zip(t, vdd) if ti > 200e-6 and v >= v_recover)
        v_ih, v_il, _ = self.lim.rst_n_levels(max(vdd))
        rises = G.schmitt(t, rst, v_il, v_ih)[0]
        t_rel = next(r for r in rises if r > t_rec)
        window = [i for i, ti in enumerate(t)
                  if t_rec + 0.5e-6 <= ti <= t_rec + 4.5e-6
                  and ti < t_rel - self.lim.reset_floor_settle_s]
        self.assertGreater(len(window), 50)  # the planted bump is real
        for i in window:
            rst[i] = 0.19  # above the valid-low ceiling, below the assert level
        bad = G.waveform(t, vdd=vdd, por_raw=base.signal("por_raw"), rst_n=rst)
        g = G.grade_brownout(bad, self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip2:invalid_low_in_dip", g.codes)

    def test_missed_assertion(self):
        w = brownout_waveform(glitch_s=200e-6)  # a deglitch longer than the long dip swallows it
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip2:missed_assertion", g.codes)

    def test_spurious_assertion_on_rejectable_dip(self):
        w = brownout_waveform(glitch_s=0.0, t_release=1e-6)  # no deglitch: the short dip asserts too
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip1:spurious_assertion", g.codes)
        self.assertTrue(g.measurements["dips"][0]["rejectable"])

    def test_short_regenerated_pulse(self):
        # the pulse runs from the assert to the re-release, so only a floor above
        # the dip's own length can bind: 80 us against a ~56 us regenerated pulse
        w = brownout_waveform(t_release=1e-7)
        g = G.grade_brownout(w, placeholder_limits(brownout_pulse_min_s=80e-6))
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip2:pulse_too_short", g.codes)
        self.assertLess(g.measurements["dips"][1]["pulse_s"], 60e-6)

    def test_no_recovery(self):
        w = brownout_waveform()
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        i = t.index(next(x for x in t if x >= 200.5e-6))  # inside the long dip
        for k in range(i, len(t)):
            rst[k] = testutil.vdd_level(vdd[k], 0.02, False)  # never releases again
        g = G.grade_brownout(testutil.por_waveform(t, vdd, por, rst), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip2:no_recovery", g.codes)
        self.assertIn("not_released_at_end", g.codes)

    def test_invalid_low_in_dip(self):
        w = brownout_waveform(vlo=0.3)
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip2:invalid_low_in_dip", g.codes)

    def test_reassert_chatter(self):
        w = brownout_waveform(t_release=1e-7)
        t, vdd, por, rst = list(w.time), list(w.signal("vdd")), list(w.signal("por_raw")), list(w.signal("rst_n"))
        i = t.index(next(x for x in t if x >= 262e-6))  # after the recovery release
        for k in range(i, i + 10):
            rst[k] = testutil.vdd_level(vdd[k], 0.02, False)
        g = G.grade_brownout(testutil.por_waveform(t, vdd, por, rst), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("dip2:reassert_chatter", g.codes)

    def test_no_dip_is_unresolved(self):
        t = testutil.time_grid(1e-3, 1e-7)
        vdd = [min(1.2, 1200.0 * ti) for ti in t]  # up-ramp and hold, never a dip
        por, rst = testutil.por_response(t, vdd)
        g = G.grade_brownout(testutil.por_waveform(t, vdd, por, rst), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("no supply dip" in c for c in g.codes))

    def test_no_released_baseline_is_unresolved(self):
        w = brownout_waveform(vrise=5.0)  # never releases
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("never releases" in c for c in g.codes))

    def test_coarse_dip_window_is_unresolved(self):
        g = G.grade_brownout(brownout_waveform(dt=2e-6), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("sample gap" in c for c in g.codes))

    def test_intermediate_dip_may_do_either(self):
        # 3 us wide: too long to have to be rejected, too short to have to assert
        # it may assert, but every assertion still owes a full reset pulse
        w = brownout_waveform(dips=[(150e-6, 0.6, 3e-6)], glitch_s=0.0, t_release=40e-6)
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        d = g.measurements["dips"][0]
        self.assertFalse(d["qualifying"] or d["rejectable"])
        self.assertTrue(d["asserted"])
        w = brownout_waveform(dips=[(150e-6, 0.6, 3e-6)], glitch_s=10e-6, t_release=7e-6)
        g = G.grade_brownout(w, self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        self.assertFalse(g.measurements["dips"][0]["asserted"])


class TemperatureGraderTests(unittest.TestCase):
    def setUp(self):
        self.lim = placeholder_limits()

    def test_small_curvature_passes(self):
        g = G.grade_temperature(ptat_curve(curv=1e-6), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        self.assertAlmostEqual(g.measurements["gain_v_per_k"], 4.3e-3, places=9)
        self.assertEqual(g.measurements["trim_t_c"], 25.0)
        self.assertLess(g.measurements["max_abs_error_c"], 3.0)

    def test_perfectly_linear_has_zero_error(self):
        g = G.grade_temperature(ptat_curve(curv=0.0), self.lim)
        self.assertEqual(g.verdict, "PASS")
        self.assertAlmostEqual(g.measurements["max_abs_error_c"], 0.0, places=9)

    def test_large_curvature_fails(self):
        g = G.grade_temperature(ptat_curve(curv=2e-6), self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("error_exceeds_limit", g.codes)
        self.assertGreater(g.measurements["max_abs_error_c"], 4.0)

    def test_error_is_measured_against_the_trim_not_the_nominal_gain(self):
        # a 10 % gain error at every temperature is removed entirely by a 1-point trim
        g = G.grade_temperature(ptat_curve(k=4.3e-3 * 1.1, curv=0.0), self.lim)
        self.assertEqual(g.verdict, "PASS", g.codes)
        self.assertAlmostEqual(g.measurements["max_abs_error_c"], 0.0, places=9)

    def test_range_not_covered_is_unresolved(self):
        g = G.grade_temperature(ptat_curve(t_min=-20.0), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("not the required" in c for c in g.codes))
        g = G.grade_temperature(ptat_curve(t_max=100.0), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")

    def test_sparse_coverage_is_unresolved(self):
        g = G.grade_temperature(ptat_curve(step=50.0), self.lim)
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("adjacent gap" in c for c in g.codes))
        g = G.grade_temperature(ptat_curve(), placeholder_limits(temp_max_gap_c=4.0))
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("adjacent gap" in c for c in g.codes))

    def test_no_sample_near_the_trim_point_is_unresolved(self):
        pts = [(tc, 4.3e-3 * (tc + 273.15)) for tc in (-40.0, -10.0, 20.0, 90.0, 125.0)]
        g = G.grade_temperature(pts, placeholder_limits(temp_trim_c=27.0, temp_max_gap_c=70.0))
        self.assertEqual(g.verdict, "UNRESOLVED")
        self.assertTrue(any("trim point" in c for c in g.codes))

    def test_nonpositive_gain_fails(self):
        g = G.grade_temperature([(-40.0, -1.0), (25.0, -2.0), (125.0, -3.0)], self.lim)
        self.assertEqual(g.verdict, "FAIL")
        self.assertIn("nonpositive_gain", g.codes)

    def test_malformed_curves_are_errors(self):
        for points, message in (
            ([(25.0, 1.0)], "at least 2"),
            ([(0.0, math.nan), (25.0, 1.0)], "non-finite"),
            ([(25.0, 1.0), (25.0, 1.1)], "repeats a temperature"),
            ([("x", 1.0), (25.0, 1.0)], "not (T, V) numbers"),
        ):
            with self.subTest(message=message):
                g = G.grade_temperature(points, self.lim)
                self.assertEqual(g.verdict, "ERROR")
                self.assertIn(message, g.detail)


class VerdictLadderTests(unittest.TestCase):
    def test_error_outranks_fail_outranks_unresolved_outranks_pass(self):
        self.assertEqual(G.worst(["PASS", "UNRESOLVED", "FAIL"]), "FAIL")
        self.assertEqual(G.worst(["UNRESOLVED", "FAIL", "ERROR"]), "ERROR")
        self.assertEqual(G.worst(["PASS", "UNRESOLVED"]), "UNRESOLVED")
        self.assertEqual(G._verdict([], []), "PASS")
        self.assertEqual(G._verdict([], ["coarse"]), "UNRESOLVED")
        self.assertEqual(G._verdict(["bad"], ["coarse"]), "FAIL")
        self.assertEqual(G.VERDICTS, ("PASS", "FAIL", "UNRESOLVED", "ERROR"))


if __name__ == "__main__":
    unittest.main()
