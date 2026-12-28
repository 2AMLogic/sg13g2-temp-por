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
from harness import por_vref  # noqa: E402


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
    campaign.later, campaign.later_attempts = {}, {}
    campaign.resumed_from = None
    campaign.later_failures = {}
    campaign.runs, campaign.retried.return_value = [(0, {})], []
    return campaign


class BenchTests(unittest.TestCase):
    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text,
                             f"{name} is stale: run.py generate")

    def test_generate_reads_the_export_once(self):
        expected = run.generated()
        with tempfile.TemporaryDirectory() as tmp:
            export = Path(tmp) / "por_vref.spice"
            export.write_bytes(run.NETLIST.read_bytes())
            counted = mock.Mock(wraps=export)
            with mock.patch.object(run, "NETLIST", counted), \
                    mock.patch.object(run, "BENCH", Path(tmp) / "testbench"):
                self.assertEqual(run.main(["generate"]), 0)
                counted.read_text.assert_called_once()
            for name, text in expected.items():
                self.assertEqual((Path(tmp) / "testbench" / name).read_text(), text)

    def test_request_renders_every_deck_from_one_read_of_the_export(self):
        device = b"RLATER na vref 1e9\n"
        with tempfile.TemporaryDirectory() as tmp:
            export = Path(tmp) / "por_vref.spice"
            export.write_bytes(run.NETLIST.read_bytes())
            counted = mock.Mock(wraps=export)
            with mock.patch.object(run, "NETLIST", counted):
                request = run.write_campaign(Path(tmp) / "first")
                counted.read_text.assert_called_once()
                counted.read_bytes.assert_not_called()
                later_raw = export.read_bytes().replace(b".ends", device + b".ends")
                export.write_bytes(later_raw)
                later = run.write_campaign(Path(tmp) / "second")
                self.assertEqual(counted.read_text.call_count, 2)
            decks = []
            for path in (request, later):
                spec = json.loads(path.read_text())
                decks.append([(path.parent / d["deck"]).read_text() for d in spec["decks"]])
        self.assertEqual(len(decks[0]), 513)
        self.assertEqual(decks[0], [deck.replace(device.decode(), "") for deck in decks[1]])
        self.assertTrue(all(device.decode() in deck for deck in decks[1]))

    def test_request_pins_one_simulator_thread_without_touching_a_deck(self):
        with tempfile.TemporaryDirectory() as tmp:
            for capacity in ("spot", "on-demand"):
                request = run.write_campaign(Path(tmp) / capacity, capacity)
                spec = json.loads(request.read_text())
                self.assertEqual(spec["options"], {"ngspice_init": ["set num_threads=1"]})
                self.assertNotIn("num_threads", "".join(
                    (request.parent / d["deck"]).read_text() for d in spec["decks"]))

    def test_record_prints_the_hash_of_the_export_it_verified_the_decks_against(self):
        uid = "full_slow100ms_tt_m40_108"
        with tempfile.TemporaryDirectory() as tmp:
            export = Path(tmp) / "por_vref.spice"
            export.write_bytes(run.NETLIST.read_bytes().replace(
                b".ends", b"RLATER na vref 1e9\n.ends"))
            counted = mock.Mock(wraps=export)

            def saved_campaign():
                report = json.dumps({"units": [unit_entry(uid, "pass")]}).encode()
                return record.Campaign([(0, report, lambda _: "vref_end = 0.49", lambda _: "")])

            def rendered(campaign):
                counted.reset_mock()
                try:
                    md, error = record.markdown(campaign, "t"), None
                except SystemExit as failure:
                    md, error = None, str(failure)
                counted.read_bytes.assert_called_once()
                counted.read_text.assert_not_called()
                return md, error

            sha = f"sha256 `{hashlib.sha256(export.read_bytes()).hexdigest()}`"
            with mock.patch.object(run, "NETLIST", counted):
                saved = saved_campaign()
                md, error = rendered(saved)
                self.assertIsNone(error)
                self.assertIn(sha, md)
                export.write_bytes(export.read_bytes().replace(b"1e9", b"2e9"))
                md, error = rendered(saved)
                self.assertIn(f"incompatible campaign: deck hash for {uid} at attempt 0 "
                              "does not match this generator", error)
                self.assertIsNone(md)
                md, error = rendered(saved_campaign())
                self.assertIsNone(error)
                self.assertIn(f"sha256 `{hashlib.sha256(export.read_bytes()).hexdigest()}`", md)
                self.assertNotIn(sha, md)

    def test_captured_decks_keep_the_decoding_and_line_ends_of_read_text(self):
        raw = run.NETLIST.read_text().replace("\n", "\r\n").replace(
            ".ends", "RLATER vdd vref 1e9 $ café\r\n.ends").encode()
        corner = next(iter(run.resolve_corners([run.CORNER_SET])))
        with tempfile.TemporaryDirectory() as tmp:
            export = Path(tmp) / "por_vref.spice"
            export.write_bytes(raw)
            self.assertEqual(run.netlist_text(raw), export.read_text())
            with mock.patch.object(run, "NETLIST", export):
                read_per_deck = run.deck("full", "slow100ms", corner, 27, 1.2)
            captured = run.deck("full", "slow100ms", corner, 27, 1.2,
                                netlist=run.netlist_text(export.read_bytes()))
        self.assertEqual(captured, read_per_deck)
        self.assertIn("RLATER vdd vref 1e9 $ café\n", captured)
        self.assertNotIn("\r", captured)

    def test_parse_reads_meas_and_print_lines(self):
        text = ("vref_end            =  4.9e-01\nvref_peak           =  8.0e-01 at=  1.0e-06\n"
                "vdd_out_max = 9.2e-01\nError: measure t_active when(WHEN) : out of interval\n")
        self.assertEqual(record.parse(text),
                         {"vref_end": 0.49, "vref_peak": 0.8, "vdd_out_max": 0.92})

    def test_parse_keeps_the_printed_name_and_selects_on_it(self):
        text = "vref_end = 4.9e-01\nm_vref_end = 5.0e-01\nvref_peak = 8.0e-01 at= 1.0e-06\n"
        self.assertEqual(record.parse(text),
                         {"vref_end": 0.49, "m_vref_end": 0.5, "vref_peak": 0.8})
        self.assertEqual(record.parse(text, {"vref_end", "vref_peak"}),
                         {"vref_end": 0.49, "vref_peak": 0.8})
        self.assertEqual(record.parse(text, {"m_vref_end"}), {"m_vref_end": 0.5})
        self.assertEqual(record.parse(text, set()), {})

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
        self.assertEqual({ln.split()[0] for ln in set(full) - set(cut)}, set(por_vref.STARTUP))

    def test_the_control_is_the_shared_split_of_the_export_and_refuses_a_lost_device_alike(self):
        text = run.NETLIST.read_text()
        for cold in (False, True):
            rest, _ = por_vref.split_startup(por_vref.export_lines(text, cold))
            self.assertEqual(run.variant_netlist("nostartup", text, cold), "\n".join(rest) + "\n")
        lost = "\n".join(ln for ln in text.splitlines()
                         if ln.split()[:1] not in (["XQ3"], ["XMSUSW"])) + "\n"

        def refusal(render):
            with self.assertRaises(SystemExit) as refused:
                render()
            return str(refused.exception)

        self.assertEqual(refusal(lambda: run.variant_netlist("nostartup", lost)),
                         refusal(lambda: por_vref.split_startup(por_vref.export_lines(lost))))
        self.assertIn("['XQ3', 'XMSUSW']", refusal(lambda: run.variant_netlist("nostartup", lost)))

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
                    for attempt, step in ((3, {"slow100ms": "1u", "fast10us": "2.5n"}),
                                          (4, {"slow100ms": "500n", "fast10us": "1.25n"})):
                        again = run.deck(variant, kind, corner, temp, vdd, attempt)
                        self.assertIn(".options cshunt=1e-14 maxord=1\n", again)
                        self.assertNotIn("selft=0", again)
                        self.assertIn(f"tran {run.RAMPS[kind][1].rsplit(' ', 2)[0]} {step[kind]} uic", again)

    def test_retry_reruns_only_unfinished_units_at_the_next_setting(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"units": [
                unit_entry("full_slow100ms_tt_m40_108", "pass"),
                unit_entry("full_slow100ms_ff_m40_120", "error")]}))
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
            for attempt in range(len(run.SOLVERS)):
                directory = out if attempt == 0 else out / f"retry{attempt}"
                directory.mkdir(exist_ok=True)
                (directory / "report.json").write_text(json.dumps({"units": [
                    unit_entry("full_slow100ms_ff_m40_120", "error", attempt)]}))
            with mock.patch.object(run, "klt_sim") as submit:
                with self.assertRaisesRegex(SystemExit, "solver ladder exhausted"):
                    run.main(["retry", str(out)])
                submit.assert_not_called()
            self.assertFalse((out / f"retry{len(run.SOLVERS)}").exists())

    def test_interrupted_retry_reattaches_to_its_saved_request(self):
        uid = "full_slow100ms_ff_m40_120"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "report.json").write_text(json.dumps({"units": [
                unit_entry(uid, "error")]}))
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

    def test_retry_reruns_a_unit_that_has_only_a_model_variant_result(self):
        variant_only, done = "full_slow100ms_ff_m40_108", "full_slow100ms_tt_m40_108"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            reports = [(out, [unit_entry(done, "pass"), unit_entry(variant_only, "error")]),
                       (out / "retry1", [unit_entry(variant_only, "error", 1)]),
                       (out / "retry2", [unit_entry(variant_only, "pass", 2)])]
            for directory, units in reports:
                directory.mkdir(exist_ok=True)
                (directory / "report.json").write_text(json.dumps({"units": units}))
            for directory, uid, text in ((out, done, "ic1_end = 4.3e-07\n"),
                                         (out / "retry2", variant_only, "ic1_end = 4.33e-07\n")):
                artifact = directory / "artifacts" / uid
                artifact.mkdir(parents=True)
                (artifact / "stdout.bin").write_text(text)
            self.assertEqual(run.pending_ids(record.Campaign.of_run(out)), {variant_only})
            with mock.patch.object(run.subprocess, "run", return_value=mock.Mock(returncode=0)) as run_:
                self.assertEqual(run.main(["retry", tmp, "--dry-run"]), 0)
            request = Path(run_.call_args.args[0][2])
            spec = json.loads(request.read_text())
            deck = (request.parent / spec["decks"][0]["deck"]).read_text()
        self.assertEqual([d["id"] for d in spec["decks"]], [variant_only])
        self.assertIn(".options cshunt=1e-14 maxord=1\n", deck)
        self.assertIn("tran 100u 0.2 0 1u uic", deck)
        self.assertNotIn("max_workers", json.dumps(spec))

    def test_compare_adds_units_that_already_have_a_result(self):
        self.assertEqual(len(run.compare_ids("full:slow100ms")), 81)
        self.assertEqual(len(run.compare_ids("disabled")), 162)
        self.assertEqual(len(run.compare_ids("nostartup:fast10us:-40")), 27)
        ids, rest = run.compare_of(["--compare", "full:slow100ms:125", "--dry-run", "--compare", "disabled"])
        self.assertEqual((len(ids), rest), (189, ["--dry-run"]))
        with self.assertRaises(SystemExit):
            run.compare_ids("full:slow100ms:cold")
        uid, done = "full_slow100ms_ff_m40_120", "full_slow100ms_tt_m40_108"
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "report.json").write_text(json.dumps({"units": [
                unit_entry(uid, "error"), unit_entry(done, "pass")]}))
            with mock.patch.object(run.subprocess, "run", return_value=mock.Mock(returncode=0)) as run_:
                self.assertEqual(run.main(["retry", tmp, "--dry-run", "--compare", "nostartup"]), 0)
            spec = json.loads(Path(run_.call_args.args[0][2]).read_text())
        self.assertEqual(len(spec["decks"]), 1 + 162)

    def test_retry_selects_from_one_load_of_the_campaign(self):
        passed, again_failed = "full_slow100ms_tt_m40_108", "full_slow100ms_tt_27_108"
        variant_only, absent, stuck = ("full_slow100ms_ff_m40_108", "full_slow100ms_ff_m40_120",
                                       "full_slow100ms_ff_m40_132")
        reports = [[unit_entry(passed, "pass"), unit_entry(again_failed, "pass"),
                    unit_entry(variant_only, "error"), unit_entry(absent, "error"),
                    unit_entry(stuck, "error")],
                   [unit_entry(variant_only, "error", 1), unit_entry(absent, "error", 1),
                    unit_entry(stuck, "error", 1)],
                   [unit_entry(variant_only, "pass", 2), unit_entry(stuck, "error", 2),
                    unit_entry(again_failed, "error", 2)]]
        expected = {again_failed, variant_only, stuck}
        reads: list[str] = []

        def counted(reader):
            """A ``Path`` reader that notes the directory of each report it reads."""
            def read(path, *args, **kwargs):
                if path.name == "report.json":
                    reads.append(path.parent.name)
                return reader(path, *args, **kwargs)
            return read

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for n, units in enumerate(reports):
                directory = out if n == 0 else out / f"retry{n}"
                directory.mkdir(exist_ok=True)
                (directory / "report.json").write_text(json.dumps({"units": units}))
            stream = out / "retry2" / "artifacts" / variant_only / "stdout.bin"
            stream.parent.mkdir(parents=True)
            stream.write_text("ic1_end = 4.33e-07\n")
            campaign = record.Campaign.of_run(out)
            self.assertEqual(set(campaign.unfinished), {absent, stuck})
            self.assertEqual(run.pending_ids(campaign), expected)
            compare = run.compare_ids("nostartup:fast10us:-40")
            with mock.patch.object(run, "campaign_runs", wraps=run.campaign_runs) as listed, \
                    mock.patch.object(Path, "read_bytes", counted(Path.read_bytes)), \
                    mock.patch.object(Path, "read_text", counted(Path.read_text)), \
                    mock.patch.object(run.subprocess, "run",
                                      return_value=mock.Mock(returncode=0)) as klt:
                for selection in ([], ["--compare", "nostartup:fast10us:-40"]):
                    listed.reset_mock()
                    reads.clear()
                    self.assertEqual(run.main(["retry", tmp, "--dry-run", *selection]), 0)
                    listed.assert_called_once()
                    self.assertEqual(reads, [out.name, "retry1", "retry2"])
                    request = Path(klt.call_args.args[0][2])
                    spec = json.loads(request.read_text())
                    only = expected | (compare if selection else set())
                    self.assertEqual([d["id"] for d in spec["decks"]],
                                     [uid for uid, *params in run.units() if uid in only])
                    deck = (request.parent / spec["decks"][0]["deck"]).read_text()
                    self.assertIn(".options cshunt=1e-14 maxord=1\n", deck)
                    self.assertIn("tran 100u 0.2 0 1u uic", deck)
                    self.assertEqual(request.parent.name, "preview")
                listed.reset_mock()
                self.assertEqual(run.main(["retry", tmp]), 0)
                listed.assert_called_once()
            spec = json.loads((out / "retry3" / "request.json").read_text())
        self.assertEqual([d["id"] for d in spec["decks"]],
                         [uid for uid, *params in run.units() if uid in expected])

    def test_later_measurement_keeps_the_first_result_and_reports_the_difference(self):
        first, again, failed = ("full_slow100ms_tt_m40_108", "full_slow100ms_tt_27_108",
                                "full_slow100ms_tt_125_108")
        text = "vref_end            =  4.9e-01\nic1_end            =  4.3e-07\n"
        moved = "vref_end            =  4.9000010e-01\nic1_end            =  4.3000001e-07\n"
        reports = [[unit_entry(first, "pass"), unit_entry(again, "error"), unit_entry(failed, "pass")],
                   [unit_entry(again, "error", 1)], [unit_entry(again, "error", 2)],
                   [unit_entry(first, "pass", 3), unit_entry(again, "pass", 3), unit_entry(failed, "error", 3)]]
        streams = {(0, first): text, (0, failed): text, (3, first): moved, (3, again): text}

        def stdout(uid, attempt):
            return streams.get((attempt, uid), "")

        campaign = record.Campaign((attempt, json.dumps({"units": units}).encode(),
                                    lambda uid, n=attempt: stdout(uid, n), lambda _: "")
                                   for attempt, units in enumerate(reports))
        results = campaign.results[("full", "slow100ms")]
        self.assertEqual(results[("tt", -40, 1.08)], record.parse(text))
        self.assertEqual(results[("tt", 27, 1.08)], record.parse(text))
        self.assertEqual(campaign.attempts[again], 3)
        self.assertEqual(campaign.later, {first: record.parse(moved)})
        self.assertEqual(list(campaign.later_failures), [failed])
        self.assertEqual(list(campaign.failures), [again])
        md = record.markdown(campaign, "t")
        self.assertIn("1 of the 1 rerun units finished at a later attempt", md)
        self.assertIn("## Units measured again at a later solver setting", md)
        self.assertIn("- Attempt 3, `.options cshunt=1e-14 maxord=1`, the largest step cut to 1u on the "
                      "100 ms ramp and 2.5n on the 10 us one: 1 units ran again.", md)
        self.assertIn("**Full circuit, `slow100ms`** (1 units measured again):", md)
        self.assertIn("| `vref_end` | 1 | 1e-07 | 2.04e-05 % |", md)
        self.assertIn("Ran again without finishing; only the first result remains:\n\n- "
                      f"`{failed}`\n    - attempt 3, schematic Q3 model: cause unverified", md)
        later_passed = md.split("## Failed attempts of units that later passed")[1].split("\n## ")[0]
        self.assertIn(f"`{again}`", later_passed)
        self.assertNotIn(failed, later_passed)

    def test_schematic_pass_replaces_a_model_variant_pass(self):
        uid = "full_slow100ms_ff_m40_108"
        reports = [[unit_entry(uid, "error")], [unit_entry(uid, "error", 1)],
                   [unit_entry(uid, "pass", 2)], [unit_entry(uid, "pass", 3)]]
        streams = {(2, uid): "ic1_end = 4.33e-07\nvref_end = 0.491\n",
                   (3, uid): "ic1_end = 4.32e-07\nvref_end = 0.4907\n"}
        campaign = record.Campaign((attempt, json.dumps({"units": units}).encode(),
                                    lambda uid, n=attempt: streams.get((n, uid), ""), lambda _: "")
                                   for attempt, units in enumerate(reports))
        self.assertEqual(campaign.attempts[uid], 3)
        self.assertEqual(campaign.model_variants, set())
        self.assertEqual(campaign.later, {})
        self.assertEqual(campaign.results[("full", "slow100ms")][("ff", -40, 1.08)],
                         {"ic1_end": 4.32e-07, "vref_end": 0.4907})

    def test_later_measurements_survive_the_bundle(self):
        first, again = "full_slow100ms_tt_m40_108", "full_slow100ms_tt_27_108"
        text = "vref_end            =  4.9e-01\n"
        reports = [[unit_entry(first, "pass"), unit_entry(again, "error")],
                   [unit_entry(again, "error", 1)], [unit_entry(again, "error", 2)],
                   [unit_entry(first, "pass", 3), unit_entry(again, "pass", 3)]]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for attempt, units in enumerate(reports):
                directory = out if attempt == 0 else out / f"retry{attempt}"
                (directory / "artifacts" / first).mkdir(parents=True, exist_ok=True)
                (directory / "artifacts" / again).mkdir(parents=True, exist_ok=True)
                (directory / "report.json").write_text(json.dumps({"units": units}))
                (directory / "artifacts" / first / "stdout.bin").write_text(text)
            (out / "retry3" / "artifacts" / first / "stdout.bin").write_text("vref_end = 0.491\n")
            (out / "retry3" / "artifacts" / again / "stdout.bin").write_text(text)
            campaign = record.Campaign.of_run(out)
            with mock.patch.object(record, "HERE", out):
                self.assertEqual(run.main(["record", tmp, "again"]), 0)
                replayed = record.Campaign.of_record("again")
                self.assertEqual(record.markdown(replayed, "again"), (out / "records" / "again.md").read_text())
                self.assertTrue((out / "records" / "again" / "stdout-later.json.gz").is_file())
        self.assertEqual(replayed.later, {first: {"vref_end": 0.491}})
        self.assertEqual(replayed.results, campaign.results)

    def test_resume_writes_an_archived_campaign_back_as_run_directories(self):
        archived_id = "compatible"
        uid = "full_slow100ms_tt_m40_108"
        with tempfile.TemporaryDirectory() as tmp:
            original, out = Path(tmp) / "original", Path(tmp) / "campaign"
            for attempt, status in enumerate(("error", "error", "pass")):
                directory = original if attempt == 0 else original / f"retry{attempt}"
                artifact = directory / "artifacts" / uid
                artifact.mkdir(parents=True)
                (directory / "report.json").write_text(json.dumps({"units": [
                    unit_entry(uid, status, attempt)]}))
                if status == "pass":
                    (artifact / "stdout.bin").write_text("ic1_end = 4.33e-07\n")
            with mock.patch.object(record, "HERE", Path(tmp)):
                self.assertEqual(run.main(["record", str(original), archived_id]), 0)
                archived = record.Campaign.of_record(archived_id)
                self.assertEqual(run.main(["resume", archived_id, str(out)]), 0)
                self.assertEqual(run.campaign_runs(out), [out, out / "retry1", out / "retry2"])
                with self.assertRaisesRegex(SystemExit, "not empty"):
                    run.main(["resume", archived_id, str(out)])
            resumed = record.Campaign.of_run(out)
            self.assertEqual(run.pending_ids(resumed), set(archived.unfinished) | archived.model_variants)
            self.assertEqual((out / "resumed-from").read_text(), archived_id + "\n")
        for name in ("results", "attempts", "measured", "unfinished", "failures", "streams", "errors"):
            self.assertEqual(getattr(resumed, name), getattr(archived, name), name)
        earlier = fake_campaign({key: {} for key in run.plan()})
        resumed_from = fake_campaign({key: {} for key in run.plan()})
        resumed_from.resumed_from = "old"
        md = record.markdown(resumed_from, "continued", ("old", earlier))
        self.assertIn("- Continued from record `old`: its reports are this campaign's "
                      "earlier attempts (`run.py resume`)", md)
        self.assertIn("Both records share one set of runs at the units they both measured, "
                      "so the tables below show no difference there.", md)

    def test_resume_and_retry_refuse_pre_port_campaign_before_writing_or_submitting(self):
        archived_id = "2026-12-26-pvt-spec-cshunt"
        archived = record.Campaign.of_record(archived_id)
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(run, "klt_sim") as submit:
            out = Path(tmp) / "campaign"
            with self.assertRaisesRegex(SystemExit, "incompatible campaign: deck hash"):
                run.main(["resume", archived_id, str(out)])
            self.assertFalse(out.exists())
            # The same reports may already be on disk from an earlier resume.
            for attempt, raw in archived.report_bytes.items():
                directory = out if attempt == 0 else out / f"retry{attempt}"
                directory.mkdir(parents=True)
                (directory / "report.json").write_bytes(raw)
            for extra in ([], ["--dry-run"]):
                with self.assertRaisesRegex(SystemExit, "at attempt 0 does not match this generator"):
                    run.main(["retry", str(out), *extra])
            self.assertFalse((out / "preview").exists())
            self.assertFalse((out / "retry3").exists())
            submit.assert_not_called()

    def test_record_lists_the_points_an_earlier_record_left_open(self):
        closed, variant_only = "full_slow100ms_ff_27_120", "full_slow100ms_ff_m40_108"
        earlier = fake_campaign({key: {} for key in run.plan()}, {closed: {}})
        earlier.model_variants = {variant_only}
        results = {key: {} for key in run.plan()}
        results[("full", "dc")][("ff", 27, None)] = {"vref_120": 0.4988}
        results[("full", "slow100ms")][("ff", 27, 1.2)] = {"ic1_end": 5.58e-07, "vref_end": 0.49877}
        campaign = fake_campaign(results)
        campaign.attempts = {closed: 3}
        md = "\n".join(record.closed_lines(("old", earlier), campaign))
        self.assertIn("## Points `old` left without a schematic-model result", md)
        self.assertIn(f"| `{closed}` | 3 | 0.558 | 0.4988 | 0.4988 | started |", md)
        self.assertIn(f"| `{variant_only}` | - | - | - | - | no schematic-model result |", md)
        self.assertIn(f"`old` measured `{variant_only}` only with Q3 self-heating off", md)
        self.assertEqual(record.closed_lines(("old", fake_campaign(results)), campaign), [])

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
        self.assertNotIn("temperature limiter received NaN", md)
        self.assertIn("Missing measurements carry no startup verdict", md)

    def test_vbic_nan_message_is_kept_with_the_abort_line(self):
        uid = "full_slow100ms_ff_27_120"
        entry = {"status": "error", "exit_code": 1}
        stderr = ("The temperature limiting function received NaN.\n"
                  "doAnalyses: TRAN:  Timestep too small; time = 0.0660675, timestep = 2.5e-17: "
                  "trouble with xdut.xq3:npn13G2_nx_vbic-instance q.xdut.xq3.qnpn13g2\n")
        text = record.failure_text(uid, 0, entry, stderr)
        self.assertTrue(text.endswith("trouble with xdut.xq3:npn13G2_nx_vbic-instance q.xdut.xq3.qnpn13g2; "
                                      "the VBIC temperature limiter received NaN first"), text)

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
        passed, stuck, silent = ("full_slow100ms_ff_m40_108", "full_slow100ms_ff_m40_120",
                                 "full_slow100ms_ff_m40_132")
        lines = [f"Timestep too small; time = 0.0{n + 1}, trouble with xq{3 - n}" for n in range(3)]
        passing = "Warning: the attempt that passed left this line"
        status = {passed: ("error", "pass"), stuck: ("error",) * 3, silent: ("error",) * 3}
        stderr = {passed: (lines[0], passing), stuck: lines, silent: ("",) * 3}
        reads: list[tuple[Path, str]] = []
        read_text = record.read_text

        def read_once(directory, uid, name):
            """Count each ``stderr.bin`` read; a second read of one file returns
            another string, as a file rewritten between reads would."""
            if name != "stderr.bin":
                return read_text(directory, uid, name)
            first = (directory, uid) not in reads
            reads.append((directory, uid))
            return read_text(directory, uid, name) if first else "read again"

        def diagnostics(failures):
            return {uid: {n: text for n, (_, text) in by.items()} for uid, by in failures.items()}

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for n, directory in enumerate((out, out / "retry1", out / "retry2")):
                ran = [uid for uid in status if n < len(status[uid])]
                (directory / "artifacts").mkdir(parents=True)
                (directory / "report.json").write_text(json.dumps({"units": [
                    unit_entry(uid, status[uid][n], n) for uid in ran]}))
                for uid in ran:
                    (directory / "artifacts" / uid).mkdir()
                    (directory / "artifacts" / uid / "stdout.bin").write_text("vref_end = 0.49\n")
                    if stderr[uid][n]:
                        (directory / "artifacts" / uid / "stderr.bin").write_text(stderr[uid][n])
            with mock.patch.object(record, "HERE", out), \
                    mock.patch.object(record, "read_text", read_once):
                run.main(["record", tmp, "attempts"])
                replayed = record.Campaign.of_record("attempts")
                md = (out / "records" / "attempts.md").read_text()
        self.assertEqual(len(reads), 8)
        self.assertEqual({uid: replayed.errors[uid] for uid in status},
                         {passed: passing, stuck: lines[2], silent: ""})
        self.assertEqual(diagnostics(replayed.failures),
                         {passed: {0: lines[0]}, stuck: dict(enumerate(lines)),
                          silent: dict.fromkeys(range(3), "")})
        self.assertEqual(replayed.attempts, {passed: 1, stuck: 2, silent: 2})
        self.assertEqual(sorted(replayed.unfinished), [stuck, silent])
        self.assertEqual(record.markdown(replayed, "attempts"), md)
        self.assertNotIn("read again", md)
        for n, line in enumerate(lines[:2]):
            self.assertIn(f"attempt {n}, schematic Q3 model: {line}", md)

    def test_replay_keeps_the_selected_and_failed_stderr_maps_apart(self):
        uid = "full_slow100ms_ff_m40_120"
        reports = [[unit_entry(uid, "error", n)] for n in range(2)]
        campaign = record.Campaign(
            ((n, json.dumps({"units": units}).encode(), lambda _: "", lambda _: "selected")
             for n, units in enumerate(reports)),
            failed_stderr={"0": {uid: "failed at 0"}, "1": {uid: "failed at 1"}})
        self.assertEqual(campaign.errors[uid], "selected")
        self.assertEqual({n: text for n, (_, text) in campaign.failures[uid].items()},
                         {0: "failed at 0", 1: "failed at 1"})
        self.assertEqual(campaign.attempts, {uid: 1})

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
