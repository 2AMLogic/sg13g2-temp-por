"""Section 3 waveform generator, trace measurement and checks P1-P4.

Hermetic: the "simulated" supply is the generator's own PWL sampled in Python
and the pin is a synthetic POR (``testutil.por_response``-like), so every
negative control plants exactly one defect.
"""

from __future__ import annotations

import contextlib
import gzip
import importlib.util
import io
import json
import math
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from testutil import SIM_DIR  # noqa: F401  (puts sim/ on sys.path)

from harness import por_checks, supply

VRISE, VFALL = 1.0, 0.9
LIM = por_checks.load_por_limits()


def sample(stim: supply.Stimulus, coarse: float = 1e-6) -> tuple[list[float], list[float]]:
    """``(t, vdd)`` of the PWL: ``coarse`` steps, the window step inside it."""
    times = {t for t, _ in stim.points}
    for (t0, _), (t1, _) in zip(stim.points, stim.points[1:]):
        x = t0
        while x < t1:
            step = coarse
            if stim.window:
                a, b, limit = stim.window
                if a <= x < b:
                    step = limit
                elif x < a:
                    step = min(coarse, max(a - x, limit))
            times.add(x)
            x += step
    if stim.window:
        times.update(stim.window[:2])
    t = []
    for x in sorted(times):
        if not t or x - t[-1] > 1e-12:
            t.append(x)
    vdd, k = [], 0
    for x in t:
        while k < len(stim.points) - 2 and x > stim.points[k + 1][0]:
            k += 1
        (t0, v0), (t1, v1) = stim.points[k], stim.points[k + 1]
        vdd.append(v0 + (v1 - v0) * min(1.0, (x - t0) / (t1 - t0)))
    return t, vdd


def pin(t, vdd, *, t_release=10e-6, deglitch=2e-6, force=()):
    """``rst_n`` of an ideal POR: assert after ``deglitch`` below ``VFALL``,
    release ``t_release`` after the supply reached ``VRISE``. ``force`` is
    ``(t0, t1, released)`` overrides."""
    released, below, above, out = False, None, None, []
    for x, v in zip(t, vdd):
        below = (x if below is None else below) if v < VFALL else None
        above = (x if above is None else above) if v >= VRISE else None
        if released and (v < 0.4 or (below is not None and x - below >= deglitch)):
            released = False
        elif not released and above is not None and x - above >= t_release:
            released = True
        state = released
        for t0, t1, value in force:
            if t0 <= x < t1:
                state = value
        out.append(v * (1.0 if state else 0.02))
    return out


def grade(stim, t, vdd, rst):
    grades = por_checks.check_supply(t, vdd, rst, vc=stim.vc, vrise=VRISE, vfall=VFALL,
                                     lim=LIM, window=stim.window)
    return {g.grader: g for g in grades}


def stimulus(wid: str, vc: float = 1.2) -> supply.Stimulus:
    return next(s for s in supply.catalogue(vc, VFALL) if s.wid == wid)


class GeneratorTests(unittest.TestCase):
    def test_catalogue_covers_section_3(self):
        ids = [s.wid for s in supply.catalogue(1.2, VFALL)]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(i.startswith("W-") for i in ids), 5)
        self.assertEqual(sum(i.startswith("4a-") for i in ids), 3)
        self.assertEqual(sum(i.startswith("4b-") for i in ids), 4)
        self.assertEqual(sum(i.startswith("rr-") for i in ids), 18)
        self.assertEqual(sum(i.startswith("4c-") for i in ids), 6)
        self.assertEqual([s.wid for s in supply.catalogue(1.2, VFALL) if not s.scored],
                         ["4a-1ns"])

    def test_declared_rates_and_edges_at_every_supply(self):
        for vc in supply.SUPPLIES:
            by_id = {s.wid: s for s in supply.catalogue(vc, VFALL)}
            for ramp_id, ramp_time in supply.RAMPS.items():
                seg, = by_id[ramp_id].segments
                self.assertAlmostEqual(seg.rate / (1.2 / ramp_time), 1.0)
                self.assertEqual(seg.v1, vc)
            for wid, edge in (("4a-100ns", 100e-9), ("4a-10ns", 10e-9), ("4a-1ns", 1e-9)):
                fall, back = by_id[wid].segments[1:]
                for seg in (fall, back):
                    self.assertAlmostEqual(0.8 * (seg.t1 - seg.t0) / edge, 1.0, places=6)
                self.assertAlmostEqual(by_id[wid].window[2], edge / 10)

    def test_measured_trace_matches_declaration(self):
        for vc in supply.SUPPLIES:
            for stim in supply.catalogue(vc, VFALL):
                if stim.wid not in ("W-fast", "W-100us", "4a-100ns", "4a-10ns", "4b-od-3us",
                                    "rr-0p30-1us-0p12Vpus", "4c-cold-W-100us"):
                    continue
                with self.subTest(wid=stim.wid, vc=vc):
                    measured = supply.measure_stimulus(stim, *sample(stim), VFALL)
                    self.assertTrue(measured["matches"], measured)

    def test_measurement_rejects_a_wrong_trace(self):
        stim = stimulus("4a-100ns")
        t, vdd = sample(stim)
        stretched = [x * 1.01 for x in t]
        self.assertFalse(supply.measure_stimulus(stim, stretched, vdd, VFALL)["matches"])

    def test_fine_step_is_confined_to_the_window(self):
        stim = stimulus("4a-100ns")
        deck = supply.render_deck(stim, ["* dut"], {"vdd": "v(vdd)"})
        self.assertIn(f"tran {stim.max_step:g} ", deck)
        source = supply.tick_source(stim.window)[0]
        delay, rise, fall, width, period, count = (
            float(x) for x in source.split("pulse(0 1 ")[1].rstrip(")").split())
        self.assertEqual(delay, float(f"{stim.window[0]:.12g}"))
        for gap in (rise, width, fall, period - rise - width - fall):
            self.assertLessEqual(gap, stim.window[2])
        self.assertGreaterEqual(delay + period * count, stim.window[1])
        self.assertLess(delay + period * (count - 1), stim.window[1] + period)


class CheckTests(unittest.TestCase):
    def assert_fails(self, grades, check):
        self.assertEqual(grades[check].verdict, "FAIL",
                         {k: (g.verdict, g.codes) for k, g in grades.items()})

    def assert_passes(self, grades):
        for name, g in grades.items():
            self.assertIn(g.verdict, ("PASS", "NOT_APPLICABLE"), (name, g.codes))

    def test_good_part_passes(self):
        for wid in ("W-fast", "W-100us", "4a-100ns", "4a-10ns", "4b-od-3us", "4b-0p60-100us",
                    "rr-0p30-3us-0p12Vpus", "4c-cold-W-100us"):
            with self.subTest(wid=wid):
                stim = stimulus(wid)
                t, vdd = sample(stim)
                self.assert_passes(grade(stim, t, vdd, pin(t, vdd)))

    def test_early_release_fails_p2(self):
        stim = stimulus("W-100us")
        t, vdd = sample(stim, coarse=1e-7)
        grades = grade(stim, t, vdd, pin(t, vdd, t_release=0.2e-6))
        self.assert_fails(grades, "P2")
        self.assertIn("early_release", grades["P2"].codes)

    def test_release_below_floor_fails(self):
        stim = stimulus("W-100us")
        t, vdd = sample(stim)
        rst = pin(t, vdd, force=[(70e-6, 1.0, True)])  # VDD is 0.84 V at 70 us
        grades = grade(stim, t, vdd, rst)
        self.assertIn("release_below_floor", grades["P2"].codes)
        self.assert_fails(grades, "P1")

    def test_double_release_fails_p2(self):
        stim = stimulus("W-100us")
        t, vdd = sample(stim)
        rst = pin(t, vdd, force=[(500e-6, 600e-6, False)])
        grades = grade(stim, t, vdd, rst)
        self.assertEqual(grades["P2"].measurements["releases"], 2)
        self.assert_fails(grades, "P2")

    def test_missed_reassertion_after_3us_fault_fails_p3(self):
        stim = stimulus("4b-od-3us")
        t, vdd = sample(stim)
        grades = grade(stim, t, vdd, pin(t, vdd, deglitch=1.0))
        self.assertIn("missed_assertion", grades["P3"].codes)
        self.assert_fails(grades, "P1")

    def test_late_assertion_fails(self):
        stim = stimulus("4b-0p60-100us")
        t, vdd = sample(stim)
        grades = grade(stim, t, vdd, pin(t, vdd, deglitch=4e-6))
        self.assertIn("late_assertion", grades["P3"].codes)

    def test_false_assertion_on_1us_dip_fails_p3(self):
        stim = stimulus("4a-100ns")
        t, vdd = sample(stim)
        grades = grade(stim, t, vdd, pin(t, vdd, deglitch=0.5e-6))
        self.assertEqual(grades["P3"].measurements["dips"][0]["kind"], "immune")
        self.assertIn("spurious_assertion", grades["P3"].codes)
        self.assert_fails(grades, "P2")

    def test_slow_return_is_graded_by_dwell_not_as_a_pulse(self):
        t_dip = 2.1e-3
        t = [i * 1e-6 for i in range(2100)]
        vdd = [min(1.2, x * 12000) for x in t]
        fine = [t_dip + i * 1e-8 for i in range(300)]
        t += fine
        vdd += [max(0.6, 1.2 - (x - t_dip) * 4.8e6) if x - t_dip < 1.125e-6 else 0.6
                for x in fine]
        x = t[-1]
        while x < 56e-3:
            x += 1e-6
            t.append(x)
            vdd.append(min(1.2, 0.6 + max(0.0, x - t_dip - 1.125e-6) * 12.0))
        grades = por_checks.check_supply(t, vdd, pin(t, vdd), vc=1.2, vrise=VRISE,
                                         vfall=VFALL, lim=LIM)
        dip, = grades[2].measurements["dips"]
        self.assertEqual(dip["kind"], "fault")
        self.assertEqual([g.verdict for g in grades], ["PASS"] * 3, [g.codes for g in grades])
        # The same part holding reset released through it misses 4b.
        held = por_checks.check_supply(t, vdd, pin(t, vdd, deglitch=1.0), vc=1.2,
                                       vrise=VRISE, vfall=VFALL, lim=LIM)
        self.assertIn("missed_assertion", held[2].codes)

    def test_deadline_stands_when_a_slow_fall_ends_below_0v4(self):
        t = [i * 1e-6 for i in range(3001)]
        vdd = [min(1.2, x * 12000, max(0.2, 1.2 - (x - 1e-3) * 1000)) for x in t]
        held = por_checks.check_supply(t, vdd, pin(t, vdd, deglitch=1.0), vc=1.2,
                                       vrise=VRISE, vfall=VFALL, lim=LIM)
        self.assertEqual(held[2].measurements["dips"][0]["kind"], "fault")
        # The synthetic part only lets go when the rail passes 0.4 V: too late.
        self.assertIn("late_assertion", held[2].codes)

    def test_too_few_samples_is_unresolved(self):
        stim = stimulus("W-100us")
        t, vdd = sample(stim, coarse=5e-6)
        for g in grade(stim, t, vdd, pin(t, vdd)).values():
            self.assertEqual(g.verdict, "UNRESOLVED", g.codes)

    def test_under_sampled_dip_window_is_unresolved(self):
        stim = stimulus("4a-100ns")
        t, vdd = sample(stim)
        rst = pin(t, vdd)
        keep = [i for i, x in enumerate(t)
                if not stim.window[0] < x < stim.window[1] or i % 3 == 0]
        grades = grade(stim, *([s[i] for i in keep] for s in (t, vdd, rst)))
        for g in grades.values():
            self.assertNotEqual(g.verdict, "PASS")

    def test_truncated_trace_is_not_a_pass(self):
        stim = stimulus("W-100us")
        t, vdd = sample(stim)
        n = next(i for i, x in enumerate(t) if x > 90e-6)
        grades = grade(stim, t[:n], vdd[:n], pin(t[:n], vdd[:n]))
        self.assertEqual(grades["P2"].verdict, "UNRESOLVED", grades["P2"].codes)


    def test_missing_either_dip_window_boundary_is_unresolved(self):
        stim = stimulus("4b-od-3us")
        t, vdd = sample(stim)
        start, end, _ = stim.window
        held = pin(t, vdd, deglitch=1.0)          # never reasserts
        full = grade(stim, t, vdd, held)
        self.assertEqual((full["P1"].verdict, full["P3"].verdict), ("FAIL", "FAIL"))
        self.assert_passes(grade(stim, t, vdd, pin(t, vdd)))
        entry = full["P3"].measurements["dips"][0]["overdrive_entry_s"]
        cuts = {f"end {d:g}": [i for i, x in enumerate(t) if x <= entry + d]
                for d in (0.25e-6, 1e-6, 2e-6)}
        cuts["start"] = [i for i, x in enumerate(t) if x >= start + 0.2e-6]
        for name, keep in cuts.items():
            with self.subTest(cut=name):
                cols = [[s[i] for i in keep] for s in (t, vdd, pin(t, vdd))]
                grades = grade(stim, *cols)
                for g in grades.values():
                    self.assertIn(g.verdict, ("UNRESOLVED", "FAIL"), (g.grader, g.codes))
                    self.assertIn("dip_window_not_covered", g.codes)
        # A detected failure is not excused by the missing coverage.
        keep = [i for i, x in enumerate(t) if x <= end - 0.2e-6]
        grades = grade(stim, *([s[i] for i in keep] for s in (t, vdd, held)))
        self.assertEqual(grades["P3"].verdict, "FAIL", grades["P3"].codes)

    def test_one_sample_short_of_a_window_boundary_is_unresolved(self):
        stim = stimulus("rr-od-1us-0p12Vpus")
        t, vdd = sample(stim)
        rst = pin(t, vdd, deglitch=1.0)
        start, end, _ = stim.window
        # sample() may hold a boundary only to within roundoff.
        first, last = (min(range(len(t)), key=lambda k: abs(t[k] - x)) for x in (start, end))
        # Ending on the boundary is covered; so is starting on it (that trace
        # skips the power-up, so only its coverage is judged).
        self.assert_passes(grade(stim, t[:last + 1], vdd[:last + 1], rst[:last + 1]))
        for g in grade(stim, t[first:], vdd[first:], rst[first:]).values():
            self.assertNotIn("dip_window_not_covered", g.codes)
        for cut, i, j in (("starts inside", first + 1, len(t)), ("ends inside", 0, last)):
            with self.subTest(cut=cut):
                grades = grade(stim, t[i:j], vdd[i:j], rst[i:j])
                for g in grades.values():
                    self.assertIn("dip_window_not_covered", g.codes, g.grader)
                    self.assertNotEqual(g.verdict, "PASS", g.grader)

    def test_malformed_samples_and_time_are_errors(self):
        stim = stimulus("W-100us")
        t, vdd = sample(stim)
        clean = (t, vdd, pin(t, vdd))
        planted = [(f"column {c} {bad}", c, bad) for c in range(3)
                   for bad in (math.nan, math.inf, -math.inf)]
        planted += [("duplicate time", 0, t[4]), ("backwards time", 0, t[3])]
        for name, column, value in planted:
            with self.subTest(name):
                cols = [list(s) for s in clean]
                cols[column][5] = value
                self.assertEqual([g.verdict for g in grade(stim, *cols).values()], ["ERROR"] * 3)

    def test_deadline_is_judged_on_the_interpolated_rail(self):
        def classify(crossing_after_due):
            stim = stimulus("4b-od-3us")
            t, vdd = sample(stim)
            held = por_checks.check_supply(t, vdd, pin(t, vdd), vc=1.2, vrise=VRISE,
                                           vfall=VFALL, lim=LIM)
            due = held[0].measurements["dips"][0]["overdrive_entry_s"] + LIM.assert_deadline_s
            # Rail at 0.588 V at the deadline (or already below 0.4 V), next sample 0.3 V.
            keep = [(x, v) for x, v in zip(t, vdd) if x < due - 2e-7]
            tail = [(due - 1e-7, 0.588 if crossing_after_due else 0.3),
                    (due + 1.9e-7, 0.3)]
            if crossing_after_due:
                tail.insert(1, (due, 0.588))
            keep += tail + [(x, v) for x, v in zip(t, vdd) if x > due + 4e-7]
            t, vdd = map(list, zip(*keep))
            # Held released through the dip, at 0.3 V too: no valid low at all.
            rst = pin(t, vdd, deglitch=1.0, force=[(due - 1e-6, 1.0, True)])
            grades = por_checks.check_supply(t, vdd, rst, vc=1.2, vrise=VRISE,
                                             vfall=VFALL, lim=LIM)
            return grades[2]

        late = classify(True)
        self.assertEqual(late.measurements["dips"][0]["kind"], "fault")
        self.assertIn("missed_assertion", late.codes)
        self.assertEqual(classify(False).measurements["dips"][0]["kind"], "restart")

    def test_overdrive_entry_and_deadline_inside_one_sample_interval(self):
        # No sample lies between the dip start and the deadline: the trace is
        # too coarse to grade, which is a verdict and never an exception.
        for t_us, low, kind in (((0, 10, 20, 25, 40), 0.0, "restart"),
                                ((0, 10, 20, 220, 230), 0.45, "fault")):
            with self.subTest(kind=kind):
                t = [x * 1e-6 for x in t_us]
                vdd = [0.0, 1.2, 1.2, low, low]
                rst = [0.0, 1.2, 1.2, 1.2, 1.2]
                grades = por_checks.check_supply(t, vdd, rst, vc=1.2, vrise=VRISE,
                                                 vfall=VFALL, lim=LIM)
                dip = grades[2].measurements["dips"][0]
                self.assertEqual(dip["kind"], kind)
                self.assertLess(dip["overdrive_entry_s"] + LIM.assert_deadline_s, t[3])
                for g in grades:
                    self.assertIn("sample_gap_too_large", g.codes)


class BiasTests(unittest.TestCase):
    T = [i * 1e-6 for i in range(3001)]
    VDD = [min(1.2, x * 12000) for x in T]

    def check(self, current=1e-6, ptat=0.8, ctat=0.6, **kw):
        n = len(self.T)
        args = {"bias": {"ibias_ref": ([current] * n, 1e-6)},
                "pins": {"ptat": [ptat] * n, "ctat": [ctat] * n}, **kw}
        return por_checks.check_bias(self.T, self.VDD, vc=1.2, lim=LIM, **args)

    def test_pass_and_failures(self):
        self.assertEqual(self.check().verdict, "PASS")
        self.assertIn("bias_out_of_tolerance:ibias_ref", self.check(current=0.0).codes)
        self.assertEqual(self.check(current=1.06e-6).verdict, "FAIL")
        self.assertIn("headroom:ptat", self.check(ptat=1.29).codes)
        self.assertIn("headroom:ctat", self.check(ctat=0.05).codes)

    def test_not_evaluated_without_named_currents(self):
        self.assertEqual(self.check(bias={}).verdict, "NOT_EVALUATED")
        self.assertEqual(self.check(pins={}).verdict, "NOT_EVALUATED")

    def test_malformed_inputs_are_errors(self):
        n = len(self.T)
        clean = {"t": self.T, "vdd": self.VDD, "i": [1e-6] * n,
                 "ptat": [0.8] * n, "ctat": [0.6] * n}

        def check(cols, intended=1e-6):
            return por_checks.check_bias(
                cols["t"], cols["vdd"], vc=1.2, lim=LIM, bias={"i": (cols["i"], intended)},
                pins={"ptat": cols["ptat"], "ctat": cols["ctat"]}).verdict

        self.assertEqual(check(clean), "PASS")
        # One sample at the judged instant, one far from any judged instant.
        for name in clean:
            for bad in (math.nan, math.inf):
                for k in (1100, 2500):
                    with self.subTest(column=name, bad=bad, k=k):
                        col = list(clean[name])
                        col[k] = bad
                        self.assertEqual(check({**clean, name: col}), "ERROR")
        for bad in (math.nan, math.inf):
            self.assertEqual(check(clean, bad), "ERROR")
        for when in (self.T[1099], self.T[1098]):
            col = list(self.T)
            col[1100] = when
            self.assertEqual(check({**clean, "t": col}), "ERROR")

    def test_uncovered_settling_is_unresolved(self):
        grade_ = por_checks.check_bias(
            self.T[:500], self.VDD[:500], vc=1.2, lim=LIM,
            bias={"i": ([1.0] * 500, 1.0)}, pins={"ptat": [0.5] * 500, "ctat": [0.5] * 500})
        self.assertEqual(grade_.verdict, "UNRESOLVED")

def load_bench():
    """``sim/por-supply/run.py`` under its own module name (other benches have a ``run.py``)."""
    spec = importlib.util.spec_from_file_location("por_supply_run", SIM_DIR / "por-supply" / "run.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BenchRunner(unittest.TestCase):
    def test_long_units_are_opt_in(self):
        bench = load_bench()
        matched = bench.units()
        left_out = set(matched) - set(bench.select(matched, False))
        self.assertEqual(left_out, {k for k in matched if "-12Vps@" in k or k.startswith("4c-step@")})
        self.assertEqual(set(bench.select(matched, True)), set(matched))

    def test_artifact_name_changes_with_the_deck_parameters(self):
        bench = load_bench()
        uid, stim = next(iter(bench.units("^W-fast@1.2$").items()))
        before = bench.unit_dir(uid, bench.deck_text(stim))
        bench.PARAMS = {**bench.PARAMS, "tglitch": 1e-6}
        self.assertNotEqual(bench.unit_dir(uid, bench.deck_text(stim)), before)

    def cli(self, argv: list[str]) -> tuple[int, int, list[str], str]:
        """``(exit code, catalogue builds, units given to simulate, stderr)``; ``simulate`` is stubbed."""
        bench = load_bench()
        simulate, err = mock.Mock(return_value=0), io.StringIO()
        with mock.patch.object(bench, "simulate", simulate), \
                mock.patch.object(bench, "units", wraps=bench.units) as units, \
                contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = bench.main(argv)
        members = simulate.call_args.args[1] if simulate.called else {}
        return code, units.call_count, list(members), err.getvalue()

    def test_each_command_builds_the_catalogue_once(self):
        code, builds, members, err = self.cli(["submit", "out"])
        self.assertEqual((code, builds, len(members)), (0, 1, 81))
        self.assertIn("left out 30 long unit(s)", err)
        code, builds, members, err = self.cli(["submit", "out", "--long"])
        self.assertEqual((code, builds, len(members)), (0, 1, 111))
        self.assertNotIn("left out", err)
        self.assertEqual(self.cli(["local", "out", "W-fast@1.2"])[:3], (0, 1, ["W-fast@1.2"]))
        with tempfile.TemporaryDirectory() as tmp:
            code, builds, members, err = self.cli(["grade", tmp, "W-fast", "--long"])
        self.assertEqual((code, builds), (1, 1))

    def test_malformed_waveform_is_an_error_row_and_grading_continues(self):
        bench = load_bench()
        matched = bench.units("^W-(fast|100us)@1.2$")
        self.assertEqual(len(matched), 2)
        bad, good = sorted(matched)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for uid, stim in matched.items():
                t, vdd = sample(stim, coarse=1e-7)
                rst = pin(t, vdd)
                if uid == bad:
                    rst[5] = math.nan
                unit = out / "artifacts" / bench.unit_dir(uid, bench.deck_text(stim)) / "0"
                unit.mkdir(parents=True)
                with gzip.open(unit / "wave.txt.gz", "wt") as fh:
                    fh.write("time v(vdd) v(rst_n)\n")
                    fh.writelines(f"{a!r} {b!r} {c!r}\n" for a, b, c in zip(t, vdd, rst))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(bench.grade(out, matched), 1)
            rows = json.loads((out / "results.json").read_text())["units"]
        self.assertEqual(rows[bad]["verdict"], "ERROR")
        self.assertEqual({c["verdict"] for c in rows[bad]["checks"].values()}, {"ERROR"})
        self.assertIn("non-finite", rows[bad]["detail"])
        self.assertIn(rows[good]["checks"]["P1"]["verdict"], ("PASS", "UNRESOLVED"))
        self.assertNotEqual(rows[good]["verdict"], "ERROR")

    def test_nothing_matched_and_an_unknown_local_unit_exit_2(self):
        self.assertEqual(self.cli(["submit", "out", "matches-nothing"])[:3], (2, 1, []))
        code, builds, members, err = self.cli(["local", "out", "no-such-unit"])
        self.assertEqual((code, builds, members), (2, 1, []))
        self.assertIn("python3 sim/por-supply/run.py submit", err)


if __name__ == "__main__":
    unittest.main()
