"""The committed reset-path benches stay in step with the netlist and generator."""

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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
record = _load("reset_path_record", "record.py")
if _saved is None:
    del sys.modules["run"]
else:
    sys.modules["run"] = _saved


class BenchTests(unittest.TestCase):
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
        self.assertEqual(set(full) - set(cut), {"XCF flt vss cap_cmim w=58u l=58u m=1"})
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

    def test_fine_step_only_inside_the_dip_windows(self):
        self.assertEqual(len(run.dip_windows(1.2)), 4)
        text = run.tick_source([(0.0, 1e-6)])[0]
        numbers = [float(x) for x in text[text.index("(") + 1:text.index(")")].split()]
        times = numbers[::2]
        self.assertAlmostEqual(max(b - a for a, b in zip(times, times[1:])), run.FINE_S)
        self.assertEqual(run.tick_source([(0.0, 1e-6)])[1], "Rtick tick 0 1k")
        text = run.deck(next(u for u in run.units() if u.variant == "full"))
        self.assertNotIn("Vtick", run.deck(next(u for u in run.units() if u.variant == "nohys")))
        self.assertIn("Vtick tick 0 PWL(", text)

    def test_parse_keeps_the_printed_value(self):
        text = ("m_vfall            =  8.9876e-01 at=  1.2e-01\n"
                "m_vfall = 0.8987600000\nError: measure m_4bod_t when(WHEN) : out of interval\n"
                "vb = 0.8487600000\n")
        self.assertEqual(record.parse(text), {"m_vfall": 0.89876, "vb": 0.84876})

    def test_inverters_and_switch_follow_sg13g2_pin_order(self):
        parts = {f[0]: f[1:5] for ln in run.NETLIST.read_text().splitlines()
                 if (f := ln.split()) and f[0].startswith("X")}
        for nmos, pmos, drain, gate in (
            ("XIANA", "XIAPA", "cmp_b", "oa"), ("XIANB", "XIAPB", "cmp", "cmp_b"),
            ("XIBN", "XIBP", "rst_i", "flt"), ("XON", "XOP", "rst_n", "rst_i")
        ):
            self.assertEqual(parts[nmos], [drain, gate, "vss", "vss"])
            self.assertEqual(parts[pmos], [drain, gate, "vdd", "vdd"])
        self.assertEqual(parts["XRB2"][:2], ["rb2", "vss"])
        self.assertEqual(parts["XNSW"], ["rb2", "cmp_b", "vss", "vss"])

    def test_fault_miss_is_distinct_from_ineligible_or_unknown(self):
        v = {"m_vfall": 0.90, "m_4b60_vdd": 0.60, "m_4b60_start": 0.55,
             "m_4b60_lo": 0.40}
        marks = run.dips_wave(1.2).marks
        start = record.entry_time(v, 1.2, "4b60")
        edge = run.EDGE_S / 0.8
        self.assertAlmostEqual(start, marks["fall2"][0] + (1.2 - .85) / .60 * edge)
        u = run.unit("full", "tt", 27, 1.2)
        self.assertIn("| 4b, 3 µs fault at 0.60 V | 0 | 1 | 0 | 0 |", record.summary({u: v}))
        self.assertIsNone(record.fault_score(dict(v, m_vfall=.62), 1.2, "4b60"))
        self.assertIsNone(record.fault_score(dict(v, m_4b60_start=-.2), 1.2, "4b60"))
        self.assertIs(record.fault_score(dict(v, m_4b60_lo=.01, m_4b60_t=start+2e-6),
                                         1.2, "4b60"), True)
        self.assertIsNone(record.fault_score(dict(v, m_4b60_lo=.01, m_4b60_t=start+3e-6),
                                             1.2, "4b60"))

    def test_release_uses_both_events_and_the_third_edge_and_its_bottom(self):
        u = run.unit("full", "tt", 27, 1.2)
        a, b = run.dips_wave(u.vdd).marks["rise3"]
        cross = a + (b-a) * (1.0-.85) / (1.2-.85)
        v = {"vrise_lo": .999, "vrise_hi": 1.001, "m_4bod_vdd": .85,
             "m_rel3_start": .01, "m_rel3_end": .6, "m_rel3_t": cross+2e-6,
             "m_rel3_high": cross+2.1e-6}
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
            results, streams, unfinished, backends = record.collect(out)
        self.assertEqual(results[good], {"vrise": .99, "m_vfall": .9})
        self.assertEqual(results[bad], {})
        self.assertEqual(list(unfinished), [bad.uid])
        md = record.markdown(results, streams, unfinished, backends, "t")
        self.assertIn("PARTIAL RECORD: 1 of 165 units have results", md)
        self.assertIn(f"error (engine_error): 1 unit(s): `{bad.uid}`", md)

    def test_control_interpretation_follows_measurements(self):
        u = run.unit("nocap", "tt", 27, 1.2)
        values = {"m_4a_start": .6, "m_4a_cmp": .01, "m_4a_min": .01, "m_4a_margin": -.29}
        self.assertIs(record.immunity_score(values), False)
        rows = record.markdown({u: values}, {}, {}, {}, "test")
        self.assertIn("| nocap_tt_27_120 | 0.01000 | 0.01000 | -0.290 | no |", rows)
        self.assertNotIn("does not assert", rows)

    @unittest.skipUnless(shutil.which("ngspice"), "requires ngspice for the control-language regression")
    def test_ngspice_deck_with_known_thresholds_and_stuck_controls(self):
        u = run.unit("full", "tt", 27, 1.2)
        # Replace only the PDK devices/models. Exercise the production PWL sources,
        # bisection, dip control, measurements and stdout parser together.
        before, rest = run.deck(u).split(".subckt por_reset", 1)
        _, after = rest.split(".ends", 1)
        before = "\n".join(l for l in before.splitlines() if not l.startswith(".lib "))
        after = "\n".join(l for l in after.splitlines() if not l.startswith("pre_osdi "))
        after = after.replace(".endc", "quit\n.endc")
        core = """
.subckt por_reset vdd vss vref rst_n
Sdecision vdd cmp vdd vss hys
.model hys sw(ron=0.001 roff=1e12 vt=0.945 vh=0.045)
Rcmp cmp vss 1
Rfilter cmp flt 2k
Cfilter flt vss 1n
Bpin rst_n vss V = time > 4.10m && time < 4.106m ? v(vdd) :
+ (time > 8.12m && time < 8.14m ? 0.35 :
+ (time > 2.105m && time < 2.108m ? 0.40 :
+ (time > 40u && time < 42u && v(vdd) < 0.41 ? 0.30 :
+ (v(flt) > v(vdd)/2 ? v(vdd) : 0))))
Rtail tail vss 100k
Rsense vsense vdd 100k
.ends
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bench.spice"

            def simulate(circuit):
                path.write_text(before + "\n" + circuit + after + "\n")
                result = subprocess.run(["ngspice", "-b", str(path)], cwd=tmp,
                                        capture_output=True, text=True, timeout=90, check=True)
                self.assertIn("reset_path_complete", result.stdout, result.stderr)
                return record.parse(result.stdout)

            v = simulate(core)
            self.assertLess(v["vrise_lo"], .990)
            self.assertGreaterEqual(v["vrise_hi"], .990)
            self.assertAlmostEqual(v["m_vfall"], .900, delta=.001)
            self.assertAlmostEqual(v["vrise"] - v["m_vfall"], .090, delta=.003)
            self.assertAlmostEqual(v["m_4bod_vdd"], v["m_vfall"] - .050, delta=2e-6)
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
            for drive in ("v(vdd)", "0"):
                stuck = simulate(core.replace("Sdecision vdd cmp vdd vss hys",
                                              "Bdecision cmp vss V = " + drive))
                for key in ("vrise", "vrise_lo", "vrise_hi", "m_vfall", "m_4bod_vdd", "m_rel3_t"):
                    self.assertNotIn(key, stuck, (drive, key))


    def test_submit_uses_the_batch_backend_with_a_capacity_wait(self):
        import subprocess
        from unittest import mock
        calls = []
        with tempfile.TemporaryDirectory() as tmp:
            fake = mock.Mock(returncode=0)
            fake.wait.return_value = 0
            with mock.patch.object(subprocess, "Popen", side_effect=lambda *a, **k: calls.append(a[0]) or fake):
                self.assertEqual(run.submit(Path(tmp), "^full_tt_27_", "batch"), 0)
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][1:3], ["sim", str(Path(tmp) / "full" / "request.json")])
        self.assertEqual(calls[0][calls[0].index("--backend") + 1], "batch")
        self.assertEqual(calls[0][calls[0].index("--wait-for-capacity") + 1], "600")


if __name__ == "__main__":
    unittest.main()
