"""The committed reset-path benches stay in step with the netlist and generator."""

import collections
import gzip
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
from pathlib import Path
from unittest import mock

SIM = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SIM))


def _load(name: str, filename: str):
    # por-vref-startup and temp-core also have modules called run/record.
    spec = importlib.util.spec_from_file_location(name, SIM / "reset-path" / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


run = _load("reset_path_run", "run.py")
_saved = sys.modules.get("run")
sys.modules["run"] = run
_saved_record = sys.modules.get("record")
sys.modules["record"] = record = _load("reset_path_record", "record.py")
differences = _load("reset_path_differences", "differences.py")
budget = _load("reset_path_budget", "budget.py")
compare = _load("reset_path_compare", "compare.py")
dip_probe = _load("reset_path_dip_probe", "dip_probe.py")
if _saved_record is None:
    del sys.modules["record"]
else:
    sys.modules["record"] = _saved_record
if _saved is None:
    del sys.modules["run"]
else:
    sys.modules["run"] = _saved


class BenchTests(unittest.TestCase):
    def setUp(self):
        modules = mock.patch.dict(sys.modules, {"differences": differences})
        modules.start()
        self.addCleanup(modules.stop)

    def test_campaign_coverage_matches_archived_reports(self):
        records = SIM / "reset-path" / "records"
        retry = "2026-12-26-retry-ladder-rerun-and-res-wcs"

        def passed_units(record_id):
            return {
                unit["id"]
                for report in (records / record_id).glob("*-report.json.gz")
                for unit in json.loads(gzip.decompress(report.read_bytes()))["units"]
                if unit["status"] == "pass"
            }

        fleet = passed_units("2026-12-26-first-fleet-slices") | passed_units(retry)
        all_results = fleet | passed_units("2026-12-26-shared-crossing-tt")
        self.assertEqual(all_results - fleet, {"full_tt_27_120", "nohys_tt_27_120"})

        units = run.units()
        source = (records / f"{retry}.md").read_text()
        coverage = source.partition("## Campaign coverage\n")[2].split("\n## ", 1)[0]
        rows = coverage.splitlines()
        for variant in (*run.VARIANTS, "Total"):
            with self.subTest(variant=variant):
                grid = {u.uid for u in units if variant == "Total" or u.variant == variant}
                label = variant if variant == "Total" else f"`{variant}`"
                counts = (len(grid & fleet), len(grid - fleet),
                          len(grid & all_results), len(grid - all_results))
                row = " | ".join([label, *(str(count) for count in counts)])
                self.assertIn(f"| {row} |", rows)

    def test_res_wcs_sizing_summary_matches_recorded_faults(self):
        record_id = "2026-12-26-retry-ladder-rerun-and-res-wcs"
        source = (SIM / "reset-path" / "records" / f"{record_id}.md").read_text()
        faults = source.split("## 3 µs faults\n", 1)[1].split("\n## ", 1)[0]
        rows = [line.strip("| ").split(" | ") for line in faults.splitlines()
                if line.startswith("| full_res_wcs_")]
        sizing = (SIM.parent / "design" / "por_reset-sizing.md").read_text()
        summary = sizing.split(f"{record_id}.md", 1)[1].split("\n## ", 1)[0]
        summary_rows = [line.strip("| ").split(" | ") for line in summary.splitlines()
                        if line.startswith("|")]

        for fault in ("0.60 V", "trip − 50 mV"):
            with self.subTest(fault=fault):
                matching = [row for row in rows if row[1] == fault]
                self.assertEqual(len({row[0] for row in matching}), 9)
                scores = [row[-1] for row in matching]
                counts = [str(scores.count(score)) for score in ("yes", "no", "n/a")]
                delays = [float(row[5]) for row in matching if row[5] != "n/a"]
                delay_range = f"{min(delays):.3f} to {max(delays):.3f}"
                self.assertIn([fault, *counts, delay_range], summary_rows)

    def test_switched_coupling_sizing_tables_match_the_archived_transcripts(self):
        bundle = SIM / "reset-path/records/2026-12-28-switched-coupling/stdout.json.gz"
        streams = json.loads(gzip.decompress(bundle.read_bytes()))
        sizing = (SIM.parent / "design/por_reset-sizing.md").read_text()
        section = sizing.split("**Fleet results.**", 1)[1].split("**Trips and release.**", 1)[0]
        faults, steps = section.split("**4c.**")
        reported_faults = {line for line in faults.splitlines() if line.startswith("| `full_")}
        reported_steps = {line for line in steps.splitlines() if line.startswith("| `")}
        expected_faults = set()
        delays = {}
        for unit in run.units():
            if unit.variant != "full" or unit.uid not in streams:
                continue
            v = record.parse(streams[unit.uid])
            if record.fault_score(v, unit.vdd, "4bod") is None:
                trip, bottom = v["m_vfall"], v["m_4bod_vdd"]
                self.assertGreater(bottom, trip - run.OVERDRIVE_V, unit.uid)
                self.assertGreater(v["m_4bod_t"], 0, unit.uid)
                excess = (bottom - (trip - run.OVERDRIVE_V)) * 1e9
                expected_faults.add(f"| `{unit.uid}` | {trip:.13f} | {bottom:.6f} | {excess:.2f} |")

            self.assertEqual(v["m_4c_vdd"], .4, unit.uid)
            self.assertGreaterEqual(v["m_4c_start"], 0, unit.uid)
            self.assertIs(record.fault_score(v, unit.vdd, "4b60"), True, unit.uid)
            elapsed = (v["m_4c_t"] - record.entry_time(v, unit.vdd, "4c")) * 1e6
            score = record.step_score(v)
            self.assertIsNotNone(score, unit.uid)
            delays[unit.corner, unit.temp, unit.vdd] = f"**{elapsed:.3f}**" if score else f"{elapsed:.3f}"

        expected_steps = set()
        for corner in run.corners():
            cells = [" / ".join(delays.get((corner, temp, vc), "—") for vc in run.SUPPLIES)
                     for temp in run.TEMPS]
            expected_steps.add(f"| `{corner}` | " + " | ".join(cells) + " |")
        self.assertEqual(reported_faults, expected_faults)
        self.assertEqual(reported_steps, expected_steps)

    def test_every_unit_has_a_passing_report_entry(self):
        records = SIM / "reset-path" / "records"
        passed = {uid for rid in budget.FIRST_CUT_RECORDS for uid in record.archived_passes(records / rid)}
        self.assertEqual(passed, {u.uid for u in run.units()})

        record_id = "2026-12-26-remaining-corners-and-nohys"
        source = (records / f"{record_id}.md").read_text()
        coverage = source.partition("## Campaign coverage\n")[2].split("\n## ", 1)[0]
        rows = coverage.splitlines()
        for variant in (*run.VARIANTS, "Total"):
            with self.subTest(variant=variant):
                grid = {u.uid for u in run.units() if variant == "Total" or u.variant == variant}
                label = variant if variant == "Total" else f"`{variant}`"
                row = " | ".join([label, str(len(grid)), "0", str(len(grid)), "0"])
                self.assertIn(f"| {row} |", rows)

    def test_hot_fast_corner_sizing_table_matches_recorded_trips(self):
        record_id = "2026-12-26-remaining-corners-and-nohys"
        source = (SIM / "reset-path" / "records" / f"{record_id}.md").read_text()
        trips = source.split("## Paired trips\n", 1)[1].split("\n## ", 1)[0]
        sizing = (SIM.parent / "design" / "por_reset-sizing.md").read_text()
        section = sizing.split("## What the remaining corners show", 1)[1].split("\n## ", 1)[0]
        table = [line.strip("| ").split(" | ") for line in section.splitlines()
                 if line.startswith("| `")]
        self.assertEqual([row[0] for row in table], ["`tt`", "`ff`", "`fs`", "`bcs`", "`wcs`"])

        for row in table:
            with self.subTest(corner=row[0]):
                line = next(line for line in trips.splitlines()
                            if line.startswith(f"| full_{row[0].strip('`')}_125_120 "))
                cells = line.strip("| ").split(" | ")
                self.assertEqual(row[1:4], cells[2:5])
                rising = float(cells[2])
                self.assertEqual(row[4], "yes" if record.RISE_MIN <= rising <= record.RISE_MAX else "no")
                if cells[3] == "n/a":
                    self.assertEqual(row[5], "n/a")
                else:
                    difference = float(cells[4]) * 1e-3
                    self.assertEqual(row[5], "yes" if record.HYS_MIN <= difference <= record.HYS_MAX
                                     else "no")

    def test_committed_testbenches_match_generator(self):
        for name, text in run.generated().items():
            self.assertEqual((run.BENCH / name).read_text(), text,
                             f"{name} is stale: run.py generate")

    def test_grid_covers_every_point_and_the_controls_once(self):
        units = run.units()
        self.assertEqual(len({u.uid for u in units}), len(units))
        full = {(u.corner, u.temp, u.vdd) for u in units if u.variant == "full"}
        self.assertEqual(len(full), 11 * 3 * 3)
        self.assertEqual({u.variant for u in units}, {"full", "nocap", "nohys"})
        self.assertTrue(all(u.vdd == 1.2 for u in units if u.variant != "full"))
        self.assertEqual(run.corners()[:9],
                         [c.name for c in run.resolve_corners(["spec"])])

    def test_parse_point_reads_back_every_unit_id(self):
        for u in run.units():
            self.assertEqual(run.parse_point(u.uid.removeprefix(f"{u.variant}_")),
                             (u.corner, u.temp, u.vdd))

    def test_no_deck_forces_the_bias(self):
        for u in run.units():
            text = run.deck(u).lower()
            for card in (".ic ", ".nodeset", "nodeset "):
                self.assertNotIn(card, text, u.uid)
            self.assertIn(" uic\n", text)

    def test_the_reference_is_the_only_ideal_source_in_the_dut(self):
        text = run.NETLIST.read_text()
        for line in run.dut_netlist("full", text):
            self.assertTrue(line.startswith(("X", ".subckt", ".ends")), line)
        for variant in run.VARIANTS:
            body = run.body(variant, 1.2)
            bench = body.split(".subckt")[0].splitlines()
            self.assertEqual([ln for ln in bench if " vref " in ln],
                             ["Vvref vref 0 PWL(0 0 1e-06 0.75)",
                              "Xdut vdd 0 vref rst_n por_reset"])

    def test_variants_change_exactly_one_thing(self):
        text = run.NETLIST.read_text()
        full = run.dut_netlist("full", text)
        cut = run.dut_netlist("nocap", text)
        self.assertEqual(set(full) - set(cut), {"XCF flt vss cap_cmim w=38u l=38u m=1",
                                               "XC2 vdd c2 cap_cmim w=70.71u l=70.71u m=2",
                                               "XPS flt rst_i c2 vdd sg13_lv_pmos w=4u l=0.5u ng=1 m=1"})
        self.assertFalse(set(cut) - set(full))
        plain = run.dut_netlist("nohys", text)
        self.assertEqual(set(full) - set(plain),
                         {"XRB2 rb2 vss vss rppd w=1u l=1391.7u m=1 b=0",
                          "XNSW rb2 cmp_b vss vss sg13_lv_nmos w=20u l=0.15u ng=1 m=1",
                          "XRB vsense rb2 vss rppd w=1u l=2321.5u m=1 b=0"})
        self.assertEqual(set(plain) - set(full),
                         {"XRB vsense vss vss rppd w=1u l=2321.5u m=1 b=0"})

    def test_dip_waveform_matches_section_3(self):
        w = run.dips_wave(1.2)
        m = w.marks
        for name in ("fall1", "rise1", "fall2", "rise2", "fall3", "rise3", "fall4"):
            self.assertAlmostEqual((m[name][1] - m[name][0]) * 0.8, 100e-9, msg=name)
        self.assertAlmostEqual(m["rise1"][0] - m["fall1"][1], 1e-6)
        self.assertAlmostEqual(m["rise2"][0] - m["fall2"][1], 3e-6)
        self.assertAlmostEqual(m["rise4"][0] - m["fall4"][1], 100e-6)
        self.assertAlmostEqual(m["rise4"][1] - m["rise4"][0], (1.2 - 0.4) / 12.0)
        self.assertAlmostEqual(m["fall1"][0], 100e-6 + 2e-3)
        levels = dict(w.points)
        self.assertAlmostEqual(levels[m["fall1"][1]], 0.6)
        self.assertAlmostEqual(levels[m["fall4"][1]], 0.4)
        gate = dict(run.gate_wave(m).points)
        self.assertEqual(gate[m["fall3"][1]], 1.0)
        self.assertEqual(gate[m["rise3"][1]], 0.0)

    def test_bisection_bracket_is_finer_than_the_resolution(self):
        self.assertLess((run.BISECT_HI_V - run.BISECT_LO_V) / 2 ** run.BISECT_ITERS, 5e-3)

    def test_dip_windows_cover_fast_edges_holds_and_slow_return(self):
        for vc in run.SUPPLIES:
            m = run.dips_wave(vc).marks
            windows = run.dip_windows(vc)
            for i in (1, 2, 3):
                a, b = windows[f"dip{i}"]
                self.assertAlmostEqual(m[f"fall{i}"][0] - a, 100e-9)
                self.assertAlmostEqual(b - m[f"rise{i}"][1], 100e-9 + run.AFTER_REJECT_S)
            a, b = windows["4c_hold"]
            self.assertAlmostEqual(m["fall4"][0] - a, 100e-9)
            self.assertEqual(b, m["rise4"][0])
            start, stop = windows["rel4"]
            self.assertEqual(start, b)
            self.assertAlmostEqual(stop - m["rise4"][1], 100e-9)
        self.assertNotIn("Aclock", run.deck(run.unit("nohys", "tt", 27, 1.2)))

    def test_parse_keeps_the_printed_value(self):
        text = ("m_vfall            =  8.9876e-01 at=  1.2e-01\n"
                "m_vfall = 0.8987600000\nError: measure m_4bod_t when(WHEN) : out of interval\n"
                "vb = 0.8487600000\n")
        self.assertEqual(record.parse(text), {"m_vfall": 0.89876, "vb": 0.84876})

    def test_parse_keeps_a_plain_and_a_prefixed_name_apart(self):
        # The decks print bare names beside `m_` ones: nothing is stripped or merged.
        text = ("vrise = 9.841796875000e-01\nm_vrise = 9.800000000000e-01 at= 8.2e-02\n"
                "vrise = 9.900000000000e-01\n")
        self.assertEqual(list(record.parse(text).items()), [("vrise", 0.99), ("m_vrise", 0.98)])

    def test_inverters_and_switch_follow_sg13g2_pin_order(self):
        parts = {f[0]: f[1:5] for ln in run.NETLIST.read_text().splitlines()
                 if (f := ln.split()) and f[0].startswith("X")}
        for nmos, pmos, drain, gate, supply in (
            ("XIANB", "XIAPB", "cmp", "cmp_b", "pu"),
            ("XIBN", "XIBP", "rst_i", "flt", "vdd"),
            ("XON", "XOP", "rst_n", "rst_i", "vdd")
        ):
            self.assertEqual(parts[nmos], [drain, gate, "vss", "vss"])
            self.assertEqual(parts[pmos], [drain, gate, supply, "vdd"])
        self.assertEqual(parts["XRCHG"][:3], ["vdd", "pu", "vss"])
        self.assertEqual(parts["XPBYP"], ["pu", "rst_i", "vdd", "vdd"])
        self.assertEqual(parts["XRB2"][:2], ["rb2", "vss"])
        self.assertEqual(parts["XNSW"], ["rb2", "cmp_b", "vss", "vss"])

    def test_second_stage_is_gated_by_the_pair_output_and_stays_narrow(self):
        """CSP copies P1 on the OTA output over a narrow CSN that the same output
        gates (#83). The gating makes the 0.40 V step; at the export's earlier
        2 µm, and at 1 µm, the gated device made the pin chatter at 125 °C."""
        devices = {f[0]: f for ln in run.NETLIST.read_text().splitlines()
                   if (f := ln.split()) and f[0].startswith("X")}
        size = lambda name: devices[name][5:]
        self.assertEqual(devices["XCSP"][1:5], ["cmp_b", "oa", "vdd", "vdd"])
        self.assertEqual(devices["XCSN"][1:5], ["cmp_b", "oa", "vss", "vss"])
        self.assertEqual(size("XCSP"), size("XP1"))
        self.assertEqual(size("XCSP"), size("XP2"))
        self.assertEqual(size("XCSN"), ["sg13_lv_nmos", "w=0.5u", "l=2u", "ng=1", "m=1"])
        self.assertEqual(devices["XCSP"][2], devices["XP2"][1])
        self.assertNotIn("XIANA", devices)
        self.assertNotIn("XIAPA", devices)

    def test_every_mim_device_is_within_the_drc_area_limit(self):
        """MIM.g allows 5625 µm² per device."""
        for line in run.NETLIST.read_text().splitlines():
            if " cap_cmim " not in line:
                continue
            size = dict(f.split("=") for f in line.split() if "=" in f)
            self.assertLessEqual(float(size["w"].rstrip("u")) * float(size["l"].rstrip("u")), 5625, line)

    def test_probe_half_rail_crossing_on_a_supply_edge(self):
        # The rail alone can move the threshold across a constant signal.
        times = [0., 1e-6]
        pin = [.45, .45]
        self.assertAlmostEqual(dip_probe.half_rail_crossing(times, pin, [1.2, .6], "rise"), .5)
        self.assertAlmostEqual(dip_probe.half_rail_crossing(times, pin, [.6, 1.2], "fall"), .5)
        self.assertIsNone(dip_probe.half_rail_crossing(times, pin, [1.2, .6], "fall"))
        # Both vectors move. The margin changes from +0.20 V to −0.10 V.
        self.assertAlmostEqual(dip_probe.half_rail_crossing(times, [.8, .2], [1.2, .6], "fall"), 2 / 3)

    @unittest.skipUnless(shutil.which("ngspice"), "requires ngspice to exercise the waveform selectors")
    def test_probe_measures_the_whole_cold_plateau_on_both_ramps(self):
        # A pin proportional to time makes its measured maximum identify the
        # last instant in the window. Keep the probe's rail and control script.
        dut = "\n".join([".subckt por_reset vdd vss vref rst_n",
                         "Btime rst_n vss V = 1000*time",
                         *(f"R{n} {n} vss 1k" for n in dip_probe.NODES if n not in dip_probe.INTERNAL),
                         ".ends"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pause.spice"
            deck = dip_probe.deck("tt", 27, 1.08, dut, Path(tmp) / "dip.txt")
            path.write_text("\n".join(line for line in deck.splitlines()
                                      if not line.startswith((".lib ", "pre_osdi "))) + "\n")
            result = subprocess.run(["ngspice", "-b", str(path)], cwd=tmp, capture_output=True,
                                    text=True, timeout=60, check=True)
        peaks = dip_probe.cold_peaks(result.stdout)
        self.assertAlmostEqual(peaks["cold100"], (run.VALID_V / run.RATE_100US + run.PAUSE_S) * 1000)
        self.assertAlmostEqual(peaks["cold10"], (run.VALID_V / run.RATE_FAST + run.PAUSE_S) * 1000)
        values = record.parse(result.stdout)
        for name in ("cold100", "cold10"):
            self.assertAlmostEqual(values[f"m_{name}_vmin"], .4)
            self.assertAlmostEqual(values[f"m_{name}_vmax"], .4)
            self.assertLessEqual(values[f"m_{name}_step"], 5e-9 + 1e-16)

    def test_probe_rejects_an_invalid_cold_measurement(self):
        valid = {f"m_{name}_{key}": value for name in ("cold100", "cold10")
                 for key, value in {"vmin": .4, "vmax": .4, "step": 5e-9, "max": .112}.items()}
        for key, value in (("vmin", .001), ("vmax", .401), ("step", 2e-6), ("max", None)):
            with self.subTest(key=key):
                values = valid | {f"m_cold10_{key}": value}
                stdout = "\n".join(f"{k} = {v}" for k, v in values.items() if v is not None)
                with self.assertRaisesRegex(ValueError, "cold10"):
                    dip_probe.cold_peaks(stdout)

    def _probe(self):
        for name, module in (("run", run), ("record", record), ("differences", differences)):
            sys.modules[name] = module
            self.addCleanup(sys.modules.pop, name, None)
        grid = _load("reset_path_grid", "grid.py")
        sys.modules["grid"] = grid
        self.addCleanup(sys.modules.pop, "grid", None)
        return grid, _load("reset_path_step_probe", "step_probe.py")

    def test_width_probe_deck_and_table_cover_every_device_at_both_rails(self):
        self._probe()
        width = _load("reset_path_width_probe", "width_probe.py")
        text = width.deck()
        for i, (w, ng, m) in enumerate(width.DEVICES):
            self.assertIn(f"XP{i} d{i} 0 vdd vdd sg13_lv_pmos w={w}u l=0.5u ng={ng} m={m}", text)
        transcript = "".join(f"i{r}_{i} = 1.0e-07\n" for r in range(len(width.RAILS))
                             for i in range(len(width.DEVICES)))
        self.assertEqual(len(width.table(transcript)), len(width.DEVICES) + 2)
        with self.assertRaises(SystemExit):
            width.table("")

    def _sweep_probe(self):
        _, step_probe = self._probe()
        sys.modules["step_probe"] = step_probe
        self.addCleanup(sys.modules.pop, "step_probe", None)
        return _load("reset_path_sweep_probe", "sweep_probe.py")

    @staticmethod
    def _sweep_run(probe, directory, netlists, points, values=""):
        """A finished batch directory holding each deck's own transcript."""
        units = []
        for key, (_, _, text) in probe.decks(probe.load(netlists), points).items():
            marker = next(line[5:] for line in text.splitlines() if line.startswith("echo sweep_probe_complete"))
            data = f"Circuit: * por_reset sweep probe {key.lower()}\n{values}{marker}\n".encode()
            (directory / "artifacts" / key).mkdir(parents=True, exist_ok=True)
            (directory / "artifacts" / key / "stdout.bin").write_bytes(data)
            units.append({"id": key, "status": "pass", "deck_sha256": hashlib.sha256(text.encode()).hexdigest()})
        (directory / "report.json").write_text(json.dumps({
            "units": units, "passed": len(units),
            "environment": {"max_workers": 1, "remote": {"job_id": "j", "instance_type": "i"}}}))
        return units

    def test_sweep_probe_scores_hysteresis_as_the_campaign_does(self):
        probe = self._sweep_probe()
        # The midpoint is under 50 mV and the interval straddles it.
        text = ("vrise = 9.48960e-01\nvrise_lo = 9.48450e-01\nvrise_hi = 9.51180e-01\n"
                "m_vfall = 9.00000e-01\nm_vrise_sweep = 9.90000e-01\n"
                "m_cmp_cycle = 1.00000e+00\nm_pin_cycle = 1.00000e+00\n")
        got = probe.scores(text)
        self.assertAlmostEqual(got["hyst"], 0.04896)
        self.assertIsNone(got["within"])
        self.assertIs(got["cycle"], True)
        row = probe.table({"sweep_tt_27_120_x": text}, ["x"], ("tt_27_120",))[-1].split("|")
        self.assertEqual([c.strip() for c in row[7:10]], ["0", "1 (tt_27_120)", "48.96 / 48.96"])

    def test_sweep_probe_record_binds_transcripts_and_archives_each_netlist(self):
        probe = self._sweep_probe()
        points = ("tt_27_120",)
        source = run.NETLIST.read_text()
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            netlists = {}
            for label in ("a", "b"):
                (tmp / label).mkdir()
                netlists[label] = tmp / label / "por_reset.spice"
                netlists[label].write_text(f"{source}* {label}\n")
            out = tmp / "rec"
            units = self._sweep_run(probe, out, netlists, points)
            stale = {k: (out / "artifacts" / k / "stdout.bin").read_bytes()
                     for k in (u["id"] for u in units)}
            with mock.patch.object(probe, "HERE", tmp):
                # A new deck's report with the previous deck's transcript.
                netlists["a"].write_text(f"{source}* changed\n")
                self._sweep_run(probe, out, netlists, points)
                key = "sweep_tt_27_120_a"
                (out / "artifacts" / key / "stdout.bin").write_bytes(stale[key])
                with self.assertRaisesRegex(SystemExit, "completed output of this deck"):
                    probe.record(out, netlists, points, None)
                units = self._sweep_run(probe, out, netlists, points)
                report = json.loads((out / "report.json").read_text())
                report["units"][0]["stdout_sha256"] = "0" * 64
                (out / "report.json").write_text(json.dumps(report))
                with self.assertRaisesRegex(SystemExit, "stdout digest"):
                    probe.record(out, netlists, points, None)
                self._sweep_run(probe, out, netlists, points)
                self.assertEqual(probe.record(out, netlists, points, None), 0)
            markdown = (tmp / "records" / "rec.md").read_text()
            for label, path in netlists.items():
                archived = (tmp / "records" / "rec" / f"{label}.spice").read_bytes()
                self.assertEqual(archived, path.read_bytes())
                self.assertIn(f"`{hashlib.sha256(archived).hexdigest()}`, archived as `rec/{label}.spice`", markdown)

    def test_sweep_probe_archives_the_netlist_bytes_that_generated_the_decks(self):
        probe = self._sweep_probe()
        points = ("tt_27_120",)
        source = run.NETLIST.read_text()
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            netlist = tmp / "por_reset.spice"
            netlist.write_text(f"{source}* ran\n")
            ran = netlist.read_bytes()
            out = tmp / "rec"
            self._sweep_run(probe, out, {"a": netlist}, points)
            decks = probe.decks

            def edited_after_generation(*args):
                made = decks(*args)
                netlist.write_text(f"{source}* saved later\n")
                return made

            with mock.patch.object(probe, "HERE", tmp), \
                    mock.patch.object(probe, "decks", edited_after_generation):
                self.assertEqual(probe.record(out, {"a": netlist}, points, None), 0)
            self.assertEqual((tmp / "records" / "rec" / "a.spice").read_bytes(), ran)

    def test_sweep_probe_table_and_record_verify_units_alike(self):
        probe = self._sweep_probe()
        points = ("tt_27_120",)
        netlists = {"CSN05": run.NETLIST}
        key = "sweep_tt_27_120_CSN05"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "rec"
            units = self._sweep_run(probe, out, netlists, points)
            report = json.loads((out / "report.json").read_text())
            expected = probe.decks(probe.load(netlists), points)

            def cells():
                (out / "report.json").write_text(json.dumps(report))
                streams, problems = probe.collect(out, expected, report)
                row = probe.table(streams, ["CSN05"], points, set(problems))[-1].split("|")
                return [c.strip() for c in row[3:5]]

            # A mixed-case label, with the title as ngspice prints it.
            self.assertEqual(cells(), ["0", "0"])
            for field, value in (("status", "error"), ("stdout_sha256", "0" * 64)):
                report["units"] = [dict(u, **{field: value}) if u["id"] == key else u for u in units]
                self.assertEqual(cells(), ["0", "1"])
                with mock.patch.object(probe, "HERE", Path(tmp)), self.assertRaisesRegex(SystemExit, key):
                    probe.record(out, netlists, points, None)

    def test_sweep_probe_table_rejects_repeated_report_entries_in_either_order(self):
        probe = self._sweep_probe()
        points = ("tt_27_120",)
        netlists = {"a": run.NETLIST}
        key = "sweep_tt_27_120_a"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "rec"
            units = self._sweep_run(probe, out, netlists, points, "m_pin_cycle = 0\n")
            report = json.loads((out / "report.json").read_text())
            expected = probe.decks(probe.load(netlists), points)
            good = next(u for u in units if u["id"] == key)
            others = [u for u in units if u["id"] != key]
            for pair in ([good, dict(good, status="error")], [dict(good, status="error"), good], [good, good]):
                streams, problems = probe.collect(out, expected, dict(report, units=others + pair))
                self.assertNotIn(key, streams)
                self.assertEqual(problems, {key: "2 report entries for this unit"})

    def test_sweep_probe_deck_keeps_the_campaign_preamble_past_a_control_comment(self):
        probe = self._sweep_probe()
        source = run.NETLIST.read_text()
        comment = "* The testbench supplies the .control section."
        self.assertIn("\n.ends", source)
        commented = f"{source}{comment}\n"
        plain, got = (probe.deck("fs_125_132", n, "k").splitlines() for n in (source, commented))
        self.assertIn(comment, got)
        self.assertTrue(any(line.startswith(".save ") for line in got))
        # Only the comment and the fingerprint that covers it differ.
        self.assertEqual([x for x in got if x != comment and not x.startswith("echo ")],
                         [x for x in plain if not x.startswith("echo ")])

    def test_step_probe_deadline_starts_at_the_samples_crossing_of_the_generated_edge(self):
        _, step_probe = self._probe()
        text = step_probe.deck("ss_m40_120", run.NETLIST.read_text())
        w, windows, marks = step_probe.wave(1.2)
        # The generated 1.20 -> 0.45 V edge passes 0.85 V after 58.33 ns, not 43.75 ns.
        m = marks["step45"]
        self.assertAlmostEqual((step_probe.overdrive_entry(1.2, .45, .9, m) - m["fall"]) * 1e9, 58.333, 3)
        m = marks["step40"]
        entry = step_probe.overdrive_entry(1.2, .4, step_probe.sample_trip("ss_m40_120"), m)
        self.assertIn(f"let since_step40 = time - {run._f(entry + run.DEADLINE_S)}", text)
        for level in step_probe.STEPS:
            self.assertIn(f"meas tran m_{step_probe.step_name(level)}_low WHEN v(rst_n)=0.2 FALL=1", text)
            name = step_probe.step_name(level)
            self.assertAlmostEqual(marks[name]["rise"] - marks[name]["fall_end"], step_probe.HOLD_S)
            self.assertEqual(w.points[[p[0] for p in w.points].index(marks[name]["fall_end"])][1], level)
        self.assertEqual(step_probe.value("m_x       =  1.200000000000e+00 at=  2.9e-04", "m_x"), 1.2)
        self.assertIsNone(step_probe.value("m_y       =  -1", "m_x"))

    def test_step_probe_wide_selection_leaves_the_default_points_alone(self):
        _, step_probe = self._probe()
        default, seen = dict(step_probe.POINTS), []
        with patch.object(step_probe, "summary", lambda directory, points: seen.append(points) or 0):
            step_probe.main(["summary", "out", "--wide"])
            step_probe.main(["summary", "out"])
        self.assertEqual(seen, [step_probe.WIDE_POINTS, default])
        self.assertEqual(step_probe.POINTS, default)

    def test_step_probe_all_selection_is_the_campaigns_full_points(self):
        _, step_probe = self._probe()
        seen = []
        with patch.object(step_probe, "summary", lambda directory, points: seen.append(points) or 0):
            step_probe.main(["summary", "out", "--all"])
        self.assertEqual(seen, [step_probe.ALL_POINTS])
        self.assertEqual({f"full_{n}" for n in step_probe.ALL_POINTS},
                         {u.uid for u in run.units() if u.variant == "full"})

    def test_step_probe_table_counts_each_netlist_over_every_binding_point(self):
        _, step_probe = self._probe()
        points = step_probe.BINDING_POINTS
        self.assertLessEqual(set(step_probe.WIDE_POINTS), set(points))
        self.assertLessEqual({"res_bcs_m40_108", "res_bcs_m40_120", "res_bcs_27_108"}, set(points))
        self.assertLessEqual(set(points), set(step_probe.ALL_POINTS))
        name = "tt_27_120"
        _, _, marks = step_probe.wave(1.2)
        entry = step_probe.overdrive_entry(1.2, .4, step_probe.sample_trip(name), marks["step40"])

        def transcript(margin, delay, held):
            return (f"m_dip_margin = {margin}\nm_fault_pin_min = 1e-4\n"
                    f"m_step40_low = {entry + delay:.12e}\nm_step40_max_after = {held}\n")
        self.assertTrue(step_probe.scores(transcript(0.2, 2.9e-6, 0.1), name)["step_ok"])
        self.assertFalse(step_probe.scores(transcript(0.2, 3.1e-6, 0.1), name)["step_ok"])
        self.assertFalse(step_probe.scores(transcript(0.2, 2.9e-6, 0.3), name)["step_ok"])
        self.assertFalse(step_probe.scores(transcript(-0.2, 2.9e-6, 0.1), name)["dip_ok"])
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            path = directory / "artifacts" / step_probe.unit_key(name, "a") / "stdout.bin"
            path.parent.mkdir(parents=True)
            path.write_text(transcript(0.2, 2.9e-6, 0.1))
            rows = step_probe.table(directory, {"a": run.NETLIST}, {name: ""})[2:]
            self.assertEqual(rows[0], "| `export` | 1 of 1 | 1 of 1 | 1 of 1 | n/a | n/a | n/a |")
            self.assertEqual(rows[1], "| `a` | 0 of 1 | 0 of 1 | 0 of 1 | 2.900 | 0.200 | 0.1000 |")

    def test_step_probe_resolves_the_whole_dip_recovery(self):
        _, step_probe = self._probe()
        _, windows, marks = step_probe.wave(1.2)
        end = marks["dip"]["rise_end"] + run.AFTER_REJECT_S
        self.assertGreaterEqual(windows["dip"][1], end - 1e-12)
        text = step_probe.deck("tt_27_120", run.NETLIST.read_text())
        self.assertIn(f"TO={run._f(windows['dip'][1])}", text)

    def test_rf_c2_sizing_matches_the_probe_and_export_campaign(self):
        grid, step_probe = self._probe()
        records = SIM / "reset-path" / "records"
        probe_id = "2026-12-29-step-filter-window"
        with gzip.open(records / probe_id / "stdout.json.gz", "rt") as archive:
            streams = json.load(archive)
        sizing = (SIM.parent / "design" / "por_reset-sizing.md").read_text()
        section = sizing.split(f"{probe_id}.md", 1)[1].split("\n## ", 1)[0]
        section = " ".join(section.split())

        minima = [step_probe.value(stream, "m_fault_pin_min") for stream in streams.values()]
        self.assertNotIn(None, minima)
        highest_minimum = max(minima)
        self.assertLessEqual(highest_minimum, run.VALID_LOW_V)
        self.assertIn(f"reached 0.20 V or below in all {len(minima)} decks", section)
        self.assertIn(f"highest recorded pin minimum was {highest_minimum * 1e3:.3f} mV", section)
        self.assertIn("assertion by the 3 µs deadline and continuous low from first assertion "
                      "until recovery begins remain unverified", section)
        pair_points = sum(uid.endswith("_k_rf700_c2_42") for uid in streams)
        self.assertIn(f"The 700 µm `RF` / 42 µm `C2` pair was measured at all {pair_points} points", section)

        sha = record.dut_sha(records / "2026-12-28-switched-coupling.md")
        latest, _ = grid.merged(sha)
        full = [(u, latest[u.uid]) for u in run.units() if u.variant == "full"]
        controls = [latest[u.uid] for u in run.units() if u.variant == "nocap"]
        for unit, values in full:
            self.assertIs(record.immunity_score(values), True, unit.uid)
            for fault in ("4b60", "4bod"):
                self.assertIs(record.fault_score(values, unit.vdd, fault), True, unit.uid)
        self.assertTrue(all(record.immunity_score(values) is False for values in controls))
        step_passes = sum(record.step_score(values) is True for _, values in full)
        self.assertIn(f"All {len(full)} `full` units on `{sha[:8]}…` have verified results", section)
        self.assertIn(f"All {len(full)} pass the dip and both 3 µs faults, "
                      f"and {step_passes} pass the 0.40 V step", section)
        self.assertIn(f"All {len(controls)} `nocap` controls started released and falsely asserted", section)
        self.assertIn("The ten candidates still need the 99-unit grid and `nocap` controls", section)

    def test_step_probe_records_only_the_submitted_decks_and_their_transcripts(self):
        _, step_probe = self._probe()
        netlist = run.NETLIST.read_text()
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            units = []
            for name in step_probe.POINTS:
                key = step_probe.uid(name)
                stdout = directory / "artifacts" / key / "stdout.bin"
                stdout.parent.mkdir(parents=True)
                stdout.write_text(f"Circuit: * por_reset step probe {key}\nstep_probe_complete {key}\n")
                digest = hashlib.sha256(step_probe.deck(name, netlist, key).encode()).hexdigest()
                units.append({"id": key, "status": "pass", "deck": f"{key}.spice",
                              "deck_sha256": digest, "stdout": f"{key}/stdout.bin"})
            sources = {"export": run.NETLIST}
            report = {"units": units}
            self.assertEqual(len(step_probe.verify(directory, report, sources)), len(units))
            for change in ({"status": "error"}, {"deck_sha256": "0" * 64}):
                bad = {"units": [{**units[0], **change}, *units[1:]]}
                with self.assertRaises(SystemExit):
                    step_probe.verify(directory, bad, sources)
            with self.assertRaises(SystemExit):
                step_probe.verify(directory, {"units": units[1:]}, sources)
            (directory / "artifacts" / units[0]["id"] / "stdout.bin").unlink()
            with self.assertRaisesRegex(SystemExit, "no transcript"):
                step_probe.verify(directory, report, sources)

    def test_step_probe_record_renders_the_transcripts_it_archives(self):
        _, probe = self._probe()
        name = "tt_27_120"
        key = probe.uid(name)
        transcript = (f"Circuit: * por_reset step probe {key}\n"
                      "m_step40_at_deadline = 0.125\nm_dip_margin = 0.375\n"
                      f"step_probe_complete {key}\n")
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            stdout = directory / "artifacts" / key / "stdout.bin"
            stdout.parent.mkdir(parents=True)
            stale = directory / "artifacts" / f"{key}_stale" / "stdout.bin"
            stale.parent.mkdir()
            stale.write_text("left over from an earlier probe\n")
            deck = probe.deck(name, run.NETLIST.read_text(), key)
            unit = {"id": key, "status": "pass", "deck": f"{key}.spice",
                    "deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "stdout": f"{key}/stdout.bin",
                    "stdout_sha256": hashlib.sha256(transcript.encode()).hexdigest()}
            (directory / "report.json").write_text(json.dumps({
                "units": [unit], "passed": 1,
                "environment": {"remote": {"job_id": "j", "instance_type": "i"}, "max_workers": 1}}))
            verify = probe.verify

            def replace_after_verify(*args):
                streams = verify(*args)
                stdout.write_text(transcript.replace("0.375", "-0.500"))
                return streams

            for compact in (False, True):
                record_id = "compact" if compact else "detailed"
                with self.subTest(layout=record_id), patch.object(probe, "HERE", directory), \
                        patch.object(probe, "verify", replace_after_verify):
                    stdout.write_text(transcript)
                    probe.record(directory, record_id, points={name: "typical point"}, compact=compact)
                    records = directory / "records"
                    with gzip.open(records / record_id / "stdout.json.gz", "rt") as archive:
                        self.assertEqual(json.load(archive), {key: transcript})
                    markdown = (records / f"{record_id}.md").read_text()
                    expected = ("| `export` | 0 of 1 | 1 of 1 | 1 of 1 | n/a | 0.375 | n/a |" if compact
                                else "smallest pin margin above half-rail 0.375 V")
                    self.assertIn(expected, markdown)
                    self.assertNotIn("stale", markdown)

    def test_step_probe_record_reads_every_line_ending(self):
        _, probe = self._probe()
        name = "tt_27_120"
        key = probe.uid(name)
        # The later reading wins, and only a bare CR separates it from the earlier one.
        transcript = (f"Circuit: * por_reset step probe {key}\r\n"
                      "m_step40_at_deadline = 0.125\n"
                      "m_dip_margin = 0.375\rm_dip_margin = -0.500\r"
                      f"step_probe_complete {key}\n")
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            stdout = directory / "artifacts" / key / "stdout.bin"
            stdout.parent.mkdir(parents=True)
            stdout.write_bytes(transcript.encode())
            deck = probe.deck(name, run.NETLIST.read_text(), key)
            unit = {"id": key, "status": "pass", "deck": f"{key}.spice",
                    "deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "stdout": f"{key}/stdout.bin",
                    "stdout_sha256": hashlib.sha256(transcript.encode()).hexdigest()}
            (directory / "report.json").write_text(json.dumps({
                "units": [unit], "passed": 1,
                "environment": {"remote": {"job_id": "j", "instance_type": "i"}, "max_workers": 1}}))
            for compact in (False, True):
                record_id = "compact" if compact else "detailed"
                with self.subTest(layout=record_id), patch.object(probe, "HERE", directory):
                    probe.record(directory, record_id, points={name: "typical point"}, compact=compact)
                    records = directory / "records"
                    with gzip.open(records / record_id / "stdout.json.gz", "rt") as archive:
                        self.assertEqual(json.load(archive), {key: transcript})
                    markdown = (records / f"{record_id}.md").read_text()
                    expected = ("| `export` | 1 of 1 | 1 of 1 | 1 of 1 | n/a | -0.500 | n/a |" if compact
                                else "smallest pin margin above half-rail -0.500 V")
                    self.assertIn(expected, markdown)

    def test_step_probe_record_rejects_a_transcript_that_is_not_utf8(self):
        _, probe = self._probe()
        name = "tt_27_120"
        key = probe.uid(name)
        # A Latin-1 degree sign in a diagnostic line, under a digest that matches the file.
        data = (f"Circuit: * por_reset step probe {key}\n".encode() + b"Temp = 27 \xb0C\n"
                + f"step_probe_complete {key}\n".encode())
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            stdout = directory / "artifacts" / key / "stdout.bin"
            stdout.parent.mkdir(parents=True)
            stdout.write_bytes(data)
            deck = probe.deck(name, run.NETLIST.read_text(), key)
            unit = {"id": key, "status": "pass", "deck": f"{key}.spice",
                    "deck_sha256": hashlib.sha256(deck.encode()).hexdigest(), "stdout": f"{key}/stdout.bin",
                    "stdout_sha256": hashlib.sha256(data).hexdigest()}
            (directory / "report.json").write_text(json.dumps({
                "units": [unit], "passed": 1,
                "environment": {"remote": {"job_id": "j", "instance_type": "i"}, "max_workers": 1}}))
            for compact in (False, True):
                with self.subTest(compact=compact), patch.object(probe, "HERE", directory):
                    with self.assertRaisesRegex(SystemExit, "not UTF-8"):
                        probe.record(directory, "latin1", points={name: "typical point"}, compact=compact)
                    self.assertFalse((directory / "records").exists())

    def test_row_4b_clock_needs_a_measured_overdrive_crossing(self):
        v = {"m_vfall": 0.9010779856675, "m_4bod_vdd": 0.851078, "m_4bod_t": 6.0958e-3}
        # 14 nV above the level: the rail never crossed it.
        self.assertIsNone(record.entry_time(v, 1.08, "4bod"))
        self.assertIsNone(record.fault_score(v, 1.08, "4bod"))

    def test_grid_merges_every_record_measured_on_the_export(self):
        grid, _ = self._probe()
        # The export these records measured, before #83 adopted the clamp.
        sha = hashlib.sha256((compare.CANDIDATES / "export_975cc744.spice").read_bytes()).hexdigest()
        latest, source = grid.merged(sha)
        names = grid.records_on(sha)
        self.assertLess(names.index("2026-12-28-switched-coupling"),
                        names.index("2026-12-28-switched-coupling-grid"))
        self.assertLess(names.index("2026-12-28-switched-coupling-grid"),
                        names.index("2026-12-28-fault-floor"))
        for name in ("full_bcs_m40_108", "full_fs_m40_108", "full_res_bcs_m40_120"):
            self.assertEqual(source[name], "2026-12-28-fault-floor")
        units = [(u, latest[u.uid]) for u in run.units() if u.variant == "full"]
        scores = [record.fault_score(v, u.vdd, "4bod") for u, v in units]
        self.assertEqual((scores.count(True), scores.count(None)), (99, 0))

    def test_grid_takes_the_later_of_two_distinct_results(self):
        grid, _ = self._probe()
        results = {"2026-12-28-switched-coupling": {"full_x": {"m": 1}},
                   "2026-12-28-switched-coupling-grid": {"full_x": {"m": 2}}}
        with patch.object(grid, "records_on", lambda dut: sorted(reversed(list(results)), key=grid.chronology)), \
                patch.object(grid, "load", results.__getitem__):
            latest, source = grid.merged("sha")
        self.assertEqual(latest["full_x"], {"m": 2})
        self.assertEqual(source["full_x"], "2026-12-28-switched-coupling-grid")

    def test_grid_keeps_supply_positions_and_times_returns_from_the_edge(self):
        grid, _ = self._probe()
        lines = grid.grid({("bcs", 125): {1.32: "286 mV"}}, "t")
        self.assertIn("— / — / 286 mV", "\n".join(lines))
        start = run.dips_wave(1.2).marks["rise2"][0]
        v = {"m_rel2_t": start + .424e-6, "m_4b60_vdd": .6}
        self.assertAlmostEqual(grid.after_edge(v, 1.2, "rel2") * 1e6, .424)

    def test_current_screen_counts_only_measured_units_strictly_above_10_ua(self):
        grid, _ = self._probe()
        units = [run.unit("full", "tt", 27, vc) for vc in run.SUPPLIES]
        measurements = [{"m_idd": 10e-6}, {}, {"m_idd": 11e-6}]
        with patch("builtins.print") as output:
            grid.report(list(zip(units, measurements)), [], {})
        output.assert_any_call("Measured `m_idd` at 2 of 99 units. Readings above the 10 µA reset-path screen numbered 1.")
        output.assert_any_call("Range 10.000 to 11.000 µA. The maximum occurs at `full_tt_27_132`.")

    def test_comparator_probe_reads_the_decision_and_the_pair_balance(self):
        sys.modules["run"] = run
        self.addCleanup(sys.modules.pop, "run", None)
        probe = _load("reset_path_comparator_probe", "comparator_probe.py")
        text = run.NETLIST.read_text()
        lines = probe.circuit(text, 0.9)
        names = [ln.split()[0] for ln in lines if ln.startswith("X")]
        # Every committed device once, the divider gone, vsense driven by a source.
        self.assertEqual(sorted(names), sorted(ln.split()[0] for ln in text.splitlines()
                                              if ln.startswith("X") and ln.split()[0] not in ("XRTP", "XRB", "XRB2", "XNSW")))
        self.assertTrue(any(ln.startswith("Vprobe vsense ") for ln in lines))
        deck = probe.deck("ff", 125, 0.9, Path("p.txt"))
        self.assertIn(".temp 125", deck)
        self.assertIn(f"dc Vprobe {probe.SWEEP_V[0]:g} {probe.SWEEP_V[1]:g} {probe.SWEEP_V[2]:g}", deck)
        for card in (".ic ", ".nodeset"):
            self.assertNotIn(card, deck)

        # A synthetic sweep: cmp_b falls through half rail at 0.740 V, the branch
        # currents cross at 0.750 V, and oa rises 1 V per 50 mV near the decision.
        def sweep(cmp_b_of):
            rows = []
            for i in range(4001):
                x = 0.70 + i * 25e-6
                cmp_b = cmp_b_of(x)
                row = {"vsense": x, "oa": min(1.0, max(0.0, 0.5 + (x - 0.740) * 20)), "na": 0.65,
                       "tail": 0.48, "nb": 0.19, "cmp_b": cmp_b, "cmp": 0.9 - cmp_b, "flt": 0.0,
                       "rst_n": 0.0, "i_tail": -2.6e-6, "i_nl": -1.3e-6 + (x - 0.750), "i_nr": -1.3e-6,
                       "i_p1": 1.3e-6, "i_p2": 1.3e-6, "i_bias": 1.05e-6, "i_vdd": -3e-6,
                       "nl_gm": 20e-6, "nl_vdss": 0.18, "nl_vds": 0.17, "nl_vth": 0.16, "nl_vgs": 0.26,
                       "nr_gm": 10e-6, "nr_vdss": 0.21, "nr_vds": 0.05, "nr_vth": 0.16, "nr_vgs": 0.33,
                       "nt_vdss": 0.17, "nt_vds": 0.48, "nt_vgs": 0.19, "nt_vth": 0.11,
                       "p1_gm": 23e-6, "p1_vdss": 0.15, "p1_vds": 0.25, "p1_vgs": -0.25, "p1_vth": -0.25,
                       "p2_vdss": 0.15, "p2_vds": -0.43, "p2_vgs": -0.25, "nb_vgs": 0.19, "nb_vth": 0.11,
                       "csn_vth": 0.11, "csp_vth": -0.25}
                rows.append(" ".join(f"{x:.6g} {row[name]:.6g}" for name in probe.VECTORS))
            return "\n".join(rows)

        r = probe.read_decision(probe.read_wrdata(sweep(lambda x: 0.9 if x < 0.740 else 0.0)), 0.9)
        self.assertAlmostEqual(r["decision_v"], 0.740, places=4)
        self.assertAlmostEqual(r["offset_v"], -0.010, places=4)
        self.assertAlmostEqual(r["balance_v"], 0.750, places=5)
        self.assertAlmostEqual(r["gain"], 20.0)
        self.assertAlmostEqual(r["oa_v"], 0.5, delta=1e-3)
        self.assertEqual(r["nr"]["vds"], 0.05)
        self.assertEqual(r["nr"]["vdss"], 0.21)
        self.assertAlmostEqual(r["i_tail_a"], 2.6e-6)
        with self.assertRaisesRegex(ValueError, "columns"):
            probe.read_wrdata("0.7 0.7 0.7")
        chatter = sweep(lambda x: 0.9 if x < 0.740 or x > 0.760 else 0.0)
        with self.assertRaisesRegex(ValueError, "2 times"):
            probe.read_decision(probe.read_wrdata(chatter), 0.9)
        with self.assertRaisesRegex(ValueError, "0 times"):
            probe.read_decision(probe.read_wrdata(sweep(lambda x: 0.9)), 0.9)

    def test_comparator_second_stage_tables_match_the_record(self):
        record_id = "2026-12-28-comparator-second-stage"
        sizing = (SIM.parent / "design" / "por_reset-sizing.md").read_text()
        section = sizing.split("## Comparator decision level over temperature (issue #82)", 1)[1].split("\n## ", 1)[0]
        note = {}
        for line in section.splitlines():
            cells = [c.strip() for c in line.strip("|").split("|")]
            # A trip row names a corner and its temperature (1.20 V) or its supply.
            if len(cells) in (7, 8) and re.fullmatch(r"`\w+`", cells[0]):
                temp, vdd = (int(cells[1]), 1.2) if len(cells) == 7 else (int(cells[1]), float(cells[2]))
                note[run.unit("full", cells[0].strip("`"), temp, vdd).uid] = cells[-5:]
        # 33 points at 1.20 V; the five tightest at the other two supplies, the
        # unmeasured ones included; and the five more units of the admitted slice.
        self.assertEqual(len(note), 48)
        self.assertNotIn("WAVE2_TABLE_HERE", section)
        source = (SIM / "reset-path" / "records" / f"{record_id}.md").read_text()
        trips = source.split("## Paired trips\n", 1)[1].split("\n## ", 1)[0]
        cells_of = {}
        for line in trips.splitlines():
            if line.startswith("| full_"):
                cells = [c.strip() for c in line.strip("|").split("|")]
                cells_of[cells[0]] = cells
        self.assertTrue(set(cells_of) <= set(note), sorted(set(cells_of) - set(note)))

        def close(text, value, digits):
            return abs(float(text) - value) <= 0.5 * 10 ** (-digits) + 1e-12

        for uid, (bracket, falling, hys, edges, current) in note.items():
            with self.subTest(unit=uid):
                if bracket.startswith("unmeasured"):
                    # A point the fleet did not run is listed as such, never as a value.
                    self.assertNotIn(uid, cells_of)
                    self.assertEqual((falling, hys, edges, current), ("unmeasured",) * 4)
                    continue
                c = cells_of[uid]
                self.assertEqual(bracket, c[1])
                self.assertTrue(close(falling, float(c[3]), 4), (falling, c[3]))
                self.assertTrue(close(hys, float(c[4]), 1), (hys, c[4]))
                self.assertEqual(edges, c[9])
                self.assertTrue(close(current, float(c[7]), 3), (current, c[7]))
                # Every listed point is within both proposed rows and made one round trip.
                lo, hi = map(float, bracket.split(" to "))
                self.assertTrue(record.RISE_MIN <= lo and hi <= record.RISE_MAX)
                self.assertTrue(50 <= float(hys) <= 150)
                self.assertEqual(edges, "2 / 2")

    def test_fault_miss_is_distinct_from_ineligible_or_unknown(self):
        v = {"m_vfall": 0.90, "m_4b60_vdd": 0.60, "m_4b60_start": 0.55,
             "m_4b60_lo": 0.40, "m_dip2_step": run.FINE_S}
        marks = run.dips_wave(1.2).marks
        start = record.entry_time(v, 1.2, "4b60")
        edge = run.EDGE_S / 0.8
        self.assertAlmostEqual(start, marks["fall2"][0] + (1.2 - .85) / .60 * edge)
        u = run.unit("full", "tt", 27, 1.2)
        self.assertIn("| 4b, 3 µs fault at 0.60 V | 0 | 1 | 0 | 0 |", record.summary({u: v}))
        self.assertIsNone(record.fault_score(dict(v, m_vfall=.62), 1.2, "4b60"))
        self.assertIsNone(record.fault_score(dict(v, m_4b60_start=-.2), 1.2, "4b60"))
        v.update(m_4b60_lo=.01, m_4b60_t=start+2e-6, m_rel2_start=.01)
        # An assertion without the recovery-start sample is not yet a latch.
        self.assertIsNone(record.fault_score({k: x for k, x in v.items() if k != "m_rel2_start"}, 1.2, "4b60"))
        self.assertIs(record.fault_score(v, 1.2, "4b60"), True)
        self.assertIs(record.fault_score(dict(v, m_4b60_relapse=start+2.5e-6), 1.2, "4b60"), False)
        self.assertIs(record.fault_score(dict(v, m_rel2_start=.21), 1.2, "4b60"), False)
        self.assertIsNone(record.fault_score(dict(v, m_4b60_t=start+3e-6), 1.2, "4b60"))

    def test_release_uses_both_events_and_the_third_edge_and_its_bottom(self):
        u = run.unit("full", "tt", 27, 1.2)
        a, b = run.dips_wave(u.vdd).marks["rise3"]
        cross = a + (b-a) * (1.0-.85) / (1.2-.85)
        v = {"vrise_lo": .999, "vrise_hi": 1.001, "m_4bod_vdd": .85, "m_dip3_step": run.FINE_S,
             "m_rel3_start": .01, "m_rel3_end": .6, "m_rel3_t": cross+2e-6,
             "m_rel3_high": cross+2.1e-6}
        # With no bracket for this edge, the whole edge bounds the crossing.
        self.assertIs(record.release_score(v, u.vdd, "rel3"), True)
        for step in (0., 2e-6):
            self.assertIsNone(record.release_score(dict(v, m_dip3_step=step), u.vdd, "rel3"))
        self.assertIsNone(record.release_score(dict(v, m_rel3_t=a+1.05e-6), u.vdd, "rel3"))
        late = dict(v, m_rel3_t=b+1.5e-3, m_rel3_high=b+1.5e-3)
        self.assertIs(record.release_score(late, u.vdd, "rel3"), False)
        self.assertIs(record.release_score(dict(v, m_rel3_t=a+.5e-6), u.vdd, "rel3"), False)
        self.assertIs(record.release_score(dict(v, m_rel3_low_again=cross+2.2e-6), u.vdd, "rel3"), False)
        v.update(vrise_rel3_lo=.999, vrise_rel3_hi=1.001)
        left, high, observed = record.release_bounds(v, u.vdd, "rel3")
        self.assertLess(left[0], 2e-6)
        self.assertGreater(left[1], 2e-6)
        self.assertLess(left[1] - left[0], 21e-9)
        self.assertIs(record.release_score(v, u.vdd, "rel3"), True)
        self.assertIs(record.release_score(dict(v, m_rel3_t=cross+.5e-6), u.vdd, "rel3"), False)
        self.assertIs(record.release_score(dict(v, m_rel3_high=cross+1.1e-3), u.vdd, "rel3"), False)
        self.assertIsNone(record.release_score(dict(v, m_rel3_t=cross+1e-6), u.vdd, "rel3"))
        self.assertIsNone(record.release_score(dict(v, m_rel3_high=cross+1e-3), u.vdd, "rel3"))
        # A 2 mV rail bracket at 12 V/s is much wider than the 1 µs minimum.
        v.update(m_ramp_start=0, m_ramp_end=.6, m_ramp_t=1/12+5e-6, m_ramp_high=1/12+6e-6)
        self.assertIsNone(record.release_score(v, u.vdd, "ramp"))

    def test_completed_failed_rising_endpoint_is_outside_without_a_trip(self):
        u = run.unit("full", "tt", 27, 1.2)
        for values in ({"vrise_lo_pin": .60}, {"vrise_hi_pin": 0.0}):
            self.assertIn("| Bisected rising trip, 0.92 to 1.06 V | 0 | 1 | 0 | 0 |",
                          record.summary({u: values}))
            self.assertIsNone(record.hysteresis(values))
        # The low endpoint met its requirement. There is no evidence about
        # the high endpoint if its transient did not reach the hold check.
        self.assertIsNone(record.rising_score({"vrise_lo_pin": 0.0}))

    def test_trip_limits_are_compared_with_the_whole_bracket(self):
        v = {"vrise": .97871, "vrise_lo": .97734, "vrise_hi": .98008, "m_vfall": .92796}
        band = record.hysteresis_interval(v)  # midpoint 50.75 mV
        self.assertIsNone(record.interval_within(band, record.HYS_MIN, record.HYS_MAX))
        self.assertIs(record.interval_within(
            record.hysteresis_interval(dict(v, m_vfall=.92)), .05, .15), True)
        self.assertIs(record.interval_within(
            record.hysteresis_interval(dict(v, m_vfall=.94)), .05, .15), False)
        edge = {"vrise": 1.06086, "vrise_lo": 1.05950, "vrise_hi": 1.06223}
        self.assertIsNone(record.rising_score(edge))

    def test_step_latch_is_checked_from_the_first_assertion(self):
        v = {"m_4c_start": .6, "m_4c_max": 0.0, "m_4c_t": .1, "m_rel4_start": 0.0,
             "m_4c_hold_step": run.FINE_S}
        self.assertIs(record.step_score(v), True)
        # A coarse trace cannot claim a hold, but a sampled excursion still counts.
        self.assertIsNone(record.step_score(dict(v, m_4c_hold_step=2e-6)))
        self.assertIs(record.step_score(dict(v, m_4c_hold_step=2e-6, m_4c_max=.4)), False)
        cold = {"m_cold1_max": .001, "m_cold1_hold_step": run.FINE_S}
        self.assertIs(record.cold_score(cold, 1), True)
        self.assertIsNone(record.cold_score(dict(cold, m_cold1_hold_step=.5e-6), 1))
        self.assertIs(record.cold_score({"m_cold1_max": .3}, 1), False)
        self.assertIs(record.step_score(dict(v, m_4c_relapse=.1)), False)
        del v["m_4c_t"]
        self.assertIsNone(record.step_score(v))

    def test_release_events_must_share_one_rising_crossing(self):
        # No bracket for this edge: each event alone fits some crossing on the
        # 66.7 ms return, but the 4.167 ms between them fits none.
        coarse = 200e-9      # a trace coarser than the section 3 limit
        v = {"m_4c_vdd": .4, "m_rel4_start": 0., "m_rel4_end": .6,
             "m_rel4_t": 53.207875e-3, "m_rel4_high": 57.374542e-3, "m_rel4_step": coarse}
        leaving, high, _ = record.release_bounds(v, 1.2, "rel4")
        self.assertGreater(leaving[1], run.T_REL_MIN_S)
        self.assertLess(high[0], run.T_REL_MAX_S)
        self.assertIs(record.release_score(v, 1.2, "rel4"), False)
        # At the limit the measured step decides: straddling stays open.
        limit = v["m_rel4_t"] + run.T_REL_MAX_S - run.T_REL_MIN_S
        for delta, expected in ((0., None), (2 * coarse + 1e-9, False)):
            self.assertIs(record.release_score(dict(v, m_rel4_high=limit + delta), 1.2, "rel4"), expected)
        # Never reaching half-rail is bounded by the end of observation.
        stuck = {k: x for k, x in v.items() if k != "m_rel4_high"}
        end = run.dips_wave(1.2).t
        self.assertIs(record.release_score(dict(stuck, m_rel4_end=-.6, m_rel4_t=end - 1.5e-3),
                                           1.2, "rel4"), False)

    def test_release_below_the_floor_needs_no_trip_bracket(self):
        rise = run.dips_wave(1.2).marks["rise4"][0]
        at = rise + (.5 - run.VALID_V) / run.QS_RATE
        v = {"m_4c_vdd": .4, "m_rel4_start": 0.0, "m_rel4_end": .6,
             "m_rel4_t": at - 1e-6, "m_rel4_high": at}
        self.assertIs(record.release_score(v, 1.2, "rel4"), False)
        low, high = record.release_rail(v, 1.2, "rel4")
        self.assertAlmostEqual(low, .5, places=3)
        self.assertAlmostEqual(high, .5, places=3)

    def test_absolute_release_deadline_is_independent_of_the_trip_bracket(self):
        rise = run.dips_wave(1.2).marks["rise4"][0]
        deadline = rise + (record.RISE_MAX - .4) / run.QS_RATE + run.T_REL_MAX_S
        values = {"m_4c_vdd": .4, "m_rel4_start": 0., "m_rel4_end": .6,
                  "m_rel4_t": deadline - 50e-9, "m_rel4_step": run.FINE_S}
        for delta, expected in ((-20e-9, None), (5e-9, None), (20e-9, False)):
            measured = dict(values, m_rel4_high=deadline + delta)
            self.assertIs(record.release_score(measured, 1.2, "rel4"), expected)
        self.assertIs(record.release_score(dict(values, m_rel4_end=-.6), 1.2, "rel4"), False)

    def test_slow_return_scoring_requires_measured_resolution(self):
        start = run.dips_wave(1.2).marks["rise4"][0]
        crossing = start + (.98 - .4) / run.QS_RATE
        v = {"m_4c_vdd": .4, "m_rel4_start": 0., "m_rel4_end": .6,
             "vrise_rel4_lo": .98, "vrise_rel4_hi": .980001,
             "m_rel4_t": crossing + 2e-6, "m_rel4_high": crossing + 3e-6,
             "m_4c_hold_step": run.FINE_S}
        # A step above the section 3 limit, or no measured step at all (the
        # transient stopped before the window was traced), never counts within.
        untraced = {k: x for k, x in v.items() if k != "m_rel4_step"}
        self.assertIsNone(record.release_score(untraced, 1.2, "rel4"))
        for step in (250e-9, 198e-9, run.DIP_MAX_STEP_S):
            self.assertIsNone(record.release_score(dict(untraced, m_rel4_step=step), 1.2, "rel4"))
        # ... but an observed miss on a coarse trace still counts.
        coarse = dict(v, m_rel4_step=200e-9, m_rel4_t=crossing + .5e-6)
        self.assertIs(record.release_score(coarse, 1.2, "rel4"), False)
        self.assertIs(record.release_score(dict(v, m_rel4_step=run.FINE_S), 1.2, "rel4"), True)
        # The hold is the other half of the same window: a fine return cannot
        # qualify a pass over a coarse or untraced hold.
        fine = dict(v, m_rel4_step=run.FINE_S)
        no_hold = {k: x for k, x in fine.items() if k != "m_4c_hold_step"}
        self.assertIsNone(record.release_score(no_hold, 1.2, "rel4"))
        for step in (200e-9, 2e-6, run.DIP_MAX_STEP_S):
            self.assertIsNone(record.release_score(dict(fine, m_4c_hold_step=step), 1.2, "rel4"))
        # An observed miss under coarse hold sampling still counts.
        miss = dict(fine, m_4c_hold_step=2e-6, m_rel4_t=crossing + .5e-6)
        self.assertIs(record.release_score(miss, 1.2, "rel4"), False)

    def test_return_release_needs_its_own_bracket_and_a_resolved_interval(self):
        start = run.dips_wave(1.2).marks["rise4"][0]
        crossing = start + (.98 - .4) / run.QS_RATE
        v = {"m_4c_vdd": .4, "m_rel4_start": 0., "m_rel4_end": .6, "m_rel4_step": run.FINE_S,
             "m_4c_hold_step": run.FINE_S, "m_rel4_t": crossing + 2e-6, "m_rel4_high": crossing + 3e-6}
        # Without a bracket the whole 66.7 ms edge stands in for the crossing,
        # so both intervals straddle their limits and nothing counts within.
        leaving, high, observed = record.release_bounds(v, 1.2, "rel4")
        self.assertLess(leaving[0], run.T_REL_MIN_S)
        self.assertGreater(leaving[1], run.T_REL_MIN_S)
        self.assertLess(high[0], run.T_REL_MAX_S)
        self.assertGreater(high[1], run.T_REL_MAX_S)
        self.assertGreater(observed, run.T_REL_MAX_S)
        self.assertIsNone(record.release_score(v, 1.2, "rel4"))
        # A 10.7 µV bracket (16 halvings) is 0.9 µs at 12 V/s and resolves
        # the 1 µs floor; a 24 µV one leaves the interval straddling it.
        for lo, hi, expected in ((.9787643, .9787750, True), (.979988, .980012, None),
                                 (.9799, .9801, None)):
            measured = dict(v, vrise_rel4_lo=lo, vrise_rel4_hi=hi)
            leaving, _, _ = record.release_bounds(measured, 1.2, "rel4")
            self.assertLessEqual(leaving[1] - leaving[0], (hi - lo) / run.QS_RATE + 2 * run.FINE_S + 1e-12)
            self.assertIs(record.release_score(measured, 1.2, "rel4"), expected, (lo, hi, leaving))
        # The 12 V/s startup bracket would resolve this delay too; the
        # scorer reads the return's own bracket, never the startup's.
        borrowed = dict(v, vrise_lo=.9787643, vrise_hi=.9787750)
        self.assertIsNone(record.release_score(borrowed, 1.2, "rel4"))
        # Crossing uncertainty can also leave a short delay inconclusive:
        # 1.5 µs against a 2 µs-wide bracket cannot clear the floor.
        wide = dict(v, vrise_rel4_lo=.97998, vrise_rel4_hi=.98002, m_rel4_t=crossing + 1.5e-6)
        leaving, _, _ = record.release_bounds(wide, 1.2, "rel4")
        self.assertGreater(leaving[1], run.T_REL_MIN_S)
        self.assertIsNone(record.release_score(wide, 1.2, "rel4"))

    def test_return_clock_and_search_follow_the_edge(self):
        fine = run._f(1.01 / run.FINE_S)
        for vc in run.SUPPLIES:
            windows = run.dip_windows(vc)
            clock = run.dip_clock(vc)
            pwl = next(ln for ln in clock if ln.startswith("Vwindows "))
            flat = pwl.split("PWL(")[1].rstrip(")").split()
            points = [" ".join(flat[i:i + 2]) for i in range(0, len(flat), 2)]
            hold, (_, stop) = windows["4c_hold"], windows["rel4"]
            # One fine clock from 100 ns before the fall to 100 ns after the
            # return ends, with no level change anywhere on the return itself.
            f = run._f
            self.assertEqual(points[-4:], [f"{f(hold[0] - 2 * run.FINE_S)} 0", f"{f(hold[0] - run.FINE_S)} 1",
                                           f"{f(stop + run.FINE_S)} 1", f"{f(stop + 2 * run.FINE_S)} 0"])
            self.assertEqual(len(clock), 5)
            self.assertEqual(clock[-1], f".model dip_clock triangle(cntl_array=[0 1] freq_array=[1 {fine}])")
            self.assertIn("Bclock_en clock_en 0 V = v(d)*v(windows)", clock)
        self.assertFalse(hasattr(run, "SLOW_RETURN_S"))
        deck = run.deck(run.unit("nocap", "tt", 27, 1.2))
        resume = run.dips_wave(1.2).marks["rise4"][0]
        lines = deck.splitlines()
        self.assertIn("Bsearch4 search4 0 V = v(l4) * (v(pdip4) + min(max(v(h) - 0.4, 0), "
                      f"v(search_rate) * max(time - {run._f(resume)}, 0)))", lines)
        self.assertIn("Vs s 0 1", lines)
        self.assertTrue(next(ln for ln in lines if ln.startswith("Bsearch ")).startswith(
            "Bsearch search 0 V = v(s) * min("))
        # pdip4 is the dips through the end of the 0.4 V hold, nothing after.
        pdip = [ln for ln in lines if ln.startswith("Vpdip4 ")][0]
        self.assertTrue(pdip.endswith(f" {run._f(resume)} 0.4)"), pdip)
        self.assertNotIn(f" {run._f(run.dips_wave(1.2).marks['rise4'][1])} ", pdip)
        search = deck[deck.index("alter vd = 0\nalter vs = 0"):deck.index("alter vs = 1")]
        self.assertIn("alter vd = 0\nalter vs = 0\nalter vl4 = 1\nsetplot const\n", search)
        self.assertIn(f"let check = {run._f(resume)} + (level - 0.4) / 12 + 0.001", search)
        self.assertIn(f"while it lt 2 or (it lt {2 + run.REL4_BISECT_ITERS} and bracket)", search)
        # An aborted return trial retries at the same search level and time step on every rung.
        step = run._f(run.REL4_SEARCH_STEP_S)
        trials = [line.strip() for line in search.splitlines() if line.strip().startswith("tran ")]
        self.assertEqual(trials, [f"tran {step} $&stop 0 {step} uic"] * (1 + len(run.RECOVERY)))
        self.assertIn("let vrise_rel4_lo = lo", search)
        # The return bracket is narrow enough to resolve the 1 µs floor at
        # 12 V/s; the eight-halving bracket of the other searches is not.
        span = (run.BISECT_HI_V - run.BISECT_LO_V) / run.QS_RATE
        self.assertLess(span / 2 ** run.REL4_BISECT_ITERS, run.T_REL_MIN_S)
        self.assertGreater(span / 2 ** run.BISECT_ITERS, 10 * run.T_REL_MIN_S)
        # The cold searches keep the plain ramp: it is switched off once.
        self.assertEqual(deck.count("alter vs = 0"), 1)

    def test_candidate_decks_share_the_dip_generators_without_the_return(self):
        # Both timing choices are the campaign generator's: the fourth fine
        # window ends after the 12 V/s return, or after the 0.4 V hold.
        f = run._f
        for vc in run.SUPPLIES:
            windows = run.dip_windows(vc)
            for with_return, stop in ((True, windows["rel4"][1]), (False, windows["4c_hold"][1])):
                pwl = next(ln for ln in run.dip_clock(vc, with_return=with_return) if ln.startswith("Vwindows "))
                flat = pwl.split("PWL(")[1].rstrip(")").split()
                self.assertEqual(" ".join(flat[-4:]), f"{f(stop + run.FINE_S)} 1 {f(stop + 2 * run.FINE_S)} 0")
            # Without the return, the dip script is the campaign's own prefix:
            # the transient and every measurement, then none of the bracket's
            # setup, search and teardown.
            full = run.dips_script(vc, True)
            short = run.dips_script(vc, True, with_return=False)
            self.assertEqual(short, full[:len(short)])
            tail = full[len(short):]
            self.assertEqual((tail[0], tail[2], tail[-2], tail[-1]),
                             ("alter vd = 0", "alter vl4 = 1", "alter vl4 = 0", "alter vs = 1"))
            self.assertTrue(any("vrise_rel4" in ln for ln in tail))
            self.assertFalse(any("vrise_rel4" in ln or "vl4" in ln for ln in short))
        # The comparison deck carries that clock verbatim and that script,
        # and nothing that would replay the return at the fine step.
        deck = compare.deck("split-wide", "tt", 27, 1.2)
        lines = deck.splitlines()
        clock = run.dip_clock(1.2, with_return=False)
        at = lines.index(clock[0])
        self.assertEqual(lines[at:at + len(clock)], clock)
        for gone in ("alter vl4 = 1", "alter vs = 0", "vrise_rel4"):
            self.assertNotIn(gone, lines)
        dips = run.dips_wave(1.2)
        self.assertIn(f"tran {f(run.DIP_MAX_STEP_S)} {f(dips.t)} 0 {f(run.DIP_MAX_STEP_S)} uic", lines)
        for kept in ("m_4a_min", "m_4b60_t", "m_4bod_t", "m_4c_max", "m_rel4_t", "m_cold1_max"):
            self.assertIn(kept, deck)

    def test_no_pull_up_counts_both_states_at_the_deadline(self):
        v = {key: 1.2 for key in ("m_npu", "m_npu_late", "m_npu_recovered", "m_npu_recovered_late")}
        self.assertIs(record.npu_score(v, 1.2), True)
        self.assertIs(record.npu_score(dict(v, m_npu_recovered=0, m_npu_recovered_late=0), 1.2), False)
        self.assertIsNone(record.npu_score(dict(v, m_npu=0), 1.2))
        wave = run.npu_wave(1.2)
        for edge, next_time in (("ramp", wave.marks["fall"][0]), ("rise", wave.t)):
            self.assertGreater(next_time, wave.marks[edge][1] + run.T_REL_MAX_S)

    def test_fast_start_needs_its_own_threshold_bracket(self):
        resume = run.cold_wave(1.2, run.RATE_FAST).marks["resume"][0]
        event = resume + (1.038 - run.VALID_V) / run.RATE_FAST + .75e-6
        v = {"vrise_lo": .977, "vrise_hi": .980, "m_cold2_start": 0,
             "m_cold2_t": event, "m_cold2_high": event + .03e-6, "m_cold2_end": .6}
        self.assertIsNone(record.release_score(v, 1.2, "cold2"))
        v.update(vrise_cold2_lo=1.037, vrise_cold2_hi=1.040)
        self.assertIs(record.release_score(v, 1.2, "cold2"), False)

    def test_collect_requires_current_unique_pass_entry_and_matching_output(self):
        good = run.unit("full", "tt", 27, 1.2)
        bad = run.unit("full", "ss", -40, 1.08)
        deck = run.deck(good)
        marker = next(ln[5:] for ln in deck.splitlines() if ln.startswith("echo reset_path_complete "))
        stream = f"Circuit: * por_reset {good.uid}\nvrise = 0.990\nm_vfall = 0.90\n{marker}\n"
        entry = {"id": good.uid, "deck": f"{good.uid}.spice", "status": "pass",
                 "deck_sha256": hashlib.sha256(deck.encode()).hexdigest(),
                 "stdout": f"{good.uid}/stdout.bin"}
        failed = {"id": bad.uid, "status": "error", "diagnostics": [{"code": "engine_error"}]}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            stdout = out / "full" / "artifacts" / good.uid / "stdout.bin"
            stdout.parent.mkdir(parents=True)
            stdout.write_text(stream)
            self.assertEqual(record.collect(out)[0][good], {})
            report = out / "full" / "report.json"
            for entries in ([], [entry, entry], [dict(entry, deck_sha256="stale")],
                            [dict(entry, stdout=f"{bad.uid}/stdout.bin")],
                            [dict(entry, stdout_sha256="wrong")]):
                report.write_text(json.dumps({"units": entries}))
                self.assertEqual(record.collect(out)[0][good], {})
            report.write_text(json.dumps({"backend": "batch", "units": [entry, failed]}))
            stdout.write_text(stream.replace(marker, "reset_path_complete stale"))
            self.assertEqual(record.collect(out)[0][good], {})
            stdout.write_text(stream)
            results, streams, unfinished, backends, jobs, aborted = record.collect(out)
            self.assertEqual(aborted, {})
            with mock.patch.object(record, "HERE", out / "archive"), mock.patch("builtins.print"):
                for reason in (None, "", " \t"):
                    with self.assertRaisesRegex(SystemExit, "--subset-reason"):
                        record.write_record(out, "point", reason)
                    self.assertFalse((record.HERE / "records").exists())
                record.write_record(out, "point", "Single TT probe.")
                bundle = record.HERE / "records"
                self.assertIn("Single TT probe.", (bundle / "point.md").read_text())
                self.assertTrue((bundle / "point" / "full-report.json.gz").is_file())
                with self.assertRaisesRegex(SystemExit, "append-only"):
                    record.write_record(out, "point", "Single TT probe.")
                with mock.patch.object(run, "units", return_value=[good]):
                    record.write_record(out, "complete")
                self.assertNotIn("PARTIAL RECORD", (bundle / "complete.md").read_text())
        self.assertEqual(results[good], {"vrise": .99, "m_vfall": .9})
        self.assertEqual(results[bad], {})
        self.assertEqual(list(unfinished), [bad.uid])
        self.assertEqual(jobs, {"full": {"job": None, "instance": None, "pool": None,
                                         "elapsed_s": None, "state": None}})
        md = record.markdown(results, unfinished, backends, "t", jobs=jobs)
        self.assertIn("- Job `full`: ngspice.", md)
        self.assertIn("PARTIAL RECORD: 1 of 165 units have results", md)
        self.assertIn(f"error (engine_error): 1 unit(s): `{bad.uid}`", md)

    def test_record_refuses_missing_or_empty_input_and_archives_fleet_refusal(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "campaign"
            with mock.patch.object(record, "HERE", Path(tmp) / "archive"), mock.patch("builtins.print"):
                records = record.HERE / "records"
                with self.assertRaisesRegex(SystemExit, "campaign directory"):
                    record.write_record(out, "attempt", "Fleet probe.")
                (out / "full").mkdir(parents=True)
                report = out / "full" / "report.json"
                report.write_text('{"units":[]}')
                with self.assertRaisesRegex(SystemExit, "no reset-path results"):
                    record.write_record(out, "attempt", "Fleet probe.")
                report.unlink()
                diagnostic = ("[batch_no_capacity] batch backend failed: shared vCPU budget "
                              "exhausted after 6 launch attempts\n")
                (out / "full" / "stderr.log").write_text(diagnostic)
                with self.assertRaisesRegex(SystemExit, "--subset-reason"):
                    record.write_record(out, "attempt")
                self.assertFalse(records.exists())
                record.write_record(out, "attempt", "Fleet capacity wait expired.")
                md = (records / "attempt.md").read_text()
                self.assertIn("PARTIAL RECORD: 0 of 165", md)
                self.assertIn("batch_no_capacity (6 launch attempts)", md)
                with gzip.open(records / "attempt" / "full-stderr.log.gz", "rt") as saved:
                    self.assertEqual(saved.read(), diagnostic)

    def test_record_reads_a_group_slice_by_slice_and_archives_each_job_once(self):
        first = run.unit("full", "tt", 27, 1.2)
        second = run.unit("full", "ss", -40, 1.2)
        third = run.unit("nocap", "ff", 125, 1.2)

        def transcript(u):
            marker = next(ln[5:] for ln in run.deck(u).splitlines() if ln.startswith("echo reset_path_complete "))
            return f"Circuit: * por_reset {u.uid}\nm_vfall = 0.90\n{marker}\n"

        def passed(u):
            return {"id": u.uid, "deck": f"{u.uid}.spice", "status": "pass",
                    "deck_sha256": hashlib.sha256(run.deck(u).encode()).hexdigest(),
                    "stdout": f"{u.uid}/stdout.bin"}

        def failed(u):
            return {"id": u.uid, "status": "error", "diagnostics": [{"code": "engine_error"}]}

        trouble = ('doAnalyses: TRAN:  Timestep too small; time = 0.0822345, timestep = 2.5e-17: '
                   'trouble with node "xdut.vsense"')

        fleet = {"remote": {"job_id": "klt-sim-0123456789ab", "instance_type": "m6i.4xlarge",
                            "elapsed_seconds": 412, "state": "done"}, "max_workers": 8}

        def job(out, name, entries, streams=(), environment=None):
            directory = out / name
            (directory / "artifacts").mkdir(parents=True)
            (directory / "request.json").write_text("{}")
            for u in streams:
                path = directory / "artifacts" / u.uid / "stdout.bin"
                path.parent.mkdir()
                path.write_text(transcript(u))
            (directory / "report.json").write_text(json.dumps(
                {"backend": "batch", "units": entries, "environment": environment or {}}))

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            job(out, "full/99", [passed(first), failed(second)], (first, second), fleet)
            job(out, "full/100", [failed(first), passed(second)], (first, second))
            (out / "full" / "100" / "artifacts" / second.uid / "stderr.bin").write_text(
                f"{trouble}\n\ntran simulation(s) aborted\n")
            job(out, "nocap/00", [failed(third)], (third,))
            job(out, "nocap/01", [passed(third)], (third,))
            refused = out / "full" / "101"
            refused.mkdir()
            (refused / "request.json").write_text("{}")
            (refused / "stderr.log").write_text("[batch_no_capacity] batch backend failed: shared vCPU "
                                                "budget exhausted after 3 launch attempts\n")
            results, streams, unfinished, backends, jobs, aborted = record.collect(out)
            # A verified result stands; a unit that failed in one slice is read from its re-run.
            self.assertEqual(results[first], {"m_vfall": .9})
            self.assertEqual(results[second], {"m_vfall": .9})
            self.assertEqual(results[third], {"m_vfall": .9})
            self.assertEqual(unfinished, {})
            self.assertEqual(backends, {"full": "batch", "nocap": "batch"})
            self.assertEqual(aborted, {second.uid: [trouble, "tran simulation(s) aborted"]})
            results[second]["recoveries_0"] = 1
            md = record.markdown(results, unfinished, backends, "t", aborted=aborted)
            self.assertIn(f"; recovered 1 at `{run.RECOVERY[0]}`", md)
            del results[second]["recoveries_0"]
            self.assertEqual(list(jobs), ["full/99", "full/100", "nocap/00", "nocap/01"])
            self.assertEqual(jobs["full/99"], {"job": "klt-sim-0123456789ab", "instance": "m6i.4xlarge",
                                               "pool": 8, "elapsed_s": 412, "state": "done"})
            with mock.patch.object(record, "HERE", out / "archive"), mock.patch("builtins.print"):
                record.write_record(out, "slices", "First slices of the grid.")
                bundle = record.HERE / "records" / "slices"
                md = (record.HERE / "records" / "slices.md").read_text()
            self.assertIn("- Job `full/99`: klt-sim-0123456789ab, m6i.4xlarge, pool of 8, 412 s.", md)
            # A unit that passed can still carry an aborted analysis: it is named with ngspice's line.
            self.assertIn(f"- `{second.uid}`: 1 abort line(s), the first: {trouble}; "
                          "tran simulation(s) aborted; no rung completed it", md)
            self.assertIn("- Job `full/100`: ngspice.", md)
            self.assertLess(md.index("- Job `full/99`"), md.index("- Job `full/100`"))
            self.assertIn("- `full/101` submission: batch_no_capacity (3 launch attempts). "
                          "Diagnostic in `slices/full-101-stderr.log.gz`.", md)
            self.assertEqual(sorted(p.name for p in bundle.iterdir()),
                             ["full-100-report.json.gz", "full-101-stderr.log.gz", "full-99-report.json.gz",
                              "nocap-00-report.json.gz", "nocap-01-report.json.gz", "stdout.json.gz"])

    def test_differences_name_the_units_that_change_a_verdict(self):
        text = "\n".join(differences.section("2026-12-26-fine-return-ff-fs-tt"))
        # The trip − 50 mV fault of full_tt_125_120 goes from within to unscored; all else stands.
        table = text.partition("**Units that change a verdict**\n\n")[2].split("\n\n", 1)[0]
        self.assertIn("| full_tt_125_120 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |", table)
        self.assertEqual([line.split(" | ")[0].strip("| ") for line in table.splitlines()
                          if line.startswith("| full_")], ["full_tt_125_120"])
        self.assertIn("7 of the 8 units with an earlier result keep every verdict before the "
                      "return; 1 change at least one.", text)
        # Its falling decision moved by 52 µV, as the record says, and the bracket did not.
        row = next(line for line in text.splitlines() if line.startswith("| full_tt_125_120 | no "))
        self.assertIn("| unchanged | 0.891731 V → 0.891679 V |", row)
        text = "\n".join(differences.section("2026-12-26-fine-return-bcs-wcs"))
        self.assertIn("5 of the 6 units with an earlier result keep every verdict before the "
                      "return; 1 change at least one.", text)
        table = text.partition("**Units that change a verdict**\n\n")[2].split("\n\n", 1)[0]
        self.assertEqual({line.split(" | ")[0].strip("| ") for line in table.splitlines()
                          if line.startswith("| full_")}, {"full_bcs_125_120"})

    def test_replay_loads_each_archive_once_and_keeps_repeated_comparisons(self):
        current = "2026-12-26-fine-return-tt"
        older = "2026-12-26-corrected-tt"
        other_dut = "2026-12-28-fault-floor"
        coverage_only = "2026-12-26-fine-return-bcs-wcs"
        earlier = (other_dut, current, older, current)
        with mock.patch.object(differences, "load", wraps=differences.load) as load:
            report = differences.section(current, earlier, prior_coverage=(coverage_only,))
        self.assertEqual(load.call_args_list, [mock.call(rid) for rid in (current, other_dut, older, coverage_only)])
        links = ", ".join(f"[{rid}]({rid}.md)" for rid in reversed(earlier))
        self.assertIn(f"### Differences before the return from the {links} records", report)
        # The final occurrence of current wins over older for their shared unit.
        self.assertTrue(any(row.startswith("| full_tt_27_120 | yes | unchanged | unchanged | none | none |")
                            for row in report))

    def test_sizing_note_counts_the_units_with_the_10_ns_return(self):
        fine = differences.with_fine_return(differences.load(rid) for rid in budget.FIRST_CUT_RECORDS)
        sizing = " ".join((SIM.parent / "design" / "por_reset-sizing.md").read_text().split())
        self.assertIn(f"The 10 ns return is measured at {len(fine['full'])} of the 99 `full` units.", sizing)

    def test_every_first_cut_full_and_nocap_unit_carries_a_traced_10_ns_return(self):
        fine = differences.with_fine_return(differences.load(rid) for rid in budget.FIRST_CUT_RECORDS)
        for variant in ("full", "nocap"):
            with self.subTest(variant=variant):
                self.assertEqual(fine[variant], {u.uid for u in run.units() if u.variant == variant})
        # The nohys deck runs no dip bench, so it measures no return.
        self.assertEqual(fine["nohys"], set())

    def test_split_filter_coverage_matches_its_own_archive(self):
        record_id = "2026-12-28-split-capacitor-filter"
        report = differences.section(record_id)
        self.assertIn("measured in 8 of the 99 `full` units: 8 in this record and 0 in earlier records.",
                      report[2])
        self.assertIn("91 have no verified run on this DUT", report[2])
        self.assertIn("`nocap` 8 of 33, `nohys` 0 of 33", report[2])
        committed = (record.HERE / "records" / f"{record_id}.md").read_text()
        self.assertIn("\n".join(report) + "\n\n## Measurement criteria", committed)

    def test_record_discovers_only_verified_coverage_for_its_dut(self):
        first = run.unit("full", "tt", 27, 1.08)
        second = run.unit("full", "tt", 27, 1.2)
        third = run.unit("full", "tt", 27, 1.32)
        values = {"vrise_rel4_lo": .98, "m_rel4_step": 9.9e-9}
        transcript = "".join(f"{key} = {value}\n" for key, value in values.items())
        netlist = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(record, "HERE", Path(tmp)):
            records = Path(tmp) / "records"
            cases = (
                ("prior", netlist, [first, second], [first]),
                ("candidate", None, [second], [second]),
                ("other-dut", "1" * 64, [third], [third]),
            )
            for name, sha, reported, verified in cases:
                bundle = records / name
                bundle.mkdir(parents=True)
                (bundle / "stdout.json.gz").write_bytes(gzip.compress(json.dumps(
                    {u.uid: transcript for u in reported}).encode()))
                (bundle / "full-report.json.gz").write_bytes(gzip.compress(json.dumps(
                    {"units": [{"id": u.uid, "status": "pass"} for u in reported]}).encode()))
                if sha:
                    (records / f"{name}.md").write_text(
                        f"- DUT `design/por_reset.spice`, SHA-256 `{sha}`.\n"
                        + record.verified_unit_line([u.uid for u in verified]))

            with mock.patch.object(record, "collect", return_value=({third: values}, {}, {}, {}, {}, {})):
                record.write_record(Path(tmp), "new", "Single point.")
            md = (records / "new.md").read_text()
            self.assertEqual(md.count("## Campaign coverage"), 1)
            self.assertIn("measured in 2 of the 99 `full` units: 1 in this record and 1 in earlier records.", md)
            self.assertIn(record.verified_unit_line([third.uid]), md)

    def test_candidate_tally_is_generated_from_verified_archive(self):
        record_id = "2026-12-28-filter-candidates"
        records = record.HERE / "records"
        bundle = records / record_id
        streams = json.loads(gzip.decompress((bundle / "stdout.json.gz").read_bytes()))
        with tempfile.TemporaryDirectory() as tmp:
            for path in bundle.glob("*-report.json.gz"):
                part = Path(tmp) / path.name.split("-", 1)[0]
                part.mkdir()
                report = gzip.decompress(path.read_bytes())
                (part / "report.json").write_bytes(report)
                units = json.loads(report)["units"]
                (part / "request.json").write_text(json.dumps({"decks": [{"id": u["id"]} for u in units]}))
                for u in units:
                    artifact = part / "artifacts" / u["id"] / "stdout.bin"
                    artifact.parent.mkdir(parents=True)
                    artifact.write_text(streams[u["id"]])
            results, _, _, expected = compare.collect(Path(tmp))
        self.assertEqual(len(results), 24)
        verdict_tables = "\n".join(compare.verdict_tables(results, expected))
        committed = (records / f"{record_id}.md").read_text()
        self.assertIn(verdict_tables, committed)
        self.assertIn("| `split-wide` | 24 | 6 | 0 | 0 |", verdict_tables)
        self.assertIn("| `split-sc` | 14 | 10 | 0 | 6 |", verdict_tables)

    def test_export_holds_reset_on_both_cold_ramps_and_asserts_on_faults(self):
        bundle = compare.HERE / "records" / "2026-12-28-cold-start"
        streams = json.loads(gzip.decompress((bundle / "stdout.json.gz").read_bytes()))
        passes = record.archived_passes(bundle)
        points = compare.points(startup=True)
        self.assertIn(("tt", -40, 1.2), points)
        self.assertIn(("res_wcs", -40, 1.2), points)
        for point in points:
            name = compare.uid("export", *point)
            with self.subTest(name=name):
                stream = streams[name]
                self.assertTrue(any(compare.verified(name, unit, stream) for unit in passes[name]))
                values = record.parse(stream)
                self.assertIs(record.cold_score(values, 1), True)
                self.assertIs(record.cold_score(values, 2), True)
                self.assertIs(record.fault_score(values, point[2], "4b60"), True)
                self.assertIs(record.fault_score(values, point[2], "4bod"), True)

    def test_candidate_coverage_counts_complete_failures_and_refusals_once(self):
        names = [compare.uid("split", *point) for point in compare.points()]
        for timeout in (True, False):
            with self.subTest(timeout=timeout), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                for attempt in ("00", "01"):
                    part = root / "retry" / attempt
                    part.mkdir(parents=True)
                    (part / "request.json").write_text(json.dumps({"decks": [{"id": n} for n in names]}))
                    if timeout:
                        (part / "report.json").write_text(json.dumps(
                            {"units": [{"id": n, "status": "timeout"} for n in names]}))
                records = root / "records"
                records.mkdir()
                baseline = "2026-12-28-filter-candidates"
                (records / baseline).symlink_to(compare.HERE / "records" / baseline)
                with mock.patch.object(compare, "HERE", root):
                    compare.write_record(root, "retry", baseline=baseline)
                text = (root / "records/retry.md").read_text()
                self.assertIn("5 of 10 units have verified results", text)
                archived = json.loads(gzip.decompress((records / "retry/expected.json.gz").read_bytes()))
                self.assertEqual(len(archived), 10)
                self.assertTrue(set(names).issubset(archived))
                self.assertIn("| `split` | 0 | 0 | 0 | 30 |", text)
                self.assertIn("| `split-wide` | 24 | 6 | 0 | 0 |", text)

    def test_refused_request_without_any_report_records_zero_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with mock.patch.object(compare.subprocess, "run", return_value=subprocess.CompletedProcess([], 1)) as sim:
                self.assertEqual(compare.submit(root, "empty", ("export",), local=True), 1)
                self.assertEqual(sim.call_count, 7)
            with mock.patch.object(compare, "HERE", root):
                compare.write_record(root, "empty")
            text = (root / "records/empty.md").read_text()
            self.assertIn("0 of 7 units have verified results", text)
            self.assertIn("| `export` | 0 | 0 | 0 | 42 |", text)
            self.assertIn("| `res_wcs_-40_1.2` | no run |", text)

    def test_candidate_submit_writes_the_current_fault_floor(self):
        cand, corner, temp, supply = "two-pole", "ss", -40, 1.2
        name = compare.uid(cand, corner, temp, supply)
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            compare.subprocess, "run", return_value=subprocess.CompletedProcess([], 0)
        ):
            root = Path(tmp)
            self.assertEqual(compare.submit(root, "fresh", (cand,), local=True), 0)
            path, = (root / "fresh").glob(f"*/decks/{name}.spice")
            deck = path.read_text()
        self.assertIn("meas tran m_vfall_residual FIND vfall_residual", deck)
        self.assertIn("alter vb = max(0.4, floor(", deck)
        self.assertNotEqual(deck, compare.deck(cand, corner, temp, supply, floor=run.FaultFloor.LEGACY))

    def test_candidate_record_keeps_the_newest_verified_attempt_across_99_to_100(self):
        name = "two-pole_ss_m40_120"
        point = compare.split(name)
        deck = compare.deck(*point)
        legacy = compare.deck(*point, floor=run.FaultFloor.LEGACY)
        deck_sha = hashlib.sha256(deck.encode()).hexdigest()

        def transcript(source, bottom):
            marker = next(line[5:] for line in source.splitlines() if line.startswith("echo reset_path_complete "))
            return "\n".join((
                "m_vfall = 0.89926596",
                f"m_4bod_vdd = {bottom}",
                "m_4bod_start = 0.60",
                "m_4bod_t = 0.006107308",
                "m_4bod_lo = 0.00008",
                "m_rel3_start = 0.00008",
                "m_dip3_step = 9.9e-9",
                marker, "",
            ))

        legacy_stream = transcript(legacy, 0.849266)
        current_stream = transcript(deck, 0.849265)

        def attempt(root, part, status, stream, digest=deck_sha):
            directory = root / part
            (directory / "artifacts" / name).mkdir(parents=True)
            (directory / "request.json").write_text(json.dumps({"decks": [{"id": name}]}))
            (directory / "report.json").write_text(json.dumps(
                {"units": [{"id": name, "status": status, "deck_sha256": digest}]}))
            if stream is not None:
                (directory / "artifacts" / name / "stdout.bin").write_text(stream)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "retry"
            attempt(root, "99", "pass", legacy_stream, hashlib.sha256(legacy.encode()).hexdigest())
            results, streams, _, _ = compare.collect(root)
            self.assertEqual(streams[name], legacy_stream)
            self.assertIsNone(record.fault_score(results[name], 1.2, "4bod"))
            self.assertEqual(compare.passed(root), set())
            attempt(root, "100", "pass", current_stream)
            attempt(root, "101", "timeout", "m_4bod_vdd = 0.84\n")
            self.assertEqual(compare.passed(root), {name})

            with mock.patch.object(compare, "HERE", Path(tmp)):
                compare.write_record(Path(tmp), "retry")
            records = Path(tmp) / "records"
            archived = json.loads(gzip.decompress((records / "retry/stdout.json.gz").read_bytes()))
            self.assertEqual(archived[name], current_stream)
            text = (records / "retry.md").read_text()
            fault_table = text.split("### 4b, 3 µs fault at falling trip − 50 mV\n", 1)[1].split("\n### ", 1)[0]
            self.assertIn("| `ss_-40_1.2` | within |", fault_table)

        with tempfile.TemporaryDirectory() as tmp:
            # A pass whose transcript is missing is run again.
            attempt(Path(tmp), "00", "pass", None)
            self.assertEqual(compare.passed(Path(tmp)), set())

    def test_budget_ignores_the_partial_output_of_a_timed_out_run(self):
        uid = run.unit("full", "tt", 27, 1.2).uid
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(record, "HERE", Path(tmp)):
            records = Path(tmp) / "records"
            for name, status, value in (("earlier", "pass", 0.5), ("later", "timeout", 0.9)):
                (records / name).mkdir(parents=True)
                (records / name / "stdout.json.gz").write_bytes(gzip.compress(
                    json.dumps({uid: f"m_4a_flt = {value}\n"}).encode()))
                (records / name / "full-report.json.gz").write_bytes(gzip.compress(
                    json.dumps({"units": [{"id": uid, "status": status}]}).encode()))
                verified = [uid] if status == "pass" else []
                (records / f"{name}.md").write_text(record.verified_unit_line(verified))
            latest = budget.latest(("earlier", "later"))
            self.assertEqual(latest[uid], ("earlier", {"m_4a_flt": 0.5}))
            self.assertEqual(budget.latest(("later",)), {})

    def test_candidate_baseline_borrowing_reads_the_archived_split_wide_runs(self):
        results, streams = {}, {}
        self.assertEqual(compare.from_candidates(results, streams, "2026-12-28-filter-candidates"), 5)
        self.assertEqual({compare.split(name)[0] for name in results}, {"split-wide"})

    def test_candidate_campaign_borrowing_uses_the_archived_deck(self):
        results, streams = {}, {}
        self.assertEqual(compare.from_campaign(results, streams, "2026-12-28-split-capacitor-filter"), 1)
        self.assertEqual(set(results), {"split-wide_res_wcs_27_120"})
        with self.assertRaisesRegex(SystemExit, "no passing full decks matching"):
            compare.from_campaign({}, {}, "2026-12-28-comparator-second-stage")

    def test_candidate_campaign_borrowing_matches_current_deck_and_its_transcript(self):
        unit = run.unit("full", "ss", -40, 1.2)
        cand = "two-pole"
        candidate = (compare.CANDIDATES / f"{cand}.spice").read_text()
        deck = run.deck(unit, netlist=candidate)
        marker = next(line[5:] for line in deck.splitlines() if line.startswith("echo reset_path_complete "))
        historical = run.deck(unit, netlist=candidate, floor=run.FaultFloor.FIXED_OFFSET)
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(compare, "HERE", Path(tmp)):
            bundle = Path(tmp) / "records" / "corrected"
            bundle.mkdir(parents=True)
            stream = f"m_vfall = 0.8992659631341\n{marker}\n"
            deck_sha = hashlib.sha256(deck.encode()).hexdigest()
            stdout_sha = hashlib.sha256(stream.encode()).hexdigest()
            cases = ((deck_sha, stdout_sha, stream, True),
                     (hashlib.sha256(historical.encode()).hexdigest(), stdout_sha, stream, False),
                     (deck_sha, "bad digest", stream, False),
                     (deck_sha, None, stream.replace(marker, ""), False))
            for reported_deck, reported_stdout, transcript, valid in cases:
                with self.subTest(deck=reported_deck, stdout=reported_stdout, valid=valid):
                    report = {"units": [{"id": unit.uid, "status": "pass", "deck_sha256": reported_deck,
                                         "stdout_sha256": reported_stdout}]}
                    (bundle / "full-report.json.gz").write_bytes(gzip.compress(json.dumps(report).encode()))
                    (bundle / "stdout.json.gz").write_bytes(gzip.compress(json.dumps({unit.uid: transcript}).encode()))
                    if valid:
                        results = {}
                        self.assertEqual(compare.from_campaign(results, {}, "corrected", cand), 1)
                        self.assertEqual(results, {compare.uid(cand, unit.corner, unit.temp, unit.vdd):
                                                  {"m_vfall": 0.8992659631341}})
                    else:
                        with self.assertRaisesRegex(SystemExit, "no passing full decks matching"):
                            compare.from_campaign({}, {}, "corrected", cand)

    def test_candidate_campaign_borrowing_verifies_the_fixed_offset_rerun(self):
        earlier = (compare.CANDIDATES / "export_975cc744.spice").read_bytes()
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(compare, "CANDIDATES", Path(tmp)):
            (Path(tmp) / "export.spice").write_bytes(earlier)
            results = {}
            self.assertEqual(compare.from_campaign(results, {}, "2026-12-28-fault-floor", "export"), 1)
        name = compare.uid("export", "bcs", -40, 1.08)
        self.assertIs(record.fault_score(results[name], 1.08, "4bod"), True)

    def test_campaign_coverage_replays_the_historical_counts_and_coarse_verdicts(self):
        records = SIM / "reset-path" / "records"
        prior = ("2026-12-26-fine-return-tt", "2026-12-26-fine-return-bcs-wcs",
                 "2026-12-26-fine-return-ff-fs-tt", "2026-12-26-return-hbt-bcs-wcs")
        cases = (("sf-res-bcs-wcs", 45, 22, ("ff", "fs", "bcs"), 48),
                 ("tt-ss-ff", 59, 14, ("fs", "bcs"), 36),
                 ("hbt-wcs", 67, 8, ("fs", "bcs"), 28),
                 ("fs-res-bcs", 75, 8, ("bcs",), 22))
        for suffix, total, here, missed_corners, unscored in cases:
            record_id = f"2026-12-27-return-{suffix}"
            with self.subTest(record_id=record_id):
                output = subprocess.check_output([
                    sys.executable, str(SIM / "reset-path" / "differences.py"),
                    record_id, "--prior-coverage", *prior,
                ], text=True)
                summary = output.splitlines()[2]
                self.assertIn(f"measured in {total} of the 99 `full` units: {here} in this record and "
                              f"{total - here} in earlier records.", summary)
                self.assertIn(f"The other {99 - total} still need the 10 ns return.", summary)
                misses = [f"`full_{corner}_125_{supply}`"
                          for corner in missed_corners for supply in (108, 132)]
                self.assertIn(f"Their archived row 4d results are {len(misses)} outside, {unscored} unscored.",
                              summary)
                self.assertIn(f"The units already outside row 4d are {', '.join(misses)}.", summary)
                self.assertIn("`nocap` 1 of 33, `nohys` 0 of 33", summary)
                committed = (records / f"{record_id}.md").read_text()
                self.assertEqual(committed.split("## Campaign coverage\n\n", 1)[1].splitlines()[0],
                                 summary)
            prior += (record_id,)

    def test_final_return_record_states_the_units_still_unmeasured(self):
        records = SIM / "reset-path" / "records"
        md = (records / "2026-12-27-return-fs-res-bcs.md").read_text()
        # The records that existed when this one was written; later ones measure more.
        written = sorted(records.glob("2026-12-26-*/stdout.json.gz")) + [
            records / f"2026-12-27-return-{name}" / "stdout.json.gz"
            for name in ("sf-res-bcs-wcs", "tt-ss-ff", "hbt-wcs", "fs-res-bcs")]
        measured = {uid for path in written for uid, v in differences.load(path.parent.name).items()
                    if differences.traces_return(v)}
        left = {u.uid: u for u in run.units() if u.variant == "full" and u.uid not in measured}
        refused = [uid for line in md.splitlines() if "submission (" in line
                   for uid in re.findall(r"`(full_\w+)`", line)]
        self.assertEqual(sorted(refused), sorted(left))
        # The prose gives a count per corner; each must be the grid's.
        prose = md.partition("are still unmeasured on these decks: ")[2].partition(" Over the return")[0]
        stated = {corner: int(n) for corner, n in re.findall(r"`(\w+)` \((\d+) units?\)", prose)}
        actual = collections.Counter(re.fullmatch(r"full_(\w+?)_m?\d+_\d+", uid).group(1) for uid in left)
        self.assertEqual(stated, dict(actual))

    def test_differences_list_a_retry_rung_only_the_earlier_deck_took(self):
        self.assertEqual(differences.appeared({"recoveries_1": 1.0}, {}),
                         [f"no longer {differences.gloss('recoveries_1')}"])
        self.assertEqual(differences.appeared({}, {"recoveries_1": 1.0}), [])

    def test_record_lists_the_units_of_a_refused_slice(self):
        out = Path(tempfile.mkdtemp())
        refused = out / "full" / "90"
        refused.mkdir(parents=True)
        (refused / "request.json").write_text(json.dumps(
            {"decks": [{"id": "full_tt_27_108"}, {"id": "full_tt_27_132"}]}))
        (refused / "stderr.log").write_text('[batch_no_capacity] batch backend failed: '
                                            'shared vCPU budget exhausted after 8 launch attempts\n')
        md = record.markdown({}, {}, {"full": "batch"}, "t", record.fleet_refusals(out))
        self.assertIn("- `full/90` submission (2 units: `full_tt_27_108`, `full_tt_27_132`): "
                      "batch_no_capacity (8 launch attempts). Diagnostic in `t/full-90-stderr.log.gz`.", md)

    def test_return_table_agrees_with_the_release_delay_table_of_each_record(self):
        units = {u.uid: u for u in run.units()}
        for path in sorted((SIM / "reset-path" / "records").glob("*/stdout.json.gz")):
            record_id = path.parent.name
            now = differences.load(record_id)
            if not any(differences.traces_return(v) for v in now.values()):
                continue
            with self.subTest(record=record_id):
                md = (SIM / "reset-path" / "records" / f"{record_id}.md").read_text()
                delays = md.split("## Release delay intervals\n", 1)[1].split("\n## ", 1)[0]
                rows = [line.strip("|").split("|") for line in delays.splitlines()
                        if "| 12 V/s recovery from 0.4 V |" in line]
                # Every unit that ran the return has a row; a return whose bracket
                # search lost a trial (2026-12-28, wcs at -40 C) is listed unscored.
                self.assertEqual(len(rows), sum("m_rel4_start" in v for v in now.values()))
                for cells in rows:
                    cells = [cell.strip() for cell in cells]
                    # The record's table also carries the independent 1.06 V deadline
                    # column, and words its verdicts yes / no / n/a.
                    cells[7] = {"yes": "within", "no": "outside"}.get(cells[7], "unscored")
                    self.assertEqual(differences.return_cells(units[cells[0]], now[cells[0]])[1:],
                                     cells[2:6] + [cells[7]])

    def test_every_traced_return_has_a_ten_nanosecond_step_and_a_bracket(self):
        records = SIM / "reset-path" / "records"
        for path in sorted(records.glob("*/stdout.json.gz")):
            for uid, stream in json.loads(gzip.decompress(path.read_bytes())).items():
                v = record.parse(stream)
                if "vrise_rel4_lo" not in v:
                    continue
                with self.subTest(record=path.parent.name, unit=uid):
                    self.assertTrue(differences.traces_return(v))
                    self.assertTrue(record.resolved(v, "m_4c_hold_step"))
                    self.assertLessEqual(v["vrise_rel4_hi"] - v["vrise_rel4_lo"],
                                         (run.BISECT_HI_V - run.BISECT_LO_V) / 2 ** run.REL4_BISECT_ITERS + 1e-9)

    def test_an_aborted_analysis_is_retried_on_the_ladder_and_counted(self):
        u = run.unit("full", "tt", 27, 1.2)
        lines = run.deck(u).splitlines()
        self.assertEqual(lines[-8:-4], [f"let recoveries_{i} = const.rec{i}" for i in range(4)])
        self.assertEqual(lines[-4], "print recoveries_0 recoveries_1 recoveries_2 recoveries_3")
        # Every transient analysis site (four bisection loops, five single transients) is
        # prepared by dropping earlier plots, followed by one retry per rung gated on the one
        # before not reaching its stop time, and ends by restoring the default tolerance.
        def prepare_of(i):
            k = i - 1
            while lines[k].strip() in ("let const.reached = 0", "setplot const", "destroy all"):
                k -= 1
            return [ln.strip() for ln in lines[k + 1:i]], lines[k].strip()

        sites = [i for i, ln in enumerate(lines) if ln.strip().startswith("tran ")
                 and not prepare_of(i)[1].startswith("option ")]
        self.assertEqual(len(sites), 9)
        for i in sites:
            tran, check = lines[i].strip(), lines[i + 1].strip()
            indent = lines[i][:len(lines[i]) - len(lines[i].lstrip())]
            prepare, before = prepare_of(i)
            if "$&stop" in tran:
                self.assertEqual(before, "let pin = -1e9")
                self.assertEqual(prepare, run.SEARCH)
            else:
                self.assertEqual(prepare, run.FRESH)
            self.assertIn("let const.reached = time[length(time)-1] ge", check)
            expected = []
            for n, option in enumerate(run.RECOVERY):
                expected += [f"{indent}if const.reached eq 0", f"{indent}  option {option}",
                             *[f"{indent}  {ln}" for ln in prepare],
                             f"{indent}  {tran}", f"{indent}  {check}", f"{indent}  if const.reached",
                             f"{indent}    let const.rec{n} = const.rec{n} + 1", f"{indent}  end", f"{indent}end"]
            end = i + 2 + len(expected)
            self.assertEqual(lines[i + 2:end], expected)
            self.assertEqual(lines[end], f"{indent}option reltol=1e-3 method=trap")
        self.assertEqual(sum("$&stop" in lines[i] for i in sites), 4)
        self.assertEqual(lines.count("let const.rec0 = 0"), 1)

    def test_control_interpretation_follows_measurements(self):
        u = run.unit("nocap", "tt", 27, 1.2)
        values = {"m_4a_start": .6, "m_4a_cmp": .01, "m_4a_min": .01, "m_4a_margin": -.29}
        self.assertIs(record.immunity_score(values), False)
        rows = record.markdown({u: values}, {}, {}, "test")
        self.assertIn("| nocap_tt_27_120 | 0.01000 | 0.01000 | -0.290 | no |", rows)
        self.assertNotIn("does not assert", rows)

    @unittest.skipUnless(shutil.which("ngspice"), "requires ngspice for the control-language regression")
    def test_ngspice_deck_with_known_thresholds_and_stuck_controls(self):
        u = run.unit("full", "tt", 27, 1.2)
        # These cases exercise trips, short faults and holds. Shorten only the
        # last return here. The dedicated slow-return regression runs at 12 V/s.
        dips_wave = run.dips_wave

        def fast_return(vc):
            with mock.patch.object(run, "QS_RATE", run.RATE_100US):
                return dips_wave(vc)

        patch_wave = mock.patch.object(run, "dips_wave", fast_return)
        patch_wave.start()
        self.addCleanup(patch_wave.stop)
        core = """
.subckt por_reset vdd vss vref rst_n
Sdecision vdd cmp vdd vss hys
.model hys sw(ron=0.001 roff=1e12 vt=0.945 vh=0.045)
Rcmp cmp vss 1
Rfilter cmp flt 2k
Cfilter flt vss 1n
Bpin rst_n vss V = v(flt) > v(vdd)/2 ? v(vdd) : 0
Rtail tail vss 100k
Rsense vsense vdd 100k
.ends
"""
        pin = "v(flt) > v(vdd)/2 ? v(vdd) : 0"
        fault_slot = "time > 4.10m && time < 4.106m ? v(vdd) :"
        injected = (fault_slot + "\n"
                    "+ (time > 8.12m && time < 8.14m ? 0.35 :\n"
                    "+ (time > 2.105m && time < 2.108m ? 0.40 :\n"
                    "+ (time > 40u && time < 42u && v(vdd) < 0.41 ? 0.30 :\n"
                    f"+ ({pin}))))")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bench.spice"

            def simulate(circuit, unit=u):
                before, rest = run.deck(unit).split(".subckt por_reset", 1)
                _, after = rest.split(".ends", 1)
                before = "\n".join(l for l in before.splitlines() if not l.startswith(".lib "))
                after = "\n".join(l for l in after.splitlines() if not l.startswith("pre_osdi "))
                # An independent rail probe distinguishes a flat third slot
                # from a fault that ran but whose results were suppressed.
                third = run.dips_wave(unit.vdd).marks["rise3"][0]
                after = after.replace("let m_4b60_t = -1",
                                      f"meas tran test_third_vdd FIND v(vdd) AT={third:.12g}\nlet m_4b60_t = -1")
                after = after.replace(".endc", "quit\n.endc")
                path.write_text(before + "\n" + circuit + after + "\n")
                result = subprocess.run(["ngspice", "-b", str(path)], cwd=tmp,
                                        capture_output=True, text=True, timeout=90, check=True)
                self.assertIn("reset_path_complete", result.stdout, result.stderr)
                return record.parse(result.stdout)

            v = simulate(core.replace(pin, injected))
            self.assertLess(v["vrise_lo"], .990)
            self.assertGreaterEqual(v["vrise_hi"], .990)
            self.assertAlmostEqual(v["m_vfall"], .900, delta=.001)
            self.assertAlmostEqual(v["vrise"] - v["m_vfall"], .090, delta=.003)
            self.assertAlmostEqual(v["m_4bod_vdd"], v["m_vfall"] - .050, delta=2e-6)
            self.assertAlmostEqual(v["test_third_vdd"], v["m_4bod_vdd"])
            self.assertIsNotNone(record.entry_time(v, u.vdd, "4bod"))
            self.assertLess(v["m_4a_margin"], -.19)  # violation only after recovery
            self.assertGreater(v["m_4a_min"], .39)
            self.assertIs(record.immunity_score(v), False)
            self.assertAlmostEqual(v["m_cold1_max"], .30, places=3)
            self.assertAlmostEqual(v["m_cold2_max"], .30, places=3)
            self.assertGreaterEqual(v["m_4c_max"], .35)
            self.assertLess(v["m_rel4_start"], .20)
            self.assertIs(record.step_score(v), False)
            self.assertNotIn("m_4b60_t", v)
            self.assertIs(record.fault_score(v, u.vdd, "4b60"), False)
            self.assertIn("m_rel3_high", v)
            self.assertIn("m_rel3_t", v)
            self.assertAlmostEqual(v["m_npu"], 1.2)
            self.assertLess(v["m_npu_low"], .2)
            self.assertAlmostEqual(v["m_npu_recovered"], 1.2)
            self.assertIs(record.npu_score(v, u.vdd), True)
            for key in ("m_cold1_hold_step", "m_cold2_hold_step", "m_4c_hold_step"):
                self.assertTrue(record.resolved(v, key), (key, v.get(key)))
            # The 12 V/s return is traced at the section 3 step and bracketed
            # on its own rail history: the same 0.99 V trip as the cold ramp,
            # narrowed to the sixteen halvings.
            self.assertTrue(record.resolved(v, "m_rel4_step"), v.get("m_rel4_step"))
            self.assertLess(v["vrise_rel4_lo"], .990)
            self.assertGreaterEqual(v["vrise_rel4_hi"], .990)
            self.assertLess(v["vrise_rel4_hi"] - v["vrise_rel4_lo"],
                            1.5 * (run.BISECT_HI_V - run.BISECT_LO_V) / 2 ** run.REL4_BISECT_ITERS)

            self.assertIs(record.sweep_score(v), True)
            # A comparator that releases again between 0.894 and 0.710 V
            # on the descending ramp cannot supply a paired trip or a fault.
            sweep = run.trips_wave(u.vdd)
            a, b = sweep.marks["sweep"]
            chatter = core.replace("Sdecision vdd cmp", "Sdecision vdd raw").replace(
                "Rcmp cmp vss 1", "Rcmp raw vss 1\nBcmp cmp vss V = "
                f"time > {a} && v(vdd) < 0.894 && v(vdd) > 0.710 ? v(vdd) : v(raw)")
            control = run.unit("nohys", "tt", 27, 1.2)
            for unit, model in ((u, chatter), (control, chatter.replace("vt=0.945 vh=0.045", "vt=0.990 vh=0"))):
                noisy = simulate(model, unit)
                self.assertEqual((noisy["m_cmp_edges"], noisy["m_pin_edges"]), (4, 4))
                self.assertIs(record.sweep_score(noisy), False)
                for key in ("m_vfall", "m_4bod_vdd"):
                    self.assertNotIn(key, noisy)
                self.assertIsNone(record.hysteresis_interval(noisy))
                if unit == u:
                    self.assertAlmostEqual(noisy["test_third_vdd"], unit.vdd)
                else:
                    row = next(l for l in record.measurement_tables({unit: noisy})
                               if l.startswith(f"| {unit.uid} "))
                    self.assertEqual(row.split("|")[6].strip(), "n/a")

            # Only the loaded pin chatters, and only in the final bottom hold.
            noisy_pin = simulate(core.replace(pin, f"time > {b + .0003} && time < {b + .0006} "
                                                  f"? v(vdd) : ({pin})"))
            self.assertEqual((noisy_pin["m_cmp_edges"], noisy_pin["m_pin_edges"]), (2, 4))
            self.assertIs(record.sweep_score(noisy_pin), False)
            self.assertNotIn("m_vfall", noisy_pin)
            self.assertNotIn("m_4bod_vdd", noisy_pin)
            self.assertAlmostEqual(noisy_pin["test_third_vdd"], u.vdd)

            # A 0.5 µs release 60 µs into the 0.4 V step hold, long after the deadline.
            hold = run.dips_wave(u.vdd).marks["fall4"][1]
            late = simulate(core.replace("Rfilter cmp flt 2k", "Rfilter cmp flt 350").replace(
                pin, f"time > {hold + 60.3e-6:.12g} && time < {hold + 60.8e-6:.12g} "
                     f"? v(vdd) : ({pin})"))
            self.assertGreater(late["m_4c_max"], .39)
            self.assertGreater(late["m_4c_relapse"], hold + 60e-6)
            self.assertIs(record.step_score(late), False)

            # On the 0.4 V step: assert, return high, reassert before the deadline.
            fall4 = run.dips_wave(u.vdd).marks["fall4"][1]
            relapsed = simulate(core.replace(pin, injected.replace(
                fault_slot,
                f"time > {fall4 + 5e-6:.12g} && time < {fall4 + 6e-6:.12g} ? v(vdd) :\n"
                f"+ {fault_slot}")))
            self.assertAlmostEqual(relapsed["m_4c_relapse"], fall4 + 5e-6, delta=2 * run.FINE_S)
            self.assertIs(record.step_score(relapsed), False)

            # The first midpoint hold (0.95 V) has a singular matrix, between
            # successful endpoints: a trial with no data must neither move a
            # bound nor publish a bracket.
            aborted = simulate(core + "Babort singular 0 V = "
                               "abs(v(h) - 0.95) < 1e-6 ? v(singular) : 0\n")
            self.assertIn("vrise_lo_pin", aborted)
            self.assertIn("vrise_hi_pin", aborted)
            for key in ("vrise", "vrise_lo", "vrise_hi"):
                self.assertNotIn(key, aborted)
            self.assertIsNone(record.rising_score(aborted))

            entry = record.entry_time(v, u.vdd, "4b60")
            deadline = entry + run.DEADLINE_S
            recover = run.dips_wave(u.vdd).marks["rise2"][0]
            # Assert on time, go high across the deadline, then reassert
            # before recovery. The recovery-start sample alone is valid low.
            chattering = injected.replace(
                fault_slot,
                f"time > {entry:.12g} && time < {recover + .2e-6:.12g} ? "
                f"(time < {entry + .4e-6:.12g} || "
                f"(time > {deadline - .4e-6:.12g} && time < {deadline + .02e-6:.12g}) "
                "? v(vdd) : 0) :")
            bounced = simulate(core.replace(pin, chattering))
            self.assertLess(bounced["m_4b60_t"], deadline)
            self.assertGreater(bounced["m_4b60_relapse"], bounced["m_4b60_t"])
            self.assertLess(bounced["m_rel2_start"], .20)
            self.assertIs(record.fault_score(bounced, u.vdd, "4b60"), False)
            self.assertIs(record.release_score(bounced, u.vdd, "rel2"), False)

            # A fall through valid low that is still above it at the last sample
            # before the crossing is one assertion, not a relapse.
            falling = simulate(core.replace(pin, injected.replace(
                fault_slot, f"time > {entry:.12g} && time < {recover + .2e-6:.12g} ? "
                            f"v(vdd) * exp(-(time - {entry:.12g}) / 1.3e-6) :\n+ {fault_slot}")))
            self.assertIn("m_4b60_t", falling)
            self.assertNotIn("m_4b60_relapse", falling)
            self.assertIs(record.fault_latch_score(falling, "4b60"), True)

            # A slow-settling offset raises the effective threshold on the
            # 10 µs startup. The 12 V/s bracket would accept this early release.
            rate_sensitive = core.replace(
                "Sdecision vdd cmp vdd vss hys\n.model hys sw(ron=0.001 roff=1e12 vt=0.945 vh=0.045)",
                "Boffset offset vss V = v(vdd) - (time < 5m ? 1.038 : 0.978)\n"
                "Sdecision vdd cmp offset vss hys\n.model hys sw(ron=0.001 roff=1e12 vt=-0.045 vh=0.045)")
            rate_sensitive = rate_sensitive.replace("Rfilter cmp flt 2k", "Rfilter cmp flt 1k")
            fast = simulate(rate_sensitive)
            self.assertLessEqual(fast["vrise_lo"], .978)
            self.assertGreaterEqual(fast["vrise_hi"], .978)
            self.assertLessEqual(fast["vrise_cold2_lo"], 1.038)
            self.assertGreaterEqual(fast["vrise_cold2_hi"], 1.038)
            # The return crosses at 56 ms, after the offset has stepped down.
            self.assertLessEqual(fast["vrise_rel4_lo"], .978)
            self.assertGreaterEqual(fast["vrise_rel4_hi"], .978)
            borrowed = dict(fast, vrise_cold2_lo=fast["vrise_lo"], vrise_cold2_hi=fast["vrise_hi"])
            self.assertIs(record.release_score(borrowed, u.vdd, "cold2"), True)
            self.assertIs(record.release_score(fast, u.vdd, "cold2"), False)

            for drive in ("v(vdd)", "0"):
                stuck = simulate(core.replace("Sdecision vdd cmp vdd vss hys",
                                              "Bdecision cmp vss V = " + drive))
                for key in ("vrise", "vrise_lo", "vrise_hi", "vrise_rel4", "m_vfall", "m_4bod_vdd", "m_rel3_t"):
                    self.assertNotIn(key, stuck, (drive, key))
                self.assertIs(record.rising_score(stuck), False)
                if drive == "0":
                    self.assertEqual(stuck["vrise_lo_pin"], 0)
                    self.assertEqual(stuck["vrise_hi_pin"], 0)


    @unittest.skipUnless(shutil.which("ngspice"), "requires ngspice for the control-language regression")
    def test_fault_bottom_stays_at_or_below_the_overdrive_level(self):
        # ngspice 47 gives the script a `meas` result at seven significant
        # digits. Trips whose level sits within that of the next microvolt
        # (the six unscored units of 2026-12-28) floored above it.
        vc = 1.2
        sweep = run.trips_wave(vc)
        start, stop = sweep.marks["sweep"]
        window = f"FROM={start:.12g} TO={stop:.12g}"
        hold_end = run.dips_wave(vc).marks["rise3"][0]
        trips = [0.4499999, 0.450000000, 0.450000001, 0.770000049, 1.100000049,
                 0.8992659631341, 0.9021769992423, 0.9009259773925, 0.9010779856675, 0.9257799726786,
                 0.9066409539531, 0.9066419773273, 0.9273950106692, 0.9007809187105,
                 0.9, 0.900001, 0.899999, 0.9274,
                 0.9 + 0.05 + 0.85e-6 - 0.5e-9, 0.9 + 0.05 + 0.85e-6 + 0.5e-9]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "floor.spice"
            for trip in trips:
                with self.subTest(trip=trip):
                    path.write_text("\n".join([
                        "* fault bottom of one falling trip", *run.sources(vc), *run.dip_clock(vc, with_return=False),
                        f"Brst rst_n 0 V = v(vdd) > {trip:.13g} ? v(vdd) : 0",
                        "Xdut probe", ".subckt probe", "Rcmp cmp 0 1", "Rflt flt 0 1", ".ends",
                        ".control", "set numdgt=12", "set measureprec=12", "let fault_bottom = -1",
                        *run.transient("10u", sweep.t),
                        f"let cmp_margin = v(vdd) - {trip:.13g}",
                        f"meas tran m_vfall FIND v(vdd) WHEN cmp_margin=0 FALL=1 {window}",
                        *run.fault_bottom_lines(window, run.FaultFloor.CURRENT),
                        "let level = const.fault_bottom", "print level",
                        *run.dips_script(vc, True, with_return=False),
                        f"meas tran bottom FIND v(vdd) AT={hold_end - 1e-9:.12g}",
                        "quit", ".endc", ".end", ""]))
                    result = subprocess.run(["ngspice", "-b", str(path)], cwd=tmp, capture_output=True,
                                            text=True, timeout=120, check=True)
                    v = record.parse(result.stdout)
                    target = trip - run.OVERDRIVE_V
                    self.assertAlmostEqual(v["m_vfall"], trip, delta=1e-11)
                    self.assertAlmostEqual(v["level"], target, delta=1e-12)
                    if target < run.VALID_V:
                        self.assertEqual(v["bottom"], vc)
                        self.assertIsNone(record.entry_time(v, vc, "4bod"))
                    else:
                        self.assertEqual(v["bottom"], v["m_4bod_vdd"])
                        self.assertGreaterEqual(v["bottom"], run.VALID_V)
                        self.assertLessEqual(v["bottom"], target)
                        self.assertGreaterEqual(v["bottom"], target - run.FAULT_QUANTUM_V
                                                - 2 * run.FAULT_FLOOR_GUARD_V)
                        self.assertIsNotNone(record.entry_time(v, vc, "4bod"))

    @unittest.skipUnless(shutil.which("ngspice"), "requires ngspice for the slow-return regression")
    def test_slow_return_resolves_false_release_and_independent_deadline(self):
        vc = 1.2
        wave = run.dips_wave(vc)
        start, _ = wave.marks["rise4"]
        # Both pins see the same production time grid. Neither behavioural
        # source supplies breakpoints at its transitions.
        lines = ["* Loaded-pin regressions on the 12 V/s return",
                 run.pwl("vdd", wave.points), "Vd d 0 1", *run.dip_clock(vc),
                 f"Bpulse rst_n 0 V = ((time > {start+61e-6:.12g} && time < {start+61.5e-6:.12g}) "
                 "|| v(vdd) > .99) ? v(vdd) : 0",
                 "Blate late 0 V = v(vdd) > 1.15 ? v(vdd) : 0",
                 ".save v(vdd) v(rst_n) v(late)", ".control", "set numdgt=12", "set measureprec=12",
                 *run.transient("2u", wave.t),
                 "let points = length(time)", "print points",
                 *run.max_step("m_4c_hold_step", *run.dip_windows(vc)["4c_hold"]),
                 *run.max_step("m_rel4_step", *run.dip_windows(vc)["rel4"]),
                 "let pin_margin = v(rst_n) - v(vdd)/2", *run.release_measures("rel4", start, wave.t),
                 "let pin_margin = v(late) - v(vdd)/2"]
        lines += [line.replace("v(rst_n)", "v(late)") for line in run.release_measures("late", start, wave.t)]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "slow.spice"
            path.write_text("\n".join(lines + ["quit", ".endc", ".end", ""]))
            result = subprocess.run(["ngspice", "-b", str(path)], cwd=tmp, capture_output=True,
                                    text=True, timeout=1500, check=True)
        v = dict(record.parse(result.stdout), m_4c_vdd=.4)
        self.assertTrue(record.resolved(v, "m_4c_hold_step"), v.get("m_4c_hold_step"))
        self.assertTrue(record.resolved(v, "m_rel4_step"), v.get("m_rel4_step"))
        # Section 3's fine step holds along the whole return: better than one
        # point per FINE_S from the start of the return to 100 ns after it ends.
        window = run.dip_windows(vc)["rel4"]
        self.assertGreaterEqual(v["points"], (window[1] - window[0]) / run.FINE_S)
        self.assertAlmostEqual(v["m_rel4_high"] - start, 61e-6, delta=2 * run.FINE_S)
        self.assertAlmostEqual(v["m_rel4_again"] - start, 61.5e-6, delta=2 * run.FINE_S)
        self.assertIs(record.release_score(v, vc, "rel4"), False)
        late = {k.replace("m_late_", "m_rel4_"): val for k, val in v.items() if k.startswith("m_late_")}
        late.update(m_rel4_step=v["m_rel4_step"], m_4c_vdd=v["m_4c_vdd"])
        self.assertAlmostEqual(late["m_rel4_high"] - start - (1.06-.4)/12, .0075, delta=2 * run.FINE_S)
        self.assertNotIn("m_rel4_again", late)
        self.assertIs(record.release_score(late, vc, "rel4"), False)

    def test_submit_uses_the_batch_backend_with_a_capacity_wait(self):
        calls = []
        with tempfile.TemporaryDirectory() as tmp:
            fake = mock.Mock(returncode=0)
            fake.wait.return_value = 0
            with mock.patch.object(subprocess, "Popen", side_effect=lambda *a, **k: calls.append(a[0]) or fake):
                self.assertEqual(run.submit(Path(tmp), "^full_tt_27_", "batch"), 0)
            request = json.loads((Path(tmp) / "full" / "request.json").read_text())
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][1:3], ["sim", str(Path(tmp) / "full" / "request.json")])
        self.assertEqual(calls[0][calls[0].index("--backend") + 1], "batch")
        self.assertEqual(calls[0][calls[0].index("--wait-for-capacity") + 1], "600")
        self.assertEqual(request["options"], {"max_workers": run.WORKERS})
        self.assertEqual(request["decks"], [{"id": uid, "deck": f"decks/{uid}.spice",
                                             "timeout_s": 3300}
                                            for uid in ("full_tt_27_108", "full_tt_27_120", "full_tt_27_132")])

    def test_submit_caps_default_and_requested_slices_at_whole_worker_waves(self):
        controls = [u for u in run.units() if u.variant == "nocap"]
        # One wave fits at 3420 s. Even an oversized request is capped at eight workers.
        for count, ceiling, flags, sizes in (
            (33, 3600, [], [6, 7, 6, 7, 7]),
            (33, 7200, [], [6, 7, 6, 7, 7]),
            (8, 3420, [], [8]),
            (9, 3420, ["--units-per-job", "99"], [4, 5]),
        ):
            with self.subTest(count=count, ceiling=ceiling, flags=flags), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)
                with mock.patch.dict(os.environ, {"KLT_BATCH_MAX_JOB_SECONDS": str(ceiling)}), \
                        mock.patch.object(run, "units", return_value=controls[:count]), \
                        mock.patch.object(subprocess, "Popen") as launch:
                    launch.return_value.wait.return_value = 0
                    self.assertEqual(run.main(["submit", tmp, *flags]), 0)
                    if not flags:
                        with self.assertRaisesRegex(SystemExit, "already exists"):
                            run.submit(out, "^nocap_")
                jobs = run.job_dirs(out, "nocap")
                self.assertEqual([Path(call.args[0][2]).parent for call in launch.call_args_list], jobs)
                requests = [json.loads((d / "request.json").read_text()) for d in jobs]
                self.assertEqual([len(request["decks"]) for request in requests], sizes)
                submitted = [deck["id"] for request in requests for deck in request["decks"]]
                self.assertEqual(submitted, [u.uid for u in controls[:count]])
                for request in requests:
                    workers = request["options"]["max_workers"]
                    decks = request["decks"]
                    waves = (len(decks) + workers - 1) // workers
                    bound = run.JOB_OVERHEAD_S + waves * max(deck["timeout_s"] for deck in decks)
                    self.assertLessEqual(bound, min(ceiling, run.FLEET_JOB_CEILING_S))

    def test_batch_unit_limit_adds_workers_only_for_a_complete_second_wave(self):
        two_waves = run.JOB_OVERHEAD_S + 2 * run.UNIT_TIMEOUT_S
        with mock.patch.object(run, "FLEET_JOB_CEILING_S", two_waves):
            for ceiling, waves in ((two_waves - 1, 1), (two_waves, 2)):
                with mock.patch.dict(os.environ, KLT_BATCH_MAX_JOB_SECONDS=str(ceiling)):
                    self.assertEqual(run.batch_unit_limit(), waves * run.WORKERS, ceiling)

    def test_batch_refuses_if_one_wave_cannot_fit_and_local_still_runs(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"KLT_BATCH_MAX_JOB_SECONDS": "3419"}):
            out = Path(tmp) / "campaign"
            with mock.patch.object(subprocess, "Popen") as launch:
                with self.assertRaisesRegex(SystemExit, "3300 s deck plus 120 s startup exceeds the 3419 s"):
                    run.submit(out, "^full_tt_27_")
                launch.assert_not_called()
                self.assertFalse(out.exists())
                launch.return_value.wait.return_value = 0
                self.assertEqual(run.submit(out, "^full_tt_27_", "local"), 0)
                self.assertIn("local-parallel", launch.call_args.args[0])
                self.assertTrue((out / "full" / "request.json").is_file())

    def test_default_submit_releases_fresh_groups_when_a_later_group_exists(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(subprocess, "Popen") as launch:
            out = Path(tmp)
            existing = out / "nohys"
            existing.mkdir()
            report = existing / "report.json"
            report.write_text("{}")
            with self.assertRaisesRegex(SystemExit, "already exists"):
                run.main(["submit", tmp])
            self.assertEqual(list(out.iterdir()), [existing])
            self.assertEqual(report.read_text(), "{}")
            launch.assert_not_called()

    def test_submit_rejects_missing_option_values_and_empty_selection(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "campaign"
            for args, diagnostic in (
                (["--units-per-job"], "expected one argument"),
                (["--in-flight"], "expected one argument"),
                (["--in-flight", "0"], "positive integers"),
                (["^unknown_"], "No reset-path units match"),
            ):
                with self.subTest(args=args):
                    result = subprocess.run([sys.executable, run.__file__, "submit", str(out), *args],
                                            text=True, capture_output=True, timeout=10, env={**os.environ, "PATH": ""})
                    self.assertEqual(result.returncode, 2)
                    self.assertIn(diagnostic, result.stderr)
                    self.assertFalse(out.exists())

    def test_submit_slices_a_group_and_keeps_a_cap_on_jobs_in_flight(self):
        events = []

        class Job:
            def __init__(self, name):
                self.name, self.polls = name, 0

            def poll(self):
                self.polls += 1
                if self.polls > 1:
                    events.append(("exit", self.name))
                    return 0
                return None

        calls = []

        def popen(cmd, **kwargs):
            name = Path(cmd[2]).parent.name
            calls.append(cmd)
            events.append(("start", name))
            return Job(name)

        wanted = [u.uid for u in run.units() if u.uid.startswith("full_tt_")]
        self.assertEqual(len(wanted), 9)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            with mock.patch.object(subprocess, "Popen", side_effect=popen), \
                    mock.patch.object(time, "sleep", side_effect=lambda s: events.append("poll")):
                self.assertEqual(run.submit(out, "^full_tt_", "batch", units_per_job=3, in_flight=2), 0)
            # Two jobs run at a time: nothing starts before one of them has exited.
            steps = [e for e in events if e != "poll"]
            self.assertEqual(steps, [("start", "00"), ("start", "01"), ("exit", "00"), ("exit", "01"),
                                     ("start", "02"), ("exit", "02")])
            names = [Path(cmd[2]).parent.relative_to(out).as_posix() for cmd in calls]
            self.assertEqual(names, ["full/00", "full/01", "full/02"])
            for cmd in calls:
                self.assertEqual(cmd[cmd.index("--backend") + 1], "batch")
                self.assertEqual(cmd[cmd.index("--wait-for-capacity") + 1], "600")
                self.assertEqual(cmd[cmd.index("-o") + 1], str(Path(cmd[2]).parent / "artifacts"))
                self.assertEqual(cmd[cmd.index("--report-out") + 1], str(Path(cmd[2]).parent / "report.json"))
            requests = [json.loads(Path(cmd[2]).read_text()) for cmd in calls]
            self.assertEqual([[e["id"] for e in r["decks"]] for r in requests],
                             [wanted[:3], wanted[3:6], wanted[6:]])
            self.assertTrue(all(r["options"] == {"max_workers": run.WORKERS} for r in requests))
            # An unsplit group keeps its own directory and is never reused.
            with mock.patch.object(subprocess, "Popen", side_effect=AssertionError("no launch")):
                with self.assertRaisesRegex(SystemExit, "already exists"):
                    run.submit(out, "^full_tt_27_")
            # A retry appends past even a reserved slice with no request.
            (out / "full" / "99").mkdir()
            with mock.patch.object(subprocess, "Popen", side_effect=popen), \
                    mock.patch.object(time, "sleep"):
                self.assertEqual(run.submit(out, "^full_tt_27_108$", "batch", units_per_job=3, in_flight=1), 0)
            self.assertEqual(Path(calls[-1][2]).parent.relative_to(out).as_posix(), "full/100")
            self.assertEqual([e["id"] for e in json.loads(Path(calls[-1][2]).read_text())["decks"]],
                             ["full_tt_27_108"])

if __name__ == "__main__":
    unittest.main()
