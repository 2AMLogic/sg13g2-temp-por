"""The por_vref brown-out and mismatch benches stay in step with the netlist and generator."""

import hashlib
import importlib.util
import sys
import unittest
from pathlib import Path

SIM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SIM))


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
            start, end, step = w.fine
            fall = next(s for s in w.segments if s.name == "fall")
            self.assertAlmostEqual(start, fall.t0 - run.supply.WINDOW_PAD_S)
            self.assertLessEqual(end, back.t0 + run.FINE_RETURN_S + run.supply.WINDOW_PAD_S + 1e-15)
            self.assertLessEqual(end, back.t1 + run.supply.WINDOW_PAD_S)
            self.assertEqual(step, w.stim.window[2])  # a tenth of that waveform's edge
            self.assertEqual(w.t_recover, back.t1)

    def test_a_fast_ramp_keeps_its_step_over_the_ramp_and_50us_of_hold(self):
        for wid in ("W-fast", "W-100us", "4c-cold-W-fast", "4c-cold-W-100us"):
            w = run.WAVES[wid]
            start, end, step = w.fine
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
        self.assertEqual({ln.split()[0] for ln in set(full) - set(cut)}, set(run.STARTUP))
        self.assertNotIn("su_on", "\n".join(cut))
        self.assertNotIn("v(xdut.su_on)", run.deck(unit("nostartup_4a-100ns_tt_27")))
        self.assertIn("v(xdut.su_on)", run.deck(unit("full_4a-100ns_tt_27")))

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

    def test_wave_decks_guard_against_an_aborted_analysis(self):
        text = run.deck(unit("full_rr-0p30-1us-0p12Vpus_tt_27"))
        control = text[text.index(".control"):]
        self.assertIn("if reached eq 0\n  quit 1\nend", control)
        self.assertLess(control.index("print reached"), control.index("meas tran"))

    def test_each_dip_deck_samples_the_released_state_and_the_bottom(self):
        names = run.measurement_names(unit("full_4b-od-3us_tt_27"))
        for name in ("vref_predip", "ic1_predip", "vref_bottom", "ic1_bottom", "vdd_bottom",
                     "v_na_bottom", "v_su_on_bottom", "t_last_out", "vmax_rec", "vmin_after",
                     "step_window", "step_out", "t_active"):
            self.assertIn(name, names)
        ramp = run.measurement_names(unit("full_W-1ms_tt_27"))
        self.assertNotIn("vref_predip", ramp)
        self.assertIn("t_last_out", ramp)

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
        v = {"t_last_out": 0.0022, "vref_end": 0.5, "vmax_rec": 0.52, "vmin_after": 0.495}
        for got, want in zip(record.settling(v, 0.0021), (100e-6, 0.02, 0.005)):
            self.assertAlmostEqual(got, want)
        self.assertEqual(record.settling(v, 0.0023)[0], 0.0)
        self.assertEqual(record.settling({"vref_end": 0.5}, 0.0021), (None, None, None))
        self.assertEqual(record.settling(v, None), (None, None, None))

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
        import json
        ids = ["full_dc_tt_27", "full_fast10us_tt_mm_27_s001", "mm_off_fast10us_tt_mm_27_s001"]
        report = {"units": [{"id": i, "status": "pass", "deck_sha256": "x"} for i in ids]}
        stdout = lambda uid: "vref_120 = 0.5\n" if uid.endswith("_dc_tt_27") else "vref_end = 0.5\n"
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
        self.assertIn("**ss_mm, 27 C, `fast10us`**: 3 draws, seeds 1 to 3; started 2, **not started 1** (seeds 3)", md)
        self.assertIn("Largest `vref` spread: **ss_mm / 27 C / `fast10us`** at 56.57 mV", md)
        self.assertIn("plain-section value 0.5000 V", md)
        self.assertIn("| `full_fast10us_ss_mm_27_s003` | degenerate: no Q1 current, vref held up by R3 current alone |", md)
        self.assertIn("| 0.000000 | 0.5010 | 0.5000 | +1.0 |", md)  # mm_off spread, mean, plain, shift
        self.assertIn("degenerate: no Q1 current, vref held up by R3 current alone", md)
        self.assertIn("the same die `3` on the `slow100ms` ramp", md)

    def test_deck_hashes_bind_to_the_generator(self):
        u = unit("full_4a-100ns_tt_27")
        entry = {"id": u.uid, "status": "pass",
                 "deck_sha256": hashlib.sha256(run.deck(u).encode()).hexdigest()}
        campaign = record.Campaign([(0, Path("/a"), {"units": [entry]}, lambda uid: "", lambda uid: "")])
        campaign.verify_decks(run.netlist_text(run.NETLIST.read_bytes()))
        with self.assertRaises(SystemExit) as caught:
            campaign.verify_decks(run.netlist_text(run.NETLIST.read_bytes().replace(b".ends", b"R x y 1\n.ends")))
        self.assertIn("does not match this generator", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
