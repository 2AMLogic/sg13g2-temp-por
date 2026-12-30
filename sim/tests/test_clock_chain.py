#!/usr/bin/env python3
"""The resumed-segment chain of one clock_gen transient (issue #144)."""

import importlib.util
import tempfile
import unittest
from array import array
from pathlib import Path

SIM = Path(__file__).resolve().parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


chain = _load("clock_chain_test", SIM / "clock-gen" / "chain.py")
run = chain.run
SLOW = chain.unit("baseline_slow100ms_max")
CHECKPOINT = "* Intermediate Transient Solution\n.ic v(vdd) = 0.48\n.ic v(chop) = 0.1\n"


class SegmentDeckTests(unittest.TestCase):
    def test_the_supply_is_continuous_across_boundaries(self):
        for unit in (SLOW, run.Unit("brownout", "max")):
            cuts = [0.0, unit.ramp / 2, unit.ramp * 1.001, unit.stop]
            pieces = [chain.segment_supply(unit, a, b) for a, b in zip(cuts, cuts[1:])]
            for start, piece in zip(cuts, pieces):
                for t, v in piece:
                    self.assertAlmostEqual(v, run.supply_at(unit.supply, start + t))
            for a, b in zip(pieces, pieces[1:]):
                self.assertAlmostEqual(a[-1][1], b[0][1])

    def test_a_resumed_segment_keeps_the_circuit_and_adds_the_state(self):
        whole = run.deck(SLOW, f"{SLOW.uid}.raw").splitlines()
        part = chain.segment_deck(SLOW, 0.04, 0.05, CHECKPOINT).splitlines()

        def circuit(lines):
            end = lines.index(".control")
            return [ln for ln in lines[:end] if not ln.startswith(("Vdd ", "Vtick", "Rtick", ".ic "))]

        self.assertEqual(circuit(part), circuit(whole))
        self.assertIn("Vdd vdd 0 PWL(0 0.48 0.01 0.6)", part)
        self.assertIn("tran 1e-07 0.01 0 1e-07 uic", part)
        self.assertIn(".ic v(chop) = 0.1", part)
        self.assertIn(f"wrnodev {SLOW.uid}.ic", part)
        self.assertFalse(any(ln.startswith(("meas ", "Vtick")) for ln in part))

    def test_a_segment_may_run_another_solver_setting_only(self):
        usual = chain.segment_deck(SLOW, 0.04, 0.05, CHECKPOINT).splitlines()
        tight = chain.segment_deck(SLOW, 0.04, 0.05, CHECKPOINT, "tight").splitlines()
        self.assertEqual([b for a, b in zip(usual, tight) if a != b],
                         [f".options {run.SOLVER_VARIANTS['tight']}"])

    def test_the_last_segment_measures_and_ticks_at_its_own_time_zero(self):
        text = chain.segment_deck(SLOW, 0.09, SLOW.stop, CHECKPOINT)
        self.assertIn("meas tran m_idd AVG i(vdd) from=0.0101 to=0.0111", text)
        self.assertIn("PULSE(0 1.2 0.01108 5e-10 5e-10 0 1e-09 20000)", text)

    def test_the_first_segment_has_no_state(self):
        self.assertNotIn(".ic ", chain.segment_deck(SLOW, 0.0, 0.04, None))
        with self.assertRaises(ValueError):
            chain.segment_deck(SLOW, 0.0, 0.04, CHECKPOINT)
        with self.assertRaises(ValueError):
            chain.segment_deck(SLOW, 0.04, 0.05, None)
        with self.assertRaises(ValueError):
            chain.segment_deck(SLOW, 0.04, 0.05, "* nothing\n")

    def test_a_segment_may_not_cut_a_steady_window_or_overrun(self):
        for start, end in ((0.09, 0.1005), (0.1005, SLOW.stop), (0.09, 0.2)):
            with self.assertRaises(ValueError):
                chain.segment_deck(SLOW, start, end, CHECKPOINT)


class ChainTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name).resolve()

    def segment(self, n, start, end, resumed_from, times):
        directory = self.out / SLOW.uid / f"seg{n}"
        directory.mkdir(parents=True)
        header = (f"Title: * clock_gen {SLOW.uid}\nFlags: real\nNo. Variables: 2\nNo. Points: {len(times)}\n"
                  "Variables:\n\t0\ttime\ttime\n\t1\tv(vdd)\tvoltage\nBinary:\n")
        values = array("d", [x for t in times for x in (t, run.supply_at(SLOW.supply, start + t))])
        (directory / f"{SLOW.uid}.raw").write_bytes(header.encode() + values.tobytes())
        (directory / f"{SLOW.uid}.ic").write_text(f"{CHECKPOINT}* {n}\n")
        (directory / f"{SLOW.uid}.spice").write_text(f"deck {n}\n")
        record = {"start_s": start, "end_s": end, "from_checkpoint_sha256": resumed_from, "wall_s": 1,
                  **{k: "x" for k in chain.SAME_INPUTS},
                  **{key: chain.sha(directory / f"{SLOW.uid}.{ext}") for key, ext in
                     (("raw_sha256", "raw"), ("checkpoint_sha256", "ic"), ("deck_sha256", "spice"))}}
        run.write_json(directory / "segment.json", record)
        return record["checkpoint_sha256"]

    def test_segments_join_on_one_time_axis(self):
        first = self.segment(0, 0.0, 0.04, None, [1e-9, 0.02, 0.04])
        self.segment(1, 0.04, SLOW.stop, first, [0.0, 0.01, SLOW.stop - 0.04])
        found = chain.segments(self.out, SLOW.uid)
        self.assertEqual(chain.chain_problems(SLOW, found), [])
        raw = self.out / "joined.raw"
        boundaries = chain.join(found, SLOW.uid, raw)
        _, values, nvar = run.read_raw(raw)
        times = list(values[0::nvar])
        self.assertEqual(len(times), 5)     # the repeated boundary point is dropped
        self.assertEqual(times, sorted(set(times)))
        self.assertAlmostEqual(times[-1], SLOW.stop)
        self.assertEqual(boundaries[0]["at_s"], 0.04)
        self.assertAlmostEqual(boundaries[0]["step_v"]["v(vdd)"], 0.01 * 12)

    def test_a_broken_or_short_chain_is_not_graded_as_a_run(self):
        self.segment(0, 0.0, 0.04, None, [0.0, 0.04])
        self.segment(1, 0.04, 0.05, "another", [0.0, 0.01])
        problems = chain.chain_problems(SLOW, chain.segments(self.out, SLOW.uid))
        self.assertTrue(any("not resumed from" in p for p in problems))
        self.assertTrue(any("did not reach the stop time" in p for p in problems))
        graded = chain.grade(self.out, SLOW.uid)
        self.assertFalse(graded["completed"])
        self.assertFalse(graded["pass"])

    def test_a_changed_waveform_is_refused(self):
        self.segment(0, 0.0, 0.04, None, [0.0, 0.04])
        (self.out / SLOW.uid / "seg0" / f"{SLOW.uid}.raw").write_bytes(b"other")
        problems = chain.chain_problems(SLOW, chain.segments(self.out, SLOW.uid))
        self.assertTrue(any("not the file that was run" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
