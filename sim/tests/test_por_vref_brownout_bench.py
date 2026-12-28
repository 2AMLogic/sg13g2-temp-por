"""The por_vref brown-out and mismatch benches stay in step with the netlist and generator."""

import contextlib
import gzip
import hashlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SIM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SIM))
from harness import por_vref  # noqa: E402


def _load(name: str, filename: str):
    # por-vref-startup, temp-core and reset-path also have modules called run/record.
    spec = importlib.util.spec_from_file_location(name, SIM / "por-vref-brownout" / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


run = _load("brownout_run", "run.py")
_saved = sys.modules.get("run")
sys.modules["run"] = run
_saved_record = sys.modules.get("record")
sys.modules["record"] = record = _load("brownout_record", "record.py")
if _saved_record is None:
    del sys.modules["record"]
else:
    sys.modules["record"] = _saved_record
if _saved is None:
    del sys.modules["run"]
else:
    sys.modules["run"] = _saved


def unit(uid: str) -> run.Unit:
    return next(u for u in run.units() if u.uid == uid)


class BenchTests(unittest.TestCase):
    def test_every_waveform_of_section_3_plus_the_added_ones_is_run(self):
        catalogue = {s.wid for s in run.supply.catalogue(run.VC, run.VFALL)}
        self.assertEqual(len(catalogue), 37)
        self.assertTrue(catalogue < set(run.WAVES))
        added = set(run.WAVES) - catalogue
        self.assertEqual(added, {"z-1us-100ns", "z-3us-100ns", "z-100us-100ns", "z-1us-0p12Vpus",
                                 "z-100us-0p12Vpus", "z-10ms-12Vps", "vl-3us-0p12Vpus",
                                 "vl-1ms-0p12Vpus"})
        self.assertEqual(run.VC, 1.2)
        self.assertEqual(len(run.CONTROL_WAVES), len(run.WAVES) - 6)  # not the 5 ramps nor the sweep

    def test_the_added_dips_reach_their_bottoms_and_the_section_3_dips_do_not_reach_zero(self):
        for wid, w in run.WAVES.items():
            if w.stim.bottom_v is not None and not wid.startswith(("z-", "vl-")):
                self.assertGreater(w.stim.bottom_v, 0.0, wid)
        for wid in ("z-1us-100ns", "z-10ms-12Vps"):
            self.assertEqual(run.WAVES[wid].stim.bottom_v, 0.0)
            self.assertEqual(min(v for _, v in run.WAVES[wid].points), 0.0)
        for wid in ("vl-3us-0p12Vpus", "vl-1ms-0p12Vpus", "4c-step"):
            self.assertAlmostEqual(run.WAVES[wid].stim.bottom_v, run.supply.VALID_V)
        self.assertEqual(run.WAVES["4c-step"].stim.bottom_hold, 100e-6)
        self.assertEqual(run.WAVES["vl-1ms-0p12Vpus"].stim.bottom_hold, 1e-3)

    def test_the_fine_step_ends_after_the_first_200us_of_a_slow_return(self):
        for wid, w in run.WAVES.items():
            back = next((s for s in w.segments if s.name == "return"), None)
            if back is None or w.kind == "sweep":  # the sweep's "return" is its descent
                continue
            self.assertIsNotNone(w.fine, wid)
            start, end, step = w.fine[-1]
            fall = next(s for s in w.segments if s.name == "fall")
            self.assertEqual(w.fine[0][0], fall.t0 - run.supply.WINDOW_PAD_S, wid)
            self.assertLessEqual(end, back.t0 + run.FINE_RETURN_S + run.supply.WINDOW_PAD_S + 1e-15)
            self.assertLessEqual(end, back.t1 + run.supply.WINDOW_PAD_S)
            self.assertEqual({s for _, _, s in w.fine}, {w.stim.window[2]})  # a tenth of that edge
            self.assertEqual(w.t_recover, back.t1)

    def test_a_long_bottom_hold_runs_at_the_ordinary_step_between_two_fine_windows(self):
        w = run.WAVES["z-10ms-12Vps"]
        fall, back = (s for s in w.segments if s.name in ("fall", "return"))
        pad = run.supply.WINDOW_PAD_S
        self.assertEqual(w.fine, ((fall.t0 - pad, fall.t1 + run.BOTTOM_FINE_S, 1e-8),
                                  (back.t0 - pad, back.t0 + run.FINE_RETURN_S + pad, 1e-8)))
        for other, w2 in run.WAVES.items():
            if w2.fine and w2.stim.bottom_hold is not None and other != "z-10ms-12Vps":
                self.assertEqual(len(w2.fine), 1, other)
                self.assertLessEqual(w2.stim.bottom_hold, run.LONG_HOLD_S, other)
        text = run.deck(unit("full_z-10ms-12Vps_tt_27"))
        self.assertIn(f"Vtick tick 0 pulse(0 1 {fall.t0 - pad:.12g} ", text)
        self.assertIn(f"Vtick2 tick2 0 pulse(0 1 {back.t0 - pad:.12g} ", text)
        self.assertIn("Rtick2 tick2 0 1k", text)
        self.assertIn("let dtw = dt * (((tm ge ", text)
        self.assertNotIn("tick2", run.deck(unit("full_z-100us-100ns_tt_27")))
        self.assertNotIn(" gt 0)", run.deck(unit("full_z-100us-100ns_tt_27")))

    def test_a_partial_submission_can_tag_its_job_directories(self):
        members = [u for u in run.units() if "z-10ms" in u.uid and u.group == "full"]
        jobs = run.jobs_for(members, Path("/out"))
        self.assertEqual(jobs, [(Path("/out/full"), members)])
        self.assertEqual(run.jobs_for(members, Path("/out"), "-longhold"), [(Path("/out/full-longhold"), members)])

    def test_a_fast_ramp_keeps_its_step_over_the_ramp_and_50us_of_hold(self):
        for wid in ("W-fast", "W-100us", "4c-cold-W-fast", "4c-cold-W-100us"):
            w = run.WAVES[wid]
            self.assertEqual(len(w.fine), 1)
            start, end, step = w.fine[0]
            self.assertEqual(start, 0.0)
            self.assertEqual(step, w.max_step)
            self.assertAlmostEqual(end, w.t_recover + run.HOLD_FINE_S)
            self.assertEqual(w.tmax, run.ORDINARY_STEP)
        for wid in ("W-slow", "qs-sweep", "rr-0p60-1us-12Vps", "4c-step"):
            self.assertEqual(run.WAVES[wid].tmax, run.SLOW_STEP)
        self.assertIsNone(run.WAVES["W-slow"].fine)
        self.assertIsNone(run.WAVES["qs-sweep"].t_recover)

    def test_no_deck_forces_the_bias(self):
        for uid in ("full_z-1us-100ns_tt_m40", "nostartup_rr-0p30-100us-0p12Vpus_ss_125",
                    "full_fast10us_ff_mm_27_s200", "mm_off_slow100ms_tt_mm_125_s010", "full_dc_ff_27"):
            text = run.deck(unit(uid))
            for card in (".ic ", ".nodeset", "initial_conditions"):
                self.assertNotIn(card, text.lower(), uid)

    def test_the_seed_follows_the_title_line(self):
        u = unit("full_slow100ms_ss_mm_m40_s007")
        lines = run.deck(u).splitlines()
        self.assertTrue(lines[0].startswith("* "))
        self.assertEqual(lines[1], ".options seed=7")
        self.assertIn("mos_ss_mismatch", lines[2])
        self.assertIn("hbt_typ_mismatch", "\n".join(lines))
        self.assertIn("res_typ_mismatch", "\n".join(lines))
        self.assertIn("cap_typ_mismatch", "\n".join(lines))
        plain = run.deck(unit("full_dc_ss_m40")).splitlines()
        self.assertFalse(any(ln.startswith(".options seed") for ln in plain))
        self.assertIn("mos_ss", plain[1])  # line 2 after the title: the MOS section

    def test_mm_off_passes_mm_ok_zero_to_every_instance_and_full_to_none(self):
        text = run.NETLIST.read_text()
        off = run.dut_netlist("mm_off", text).splitlines()
        instances = [ln for ln in off if ln.startswith("X")]
        self.assertEqual(len(instances), 29)
        self.assertTrue(all(ln.endswith(" mm_ok=0") for ln in instances))
        for variant in ("full", "plain", "nostartup"):
            self.assertNotIn("mm_ok", run.dut_netlist(variant, text))
        self.assertEqual(run.dut_netlist("plain", text), run.dut_netlist("full", text))

    def test_nostartup_removes_exactly_the_startup_instances(self):
        text = run.NETLIST.read_text()
        full = run.dut_netlist("full", text).splitlines()
        cut = run.dut_netlist("nostartup", text).splitlines()
        self.assertEqual({ln.split()[0] for ln in set(full) - set(cut)}, set(por_vref.STARTUP))
        self.assertNotIn("su_on", "\n".join(cut))
        self.assertNotIn("v(xdut.su_on)", run.deck(unit("nostartup_4a-100ns_tt_27")))
        self.assertIn("v(xdut.su_on)", run.deck(unit("full_4a-100ns_tt_27")))

    def test_the_control_is_the_shared_split_of_the_export_and_refuses_a_lost_device_alike(self):
        text = run.NETLIST.read_text()
        for cold in (False, True):
            rest, _ = por_vref.split_startup(por_vref.export_lines(text, cold))
            self.assertEqual(run.dut_netlist("nostartup", text, cold), "\n".join(rest) + "\n")
        lost = "\n".join(ln for ln in text.splitlines()
                         if ln.split()[:1] not in (["XQ3"], ["XMSUSW"])) + "\n"

        def refusal(render):
            with self.assertRaises(SystemExit) as refused:
                render()
            return str(refused.exception)

        self.assertEqual(refusal(lambda: run.dut_netlist("nostartup", lost)),
                         refusal(lambda: por_vref.split_startup(por_vref.export_lines(lost))))
        self.assertIn("['XQ3', 'XMSUSW']", refusal(lambda: run.dut_netlist("nostartup", lost)))

    def test_a_timed_nostartup_deck_puts_the_startup_devices_back_for_the_dc_calibration(self):
        for attempt in (0, 4):
            text = run.deck(unit("nostartup_4a-100ns_tt_27"), attempt)
            self.assertIn(".param dc_calibration=1", text)
            block = text[text.index(".if (dc_calibration)"):text.index(".endif")]
            self.assertEqual([ln.split()[0] for ln in block.splitlines()[1:]], list(por_vref.STARTUP))
            self.assertEqual(block.splitlines()[1], "XQ3 su_c na vss vss npn13G2 Nx=1"
                             + (" selft=0" if attempt == 4 else ""))
            self.assertLess(text.index(".endif"), text.index(".ends"))
            self.assertIn("alterparam dc_calibration=0\nreset", text)
        self.assertNotIn("dc_calibration", run.deck(unit("nostartup_4a-100ns_tt_27"), legacy=True))
        self.assertNotIn("dc_calibration", run.deck(unit("full_4a-100ns_tt_27")))

    def test_decks_print_scalars_only(self):
        for uid in ("full_4a-1ns_tt_27", "full_qs-sweep_ff_125", "full_W-slow_ss_m40",
                    "full_fast10us_tt_mm_27_s001", "full_dc_tt_27", "nostartup_vl-1ms-0p12Vpus_ff_27"):
            text = run.deck(unit(uid))
            printed = [ln for ln in text.splitlines() if ln.startswith("print ")]
            self.assertGreaterEqual(len(printed), 1, uid)  # `reached`, then the reductions
            names = run.measurement_names(unit(uid))
            if unit(uid).kind != "dc":  # a DC sweep has no transient to guard
                self.assertIn("reached", names)
            self.assertNotIn("rec", names)
            self.assertNotIn("vrec", names)
            for vector in ("dt", "tm", "dtw", "dto", "diff("):
                self.assertNotIn(vector, printed[-1].split())

    def test_measurement_names_need_no_dut_export(self):
        uids = ("full_4b-od-3us_tt_27", "full_dc_tt_27", "full_fast10us_tt_mm_27_s001")
        expected = {uid: run.measurement_names(unit(uid)) for uid in uids}
        with mock.patch.object(run, "NETLIST") as netlist:
            netlist.read_text.side_effect = AssertionError("the DUT export was read")
            for uid in uids:
                self.assertEqual(run.measurement_names(unit(uid)), expected[uid], uid)

    def test_wave_decks_guard_against_an_aborted_analysis(self):
        text = run.deck(unit("full_rr-0p30-1us-0p12Vpus_tt_27"))
        control = text[text.index(".control"):]
        self.assertIn("if reached eq 0\n  quit 1\nend", control)
        self.assertLess(control.index("print reached"), control.index("meas tran"))

    def test_each_dip_deck_samples_the_released_state_and_the_bottom(self):
        names = run.measurement_names(unit("full_4b-od-3us_tt_27"))
        for name in ("vref_predip", "ic1_predip", "vref_bottom", "ic1_bottom", "vdd_bottom",
                     "v_na_bottom", "v_su_on_bottom", "t_last_out_dc", "vref_dc", "vmax_rec", "vmin_rec",
                     "step_window", "step_out", "t_active"):
            self.assertIn(name, names)
        ramp = run.measurement_names(unit("full_W-1ms_tt_27"))
        self.assertNotIn("vref_predip", ramp)
        self.assertIn("t_last_out_dc", ramp)

    @unittest.skipUnless(shutil.which("ngspice"), "ngspice is required for the transient probe")
    def test_offset_endpoint_uses_dc_for_both_settling_and_state(self):
        # Run the generated recovery measurements on a known voltage trajectory.
        # The source has DC 0.500 V and spends the first millisecond of the
        # recovery at 0.514 V before settling to 0.509 V (inside the DC band).
        u = unit("full_W-1ms_tt_27")
        w = run.WAVES[u.name]
        t = w.t_recover
        circuit = ["Offset endpoint", "Vdd vdd 0 1.2", "Rdd vdd 0 1k",
                   f"Vref vref 0 DC 0.5 PWL(0 .514 {t + .001} .514 {t + .001001} .509)",
                   ".control", "set numdgt=10"]
        for line in run.wave_control(u, 0):
            # The test source supplies vref directly, with no DUT internals.
            if line.startswith("save "):
                line = "save v(vref) v(vdd)"
            if line.startswith("meas tran ") and "v(vref)" not in line:
                continue
            circuit.append(line)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "probe.spice"
            path.write_text("\n".join([*circuit, ".endc", ".end", ""]))
            result = subprocess.run(["ngspice", "-b", str(path)], capture_output=True,
                                    text=True, check=True)
        v = record.parse(result.stdout)
        self.assertEqual(v["vref_dc"], 0.500)
        self.assertAlmostEqual(v["vref_end"], 0.509)
        self.assertAlmostEqual(record.settling(v, t)[0], 0.001, delta=2e-6)
        self.assertTrue(record.started({**v, "ic1_end": 4e-7}, None))
        self.assertFalse(record.started({**v, "ic1_end": 4e-7, "vref_end": 0.514}, None))

    def test_jobs_are_sliced_inside_the_fleet_ceiling(self):
        members = [u for u in run.units() if u.group == "mm-tt"]
        size, timeout = run.job_size("mm-tt")
        self.assertLessEqual(size * timeout / run.WORKERS + run.JOB_OVERHEAD_S, run.FLEET_JOB_CEILING_S)
        jobs = run.jobs_for(members, Path("/tmp/x"))
        self.assertEqual(sum(len(part) for _, part in jobs), len(members))
        self.assertTrue(all(len(part) <= size for _, part in jobs))
        self.assertEqual(len({d for d, _ in jobs}), len(jobs))

    def test_mm_grid_is_200_draws_at_three_corners_and_three_temperatures(self):
        full = [u for u in run.units() if u.kind == "mm" and u.variant == "full"]
        self.assertEqual(len(full), 3 * 3 * 2 * run.MM_SAMPLES)
        self.assertEqual({u.corner for u in full}, {"tt_mm", "ss_mm", "ff_mm"})
        self.assertEqual({u.seed for u in full}, set(range(1, run.MM_SAMPLES + 1)))
        self.assertEqual(len({u.uid for u in run.units()}), len(run.units()))


class CriteriaTests(unittest.TestCase):
    def test_started_needs_current_and_band(self):
        self.assertTrue(record.started({"ic1_end": 4e-7, "vref_end": 0.5}, 0.5))
        self.assertFalse(record.started({"ic1_end": 1e-12, "vref_end": 0.5}, 0.5))
        self.assertFalse(record.started({"ic1_end": 4e-7, "vref_end": 0.52}, 0.5))
        self.assertIsNone(record.started({"ic1_end": 4e-7, "vref_end": 0.5}, None))
        self.assertTrue(record.started({"ic1_end": 4e-7, "vref_end": 0.54}, 0.5, band=False))
        self.assertIsNone(record.started({"ic1_end": None}, 0.5))

    def test_wrong_state_names_the_degenerate_state(self):
        self.assertEqual(record.wrong_state({"ic1_end": 1e-12, "vref_end": 0.5}, 0.5),
                         "degenerate: no Q1 current, vref held up by R3 current alone")
        self.assertEqual(record.wrong_state({"ic1_end": 1e-12, "vref_end": 0.1}, 0.5),
                         "off: no Q1 current, vref collapsed")
        self.assertEqual(record.wrong_state({"ic1_end": 4e-7, "vref_end": 0.6, "v_su_on_end": 1.2}, 0.5),
                         "startup switch still on: vref held high")
        self.assertEqual(record.wrong_state({"ic1_end": 4e-7, "vref_end": 0.6, "v_su_on_end": 0.0}, 0.5),
                         "active but out of band (+20.0 %)")
        self.assertEqual(record.wrong_state({"ic1_end": 4e-7, "vref_end": 0.5}, 0.5),
                         "active but out of band (+0.0 %)")

    def test_settling_time_is_measured_from_the_recovery(self):
        v = {"t_last_out_dc": 0.0022, "vref_dc": 0.5, "vref_end": 0.5, "vmax_rec": 0.52,
             "vmin_rec": 0.44, "vmin_after": 0.495}
        for got, want in zip(record.settling(v, 0.0021), (100e-6, 0.02, 0.06)):
            self.assertAlmostEqual(got, want)
        self.assertEqual(record.settling(v, 0.0023)[0], 0.0)
        self.assertEqual(record.settling({"vref_end": 0.5}, 0.0021), (None, None, None))
        self.assertEqual(record.settling(v, None), (None, None, None))

    def test_archived_extrema_can_establish_zero_settling_only(self):
        v = {"vref_end": 0.509, "vmin_rec": 0.485, "vmax_rec": 0.514, "t_last_out": 0.0022}
        time, over, under = record.settling(v, 0.002, 0.500)
        self.assertIsNone(time)
        self.assertAlmostEqual(over, 0.005)
        self.assertAlmostEqual(under, 0.024)
        self.assertEqual(record.settling({**v, "vmin_rec": 0.495, "vmax_rec": 0.509},
                                         0.002, 0.500)[0], 0)

    def test_released_before_dip(self):
        self.assertEqual(record.released_before_dip({"ic1_predip": 4e-7, "vref_predip": 0.5}, 0.5),
                         "correct")
        self.assertEqual(record.released_before_dip({"ic1_predip": 4e-7, "vref_predip": 0.55}, 0.5),
                         "not correct")
        self.assertEqual(record.released_before_dip({"ic1_predip": 1e-12, "vref_predip": 0.5}, 0.5),
                         "not correct")
        self.assertEqual(record.released_before_dip({}, 0.5), "undetermined")

    def test_stats_and_lowest_in_tolerance(self):
        s = record.stats([1.0, 2.0, 3.0])
        self.assertEqual((s["n"], s["mean"], s["sigma"], s["min"], s["max"]), (3, 2.0, 1.0, 1.0, 3.0))
        self.assertIsNone(record.stats([1.0])["sigma"])
        self.assertEqual(record.stats([])["n"], 0)
        self.assertEqual(record.lowest_in_tolerance({"vdd_out_max": 1.32}), "none")
        self.assertEqual(record.lowest_in_tolerance({"vdd_out_max": 0.9}), "0.905")
        self.assertEqual(record.lowest_in_tolerance({}), "n/a")


class CampaignTests(unittest.TestCase):
    def test_a_unit_is_read_from_its_first_passing_attempt(self):
        def entry(uid, status):
            return {"id": uid, "status": status, "deck_sha256": "x"}

        dc = "full_dc_tt_27"
        runs = [(0, Path("/a"), {"units": [entry(dc, "fail"), entry("full_dc_ss_27", "pass")]},
                lambda uid: "", lambda uid: "doAnalyses: TRAN: Timestep too small"),
                (1, Path("/b"), {"units": [entry(dc, "pass")]},
                 lambda uid: "reached = 1.0\nvref_120 = 4.98e-01\n", lambda uid: "")]
        campaign = record.Campaign(runs)
        self.assertEqual(campaign.attempts[dc], 1)
        self.assertEqual(campaign.measured[dc]["vref_120"], 0.498)
        self.assertEqual(campaign.failures[dc][0][1], "doAnalyses: TRAN: Timestep too small")
        self.assertEqual(campaign.unfinished, {})
        self.assertEqual(campaign.incomplete, {"full_dc_ss_27": ["positive vref_120"]})
        self.assertEqual(campaign.jobs[0][2]["units"][0]["id"], dc)

    def test_an_unfinished_unit_keeps_its_last_failure(self):
        entry = {"id": "full_dc_ff_27", "status": "fail"}
        campaign = record.Campaign([(0, Path("/a"), {"units": [entry]}, lambda uid: "",
                                    lambda uid: "Timestep too small")])
        self.assertEqual(campaign.unfinished, {"full_dc_ff_27": entry})
        self.assertNotIn("full_dc_ff_27", campaign.measured)

    def test_a_report_with_no_units_is_refused(self):
        with self.assertRaises(ValueError):
            record.Campaign([(0, Path("/a"), {"units": []}, lambda uid: "", lambda uid: "")])

    def test_a_record_part_keeps_only_its_groups(self):
        ids = ["full_dc_tt_27", "full_fast10us_tt_mm_27_s001", "mm_off_fast10us_tt_mm_27_s001"]
        report = {"units": [{"id": i, "status": "pass", "deck_sha256": "x"} for i in ids]}
        stdout = lambda uid: "vref_120 = 0.5\n" if uid.endswith("_dc_tt_27") else "reached = 1\nic1_end = 4e-7\nvref_end = 0.5\n"
        campaign = record.Campaign([(0, Path("/a"), report, stdout, lambda uid: "")])
        self.assertEqual(set(campaign.measured), set(ids))
        waves = record.filter_campaign(campaign, "waves")
        self.assertEqual(set(waves.measured), {"full_dc_tt_27"})
        self.assertEqual(waves.jobs[0][2]["units"], [{"id": "full_dc_tt_27", "status": "pass", "deck_sha256": "x"}])
        mm = record.filter_campaign(record.Campaign([(0, Path("/a"), json.loads(json.dumps(report)),
                                                     stdout, lambda uid: "")]), "mm")
        self.assertEqual(set(mm.measured), set(ids[1:]))
        self.assertEqual(mm.jobs[0][0], 0)

    def test_mm_tables_name_the_worst_point_and_the_control_passes_at_zero_spread(self):
        def draw(uid, vref, ic1=4e-7):
            return {"id": uid, "status": "pass", "deck_sha256": "x"}, f"reached = 1\nvref_end = {vref}\nic1_end = {ic1}\nvref_peak = 0.7\n"

        runs = []
        for corner in ("tt_mm", "ss_mm"):
            spreads = {"tt_mm": (0.50, 0.52), "ss_mm": (0.46, 0.54)}
            for k, (vref, ic1) in enumerate([(*spreads[corner][:1], 4e-7), (spreads[corner][1], 4e-7),
                                             (0.49, 1e-12)], 1):
                runs.append(draw(f"full_fast10us_{corner}_27_s{k:03d}", vref, ic1))
            runs.append(draw(f"plain_fast10us_{corner.removesuffix('_mm')}_27", 0.50))
            for k in (1, 2):
                runs.append(draw(f"mm_off_fast10us_{corner}_27_s{k:03d}", 0.501))
        campaign = record.Campaign([(0, Path("/a"), {"units": [e for e, _ in runs]},
                                    lambda uid: next(s for e, s in runs if e["id"] == uid), lambda uid: "")])
        campaign.verify_decks = lambda netlist: None
        md = record.markdown(campaign, "t", "mm")
        self.assertIn("**ss_mm, 27 C, `fast10us`**: 3 draws attempted, seeds 1 to 3; 3 classified, 0 unfinished or incomplete; started 2, **not started 1** (seeds 3)", md)
        self.assertIn("Largest `vref` spread among the draws that finished: **ss_mm / 27 C / `fast10us`** at 56.57 mV", md)
        self.assertIn("plain-section value 0.5000 V", md)
        self.assertIn("| `full_fast10us_ss_mm_27_s003` | degenerate: no Q1 current, vref held up by R3 current alone |", md)
        self.assertIn("| 0.000000 | 0.5010 | 0.5000 | +1.0 |", md)  # mm_off spread, mean, plain, shift
        self.assertIn("degenerate: no Q1 current, vref held up by R3 current alone", md)
        self.assertIn("the same die `3` on the `slow100ms` ramp", md)

    def test_unfinished_draws_and_repeated_first_attempts_are_counted_apart(self):
        done, lost = "full_fast10us_tt_mm_27_s001", "full_fast10us_tt_mm_27_s002"
        plain = "plain_fast10us_tt_27"
        good = "reached = 1\nvref_end = 0.5\nic1_end = 4e-7\n"

        def report(*units):
            return {"units": [{"id": i, "status": s, "deck_sha256": "x"} for i, s in units]}

        campaign = record.Campaign([
            (0, Path("/a"), report((done, "pass"), (lost, "error"), (plain, "pass")),
             lambda uid: good, lambda uid: ""),
            (0, Path("/b"), report((plain, "pass")), lambda uid: good, lambda uid: "")])
        tables = "\n".join(record.mm_tables(campaign))
        self.assertIn("2 draws attempted, seeds 1 to 2; 1 classified, 1 unfinished or incomplete", tables)
        attempts = "\n".join(record.attempt_lines(campaign))
        self.assertIn("0 of the 1 rerun units finished at a later attempt", attempts)
        self.assertIn(f"1 ran more than once and are read from attempt 0: `{plain}`", attempts)

    def test_incomplete_pass_can_be_recovered_by_a_later_schematic_attempt(self):
        uid = "full_fast10us_tt_mm_27_s001"
        report = {"units": [{"id": uid, "status": "pass"}]}
        incomplete = (0, Path("/a"), report, lambda uid: "reached = 1", lambda uid: "")
        finished = (2, Path("/b"), report, lambda uid: "reached = 1\nic1_end = 4e-7\nvref_end = 0.5",
                    lambda uid: "")
        campaign = record.Campaign([incomplete])
        self.assertNotIn(uid, campaign.measured)
        self.assertEqual(campaign.incomplete[uid], ["vref_end", "ic1_end"])
        stats = "\n".join(record.mm_tables(campaign))
        self.assertIn("0 classified, 1 unfinished or incomplete; started 0, **not started 0**", stats)
        self.assertNotIn("No draw failed", stats)
        recovered = record.Campaign([incomplete, finished])
        self.assertEqual(recovered.incomplete, {})
        self.assertEqual(recovered.attempts[uid], 2)
        self.assertIn(uid, recovered.measured)

    def test_model_results_are_isolated_even_when_a_schematic_attempt_exists(self):
        dip = "full_z-1us-100ns_tt_27"
        twin = "nostartup_z-1us-100ns_tt_27"
        mm = "full_fast10us_tt_mm_27_s001"
        values = "reached = 1\nvref_end = 0.5\nic1_end = 4e-7\nvref_predip = 0.5\nic1_predip = 4e-7"
        dc = "full_dc_tt_27"
        entries = [{"id": dc, "status": "pass"}, {"id": dip, "status": "fail"},
                   {"id": twin, "status": "pass"}]
        runs = [(0, Path("/a"), {"units": entries},
                 {dc: "vref_120 = 0.5", dip: "", twin: "reached = 1\nvref_end = 0.1\nic1_end = 0"}.get,
                 lambda uid: ""),
                (4, Path("/b"), {"units": [{"id": uid, "status": "pass"} for uid in (dip, mm, twin)]},
                 lambda uid: values, lambda uid: "")]
        campaign = record.Campaign(runs)
        self.assertEqual(set(campaign.measured), {dc, twin})
        self.assertIn(dip, campaign.unfinished)
        self.assertEqual(campaign.measured[twin]["vref_end"], 0.1)
        self.assertEqual(set(campaign.model_variants), {dip, mm, twin})
        self.assertIn(dip, "\n".join(record.model_variant_lines(campaign)))
        refs = {("tt", 27): {"vref_120": 0.5}}
        self.assertIn("full**: 0 reported dip units", "\n".join(record.restart_summary(campaign, refs)))
        self.assertIn("so no restart was asked of it): 0, of which 0 never started (no Q1 current 1 us "
                      "before the fall) and 0 were active but outside the band; undetermined: 1",
                      "\n".join(record.restart_summary(campaign, refs)))
        # A copy active but out of band before the dip is not a start-up miss.
        off_band = {**campaign.measured[twin], "vref_predip": 0.515, "ic1_predip": 4e-7}
        campaign.measured[twin] = off_band
        self.assertIn("of it): 1, of which 0 never started", "\n".join(record.restart_summary(campaign, refs)))
        campaign.measured[twin] = {**off_band, "ic1_predip": 1e-12}
        self.assertIn("of it): 1, of which 1 never started", "\n".join(record.restart_summary(campaign, refs)))
        self.assertIn("no result", record.repair_of(campaign, unit(twin), refs)[1])
        self.assertIn("No schematic mismatch draw", "\n".join(record.mm_tables(campaign)))
        self.assertIn("| full | 405 | 0 |", record.coverage_lines(campaign, "waves"))

    def test_end_voltage_range_and_activation_use_their_declared_populations(self):
        uid = "full_fast10us_tt_mm_27_s"
        draws = [(0.50, 4e-7, 20e-6), (0.51, 4e-7, 5e-6), (0.10, 1e-12, None)]
        streams = {}
        for seed, (vref, ic1, t) in enumerate(draws, 1):
            streams[f"{uid}{seed:03d}"] = (f"reached = 1\nvref_end = {vref}\nic1_end = {ic1}\n"
                                            + (f"t_active = {t}" if t else ""))
        campaign = record.Campaign([(0, Path("/a"), {"units": [{"id": k, "status": "pass"} for k in streams]},
                                     streams.get, lambda uid: "")])
        lines = "\n".join(record.mm_tables(campaign))
        self.assertIn("mean 0.5050 V", lines)
        self.assertIn("min 0.1000 max 0.5100", lines)
        self.assertIn("supply at activation mean 0.900 V sigma 424.3 mV", lines)

    def test_append_only_correction_matches_all_archived_recovery_windows(self):
        records = run.HERE / "records"
        bundle = records / "2026-12-28-brownout-restart-a1"
        correction = (records / "2026-12-28-a1-correction.md").read_text()
        streams = json.loads(gzip.decompress((bundle / "stdout.json.gz").read_bytes()))
        reports = json.loads(gzip.decompress((bundle / "reports.json.gz").read_bytes()))
        runs = [(j["attempt"], Path(j["directory"]), j["report"], streams.get, lambda uid: "")
                for j in reports]
        campaign = record.Campaign(runs)
        checked = 0
        for uid, v in campaign.measured.items():
            u = campaign.grid[uid]
            if u.kind != "wave":
                continue
            _, corner, temp = uid.rsplit("_", 2)
            dc = campaign.measured[f"full_dc_{corner}_{temp}"]
            time, over, under = record.settling(v, run.WAVES[u.name].t_recover, dc["vref_120"])
            self.assertIn(f"| `{uid}` | {v['vref_end']:.6f} | {v['vmin_rec']:.6f} | {v['vmax_rec']:.6f} "
                          f"| {over * 1000:.1f} | {under * 1000:.1f} | "
                          f"{'unavailable' if time is None else f'{time * 1e6:g}'} |", correction)
            checked += 1
        self.assertEqual(checked, 12)

    def test_every_deck_connects_all_reference_ports(self):
        ports = next(ln for ln in run.NETLIST.read_text().splitlines()
                     if ln.startswith(".subckt por_vref")).split()[2:]
        for u in run.units():
            call = next(ln for ln in run.deck(u).splitlines() if ln.startswith("Xdut "))
            self.assertEqual(len(call.split()[1:-1]), len(ports), u.uid)

    def test_every_deck_probes_ports_as_top_level_nets(self):
        ports = next(ln for ln in run.NETLIST.read_text().splitlines()
                     if ln.startswith(".subckt por_vref")).split()[2:]
        for u in run.units():
            text = run.deck(u)
            for port in ports:
                self.assertNotIn(f"v(xdut.{port})", text, u.uid)
            saved = next(ln for ln in text.splitlines() if ln.startswith("save v(vdd)"))
            self.assertIn("v(nbias)", saved.split(), u.uid)
            self.assertRegex(text, r"meas (tran|dc) v_nbias_end FIND v\(nbias\) ", u.uid)
            if "meas tran vref_bottom " in text:
                self.assertIn("meas tran v_nbias_bottom FIND v(nbias) ", text, u.uid)

    def test_deck_hashes_bind_to_the_generator(self):
        u = unit("full_4a-100ns_tt_27")
        netlist = run.netlist_text(run.NETLIST.read_bytes())
        for legacy in (False, True):
            with self.subTest(legacy=legacy):
                digest = hashlib.sha256(run.deck(u, legacy=legacy).encode()).hexdigest()
                entry = {"id": u.uid, "status": "pass", "deck_sha256": digest}
                campaign = record.Campaign([(0, Path("/a"), {"units": [entry]}, lambda uid: "", lambda uid: "")])
                campaign.verify_decks(netlist)
                with self.assertRaisesRegex(SystemExit, "does not match this generator"):
                    campaign.verify_decks(netlist.replace(".ends", "R x y 1\n.ends"))

    def test_the_rungs_after_the_model_variant_keep_the_schematic_model(self):
        self.assertEqual(run.MODEL_VARIANT, 4)
        self.assertEqual([rung[2] for rung in run.SOLVERS], [False, False, False, False, True, False, False])
        self.assertEqual([rung[1] for rung in run.SOLVERS[5:]], [1.0, 1.0])
        self.assertEqual(run.SOLVERS[5][0], "cshunt=1e-14 maxord=1 trtol=1 itl4=100")
        self.assertEqual(run.SOLVERS[6][0], "cshunt=1e-14 maxord=1 chgtol=1e-16 reltol=1e-5 abstol=1e-15")
        u = unit("full_slow100ms_ff_mm_m40_s005")
        text = run.deck(u, 5)
        self.assertIn(".options cshunt=1e-14 maxord=1 trtol=1 itl4=100\n", text)
        self.assertNotIn("selft=0", text)
        self.assertIn("tran 2e-05 0.2 0 2e-05 uic", text)
        self.assertIn("attempt 5", text.splitlines()[0])
        self.assertIn("selft=0", run.deck(u, 4))
        # the attempts the archived records name keep their decks
        self.assertEqual(run.SOLVERS[3][0], "cshunt=1e-14 maxord=1")

    def test_an_interrupted_collection_binds_the_submitted_deck_and_says_why(self):
        u = unit("full_W-1ms_tt_27")
        netlist = run.netlist_text(run.NETLIST.read_bytes())
        entry = {"id": u.uid, "status": "error", "deck": "a.spice", "deck_sha256": None,
                 "diagnostics": [{"code": "batch_job_interrupted", "message": "job stayed interrupted"}]}
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            (directory / "decks").mkdir()
            (directory / "decks" / "a.spice").write_text(run.deck(u, 2, netlist))
            campaign = record.Campaign([(2, directory, {"units": [entry]}, lambda uid: "", lambda uid: "")])
            campaign.verify_decks(netlist)
            with self.assertRaisesRegex(SystemExit, "does not match this generator"):
                campaign.verify_decks(netlist.replace(".ends", "R x y 1\n.ends"))
            (directory / "decks" / "a.spice").unlink()
            with self.assertRaisesRegex(SystemExit, "does not match this generator"):
                campaign.verify_decks(netlist)
        self.assertIn("batch job interrupted (Spot reclaimed) before this unit's completion was "
                      "verified; its partial output is not a result",
                      record.failure_text(2, entry, "", u.uid))
        self.assertNotIn("batch job interrupted", record.failure_text(
            2, entry, "doAnalyses: TRAN: Timestep too small; time = 1e-3", u.uid))


class CompletedPointTests(unittest.TestCase):
    """The one-point record over the committed bundles, and reading a bundle
    as campaign runs."""
    A3 = "2026-12-28-mismatch-tt-ss-ff-a3"
    DONE = "2026-12-28-mismatch-ff-m40-slow100ms"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def archived(self, record_id):
        bundle = record.HERE / "records" / record_id
        load = lambda name: json.loads(gzip.decompress((bundle / name).read_bytes()))
        others = load("stdout-other-attempts.json.gz") if (bundle / "stdout-other-attempts.json.gz").is_file() else {}
        return load("reports.json.gz"), load("stdout.json.gz"), others, load("stderr-failed.json.gz")

    def live(self):
        """The campaign the completed record was written from: the a3 bundle
        as `--from` reads it, and this record's own two jobs under OUT."""
        out = self.root / "out"
        reports, stdout, others, failed = self.archived(self.DONE)
        for job in reports:
            if job["directory"].startswith("from/"):
                continue
            directory = out / job["directory"]
            directory.mkdir(parents=True)
            for e in job["report"]["units"]:
                if e["status"] != "pass":
                    dest = directory / "artifacts" / e["id"]
                    dest.mkdir(parents=True)
                    (dest / "stderr.bin").write_text(failed[str(job["attempt"])][e["id"]])
            (directory / "request.json").write_text(json.dumps(
                {"decks": [{"id": e["id"]} for e in job["report"]["units"]],
                 "options": {"ngspice_init": job["ngspice_init"]}}))
            (directory / "report.json").write_text(json.dumps(job["report"]))
            for e in job["report"]["units"]:
                stream = others.get(e["id"], {}).get(str(job["attempt"]), stdout.get(e["id"]))
                if e["status"] == "pass":
                    dest = directory / "artifacts" / e["id"]
                    dest.mkdir(parents=True)
                    (dest / "stdout.bin").write_text(stream)
        return record.filter_campaign(record.Campaign.of_run(out, (self.A3,)), "mm-point")

    def test_the_committed_bundles_complete_the_point_with_its_own_seeds(self):
        campaign = self.live()
        campaign.verify_decks(run.netlist_text(run.NETLIST.read_bytes()))
        slow = record.point_summary(campaign, "ff_mm", -40, "slow100ms")
        fast = record.point_summary(campaign, "ff_mm", -40, "fast10us")
        self.assertEqual((len(slow["draws"]), len(slow["classified"]), slow["unfinished"]), (200, 200, []))
        self.assertEqual([k for k, _ in slow["draws"]], list(range(1, 201)))
        self.assertEqual((len(fast["classified"]), fast["bad"], slow["bad"]), (200, [], []))
        self.assertEqual(slow["settled"]["n"], 200)
        self.assertAlmostEqual(slow["settled"]["mean"], 0.4902, places=4)
        self.assertAlmostEqual(slow["settled"]["sigma"] * 1e3, 18.25, places=2)
        self.assertAlmostEqual(slow["plain"], fast["plain"], places=7)
        retried = [k for k, _ in slow["draws"]
                   if not campaign.origin(record.mm_uid("ff_mm", -40, "slow100ms", k))]
        self.assertEqual(len(retried), 49)
        self.assertEqual({campaign.attempts[record.mm_uid("ff_mm", -40, "slow100ms", k)]
                          for k in retried}, {5, 6})
        self.assertEqual(sum(campaign.attempts[record.mm_uid("ff_mm", -40, "slow100ms", k)] == 6
                             for k in retried), 8)
        self.assertEqual(campaign.origin("plain_slow100ms_ff_m40"), self.A3)
        self.assertEqual(campaign.origin(record.mm_uid("ff_mm", -40, "fast10us", 5)), self.A3)

    def test_the_committed_record_is_what_the_generator_writes_from_its_bundles(self):
        campaign = self.live()
        text = (record.HERE / "records" / f"{self.DONE}.md").read_text()
        self.assertEqual(record.markdown(campaign, self.DONE, "mm-point"), text)
        for needle in ("Distinct classified seeds on `slow100ms`: 200", "No seed above 200 is drawn",
                       "the 49 seeds that aborted", "a difference between the two groups of +6.72 mV",
                       "+1.65 mV on `fast10us` and +1.65 mV on `slow100ms`", "Report scope:",
                       "`set num_threads=1`, 11 job(s).",
                       "The largest gap is seed 22 at 1.14 mV", "141 of the point's seeds also finished",
                       "| ff | -40 | `slow100ms` | 10 | 0.000000 | 0.4890 | 0.4890 | -0.0 | 0.4902 |",
                       "`npn13G2` mismatch is one term", "The `mm_off - plain` column measures that shift",
                       "Attempt 5: `.options cshunt=1e-14 maxord=1 trtol=1 itl4=100`"):
            self.assertIn(needle, text)
        rows = [ln for ln in text.splitlines() if re.match(r"\| \d+ \| ", ln)]
        self.assertEqual(len(rows), 200)
        self.assertTrue(all(ln.count(" | ") == 10 for ln in rows), rows[0])
        self.assertIn(f"| 5 | this record | 5 | 61d063f548e9 | 0.470265 | 0.4071 | yes | record "
                      f"`{self.A3}` | 0 | 0.470265 | +0.8 |", rows)
        self.assertIn("| 7 | this record | 6 | 1ab18938a6ff | 0.497317 | 0.4612 | yes |", rows[6])
        self.assertEqual(sum("attempt 5, schematic Q3 model: Timestep too small" in ln
                             for ln in text.splitlines()), 8)

    def test_a_point_with_unfinished_seeds_keeps_them_visible(self):
        campaign = record.filter_campaign(record.Campaign.of_run(self.root / "none", (self.A3,)), "mm-point")
        text = "\n".join(record.mm_point_lines(campaign))
        self.assertIn("151 classified, 49 unfinished or incomplete", text)
        self.assertIn("Distinct classified seeds on `slow100ms`: 151", text)
        self.assertIn("No seed above 200 is drawn", text)
        self.assertEqual(sum("| unfinished | unfinished | - |" in ln for ln in text.splitlines()), 49)
        self.assertNotIn("Cross-check at a second setting", text)

    def record_command(self, out, *bundles):
        """`record --part mm-point` with the records directory read-only in effect:
        the write is captured, not made."""
        written = {}
        args = ["record", str(out), "zz-not-a-record", "--part", "mm-point"]
        for b in bundles:
            args += ["--from", b]
        with mock.patch.object(Path, "mkdir"), mock.patch.object(Path, "write_bytes"), \
                mock.patch.object(Path, "write_text", lambda p, t, *a, **k: written.update(text=t)), \
                contextlib.redirect_stdout(io.StringIO()), mock.patch.dict(sys.modules, record=record):
            run.main(args)
        return written["text"]

    def test_the_record_command_calls_a_short_point_partial(self):
        text = self.record_command(self.root / "none", self.A3)
        title = text.splitlines()[0]
        self.assertIn("partial (151 of 200 seeds classified)", title)
        self.assertNotIn("completed", title)
        self.assertNotIn("`slow100ms` completed", text)

    def test_the_record_command_names_a_missing_ramp(self):
        self.live()  # OUT now holds this record's own jobs, slow ramp only
        with self.assertRaisesRegex(SystemExit, "none for `fast10us`: add --from"):
            self.record_command(self.root / "out")

    def test_a_standalone_out_needs_the_baseline_named(self):
        self.live()
        out = self.root / "out"
        reports, stdout, others, failed = self.archived(self.DONE)
        for job in reports:  # restore the archived jobs too: every job now sits under OUT
            if not job["directory"].startswith("from/"):
                continue
            directory = out / job["directory"].split("/", 2)[2]
            directory.mkdir(parents=True)
            (directory / "report.json").write_text(json.dumps(job["report"]))
            (directory / "request.json").write_text(json.dumps(
                {"decks": [{"id": e["id"]} for e in job["report"]["units"]]}))
            for e in job["report"]["units"]:
                dest = directory / "artifacts" / e["id"]
                dest.mkdir(parents=True)
                if e["status"] == "pass":
                    text = others.get(e["id"], {}).get(str(job["attempt"]), stdout.get(e["id"]))
                    (dest / "stdout.bin").write_text(text)
                else:
                    (dest / "stderr.bin").write_text(failed[str(job["attempt"])][e["id"]])
        with self.assertRaisesRegex(SystemExit, "name it with --from"):
            self.record_command(out)

    def test_a_failed_tagged_retry_leaves_the_archived_source_and_recovered_count(self):
        uid = record.mm_uid("ff_mm", -40, "slow100ms", 7)
        out = self.root / "out"
        directory = out / "retry6" / "tagged"
        directory.mkdir(parents=True)
        (directory / "request.json").write_text(json.dumps({"decks": [{"id": uid}]}))
        (directory / "report.json").write_text(json.dumps({"units": [{
            "id": uid, "status": "error",
            "deck_sha256": hashlib.sha256(run.deck(unit(uid), 6).encode()).hexdigest()}]}))
        campaign = record.Campaign.of_run(out, (self.DONE,))
        self.assertEqual((campaign.attempts[uid], campaign.origin(uid)), (6, self.DONE))
        text = self.record_command(out, self.DONE)
        self.assertIn("(0 unit(s) with a result)", text)
        self.assertIn(f"| 7 | record `{self.DONE}` | 6 | 1ab18938a6ff | 0.497317 |", text)
        self.assertNotIn("Selection the original aborts made", text)

    def test_a_bundle_with_two_passing_runs_of_one_attempt_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "passed more than once"):
            record.bundle_runs("2026-12-28-mismatch-tt-ss-ff-a2", self.root)

    def test_a_job_archived_by_two_records_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "is read twice"):
            self.record_command(self.root / "none", self.A3, self.DONE)

    def test_the_cross_check_counts_distinct_full_draw_seeds(self):
        campaign = self.live()
        uid = record.mm_uid("ff_mm", -40, "slow100ms", 5)
        chosen = campaign.attempts[uid]
        values = campaign.measured[uid]
        copy = record.Candidate(chosen, {}, "", "", values, [])
        campaign.superseded.setdefault(uid, {})[chosen] = copy  # same setting: not independent
        campaign.superseded["mm_off_is_not_a_draw"] = {0: copy}
        text = "\n".join(record.mm_point_lines(campaign))
        self.assertIn("141 of the point's seeds also finished", text)

    def test_a_bundle_with_model_experiments_is_refused(self):
        with self.assertRaisesRegex(SystemExit, "model experiments"):
            record.bundle_runs("2026-12-28-brownout-restart-a3", self.root)

    def test_a_bundle_is_read_with_each_attempts_own_stream(self):
        s1, s2, s3 = (f"full_slow100ms_ff_mm_m40_s{k:03d}" for k in (1, 5, 7))
        stream = lambda a, v: f"Circuit: * por_vref mm x attempt {a}\nreached = 1\nvref_end = {v}\nic1_end = 5e-7\n"
        def entry(uid, status, attempt):
            return {"id": uid, "status": status, "deck_sha256": hashlib.sha256(
                run.deck(unit(uid), attempt).encode()).hexdigest()}
        # s1 failed once then finished at 2, s2 never finished, s3 finished at 0 and again at 2
        jobs = [{"attempt": 0, "directory": "mm-ff", "ngspice_init": ["set num_threads=1"],
                 "report": {"units": [entry(s1, "error", 0), entry(s2, "error", 0), entry(s3, "pass", 0)]}},
                {"attempt": 2, "directory": "retry2/mm-ff", "ngspice_init": ["set num_threads=1"],
                 "report": {"units": [entry(s1, "pass", 2), entry(s2, "error", 2), entry(s3, "pass", 2)]}}]
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp) / "records" / "b"
            bundle.mkdir(parents=True)
            for name, obj in (("reports.json.gz", jobs),
                              ("stdout.json.gz", {s1: stream(2, 0.5), s3: stream(0, 0.4)}),
                              ("stdout-other-attempts.json.gz", {s3: {"2": stream(2, 0.52)}}),
                              ("stderr-failed.json.gz", {"0": {s1: "Timestep too small; time = 0.0778",
                                                                s2: "Timestep too small; time = 0.0779"},
                                                         "2": {s2: "singular matrix"}})):
                (bundle / name).write_bytes(gzip.compress(json.dumps(obj).encode(), mtime=0))
            out = Path(tmp) / "out"
            with mock.patch.object(record, "HERE", Path(tmp)):
                campaign = record.Campaign.of_run(out, ("b",))
                campaign.verify_decks(run.netlist_text(run.NETLIST.read_bytes()))
                self.assertEqual(campaign.origin(s2), "b")
                self.assertEqual(campaign.attempts, {s1: 2, s2: 2, s3: 0})  # an unfinished unit keeps its last run
                self.assertNotIn(s2, campaign.measured)
                self.assertEqual(campaign.measured[s1]["vref_end"], 0.5)
                self.assertEqual(campaign.measured[s3]["vref_end"], 0.4)
                self.assertEqual(campaign.superseded[s3][2].values["vref_end"], 0.52)
                self.assertIn("0.0778", campaign.failures[s1][0][1])
                self.assertIn("Timestep too small; time = 0.0779", campaign.failures[s2][0][1])
                self.assertIn("singular matrix", campaign.failures[s2][2][1])
                self.assertEqual(campaign.thread_settings[str(out / "from" / "b" / "mm-ff")], ["set num_threads=1"])
                with mock.patch.object(run, "launch") as launch, contextlib.redirect_stdout(io.StringIO()), \
                        mock.patch.dict(sys.modules, record=record):
                    self.assertEqual(run.main(["retry", str(out), "_m40_s005", "--attempt", "5", "--dry-run",
                                               "--from", "b"]), 0)
                    launch.assert_not_called()
                    self.assertEqual(run.main(["retry", str(out), "_m40_s00[157]", "--attempt", "6", "--dry-run",
                                               "--from", "b", "--again"]), 0)
                request = lambda n: json.loads(next((out / n / "preview").glob("*/request.json")).read_text())
                self.assertEqual([d["id"] for d in request("retry5")["decks"]], [s2])
                self.assertEqual([d["id"] for d in request("retry6")["decks"]], [s1, s2])
                with self.assertRaisesRegex(SystemExit, "no archived reports"):
                    record.bundle_runs("2026-12-28-a1-correction", out)


class A2CorrectionTests(unittest.TestCase):
    records = Path(__file__).resolve().parents[1] / "por-vref-brownout" / "records"

    def reports(self, name):
        path = self.records / f"2026-12-28-{name}-a2" / "reports.json.gz"
        attempts = {}
        for job in json.loads(gzip.decompress(path.read_bytes())):
            for entry in job["report"]["units"]:
                attempts.setdefault(entry["id"], []).append((job["attempt"], entry["status"]))
        return attempts

    def test_the_correction_matches_the_archived_attempts(self):
        text = (self.records / "2026-12-28-a2-correction.md").read_text()
        for name, partial in (("brownout-restart", 15), ("mismatch-tt-ss-ff", 6)):
            missing = [uid for uid, runs in self.reports(name).items()
                       if "pass" not in {s for _, s in runs} and len({a for a, _ in runs}) == 1]
            self.assertEqual(len(missing), partial)
            for uid in missing:
                self.assertIn(f"`{uid}`", text)
        mm = self.reports("mismatch-tt-ss-ff")
        for corner in run.MM_CORNERS:
            for temp in run.TEMPS:
                for ramp in run.MM_RAMPS:
                    draws = [mm[u.uid] for u in run.units()
                             if u.kind == "mm" and u.variant == "full"
                             and (u.corner, u.temp, u.name) == (corner, temp, ramp)]
                    done = sum("pass" in {s for _, s in runs} for runs in draws)
                    self.assertRegex(text, rf"\| {corner} \| {temp} \| `{ramp}` \| {len(draws)} \| "
                                           rf"{done} \| \d+ \| {len(draws) - done} \|")


class LabelTests(unittest.TestCase):
    def test_active_states_below_the_model_vbe_range_are_labelled(self):
        v = {"ic1_end": 7e-7, "vref_end": 0.519, "v_na_end": 0.5117, "v_ne_end": 0.4375}
        row = record.wave_row(run.WAVES["W-1ms"], v, 0.519, "full")
        self.assertIn("correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V)", row)
        inside = {**v, "v_na_end": 0.7398, "v_ne_end": 0.6976}
        self.assertNotIn("extrapolation", record.wave_row(run.WAVES["W-1ms"], inside, 0.519, "full"))
        self.assertEqual(record.extrapolation({**v, "ic1_end": 1e-12}), "")

    def test_start_up_evidence_is_inherited_only_for_the_same_netlist(self):
        start_up = SIM / "por-vref-startup" / "records" / "2026-12-26-pvt-spec.md"
        recorded = re.search(r"DUT netlist: `design/por_vref\.spice`, sha256 `([0-9a-f]{64})`",
                             start_up.read_text())[1]
        self.assertIn("the same netlist as", record.startup_identity(recorded))
        # The `nbias` port (issue #85) changed the export after those records; the
        # rerun on the exported schematic is the record that carries the current hash.
        current = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
        self.assertNotEqual(current, recorded)
        self.assertIn(f"the same netlist as start-up record(s) `2026-12-28-pvt-spec-cshunt-4port`",
                      record.startup_identity(current))
        self.assertIn("**differs**", record.startup_identity("0" * 64))
        self.assertIn("do not describe this circuit", record.startup_identity("0" * 64))


class CommandTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "campaign"
        self.out.mkdir()
        self.launch = self.patch(mock.patch.object(run, "launch"))
        self.patch(mock.patch.dict(sys.modules, record=record))
        self.patch(mock.patch.object(run, "capacity", "spot"))

    def patch(self, patcher):
        """``enterContext`` for the Python 3.10 floor of sim/toolchain.json."""
        value = patcher.start()
        self.addCleanup(patcher.stop)
        return value

    def job(self, path, uid, *, status=None, stdout="", refused=False):
        directory = self.out / path
        directory.mkdir(parents=True)
        (directory / "request.json").write_text(json.dumps({"decks": [{"id": uid}]}))
        if refused:
            (directory / "stdout.json").write_text('{"error": {"code": "batch_no_capacity"}}')
        if status:
            entry = {"id": uid, "status": status, "deck_sha256": hashlib.sha256(
                     run.deck(unit(uid), record.attempt_of(directory)).encode()).hexdigest()}
            (directory / "report.json").write_text(json.dumps({"units": [entry]}))
            dest = directory / "artifacts" / uid
            dest.mkdir(parents=True)
            (dest / "stdout.bin").write_text(stdout)

    def test_retry_preview_never_launches(self):
        uid = "full_z-1us-100ns_tt_27"
        self.job("full", uid, status="timeout")
        with contextlib.redirect_stdout(io.StringIO()):
            result = run.main(["retry", str(self.out), "--attempt", "1", "--dry-run",
                               "--capacity", "on-demand"])
        self.assertEqual(result, 0)
        self.launch.assert_not_called()
        request = json.loads((self.out / "retry1/preview/full/request.json").read_text())
        self.assertEqual(request["decks"][0]["id"], uid)
        self.assertEqual(request["batch"]["capacity"], "on-demand")
        self.assertFalse((self.out / "retry1/full").exists())

    def test_retry_refuses_an_archived_campaign_of_another_generator(self):
        bundle = run.HERE / "records" / "2026-12-28-mismatch-tt-ss-ff-a1"
        reports = json.loads(gzip.decompress((bundle / "reports.json.gz").read_bytes()))
        uid = "full_slow100ms_tt_mm_m40_s001"
        entry = next(e for j in reports if j["attempt"] == 0
                     for e in j["report"]["units"] if e["id"] == uid)
        self.assertEqual(entry["status"], "timeout")
        directory = self.out / "mm-tt"
        directory.mkdir()
        (directory / "request.json").write_text(json.dumps({"decks": [{"id": uid}]}))
        (directory / "report.json").write_text(json.dumps({"units": [entry]}))
        for dry in (["--dry-run"], []):
            with self.subTest(dry=dry), contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaisesRegex(SystemExit, "does not match this generator"):
                    run.main(["retry", str(self.out), "--attempt", "1", *dry])
        self.assertFalse((self.out / "retry1").exists())
        self.launch.assert_not_called()

    def test_request_pins_one_simulator_thread_without_changing_decks(self):
        u = unit("full_z-1us-100ns_tt_27")
        directory = self.out / "full"
        payload = json.loads(run.write_job(directory, [u], 0).read_text())
        self.assertEqual(payload["options"]["ngspice_init"], ["set num_threads=1"])
        self.assertEqual((directory / "decks" / f"{u.uid}.spice").read_text(), run.deck(u))
        self.assertNotIn("num_threads", run.deck(u))
        campaign = record.Campaign.of_run(self.out)
        self.assertIn("`set num_threads=1`, 1 job(s)", "\n".join(record.fleet_lines(campaign)))

    def test_a_later_attempt_supplies_the_whole_missing_recovery_measurement(self):
        uid = "full_z-1us-100ns_tt_27"
        end = "reached = 1\nic1_end = 8e-7\nvref_end = 0.498\n"
        self.job("dc", "full_dc_tt_27", status="pass", stdout="vref_120 = 0.498")
        self.job("full", uid, status="pass", stdout=end + "vmin_rec = -0.05\nvmax_rec = 1.19\n")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(run.main(["retry", str(self.out), "--attempt", "1", "--dry-run"]), 0)
        self.assertIn("--missing-timing", output.getvalue())
        self.assertFalse((self.out / "retry1").exists())
        with contextlib.redirect_stdout(io.StringIO()):
            run.main(["retry", str(self.out), "--attempt", "1", "--dry-run", "--missing-timing"])
        request = json.loads((self.out / "retry1/preview/full/request.json").read_text())
        self.assertEqual([d["id"] for d in request["decks"]], [uid])
        shutil.rmtree(self.out / "retry1")

        timed = end + ("vmin_rec = -0.06\nvmax_rec = 1.18\nvref_dc = 0.498\n"
                       "t_last_out_dc = 2.101687e-3\n")
        self.job("retry1/full", uid, status="pass", stdout=timed)
        campaign = record.Campaign.of_run(self.out)
        self.assertEqual(campaign.attempts[uid], 1)
        self.assertEqual(campaign.streams[uid], timed)
        self.assertEqual(campaign.measured[uid]["vmax_rec"], 1.18)
        self.assertEqual(campaign.untimed, set())
        self.assertEqual(list(campaign.superseded[uid]), [0])
        self.assertIn("Attempt 0 also classified", "\n".join(record.attempt_lines(campaign)))
        records = self.out.parent / "here" / "records"
        records.mkdir(parents=True)
        with mock.patch.object(record, "HERE", records.parent), contextlib.redirect_stdout(io.StringIO()):
            record.write_record(self.out, "r")
        others = json.loads(gzip.decompress((records / "r/stdout-other-attempts.json.gz").read_bytes()))
        self.assertIn("vmax_rec = 1.19", others[uid]["0"])

    def test_invalid_concurrency_is_rejected_at_parse_time(self):
        for cmd in ("submit", "retry"):
            for value in ("0", "-1"):
                argv = [cmd, str(self.out), "--in-flight", value]
                if cmd == "retry":
                    argv.extend(["--attempt", "1"])
                with self.subTest(cmd=cmd, value=value), contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as error:
                        run.main(argv)
                    self.assertEqual(error.exception.code, 2)
        self.assertEqual(list(self.out.iterdir()), [])
        self.launch.assert_not_called()

    def test_pending_and_refused_requests_are_reported_without_duplicate_launch(self):
        uid = "full_z-1us-100ns_tt_27"
        self.job("full/00", uid)
        self.job("full/01", "full_4a-100ns_tt_27", refused=True)
        for directory in (None, "dc", "retry1/full"):
            if directory == "dc":
                self.job(directory, "full_dc_tt_27", status="pass", stdout="vref_120 = 0.5")
            elif directory:
                self.job(directory, uid, status="timeout")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = run.main(["retry", str(self.out), "--attempt", "2"])
            self.assertNotEqual(result, 0)
            self.assertIn("full/00 (no report collected", output.getvalue())
            self.assertIn("full/01 (launch refused", output.getvalue())
            self.assertNotIn("All units passed", output.getvalue())
            self.launch.assert_not_called()

    def test_record_only_cites_the_supplied_fleet_evidence(self):
        self.job("dc", "full_dc_tt_27", status="pass", stdout="vref_120 = 0.5")
        dest = self.out.parent / "bench"
        supplied = self.out.parent / "probe.json"
        supplied.write_text(json.dumps({"units": [{"id": "probe", "deck_sha256": "ab" * 32,
                                                  "status": "pass", "duration_s": 1.25}]}))
        with mock.patch.object(record, "HERE", dest), contextlib.redirect_stdout(io.StringIO()):
            record.write_record(self.out, "without")
            record.write_record(self.out, "with", bisect=supplied)
        records = dest / "records"
        self.assertNotIn("fleet-bisect", (records / "without.md").read_text())
        text = (records / "with.md").read_text()
        self.assertIn("with/fleet-bisect.json.gz", text)
        self.assertIn("| pass | 1.250 |", text)
        self.assertNotIn("42.3 s", text)
        self.assertEqual(gzip.decompress((records / "with/fleet-bisect.json.gz").read_bytes()),
                         supplied.read_bytes())


if __name__ == "__main__":
    unittest.main()
