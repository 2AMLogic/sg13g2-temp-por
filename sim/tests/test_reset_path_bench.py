"""The committed reset-path benches stay in step with the netlist and generator."""

import importlib.util
import json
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
                         {"XRB2 rb2 swd vss rppd w=1u l=1391.7u m=1 b=0",
                          "XNSW swd cmp vss vss sg13_lv_nmos w=20u l=0.15u ng=1 m=1",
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
        self.assertIn("let vb = m_vfall - 0.05", run.dips_script(1.2, True)[0])
        self.assertIn("let vb = 0.85", run.dips_script(1.2, False)[0])

    def test_fine_step_only_inside_the_dip_windows(self):
        _, window = run.dips_script(1.2, True)
        self.assertEqual(len(window), 8)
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

    def test_delays_are_taken_from_the_overdrive_entry(self):
        v = {"m_vfall": 0.90, "m_4b60_t": 4.1036e-3, "m_4bod_t": 6.1069e-3,
             "m_4c_t": 8.1100e-3, "m_trel": 0.0825, "m_vrise_sweep": 0.990}
        d = record.delays(v, 1.2)
        m = run.dips_wave(1.2).marks
        edge = run.EDGE_S / 0.8
        self.assertAlmostEqual(d["d4b60"], 4.1036e-3 - (m["fall2"][0] + (1.2 - 0.85) / 0.6 * edge))
        self.assertAlmostEqual(d["d4bod"], 6.1069e-3 - m["fall3"][1])
        self.assertAlmostEqual(d["d4c"], 8.1100e-3 - m["fall4"][1])
        self.assertAlmostEqual(d["drel"], 0.0825 - 0.990 / 12.0)
        none = record.delays({}, 1.2)
        self.assertTrue(all(x is None for x in none.values()))
        # a trip within 50 mV of the 0.60 V bottom never enters the overdrive
        self.assertIsNone(record.delays({"m_vfall": 0.62, "m_4b60_t": 1e-3}, 1.2)["d4b60"])

    def test_unit_whose_engine_failed_is_not_a_result(self):
        good, bad = "full_tt_27_120", "full_ss_m40_108"
        text = "vrise = 0.9900000000\nm_vfall = 0.9000000000\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for uid in (good, bad):
                (out / "full" / "artifacts" / uid).mkdir(parents=True)
                (out / "full" / "artifacts" / uid / "stdout.bin").write_text(text)
            (out / "full").mkdir(exist_ok=True)
            (out / "full" / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                {"id": good, "status": "pass"},
                {"id": bad, "status": "error",
                 "diagnostics": [{"code": "engine_error"}]}]}))
            results, streams, unfinished, backends = record.collect(out)
        self.assertEqual(results[next(u for u in run.units() if u.uid == good)],
                         {"vrise": 0.99, "m_vfall": 0.9})
        self.assertEqual(results[next(u for u in run.units() if u.uid == bad)], {})
        self.assertEqual(list(unfinished), [bad])
        self.assertEqual(backends, {"full": "batch"})
        md = record.markdown(results, streams, unfinished, backends, "t")
        self.assertIn("PARTIAL RECORD: 1 of 165 units have results", md)
        self.assertIn("## Ran without finishing", md)
        self.assertIn("error (engine_error): 1 unit(s): `full_ss_m40_108`", md)
        self.assertIn("| full | tt | 27 | 1.2 | 0.9900 |", md)
        self.assertIn("ideal", md)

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
