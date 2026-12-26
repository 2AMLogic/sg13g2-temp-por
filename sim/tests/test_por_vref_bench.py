"""The committed por_vref benches stay in step with the netlist and generator."""

import gzip
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SIM = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(SIM), str(SIM / "por-vref-startup")]

import record  # noqa: E402
import run  # noqa: E402


def unit_entry(uid, status, attempt=0, **fields):
    params = next(params for name, *params in run.units() if name == uid)
    digest = hashlib.sha256(run.deck(*params, attempt).encode()).hexdigest()
    return {"id": uid, "status": status, "deck_sha256": digest, **fields}


def fake_campaign(results, unfinished=None):
    """A campaign built from result tables, for the report text alone."""
    campaign = mock.Mock(spec=record.Campaign)
    campaign.report, campaign.results = {}, results
    campaign.unfinished, campaign.failures = unfinished or {}, {}
    campaign.measured = {uid: values for uid, variant, kind, corner, temp, vdd in run.units()
                         if (values := results[(variant, kind)].get((corner.name, temp, vdd)))}
    campaign.entries = {**dict.fromkeys(campaign.measured, {"status": "pass"}), **campaign.unfinished}
    campaign.model_variants = set()
    campaign.runs, campaign.retried.return_value = [(0, {})], []
    return campaign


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

    def test_started_needs_current_and_tolerance(self):
        self.assertTrue(record.has_started({"ic1_end": 4e-7, "vref_end": 0.5}, 0.5))
        self.assertFalse(record.has_started({"ic1_end": 1e-12, "vref_end": 0.5}, 0.5))
        self.assertFalse(record.has_started({"ic1_end": 4e-7, "vref_end": 0.6}, 0.5))
        self.assertFalse(record.has_started({"ic1_end": None, "vref_end": None}, 0.5))

    def test_negative_controls_count_startup_at_the_same_supply(self):
        results = {key: {} for key in run.plan()}
        results[("full", "dc")][("ff", 125, None)] = {
            "vref_108": 0.52, "vref_120": 0.50, "vref_132": 0.53,
        }
        results[("nostartup", "slow100ms")] = {
            ("ff", 125, 1.08): {"ic1_end": 4e-7, "vref_end": 0.52},
            ("ff", 125, 1.2): {"ic1_end": 4e-7, "vref_end": 0.52},
            ("ff", 125, 1.32): {"ic1_end": 1e-12, "vref_end": 0.53},
        }
        results[("disabled", "slow100ms")][("ff", 125, 1.2)] = {
            "ic1_end": 1e-12, "vref_end": 0.50,
        }
        md = record.markdown(fake_campaign(results), "test")
        self.assertIn("| points active | points started |", md)
        self.assertIn("| nostartup | slow100ms | 3 | 2 | 1 | 0 | 0.400000 | 0.5300 |", md)
        self.assertIn("| disabled | slow100ms | 1 | 0 | 0 | 0 | 0.000001 | 0.5000 |", md)

    def test_hot_junction_report_samples_the_ramp_end(self):
        results = {key: {} for key in run.plan()}
        md = record.markdown(fake_campaign(results), "test")
        self.assertIn("samples at 100 ms, the end of the 100 ms ramp to 1.20 V", md)
        self.assertIn("end-of-hold measurements use 199.8 ms", md)
        measurements = run.measurements("full", "slow100ms")
        for name in ("vbe_q1_ramp", "vbe_q2_ramp", "ic1_ramp", "ic2_ramp"):
            with self.subTest(measurement=name):
                command = next(line for line in measurements if line.startswith(f"meas tran {name} "))
                self.assertTrue(command.endswith("AT=0.1"), command)
        for name in ("vbe_q1", "ic1_end"):
            command = next(line for line in measurements if line.startswith(f"meas tran {name} "))
            self.assertTrue(command.endswith("AT=0.1998"), command)
        results[("full", "dc")][("tt", 125, None)] = {"vref_120": 0.5}
        results[("full", "slow100ms")][("tt", 125, 1.2)] = {
            "vbe_q1_ramp": 0.512, "ic1_ramp": 7.4e-7, "vbe_q2_ramp": 0.437, "ic2_ramp": 7.3e-7,
            "vbe_q1": 0.5}
        md = record.markdown(fake_campaign(results), "test")
        self.assertIn("| tt | 0.512 EXTRAPOLATION | 0.740 | 0.437 EXTRAPOLATION | 0.730 |", md)

    def test_transient_decks_carry_the_solver_option(self):
        for uid, variant, kind, corner, temp, vdd in run.units():
            with self.subTest(unit=uid):
                deck = run.deck(variant, kind, corner, temp, vdd)
                self.assertEqual(f".options {run.SOLVERS[0][0]}" in deck, kind != "dc")
                if kind != "dc":
                    self.assertNotIn(".options", run.deck(variant, kind, corner, temp, vdd, 1))
                    self.assertEqual(
                        "selft=0" in run.deck(variant, kind, corner, temp, vdd, 2),
                        variant != "nostartup")

    def test_retry_reruns_only_unfinished_units_at_the_next_setting(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"units": [
                {"id": "full_slow100ms_tt_m40_108", "status": "pass"},
                {"id": "full_slow100ms_ff_m40_120", "status": "error"}]}))
            with mock.patch.object(run.subprocess, "run", return_value=mock.Mock(returncode=0)) as run_:
                self.assertEqual(run.retry(out, []), 0)
            request = Path(run_.call_args.args[0][2])
            spec = json.loads(request.read_text())
            deck = (request.parent / spec["decks"][0]["deck"]).read_text()
            command = run_.call_args.args[0]
        self.assertEqual(request.parent.name, "retry1")
        self.assertEqual([d["id"] for d in spec["decks"]], ["full_slow100ms_ff_m40_120"])
        self.assertNotIn(".options", deck)
        self.assertIn("--wait-for-capacity", command)

    def test_retry_stops_after_the_last_solver_setting(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for directory in (out, out / "retry1", out / "retry2"):
                directory.mkdir(exist_ok=True)
                (directory / "report.json").write_text(json.dumps({"units": [
                    {"id": "full_slow100ms_ff_m40_120", "status": "error"}]}))
            with mock.patch.object(run, "klt_sim") as submit:
                with self.assertRaisesRegex(SystemExit, "solver ladder exhausted"):
                    run.main(["retry", str(out)])
                submit.assert_not_called()
            self.assertFalse((out / "retry3").exists())

    def test_interrupted_retry_reattaches_to_its_saved_request(self):
        uid = "full_slow100ms_ff_m40_120"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"units": [
                {"id": uid, "status": "error"}]}))
            attempt = out / "retry1"
            with mock.patch.object(run.subprocess, "run", side_effect=KeyboardInterrupt):
                with self.assertRaises(KeyboardInterrupt):
                    run.main(["retry", tmp, "--capacity", "on-demand"])
            request = attempt / "request.json"
            saved = request.read_bytes()
            spec = json.loads(saved)
            self.assertEqual([d["id"] for d in spec["decks"]], [uid])
            self.assertEqual(spec["batch"]["capacity"], "on-demand")
            deck = attempt / spec["decks"][0]["deck"]
            saved_deck = deck.read_bytes()
            with mock.patch.object(run.subprocess, "run") as klt:
                for command in (["retry", tmp], ["record", tmp, "incomplete"]):
                    with self.assertRaisesRegex(SystemExit, "attach .*retry1 JOB_ID"):
                        run.main(command)
                    klt.assert_not_called()
                klt.return_value.returncode = 0
                run.main(["attach", str(attempt), "saved-job"])
                command = klt.call_args.args[0]
                self.assertEqual(command[2], str(request))
                self.assertEqual(command[command.index("--attach") + 1], "saved-job")
            self.assertEqual(request.read_bytes(), saved)
            self.assertEqual(deck.read_bytes(), saved_deck)
            self.assertEqual(list((attempt / "decks").iterdir()), [deck])
            self.assertFalse((out / "retry2").exists())

    def test_all_pass_retry_leaves_campaign_recordable(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            uid = next(run.units())[0]
            (out / "report.json").write_text(json.dumps({"units": [unit_entry(uid, "pass")]}))
            artifact = out / "artifacts" / uid
            artifact.mkdir(parents=True)
            (artifact / "stdout.bin").write_text("ic1_end = 4.3e-7\n")
            with mock.patch.object(run.subprocess, "run") as klt:
                self.assertEqual(run.main(["retry", tmp, "--dry-run"]), 0)
                klt.assert_not_called()
            self.assertFalse((out / "retry1").exists())
            with mock.patch.object(record, "HERE", out):
                self.assertEqual(run.main(["record", tmp, "all-pass"]), 0)

    def test_retry_results_come_from_the_attempt_that_passed(self):
        good, bad, other = ("full_slow100ms_tt_m40_108", "full_slow100ms_ff_m40_120",
                            "full_slow100ms_ff_m40_132")
        text = "vref_end            =  4.9e-01\nic1_end            =  4.3e-07\n"
        partial = "ic1_peak            =  1.0e-06\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                unit_entry(good, "pass"), unit_entry(bad, "error"), unit_entry(other, "error")]}))
            (out / "retry1").mkdir()
            (out / "retry1" / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                unit_entry(bad, "pass", 1), unit_entry(other, "error", 1)]}))
            for directory, ids in ((out, (good, bad, other)), (out / "retry1", (bad, other))):
                for uid in ids:
                    (directory / "artifacts" / uid).mkdir(parents=True)
                    (directory / "artifacts" / uid / "stdout.bin").write_text(
                        text if uid == good or (directory.name == "retry1" and uid == bad) else partial)
            campaign = record.Campaign.of_run(out)
        self.assertEqual(campaign.results[("full", "slow100ms")][("ff", -40, 1.2)], record.parse(text))
        self.assertEqual(campaign.attempts, {good: 0, other: 1, bad: 1})
        self.assertEqual(sorted(campaign.unfinished), [other])
        md = record.markdown(campaign, "t")
        self.assertIn("- Attempt 1: no `.options` line", md)
        self.assertIn("1 of the 2 rerun units finished at a later attempt", md)
        self.assertIn(f"`{bad}` (attempt 1)", md)

    def test_supersedes_compares_with_the_earlier_record(self):
        old = {key: {} for key in run.plan()}
        new = {key: {} for key in run.plan()}
        old[("full", "slow100ms")][("tt", -40, 1.08)] = {"vref_end": 0.49, "ic1_end": 4.3e-07}
        new[("full", "slow100ms")][("tt", -40, 1.08)] = {
            "vref_end": 0.4901, "ic1_end": 4.3e-07, "vbe_q1_ramp": 0.74}
        new[("full", "slow100ms")][("ff", -40, 1.08)] = {"vref_end": 0.49}
        new[("full", "slow100ms")][("ff", -40, 1.2)] = {}
        old_unfinished = {"full_slow100ms_ff_m40_108": {}, "full_slow100ms_ff_m40_120": {}}
        md = "\n".join(record.supersedes_lines(
            ("old", fake_campaign(old, old_unfinished)), fake_campaign(new, {"full_slow100ms_ff_m40_120": {}})))
        self.assertIn("`.options cshunt=1e-14`", md)
        self.assertIn("recorded 2 aborted units", md)
        self.assertIn("Schematic-model results (1)** `full_slow100ms_ff_m40_108`", md)
        self.assertIn("Aborted again (1)** `full_slow100ms_ff_m40_120`", md)
        self.assertIn("| `ic1_end` | 1 | 0 | 0 % |", md)
        self.assertIn("| `vref_end` | 1 | 0.0001 | 0.0204 % |", md)
        self.assertIn("`vbe_q1_ramp`", md)
        self.assertEqual(md.count("units in both):"), 1)
        self.assertIn("**Full circuit, `slow100ms`** (1 units in both):", md)

        old[("full", "fast10us")][("tt", -40, 1.2)] = {"ic1_end": 4.0e-07}
        new[("full", "fast10us")][("tt", -40, 1.2)] = {"ic1_end": 4.2e-07}
        old[("disabled", "slow100ms")][("tt", -40, 1.2)] = {"ic1_end": 1e-13}
        new[("disabled", "slow100ms")][("tt", -40, 1.2)] = {"ic1_end": 3e-13}
        md = "\n".join(record.comparison_lines("old", old, new))
        self.assertEqual(md.count("units in both):"), 3)
        self.assertIn("| `ic1_end` | 1 | 0 | 0 % |", md)
        self.assertIn("| `ic1_end` | 1 | 2e-08 | 4.76 % |", md)
        self.assertIn("| `ic1_end` | 1 | 2e-13 | 66.7 % |", md)

    def test_earlier_record_without_archived_stderr_remains_readable(self):
        previous_id, earlier = record.load_previous("2026-12-26-pvt-spec")
        self.assertEqual(previous_id, "2026-12-26-pvt-spec")
        self.assertEqual(len(earlier.unfinished), 13)
        self.assertEqual(sum(bool(v) for units in earlier.results.values() for v in units.values()), 500)
        self.assertNotIn("vbe_q1_ramp", earlier.results[("full", "slow100ms")][("tt", 125, 1.2)])

    def test_model_experiment_is_excluded_from_schematic_results_and_comparisons(self):
        uid = "full_slow100ms_ff_m40_108"
        other = "full_slow100ms_ff_m40_120"
        control = "nostartup_slow100ms_ff_m40_108"
        dc = "full_dc_ff_m40"
        reports = [
            [unit_entry(uid, "error"), unit_entry(control, "error"),
             unit_entry(other, "pass"), unit_entry(dc, "pass")],
            [unit_entry(uid, "error", 1), unit_entry(control, "error", 1)],
            [unit_entry(uid, "pass", 2), unit_entry(control, "pass", 2)],
        ]
        streams = {uid: "ic1_end = 4.33e-7\nvref_end = 0.491",
                   other: "ic1_end = 5e-7\nvref_end = 0.49",
                   control: "ic1_end = 1e-12\nvref_end = 0",
                   dc: "vref_108 = 0.491\nvref_120 = 0.49"}
        campaign = record.Campaign((attempt, json.dumps({"units": units}).encode(),
                                    streams.get, lambda _: "") for attempt, units in enumerate(reports))
        self.assertEqual(campaign.model_variants, {uid})
        self.assertEqual(campaign.results[("full", "slow100ms")][("ff", -40, 1.08)], {})
        md = record.markdown(campaign, "model-experiment", record.load_previous("2026-12-26-pvt-spec"))
        self.assertIn("`slow100ms`: **1 of 1** points started", md)
        self.assertIn("| ff | n/a / 0.500 / n/a |", md)
        self.assertIn("| nostartup | slow100ms | 1 |", md)  # This variant removes Q3 entirely.
        self.assertIn(f"`{uid}` (attempt 2) measured 0.433 uA in Q1", md)
        self.assertIn(f"Q3 model-variant results only (1)** `{uid}`", md)

    def test_legacy_probe_is_not_published_with_current_solver_and_sample_times(self):
        probe = record.Campaign.of_record("2026-12-25-probe-tt-m40")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_bytes(probe.report_bytes[0])
            with mock.patch.object(record, "HERE", out):
                with self.assertRaisesRegex(SystemExit, "incompatible campaign: deck hash"):
                    run.main(["record", tmp, "probe"])
            self.assertFalse((out / "records").exists())

    def test_missing_or_unreadable_baseline_leaves_no_record(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(record, "HERE", Path(tmp)):
            out = Path(tmp)
            raw = json.dumps({"units": [unit_entry(next(run.units())[0], "pass")]}).encode()
            (out / "report.json").write_bytes(raw)
            records = out / "records"
            report_gz, stdout_gz = gzip.compress(raw), gzip.compress(b"{}")
            for name, report_data, stdout_data in (
                ("missing", None, None), ("no-report", None, stdout_gz),
                ("no-stdout", report_gz, None), ("invalid-json", gzip.compress(b"{"), stdout_gz),
                ("invalid-stdout", report_gz, b"incomplete"),
            ):
                with self.subTest(baseline=name):
                    for filename, data in (("report.json.gz", report_data), ("stdout.json.gz", stdout_data)):
                        if data is not None:
                            (records / name).mkdir(parents=True, exist_ok=True)
                            (records / name / filename).write_bytes(data)
                    with self.assertRaisesRegex(SystemExit, f"cannot read record {name}"):
                        run.main(["record", tmp, "new", name])
                    self.assertFalse((records / "new.md").exists())
                    self.assertFalse((records / "new").exists())

    def test_supersession_requires_a_passing_unit_and_a_measurement(self):
        earlier = record.load_previous("2026-12-26-pvt-spec")
        recovered, failed, empty, *absent = sorted(earlier[1].unfinished)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"units": [
                unit_entry(recovered, "pass"), unit_entry(failed, "error"), unit_entry(empty, "pass")]}))
            for uid, stdout in ((recovered, "vref_end = 0.49"), (failed, "ic1_end = 1e-7"),
                                (empty, "elapsed = 1.5"), (absent[0], "vref_end = 0.49")):
                artifact = out / "artifacts" / uid
                artifact.mkdir(parents=True)
                (artifact / "stdout.bin").write_text(stdout)
            md = record.markdown(record.Campaign.of_run(out), "partial", earlier)
        self.assertIn(f"Schematic-model results (1)** `{recovered}`", md)
        self.assertIn(f"Aborted again (1)** `{failed}`", md)
        self.assertIn(f"Passed without measured values (1)** `{empty}`", md)
        self.assertIn(f"Absent from this campaign (10)** `{absent[0]}`", md)

    def test_record_command_writes_an_append_only_replayable_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                unit_entry("full_slow100ms_tt_m40_108", "pass")]}, indent=2) + "\n")
            (out / "retry1").mkdir()
            (out / "retry1" / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                unit_entry("full_slow100ms_ff_m40_120", "pass", 1)]}, indent=2) + "\n")
            for directory, uid in ((out, "full_slow100ms_tt_m40_108"),
                                   (out / "retry1", "full_slow100ms_ff_m40_120")):
                (directory / "artifacts" / uid).mkdir(parents=True)
                (directory / "artifacts" / uid / "stdout.bin").write_text("vref_end = 0.49\n")
                (directory / "artifacts" / uid / "stderr.bin").write_text("engine diagnostic\n")
            campaign = record.Campaign.of_run(out)
            records = out / "records"
            bundle = records / "replayed"
            command = ["record", str(out), "replayed"]
            with mock.patch.object(record, "HERE", out):
                self.assertEqual(run.main(command), 0)
                self.assertEqual((records / "replayed.md").read_text(),
                                 record.markdown(campaign, "replayed"))
                for directory, name in ((out, "report.json.gz"), (out / "retry1", "report-retry1.json.gz")):
                    self.assertEqual(gzip.decompress((bundle / name).read_bytes()),
                                     (directory / "report.json").read_bytes())
                for name, streams in (("stdout", campaign.streams), ("stderr", campaign.errors)):
                    self.assertEqual(json.loads(gzip.decompress((bundle / f"{name}.json.gz").read_bytes())),
                                     streams)
                replayed = record.Campaign.of_record("replayed")
                with self.assertRaisesRegex(SystemExit, "append-only"):
                    run.main(command)
        self.assertEqual(replayed.attempts, campaign.attempts)
        self.assertEqual(replayed.results, campaign.results)
        self.assertEqual(replayed.runs[1][0], 1)

    def test_lowest_in_tolerance(self):
        self.assertEqual(record.lowest_in_tolerance(0.92), "0.925")
        self.assertEqual(record.lowest_in_tolerance(0.0), "<= 0.600")
        self.assertEqual(record.lowest_in_tolerance(1.32), "none")

    def test_unit_whose_engine_failed_is_not_a_result(self):
        good, bad = "full_slow100ms_tt_m40_108", "full_slow100ms_ff_m40_120"
        text = "vref_end            =  4.9e-01\nic1_end            =  4.3e-07\n"
        stderr = ("doAnalyses: TRAN:  Timestep too small; time = 0.08063, timestep = 2.5e-17: "
                  "trouble with xdut.xq3:npn13G2_nx_vbic-instance q.xdut.xq3.qnpn13g2\n")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for uid in (good, bad):
                (out / "artifacts" / uid).mkdir(parents=True)
                (out / "artifacts" / uid / "stdout.bin").write_text(text)
            (out / "artifacts" / bad / "stderr.bin").write_text(stderr)
            (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                unit_entry(good, "pass"), unit_entry(bad, "error", diagnostics=[{"code": "engine_error"}])]}))
            campaign = record.Campaign.of_run(out)
        results, streams, errors, unfinished = (campaign.results, campaign.streams,
                                                campaign.errors, campaign.unfinished)
        self.assertEqual(results[("full", "slow100ms")][("tt", -40, 1.08)], record.parse(text))
        self.assertEqual(results[("full", "slow100ms")][("ff", -40, 1.2)], {})
        self.assertEqual(streams[bad], text)
        self.assertEqual(errors[bad], stderr)
        self.assertEqual(errors[good], "")
        self.assertEqual(list(unfinished), [bad])
        md = record.markdown(campaign, "t")
        self.assertIn("## Ran without finishing", md)
        self.assertIn("Units with error (engine_error) (1)", md)
        self.assertIn(f"`{bad}`\n    - attempt 0, schematic Q3 model: Timestep too small; time = 0.08063, timestep = 2.5e-17: "
                      "trouble with xdut.xq3:npn13G2_nx_vbic-instance q.xdut.xq3.qnpn13g2", md)
        self.assertIn("Missing measurements carry no startup verdict", md)

    def test_lists_every_unfinished_unit(self):
        unfinished = {
            f"full_slow100ms_{i:02d}": {
                "status": "error", "exit_code": 1,
                "diagnostics": [{"code": "engine_exit"}, {"code": "engine_output_tail"}],
            }
            for i in range(13)
        }
        failures = {uid: {0: (entry, "Error: measure  vref_end  find(AT) : out of interval\n")}
                    for uid, entry in unfinished.items()}
        md = "\n".join(record.unfinished_lines(unfinished, failures))
        self.assertIn("exit 1", md)
        for uid in unfinished:
            self.assertIn(f"`{uid}`", md)
        self.assertEqual(md.count("cause unverified"), 13)

    def test_each_failed_attempt_keeps_its_diagnostic_through_the_bundle(self):
        uid = "full_slow100ms_ff_m40_108"
        lines = {n: f"Timestep too small; time = 0.0{n + 1}, trouble with xq{3 - n}" for n in range(2)}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for n, directory in enumerate((out, out / "retry1", out / "retry2")):
                (directory / "artifacts" / uid).mkdir(parents=True)
                (directory / "report.json").write_text(json.dumps({"units": [
                    unit_entry(uid, "pass" if n == 2 else "error", n)]}))
                (directory / "artifacts" / uid / "stdout.bin").write_text("vref_end = 0.49\n")
                (directory / "artifacts" / uid / "stderr.bin").write_text(lines.get(n, ""))
            with mock.patch.object(record, "HERE", out):
                run.main(["record", tmp, "attempts"])
                replayed = record.Campaign.of_record("attempts")
                md = (out / "records" / "attempts.md").read_text()
                self.assertEqual(record.markdown(replayed, "attempts"), md)
        for n, line in lines.items():
            self.assertIn(f"attempt {n}, schematic Q3 model: {line}", md)

    def test_missing_dc_reference_leaves_startup_undetermined(self):
        results = {key: {} for key in run.plan()}
        transient = {"ic1_end": 4.3e-7, "vref_end": 0.49}
        results[("full", "slow100ms")][("ff", -40, 1.08)] = transient
        results[("nostartup", "slow100ms")][("ff", -40, 1.08)] = transient
        md = record.markdown(fake_campaign(results), "test")
        self.assertIn("**0 of 0** determined points started. Undetermined (1,", md)
        self.assertNotIn("Not started:", md)
        self.assertIn("0.430 (undetermined)", md)
        self.assertIn("| nostartup | slow100ms | 1 | 1 | 0 | 1 |", md)
        self.assertIs(record.has_started({"ic1_end": 1e-12, "vref_end": 0.0}, None), False)

    def test_dry_run_and_refused_launch_use_no_attempt(self):
        uid = "full_slow100ms_ff_m40_120"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"units": [unit_entry(uid, "error")]}))

            def klt(code):
                def call(cmd, stdout, check):
                    stdout.write(json.dumps({"error": {"code": code}}))
                    return mock.Mock(returncode=1)
                return mock.patch.object(run.subprocess, "run", side_effect=call)

            with mock.patch.object(run.subprocess, "run") as dry:
                dry.return_value.returncode = 0
                for _ in range(3):
                    self.assertEqual(run.main(["retry", tmp, "--dry-run"]), 0)
                self.assertEqual(Path(dry.call_args.args[0][2]).parent.name, "preview")
            self.assertFalse((out / "retry1").exists())
            with klt("batch_no_capacity"):
                self.assertEqual(run.main(["retry", tmp]), 1)
            self.assertFalse((out / "retry1").exists())
            self.assertEqual(len(run.campaign_runs(out)), 1)
            with klt("batch_poll_timeout"):  # A job exists: keep its request.
                run.main(["retry", tmp])
            self.assertTrue((out / "retry1" / "request.json").is_file())

    def test_attach_collects_without_launching(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            with mock.patch.object(run.subprocess, "run", return_value=mock.Mock(returncode=0)) as run_:
                self.assertEqual(run.attach(out, "klt-sim-0123456789ab", []), 0)
            cmd = run_.call_args.args[0]
            request = out / "request.json"
            decks = len(json.loads(request.read_text())["decks"])
        self.assertEqual(cmd[1:3], ["sim", str(request)])
        self.assertEqual(cmd[cmd.index("--attach") + 1], "klt-sim-0123456789ab")
        self.assertEqual(cmd[cmd.index("--backend") + 1], "batch")
        self.assertNotIn("--wait-for-capacity", cmd)
        self.assertEqual(decks, 513)

    def test_on_demand_capacity_reaches_the_request(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            spec = json.loads(run.write_campaign(out, "on-demand").read_text())
            self.assertEqual(spec["batch"], {"capacity": "on-demand"})
            self.assertEqual(len(spec["decks"]), 513)
            self.assertNotIn("batch", json.loads(run.write_campaign(out).read_text()))
        self.assertEqual(run.capacity_of(["--submit-only", "--capacity", "on-demand"]),
                         ("on-demand", ["--submit-only"]))
        self.assertEqual(run.capacity_of(["--submit-only"]), ("spot", ["--submit-only"]))
        with self.assertRaises(SystemExit):
            run.capacity_of(["--capacity", "reserved"])


if __name__ == "__main__":
    unittest.main()
