"""The committed por_vref benches stay in step with the netlist and generator."""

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
        md = record.markdown({}, results, "test", {})
        self.assertIn("| points active | points started |", md)
        self.assertIn("| nostartup | slow100ms | 3 | 2 | 1 | 0.400000 | 0.5300 |", md)
        self.assertIn("| disabled | slow100ms | 1 | 0 | 0 | 0.000001 | 0.5000 |", md)

    def test_hot_junction_report_labels_the_hold_sample(self):
        results = {key: {} for key in run.plan()}
        md = record.markdown({}, results, "test", {})
        self.assertIn("sampled at 199.8 ms", md)
        self.assertIn("1.20 V at 100 ms", md)
        measurements = run.measurements("full", "slow100ms")
        for name in ("vbe_q1", "vbe_q2", "ic1_end", "ic2_end"):
            with self.subTest(measurement=name):
                command = next(line for line in measurements
                               if line.startswith(f"meas tran {name} "))
                self.assertTrue(command.endswith("AT=0.1998"), command)

    def test_lowest_in_tolerance(self):
        self.assertEqual(record.lowest_in_tolerance(0.92), "0.925")
        self.assertEqual(record.lowest_in_tolerance(0.0), "<= 0.600")
        self.assertEqual(record.lowest_in_tolerance(1.32), "none")

    def test_unit_whose_engine_failed_is_not_a_result(self):
        good, bad = "full_slow100ms_tt_m40_108", "full_fast10us_tt_m40_120"
        text = "vref_end            =  4.9e-01\nic1_end            =  4.3e-07\n"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for uid in (good, bad):
                (out / "artifacts" / uid).mkdir(parents=True)
                (out / "artifacts" / uid / "stdout.bin").write_text(text)
            (out / "report.json").write_text(json.dumps({"backend": "batch", "units": [
                {"id": good, "status": "pass"},
                {"id": bad, "status": "error",
                 "diagnostics": [{"code": "engine_error"}]}]}))
            report, results, streams, unfinished = record.collect(out)
        self.assertEqual(results[("full", "slow100ms")][("tt", -40, 1.08)], record.parse(text))
        self.assertEqual(results[("full", "fast10us")][("tt", -40, 1.2)], {})
        self.assertEqual(streams[bad], text)
        self.assertEqual(list(unfinished), [bad])
        md = record.markdown(report, results, "t", unfinished)
        self.assertIn("## Ran without finishing", md)
        self.assertIn("Units with error (engine_error) (1)", md)
        self.assertIn("`full_fast10us_tt_m40_120`", md)
        self.assertIn("or ran without the engine exiting 0", md)

    def test_lists_every_unfinished_unit(self):
        unfinished = {
            f"full_slow100ms_{i:02d}": {
                "status": "error", "exit_code": 1,
                "diagnostics": [{"code": "engine_exit"}, {"code": "engine_output_tail"}],
            }
            for i in range(13)
        }
        md = "\n".join(record.unfinished_lines(unfinished))
        self.assertIn("exit 1", md)
        for uid in unfinished:
            self.assertIn(f"`{uid}`", md)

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
