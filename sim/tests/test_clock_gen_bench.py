"""The clock_gen feasibility bench: its committed decks, and a counting check
that rejects a missed or extra toggle."""

import contextlib
import importlib.util
import io
import json
import math
import sys
import tempfile
import unittest
from array import array
from pathlib import Path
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


def _square(t, period, first, duty=0.5, lo=0.0, hi=1.2):
    return array("d", (hi if ((x - first) % period) < duty * period else lo for x in t))


def synth(start: float, stop: float, dt: float = 20e-9, f_osc: float = 397.9e3,
          handover: float = 20e-9):
    """(time, signals) of a correct generator from a discharged rail: the
    ring starts at `start` + 0.3 us, chop toggles at every oscillator fall
    after the first, and the phases advance at every chop rise `handover`
    after it, p1 first."""
    n = int(round((stop - start) / dt)) + 1
    t = array("d", (start + k * dt for k in range(n)))
    t0 = start + 0.3e-6
    period = 1 / f_osc
    osc = array("d", (1.2 if x >= t0 and (x - t0) % period < period / 2 else 0.0 for x in t))

    def chop_at(x):
        if x < t0 + period / 2:
            return 0.0
        return 1.2 if int((x - t0 - period / 2) / period) % 2 == 0 else 0.0
    chop = array("d", (chop_at(x) for x in t))
    first_rise = t0 + period / 2

    def k(x):
        if x < first_rise + handover:
            return -1
        return int((x - first_rise - handover) / (2 * period))
    phases = [array("d", (1.2 if k(x) >= 0 and k(x) % 3 == j else 0.0 for x in t)) for j in range(3)]
    return t, {"osc": osc, "chop": chop, "p1": phases[0], "p2": phases[1],
               "p3": phases[2], "vdd": array("d", [1.2] * n)}


class CountTests(unittest.TestCase):
    def setUp(self):
        self.window = (0.11e-3, 1.11e-3)
        self.t, self.good = synth(0.0, 1.11e-3)

    def test_correct_generator_passes(self):
        v = run.count(self.t, self.good, self.window)
        self.assertTrue(v["pass"], v["problems"])
        self.assertGreaterEqual(v["periods"], 197)
        seq = v["phase_sequence"]
        self.assertEqual(set(seq), {0, 1, 2})
        self.assertTrue(all(b == (a + 1) % 3 for a, b in zip(seq, seq[1:])))
        self.assertAlmostEqual(v["chop_period_s"], 2 / 397.9e3, delta=40e-9)
        self.assertAlmostEqual(v["f_osc_hz"], 397.9e3, delta=1e3)
        self.assertAlmostEqual(v["f_chop_hz"], 397.9e3 / 2, delta=0.5e3)
        self.assertLess(v["handover_max_s"], 100e-9)

    def test_correct_generator_passes_at_a_coarser_sample_interval(self):
        t, y = synth(0.0, 1.11e-3, dt=200e-9)
        self.assertTrue(run.count(t, y, self.window)["pass"])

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
        v = run.count(self.t, self._signals(chop=chop), self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("oscillator rises" in p for p in v["problems"]), v["problems"])

    def test_extra_chop_toggle_is_rejected(self):
        chop = array("d", self.good["chop"])
        t0 = 0.11e-3 + 3 * 5e-6 + 1e-6
        k0 = next(i for i, x in enumerate(self.t) if x >= t0)
        for i in range(k0, k0 + 25):            # a 0.5 us pulse inside a low half
            chop[i] = 1.2
        v = run.count(self.t, self._signals(chop=chop), self.window)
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
        v = run.count(self.t, self._signals(p2=p2), self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("phase edges" in p for p in v["problems"]), v["problems"])
        self.assertTrue(any("phase order" in p for p in v["problems"]), v["problems"])

    def test_extra_phase_edge_is_rejected(self):
        p3 = array("d", self.good["p3"])
        t0 = 0.11e-3 + 3 * 5e-6 + 2e-6          # a 0.1 us glitch in the middle of a period
        k0 = next(i for i, x in enumerate(self.t) if x >= t0)
        for i in range(k0, k0 + 5):
            p3[i] = 1.2
        v = run.count(self.t, self._signals(p3=p3), self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("beside no chop rise" in p for p in v["problems"]), v["problems"])

    def test_wrong_phase_order_is_rejected(self):
        v = run.count(self.t, self._signals(p2=self.good["p3"], p3=self.good["p2"]), self.window)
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
        v = run.count(t, y, self.window)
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
        v = run.count(t, y, self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("phases p1,p2,p3 = (0, 0, 0)" in p for p in v["problems"]), v["problems"])

    def test_handover_late_in_the_period_is_rejected(self):
        t, y = synth(0.0, 1.11e-3, handover=2e-6)
        v = run.count(t, y, self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("beside no chop rise" in p for p in v["problems"]), v["problems"])

    def test_truncated_waveform_is_rejected(self):
        t, y = synth(0.0, 0.6e-3)
        v = run.count(t, y, self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("not the window" in p for p in v["problems"]), v["problems"])

    def test_off_rail_window_is_rejected(self):
        vdd = array("d", [1.15] * len(self.t))
        v = run.count(self.t, self._signals(vdd=vdd), self.window)
        self.assertFalse(v["pass"])
        self.assertTrue(any("VDD is" in p for p in v["problems"]), v["problems"])

    def test_stopped_clock_is_rejected(self):
        t, y = synth(0.0, 1.11e-3)
        for k in ("osc", "chop", "p1", "p2", "p3"):
            y[k] = array("d", [0.0] * len(t))
        v = run.count(t, y, self.window)
        self.assertFalse(v["pass"])
        self.assertIn("0 chop rising crossing(s) in the window", v["problems"])


class DeckTests(unittest.TestCase):
    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text, f"{name} is stale: run.py generate")

    def test_decks_start_from_the_discharged_rail_and_force_nothing(self):
        for u in run.UNITS:
            text = run.deck(u).lower()
            for card in (".ic ", ".nodeset", "nodeset "):
                self.assertNotIn(card, text, u.uid)
            self.assertIn(" uic\n", text)
            self.assertNotIn("pulse(", text.split(".control")[0].replace("pwl(", ""), u.uid)

    def test_window_is_one_millisecond_at_full_rail(self):
        for u in run.UNITS:
            lo, hi = u.window
            self.assertAlmostEqual(hi - lo, 1e-3)
            self.assertGreaterEqual(lo, u.ramp)
        for got, want in zip((u.stop for u in run.UNITS), [1.11e-3] * 2 + [101.1e-3]):
            self.assertAlmostEqual(got, want, places=12)

    def test_half_step_is_half_and_nothing_else_moves(self):
        a, b = run.deck(run.Unit("fast10us", "max")), run.deck(run.Unit("fast10us", "half"))
        self.assertIn("tran 2e-08 0.00111 0 2e-08 uic", a)
        self.assertIn("tran 1e-08 0.00111 0 1e-08 uic", b)
        self.assertEqual(a.replace("2e-08", "X").replace("fast10us_max", "U"), b.replace("1e-08", "X").replace("fast10us_half", "U"))
        a = run.deck(run.Unit("slow100ms", "max"))
        self.assertIn("tran 2e-07 0.1011 0 2e-07 uic", a)
        self.assertIn("freq_array=[1 12625000]", a)
        self.assertNotIn("Atick", run.deck(run.Unit("fast10us", "max")))

    def test_slow_ramp_tick_touches_neither_the_dut_nor_its_supply(self):
        lines = run.tick_lines(run.Unit("slow100ms", "max"))
        self.assertEqual(lines[1], "Atick win tick tick_model")
        self.assertEqual(lines[2], "Rtick tick 0 1k")
        nets = {tok for ln in lines for tok in ln.split()[1:4]}
        self.assertFalse(nets & {"vdd", "vss", "chop", "p1", "p2", "p3", "ldd", "lvss"})
        self.assertEqual(run.tick_lines(run.Unit("fast10us", "max")), [])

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

    def test_unfinished_run_is_a_failure_with_its_solver_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            u = run.Unit("fast10us", "max")
            d = out / u.uid
            d.mkdir(parents=True)
            (d / f"{u.uid}.spice").write_text("* deck\n")
            def call(cmd, cwd=None, stdout=None, stderr=None):
                stdout.write("n = 1.0e+03\ntlast = 0.00017\n")
                stderr.write('doAnalyses: TRAN:  Timestep too small; time = 0.00017, timestep = 2.5e-20: trouble with node "xdut.ro2"\ntran simulation(s) aborted\n')
                return 1
            with mock.patch.object(run.subprocess, "call", side_effect=call):
                r = run.run_local(out, u)
        self.assertFalse(r["completed"])
        self.assertIn("did not reach the stop time", r["problems"][0])
        self.assertIn("Timestep too small", r["solver_message"])
        self.assertFalse((d / "verdict.json").exists())


class RecordTests(unittest.TestCase):
    def test_record_marks_an_aborted_unit_a_failure_and_names_the_message(self):
        v = self._record()
        self.assertIn("**PARTIAL RECORD: 2 of 3 units have results; 1 passes.**", v)
        self.assertIn("| `fast10us_max` | 1 | 100000 | 120 | 397.91 | 198.95 | 1.090 | 0.045 | 1.045 | 198 | 20.0 | 20 |", v)
        self.assertIn("| `fast10us_half` | 0 | 1000 | 3 | - | - | - | - | - | - | - | - |", v)
        self.assertIn("- **`fast10us_half` did not pass:** did not reach the stop time; solver message "
                      "`doAnalyses: TRAN:  Timestep too small; time = 0.00017`", v)
        self.assertIn("over the budget by 45 nA", v)
        self.assertIn("Both steps did not pass, so there is no half-step comparison", v)
        self.assertIn("this record: ngspice-47, IHP-Open-PDK 0.3.0, `tt`)", v)
        self.assertIn("**Mismatch was not sampled**", v)

    def _record(self):
        fast = run.Unit("fast10us", "max")
        good = run.count(*synth(0.0, 1.11e-3), fast.window)
        good.update(uid=fast.uid, completed=True, points=100000, wall_s=120.5, idd_a=1.09e-6,
                    ild_a=4.5e-8, iclk_a=1.045e-6, solver_message=None, tmax_s=20e-9,
                    deck_sha256="a" * 64, netlist_sha256="b" * 64, core_netlist_sha256="c" * 64)
        bad = {"uid": "fast10us_half", "completed": False, "points": 1000, "wall_s": 3.0,
               "solver_message": "doAnalyses: TRAN:  Timestep too small; time = 0.00017",
               "problems": ["did not reach the stop time"], "idd_a": None, "ild_a": None,
               "iclk_a": None, "tmax_s": 10e-9, "deck_sha256": "d" * 64,
               "netlist_sha256": "b" * 64, "core_netlist_sha256": "c" * 64}
        return record.markdown({"fast10us_max": good, "fast10us_half": bad}, "test-id",
                               ngspice="47", pdk="0.3.0")


if __name__ == "__main__":
    unittest.main()
