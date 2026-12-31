"""The clock_gen bench: its committed decks, a counting check that rejects a
missed or extra toggle, the startup and handover measurements, and the grade
klt sim's artifacts come back through."""

import contextlib
import importlib.util
import io
import json
import math
import sys
import tempfile
import unittest
from array import array
from bisect import bisect_right
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from unittest import mock

SIM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SIM))


def _load(name: str, filename: str):
    # other benches also have modules called run/record, so load by path
    spec = importlib.util.spec_from_file_location(name, SIM / "clock-gen" / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run", "run.py")
record = _load("clock_gen_record", "record.py")
stuck = _load("clock_gen_stuck", "stuck.py")

F_OSC = 397.9e3
PERIOD = 1 / F_OSC
CHOP = 2 * PERIOD
T0 = 0.3e-6                      # the synthetic ring starts
FIRST_RISE = T0 + PERIOD / 2     # its first chop rising crossing


def _square(t, period, first, duty=0.5, lo=0.0, hi=1.2):
    return array("d", (hi if ((x - first) % period) < duty * period else lo for x in t))


def conditions(step, wave="fast10us"):
    u = run.Unit(wave, step)
    return {**run.run_inputs(u, run.netlist_text(u)), "solver": run.SOLVER,
            "ngspice_version": "47", "pdk_version": "0.3.0"}


def synth(start, stop, dt=20e-9, f_osc=F_OSC, handover=20e-9, skew=0.0, edge=2e-9,
          bad_first=0, fine=None, fine_from=None, supply=None, pause=None):
    """(time, signals) of a generator from a discharged rail: the ring starts
    at `start` + 0.3 us, chop toggles at every oscillator fall after the
    first, and the phases advance `handover` after every chop rise, p1 first.

    Each handover starts the new phase's rise at the chop rise + `handover` +
    `skew` and the old phase's fall at the chop rise + `handover`; both edges
    take `edge`, so the new phase crosses VDD/2 `skew` after the old one
    (negative: overlap, positive: dead time). The first `bad_first` chop
    rises have no handover. With `fine`, the samples from `fine_from` on are
    `fine` apart instead of `dt`. A `pause` holds the clocks and phases between
    its two timestamps, then resumes them where they left off."""
    n_coarse = int(round(((stop if fine is None else fine_from) - start) / dt))
    times = [start + k * dt for k in range(n_coarse + 1)]
    if fine is not None:
        times += [times[-1] + k * fine for k in range(1, int(round((stop - times[-1]) / fine)) + 1)]
    t = array("d", times)
    if pause:
        begin, end = pause
        times = [x - min(max(x - begin, 0.0), end - begin) for x in times]
    osc = array("d", (1.2 if x >= T0 and (x - T0) % PERIOD < PERIOD / 2 else 0.0 for x in times))

    def chop_at(x):
        if x < FIRST_RISE:
            return 0.0
        return 1.2 if int((x - FIRST_RISE) / PERIOD) % 2 == 0 else 0.0
    chop = array("d", (chop_at(x) for x in times))
    events = {j: [] for j in range(3)}
    k = bad_first
    while FIRST_RISE + k * CHOP + handover + max(skew, 0.0) + edge <= stop:
        h = FIRST_RISE + k * CHOP + handover
        events[k % 3].append((h + skew, 1.2))
        if k > bad_first:
            events[(k - 1) % 3].append((h, 0.0))
        k += 1
    phases = []
    for j in range(3):
        ev = sorted(events[j])
        sig = array("d", bytes(8 * len(t)))
        e, value, ramp_start, level_from, level_to = 0, 0.0, -1.0, 0.0, 0.0
        for i, x in enumerate(times):
            while e < len(ev) and ev[e][0] <= x:
                ramp_start, level_from, level_to = ev[e][0], value, ev[e][1]
                e += 1
            if ramp_start >= 0:
                frac = min(1.0, max(0.0, (x - ramp_start) / edge))
                value = level_from + (level_to - level_from) * frac
            sig[i] = value
        phases.append(sig)
    return t, {"osc": osc, "chop": chop, "p1": phases[0], "p2": phases[1],
               "p3": phases[2],
               "vdd": array("d", (1.2 if supply is None else run.supply_at(supply, x) for x in t))}


class CountTests(unittest.TestCase):
    def setUp(self):
        self.window = (0.11e-3, 1.11e-3)
        self.t, self.good = synth(0.0, 1.11e-3)

    def test_correct_generator_passes(self):
        v = run.count(self.t, self.good, self.window, 20e-9)
        self.assertTrue(v["pass"], v["problems"])
        self.assertGreaterEqual(v["periods"], 197)
        seq = v["phase_sequence"]
        self.assertEqual(set(seq), {0, 1, 2})
        self.assertTrue(all(b == (a + 1) % 3 for a, b in zip(seq, seq[1:])))
        self.assertAlmostEqual(v["chop_period_s"], 2 / F_OSC, delta=40e-9)
        self.assertAlmostEqual(v["f_osc_hz"], F_OSC, delta=1e3)
        self.assertAlmostEqual(v["f_chop_hz"], F_OSC / 2, delta=0.5e3)
        self.assertLess(v["handover_max_s"], 100e-9)

    def test_correct_generator_passes_at_a_coarser_sample_interval(self):
        t, y = synth(0.0, 1.11e-3, dt=200e-9)
        self.assertTrue(run.count(t, y, self.window, 200e-9)["pass"])

    def _signals(self, **replace):
        y = dict(self.good)
        y.update(replace)
        return y

    def test_missed_chop_toggle_is_rejected(self):
        # chop stays low through one handover: one period of four oscillator cycles
        chop = array("d", self.good["chop"])
        t0 = 0.11e-3 + 3 * 5e-6
        k0 = next(i for i, x in enumerate(self.t) if x >= t0)
        k1 = next(i for i, x in enumerate(self.t) if x >= t0 + 5.02e-6)
        for i in range(k0, k1):
            chop[i] = 0.0
        v = run.count(self.t, self._signals(chop=chop), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("oscillator rises" in p for p in v["problems"]), v["problems"])

    def test_extra_chop_toggle_is_rejected(self):
        chop = array("d", self.good["chop"])
        t0 = 0.11e-3 + 3 * 5e-6 + 1e-6
        k0 = next(i for i, x in enumerate(self.t) if x >= t0)
        for i in range(k0, k0 + 25):            # a 0.5 us pulse inside a low half
            chop[i] = 1.2
        v = run.count(self.t, self._signals(chop=chop), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("oscillator rises" in p for p in v["problems"]), v["problems"])

    def test_missed_phase_advance_is_rejected(self):
        # at one chop rise nothing changes; the next rise goes p1 -> p3
        p2 = array("d", self.good["p2"])
        t0 = 0.11e-3 + 3 * 5e-6              # a p1 -> p2 handover
        k0 = next(i for i, x in enumerate(self.t) if x >= t0 - 1e-6)
        k1 = next(i for i, x in enumerate(self.t) if x >= t0 + 5.02e-6)
        for i in range(k0, k1):
            p2[i] = 0.0
        v = run.count(self.t, self._signals(p2=p2), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("phase edges" in p for p in v["problems"]), v["problems"])
        self.assertTrue(any("phase order" in p for p in v["problems"]), v["problems"])

    def test_extra_phase_edge_is_rejected(self):
        p3 = array("d", self.good["p3"])
        t0 = 0.11e-3 + 3 * 5e-6 + 2e-6          # a 0.1 us glitch in the middle of a period
        k0 = next(i for i, x in enumerate(self.t) if x >= t0)
        for i in range(k0, k0 + 5):
            p3[i] = 1.2
        v = run.count(self.t, self._signals(p3=p3), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("beside no chop rise" in p for p in v["problems"]), v["problems"])

    def test_wrong_phase_order_is_rejected(self):
        v = run.count(self.t, self._signals(p2=self.good["p3"], p3=self.good["p2"]), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("phase order 0 -> 2" in p for p in v["problems"]), v["problems"])

    def test_two_phases_high_and_none_high_are_rejected(self):
        t, y = synth(0.0, 1.11e-3)
        k_rise = next(i for i in range(1, len(t)) if t[i] >= self.window[0] + 20e-6 and y["chop"][i - 1] < 0.6 <= y["chop"][i])
        k_next = next(i for i in range(k_rise + 1, len(t)) if y["chop"][i - 1] < 0.6 <= y["chop"][i])
        k_mid = k_rise + (k_next - k_rise) // 4   # inside the high half
        high = next(k for k in ("p1", "p2", "p3") if y[k][k_mid] > 0.6)
        other = next(k for k in ("p1", "p2", "p3") if k != high)
        y[other] = array("d", (1.2 if k_rise <= i < k_next else v for i, v in enumerate(y[other])))
        v = run.count(t, y, self.window, 20e-9)
        self.assertFalse(v["pass"])
        state = str(tuple(int(y[k][k_mid] > 0.6) for k in ("p1", "p2", "p3")))
        self.assertTrue(any(f"phases p1,p2,p3 = {state}" in p for p in v["problems"]), v["problems"])
        self.assertTrue(any("phase edges" in p for p in v["problems"]), v["problems"])
        y = dict(self.good)
        k_rise = next(i for i in range(1, len(t)) if t[i] >= self.window[0] + 20e-6 and self.good["chop"][i - 1] < 0.6 <= self.good["chop"][i])
        k_next = next(i for i in range(k_rise + 1, len(t)) if self.good["chop"][i - 1] < 0.6 <= self.good["chop"][i])
        k_mid = k_rise + (k_next - k_rise) // 4
        high = next(k for k in ("p1", "p2", "p3") if self.good[k][k_mid] > 0.6)
        y[high] = array("d", (0.0 if k_rise <= i < k_next else v for i, v in enumerate(self.good[high])))
        v = run.count(t, y, self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("phases p1,p2,p3 = (0, 0, 0)" in p for p in v["problems"]), v["problems"])

    def test_handover_late_in_the_period_is_rejected(self):
        t, y = synth(0.0, 1.11e-3, handover=2e-6)
        v = run.count(t, y, self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("beside no chop rise" in p for p in v["problems"]), v["problems"])

    def test_truncated_waveform_is_rejected(self):
        t, y = synth(0.0, 0.6e-3)
        v = run.count(t, y, self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("not the window" in p for p in v["problems"]), v["problems"])

    def test_missing_stretch_is_rejected_even_when_cycles_on_each_side_match(self):
        start = 0.14e-3
        stop = start + 360 / F_OSC
        keep = [i for i, t in enumerate(self.t) if t < start or t > stop]
        t = array("d", (self.t[i] for i in keep))
        y = {name: array("d", (sig[i] for i in keep)) for name, sig in self.good.items()}
        v = run.count(t, y, self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertIn("sample gap", v["problems"][0])
        self.assertGreater(v["max_gap_s"], 900e-6)

    def test_missing_samples_around_either_window_endpoint_are_rejected(self):
        times, signals = synth(0.0, self.window[1] + 1e-6)
        for boundary in self.window:
            with self.subTest(boundary=boundary):
                keep = [i for i, t in enumerate(times) if abs(t - boundary) > 100e-9]
                t = array("d", (times[i] for i in keep))
                y = {name: array("d", (sig[i] for i in keep)) for name, sig in signals.items()}
                v = run.count(t, y, self.window, 20e-9)
                self.assertFalse(v["pass"])
                self.assertIn("sample gap", v["problems"][0])

    def test_oscillator_upper_crossings_without_low_transitions_are_rejected(self):
        osc = array("d", (0.7 if v else 0.6 for v in self.good["osc"]))
        v = run.count(self.t, self._signals(osc=osc), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("0 oscillator rises" in p for p in v["problems"]))

    def test_phase_stays_high_in_the_hysteresis_band(self):
        p1 = array("d", self.good["p1"])
        k = next(i for i, t in enumerate(self.t) if t >= self.window[0] + 48e-6
                 and p1[i] > 0.65 and self.good["chop"][i] > 0.65)
        for i in range(k, k + 20):
            if p1[i] > 0.65:
                p1[i] = 0.60
        v = run.count(self.t, self._signals(p1=p1), self.window, 20e-9)
        self.assertTrue(v["pass"], v["problems"])

    def test_off_rail_window_is_rejected(self):
        vdd = array("d", [1.15] * len(self.t))
        v = run.count(self.t, self._signals(vdd=vdd), self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertTrue(any("VDD is" in p for p in v["problems"]), v["problems"])

    def test_stopped_clock_is_rejected(self):
        t, y = synth(0.0, 1.11e-3)
        for k in ("osc", "chop", "p1", "p2", "p3"):
            y[k] = array("d", [0.0] * len(t))
        v = run.count(t, y, self.window, 20e-9)
        self.assertFalse(v["pass"])
        self.assertIn("0 chop rising crossing(s) in the window", v["problems"])

    def test_oscillator_can_go_idle_in_the_last_partial_chop_period(self):
        lo = self.window[0]
        chop_rises = run.transitions(self.t, self.good["chop"])[1]
        last_rise = next(rise for rise in chop_rises if rise > lo + 20e-6)
        hi = last_rise + 4.5e-6
        osc = array("d", (v if time < last_rise else 0.0
                          for time, v in zip(self.t, self.good["osc"])))
        signals = self._signals(osc=osc)
        for verdict in (run.count(self.t, signals, (lo, hi), 20e-9),
                        run.startup(self.t, signals, lo, hi)):
            self.assertFalse(verdict["pass"], verdict)
            self.assertEqual(len(verdict["problems"]), 1, verdict["problems"])
            self.assertIn("osc idle", verdict["problems"][0])


class StartupTests(unittest.TestCase):
    def test_startup_ends_at_the_first_chop_rise_followed_only_by_good_periods(self):
        t, y = synth(0.0, 60e-6, bad_first=2)
        s = run.startup(t, y, 0.0, 60e-6)
        self.assertTrue(s["pass"], s)
        # the two handover-free periods, then the first handover (one edge only)
        self.assertEqual(s["bad_periods"], 3)
        self.assertAlmostEqual(s["t_valid_s"], FIRST_RISE + 3 * CHOP, delta=20e-9)
        self.assertAlmostEqual(s["startup_s"], FIRST_RISE + 3 * CHOP, delta=20e-9)
        self.assertEqual(s["sequence"][:3], [0, 1, 2])

    def test_startup_from_a_later_instant_counts_only_what_follows(self):
        t, y = synth(0.0, 60e-6, bad_first=2)
        later = FIRST_RISE + 3 * CHOP + 0.1e-6
        s = run.startup(t, y, later, 60e-6)
        self.assertEqual(s["bad_periods"], 0)
        self.assertAlmostEqual(s["startup_s"], FIRST_RISE + 4 * CHOP - later, delta=20e-9)

    def test_clocks_that_never_count_have_no_startup(self):
        t, y = synth(0.0, 60e-6, bad_first=1000)
        s = run.startup(t, y, 0.0, 60e-6)
        self.assertFalse(s["pass"])
        self.assertIsNone(s["t_valid_s"])
        self.assertIn("no run of 3 counting chop periods", s["problems"][0])

    def test_phase_order_wrong_at_every_step_has_no_startup(self):
        t, y = synth(0.0, 60e-6)
        s = run.startup(t, {**y, "p2": y["p3"], "p3": y["p2"]}, 0.0, 60e-6)
        self.assertFalse(s["pass"], s)
        self.assertIsNone(s["t_valid_s"])
        self.assertIsNone(s["startup_s"])
        self.assertTrue(s["problems"])

    def test_startup_needs_a_full_phase_cycle_up_to_the_end(self):
        t, y = synth(0.0, 60e-6)
        t_from = FIRST_RISE + 3 * CHOP - 0.1e-6
        for periods in (2, 3):
            with self.subTest(periods=periods):
                s = run.startup(t, y, t_from, FIRST_RISE + (3 + periods) * CHOP + 0.1e-6)
                self.assertEqual(s["periods"], periods)
                self.assertEqual(s["pass"], periods == 3, s)

    def test_wrong_early_phase_order_delays_startup_to_the_valid_sequence(self):
        t, y = synth(0.0, 120e-6)
        swap = next(i for i, x in enumerate(t) if x >= FIRST_RISE + 16 * CHOP - 1e-6)
        wrong = dict(y)
        wrong["p2"] = y["p3"][:swap] + y["p2"][swap:]
        wrong["p3"] = y["p2"][:swap] + y["p3"][swap:]
        s = run.startup(t, wrong, 0.0, 120e-6)
        self.assertTrue(s["pass"], s)
        self.assertGreater(s["t_valid_s"], FIRST_RISE + 14 * CHOP)
        self.assertTrue(all(b == (a + 1) % 3 for a, b in zip(s["sequence"], s["sequence"][1:])))
        self.assertLess(run.startup(t, y, 0.0, 120e-6)["t_valid_s"], 10e-6)

    def test_stray_phase_edge_delays_startup(self):
        t, y = synth(0.0, 70e-6)
        glitch = FIRST_RISE + 8 * CHOP + 2e-6      # mid-period: beside no chop rise
        p3 = array("d", (1.2 - v if glitch <= x < glitch + 0.1e-6 else v for x, v in zip(t, y["p3"])))
        s = run.startup(t, {**y, "p3": p3}, 0.0, 70e-6)
        self.assertAlmostEqual(s["t_valid_s"], FIRST_RISE + 9 * CHOP, delta=20e-9)

    def glitched(self, stop, glitch):
        t, y = synth(0.0, stop)
        p3 = array("d", (1.2 - v if glitch <= x < glitch + 0.1e-6 else v for x, v in zip(t, y["p3"])))
        return t, {**y, "p3": p3}

    def test_stray_edge_after_the_last_full_period_invalidates_startup(self):
        stop = FIRST_RISE + 12 * CHOP + 0.75 * CHOP
        glitch = FIRST_RISE + 12 * CHOP + 2e-6      # in the final partial period
        t, y = self.glitched(stop, glitch)
        s = run.startup(t, y, 0.0, stop)
        self.assertFalse(s["pass"])
        self.assertIsNone(s["t_valid_s"])

    def test_count_reports_stray_edges_outside_the_full_periods(self):
        glitch = FIRST_RISE + 2e-6
        t, y = self.glitched(70e-6, glitch)
        # the window opens inside the first period, so no graded period holds the edges
        c = run.count(t, y, (glitch - 1e-6, 70e-6), 50e-9)
        stray = [p for p in c["problems"] if p.startswith("phase edge p3 ")]
        self.assertEqual(len(stray), 2, c["problems"])


class HandoverTests(unittest.TestCase):
    window = (0.0, 15e-6)

    def test_overlap_and_dead_time_are_read_at_vdd_over_two(self):
        t, y = synth(0.0, 21e-6, dt=0.1e-9, skew=-1e-9)
        h = run.handovers(t, y, (0.0, 21e-6), 0.2e-9, since=FIRST_RISE + CHOP / 2)
        self.assertEqual(h["n_resolved"], h["n"])
        self.assertGreaterEqual(h["n"], 2)
        self.assertEqual(h["n_no_predecessor"], 0)
        self.assertAlmostEqual(h["worst_overlap_s"], 1e-9, delta=1e-12)
        self.assertEqual(h["worst_dead_s"], 0.0)
        self.assertEqual(h["problems"], [])
        t, y = synth(0.0, 15e-6, dt=0.1e-9, skew=3e-9)
        h = run.handovers(t, y, self.window, 0.2e-9, since=FIRST_RISE + CHOP / 2)
        self.assertEqual(h["worst_overlap_s"], 0.0)
        self.assertAlmostEqual(h["worst_dead_s"], 3e-9, delta=1e-12)

    def test_overlap_that_outlasts_the_interval_is_measured_and_reported(self):
        t, y = synth(0.0, 15e-6, dt=1e-9)
        rise = FIRST_RISE + 2 * CHOP
        stuck = next(n for n in run.PHASES if run._level_at(t, y[n], rise + 0.9e-6) < 0.6)
        y[stuck] = array("d", (0.62 if rise + 0.7e-6 <= x < rise + 1.05e-6 else v
                               for x, v in zip(t, y[stuck])))
        h = run.handovers(t, y, self.window, 2e-9, since=FIRST_RISE + CHOP / 2)
        self.assertAlmostEqual(h["worst_overlap_s"], 0.3e-6, delta=5e-9)
        self.assertEqual([m["what"] for m in run.timing_misses(h)], ["overlap"])
        self.assertTrue(any("at the end of its interval" in p for p in h["problems"]), h["problems"])

    def test_dead_time_that_outlasts_the_interval_is_measured(self):
        t, y = synth(0.0, 15e-6, dt=1e-9)
        rise = FIRST_RISE + 2 * CHOP
        gone = {n: array("d", (0.0 if rise + 0.7e-6 <= x < rise + 1.05e-6 else v
                               for x, v in zip(t, y[n]))) for n in run.PHASES}
        h = run.handovers(t, {**y, **gone}, self.window, 2e-9, since=FIRST_RISE + CHOP / 2)
        self.assertAlmostEqual(h["worst_dead_s"], 0.3e-6, delta=5e-9)
        self.assertTrue(any("0 phases above" in p and "end of its interval" in p for p in h["problems"]))

    def test_a_window_with_no_handover_is_a_problem(self):
        t, y = synth(0.0, 15e-6, dt=0.1e-9)
        h = run.handovers(t, y, self.window, 0.2e-9, since=14.9e-6)
        self.assertEqual(h["n"], 0)
        self.assertEqual(len(h["problems"]), 1)
        self.assertIn("no handover measured", h["problems"][0])

    def test_a_chop_rise_without_a_predecessor_phase_is_a_problem(self):
        t, y = synth(0.0, 15e-6, dt=0.1e-9)
        for name in run.PHASES:
            y[name] = array("d", (0.58 if v > 0.6 else v for v in y[name]))
        h = run.handovers(t, y, self.window, 0.2e-9)
        self.assertEqual(h["n"], 0)
        self.assertGreaterEqual(h["n_no_predecessor"], 2)
        self.assertEqual(sum("no phase above" in p for p in h["problems"]), h["n_no_predecessor"])

    def test_handovers_coarser_than_the_tick_are_not_resolved(self):
        t, y = synth(0.0, 15e-6, dt=20e-9, skew=-1e-9)
        h = run.handovers(t, y, self.window, 0.2e-9, since=FIRST_RISE + CHOP / 2)
        self.assertEqual(h["n_resolved"], 0)
        self.assertIsNone(h["worst_overlap_s"])
        self.assertEqual(sum("more than the 0.2 ns tick" in p for p in h["problems"]), h["n"])
        self.assertEqual(len(h["missing_transitions"]), 3)

    def test_a_fine_stretch_resolves_only_the_handovers_inside_it(self):
        t, y = synth(0.0, 15e-6, skew=-1e-9, fine=0.1e-9, fine_from=10e-6)
        h = run.handovers(t, y, self.window, 0.2e-9, since=10e-6)
        self.assertEqual(h["n_resolved"], h["n"])
        self.assertLess(h["n"], 3)
        self.assertAlmostEqual(h["worst_overlap_s"], 1e-9, delta=1e-12)
        coarse = run.handovers(t, y, self.window, 0.2e-9)
        self.assertEqual(coarse["n_resolved"], h["n"])

    def test_limit_misses_are_named(self):
        self.assertEqual(run.timing_misses({"worst_overlap_s": 0.5e-9, "worst_dead_s": 2e-9,
                                            "overlap_rise_s": 1.0, "worst_rise_s": 2.0}), [])
        m = run.timing_misses({"worst_overlap_s": 1.5e-9, "worst_dead_s": 6e-9,
                               "overlap_rise_s": 1.0, "worst_rise_s": 2.0})
        self.assertEqual([x["what"] for x in m], ["overlap", "dead_time"])
        self.assertEqual(m[0]["limit_s"], 1e-9)
        self.assertEqual(m[1]["value_s"], 6e-9)

    def test_convergence_applies_the_declared_tolerances(self):
        base = {**conditions("max"), "pass": True, "f_osc_hz": 380e3, "iclk_a": 1.1e-6,
                "timing": {"steady": {"worst_overlap_s": 0.8e-9, "worst_dead_s": 1.0e-9,
                                     "missing_transitions": []}}}
        near = {**base, **conditions("half"), "f_osc_hz": 378e3, "iclk_a": 1.09e-6,
                "timing": {"steady": {"worst_overlap_s": 0.9e-9, "worst_dead_s": 1.1e-9,
                                     "missing_transitions": []}}}
        c = run.convergence(base, near, ["steady"])
        self.assertTrue(c["within"])
        self.assertAlmostEqual(c["f_rel"], -2e3 / 380e3)
        far = {**near, "f_osc_hz": 374e3}
        self.assertFalse(run.convergence(base, far, ["steady"])["within"])
        self.assertIsNone(run.convergence(base, {**near, "pass": False}, ["steady"])["within"])


class DeckTests(unittest.TestCase):
    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text, f"{name} is stale: run.py generate")

    def test_decks_start_from_the_discharged_rail_and_force_nothing(self):
        for u in run.ALL_UNITS:
            text = run.deck(u).lower()
            for card in (".ic ", ".nodeset", "nodeset "):
                self.assertNotIn(card, text, u.uid)
            self.assertIn(" uic\n", text)
            self.assertEqual(text.count("pwl("), 1, u.uid)       # the supply and nothing else

    def test_clock_inputs_are_the_tick_train_and_nothing_else(self):
        for u in run.ALL_UNITS:
            body = run.deck(u).lower().split(".control")[0]
            pulses = [ln for ln in body.splitlines() if "pulse(" in ln]
            resistors = [ln for ln in body.splitlines() if ln.startswith("rtick")]
            self.assertEqual(len(pulses), len(u.windows), u.uid)
            self.assertEqual(len(resistors), len(u.windows), u.uid)
            for pulse, resistor, (_, hi) in zip(pulses, resistors, u.windows.values()):
                tick = u.tick_s
                self.assertTrue(pulse.startswith("vtick"), pulse)
                net = pulse.split()[1]
                pulses_n = int(pulse.rstrip(")").split()[-1])
                self.assertIn(f" {hi - run.TIMING_S:.9g} {tick:g} {tick:g} 0 {2 * tick:g} {pulses_n})", pulse)
                # the train ends with its window: nothing after it is forced fine
                self.assertAlmostEqual(hi - run.TIMING_S + pulses_n * 2 * tick, hi, places=12)
                self.assertEqual(resistor, f"rtick{net[4:]} {net} 0 1k")
            for ln in body.splitlines():
                if "tick" in ln and not ln.startswith(("vtick", "rtick")):
                    self.fail(f"tick net used elsewhere: {ln}")

    def test_predip_sampling_train_leaves_the_dip_alone(self):
        for step in run.STEPS:
            u = run.Unit("brownout", step)
            card = next(ln for ln in run.tick_lines(u) if ln.startswith("Vtickpredip"))
            _, _, delay, _, _, _, period, count = card.split("PULSE(")[1].rstrip(")").split()
            self.assertAlmostEqual(float(delay), u.dip[0] - run.TIMING_S, places=12)
            self.assertAlmostEqual(float(delay) + float(period) * int(count), u.dip[0], places=12)
            self.assertLess(u.dip[0], u.windows["recovered"][1] - run.TIMING_S)

    def test_windows_are_at_full_rail_and_one_millisecond(self):
        for u in run.UNITS:
            lo, hi = u.window
            self.assertAlmostEqual(hi - lo, 1e-3)
            self.assertGreaterEqual(lo, u.ramp)
        for got, want in zip((u.stop for u in run.UNITS),
                             [1.11e-3] * 2 + [101.1e-3] * 2 + [1.5176e-3] * 2):
            self.assertAlmostEqual(got, want, places=12)
        brown = run.Unit("brownout", "max")
        self.assertEqual(brown.windows, {"predip": (110e-6, 310e-6), "recovered": (517.6e-6, 1.5176e-3)})
        self.assertEqual(brown.dip, (310e-6, 310.1e-6, 410.1e-6, 417.6e-6))

    def test_brownout_supply_is_the_temp_core_dip(self):
        # sim/temp-core/run.py timing("brownout", 1.2): ramp, 300 us, 100 ns fall to
        # 0.30 V, 100 us, back at 0.12 V/us
        self.assertEqual(run.Unit("brownout", "half").supply,
                         [(0.0, 0.0), (10e-6, 1.2), (310e-6, 1.2), (310.1e-6, 0.3),
                          (410.1e-6, 0.3), (417.6e-6, 1.2)])
        self.assertIn("Vdd vdd 0 PWL(0 0 1e-05 1.2 0.00031 1.2 0.0003101 0.3 0.0004101 0.3 0.0004176 1.2)",
                      run.deck(run.Unit("brownout", "max")))

    def test_half_step_is_half_and_nothing_else_moves(self):
        for wave in run.WAVES:
            a, b = run.deck(run.Unit(wave, "max")), run.deck(run.Unit(wave, "half"))
            a = a.replace(f"{run.Unit(wave, 'max').tmax:g}", "X").replace("1e-09", "2T").replace("5e-10", "T")
            b = b.replace(f"{run.Unit(wave, 'half').tmax:g}", "X").replace("2.5e-10", "T").replace("5e-10", "2T")
            pulses = round(run.TIMING_S / (2 * run.TIMING_TICK_S["max"]))
            a, b = a.replace(f" {pulses})", " N)"), b.replace(f" {2 * pulses})", " N)")
            self.assertEqual(a.replace(f"{wave}_max", "U"), b.replace(f"{wave}_half", "U"))
        self.assertIn("tran 2e-08 0.00111 0 2e-08 uic", run.deck(run.Unit("fast10us", "max")))
        self.assertIn("tran 1e-07 0.1011 0 1e-07 uic", run.deck(run.Unit("slow100ms", "max")))
        self.assertIn("tran 5e-08 0.1011 0 5e-08 uic", run.deck(run.Unit("slow100ms", "half")))

    def test_currents_are_averaged_over_the_recovered_window(self):
        text = run.deck(run.Unit("brownout", "max"))
        self.assertIn("meas tran m_idd AVG i(vdd) from=0.0005176 to=0.0015176", text)
        self.assertIn("save v(xdut.osc) v(chop) v(p1) v(p2) v(p3) v(vdd) i(vdd) i(vld)", text)

    def test_nostartup_control_symmetrises_the_first_stage_only(self):
        text = run.netlist_text(run.CONTROL)
        self.assertIn(run.SYMMETRIC, text)
        self.assertNotIn(run.ASYMMETRIC, text)
        self.assertEqual(text.replace(run.SYMMETRIC, run.ASYMMETRIC), run.NETLIST.read_text())
        self.assertEqual(run.netlist_text(run.Unit("fast10us", "max")), run.NETLIST.read_text())
        self.assertIn(run.SYMMETRIC, run.deck(run.CONTROL))

    def test_load_is_the_core_table(self):
        text = "\n".join(run.load_lines())
        self.assertEqual(text.count("w=4u l=0.3u"), 8 + 8 + 3 * 3)
        self.assertEqual(text.count("w=2u l=0.3u"), 8 + 8 + 3 * 3)
        self.assertEqual(text.count("w=2u l=0.13u"), 4)
        self.assertEqual(text.count("w=1u l=0.13u"), 4)
        for k in (1, 2, 3):
            self.assertIn(f"XMLP{k}IP p{k}bl p{k} ldd ldd", text)
            self.assertIn(f"XMLP{k}IN p{k}bl p{k} lvss lvss", text)
        self.assertIn("XMLCIP chopbl chop ldd ldd", text)
        # every gate load has drain, source and bulk on one rail
        for ln in run.load_lines():
            if ln.startswith("XML") and "IP" not in ln and "IN" not in ln:
                d, s, b = ln.split()[1], ln.split()[3], ln.split()[4]
                self.assertEqual(d, s)
                self.assertEqual(s, b)

    def test_solver_is_first_order_gear_and_pins_the_stack_nodes(self):
        self.assertIn("cshunt=1e-14", run.SOLVER)
        self.assertIn("method=gear maxord=1", run.SOLVER)
        self.assertIn("abstol=1e-9", run.SOLVER)

    def test_submit_writes_the_request_klt_sim_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            with mock.patch.object(run.subprocess, "call", return_value=0) as call:
                self.assertEqual(run.submit(out, "brownout"), 0)
            request = json.loads((out / "request.json").read_text())
            self.assertEqual(request["backend"], "batch")
            self.assertEqual([d["id"] for d in request["decks"]], ["brownout_max", "brownout_half"])
            self.assertEqual(request["decks"][0]["outputs"], ["brownout_max.raw"])
            self.assertEqual(request["decks"][0]["timeout_s"], run.UNIT_TIMEOUT_S)
            self.assertTrue((out / "decks" / "brownout_max.spice").is_file())
            cmd = call.call_args[0][0]
            self.assertEqual(cmd[:3], ["klt", "sim", str(out / "request.json")])
            self.assertEqual(cmd[cmd.index("--wait-for-capacity") + 1], "600")
            self.assertEqual(cmd[cmd.index("-o") + 1], str(out / "artifacts"))
            with mock.patch.object(run.subprocess, "call", return_value=0), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(run.submit(Path(tmp) / "local", "^fast10us_max$", "local"), 0)
                with self.assertRaises(SystemExit):
                    run.submit(out, "brownout")
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(run.submit(Path(tmp) / "none", "nope"), 2)

    def test_concurrent_submit_reserves_the_output_for_one_selection(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp) / "run"
            out.mkdir()
            synchronize = Barrier(2, timeout=5)
            mkdir = Path.mkdir
            launched = []

            def reserve(path, *args, **kwargs):
                if path == out / "decks":
                    synchronize.wait()
                return mkdir(path, *args, **kwargs)

            def launch(cmd, **kwargs):
                request = json.loads(Path(cmd[2]).read_text())
                launched.append([d["id"] for d in request["decks"]])
                return 0

            def submit_one(uid):
                try:
                    return run.submit(out, f"^{uid}$")
                except SystemExit as exc:
                    return str(exc)

            candidates = ["fast10us_max", "fast10us_half"]
            with mock.patch.object(Path, "mkdir", reserve), \
                    mock.patch.object(run.subprocess, "call", side_effect=launch), \
                    ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(submit_one, candidates))
            self.assertEqual(results.count(0), 1, results)
            winner = results.index(0)
            uid = candidates[winner]
            self.assertIn("use a fresh output directory", results[1 - winner])
            self.assertEqual(launched, [[uid]])
            request = json.loads((out / "request.json").read_text())
            self.assertEqual([d["id"] for d in request["decks"]], [uid])
            sources = json.loads((out / "sources.json").read_text())
            self.assertEqual(list(sources), [uid])
            self.assertEqual([p.stem for p in (out / "decks").glob("*.spice")], [uid])


class RawTests(unittest.TestCase):
    def test_binary_raw_round_trip_and_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.raw"
            rows = [(0.0, 1.0, 2.0), (1e-6, 3.0, 4.0), (2e-6, 5.0, 6.0), (3e-6, 7.0, 8.0)]
            head = ("Title: t\nPlotname: Transient Analysis\nFlags: real\nNo. Variables: 3\n"
                    "No. Points: 4\nVariables:\n\t0\ttime\ttime\n\t1\tv(a)\tvoltage\n\t2\tv(b)\tvoltage\n")
            values = array("d", [x for r in rows for x in r])
            path.write_bytes(head.encode() + b"\nBinary:\n" + values.tobytes())
            names, vals, nvar = run.read_raw(path)
            self.assertEqual(names, ["time", "v(a)", "v(b)"])
            t, a = run.column(names, vals, nvar, "v(a)", 1.5e-6)
            self.assertEqual(list(t), [2e-6, 3e-6])
            self.assertEqual(list(a), [5.0, 7.0])
            with self.assertRaises(ValueError):
                run.column(names, vals, nvar, "v(c)")
            path.write_bytes(b"Title: t\nNo. Variables: 3\nNo. Points: 4\nBinary:\nxx")
            with self.assertRaises(ValueError):
                run.read_raw(path)

    def test_parse_measurements_and_solver_message(self):
        text = "m_idd  =  -1.1e-06 from=  1e-04 to=  1.1e-03\nm_ild = 5.0e-08 from= 1e-04\nn = 1.0e+05\ntlast = 0.00111\n"
        self.assertEqual(run.parse_measurements(text), {"m_idd": -1.1e-6, "m_ild": 5e-8})
        self.assertEqual(run.printed(text, "n"), 1e5)
        self.assertEqual(run.printed(text, "tlast"), 0.00111)
        self.assertIsNone(run.printed(text, "x"))
        self.assertEqual(run.solver_message("doAnalyses: TRAN:  Timestep too small; time = 1e-05\ntran simulation(s) aborted\n"),
                         "doAnalyses: TRAN:  Timestep too small; time = 1e-05")
        self.assertEqual(run.solver_message(""), "no solver message in stderr")

    @staticmethod
    def _write_raw(path, times, signals):
        names = ("time", *run.SIGNALS)
        rows = zip(times, *(signals[k] for k in run.KEYS))
        header = (f"Title: * clock_gen {path.stem}\nFlags: real\nNo. Variables: {len(names)}\n"
                  f"No. Points: {len(times)}\nVariables:\n"
                  + "".join(f"\t{i}\t{name}\t{'time' if i == 0 else 'voltage'}\n"
                            for i, name in enumerate(names)))
        path.write_bytes(header.encode() + b"\nBinary:\n"
                         + array("d", (x for row in rows for x in row)).tobytes())

    def _finished(self, unit, sparse=False):
        """A synthetic good run: coarse samples, the last TIMING_S at the tick."""
        def call(cmd, cwd=None, stdout=None, stderr=None):
            t, y = synth(0.0, unit.stop, dt=unit.window_step, fine=unit.tick_s,
                         fine_from=unit.stop - run.TIMING_S, supply=unit.supply)
            if sparse:
                t, y = t[-1:], {name: sig[-1:] for name, sig in y.items()}
            written = next(ln.split()[1] for ln in (cwd / cmd[-1]).read_text().splitlines()
                           if ln.startswith("write "))
            self._write_raw(cwd / written, t, y)
            stdout.write(f"Circuit: * clock_gen {unit.uid}\n\nn = {len(t)}\ntlast = {unit.stop}\n"
                         "m_idd = -1.04e-6\nm_ild = 5.0e-8\n")
            return 0
        return call

    @staticmethod
    def _aborted(cmd, cwd=None, stdout=None, stderr=None):
        stdout.write(f"Circuit: * clock_gen {Path(cmd[-1]).stem}\n\nn = 1.0e+03\ntlast = 0.00017\n")
        stderr.write('doAnalyses: TRAN: Timestep too small at node "xdut.ro2"\n'
                     'tran simulation(s) aborted\n')
        return 1

    def test_sparse_completed_waveform_fails_both_cli_commands(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            unit = run.Unit("fast10us", "max")
            with mock.patch.object(run.subprocess, "call", side_effect=self._finished(unit, sparse=True)):
                self.assertEqual(run.main(["local", tmp, unit.wave, unit.step]), 1)
            r = run.collect_all(Path(tmp))[unit.uid]
            self.assertTrue(r["completed"])
            self.assertFalse(r["pass"])
            self.assertIn("fewer than two samples", r["problems"][0])
            self.assertEqual(run.main(["check", tmp]), 1)

    def test_aborted_retry_cannot_use_previous_raw_or_grade(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp)
            unit = run.Unit("fast10us", "max")
            with mock.patch.object(run.subprocess, "call", side_effect=self._finished(unit)):
                self.assertEqual(run.main(["local", tmp, unit.wave, unit.step]), 0)
            first = run.attempt_dirs(out)[unit.uid]
            r = run.collect_all(out)[unit.uid]
            self.assertTrue(r["pass"], r["problems"])
            # nothing seen, but most of the window is coarser than the tick
            self.assertEqual(r["misses"], [])
            self.assertFalse(r["timing"]["steady"]["window_resolved"])
            self.assertIsNone(r["within_limits"])
            self.assertAlmostEqual(r["timing"]["steady"]["worst_overlap_s"], 0.0)
            self.assertEqual(r["timing"]["steady"]["n_resolved"], r["timing"]["steady"]["n"])
            self.assertEqual(r["startup"]["bad_periods"], 0)
            self.assertEqual(run.main(["check", tmp]), 0)
            with mock.patch.object(run.subprocess, "call", side_effect=self._aborted):
                self.assertEqual(run.main(["local", tmp, unit.wave, unit.step]), 1)
            second = run.attempt_dirs(out)[unit.uid]
            self.assertNotEqual(first, second)
            self.assertTrue((first / f"{unit.uid}.raw").exists())
            self.assertFalse((second / f"{unit.uid}.raw").exists())
            r = run.collect_all(out)[unit.uid]
            self.assertEqual(r["exit"], 1)
            self.assertFalse(r["completed"])
            self.assertFalse(r["pass"])
            self.assertIn("did not reach the stop time", r["problems"][0])
            self.assertIn("Timestep too small", r["solver_message"])
            self.assertEqual(run.main(["check", tmp]), 1)

    def test_unflushed_stdout_can_recover_point_count_and_last_raw_sample(self):
        unit = run.Unit("slow100ms", "max")

        def crashed(cmd, cwd=None, stdout=None, stderr=None):
            t, y = synth(0.0, 500e-9, dt=100e-9)
            self._write_raw(cwd / f"{unit.uid}.raw", t, y)
            stderr.write("Timestep too small; solver aborted\n")
            return -6

        with tempfile.TemporaryDirectory(), \
                mock.patch.object(run.subprocess, "call", side_effect=crashed):
            r = run.run_local(Path(tempfile.mkdtemp()), unit)
        self.assertFalse(r["pass"])
        self.assertEqual(r["points"], 6)
        self.assertEqual(r["tlast"], 500e-9)
        self.assertIn("Timestep too small", r["solver_message"])

    def test_over_budget_current_is_a_miss_not_a_count_failure(self):
        unit = run.Unit("fast10us", "max")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.raw"
            t, y = synth(0.0, unit.stop, dt=unit.window_step, fine=unit.tick_s, fine_from=unit.stop - run.TIMING_S,
                         supply=unit.supply)
            self._write_raw(path, t, y)
            result = {"uid": unit.uid, "wave": unit.wave, "step": unit.step, "completed": True, "exit": 0,
                      "points": len(t), "wall_s": 1.0, "tlast": unit.stop, "m_idd": -1.16e-6, "m_ild": 5e-8}
            v = run.check_result(result, path)
            self.assertTrue(v["pass"], v["problems"])
            self.assertFalse(v["within_limits"])
            self.assertEqual([m["what"] for m in v["misses"]], ["current"])
            self.assertAlmostEqual(v["iclk_a"], 1.11e-6)

    def test_no_handover_measured_fails_the_unit_and_does_not_meet_the_limits(self):
        unit = run.Unit("fast10us", "max")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.raw"
            t, y = synth(0.0, unit.stop, dt=unit.window_step, fine=unit.tick_s,
                         fine_from=unit.stop - run.TIMING_S, supply=unit.supply)
            self._write_raw(path, t, y)
            result = {"uid": unit.uid, "wave": unit.wave, "step": unit.step, "completed": True, "exit": 0,
                      "points": len(t), "wall_s": 1.0, "tlast": unit.stop, "m_idd": -1.04e-6, "m_ild": 5e-8}
            # a fine stretch too short to hold a handover
            with mock.patch.object(run, "TIMING_S", 0.5e-6):
                v = run.check_result(result, path)
            self.assertEqual(v["timing"]["steady"]["n"], 0)
            self.assertTrue(v["windows"]["steady"]["pass"])
            self.assertFalse(v["pass"])
            self.assertTrue(any("no handover measured" in p for p in v["problems"]), v["problems"])
            self.assertEqual(v["misses"], [])
            self.assertIsNone(v["within_limits"])

    @staticmethod
    def _sent(out: Path, unit):
        """What submit keeps about a unit: its deck and source identities."""
        (out / "decks").mkdir(parents=True, exist_ok=True)
        path = out / "decks" / f"{unit.uid}.spice"
        path.write_text(run.deck(unit, f"{unit.uid}.raw"))
        sources = out / "sources.json"
        known = json.loads(sources.read_text()) if sources.is_file() else {}
        known[unit.uid] = {"deck_sha256": run.sha256_of(path),
                           **run.run_inputs(unit, run.netlist_text(unit))}
        sources.write_text(json.dumps(known))

    def _fleet_run(self, out: Path, unit, fine=True):
        """What klt sim leaves behind: artifacts/<id>/{deck,stdout.bin,stderr.bin,raw}."""
        artifacts = out / "artifacts" / unit.uid
        artifacts.mkdir(parents=True)
        submitted = out / "decks" / f"{unit.uid}.spice"
        if not submitted.is_file():
            self._sent(out, unit)
        (artifacts / submitted.name).write_bytes(submitted.read_bytes())
        t, y = synth(0.0, unit.stop, dt=unit.window_step,
                     fine=unit.tick_s if fine else None, fine_from=unit.stop - run.TIMING_S,
                     supply=unit.supply)
        self._write_raw(artifacts / f"{unit.uid}.raw", t, y)
        (artifacts / "stdout.bin").write_text(f"Circuit: * clock_gen {unit.uid}\n\nn = {len(t)}\ntlast = {unit.stop}\nm_idd = -1.04e-6\nm_ild = 5.0e-8\n")
        (artifacts / "stderr.bin").write_text("")
        return {"id": unit.uid, "status": "pass", "exit_code": 0, "timed_out": False, "duration_s": 12.5,
                "engine_version": "47", "deck": f"{unit.uid}.spice", "deck_sha256": run.sha256_of(out / "decks" / f"{unit.uid}.spice"),
                "stdout": f"{unit.uid}/stdout.bin", "stderr": f"{unit.uid}/stderr.bin",
                "outputs": [f"{unit.uid}/{unit.uid}.raw"], "missing_outputs": [], "diagnostics": []}

    def test_collect_grades_a_fleet_run_and_check_rereads_it(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp)
            unit = run.Unit("fast10us", "max")
            good = self._fleet_run(out, unit)
            bad = run.Unit("fast10us", "half")
            artifacts = out / "artifacts" / bad.uid
            artifacts.mkdir(parents=True)
            (artifacts / f"{bad.uid}.spice").write_text(run.deck(bad, f"{bad.uid}.raw"))
            self._sent(out, bad)
            (artifacts / "stdout.bin").write_text(f"Circuit: * clock_gen {bad.uid}\n\nn = 1.0e+03\ntlast = 0.00017\n")
            (artifacts / "stderr.bin").write_text("doAnalyses: TRAN: Timestep too small at node xdut.ro2\ntran simulation(s) aborted\n")
            report = {"backend": "batch", "units": [good, {**good, "id": bad.uid, "status": "error", "exit_code": 1,
                                                           "deck": f"{bad.uid}.spice",
                                                           "deck_sha256": run.sha256_of(out / "decks" / f"{bad.uid}.spice"), "stdout": f"{bad.uid}/stdout.bin",
                                                           "stderr": f"{bad.uid}/stderr.bin", "outputs": [],
                                                           "missing_outputs": [f"{bad.uid}.raw"]}],
                      "environment": {"remote": {"job_id": "klt-sim-test", "instance_type": "c7i.4xlarge",
                                                 "worker_environment": {"cpu_model": "test cpu",
                                                                        "pdk": {"install": {"version": "0.3.0"}}}}}}
            (out / "report.json").write_text(json.dumps(report))
            results = run.collect(out)
            self.assertTrue(results[unit.uid]["pass"], results[unit.uid]["problems"])
            self.assertEqual(results[unit.uid]["job_id"], "klt-sim-test")
            self.assertEqual(results[unit.uid]["pdk_version"], "0.3.0")
            self.assertEqual(results[unit.uid]["ngspice_version"], "47")
            self.assertIsNone(results[unit.uid]["within_limits"])
            self.assertFalse(results[bad.uid]["completed"])
            self.assertIn("Timestep too small", results[bad.uid]["solver_message"])
            directory = run.attempt_dirs(out)[unit.uid]
            self.assertTrue((directory / f"{unit.uid}.raw").is_file())
            self.assertEqual(run.regrade(out), 1)
            self.assertTrue(run.completed_attempts(out)[bad.uid][1]["misses"] == [])

    def test_submit_fails_on_an_incomplete_fleet_report(self):
        unit = run.Unit("fast10us", "max")
        for exit_code, code in ((1, 1), (0, 1)):
            with self.subTest(exit_code=exit_code), tempfile.TemporaryDirectory() as tmp, \
                    contextlib.redirect_stdout(io.StringIO()) as text:
                out = Path(tmp) / "run"

                def fleet(cmd, stdout=None, stderr=None):
                    entry = self._fleet_run(out, unit)
                    (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [entry]}))
                    return exit_code

                real = run.subprocess.call
                with mock.patch.object(run.subprocess, "call", side_effect=fleet):
                    self.assertEqual(run.main(["submit", str(out), "^fast10us"]), code)
                self.assertIs(run.subprocess.call, real)
                self.assertTrue(run.collect_all(out)[unit.uid]["pass"])    # partial results kept
                self.assertIn("fast10us_half FAIL (requested, but no result came back)", text.getvalue())
                self.assertEqual(run.main(["check", str(out)]), 1)

    def test_submit_propagates_the_fleet_exit_status_of_a_complete_report(self):
        unit = run.Unit("fast10us", "max")
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp) / "run"

            def fleet(cmd, stdout=None, stderr=None):
                entry = self._fleet_run(out, unit)
                (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [entry]}))
                return 3

            with mock.patch.object(run.subprocess, "call", side_effect=fleet):
                self.assertEqual(run.main(["submit", str(out), "^fast10us_max$"]), 3)


class EvidenceTests(unittest.TestCase):
    def _trace(self, unit, supply=None, start=0.0, **kwargs):
        """A good run of `unit`; the ends of both steady windows at the tick."""
        t, y = synth(start, unit.stop, dt=unit.window_step, fine=unit.tick_s,
                     fine_from=unit.stop - run.TIMING_S, supply=supply or unit.supply, **kwargs)
        if unit.dip:
            fall = unit.dip[0]
            before, levels = synth(start, fall, dt=unit.window_step, fine=unit.tick_s,
                                   fine_from=fall - run.TIMING_S, supply=supply or unit.supply, **kwargs)
            i = bisect_right(t, fall)
            t = before + t[i:]
            y = {name: levels[name] + signal[i:] for name, signal in y.items()}
        return t, y

    def _check(self, unit, t, y):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.raw"
            RawTests._write_raw(path, t, y)
            return run.check_result({"uid": unit.uid, "wave": unit.wave, "step": unit.step,
                                     "variant": unit.variant, "completed": True, "exit": 0,
                                     "m_idd": -1.04e-6, "m_ild": 5e-8}, path)

    def test_a_brownout_trace_that_never_dipped_shows_no_recovery(self):
        unit = run.Unit("brownout", "max")
        t, y = self._trace(unit, supply=unit.supply[:2])
        v = self._check(unit, t, y)
        self.assertFalse(v["pass"])
        self.assertFalse(v["recovery"]["pass"])
        self.assertIsNone(v["recovery"]["startup_s"])
        self.assertIsNone(v["dip"])
        self.assertTrue(any("recovery: saved VDD" in p for p in v["problems"]), v["problems"])

    def test_a_clock_pause_fails_the_steady_window_and_delays_recovery(self):
        unit = run.Unit("brownout", "max")
        pause = (544.86e-6, 605.16e-6)
        t, y = self._trace(unit, pause=pause)
        v = self._check(unit, t, y)
        self.assertTrue(v["startup"]["pass"], v["startup"])
        self.assertTrue(v["windows"]["predip"]["pass"], v["windows"]["predip"])
        recovered = v["windows"]["recovered"]
        self.assertFalse(recovered["pass"], recovered)
        self.assertTrue(any("idle" in p for p in recovered["problems"]), recovered["problems"])
        self.assertFalse(v["pass"])
        self.assertIsNone(v["within_limits"])
        self.assertTrue(v["recovery"]["pass"], v["recovery"])
        self.assertGreater(v["recovery"]["t_valid_s"], pause[1])
        self.assertLess(v["recovery"]["t_valid_s"], pause[1] + 2 * CHOP)

    def test_a_terminal_stop_leaves_no_valid_startup(self):
        unit = run.Unit("fast10us", "max")
        t, y = self._trace(unit, pause=(47.1e-6, unit.stop))
        v = self._check(unit, t, y)
        self.assertFalse(v["windows"]["steady"]["pass"])
        for key in ("startup", "first_valid"):
            self.assertFalse(v[key]["pass"], v[key])
            self.assertIsNone(v[key]["t_valid_s"])
            self.assertIn("idle", " ".join(v[key]["problems"]))

    def test_a_missing_startup_prefix_claims_no_first_valid_time(self):
        unit = run.Unit("fast10us", "max")
        t, y = self._trace(unit)
        k = next(i for i, x in enumerate(t) if x >= 110e-6)
        v = self._check(unit, t[k:], {n: s[k:] for n, s in y.items()})
        self.assertTrue(v["windows"]["steady"]["pass"], v["windows"]["steady"]["problems"])
        self.assertFalse(v["pass"])
        for key in ("startup", "first_valid"):
            self.assertIsNone(v[key]["t_valid_s"])

    def test_a_gap_in_the_startup_interval_is_not_covered(self):
        unit = run.Unit("fast10us", "max")
        t, y = self._trace(unit)
        keep = [i for i, x in enumerate(t) if not 20e-6 < x < 20.1e-6]
        t = array("d", (t[i] for i in keep))
        y = {n: array("d", (s[i] for i in keep)) for n, s in y.items()}
        self.assertIn("sample gap", run.coverage(t, y, unit, 0.0, unit.stop)[0])

    def test_control_outcome_tells_stopped_clocks_from_counting_and_abort(self):
        unit = run.CONTROL
        t, y = self._trace(unit)
        self.assertEqual(self._check(unit, t, y)["control"], "unexpected")
        stopped = {n: (s if n == "vdd" else array("d", bytes(8 * len(t)))) for n, s in y.items()}
        self.assertEqual(self._check(unit, t, stopped)["control"], "expected")
        self.assertEqual(run.check_result({"wave": unit.wave, "step": unit.step, "variant": unit.variant,
                                           "completed": False}, Path("none"))["control"], "inconclusive")

    def test_control_requires_observed_stopped_or_illegal_state(self):
        unit = run.CONTROL
        t, y = self._trace(unit, handover=1.1e-6)
        late = self._check(unit, t, y)
        self.assertEqual(late["control"], "unexpected")
        self.assertIn("both clocks run", late["control_reason"])
        for phase in run.PHASES:
            y[phase] = array("d", bytes(8 * len(t)))
        illegal = self._check(unit, t, y)
        self.assertEqual(illegal["control"], "expected")
        self.assertIn("all phases low", illegal["control_reason"])

    def test_timing_limits_require_the_handover_into_each_phase(self):
        unit = run.Unit("fast10us", "max")
        t, y = self._trace(unit)
        _, delayed = self._trace(unit, skew=40e-9)
        y["p3"] = delayed["p3"]
        with mock.patch.object(run, "TIMING_S", 10e-6):
            partial = self._check(unit, t, y)
        self.assertEqual(partial["timing"]["steady"]["missing_transitions"], ["p2 -> p3"])
        self.assertFalse(partial["pass"])
        # the whole window's samples still show the late handover
        self.assertFalse(partial["within_limits"])
        self.assertEqual([m["what"] for m in partial["misses"]], ["dead_time"])
        full = self._check(unit, t, y)
        self.assertTrue(full["pass"], full["problems"])
        self.assertFalse(full["within_limits"])
        timing = full["timing"]["steady"]
        self.assertEqual(timing["missing_transitions"], [])
        worst = max(timing["list"], key=lambda h: h["dead_s"])
        self.assertEqual((worst["outgoing"], worst["incoming"]), ("p2", "p3"))
        self.assertAlmostEqual(worst["dead_s"], 40e-9, delta=1e-12)


    def test_dead_time_outside_the_fine_stretch_is_a_miss_at_both_steps(self):
        for step in ("max", "half"):
            with self.subTest(step=step):
                unit = run.Unit("brownout", step)
                t, y = self._trace(unit)
                for name in run.PHASES:
                    y[name] = array("d", (0.0 if 527.021e-6 <= x < 527.501e-6 else v
                                          for x, v in zip(t, y[name])))
                v = self._check(unit, t, y)
                timing = v["timing"]["recovered"]
                self.assertEqual(timing["worst_dead_s"], 0.0)          # the fine stretch alone
                self.assertAlmostEqual(timing["observed_dead_s"], 0.48e-6, delta=2 * unit.tmax)
                self.assertFalse(v["within_limits"])
                miss, = v["misses"]
                self.assertEqual((miss["what"], miss["window"]), ("dead_time", "recovered"))

    def test_limits_are_shown_only_by_a_window_sampled_at_the_tick(self):
        unit = run.Unit("fast10us", "max")
        with mock.patch.object(run, "HOLD_S", run.TIMING_S):
            t, y = self._trace(unit)
            v = self._check(unit, t, y)
        self.assertTrue(v["pass"], v["problems"])
        self.assertTrue(v["timing"]["steady"]["window_resolved"])
        self.assertTrue(v["within_limits"])

    def test_a_stationary_mid_rail_control_is_stopped(self):
        unit = run.CONTROL
        t, y = self._trace(unit)
        still = {n: (s if n == "vdd" else array("d", [0.6]) * len(t)) for n, s in y.items()}
        v = self._check(unit, t, still)
        self.assertEqual(v["control"], "expected", v["control_reason"])
        self.assertIn("stationary at 0.600", v["control_reason"])


class ProvenanceTests(unittest.TestCase):
    unit = run.Unit("fast10us", "max")

    def _campaign(self, out):
        entry = RawTests()._fleet_run(out, self.unit)
        (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [entry]}))
        return out / "artifacts" / self.unit.uid

    def test_local_parallel_collect_uses_the_pdk_at_submission(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp) / "run"
            pdk = Path(tmp) / "pdks" / "ihp-sg13g2"
            pdk.mkdir(parents=True)
            marker = pdk / ".fetched-version"
            marker.write_text("0.3.0\n")
            models = pdk / "libs.tech/ngspice/osdi"
            models.mkdir(parents=True)
            for model in run.OSDI:
                (models / f"{model}.osdi").write_bytes(model.encode())
            expected = {p.name: run.sha256_of(p) for p in models.iterdir()}
            units = [run.Unit("fast10us", step) for step in ("max", "half")]

            def launch(cmd, **kwargs):
                self.assertEqual(cmd[cmd.index("--backend") + 1], "local-parallel")
                entries = [RawTests()._fleet_run(out, unit) for unit in units]
                report = {"mode": "decks", "backend": "local-parallel", "units": entries,
                          "environment": {"engine": "ngspice", "engine_version": "47",
                                          "engine_host": "local", "max_workers": 2}}
                (out / "report.json").write_text(json.dumps(report))
                return 0

            with mock.patch.dict(run.os.environ, PDK_ROOT=str(pdk.parent)):
                with mock.patch.object(run.subprocess, "call", side_effect=launch):
                    self.assertEqual(run.submit(out, "^fast10us", "local"), 0)
                marker.write_text("0.4.0\n")
                (models / "psp103.osdi").write_bytes(b"recompiled")
                results = run.collect(out)
            for r in results.values():
                self.assertTrue(r["pass"], r["problems"])
                self.assertEqual(r["pdk_version"], "0.3.0")
                self.assertEqual(r["osdi_sha256"], expected)
            comparison = run.convergence(*(results[u.uid] for u in units), ["steady"])
            self.assertTrue(comparison["within"], comparison)
            changed = {**results[units[1].uid], "osdi_sha256": {p.name: run.sha256_of(p) for p in models.iterdir()}}
            comparison = run.convergence(results[units[0].uid], changed, ["steady"])
            self.assertIsNone(comparison["within"])
            self.assertIn("osdi_sha256 differs", comparison["conditions"])

    def test_identities_come_from_the_submit_not_the_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (self._campaign(out) / f"{self.unit.uid}.spice").unlink()      # raw found without it
            sent = json.loads((out / "sources.json").read_text())[self.unit.uid]
            with mock.patch.object(run, "netlist_text", return_value="changed"):
                r = run.collect(out)[self.unit.uid]
            self.assertTrue(r["pass"], r["problems"])
            self.assertEqual(r["netlist_sha256"], sent["netlist_sha256"])
            self.assertEqual(r["deck_sha256"], sent["deck_sha256"])

    def test_a_deck_that_does_not_match_is_not_graded(self):
        for which in ("returned", "submitted", "report", "sources"):
            with self.subTest(which), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)
                artifacts = self._campaign(out)
                if which == "returned":
                    (artifacts / f"{self.unit.uid}.spice").write_text("* other\n")
                elif which == "submitted":
                    (out / "decks" / f"{self.unit.uid}.spice").write_text("* other\n")
                elif which == "report":
                    report = json.loads((out / "report.json").read_text())
                    report["units"][0]["deck_sha256"] = "a" * 64
                    (out / "report.json").write_text(json.dumps(report))
                else:
                    (out / "sources.json").unlink()
                r = run.collect(out)[self.unit.uid]
                self.assertFalse(r["completed"])
                self.assertFalse(r["pass"])

    def test_a_local_run_does_not_complete_the_fleet_report(self):
        half = run.Unit("fast10us", "half")
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp)
            self._campaign(out)
            (out / "request.json").write_text(json.dumps({"decks": [{"id": self.unit.uid}, {"id": half.uid}]}))
            run.collect(out)
            with mock.patch.object(run.subprocess, "call", side_effect=RawTests()._finished(half)):
                self.assertEqual(run.main(["local", tmp, half.wave, half.step]), 0)
            self.assertEqual(run.main(["collect", tmp]), 1)
            self.assertEqual(run.main(["check", tmp]), 1)
            with mock.patch.object(record, "HERE", out):
                record.write_record(out, "partial")
            self.assertIn("INCOMPLETE FLEET CAMPAIGN. Requested but not in the fleet report: `fast10us_half`",
                          (out / "records" / "partial.md").read_text())

    def test_a_transcript_of_another_unit_fails_only_its_own_unit(self):
        first, second = run.Unit("fast10us", "max"), run.Unit("fast10us", "half")
        for name, edit, said in (
                ("crossed", lambda other: other, "the transcript is of"),
                ("renamed", lambda other: other.replace(second.uid, first.uid), "point count"),
                ("unnamed", lambda other: other.split("\n\n", 1)[1], "does not name its circuit")):
            with self.subTest(name), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)
                entries = [RawTests()._fleet_run(out, u) for u in (first, second)]
                other = (out / "artifacts" / second.uid / "stdout.bin").read_text()
                (out / "artifacts" / first.uid / "stdout.bin").write_text(edit(other))
                (out / "report.json").write_text(json.dumps({"backend": "batch", "units": entries}))
                results = run.collect(out)
                crossed = results[first.uid]
                self.assertFalse(crossed["completed"])
                self.assertFalse(crossed["pass"])
                self.assertIn(said, " ".join(crossed["problems"]))
                self.assertNotIn("iclk_a", crossed)
                self.assertNotIn("m_idd", crossed)
                self.assertTrue(results[second.uid]["pass"], results[second.uid]["problems"])

    def test_reported_artifact_digests_are_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            self._campaign(out)
            entry = json.loads((out / "report.json").read_text())["units"][0]
            for field, value in (("stdout_sha256", "0" * 64),
                                 ("output_sha256", {f"{self.unit.uid}.raw": "0" * 64})):
                with self.subTest(field):
                    (out / "report.json").write_text(json.dumps({"units": [{**entry, field: value}]}))
                    r = run.collect(out)[self.unit.uid]
                    self.assertFalse(r["completed"])
                    self.assertIn("does not match the fleet report's digest", " ".join(r["problems"]))

    def test_collect_keeps_intact_peer_when_first_log_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp)
            first, second = run.Unit("fast10us", "max"), run.Unit("fast10us", "half")
            entries = [RawTests()._fleet_run(out, u) for u in (first, second)]
            # klt also reports raw files by basename.
            entries[1]["outputs"] = [f"{second.uid}.raw"]
            (out / "artifacts" / entries[0]["stdout"]).unlink()
            (out / "report.json").write_text(json.dumps({"backend": "batch", "units": entries}))
            self.assertEqual(run.main(["collect", tmp]), 1)
            attempts = run.completed_attempts(out)
            self.assertFalse(attempts[first.uid][1]["completed"])
            self.assertIn("stdout.bin", " ".join(attempts[first.uid][1]["problems"]))
            self.assertTrue(attempts[second.uid][1]["pass"])
            self.assertEqual(run.main(["check", tmp]), 1)
            with mock.patch.object(record, "HERE", out):
                record.write_record(out, "partial")
            self.assertIn("stdout.bin", (out / "records" / "partial.md").read_text())

    def test_collect_only_accepts_the_units_expected_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            unit_dir = self._campaign(out)
            report = json.loads((out / "report.json").read_text())
            entry = report["units"][0]
            other = out / "artifacts" / "other"
            other.mkdir()
            (other / "stdout.bin").write_text("other unit's output")
            for field, wrong in (("stdout", "other/stdout.bin"), ("stderr", str(other / "stdout.bin")),
                                 ("outputs", [f"other/{self.unit.uid}.raw"]), ("deck", "other.spice")):
                with self.subTest(field=field):
                    (out / "report.json").write_text(json.dumps({"units": [{**entry, field: wrong}]}))
                    r = run.collect(out)[self.unit.uid]
                    self.assertFalse(r["completed"])
                    self.assertIn("unexpected artifact path", " ".join(r["problems"]))
            # A correctly named entry must also resolve within this unit.
            (out / "report.json").write_text(json.dumps(report))
            (unit_dir / "stdout.bin").unlink()
            (unit_dir / "stdout.bin").symlink_to(other / "stdout.bin")
            r = run.collect(out)[self.unit.uid]
            self.assertFalse(r["completed"])
            self.assertIn("resolves outside", " ".join(r["problems"]))
            saved = run.attempt_dirs(out)[self.unit.uid] / "stdout.txt"
            self.assertEqual(saved.read_text(), "")

    def test_record_of_local_step_pair_with_different_solvers(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp)
            for step, solver in (("max", "method=gear maxord=1"), ("half", "method=gear maxord=2")):
                u = run.Unit("fast10us", step)
                with mock.patch.dict(run.os.environ, CLOCK_GEN_SOLVER=solver), \
                        mock.patch.object(run, "pdk_version", return_value="0.3.0"), \
                        mock.patch.object(run, "ngspice_version", return_value="47"), \
                        mock.patch.object(run.subprocess, "call", side_effect=RawTests()._finished(u)):
                    self.assertEqual(run.main(["local", tmp, u.wave, u.step]), 0)
            with mock.patch.object(record, "HERE", out):
                record.write_record(out, "steps")
            text = (out / "records" / "steps.md").read_text()
            self.assertIn("unassessed (solver differs)", text)
            replay = text.split("## Reproducing")[1]
            self.assertNotIn(" submit ", replay)
            for step, order in (("max", 1), ("half", 2)):
                self.assertIn(f"CLOCK_GEN_SOLVER='method=gear maxord={order}' python3 "
                              f"sim/clock-gen/run.py local sim/clock-gen/_build/replay fast10us {step}", replay)


class ConvergenceTests(unittest.TestCase):
    def setUp(self):
        self.base = {**conditions("max", "brownout"), "pass": True, "f_osc_hz": 380e3, "iclk_a": 1.1e-6,
                     "timing": {w: {"worst_overlap_s": 0.0, "worst_dead_s": 1e-9, "missing_transitions": []}
                                for w in ("predip", "recovered")}}
        self.half = {**self.base, **conditions("half", "brownout")}

    def test_every_window_is_compared(self):
        other = {**self.half, "timing": {**self.half["timing"],
                                         "predip": {**self.half["timing"]["predip"], "worst_dead_s": 4e-9}}}
        self.assertFalse(run.convergence(self.base, other, ["predip", "recovered"])["within"])

    def test_missing_timing_is_not_a_pass(self):
        other = {**self.half, "timing": {}}
        self.assertIsNone(run.convergence(self.base, other, ["predip", "recovered"])["within"])
        self.assertTrue(run.convergence(self.base, self.half, ["predip", "recovered"])["within"])

    def test_convergence_requires_matching_recorded_conditions(self):
        for field in ("solver", "netlist_sha256", "core_netlist_sha256", "load_sha256", "pdk_version",
                      "ngspice_version", "temperature_c", "corner", "supply", "windows_s", "tmax_s", "timing_span_s"):
            with self.subTest(field=field):
                other = {**self.half, field: self.base[field] if field == "tmax_s" else "different"}
                c = run.convergence(self.base, other, ["predip", "recovered"])
                self.assertIsNone(c["within"])
                self.assertIsNone(c["f_rel"])
                self.assertIn(field, c["conditions"][0])
        unknown = {**self.base, "pdk_version": "unknown"}
        c = run.convergence(unknown, {**self.half, "pdk_version": "unknown"}, ["predip", "recovered"])
        self.assertIn("pdk_version unavailable", c["conditions"])
        self.assertIsNone(c["within"])


class RecordTests(unittest.TestCase):
    def test_fleet_replay_selects_only_recorded_units_and_backend(self):
        entries = {uid: {"backend": "local-parallel", "solver": "method=gear maxord=1"}
                   for uid in ("fast10us_half", run.CONTROL.uid)}
        commands = record.replay_commands(entries)
        self.assertEqual(commands, ["CLOCK_GEN_SOLVER='method=gear maxord=1' python3 sim/clock-gen/run.py "
                                    "submit sim/clock-gen/_build/replay-1 "
                                    "'^(fast10us_half|nostartup_fast10us_max)$' --local"])

    def _results(self):
        fast = run.Unit("fast10us", "max")
        t, y = synth(0.0, fast.stop, dt=20e-9, fine=0.2e-9, fine_from=fast.stop - run.TIMING_S)
        good = {**conditions("max"), "uid": fast.uid, "wave": "fast10us", "step": "max", "variant": "full", "completed": True,
                "pass": True, "within_limits": False, "points": 100000, "wall_s": 120.5,
                "idd_a": 1.09e-6, "ild_a": 4.5e-8, "iclk_a": 1.045e-6, "ngspice_version": "47",
                "pdk_version": "0.3.0", "tmax_s": 20e-9, "tick_s": 0.2e-9, "solver": run.SOLVER,
                "solver_message": None, "f_osc_hz": 397.91e3, "f_chop_hz": 198.95e3, "periods": 198,
                "deck_sha256": "a" * 64, "netlist_sha256": "b" * 64, "core_netlist_sha256": "c" * 64,
                "backend": "batch", "job_id": "klt-sim-1", "instance_type": "c7i.4xlarge",
                "startup": {"pass": True, "startup_s": 4e-6, "t_valid_s": 14e-6, "vdd_at_valid_v": 1.2},
                "first_valid": {"pass": True, "startup_s": 14e-6, "t_valid_s": 14e-6, "vdd_at_valid_v": 1.2},
                "recovery": None, "dip": None,
                "timing": {"steady": {"n": 3, "n_resolved": 3, "worst_overlap_s": 0.6e-9,
                                      "worst_dead_s": 1.2e-9, "max_gap_s": 0.2e-9, "overlap_rise_s": 1e-3,
                                      "worst_rise_s": 1e-3, "problems": [], "missing_transitions": []}},
                "misses": [{"what": "current", "value_a": 1.045e-6, "limit_a": 1e-6}],
                "problems": []}
        bad = {"uid": "fast10us_half", "wave": "fast10us", "step": "half", "variant": "full",
               "completed": False, "pass": False, "points": 1000, "wall_s": 3.0,
               "solver_message": "doAnalyses: TRAN:  Timestep too small; time = 0.00017",
               "problems": ["did not reach the stop time"], "idd_a": None, "ild_a": None,
               "iclk_a": None, "tmax_s": 10e-9, "tick_s": 0.1e-9, "solver": run.SOLVER,
               "deck_sha256": "d" * 64, "netlist_sha256": "b" * 64, "core_netlist_sha256": "c" * 64,
               "startup": None, "first_valid": None, "recovery": None, "dip": None, "timing": {},
               "misses": [], "ngspice_version": "47", "pdk_version": "0.3.0", "backend": "batch"}
        return good, bad, t, y

    def test_record_marks_an_aborted_unit_a_failure_and_names_the_message(self):
        good, bad, _, _ = self._results()
        v = record.markdown({"fast10us_max": good, "fast10us_half": bad}, "test-id")
        self.assertIn("**PARTIAL RECORD: 2 of 6 units have results; 1 passes, 0 within limits.**", v)
        self.assertIn("| `fast10us_max` | 1 | 100000 | 120 | 397.91 | 198.95 | 198 | 4.000 us (VDD 1.20 V) | "
                      "14.000 us (VDD 1.20 V) | - | 1.090 | 0.045 | 1.045 | current 1.045uA |", v)
        self.assertIn("| `fast10us_half` | 0 | 1000 | 3 | - | - | - | not valid | not valid | - | - | - | - | - |", v)
        self.assertIn("- **`fast10us_half` did not pass.** did not reach the stop time. Solver message "
                      "`doAnalyses: TRAN:  Timestep too small; time = 0.00017`", v)
        self.assertIn("| `fast10us_max` | 1.045 | over by 45 nA (miss) |", v)
        self.assertIn("| `fast10us_max` | batch | klt-sim-1 | c7i.4xlarge | 47 | 0.3.0 | 20 | 0.2 |", v)
        self.assertIn("| `fast10us_max` | steady | 3 | 3 | 0.600 | 1.200 | 0.200 |", v)
        self.assertIn("**Mismatch was not sampled**", v)
        self.assertIn("VDD PWL 0 us: 0 V, 10 us: 1.2 V", v)
        self.assertIn("overlap <= 1 ns and dead time <= 5 ns", v)

    def test_record_states_the_minimum_run_for_startup_and_recovery(self):
        good, _, _, _ = self._results()
        text = record.markdown({"fast10us_max": good}, "conditions")
        self.assertIn(f"at least {len(run.PHASES)} consecutive full chop periods in phase order", text)

    def test_record_renders_the_observed_solver_and_missing_tlast(self):
        slow = {"solver": "method=trap", "pass": False, "tlast": None, "completed": False,
                "solver_message": "fatal: could not load device model", "wave": "slow100ms",
                "step": "max", "variant": "full", "misses": [], "problems": [], "timing": {},
                "startup": None, "first_valid": None, "recovery": None, "dip": None}
        text = record.markdown({"slow100ms_max": slow}, "solver-test")
        self.assertIn("`.options method=trap` in `slow100ms_max`", text)
        self.assertIn("fatal: could not load device model", text)

    def test_step_comparison_and_brownout_tables(self):
        good, _, t, y = self._results()
        half = {**good, "uid": "fast10us_half", "step": "half", "f_osc_hz": 396.0e3, "iclk_a": 1.04e-6,
                "tmax_s": good["tmax_s"] / 2, "tick_s": good["tick_s"] / 2,
                "timing": {"steady": {**good["timing"]["steady"], "worst_overlap_s": 0.7e-9}}}
        text = record.markdown({"fast10us_max": good, "fast10us_half": half}, "cmp")
        self.assertIn("| `fast10us` | steady | 397.91 | 396.00 | -0.48% | 1.045 | 1.040 | -0.48% | 0.600 / 0.700 | "
                      "1.200 / 1.200 | yes |", text)
        brown = {**good, "uid": "brownout_max", "wave": "brownout",
                 "dip": {"phase_levels_at_bottom_v": [0.3, 0.0, 0.0], "chop_rises_in_dip": 4,
                         "periods_after_return": 190, "bad_after_return": 2},
                 "recovery": {"pass": True, "startup_s": 6e-6, "t_valid_s": 523.6e-6, "vdd_at_valid_v": 1.2,
                              "sequence": [2, 0, 1]},
                 "timing": {"predip": good["timing"]["steady"], "recovered": good["timing"]["steady"]}}
        text = record.markdown({"brownout_max": brown}, "brown")
        self.assertIn("| `brownout_max` | 4.000 us (VDD 1.20 V) | 0.30, 0.00, 0.00 | 4 | 190 | 2 | "
                      "[2, 0, 1] | 6.000 us (VDD 1.20 V) |", text)
        control = {**good, "uid": run.CONTROL.uid, "variant": "nostartup", "netlist_sha256": "e" * 64,
                   "control": "unexpected"}
        text = record.markdown({"nostartup_fast10us_max": control}, "ctl")
        self.assertIn("chop periods count with the startup path removed, from 14.000 us", text)
        self.assertIn("NMOS 0.15 um instead of 0.18 um", text)

    def test_historical_results_are_graded_from_the_measured_current(self):
        good, _, _, _ = self._results()
        old = {k: v for k, v in good.items() if k not in ("misses", "within_limits")}
        text = record.markdown({"fast10us_max": {**old, "iclk_a": 1.109e-6}}, "old")
        self.assertIn("| `fast10us_max` | 1.109 | over by 109 nA (miss) |", text)
        self.assertIn("| not assessed |", text)

    def test_record_names_the_waveforms_present_and_what_stands_for_the_rest(self):
        good, _, _, _ = self._results()
        brown = {**good, "uid": "brownout_max", "wave": "brownout", "variant": "full", "step": "max",
                 "completed": True, "pass": True, "timing": {"predip": good["timing"]["steady"],
                                                             "recovered": good["timing"]["steady"]},
                 "dip": None, "recovery": None}
        text = record.markdown({"fast10us_max": good, "brownout_max": brown}, "two-waves")
        self.assertIn("# Clock generator at tt on 2 supply waveforms (`fast10us`, `brownout`), two-waves", text)
        self.assertIn("- **`slow100ms` was not run in this campaign.** Its recorded result stands: "
                      "`2026-12-28-tt-three-waveforms` aborted at 42.49 ms", text)
        self.assertIn("It is a failure, not a measurement.", text)
        full = {**good, "uid": "slow100ms_max", "wave": "slow100ms", "step": "max", "pass": False,
                "completed": False, "problems": ["did not reach the stop time"], "timing": {},
                "startup": None, "first_valid": None, "dip": None}
        text = record.markdown({"fast10us_max": good, "brownout_max": brown, "slow100ms_max": full}, "three")
        self.assertIn("# Clock generator at tt on 3 supply waveforms (`fast10us`, `slow100ms`, `brownout`), three", text)
        self.assertNotIn("was not run in this campaign", text)

    def test_render_failure_does_not_reserve_the_record_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            d = out / "slow100ms_max"
            d.mkdir()
            (d / "slow100ms_max.spice").write_text("* test\n.options method=trap\n")
            (d / "result.json").write_text(json.dumps({"completed": False,
                                                      "problems": ["ngspice exited with status 1"]}))
            with mock.patch.object(record, "HERE", out), \
                    mock.patch.object(record, "markdown", side_effect=ValueError("render")):
                with self.assertRaisesRegex(ValueError, "render"):
                    record.write_record(out, "test-id")
            self.assertFalse((out / "records" / "test-id").exists())
            self.assertFalse((out / "records" / "test-id.md").exists())
            with mock.patch.object(record, "HERE", out):
                record.write_record(out, "test-id")
                self.assertIn("method=trap", (out / "records" / "test-id.md").read_text())
                self.assertIn("did not pass", (out / "records" / "test-id.md").read_text())
                with self.assertRaisesRegex(SystemExit, "already exists"):
                    record.write_record(out, "test-id")


class StuckStateTests(unittest.TestCase):
    def test_stage_decks_drive_the_next_gate_from_the_netlists_own_lines(self):
        asym = stuck.stage_deck("asym", 1.2)
        for line in ("XR1P out in vdd vdd sg13_lv_pmos w=0.30u l=12u ng=1 m=1",
                     "XR1N out in vss vss sg13_lv_nmos w=0.18u l=12u ng=1 m=1",
                     "XR2P dum out vdd vdd sg13_lv_pmos w=0.30u l=12u ng=1 m=1",
                     "XR2N dum out vss vss sg13_lv_nmos w=0.15u l=12u ng=1 m=1",
                     "Vdd vdd 0 1.2", "Vss vss 0 0", "dc Vin 0 1.2 2e-05", f".options {run.SOLVER}"):
            self.assertIn(line, asym)
        sym = stuck.stage_deck("sym", 0.3)
        for line in ("XR5P out in vdd vdd sg13_lv_pmos w=0.30u l=12u ng=1 m=1",
                     "XR5N out in vss vss sg13_lv_nmos w=0.15u l=12u ng=1 m=1",
                     "XR1N dum out vss vss sg13_lv_nmos w=0.18u l=12u ng=1 m=1",
                     "XB0P dum out vdd vdd sg13_lv_pmos w=0.3u l=2u ng=1 m=1",
                     "Vdd vdd 0 0.3"):
            self.assertIn(line, sym)
        for deck in (asym, sym):
            self.assertNotIn("cap_cmim", deck)
            for card in (".ic ", "nodeset", "tran "):
                self.assertNotIn(card, deck)

    def test_loop_deck_closes_the_ring_at_dc_through_the_source_only(self):
        for variant, nmos in (("full", "w=0.18u"), ("nostartup", "w=0.15u")):
            deck = stuck.loop_deck(variant, 1.2)
            for line in ("Vbrk brkout brkin DC 0 AC 1", "XR1P ro2 brkin vdd vdd sg13_lv_pmos w=0.30u l=12u",
                         f"XR1N ro2 brkin vss vss sg13_lv_nmos {nmos} l=12u ng=1 m=1",
                         "XR5P brkout ro5 vdd vdd", "XR5N brkout ro5 vss vss", "XRC5 brkout vss cap_cmim",
                         "XB0P ob0 brkout vdd vdd", "XB0N ob0 brkout vss vss", "Vss vss 0 0",
                         f"XDXR1N dum brkout vss vss sg13_lv_nmos {nmos} l=12u ng=1 m=1",
                         "XDXR1P dum brkout vdd vdd sg13_lv_pmos w=0.30u l=12u ng=1 m=1",
                         "ac dec 200 1 1e+09", "let H = v(brkout) / v(brkin)", "wrdata loop.txt re(H) im(H)"):
                self.assertIn(line, deck, variant)
            self.assertNotIn(" ro1 ", deck)
            self.assertEqual(deck.count(" brkin "), 3)
            self.assertEqual(deck.count(" brkout "), 8)
            for divider in ("XTM", "XNR", "XP1", "chop"):
                self.assertNotIn(divider, deck)
            self.assertNotIn(".tran", deck)

    def test_curve_numbers_locate_the_band(self):
        vin = [k * 2e-5 for k in range(60001)]
        vout = [1.2 / (1 + math.exp((v - 0.5) / 0.01)) for v in vin]
        n = stuck.curve_numbers(vin, vout)
        x = 2 * math.acosh(math.sqrt(30))
        self.assertAlmostEqual(n["gain_max"], 30, delta=0.2)
        self.assertAlmostEqual(n["v_m"], 0.50325, delta=2e-4)
        self.assertAlmostEqual(n["v_il"], 0.5 - 0.01 * x, delta=2e-4)
        self.assertAlmostEqual(n["v_ih"], 0.5 + 0.01 * x, delta=2e-4)
        self.assertAlmostEqual(n["v_oh"], 1.2 / (1 + math.exp(-x)), delta=2e-4)
        self.assertAlmostEqual(n["v_ol"], 1.2 / (1 + math.exp(x)), delta=2e-4)
        flat = stuck.curve_numbers(vin, [0.6 - 0.5 * (v - 0.6) for v in vin])
        self.assertAlmostEqual(flat["gain_max"], 0.5)
        self.assertIsNone(flat["v_il"])
        self.assertIsNone(flat["v_ih"])
        self.assertAlmostEqual(flat["v_m"], 0.6, delta=1e-4)

    def test_noise_margins_pair_each_driver_with_its_receiver(self):
        curves = {"asym": {"v_oh": 1.12, "v_ol": 0.09, "v_il": 0.38, "v_ih": 0.53},
                  "sym": {"v_oh": 1.11, "v_ol": 0.09, "v_il": 0.39, "v_ih": 0.55}}
        m = stuck.noise_margins(curves)
        self.assertEqual(set(m), {"sym->asym", "asym->sym", "sym->sym"})
        self.assertAlmostEqual(m["sym->asym"]["high_v"], 1.11 - 0.53)
        self.assertAlmostEqual(m["sym->asym"]["low_v"], 0.38 - 0.09)
        self.assertAlmostEqual(m["asym->sym"]["high_v"], 1.12 - 0.55)
        self.assertAlmostEqual(m["sym->sym"]["low_v"], 0.39 - 0.09)
        self.assertIsNone(stuck.noise_margins({"asym": curves["asym"]})["sym->asym"]["high_v"])
        self.assertIsNone(stuck.noise_margins({"asym": {"v_oh": 1.1}, "sym": curves["sym"]})["sym->asym"]["high_v"])

    def test_nyquist_counts_the_unstable_poles_of_a_ring_of_identical_stages(self):
        a = 1e3
        f = [10 ** (k / 200) for k in range(9 * 200 + 1)]

        def loop(g):
            return [-g ** 5 / (1 + 1j * 2 * math.pi * x / a) ** 5 for x in f]

        crossing = a * math.tan(math.pi / 5) / (2 * math.pi)
        unstable = stuck.nyquist(f, loop(2.0))
        self.assertEqual(unstable["encirclements"], 2)
        self.assertTrue(unstable["resolved"])
        self.assertAlmostEqual(unstable["abs_h_dc"], 32, delta=0.02)
        self.assertAlmostEqual(unstable["first_positive_crossing"]["f_hz"], crossing, delta=0.01 * crossing)
        self.assertAlmostEqual(unstable["first_positive_crossing"]["abs_h"], 32 * math.cos(math.pi / 5) ** 5, delta=0.05)
        stable = stuck.nyquist(f, loop(1.1))
        self.assertEqual(stable["encirclements"], 0)
        self.assertTrue(stable["resolved"])
        self.assertIsNone(stable["first_positive_crossing"])
        self.assertAlmostEqual(stable["abs_h_dc"], 1.1 ** 5, delta=0.001)

    def test_op_voltages_and_wrdata(self):
        self.assertEqual(stuck.op_voltages("v(brkin) = 4.66e-01\nv(ro2) =  4.79e-01\nn = 3\n"),
                         {"brkin": 0.466, "ro2": 0.479})
        self.assertEqual(stuck.parse_wrdata("1.0 2.0 3.0\n1e3 4.0 5.0\n\n"), [[1.0, 2.0, 3.0], [1e3, 4.0, 5.0]])

    def test_control_grade_counts_what_the_waveform_shows_before_its_last_sample(self):
        stop = 200e-6
        t, y = synth(0.0, stop, dt=20e-9, bad_first=2, supply=run.CONTROL.supply)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nostartup_fast10us_max.raw"
            RawTests._write_raw(path, t, y)
            g = stuck.control_grade({"points": len(t), "tlast": stop, "completed": False,
                                     "solver_message": "Timestep too small"}, path)
            self.assertTrue(g["first_valid"]["pass"])
            self.assertAlmostEqual(g["first_valid"]["startup_s"], FIRST_RISE + 3 * CHOP)
            self.assertTrue(g["counted"]["pass"], g["counted"]["problems"])
            self.assertEqual(g["counted"]["phase_sequence"][:4], [0, 1, 2, 0])
            self.assertAlmostEqual(g["counted"]["f_osc_hz"], F_OSC, delta=1e3)
            short = dict(y)
            for name in short:
                short[name] = short[name][:len(t) // 2]
            RawTests._write_raw(path, t, short)
            self.assertTrue(stuck.control_grade({"tlast": stop}, path)["problems"][0].startswith("unreadable waveform"))
        self.assertIsNone(stuck.control_grade({"tlast": stop}, Path("no-such.raw"))["first_valid"])

    def test_record_renders_tables_and_the_control(self):
        data = {"ngspice_version": "47", "pdk_version": "0.3.0", "solver": run.SOLVER, "sweep_step_v": 2e-5,
                "curves": {"asym@1.2": {"variant": "asym", "vdd": 1.2, "exit": 0, "v_oh": 1.1992, "v_il": 0.3765,
                                        "v_m": 0.4662, "v_ih": 0.5294, "v_ol": 0.0002, "gain_max": 133.6,
                                        "gain_at_vm": 130.0},
                           "sym@1.2": {"variant": "sym", "vdd": 1.2, "exit": 1, "solver_message": "fatal"}},
                "loops": {"full@1.2": {"variant": "full", "vdd": 1.2, "exit": 0,
                                       "op_v": {"brkin": 0.466, "ro2": 0.479, "ro3": 0.479, "ro4": 0.479, "ro5": 0.479},
                                       "nyquist": {"encirclements": 2, "winding": 2.0, "resolved": True, "abs_h_dc": 3.6e10,
                                                   "first_positive_crossing": {"f_hz": 6125.5, "abs_h": 1.06e10}}},
                          "nostartup@0.3": {"variant": "nostartup", "vdd": 0.3, "exit": 1, "solver_message": "aborted"}},
                "control": {"result": {"solver_message": "Timestep too small", "tlast": 1.859611e-4, "points": 27869.0},
                            "grade": {"first_valid": {"pass": True, "startup_s": 12.071e-6, "vdd_at_valid_v": 1.2},
                                      "counted": {"pass": True, "n_problems": 0, "periods": 33, "f_osc_hz": 377e3,
                                                  "f_chop_hz": 188.5e3, "phase_sequence": [0, 1, 2, 0, 1, 2, 0, 1, 2, 0]}}},
                "archived_control": {"points": 27869.0, "tlast": 0.0001859611}}
        text = stuck.markdown(data, "rest-test")
        self.assertIn("> **The ring has no stable rest point: from 1.2 V up, its rest point carries an unstable pole pair", text)
        self.assertEqual(stuck.unstable_from(data["loops"]), ("from 1.2 V up", 1.2))
        self.assertEqual(stuck.unstable_from({}), ("at no supply measured", None))
        self.assertIn("| `asym` | 1.2 | 1.1992 | 0.3765 | 0.4662 | 0.5294 | 0.0002 | 133.6 | 130.0 |", text)
        self.assertIn("| 1.2 | `sym->asym` | - | - |", text)
        self.assertIn("| `full` | 1.2 | 0.4660 | 0.4790 | 0.4790 | 0.4790 | 0.4790 | 36 G | 6.13 kHz | 10.6 G | 2 |", text)
        self.assertIn("| `nostartup` | 0.3 | did not run: aborted | | | | | | | | |", text)
        self.assertIn("the archived fleet run of 2026-12-28 stopped at the same place: 27869 points, "
                      "t_last 0.0001859611 s", text)
        self.assertIn("t_last = 0.0001859611 s, 27869 points", text)
        self.assertIn("- First counting chop rise from 0 s: 12.071 us (VDD 1.20 V).", text)
        self.assertIn("- From there to t_last: counts (0 problems over 33 chop periods); f_osc 377 kHz, "
                      "f_chop 188 kHz; phase order [0, 1, 2, 0, 1, 2, 0, 1, 2]...", text)
        self.assertIn("**Mismatch was not sampled**", text)


if __name__ == "__main__":
    unittest.main()
