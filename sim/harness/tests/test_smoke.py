"""End-to-end smoke test: the ideal behavioral deck through ngspice and the
graders, on this host's installed PDK.

Skips, with the reason, when the PDK or ngspice is not installed, so the
suite stays green in PDK-free CI while saying why. Everything else in
``sim/harness/tests`` is hermetic.
"""

from __future__ import annotations

import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import testutil  # noqa: E402
from harness import cli, smoke  # noqa: E402
from harness.graders import Limits, load_limits  # noqa: E402
from harness.pdk import find_pdk  # noqa: E402


def tools_present() -> str | None:
    return smoke.missing_tools()


@unittest.skipIf(tools_present() is not None, tools_present() or "PDK and ngspice present")
class SmokeEndToEndTests(unittest.TestCase):
    """Runs only where sim/pdk.json resolves to an install and ngspice is on
    PATH: four single-point ngspice runs (about a second in total)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.work = Path(self.tmp.name)
        self.pdk = find_pdk(testutil.SIM_DIR)

    def tearDown(self):
        self.tmp.cleanup()

    def run_smoke(self, lim: Limits) -> smoke.SmokeReport:
        return smoke.run_scenarios(self.pdk, lim, workdir_root=self.work)

    def test_every_scenario_passes_against_the_placeholder_limits(self):
        report = self.run_smoke(load_limits())
        self.assertEqual(report.verdict, "PASS", report.lines())
        self.assertTrue(report.ok)
        self.assertEqual(len(report.grades), 9)
        self.assertEqual({s.slug for s, _ in report.grades}, {s.slug for s in smoke.SCENARIOS})
        self.assertEqual(len(report.waves), 4)
        for scenario, grade in report.grades:
            with self.subTest(scenario=scenario.slug, grader=grade.grader):
                self.assertEqual(grade.verdict, "PASS", grade.codes)
                self.assertNotIn(grade.verdict, ("ERROR", "UNRESOLVED"))
        as_dict = report.as_dict()
        self.assertEqual(as_dict["verdict"], "PASS")
        self.assertEqual(as_dict["deck"], "ideal_por_ptat.spice")
        self.assertEqual(len(as_dict["grades"]), 9)

    def test_smoke_with_spaces_in_pdk_and_work_paths(self):
        pdk_path = self.work / "PDK with space"
        pdk_path.symlink_to(self.pdk.path, target_is_directory=True)
        with mock.patch.dict(os.environ, {"SG13G2_PDK_PATH": str(pdk_path)}):
            pdk = find_pdk(testutil.SIM_DIR)
        self.assertEqual(pdk.path, pdk_path)
        report = smoke.run_scenarios(pdk, load_limits(), workdir_root=self.work / "with space")
        self.assertEqual(report.verdict, "PASS", report.lines())
        self.assertEqual(len(report.grades), 9)

    def test_thresholds_read_the_deck_s_own_values(self):
        report = self.run_smoke(load_limits())
        by = {(s.slug, g.grader): g for s, g in report.grades}
        for slug in ("smoke-por-slow", "smoke-por-fast"):
            m = by[(slug, "thresholds")].measurements
            with self.subTest(slug=slug):
                self.assertAlmostEqual(m["vpor_rise_v"], 1.0, delta=0.01)
                self.assertAlmostEqual(m["vpor_fall_v"], 0.9, delta=0.01)
                self.assertGreaterEqual(m["v_hys_v"], 0.08)
        dips = by[("smoke-por-brownout", "brownout")].measurements
        self.assertEqual(dips["n_dips"], 2)
        self.assertEqual((dips["n_qualifying"], dips["n_rejectable"], dips["n_asserted"]), (1, 1, 1))
        self.assertGreaterEqual(dips["dips"][1]["pulse_s"], load_limits().brownout_pulse_min_s)
        temp = by[("smoke-temp-transfer", "temperature")].measurements
        self.assertEqual(temp["n_points"], 34)
        self.assertAlmostEqual(temp["gain_v_per_k"], 4.3e-3, delta=1e-6)

    def test_planted_limits_fail_on_the_real_waveforms(self):
        """Negative control on the real path: waveforms that passed the
        placeholders must fail limits the deck provably violates."""
        base = load_limits()
        cases = {
            "thresholds": Limits(**{**base.__dict__, "vpor_rise_min_v": 1.02}),
            "reset_floor": Limits(**{**base.__dict__, "reset_low_ratio_max": 0.01}),
            "brownout": Limits(**{**base.__dict__, "brownout_dip_min_s": 1e-12}),
            "temperature": Limits(**{**base.__dict__, "temp_max_abs_error_c": 0.5}),
        }
        for grader, lim in cases.items():
            with self.subTest(grader=grader):
                report = self.run_smoke(lim)
                self.assertEqual(report.verdict, "FAIL", report.lines())
                failing = [g for _, g in report.grades if g.grader == grader]
                self.assertTrue(failing, f"no {grader} grade was produced")
                self.assertTrue(all(g.verdict == "FAIL" for g in failing), report.lines())
                self.assertTrue(all(g.codes for g in failing))

    def test_cli_smoke_exits_zero_and_skips_explicitly(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cli.main(["smoke", "--workdir", str(self.work / "cli")])
        self.assertEqual(code, 0, out.getvalue())
        self.assertIn("smoke: PASS", out.getvalue())
        env = {k: v for k, v in os.environ.items() if k != "SG13G2_PDK_PATH"}
        env["SG13G2_PDK_PATH"] = "/nonexistent/ihp-sg13g2"
        out = io.StringIO()
        with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(out):
            code = cli.main(["smoke"])
        self.assertEqual(code, 0)
        self.assertTrue(out.getvalue().startswith("SKIP: smoke needs the PDK and ngspice:"))


class SmokeHermeticTests(unittest.TestCase):
    """Parts of the smoke module that need no tools at all."""

    def test_report_verdict_and_lines_without_grades(self):
        report = smoke.SmokeReport(point=smoke.SMOKE_POINT, limits=mock.ANY)
        self.assertEqual(report.verdict, "PASS")
        self.assertFalse(report.ok)
        self.assertEqual(report.lines()[-1], "smoke: PASS")

    def test_grade_waveform_dispatches_per_scenario(self):
        import testutil as tu
        from harness import graders as G

        lim = G.Limits(**{**G.load_limits().__dict__})
        wave = tu.triangle_waveform()
        fast = smoke.Scenario("x", ("thresholds", "reset_floor"))
        grades = smoke.grade_waveform(fast, wave, lim)
        self.assertEqual([g.grader for g in grades], ["thresholds", "reset_floor"])
        curve = G.waveform([0.0, 1.0, 2.0], tset=[-40.0, 25.0, 125.0], ptat=[1.0, 1.28, 1.71])
        (grade,) = smoke.grade_waveform(smoke.Scenario("t", temperature=True), curve, lim)
        self.assertEqual(grade.grader, "temperature")

    def test_ideal_deck_subckts_injects_the_deck_text(self):
        self.assertEqual(smoke.ideal_deck_subckts(None), [smoke.IDEAL_DECK.read_text()])


if __name__ == "__main__":
    unittest.main()
