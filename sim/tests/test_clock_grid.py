#!/usr/bin/env python3
"""The clock_gen grid and the real-clock core comparison (issue #90)."""

import gzip
import hashlib
import importlib.util
import io
import json
import tarfile
import tempfile
import unittest
from array import array
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SIM = Path(__file__).resolve().parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_grid_test", SIM / "clock-gen" / "run.py")
realclock = _load("realclock_test", SIM / "temp-core" / "realclock.py")
grid_record = _load("grid_record_test", SIM / "clock-gen" / "grid_record.py")
grid = _load("grid_test", SIM / "clock-gen" / "grid.py")


class GridTests(unittest.TestCase):
    def test_recorded_ro2_abort_changes_with_the_matrix_solver(self):
        record = SIM / "clock-gen" / "records" / "2026-12-30-9um-hot-rerun" / "ro2-probe.tar.gz"
        uid = "fast10us_max_bcs_125_132"
        with tarfile.open(record) as archive, tempfile.TemporaryDirectory() as tmp:
            sparse = archive.extractfile("sparse/probe.spice").read()
            klu = archive.extractfile("klu/probe.spice").read()
            original = record.parents[1] / "2026-12-29-9um-counter-points" / "decks.tar.gz"
            with tarfile.open(original) as decks:
                grid_deck = decks.extractfile(f"{uid}.spice").read()
            self.assertEqual(sparse.partition(b".control")[0], grid_deck.partition(b".control")[0])
            option = next(line for line in sparse.splitlines() if line.startswith(b".options "))
            self.assertEqual(sparse.replace(option, option + b" klu", 1), klu)
            self.assertIn(b"Timestep too small", archive.extractfile("sparse/stderr.txt").read())
            self.assertEqual(archive.extractfile("klu/stderr.txt").read(), b"")
            traces = {}
            for solver in ("sparse", "klu"):
                raw = Path(tmp) / f"{solver}.raw"
                raw.write_bytes(archive.extractfile(f"{solver}/probe.raw").read())
                transcript = archive.extractfile(f"{solver}/stdout.txt").read().decode()
                self.assertEqual(run.identity_problems(uid, transcript, raw), [])
                names, values, nvar = run.read_raw(raw, title=f"* clock_gen {uid}")
                traces[solver] = run.column(names, values, nvar, "v(xdut.ro2)")
        abort = traces["sparse"][0][-1]
        self.assertAlmostEqual(abort * 1e6, 17.5155, places=4)
        time, ro2 = traces["klu"]
        self.assertAlmostEqual(time[-1] * 1e6, 25.0)
        rises, falls = run.crossings(time, ro2, 1.32 / 2)
        first_fall = next(edge for edge in falls if edge > abort)
        self.assertTrue(any(edge > first_fall for edge in rises))

    def test_each_waveform_has_99_distinct_points(self):
        for wave in run.WAVES:
            units = run.grid_units(wave)
            self.assertEqual(len(units), 99)
            self.assertEqual(len({(u.corner, u.temp, u.vdd) for u in units}), 99)
        uids = [u.uid for u in run.KNOWN_UNITS]
        self.assertEqual(len(uids), len(set(uids)))

    def test_hot_corner_timing_reruns_cover_every_steady_window(self):
        for wave in ("fast10us", "brownout"):
            grid_points = [u for u in run.grid_units(wave) if u.corner in ("ff", "bcs") and u.temp == 125]
            units = [u for u in run.FULL_WINDOW_UNITS if u.wave == wave]
            self.assertEqual([u._replace(variant="full") for u in units], grid_points)
            for u in units:
                with self.subTest(unit=u.uid):
                    self.assertIn(u, run.KNOWN_UNITS)
                    self.assertEqual(u.tmax, u.tick_s)
                    self.assertIn(f"tran {u.tick_s:g} {u.stop:.9g} 0 {u.tick_s:g} uic", run.deck(u))
                    span = run.run_inputs(u, run.netlist_text(u))["timing_span_s"]
                    self.assertTrue(all(span >= hi - lo for lo, hi in u.windows.values()))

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


class GridRecordTests(unittest.TestCase):
    def setUp(self):
        self.out = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.object(grid_record, "HERE", self.out))
        self.fast = run.grid_units("fast10us")[0]
        self.brown = run.grid_units("brownout")[0]

    def job(self, unit, name, timestamp, result=None, *, returned=True, error=None):
        out = self.out / unit.wave / name
        out.mkdir(parents=True)
        run.write_json(out / "request.json", {"decks": [{"id": unit.uid}]})
        report = {"environment": {"remote": {"client_submitted_at": timestamp, "job_id": name}},
                  "units": [{"id": unit.uid}] if returned else []}
        if error:
            report["error"] = {"code": error}
        run.write_json(out / "report.json", report)
        if result is not None:
            path = out / unit.uid
            path.mkdir()
            run.write_json(path / "result.json", result)
            run.write_json(path / "verdict.json", {"pass": result["completed"]})
            (path / f"{unit.uid}.spice").write_text(f"* {name}")
            (path / "stdout.txt").write_text(f"stdout from {name}")

    def test_full_window_report_shows_each_brownout_window_and_cost(self):
        unit = next(u for u in run.FULL_WINDOW_UNITS if u.wave == "brownout")
        timing = {"window_resolved": True, "window_max_gap_s": 0.5e-9,
                  "worst_overlap_s": 0.0, "worst_dead_s": 3.1e-9}
        result = {"completed": True, "pass": True, "wall_s": 123.0, "raw_bytes": 1000000,
                  "timing": {"predip": timing, "recovered": {**timing, "observed_overlap_s": 1.2e-9}}}
        lines = grid_record.full_window_timing({unit.uid: result}, [], {})
        self.assertIn(f"| `{unit.uid}` | yes | predip | yes | 0.500 | 0.000 | 3.100 | none observed | 123.0 | 1000000 |", lines)
        self.assertIn(f"| `{unit.uid}` | yes | recovered | yes | 0.500 | 1.200 | 3.100 | overlap | 123.0 | 1000000 |", lines)

    def test_grid_comparison_identifies_each_lost_or_unmeasured_pass(self):
        a, b, c = run.grid_units("fast10us")[:3]
        before = {u.uid: {"pass": True} for u in (a, b, c)}
        after = {a.uid: {"pass": False, "completed": False, "solver_message": "Timestep too small"},
                 b.uid: {"pass": True}}
        lines = "\n".join(grid_record.compare_counting(before, after))
        self.assertIn("This run graded 2 of 99 points (1 passed counting) and the baseline "
                      "3 of 99 (3 passed). Graded on both: 2.", lines)
        self.assertIn("Baseline passes not graded now: 1.", lines)
        self.assertIn("counting went from 2 to 1 of 2", lines)
        self.assertNotIn("of 99 to", lines)
        self.assertIn(f"`{a.uid}`", lines)
        self.assertIn("Timestep too small", lines)
        self.assertNotIn(c.uid, lines)
        self.assertNotIn(b.uid, lines)

    def test_grid_comparison_makes_no_claim_for_an_absent_waveform(self):
        fast = run.grid_units("fast10us")[:3]
        brown = run.grid_units("brownout")
        before = {u.uid: {"pass": True, "completed": True} for u in (*fast, *brown)}
        after = {u.uid: {"pass": True, "completed": True} for u in brown}
        lines = "\n".join(grid_record.compare_counting(before, after))
        self.assertIn("**`fast10us`**: no point is graded on both sides, so no comparison is made. "
                      "This run graded 0 of 99 points (0 passed counting) and the baseline "
                      "3 of 99 (3 passed).", lines)
        self.assertIn("**`brownout`** went from 99 of 99 to 99 of 99", lines)
        self.assertNotIn("coverage gap", lines)
        for u in fast:
            self.assertNotIn(u.uid, lines)

    def test_grid_comparison_ignores_points_the_baseline_did_not_grade(self):
        a, b, c = run.grid_units("brownout")[:3]
        passed = {"pass": True, "completed": True}
        disjoint = "\n".join(grid_record.compare_counting({a.uid: passed}, {b.uid: passed, c.uid: passed}))
        self.assertIn("**`brownout`**: no point is graded on both sides", disjoint)
        self.assertNotIn("counting went from", disjoint)
        overlapping = "\n".join(grid_record.compare_counting(
            {a.uid: passed}, {a.uid: passed, b.uid: passed}))
        self.assertIn("counting went from 1 to 1 of 1.", overlapping)
        self.assertIn("New passes not graded on the baseline: 1.", overlapping)

    def test_grid_comparison_reports_lost_convergence_of_a_failing_point(self):
        a, b = run.grid_units("brownout")[:2]
        miss = [{"what": "dead_time", "value_s": 8e-9}]
        before = {a.uid: {"pass": False, "completed": True, "problems": ["overlap"]},
                  b.uid: {"pass": True, "completed": True}}
        after = {a.uid: {"pass": False, "completed": False, "solver_message": "Timestep too small"},
                 b.uid: {"pass": True, "completed": True, "misses": miss}}
        lines = "\n".join(grid_record.compare_counting(before, after))
        self.assertIn(f"`{a.uid}`: convergence loss. Now: did not finish: Timestep too small", lines)
        self.assertIn("Of 1 points finished in both, 0 had a dead-time miss before and 1 have one now.", lines)

    def test_grid_comparison_separates_coverage_gaps_from_solver_aborts(self):
        absent, aborted, cut = run.grid_units("fast10us")[:3]
        before = {u.uid: {"pass": True, "completed": True} for u in (absent, aborted, cut)}
        after = {aborted.uid: {"pass": False, "completed": False,
                               "solver_message": "doAnalyses: TRAN:  Timestep too small"},
                 cut.uid: {"pass": False, "completed": False,
                           "solver_message": "no solver message in stderr"}}
        lines = "\n".join(grid_record.compare_counting(before, after))
        self.assertIn(f"`{aborted.uid}`: convergence loss.", lines)
        self.assertIn(f"`{cut.uid}`: coverage gap.", lines)
        self.assertNotIn(f"`{cut.uid}`: convergence loss", lines)
        self.assertNotIn(absent.uid, lines)  # never graded: counted, not listed
        self.assertIn("fail in the solver now: 1.", lines)
        self.assertIn("no finished run or solver failure now: 1.", lines)

    def test_submission_allocates_after_the_highest_existing_job_number(self):
        for name in ("job0", "job9r1", "job10"):
            (self.out / self.fast.wave / name).mkdir(parents=True)
        with patch.object(grid.run, "submit", return_value=0) as submit:
            self.assertEqual(grid.submit(self.out, self.fast.wave, f"^{self.fast.uid}$"), 0)
        self.assertEqual(submit.call_args.args[0].name, "job11")

    def test_each_whole_window_deck_is_its_own_job(self):
        wave = run.FULL_WINDOW_UNITS[0].wave
        units = [u for u in run.FULL_WINDOW_UNITS if u.wave == wave]
        with patch.object(grid.run, "submit", return_value=0) as submit:
            self.assertEqual(grid.submit(self.out, wave, full_window=True), 0)
        self.assertEqual(sorted(u.uid for c in submit.call_args_list for u in c.kwargs["candidates"]),
                         sorted(u.uid for u in units))
        self.assertEqual({len(c.kwargs["candidates"]) for c in submit.call_args_list}, {1})

    def test_submit_only_is_recognised_before_the_positionals(self):
        with patch.object(grid, "submit", return_value=0) as submit:
            self.assertEqual(grid.main(["submit", "--submit-only", str(self.out), self.fast.wave]), 0)
        self.assertEqual(submit.call_args.args[1], self.fast.wave)
        self.assertTrue(submit.call_args.kwargs["submit_only"])

    def test_detached_grid_saves_receipt_separately_from_collectable_report(self):
        for verb, unit in (("submit", self.fast), ("timing", run.FULL_WINDOW_UNITS[0])):
            with self.subTest(verb=verb), patch.object(grid.run.subprocess, "call", return_value=0) as klt:
                self.assertEqual(grid.main([verb, str(self.out), unit.wave, f"^{unit.uid}$", "--submit-only"]), 0)
                cmd = klt.call_args.args[0]
                job = Path(cmd[2]).parent
                self.assertIn("--submit-only", cmd)
                self.assertEqual(cmd[cmd.index("--report-out") + 1], str(job / "receipt.json"))
                self.assertEqual(run.requested_units(job), [unit.uid])
                (job / "receipt.json").write_text('{"status":"submitted","job_id":"klt-sim-example"}')
        with patch.object(grid.run, "collect") as grade:
            self.assertEqual(grid.collect(self.out), 0)
            grade.assert_not_called()

    def test_collectors_and_recorder_find_the_same_jobs(self):
        out = self.out / "campaign"
        for name in ("slow100ms/job2", "fast10us/job10", "fast10us/job1", "job3"):  # job3 is a flat probe tree
            (out / name).mkdir(parents=True)
            run.write_json(out / name / "request.json", {"decks": [{"id": self.fast.uid}]})
        (out / "fast10us/job4").mkdir()
        for name in ("fast10us/job1", "fast10us/job10", "fast10us/job4"):  # slow100ms/job2 is pending
            run.write_json(out / name / "report.json", {"units": []})
        expected = [out / name for name in ("fast10us/job1", "fast10us/job10", "slow100ms/job2")]
        self.assertEqual(grid.job_dirs(out), expected)
        self.assertEqual(slowramp.job_dirs(out), expected)
        with patch.object(grid_record, "job_summary", wraps=grid_record.job_summary) as summary:
            grid_record.write_record(out, "layout")
        self.assertEqual([(c.args[0], c.args[3]) for c in summary.call_args_list],
                         [("fast10us-job1", True), ("fast10us-job10", True), ("slow100ms-job2", False)])

    def test_writes_latest_retry_and_preserves_both_attempts(self):
        self.job(self.fast, "job9", "2026-12-29T01:00:00Z",
                 {"completed": True, "uid": self.fast.uid, "solver": "method=gear", "netlist_sha256": "a" * 64})
        self.job(self.fast, "job10", "2026-12-29T02:00:00Z",
                 {"completed": False, "uid": self.fast.uid, "solver": "method=trap", "netlist_sha256": "b" * 64,
                  "solver_message": "timeout"})
        grid_record.write_record(self.out, "test")
        directory = self.out / "records/test"
        chosen = json.loads(gzip.decompress((directory / "units.json.gz").read_bytes()))
        self.assertEqual(chosen[self.fast.uid]["attempt"], "fast10us-job10")
        self.assertFalse(chosen[self.fast.uid]["pass"])
        retries = json.loads(gzip.decompress((directory / "retries.json.gz").read_bytes()))[self.fast.uid]
        self.assertEqual({r["attempt"]: r["pass"] for r in retries}, {"fast10us-job9": True, "fast10us-job10": False})
        for file, suffix in (("decks.tar.gz", ".spice"), ("logs.tar.gz", ".stdout.txt")):
            with tarfile.open(directory / file) as archive:
                self.assertEqual(set(archive.getnames()), {f"fast10us-job{i}/{self.fast.uid}{suffix}" for i in (9, 10)})
        text = directory.with_suffix(".md").read_text()
        for option in ("method=gear", "method=trap"):
            self.assertIn(option, text)
        for digest in ("a" * 64, "b" * 64):
            self.assertIn(digest, text)
        self.assertNotIn(run.SOLVER, text)

    def test_job_summary_and_bundle_come_from_one_read_of_the_report(self):
        self.job(self.fast, "job9", "2026-12-29T01:00:00Z", {"completed": True, "uid": self.fast.uid})
        report = self.out / self.fast.wave / "job9" / "report.json"
        original = report.read_bytes()
        read_bytes, read_text = Path.read_bytes, Path.read_text

        def replacing(read):
            def wrapper(path, *args, **kwargs):
                data = read(path, *args, **kwargs)
                if path == report:
                    path.write_text(json.dumps({"error": {"code": "replaced"}, "units": []}))
                return data
            return wrapper

        with patch.object(Path, "read_bytes", replacing(read_bytes)), \
                patch.object(Path, "read_text", replacing(read_text)):
            grid_record.write_record(self.out, "replaced")
        directory = self.out / "records/replaced"
        self.assertEqual(gzip.decompress((directory / "fast10us-job9.report.json.gz").read_bytes()), original)
        self.assertIn("| fast10us-job9 | job9 | 1 | - | - | fleet report returned |",
                      directory.with_suffix(".md").read_text())

    def test_unordered_or_uncollected_retry_does_not_display_older_grade(self):
        old = {"tag": "fast10us-job9", "submitted_at": "2026-12-29T01:00:00Z", "returned": [self.fast.uid]}
        for stamp, expected in (
            (None, "ambiguous retry order"),
            (old["submitted_at"], "ambiguous retry order"),
            ("2026-12-29T02:00:00Z", "fleet unit returned, grade not collected"),
        ):
            with self.subTest(stamp=stamp):
                new = {"tag": "fast10us-job10", "submitted_at": stamp, "returned": [self.fast.uid]}
                collected = [{"attempt": old["tag"], "pass": True}]
                results, retries, ambiguous = grid_record.select_attempts({self.fast.uid: collected}, [old, new])
                self.assertEqual(len(retries[self.fast.uid]), 2)
                self.assertNotIn(self.fast.uid, results)
                self.assertIn(expected, grid_record.missing_reason(self.fast.uid, [old, new], ambiguous))

    def test_missing_waveforms_use_their_own_submission_state(self):
        self.job(self.fast, "job9", None, {"completed": True, "uid": self.fast.uid})
        for returned, expected in ((False, "Requested 1 of 99 points. No fleet unit returned."),
                                   (True, "Fleet units returned for 1 of 99 points. Grades remain uncollected.")):
            with self.subTest(returned=returned):
                self.job(self.brown, f"job{int(returned)}", None, returned=returned,
                         error=None if returned else "batch_no_capacity")
                grid_record.write_record(self.out, f"missing-{returned}")
                text = (self.out / "records" / f"missing-{returned}.md").read_text()
                brown, slow = text.split("## `brownout`")[1].split("## `slow100ms`")
                self.assertIn(expected, brown)
                self.assertNotIn("Timestep too small", brown)
                self.assertIn("No grid units were requested", slow)
                self.assertIn("Timestep too small", slow)

    def test_timing_misses_are_visible_with_incomplete_coverage(self):
        missed = {"completed": True, "pass": False, "n_problems": 1, "f_chop_hz": 124000,
                  "problems": ["no resolved handover for p3 -> p1"],
                  "misses": [{"what": "dead_time", "value_s": 7.81e-9}]}
        other = {**missed, "misses": [{"what": "current", "value_a": 1.1e-6}]}
        results = {self.fast.uid: missed, run.grid_units("fast10us")[1].uid: other}
        text = "\n".join(grid_record.summary("fast10us", results, [], {}))
        self.assertIn("Incomplete handover coverage accounts for 2", text)
        self.assertIn("1 had observed dead time above 5 ns", text)
        self.assertIn("no resolved handover for p3 -> p1; dead_time 7.81 ns", text)


class RealClockFleetTests(unittest.TestCase):
    @staticmethod
    def raw_bytes(uid, *, rotation=(0, 1, 2), stop=None, freeze_chop=False):
        step = 20e-9
        stop_index = round(realclock.STOP_S / step)
        samples = array("d")
        for i in range(stop_index + 1):
            # Offset from the sample grid origin, and end midway through p2.
            clock_index = min(i, stop) if stop is not None else i
            within = (i + 175) % 250
            phase = rotation[((clock_index + 175) // 250) % 3]
            chop = 1.2 if within < 125 and (not freeze_chop or stop is None or i <= stop) else 0.0
            phases = [1.2 if phase == j else 0.0 for j in range(3)]
            samples.extend((i * step, 0.5, 0.6, chop, *phases, 1.2, -3e-6))
        variables = "\n".join(f"{i} {name} voltage" for i, name in enumerate(("time", *realclock.SAVED)))
        return (f"Title: * realclock {uid}\nNo. Variables: 9\nNo. Points: {stop_index + 1}\n"
                f"Variables:\n{variables}\nBinary:\n").encode() + samples.tobytes()

    def setUp(self):
        self.out = Path(self.enterContext(tempfile.TemporaryDirectory())) / "realclock"
        with patch.object(realclock.subprocess, "call", return_value=0):
            self.assertEqual(realclock.submit(self.out), 0)
        self.report = {"units": []}
        for uid in ("real", "matched", "real_selft0", "matched_selft0"):
            name = f"{uid}.raw"
            deck = self.out / "decks" / f"{uid}.spice"
            self.report["units"].append({"id": uid, "status": "pass", "exit_code": 0, "timed_out": False,
                                         "deck_sha256": run.sha256_of(deck), "outputs": [f"{uid}/{name}"]})
            path = self.out / "artifacts" / uid / name
            path.parent.mkdir(parents=True)
            path.write_bytes(self.raw_bytes(uid))

    def results(self):
        run.write_json(self.out / "report.json", self.report)
        return realclock.results(self.out)

    def test_invalid_default_runs_use_fallback_or_are_unmeasured(self):
        original = self.report["units"][0]
        name = f"{original['id']}.raw"
        raw = self.out / "artifacts" / "real" / name
        invalid = [
            {"timed_out": True},
            {"status": "error"},
            {"exit_code": None},
            {"deck_sha256": "0" * 64},
            {"outputs": [], "missing_outputs": [name]},
            {"missing_outputs": [name]},
            {"output_sha256": {name: "0" * 64}},
        ]
        for change in invalid:
            with self.subTest(change=change):
                self.report["units"][0] = {**original, **change}
                found = self.results()
                self.assertIn("problem", found["real"])
                self.assertNotIn("ptat_v", found["real"])
                self.assertEqual(realclock.compare(found)["matched"]["model"], "selft0")
        self.report["units"][0] = original
        raw.write_bytes(self.raw_bytes("matched"))
        found = self.results()
        self.assertIn("expected '* realclock real'", found["real"]["problem"])
        self.assertEqual(realclock.compare(found)["matched"]["model"], "selft0")
        self.report["units"][2]["status"] = "fail"
        run.write_json(self.out / "report.json", self.report)
        with redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(realclock.main(["check", str(self.out)]), 0)
        self.assertIsNone(json.loads(stdout.getvalue())["compare"]["matched"])

    def test_verifies_chop_and_rotation_through_final_partial_sequence(self):
        raw = self.out / "artifacts/real/real.raw"
        result = realclock.reduce(raw, "real")
        self.assertAlmostEqual(result["chop_period_s"], 5e-6)
        self.assertAlmostEqual(result["window_s"][1] - result["window_s"][0], 8 * 15e-6)
        self.assertAlmostEqual(result["ptat_v"], 0.5)
        self.assertAlmostEqual(result["verified_through_s"], realclock.STOP_S)
        self.assertEqual(result["verified_chop_rises"], 3 * (2 * realclock.SEQS) + 2)
        cases = (
            ({"rotation": (0, -1, -1), "stop": 17000}, "expected p3 to hand over to p1"),
            ({"rotation": (0, 2, 1)}, "expected .* to hand over"),
            ({"stop": 50300}, "expected p1 to hand over to p2"),
            ({"stop": 50300, "freeze_chop": True}, "chop stopped cycling"),
        )
        for options, problem in cases:
            with self.subTest(options=options):
                raw.write_bytes(self.raw_bytes("real", **options))
                with self.assertRaisesRegex(ValueError, problem):
                    realclock.reduce(raw, "real")

    def test_source_hashes_come_from_the_submitted_deck_inputs(self):
        before = self.results()
        changed = {name: self.out / f"{name}.spice" for name in realclock.NETLISTS}
        for name, path in changed.items():
            path.write_text(f"* replacement {name}")
        with patch.object(realclock, "NETLISTS", changed):
            after = self.results()
            self.assertEqual(after, before)
            text = realclock.markdown(after, "test", self.report)
            for digest in after["real"]["inputs"]["source_netlists"].values():
                self.assertIn(digest, text)
        path = self.out / "decks/matched.spice"
        path.write_text(path.read_text().replace("method=gear", "method=trap"))
        self.report["units"][1]["deck_sha256"] = run.sha256_of(path)
        self.assertIn("changed since submit", self.results()["matched"]["problem"])

        (self.out / "sources.json").unlink()
        found = self.results()
        self.assertEqual(realclock.compare(found)["matched"]["model"], "selft0")
        text = realclock.markdown(found, "test", self.report)
        self.assertIn("source SHA-256 unavailable", text)
        self.assertIn("mixed inputs", text)
        self.assertIn("method=trap", text)

    def test_archived_waveforms_reproduce_the_record_without_using_saved_averages(self):
        self.report["environment"] = {"remote": {"job_id": "graded-job", "runner_klt_version": "graded"}}
        expected = self.results()
        report_path = self.out / "report.json"
        report_bytes = report_path.read_text().encode("utf-8-sig")
        report_path.write_bytes(report_bytes)
        origin = realclock.provenance(self.out, expected, self.report)
        document = realclock.markdown(expected, "replay", self.report, origin)
        reads = []

        def replacing(method):
            def read(path, *args, **kwargs):
                contents = method(path, *args, **kwargs)
                if path == report_path:
                    reads.append(path)
                    path.write_text('{"units": []}')
                return contents
            return read

        with (patch.object(realclock, "HERE", self.out),
              patch.object(Path, "read_bytes", replacing(Path.read_bytes)),
              patch.object(Path, "read_text", replacing(Path.read_text))):
            realclock.write_record(self.out, "replay")
        archive = self.out / "records" / "replay"
        self.assertEqual(len(reads), 1)
        self.assertEqual(gzip.decompress((archive / "report.json.gz").read_bytes()), report_bytes)
        self.assertEqual(json.loads(gzip.decompress((archive / "provenance.json.gz").read_bytes())), origin)
        self.assertEqual((self.out / "records" / "replay.md").read_text(), document)
        self.assertEqual(json.loads(gzip.decompress((archive / "results.json.gz").read_bytes())), expected)
        (archive / "results.json.gz").unlink()
        scratch = self.out / "scratch"
        scratch.mkdir()
        alias = self.out / "tmp"
        alias.symlink_to(scratch, target_is_directory=True)
        with patch.object(tempfile, "tempdir", str(alias)):
            self.assertEqual(realclock.check(archive), expected)
        (archive / "real.raw.gz").unlink()
        self.assertEqual(realclock.compare(realclock.check(archive))["matched"]["model"], "selft0")

    def test_report_without_raw_digests_verifies_against_the_collected_unit_json(self):
        for unit in self.report["units"]:
            art = self.out / "artifacts" / unit["id"]
            name = f"{unit['id']}.raw"
            run.write_json(art / "unit.json", {"result": unit, "output_sha256": {name: run.sha256_of(art / name)}})
            unit.pop("output_sha256", None)
        found = self.results()
        for uid, r in found.items():
            self.assertNotIn("problem", r)
            self.assertEqual(r["raw_sha256"], run.sha256_of(self.out / "artifacts" / uid / f"{uid}.raw"))
        lines = realclock.provenance_lines(realclock.provenance(self.out, found, self.report))
        self.assertTrue(any("carries none" in ln and "unit.json" in ln for ln in lines), lines)
        raw = self.out / "artifacts/real/real.raw"
        data = bytearray(raw.read_bytes())
        data[-1] ^= 1
        raw.write_bytes(data)
        self.assertIn("does not match", self.results()["real"]["problem"])
        raw.write_bytes(self.raw_bytes("real"))
        unit = json.loads((self.out / "artifacts/real/unit.json").read_text())
        unit["result"]["deck_sha256"] = "0" * 64
        run.write_json(self.out / "artifacts/real/unit.json", unit)
        found = self.results()
        self.assertIn("names real with deck", found["real"]["problem"])
        self.assertNotIn("raw_sha256", found["real"])

    def test_recovered_fleet_waveforms_verify_and_agree_with_the_local_repeat(self):
        archive = SIM / "temp-core" / "records" / "2026-12-29-tt-real-clock-fleet"
        fleet = realclock.check(archive)
        local = realclock.check(SIM / "temp-core" / "records" / "2026-12-29-tt-real-clock-local")
        for uid in realclock.UIDS:
            self.assertNotIn("problem", fleet[uid])
            unit = json.loads(gzip.decompress((archive / f"{uid}.unit.json.gz").read_bytes()))
            self.assertEqual(fleet[uid]["raw_sha256"], unit["output_sha256"][f"{uid}.raw"])
            self.assertEqual(unit["result"]["deck_sha256"],
                             hashlib.sha256(gzip.decompress((archive / f"{uid}.spice.gz").read_bytes())).hexdigest())
            for key in ("ptat_v", "ctat_v", "verified_chop_rises"):
                self.assertAlmostEqual(fleet[uid][key], local[uid][key], places=9)
        self.assertTrue(realclock.compare(fleet)["matched"]["within"])
        origin = json.loads(gzip.decompress((archive / "provenance.json.gz").read_bytes()))
        lines = realclock.provenance_lines(origin)
        self.assertEqual(origin["job_id"], "klt-sim-9333c5551bb7")
        self.assertTrue(any("inside the job's launch-to-completion window" in ln for ln in lines), lines)
        self.assertTrue(all(d is None for d in origin["report_digests"].values()))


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
        a = {"ptat_v": 0.5, "ctat_v": 0.6, "verified_chop_rises": 49,
             "verified_through_s": realclock.STOP_S,
             "inputs": {"solver": "gear", "embedded_netlists": {"ptat_ctat_core": "core", "por_vref": "ref"}}}
        b = {**a, "ptat_v": 0.5009}
        c = realclock.compare({"real_selft0": a, "matched_selft0": b})
        self.assertTrue(c["matched"]["within"])
        self.assertEqual(c["matched"]["model"], "selft0")
        self.assertIsNone(c["nominal"])
        c = realclock.compare({"real": a, "matched": {**a, "ctat_v": 0.6011}})
        self.assertFalse(c["matched"]["within"])

    def test_historical_manifest_identifies_decks_and_legacy_averages_are_unverified(self):
        archive = SIM / "temp-core" / "records" / "2026-12-29-tt-real-clock"

        def read(name):
            return json.loads(gzip.decompress((archive / f"{name}.json.gz").read_bytes()))

        sources = read("sources")
        report = read("report")
        self.assertEqual(set(sources), {unit["id"] for unit in report["units"]})
        for unit in report["units"]:
            uid = unit["id"]
            digest = hashlib.sha256(gzip.decompress((archive / f"{uid}.spice.gz").read_bytes())).hexdigest()
            self.assertEqual(sources[uid]["deck_sha256"], digest)
            self.assertEqual(unit["deck_sha256"], digest)
        legacy = read("results")
        self.assertIsNone(realclock.compare(legacy)["matched"])
        self.assertIn("NOT MEASURED", realclock.markdown(legacy, "historical", report))

    def test_local_submission_uses_two_workers_and_the_same_decks_as_batch(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(realclock.subprocess, "call", return_value=0) as invoke:
            out = Path(tmp) / "run"
            self.assertEqual(realclock.main(["local", str(out)]), 0)
            request = json.loads((out / "request.json").read_bytes())
            self.assertEqual(request["backend"], "local-parallel")
            self.assertEqual(request["options"]["max_workers"], 2)
            self.assertNotIn("--wait-for-capacity", invoke.call_args.args[0])
            for unit in request["decks"]:
                self.assertEqual((out / unit["deck"]).read_text(), realclock.deck(unit["id"]))




# ---------------------------------------------------------------------------
# The slow-ramp solver variants and the phase-overlap probes (issue #90, follow-ups 2 and 3)
# ---------------------------------------------------------------------------

slowramp = _load("slowramp_test", SIM / "clock-gen" / "slowramp.py")
overlap = _load("overlap_test", SIM / "clock-gen" / "overlap.py")


def raw_bytes(title, signals, t, columns):
    """An ngspice binary raw file: `signals` names, `t` times, `columns` one array per signal."""
    variables = "\n".join(f"{i} {name} voltage" for i, name in enumerate(("time", *signals)))
    samples = array("d")
    for i, when in enumerate(t):
        samples.append(when)
        for col in columns:
            samples.append(col[i])
    return (f"Title: {title}\nDate: Tue Dec 29 02:48:33  2026\nPlotname: Transient Analysis\nFlags: real\n"
            f"No. Variables: {len(signals) + 1}\nNo. Points: {len(t)}\nVariables:\n{variables}\nBinary:\n").encode() + samples.tobytes()


def square(t, edges, lo=0.0, hi=1.2):
    """A piecewise-constant signal: `lo`, alternating with `hi` from each edge time on."""
    out, level, k = array("d"), lo, 0
    edges = sorted(edges)
    for when in t:
        while k < len(edges) and edges[k] <= when:
            level = hi if level == lo else lo
            k += 1
        out.append(level)
    return out


def options_of(text: str) -> str:
    return next(ln[len(".options "):] for ln in text.splitlines() if ln.startswith(".options "))


def without_options(text: str) -> list[str]:
    """The deck minus its `.options` line, its save/write lists and its title comments."""
    return [ln for ln in text.splitlines() if not ln.startswith((".options", "save ", "write ", "* clock_gen"))]


class SlowRampTests(unittest.TestCase):
    def test_variants_change_only_the_options_line(self):
        base_slow = run.deck(run.Unit("slow100ms", "max", "baseline"))
        base_fast = run.deck(run.Unit("fast10us", "max", "baseline", "tt", 27, 1.2, run.GRID_HOLD_S))
        self.assertEqual(options_of(base_slow), run.SOLVER)
        for variant, solver in run.SOLVER_VARIANTS.items():
            with self.subTest(variant=variant):
                slow = run.deck(run.Unit("slow100ms", "max", variant))
                self.assertEqual(options_of(slow), solver)
                self.assertEqual(without_options(slow), without_options(base_slow))
                self.assertEqual(slow.count(".options"), 1)
                if variant != "probe":
                    fast = run.deck(run.Unit("fast10us", "max", variant, "tt", 27, 1.2, run.GRID_HOLD_S))
                    self.assertEqual(options_of(fast), solver)
                    self.assertEqual(without_options(fast), without_options(base_fast))
        probe = run.deck(run.Unit("slow100ms", "max", "probe"))
        self.assertIn("v(xdut.ro2)", probe.split("save ", 1)[1].splitlines()[0])
        self.assertIn("v(xdut.ro2)", probe.split("write ", 1)[1].splitlines()[0])
        self.assertNotIn("v(xdut.ro2)", base_slow)
        self.assertEqual(len(run.SOLVER_VARIANTS), 9)
        self.assertEqual(run.SOLVER_VARIANTS["probe"], run.SOLVER)
        self.assertEqual(len({s for s in run.SOLVER_VARIANTS.values()}), len(run.SOLVER_VARIANTS) - 1)
        for variant in ("itl4", "tight", "cshunt13", "loose", "gmin", "trtol", "lvltim"):
            self.assertNotEqual(run.SOLVER_VARIANTS[variant], run.SOLVER, variant)

    def test_the_controls_are_the_grid_s_typical_fast_ramp_point(self):
        control = run.Unit("fast10us", "max", "itl4", "tt", 27, 1.2, run.GRID_HOLD_S)
        grid_point = next(u for u in run.grid_units("fast10us") if (u.corner, u.temp, u.vdd) == ("tt", 27, 1.2))
        self.assertEqual(grid_point.uid, "fast10us_max_tt_27_120")
        for attr in ("supply", "stop", "windows", "tmax", "tick_s", "hold_s", "ramp"):
            self.assertEqual(getattr(control, attr), getattr(grid_point, attr), attr)
        slow = run.Unit("slow100ms", "max", "baseline")
        self.assertEqual(slow.uid, "baseline_slow100ms_max")
        self.assertEqual((slow.stop, slow.tmax, slow.hold_s), (run.Unit("slow100ms", "max").stop, run.SLOW_STEPS["max"], None))
        self.assertEqual(tuple(u.uid for u in run.OVERLAP_UNITS),
                         ("latches_fast10us_max_ff_125_120", "latches_fast10us_max_tt_27_120"))
        self.assertTrue(set(run.SLOW_RAMP_UNITS + run.OVERLAP_UNITS) <= set(run.KNOWN_UNITS))
        self.assertEqual(len(run.SLOW_RAMP_UNITS), 17)
        self.assertNotIn("latches_slow100ms_max", {u.uid for u in run.SLOW_RAMP_UNITS})
        deck = run.deck(run.OVERLAP_UNITS[0])
        self.assertIn(".temp 125", deck)
        self.assertIn("v(xdut.R1Mb)", deck.split("save ", 1)[1].splitlines()[0])
        self.assertEqual(options_of(deck), run.SOLVER)

    def test_moves_reports_deltas_within_the_declared_tolerances(self):
        base = {"completed": True, "pass": True, "f_osc_hz": 380e3, "iclk_a": 1.1e-6,
                "timing": {"steady": {"worst_overlap_s": 0.0, "worst_dead_s": 4.0e-9, "observed_overlap_s": 0.0,
                                      "observed_dead_s": 4.0e-9}}}
        same = {**base, "f_osc_hz": 380e3 * 1.005, "iclk_a": 1.1e-6 * 1.01}
        moved = {**base, "f_osc_hz": 380e3 * 0.95}
        timing = {**base, "timing": {"steady": {"worst_overlap_s": 0.0, "worst_dead_s": 4.5e-9}}}
        failed = {**base, "pass": False}
        self.assertTrue(slowramp.moves(same, base)["within"])
        self.assertFalse(slowramp.moves(moved, base)["within"])
        self.assertIsNone(slowramp.moves(failed, base)["within"])
        self.assertIsNone(slowramp.moves(None, base)["within"])
        m = slowramp.moves(timing, base)
        self.assertAlmostEqual(m["dead_delta_s"], 0.5e-9)
        self.assertFalse(m["within"])
        self.assertTrue(slowramp.moves(base, base)["within"])
        self.assertEqual(slowramp.moves({}, base)["f_rel"], None)

    def test_slow_outcome_names_how_the_unit_ended(self):
        u = run.Unit("slow100ms", "max", "baseline")
        aborted = {"wave": "slow100ms", "step": "max", "variant": "baseline", "tlast": 0.0424934,
                   "completed": False, "exit": 1, "solver_message": "Timestep too small", "wall_s": 592, "points": 472512}
        o = slowramp.slow_outcome(aborted)
        self.assertEqual(o["state"], "aborted")
        self.assertAlmostEqual(o["vdd_v"], run.supply_at(u.supply, 0.0424934))
        self.assertIn("Timestep too small", o["text"])
        timed = {**aborted, "solver_message": "ngspice was killed at the 3300 s timeout"}
        self.assertEqual(slowramp.slow_outcome(timed)["state"], "timed out")
        done = {**aborted, "tlast": u.stop, "completed": True, "exit": 0, "pass": True, "solver_message": None, "problems": []}
        self.assertEqual(slowramp.slow_outcome(done)["state"], "completed")
        self.assertEqual(slowramp.slow_outcome({**done, "pass": False})["state"], "completed, not passing")
        self.assertEqual(slowramp.slow_outcome(None)["state"], "not returned")

    def test_a_unit_killed_at_its_run_budget_is_not_a_completion(self):
        u = next(x for x in slowramp.run.SLOW_RAMP_UNITS if x.uid == slowramp.LONG_SLOW)

        def killed(cmd, **kwargs):
            self.assertEqual(kwargs["timeout"], 12)
            kwargs["stdout"].write("Reference value :  4.0e-02 Reference value :  5.0e-02 Reference value :  5.1")
            raise slowramp.run.subprocess.TimeoutExpired(cmd, kwargs["timeout"])

        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(slowramp.run.subprocess, "call", killed), \
                patch.object(slowramp.run, "ngspice_version", return_value="47"):
            r = slowramp.run.run_local(Path(tmp), u, 12)
        self.assertEqual(r["exit"], 124)
        self.assertFalse(r["completed"])
        self.assertFalse(r["pass"])
        self.assertIn("killed at the 12 s timeout", r["solver_message"])
        text = slowramp.long_outcome(r, 0.05, 12)
        self.assertIn("killed at the 12 s budget", text)
        self.assertIn("50.000 ms of 101.1 ms (VDD 0.600 V)", text)
        md = slowramp.long_markdown({slowramp.LONG_SLOW: r}, [], 0.05, 12, "t")
        self.assertIn("NOT COMPLETED at tt", md)
        self.assertIn("All 99 are **not run**", md)

    def test_each_overlapping_attempt_keeps_its_own_budget(self):
        u = next(x for x in slowramp.run.SLOW_RAMP_UNITS if x.uid == slowramp.LONG_SLOW)
        directories = []

        def call(cmd, **kwargs):
            # a second attempt starts and ends while the first is still running
            if kwargs["timeout"] == 200:
                slowramp.run.run_local(Path(tmp), u, 10, directories.append)
            return 1

        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(slowramp.run.subprocess, "call", call), \
                patch.object(slowramp.run, "ngspice_version", return_value="47"):
            slowramp.run.run_local(Path(tmp), u, 200, directories.append)
            budgets = [json.loads((d / "budget.json").read_text())["budget_s"] for d in directories]
        self.assertEqual(budgets, [200, 10])

    def test_progress_is_the_last_complete_line(self):
        self.assertEqual(slowramp.progress_values(b"Reference value :  6.87785e-02\r"), [6.87785e-02])
        self.assertEqual(slowramp.progress_values(b"Reference value :  4.0e-02\rReference value :  5.1e-0"),
                         [4.0e-02])

    def test_long_record_conclusions_follow_the_control_grades(self):
        good = {"wave": "slow100ms", "step": "max", "exit": 124, "pass": True, "f_osc_hz": 380e3,
                "iclk_a": 1.1e-6, "stop_s": 0.1011, "supply": [[0, 0], [0.1, 1.2]]}
        def text(**changed):
            results = {slowramp.LONG_SLOW: good, slowramp.LONG_CONTROLS[0]: good,
                       slowramp.LONG_CONTROLS[1]: {**good, **changed}}
            with patch.object(slowramp, "moves", lambda c, b: {
                    "within": c["f_osc_hz"] == b["f_osc_hz"], "f_rel": 0, "i_rel": 0,
                    "overlap_delta_s": 0, "dead_delta_s": 0}), patch.object(slowramp, "worst", return_value=0):
                return slowramp.long_markdown(results, [], 0.05, 12, "t")

        self.assertIn("stays within the tolerances", text())
        self.assertIn("The current in both is over", text())
        moved = text(f_osc_hz=300e3, iclk_a=0.9e-6)
        self.assertIn("moves the control outside the tolerances", moved)
        self.assertNotIn("stays within the tolerances", moved)
        self.assertIn("in 1 of the 2 controls", moved)
        self.assertIn("do not show", text(**{"pass": False}))

    def test_long_record_refuses_controls_of_other_inputs(self):
        same = dict.fromkeys(slowramp.LONG_IDENTITY, "a")
        found = {uid: (Path("."), dict(same)) for uid in (slowramp.LONG_SLOW, *slowramp.LONG_CONTROLS)}
        found[slowramp.LONG_CONTROLS[1]][1]["core_netlist_sha256"] = "b"
        with tempfile.TemporaryDirectory() as tmp, \
                patch.object(slowramp.run, "completed_attempts", return_value=found), \
                patch.object(slowramp.Path, "read_text", return_value='{"budget_s": 1}'), \
                patch.object(slowramp.Path, "is_file", return_value=False):
            with self.assertRaisesRegex(SystemExit, "core_netlist_sha256"):
                slowramp.write_long_record(Path(tmp), "not-a-committed-record")

    def test_long_record_prints_the_saved_settings_not_the_checkouts(self):
        r = {"wave": "slow100ms", "step": "max", "exit": 124, "solver": "reltol=1e-4", "tmax_s": 1e-7,
             "stop_s": 0.1011, "supply": [[0, 0], [0.08, 1.2]]}
        samples = [{"elapsed_s": 100, "time_s": 0.04}, {"elapsed_s": 200, "time_s": 0.05}]
        with patch.dict(slowramp.run.SOLVER_VARIANTS, {"tight": "reltol=5e-5"}), \
                patch.object(slowramp.run, "HOLD_S", 200e-6):
            md = slowramp.long_markdown({slowramp.LONG_SLOW: r}, samples, 0.05, 12, "t")
        self.assertIn("`.options reltol=1e-4`, maximum step 100", md)
        self.assertNotIn("reltol=5e-5", md)
        self.assertIn("stop 101.1 ms", md)
        self.assertIn("50.000 ms of 101.1 ms (VDD 0.750 V)", md)
        self.assertIn("| 100 | 40.00 | 0.600 |", md)
        self.assertIn("remaining 51.1 ms would take another 511 s", md)

    def test_long_record_checks_decks_and_can_retry_an_incomplete_bundle(self):
        archive = SIM / "clock-gen" / "records" / "2026-12-29-tt-slow-ramp-long-budget"
        results = json.loads(gzip.decompress((archive / "units.json.gz").read_bytes()))
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.object(slowramp, "HERE", root))
        out = root / "out"
        with tarfile.open(archive / "decks.tar.gz") as decks, tarfile.open(archive / "logs.tar.gz") as logs:
            for uid, result in results.items():
                directory = out / uid
                directory.mkdir(parents=True)
                run.write_json(directory / "verdict.json", {"pass": result.pop("pass")})
                run.write_json(directory / "result.json", result)
                (directory / f"{uid}.spice").write_bytes(decks.extractfile(f"{uid}.spice").read())
                for name in ("stdout.txt", "stderr.txt"):
                    (directory / name).write_bytes(logs.extractfile(f"{uid}.{name}").read())
        run.write_json(out / slowramp.LONG_SLOW / "budget.json", {"budget_s": 9000})
        baseline, tight = slowramp.LONG_CONTROLS
        deck = out / baseline / f"{baseline}.spice"
        original = deck.read_bytes()
        deck.write_bytes((out / tight / f"{tight}.spice").read_bytes())
        with self.assertRaisesRegex(SystemExit, baseline):
            slowramp.write_long_record(out, "trial")
        deck.write_bytes(original)

        stderr = out / tight / "stderr.txt"
        saved = stderr.read_bytes()
        stderr.unlink()
        with self.assertRaises(FileNotFoundError):
            slowramp.write_long_record(out, "trial")
        stderr.write_bytes(saved)
        target = root / "records" / "trial"
        document = target.with_suffix(".md")
        self.assertFalse(target.exists())
        self.assertFalse(document.exists())
        with patch.object(slowramp.os, "link", side_effect=OSError("publication failed")):
            with self.assertRaisesRegex(OSError, "publication failed"):
                slowramp.write_long_record(out, "trial")
        self.assertFalse(target.exists())
        self.assertFalse(document.exists())
        slowramp.write_long_record(out, "trial")
        text = document.read_text()
        self.assertIn("68.779 ms of 101.1 ms", text)
        self.assertIn("Both controls pass", text)
        self.assertEqual((target / "decks.tar.gz").read_bytes(), (archive / "decks.tar.gz").read_bytes())
        with self.assertRaisesRegex(SystemExit, "append-only"):
            slowramp.write_long_record(out, "trial")

    def test_long_record_refuses_another_solver_or_unknown_versions(self):
        same = {**dict.fromkeys(slowramp.LONG_IDENTITY, "a"), "solver": "s"}
        for key, changed, every, message in (
                ("solver", "t", False, "solver options"),
                ("solver", None, True, "solver options"),
                ("pdk_version", "unknown", True, "pdk_version"),
                ("ngspice_version", "unknown", True, "ngspice_version")):
            found = {uid: (Path("."), dict(same))
                     for uid in (slowramp.LONG_SLOW, *slowramp.LONG_CONTROLS)}
            for uid, (_, r) in found.items():
                if every or uid == slowramp.LONG_CONTROLS[1]:
                    r[key] = changed
            with self.subTest(key=key, changed=changed), tempfile.TemporaryDirectory() as tmp, \
                    patch.object(slowramp.run, "completed_attempts", return_value=found), \
                    patch.object(slowramp.Path, "read_text", return_value='{"budget_s": 1}'), \
                    patch.object(slowramp.Path, "is_file", return_value=False):
                with self.assertRaisesRegex(SystemExit, message):
                    slowramp.write_long_record(Path(tmp), "not-a-committed-record")

    def test_trim_raw_keeps_a_valid_file_from_lo_on(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = array("d", (i * 1e-6 for i in range(1000)))
            data, dropped = slowramp.trim_raw(raw_bytes("* clock_gen x", ("v(a)",), t, [t]), t, 250.5e-6)
            out = Path(tmp) / "trim.raw"
            out.write_bytes(data)
            names, values, nvar = run.read_raw(out)
            self.assertEqual((dropped, len(values) // nvar), (251, 749))
            self.assertEqual((values[0], values[-nvar]), (251e-6, t[-1]))

    def test_slow_ramp_probe_and_record_use_one_read_of_the_waveform(self):
        signals = (*slowramp.run.SIGNALS, *slowramp.run.PROBE_SIGNALS)
        title = f"* clock_gen {slowramp.PROBE}"

        def waveform(n):
            t = [i * 1e-6 for i in range(n)]
            return raw_bytes(title, signals, t, [square(t, t[10::10])] * len(signals))

        first, second = waveform(1000), waveform(700)
        read_bytes = Path.read_bytes
        with tempfile.TemporaryDirectory() as tmp:
            out, here = Path(tmp) / "out", Path(tmp) / "here"
            raw = out / f"{slowramp.PROBE}.raw"
            raw.parent.mkdir()
            (here / "records").mkdir(parents=True)
            reads = []

            def replaced_after_first_read(path):
                data = read_bytes(path)
                if path.name == raw.name:
                    reads.append(path)
                    path.write_bytes(second)
                return data

            captured = {}

            def markdown(results, record_id, jobs, probe, steps, out):
                captured.update(summary=probe, steps=steps)
                return ""

            with patch.object(slowramp, "latest", return_value=raw.parent), \
                    patch.object(slowramp.Path, "read_bytes", replaced_after_first_read):
                raw.write_bytes(first)
                stdout = io.StringIO()
                with redirect_stdout(stdout):
                    self.assertEqual(slowramp.main(["probe", str(out)]), 0)
                printed = json.loads(stdout.getvalue())
                self.assertEqual(len(reads), 1)

                reads.clear()
                raw.write_bytes(first)
                with patch.object(slowramp, "HERE", here), \
                        patch.object(slowramp, "collect", return_value={"x": {}}), \
                        patch.object(slowramp, "markdown", markdown), \
                        patch.object(slowramp, "record_files", return_value=({}, {}, {})):
                    slowramp.write_record(out, "trial")
                self.assertEqual(len(reads), 1)

            record = here / "records" / "trial"
            saved = json.loads(gzip.decompress((record / "probe.json.gz").read_bytes()))
            tail = gzip.decompress((record / f"{slowramp.PROBE}.tail.raw.gz").read_bytes())
            for result in (printed, captured, saved):
                self.assertEqual((result["summary"]["points"], result["steps"]["points"]), (1000, 1000))
            self.assertEqual(hashlib.sha256(tail).hexdigest(), saved["tail_sha256"])
            self.assertTrue(first.endswith(tail.partition(b"\nBinary:\n")[2]))
            (Path(tmp) / "tail.raw").write_bytes(tail)
            _, values, nvar = run.read_raw(Path(tmp) / "tail.raw", title=title)
            self.assertEqual(len(values) // nvar, 1000 - saved["tail_dropped_points"])


    def test_archived_slow_ramp_record_never_completes_and_its_tail_matches_its_digest(self):
        archive = SIM / "clock-gen" / "records" / "2026-12-29-tt-slow-ramp-solver-variants"
        read = lambda name: json.loads(gzip.decompress((archive / name).read_bytes()))  # noqa: E731
        units, probe = read("units.json.gz"), read("probe.json.gz")
        self.assertEqual(len(units), 17)
        slow = {uid: r for uid, r in units.items() if uid.endswith("_slow100ms_max")}
        self.assertEqual(len(slow), 9)
        self.assertFalse(any(r.get("completed") or r.get("pass") for r in slow.values()))
        self.assertAlmostEqual(slow["baseline_slow100ms_max"]["tlast"], 0.0424934, places=6)
        self.assertIsNone(slow["tight_slow100ms_max"]["tlast"])
        self.assertIn("3300 s timeout", slow["tight_slow100ms_max"]["solver_message"])
        base = units["baseline_fast10us_max_tt_27_120"]
        self.assertTrue(all(r["pass"] for uid, r in units.items() if "fast10us" in uid))
        self.assertEqual((round(base["f_osc_hz"]), round(base["iclk_a"] * 1e9)), (380780, 1106))
        for variant, within in (("itl4", True), ("gmin", True), ("lvltim", True), ("trtol", True), ("tight", True),
                                ("cshunt13", False), ("loose", False)):
            self.assertEqual(slowramp.moves(units[f"{variant}_fast10us_max_tt_27_120"], base)["within"], within, variant)
        tail = gzip.decompress((archive / "probe_slow100ms_max.tail.raw.gz").read_bytes())
        self.assertEqual(hashlib.sha256(tail).hexdigest(), probe["tail_sha256"])
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "tail.raw").write_bytes(tail)
            names, values, nvar = run.read_raw(Path(tmp) / "tail.raw", title="* clock_gen probe_slow100ms_max")
            self.assertEqual(len(values) // nvar, probe["summary"]["points"] - probe["tail_dropped_points"])
            self.assertAlmostEqual(values[-nvar], probe["summary"]["t_last_s"], places=12)
        document = (SIM / "clock-gen" / "records" / "2026-12-29-tt-slow-ramp-solver-variants.md").read_text()
        self.assertIn("NOT COMPLETED at tt: 9 variants", document)
        self.assertIn("53.29 and 77.43 ms", document)


class OverlapTests(unittest.TestCase):
    def test_historical_overlap_report_rejects_a_different_counter(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "grid.json").write_text("{}")
            with patch.object(overlap, "HERE", root), patch.object(overlap, "analyze_probes", return_value={
                    overlap.PROBES[0]: {"latches": {}, "netlist_sha256": "a" * 64}}):
                with self.assertRaisesRegex(SystemExit, "original leaking netlist"):
                    overlap.write_record(root, "different-counter")
            self.assertFalse((root / "records").exists())

    def test_hold_crossing_between_clock_edge_and_first_sample(self):
        t = array("d", (i * 1e-6 for i in range(6)))
        signals = dict.fromkeys(overlap.probe_signals(), [1.2] * len(t))
        signals["v(chop)"] = [0, 1.2, 1.2, 0, 0, 1.2]
        signals["v(xdut.r1m)"] = [1.2, 0.2, 1.2, 1.2, 1.2, 1.2]
        signals["v(xdut.r2m)"] = [1.2, 0, 0, 0, 0, 0]
        high = overlap.halves(t, signals, (0, t[-1]), 1.2)[0]["nodes"]
        self.assertEqual((high["r1m"]["down_crossings"], high["r1m"]["up_crossings"]), (1, 1))
        self.assertAlmostEqual(high["r1m"]["crossed_half_vdd_at_s"] * 1e6, 0.6)
        self.assertIsNone(high["r2m"]["crossed_half_vdd_at_s"])  # exactly at the clock edge

    def test_holds_command_records_a_new_netlist_and_an_absent_probe(self):
        unit = run.OVERLAP_UNITS[0]
        uid = unit.uid
        t = array("d", (unit.stop * i / 500 for i in range(501)))
        high = array("d", [1.2] * len(t))
        chop = array("d", (1.2 if i % 10 < 5 else 0 for i in range(len(t))))
        columns = [chop if sig == "v(chop)" else high for sig in overlap.probe_signals()]
        raw = raw_bytes(f"* clock_gen {uid}", overlap.probe_signals(), t, columns)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            directory = root / uid / "attempt-1"
            directory.mkdir(parents=True)
            (directory.parent / "latest").symlink_to(directory.name)
            run.write_json(directory / "result.json", {"uid": uid, "netlist_sha256": "a" * 64, "completed": True})
            (directory / f"{uid}.raw").write_bytes(raw)
            (directory / f"{uid}.spice").write_text(run.deck(unit))
            with patch.object(overlap, "HERE", root):
                self.assertEqual(overlap.main(["holds", tmp, "new-counter"]), 0)
                with self.assertRaisesRegex(SystemExit, "append-only"):
                    overlap.main(["holds", tmp, "new-counter"])
            archive = root / "records" / "new-counter"
            report = archive.with_suffix(".md").read_text()
            self.assertIn("a" * 64, report)
            self.assertIn("no waveform", report)
            self.assertNotIn("30 fF", report)
            self.assertNotIn("## Mechanism", report)
            probes = json.loads(gzip.decompress((archive / "probes.json.gz").read_bytes()))
            self.assertEqual(probes[uid]["raw_sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(probes[uid]["latches"]["r1m"]["crossed_half_vdd"], 0)
            name = f"{uid}.excerpt.raw.gz"
            excerpts = json.loads(gzip.decompress((archive / "excerpts.json.gz").read_bytes()))
            self.assertEqual(excerpts[name]["sha256"], hashlib.sha256(gzip.decompress((archive / name).read_bytes())).hexdigest())

    @staticmethod
    def waveform(title, *, overlap=True, period=6e-6, periods=12, start=100e-6, vdd=1.2):
        """A one-hot counter on a chop of `period`, on a 0.5 ns grid. The phase high in
        period i is i mod 3. With `overlap`, p3 rises 3 ns after the chop rise, p1 and
        p2 rise 0.41 of a period later (chop still high), p1 falls at 0.56, p2 at 0.82
        and p3 at 0.97 of it (chop low), and a master held high droops from `vdd` to 0
        across the chop-high half. Without it, the old phase falls and the new one rises
        3 ns after the chop rise, and each master holds through chop high. A master takes
        its next value between 0.50 and 0.55 of the period, while chop is low."""
        step, per = 0.5e-9, int(period / 0.5e-9)
        t = array("d", (start + k * step for k in range(periods * per + 1)))
        rises = [start + i * period for i in range(periods + 1)]
        falls = [x + period / 2 for x in rises]
        chop = square(t, rises + falls)
        osc = square(t, [x for r in rises for x in (r, r + period / 4, r + period / 2, r + 3 * period / 4)])
        phase = [(k % per) * step for k in range(periods * per + 1)]
        index = [k // per for k in range(periods * per + 1)]
        if overlap:
            p3 = square(t, [x for r in rises for x in (r + 3e-9, r + 0.97 * period)])
            p1 = square(t, [x for r in rises for x in (r + 0.41 * period + 8e-9, r + 0.56 * period)])
            p2 = square(t, [x for r in rises for x in (r + 0.41 * period, r + 0.82 * period)])
        else:
            def one_hot(k):
                return array("d", (vdd if (i % 3 == k and p >= 3e-9) or ((i - 1) % 3 == k and p < 3e-9) else 0.0
                                   for i, p in zip(index, phase)))
            p1, p2, p3 = (one_hot(k) for k in range(3))

        def master(k):
            out = array("d")
            for i, p in zip(index, phase):
                held, following = vdd * (i % 3 != k), vdd * ((i + 1) % 3 != k)
                drooped = max(0.0, vdd * (1 - 1.6 * 0.5))           # the droop's value at the end of the half
                if p < period / 2:
                    out.append(max(0.0, vdd * (1 - 1.6 * p / period)) if overlap and held else held)
                elif p < 0.55 * period:
                    out.append((drooped if overlap and held else held) + (following - (drooped if overlap and held else held))
                               * (p - period / 2) / (0.05 * period))
                else:
                    out.append(following)
            return out
        r1m, r2m, r3m = (master(k) for k in range(3))
        zero = array("d", [0.0] * len(t))
        signals = (*run.SIGNALS, *run.LATCH_SIGNALS)
        columns = [osc, chop, p1, p2, p3, array("d", [vdd] * len(t)), array("d", [vdd - c for c in chop]),
                   zero, r1m, p1, r2m, p2, r3m, p3, *([zero] * 12)]
        return raw_bytes(title, signals, t, columns), rises

    def load(self, data, uid):
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / f"{uid}.raw"
            raw.write_bytes(data)
            return overlap.load_probe(raw, uid)

    def test_period_table_measures_overlap_and_dead_per_chop_period(self):
        data, rises = self.waveform("* clock_gen x")
        t, s = self.load(data, "x")
        y = {k: s[name] for k, name in zip(run.KEYS, run.SIGNALS)}
        window = (rises[2] - 1e-9, rises[-1] + 1e-9)
        rows = overlap.period_table(t, y, window, 1.2)
        self.assertEqual(len(rows), len(rises) - 3)
        r = rows[0]
        self.assertAlmostEqual(r["period_s"], 6e-6)
        self.assertAlmostEqual(r["overlap_s"], 6e-6 * (0.82 - 0.41), delta=2e-9)
        self.assertAlmostEqual(r["dead_s"], 6e-6 * 0.03 + 3.25e-9, delta=0.3e-9)   # p3 rises 3 ns after the rise
        self.assertEqual((r["phases_high_max"], r["high_at_rise"]), (3, 0))
        self.assertEqual([d for d, _ in r["edges"]["p3"]], ["rise", "fall"])
        self.assertAlmostEqual(r["edges"]["p3"][0][1], 3.25e-9, delta=0.3e-9)     # p3 rises 3 ns after the rise
        self.assertAlmostEqual(r["edges"]["p3"][1][1], 5.82025e-6, delta=0.3e-9)
        self.assertEqual([d for d, _ in r["edges"]["p1"]], ["rise", "fall"])
        self.assertAlmostEqual(r["edges"]["p1"][0][1], 2.46825e-6, delta=0.3e-9)
        self.assertAlmostEqual(r["edges"]["p1"][1][1], 3.36025e-6, delta=0.3e-9)
        summary = overlap.summarize_periods(rows)
        self.assertEqual((summary["periods"], summary["periods_with_three_high"], summary["periods_with_overlap"]),
                         (len(rows), len(rows), len(rows)))

    def test_halves_read_each_hold_node_over_its_chop_half(self):
        for overlap_case in (True, False):
            with self.subTest(overlap=overlap_case):
                data, rises = self.waveform("* clock_gen x", overlap=overlap_case)
                t, s = self.load(data, "x")
                rows = overlap.halves(t, s, (rises[2] - 1e-9, rises[-1] + 1e-9), 1.2)
                summary = overlap.latch_summary(rows)
                self.assertEqual(summary["high_halves"], summary["low_halves"])
                self.assertAlmostEqual(summary["high_half_length_s"], 3e-6)
                highs = [r for r in rows if r["half"] == "high"]
                lows = [r for r in rows if r["half"] == "low"]
                if overlap_case:
                    held = [r for r in highs if r["nodes"]["r1m"]["held_high"]]
                    self.assertTrue(held)
                    self.assertLess(held[0]["nodes"]["r1m"]["change_v"], -0.8)
                    self.assertIsNotNone(held[0]["nodes"]["r1m"]["crossed_half_vdd_at_s"])
                    self.assertEqual(summary["r1m"]["crossed_half_vdd"], len(held))
                    self.assertLess(summary["r1m"]["change_held_high_v"], -0.8)
                    lost = [r for r in lows if r["nodes"]["r1q"]["held_high"]]
                    self.assertTrue(lost)
                    self.assertLess(lost[0]["nodes"]["r1q"]["change_v"], -1.0)
                    self.assertEqual(summary["r1q"]["crossed_half_vdd"], len(lost))
                else:
                    self.assertEqual(summary["r1m"]["crossed_half_vdd"], 0)
                    self.assertEqual(summary["r2m"]["crossed_half_vdd"], 0)
                    self.assertEqual(summary["r3m"]["crossed_half_vdd"], 0)
                    self.assertEqual(summary["r1q"]["crossed_half_vdd"], 0)
                    self.assertEqual(summary["r2q"]["crossed_half_vdd"], 0)
                    self.assertEqual(summary["r3q"]["crossed_half_vdd"], 0)
                    self.assertEqual(summary["r1m"]["change_v"], 0.0)
                    self.assertEqual(summary["r1q"]["change_v"], 0.0)
        data, rises = self.waveform("* clock_gen x", overlap=False)
        t, s = self.load(data, "x")
        y = {k: s[name] for k, name in zip(run.KEYS, run.SIGNALS)}
        rows = overlap.period_table(t, y, (rises[2] - 1e-9, rises[-1] + 1e-9), 1.2)
        summary = overlap.summarize_periods(rows)
        self.assertEqual((summary["overlap_max_s"], summary["dead_max_s"], summary["phases_high_max"]), (0.0, 0.0, 1))
        self.assertEqual(summary["high_at_rise"], [1])

    def test_decimate_keeps_a_valid_raw_whose_samples_stay_apart(self):
        data, _ = self.waveform("* clock_gen x", periods=2)
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / "x.raw"
            raw.write_bytes(data)
            kept, info = overlap.decimate(raw, 100e-6, 106e-6, 5e-9)
            out = Path(tmp) / "kept.raw"
            out.write_bytes(kept)
            names, values, nvar = run.read_raw(out, title="* clock_gen x")
            t = values[0::nvar]
            self.assertEqual((info["points"], info["sha256"]), (len(t), hashlib.sha256(kept).hexdigest()))
            self.assertGreaterEqual(min(b - a for a, b in zip(t, t[1:])), 5e-9 - 1e-15)
            self.assertEqual((info["from_s"], info["to_s"]), (t[0], t[-1]))
            full, every = overlap.decimate(raw, 100e-6, 106e-6, 0.0)
            self.assertGreater(len(full), len(kept))
            self.assertEqual(every["points_dropped"], 0)

    def test_grid_summary_verifies_the_raw_before_reading_it(self):
        uid = overlap.OVERLAPPING[0]
        data, _ = self.waveform(f"* clock_gen {uid}", periods=40)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job = root / "grid" / "fast10us" / "job0"
            unit_dir = job / "artifacts" / uid
            unit_dir.mkdir(parents=True)
            (unit_dir / f"{uid}.raw").write_bytes(data)
            digest = hashlib.sha256(data).hexdigest()
            entry = {"id": uid, "deck_sha256": "d" * 64, "output_sha256": {f"{uid}.raw": None}}
            run.write_json(unit_dir / "unit.json", {"result": entry, "output_sha256": {f"{uid}.raw": digest}})
            (job / uid).mkdir()
            (job / uid / "latest").symlink_to(unit_dir, target_is_directory=True)
            archive = root / "records" / "2026-12-29-grid-99pt"
            archive.mkdir(parents=True)
            report = {"units": [entry], "environment": {"remote": {"job_id": "klt-sim-test"}}}
            (archive / "fast10us-job0.report.json.gz").write_bytes(gzip.compress(json.dumps(report).encode(), mtime=0))
            with patch.object(overlap, "HERE", root):
                summary = overlap.grid_summary(root / "grid")[uid]
                self.assertEqual((summary["raw_sha256"], summary["job_id"]), (digest, "klt-sim-test"))
                self.assertEqual(summary["periods_with_three_high"], summary["periods"])
                (unit_dir / "unit.json").write_text(json.dumps({"result": {**entry, "deck_sha256": "e" * 64},
                                                                "output_sha256": {f"{uid}.raw": digest}}))
                self.assertIn("names", overlap.grid_summary(root / "grid")[uid]["problem"])
                run.write_json(unit_dir / "unit.json", {"result": entry, "output_sha256": {f"{uid}.raw": digest}})
                middle = len(data) // 2
                (unit_dir / f"{uid}.raw").write_bytes(data[:middle] + bytes([data[middle] ^ 0xFF]) + data[middle + 1:])
                self.assertIn("does not match", overlap.grid_summary(root / "grid")[uid]["problem"])
                (unit_dir / "unit.json").unlink()
                self.assertIsNone(overlap.grid_summary(root / "grid")[uid]["raw_sha256"])
                self.assertEqual(len(overlap.OVERLAPPING), 5)


if __name__ == "__main__":
    unittest.main()
