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

    def test_submission_allocates_after_the_highest_existing_job_number(self):
        for name in ("job0", "job9r1", "job10"):
            (self.out / self.fast.wave / name).mkdir(parents=True)
        with patch.object(grid.run, "submit", return_value=0) as submit:
            self.assertEqual(grid.submit(self.out, self.fast.wave, f"^{self.fast.uid}$"), 0)
        self.assertEqual(submit.call_args.args[0].name, "job11")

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
        expected = self.results()
        with patch.object(realclock, "HERE", self.out):
            realclock.write_record(self.out, "replay")
        archive = self.out / "records" / "replay"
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


if __name__ == "__main__":
    unittest.main()
