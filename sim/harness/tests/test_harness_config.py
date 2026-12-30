"""Hermetic tests for the SG13G2 wiring of the generic harness core: corner
sections, PDK resolution with per-family libraries and OSDI modules, deck
composition, the manifest ``waveform`` block and the CLI's skip path.

Run from the repository root:

    python3 -m unittest discover -s sim/harness/tests

No simulator is needed. The one test that reads the installed PDK's section
names skips, with the reason, when no PDK is installed.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import testutil  # noqa: E402
from harness import cli, corners, report, runner, smoke  # noqa: E402
from harness import pdk as pdk_mod
from harness.pdk import Pdk, PdkConfigError, PdkNotFound  # noqa: E402
from harness.testbench import Testbench, load, validate_netlist  # noqa: E402

REPO_CONFIG = json.loads((testutil.SIM_DIR / "pdk.json").read_text())
FAMILY_LIBS = REPO_CONFIG["family_libs"]

SPEC_SECTION_TABLE = {
    "tt": ("mos_tt", "res_typ", "cap_typ", "hbt_typ"),
    "ss": ("mos_ss", "res_typ", "cap_typ", "hbt_typ"),
    "ff": ("mos_ff", "res_typ", "cap_typ", "hbt_typ"),
    "sf": ("mos_sf", "res_typ", "cap_typ", "hbt_typ"),
    "fs": ("mos_fs", "res_typ", "cap_typ", "hbt_typ"),
    "res_bcs": ("mos_tt", "res_bcs", "cap_bcs", "hbt_typ"),
    "res_wcs": ("mos_tt", "res_wcs", "cap_wcs", "hbt_typ"),
    "hbt_bcs": ("mos_tt", "res_typ", "cap_typ", "hbt_bcs"),
    "hbt_wcs": ("mos_tt", "res_typ", "cap_typ", "hbt_wcs"),
}
SPEC_TEMPERATURES_C = (-40.0, 27.0, 125.0)
SPEC_SUPPLIES_V = (1.08, 1.2, 1.32)


class CornerTests(unittest.TestCase):
    def test_families_and_builtin_sections_are_sg13g2(self):
        self.assertEqual(corners.FAMILIES, ("mos_lv", "mos_hv", "hbt", "res", "cap"))
        self.assertEqual(family_libs_keys(), list(corners.FAMILIES))
        expected = {
            "tt": ("mos_tt", "mos_tt", "hbt_typ", "res_typ", "cap_typ"),
            "ff": ("mos_ff", "mos_ff", "hbt_typ", "res_typ", "cap_typ"),
            "ss": ("mos_ss", "mos_ss", "hbt_typ", "res_typ", "cap_typ"),
            "fs": ("mos_fs", "mos_fs", "hbt_typ", "res_typ", "cap_typ"),
            "sf": ("mos_sf", "mos_sf", "hbt_typ", "res_typ", "cap_typ"),
            "bcs": ("mos_ff", "mos_ff", "hbt_bcs", "res_bcs", "cap_bcs"),
            "wcs": ("mos_ss", "mos_ss", "hbt_wcs", "res_wcs", "cap_wcs"),
            "res_bcs": ("mos_tt", "mos_tt", "hbt_typ", "res_bcs", "cap_bcs"),
            "res_wcs": ("mos_tt", "mos_tt", "hbt_typ", "res_wcs", "cap_wcs"),
            "hbt_bcs": ("mos_tt", "mos_tt", "hbt_bcs", "res_typ", "cap_typ"),
            "hbt_wcs": ("mos_tt", "mos_tt", "hbt_wcs", "res_typ", "cap_typ"),
        }
        for name, sections in expected.items():
            with self.subTest(corner=name):
                self.assertEqual(corners.CORNERS[name].sections, sections)
                self.assertEqual(len(sections), len(corners.FAMILIES))
        self.assertEqual(corners.CORNERS["tt"].sections[2:], ("hbt_typ", "res_typ", "cap_typ"))

    def test_mismatch_and_stat_twins(self):
        for name in corners.SG13G2_DETERMINISTIC:
            base = corners.CORNERS[name].sections
            self.assertEqual(corners.CORNERS[f"{name}_mm"].sections,
                             tuple(s + "_mismatch" for s in base))
        self.assertEqual(corners.CORNERS["tt_stat"].sections,
                         ("mos_tt_stat", "mos_tt_stat", "hbt_typ_stat", "res_typ_stat",
                          "cap_typ_stat"))
        self.assertEqual(corners.mismatch_sections(("a", "b")), ("a_mismatch", "b_mismatch"))

    def test_sets_resolve(self):
        self.assertEqual([c.name for c in corners.resolve_corners(["mos"])],
                         ["tt", "ff", "ss", "fs", "sf"])
        self.assertEqual([c.name for c in corners.resolve_corners(["sg13g2"])],
                         ["tt", "bcs", "wcs", "fs", "sf"])
        self.assertEqual([c.name for c in corners.resolve_corners(["mos_mm"])],
                         ["tt_mm", "ff_mm", "ss_mm", "fs_mm", "sf_mm"])
        self.assertEqual([c.name for c in corners.resolve_corners(["sg13g2_mm"])],
                         ["tt_mm", "bcs_mm", "wcs_mm", "fs_mm", "sf_mm"])
        self.assertEqual([c.name for c in corners.resolve_corners(["spec"])],
                         ["tt", "ss", "ff", "sf", "fs",
                          "res_bcs", "res_wcs", "hbt_bcs", "hbt_wcs"])
        self.assertEqual([c.name for c in corners.resolve_corners(["spec_mm"])],
                         ["tt_mm", "ss_mm", "ff_mm", "sf_mm", "fs_mm",
                          "res_bcs_mm", "res_wcs_mm", "hbt_bcs_mm", "hbt_wcs_mm"])
        self.assertEqual(corners.DEFAULT_CORNER_SET, "spec")
        self.assertEqual(corners.DEFAULT_NOMINAL_SUPPLY_V, 1.2)
        self.assertEqual(corners.supply_points(1.2, 0.10), [1.08, 1.2, 1.32])

    def test_every_block_experiment_covers_a_required_corner_set(self):
        # smoke-* experiments exercise ideal nets at tt and claim no spec row.
        required = [set(corners.CORNER_SETS[n]) for n in corners.REQUIRED_CORNER_SETS]
        for path in sorted(testutil.SIM_DIR.glob("*/testbench/tb.json")):
            slug = path.parent.parent.name
            if slug.startswith("smoke-"):
                continue
            with self.subTest(experiment=slug):
                names = json.loads(path.read_text()).get("corners")
                selected = {c.name for c in corners.resolve_corners(names)}
                self.assertTrue(any(r <= selected for r in required), sorted(selected))

    def test_matrix_is_full_only_with_every_spec_corner(self):
        tb = types.SimpleNamespace(nominal_supply_v=1.2)

        def conformance(names):
            grid = corners.build_grid(corners.resolve_corners(names),
                                      (-40, 27, 125), [1.08, 1.2, 1.32])
            return report.matrix_conformance(tb, grid)

        for names in (None, ["spec"], ["spec_mm"], ["spec", "bcs"]):
            with self.subTest(names=names):
                self.assertTrue(conformance(names)["full"])
        for names in (["mos"], ["sg13g2"], ["mos_mm"]):
            with self.subTest(names=names):
                self.assertFalse(conformance(names)["full"])
        self.assertEqual(conformance(["mos"])["missing"],
                         ["process: missing res_bcs, res_wcs, hbt_bcs, hbt_wcs"])
        eight = [n for n in corners.CORNER_SETS["spec"] if n != "hbt_wcs"]
        self.assertEqual(conformance(eight)["missing"], ["process: missing hbt_wcs"])

    def test_sabotage_forces_typical_and_keeps_names(self):
        sab = corners.sabotage(corners.resolve_corners(["sg13g2"]))
        self.assertEqual([c.name for c in sab], ["tt", "bcs", "wcs", "fs", "sf"])
        self.assertTrue(all(c.sections == corners.CORNERS["tt"].sections for c in sab))

    def test_register_corner_enforces_one_section_per_family(self):
        with self.assertRaisesRegex(ValueError, "expected one per family"):
            corners.register_corner("broken", ("mos_tt",))

    def test_every_section_exists_in_the_installed_pdk(self):
        try:
            installed = pdk_mod.find_pdk(testutil.SIM_DIR)
        except (PdkNotFound, PdkConfigError) as exc:
            self.skipTest(f"SG13G2 PDK not installed: {str(exc).splitlines()[0]}")
        lib_sections: dict[Path, set[str]] = {}
        for lib in FAMILY_LIBS.values():
            path = installed.path / lib
            lib_sections[path] = {
                m.group(1).lower()
                for m in re.finditer(r"^\s*\.lib\s+(\S+)", path.read_text(), re.MULTILINE | re.IGNORECASE)
            }
        for name, corner in corners.CORNERS.items():
            for family, section in zip(corners.FAMILIES, corner.sections):
                with self.subTest(corner=name, family=family):
                    self.assertIn(section.lower(),
                                  lib_sections[installed.path / FAMILY_LIBS[family]])


def family_libs_keys() -> list[str]:
    return list(REPO_CONFIG["family_libs"])


class PdkResolutionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.sim = self.root / "sim"
        self.sim.mkdir()
        self.pdk_root = self.root / "pdk-root"
        self.variant = self.pdk_root / "ihp-sg13g2"
        for rel in [REPO_CONFIG["model_lib"], *FAMILY_LIBS.values(), *REPO_CONFIG["osdi"]]:
            (self.variant / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.variant / rel).write_text("* stub\n")
        (self.variant / ".fetched-version").write_text("0.3.0\n")
        self.env = {k: v for k, v in os.environ.items()
                    if k not in ("PDK_ROOT", "PDK", "SG13G2_PDK_PATH")}
        self.patch = mock.patch.dict(os.environ, self.env, clear=True)
        self.patch.start()
        # keep a real install on this host out of the resolution under test
        builtin = mock.patch.object(pdk_mod, "BUILTIN_SEARCH_ROOTS", ())
        builtin.start()
        self.addCleanup(builtin.stop)

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def write_config(self, **overrides):
        doc = {**REPO_CONFIG, **overrides}
        (self.sim / "pdk.json").write_text(json.dumps(doc))
        return doc

    def test_search_roots_resolve_the_variant_with_all_family_libs(self):
        self.write_config(search_roots=[str(self.pdk_root)])
        found = pdk_mod.find_pdk(self.sim)
        self.assertEqual(found.path, self.variant)
        self.assertEqual(found.variant, "ihp-sg13g2")
        self.assertEqual(found.version, "0.3.0")
        self.assertEqual(found.family_lib("hbt"), self.variant / FAMILY_LIBS["hbt"])
        self.assertEqual(found.family_lib("mos_lv"), found.path / found.model_lib_rel)
        self.assertEqual([m.name for m in found.osdi_modules],
                         [Path(rel).name for rel in REPO_CONFIG["osdi"]])
        self.assertEqual(found.provenance()["family_libs"], FAMILY_LIBS)

    def test_pdk_root_and_env_override(self):
        self.write_config(search_roots=[])
        with mock.patch.dict(os.environ, {"PDK_ROOT": str(self.pdk_root)}):
            self.assertEqual(pdk_mod.find_pdk(self.sim).source, "PDK_ROOT")
        with mock.patch.dict(os.environ, {"SG13G2_PDK_PATH": str(self.variant)}):
            self.assertEqual(pdk_mod.find_pdk(self.sim).source, "SG13G2_PDK_PATH")
        with mock.patch.dict(os.environ, {"PDK_ROOT": str(self.pdk_root), "PDK": "other"}):
            with self.assertRaises(PdkNotFound):
                pdk_mod.find_pdk(self.sim)

    def test_incomplete_install_is_refused_naming_the_missing_file(self):
        (self.variant / REPO_CONFIG["osdi"][2]).unlink()
        self.write_config(search_roots=[str(self.pdk_root)])
        with self.assertRaises(PdkNotFound) as ctx:
            pdk_mod.find_pdk(self.sim)
        self.assertIn("r3_cmc.osdi", str(ctx.exception))
        self.assertIn("found, but missing", str(ctx.exception))
        with mock.patch.dict(os.environ, {"SG13G2_PDK_PATH": str(self.variant)}):
            with self.assertRaisesRegex(PdkNotFound, "not a complete sg13g2 variant"):
                pdk_mod.find_pdk(self.sim)

    def test_missing_family_library_is_refused_naming_it(self):
        (self.variant / FAMILY_LIBS["hbt"]).unlink()
        self.write_config(search_roots=[str(self.pdk_root)])
        with self.assertRaises(PdkNotFound) as ctx:
            pdk_mod.find_pdk(self.sim)
        self.assertIn(FAMILY_LIBS["hbt"], str(ctx.exception))
        self.assertIn("found, but missing", str(ctx.exception))

    def test_config_errors(self):
        (self.sim / "pdk.json").write_text("{not json")
        with self.assertRaises(PdkConfigError):
            pdk_mod.find_pdk(self.sim)
        cases = {
            "unknown key 'family_lib'": {"family_lib": {}},
            "must be an object": {"family_libs": []},
            "non-blank path relative": {"osdi": ["  "]},
            "relative to the variant": {"family_libs": {"hbt": "/abs/lib.lib"}},
            "must be an array": {"osdi": "x.osdi"},
            "must contain a JSON object": "[]",
        }
        for message, value in cases.items():
            with self.subTest(message=message):
                if message == "must contain a JSON object":
                    (self.sim / "pdk.json").write_text(value)
                else:
                    key = next(iter(value))
                    self.write_config(**{key: value[key]})
                with self.assertRaisesRegex(PdkConfigError, message):
                    pdk_mod.find_pdk(self.sim)
        (self.sim / "pdk.json").write_text(json.dumps(
            {**REPO_CONFIG, "_comment": ["x"], "search_roots": [str(self.pdk_root)]}))
        self.assertEqual(pdk_mod.find_pdk(self.sim).path, self.variant)

    def test_local_override_and_missing_required_key(self):
        self.write_config(search_roots=[str(self.pdk_root)])
        (self.sim / "pdk.local.json").write_text(json.dumps({"variant": "ihp-sg13g2"}))
        self.assertEqual(pdk_mod.find_pdk(self.sim).variant, "ihp-sg13g2")
        (self.sim / "pdk.local.json").unlink()
        (self.sim / "pdk.json").write_text(json.dumps({"name": "x"}))
        with self.assertRaisesRegex(PdkConfigError, "missing required key 'model_lib'"):
            pdk_mod.find_pdk(self.sim)

    def test_committed_family_libs_ignore_the_local_override(self):
        self.write_config()
        (self.sim / "pdk.local.json").write_text(json.dumps(
            {"family_libs": {"hbt": "local/hbt.lib", "res": "local/res.lib"}}))
        with mock.patch.dict(os.environ, {"SG13G2_PDK_PATH": str(self.root / "elsewhere")}):
            libs = pdk_mod.committed_family_libs(("res", "hbt"), self.sim)
        self.assertEqual(list(libs.items()),
                         [("res", FAMILY_LIBS["res"]), ("hbt", FAMILY_LIBS["hbt"])])
        with self.assertRaises(KeyError):
            pdk_mod.committed_family_libs(("nope",), self.sim)

    def test_single_library_pdk_needs_no_family_libs(self):
        minimal = self.root / "single" / "var"
        (minimal / "lib").mkdir(parents=True)
        (minimal / "lib" / "m.lib").write_text("* stub\n")
        (self.sim / "pdk.json").write_text(json.dumps(
            {"name": "s", "default_variant": "var", "model_lib": "lib/m.lib"}))
        (self.sim / "pdk.local.json").unlink(missing_ok=True)
        with mock.patch.dict(os.environ, {"S_PDK_PATH": str(minimal)}):
            found = pdk_mod.find_pdk(self.sim)
        self.assertEqual(found.family_libs_rel, {})
        self.assertEqual(found.osdi_modules, ())
        self.assertEqual(found.family_lib("anything"), minimal / "lib" / "m.lib")
        self.assertEqual(found.version, "unknown")
        self.assertEqual(found.version_file, "SOURCES")


def fake_pdk(path: Path) -> Pdk:
    return Pdk(
        name="sg13g2", path=path, variant="ihp-sg13g2", source="test",
        model_lib_rel=FAMILY_LIBS["mos_lv"],
        family_libs_rel=dict(FAMILY_LIBS), osdi_rel=tuple(REPO_CONFIG["osdi"]),
        version_file=".fetched-version",
    )


def hand_built(waveform=None, **kwargs) -> Testbench:
    directory = Path(tempfile.mkdtemp())
    netlist = directory / "tb.spice"
    netlist.write_text("V1 vdd 0 1.2\nR1 vdd 0 1k\n")
    return Testbench(
        directory=directory, name="t", netlist=netlist,
        analyses=("tran 1n 1u",), measure={"m1": "maximum(v(vdd))"},
        waveform=waveform or {}, **kwargs,
    )


class ComposeDeckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "ihp-sg13g2"
        self.pdk = fake_pdk(self.path)
        self.point = corners.PvtPoint(corner=corners.CORNERS["bcs"], temp_c=27.0, vdd=1.2)

    def tearDown(self):
        self.tmp.cleanup()

    def test_each_family_reads_its_own_library(self):
        deck = runner.compose_deck(hand_built(), self.pdk, self.point)
        lib = str(self.path)
        self.assertIn(f'.lib "{lib}/{FAMILY_LIBS["mos_lv"]}" mos_ff', deck)
        self.assertIn(f'.lib "{lib}/{FAMILY_LIBS["mos_hv"]}" mos_ff', deck)
        self.assertIn(f'.lib "{lib}/{FAMILY_LIBS["hbt"]}" hbt_bcs', deck)
        self.assertIn(f'.lib "{lib}/{FAMILY_LIBS["res"]}" res_bcs', deck)
        self.assertIn(f'.lib "{lib}/{FAMILY_LIBS["cap"]}" cap_bcs', deck)
        self.assertEqual(deck.count("\n.lib "), 5)
        self.assertIn("corner=bcs", deck)
        self.assertIn(".temp 27.0", deck)

    def test_spec_grid_decks_select_the_spec_section_table(self):
        lib_by_path = {f"{self.path}/{lib}": family for family, lib in FAMILY_LIBS.items()}
        tb = hand_built()
        for set_name, name_suffix, section_suffix in (
            ("spec", "", ""), ("spec_mm", "_mm", "_mismatch"),
        ):
            with self.subTest(corner_set=set_name):
                grid = corners.build_grid(corners.resolve_corners([set_name]),
                                          SPEC_TEMPERATURES_C, SPEC_SUPPLIES_V)
                self.assertEqual(len(grid), 81)
                corners.check_unique_artifact_ids(grid)
                self.assertEqual(
                    {(p.corner.name, p.temp_c, p.vdd) for p in grid},
                    {(f"{name}{name_suffix}", temp, vdd)
                     for name in SPEC_SECTION_TABLE
                     for temp in SPEC_TEMPERATURES_C
                     for vdd in SPEC_SUPPLIES_V},
                )
                for point in grid:
                    with self.subTest(corner_id=point.corner_id):
                        deck = runner.compose_deck(tb, self.pdk, point)
                        selected = re.findall(r'^\.lib "([^"]+)" (\S+)$', deck, re.MULTILINE)
                        self.assertEqual([lib_by_path[path] for path, _ in selected],
                                         list(corners.FAMILIES))
                        mos, resistor, capacitor, junction = SPEC_SECTION_TABLE[
                            point.corner.name.removesuffix(name_suffix)]
                        self.assertEqual(
                            {lib_by_path[path]: section for path, section in selected},
                            {"mos_lv": mos + section_suffix, "mos_hv": mos + section_suffix,
                             "hbt": junction + section_suffix, "res": resistor + section_suffix,
                             "cap": capacitor + section_suffix},
                        )
                        self.assertIn(f"* corner={point.corner.name} (", deck)
                        self.assertIn(f"\n.param vdd_val={point.vdd!r}\n", deck)
                        self.assertIn(f"\n.temp {point.temp_c!r}\n", deck)

    def test_osdi_modules_load_in_the_control_block_before_the_analysis(self):
        deck = runner.compose_deck(hand_built(), self.pdk, self.point)
        lines = deck.splitlines()
        control = lines.index(".control")
        analyses = next(i for i, line in enumerate(lines) if line.strip() == "tran 1n 1u")
        pre = [i for i, line in enumerate(lines) if line.startswith("pre_osdi ")]
        self.assertEqual(len(pre), len(REPO_CONFIG["osdi"]))
        self.assertTrue(all(control < i < analyses for i in pre))
        self.assertEqual(pre, sorted(pre))
        self.assertIn(f"pre_osdi {self.path}/{REPO_CONFIG['osdi'][0]}", deck)
        self.assertNotIn("\nosdi ", deck)
        # a top-level pre_osdi is not a netlist card this ngspice accepts
        self.assertFalse(any(line.startswith("pre_osdi") for line in lines[:control]))

    def test_waveform_is_written_after_the_analyses(self):
        wave = self.path / "w" / "p_wave.txt"
        tb = hand_built({"vdd": "v(vdd)", "por_raw": "v(por_raw)", "rst_n": "v(rst_n)"})
        deck = runner.compose_deck(tb, self.pdk, self.point, wave_path=wave)
        lines = deck.splitlines()
        analyses = next(i for i, line in enumerate(lines) if line.strip() == "tran 1n 1u")
        wr = next(i for i, line in enumerate(lines) if line.strip().startswith("wrdata "))
        self.assertGreater(wr, analyses)
        # the basename only: ngspice runs in the work directory, and `wrdata`
        # would split an absolute path through a directory with a space
        self.assertEqual(lines[wr], "  wrdata p_wave.txt v(vdd) v(por_raw) v(rst_n)")
        self.assertIn("set wr_singlescale", lines)
        self.assertIn("set wr_vecnames", lines)
        self.assertLess(lines.index("set wr_vecnames"), analyses)
        self.assertLess(wr, next(i for i, line in enumerate(lines) if "let m_m1" in line))

    def test_waveform_without_a_path_or_wrong_corner_is_refused(self):
        tb = hand_built({"vdd": "v(vdd)"})
        with self.assertRaisesRegex(ValueError, "no wave_path"):
            runner.compose_deck(tb, self.pdk, self.point)
        bad = corners.Corner("bad", ("mos_tt",))
        with self.assertRaisesRegex(ValueError, "1 section\\(s\\), expected one per family"):
            runner.compose_deck(hand_built(), self.pdk,
                                corners.PvtPoint(corner=bad, temp_c=27.0, vdd=1.2))
        deck = runner.compose_deck(hand_built(), self.pdk, self.point, wave_path=self.path / "w.txt")
        self.assertNotIn("wrdata", deck)
        self.assertNotIn("wr_singlescale", deck)

    def test_pdk_without_family_libs_keeps_one_library(self):
        single = Pdk(name="s", path=self.path, variant="v", source="test", model_lib_rel="lib/m.lib")
        deck = runner.compose_deck(hand_built(), single, self.point)
        self.assertEqual(deck.count(f'.lib "{self.path}/lib/m.lib"'), 5)
        self.assertNotIn("pre_osdi", deck)

    def test_run_point_fails_when_the_waveform_is_not_written(self):
        import subprocess

        tb = hand_built({"vdd": "v(vdd)"})
        done = subprocess.CompletedProcess([], 0, stdout="m_m1 = 1.2\n", stderr="")
        with mock.patch.object(runner.subprocess, "run", return_value=done):
            result = runner.run_point(tb, self.pdk, self.point, Path(self.tmp.name) / "work")
        self.assertEqual(result.status, "failed")
        self.assertEqual(result.message, "waveform bcs_27c_1.20v_wave.txt was not written")
        self.assertFalse(result.has_waveform)
        self.assertEqual(result.wave, "bcs_27c_1.20v_wave.txt")
        self.assertEqual(result.as_dict()["waveform"], "bcs_27c_1.20v_wave.txt")
        self.assertIn("wrdata", (Path(self.tmp.name) / "work" / "bcs_27c_1.20v.spice").read_text())


    def test_waveform_in_a_directory_with_a_space_is_named_by_basename(self):
        tb = hand_built({"vdd": "v(vdd)"})
        deck = runner.compose_deck(tb, self.pdk, self.point,
                                   wave_path=Path(self.tmp.name) / "with space" / "p_wave.txt")
        self.assertIn("  wrdata p_wave.txt v(vdd)", deck.splitlines())
        for bad in ("a b.txt", 'q".txt'):
            with self.subTest(name=bad):
                with self.assertRaisesRegex(ValueError, "no whitespace or quotes"):
                    runner.compose_deck(tb, self.pdk, self.point, wave_path=self.path / bad)

    def test_run_point_retry_never_accepts_a_previous_runs_waveform(self):
        import subprocess

        tb = hand_built({"vdd": "v(vdd)"})
        work = Path(self.tmp.name) / "work"
        wave = work / "bcs_27c_1.20v_wave.txt"
        done = subprocess.CompletedProcess([], 0, stdout="m_m1 = 1.2\n", stderr="")

        def writes(*args, **kwargs):
            wave.write_text("time vdd\n0 1.2\n1e-6 1.2\n")
            return done

        with mock.patch.object(runner.subprocess, "run", side_effect=writes):
            first = runner.run_point(tb, self.pdk, self.point, work)
        self.assertEqual((first.status, first.has_waveform), ("ok", True))
        with mock.patch.object(runner.subprocess, "run", return_value=done):
            retry = runner.run_point(tb, self.pdk, self.point, work)
        self.assertEqual(retry.status, "failed")
        self.assertFalse(retry.has_waveform)
        self.assertIn("was not written", retry.message)


class ManifestWaveformTests(unittest.TestCase):
    def test_smoke_manifests_load_with_ordered_waveforms(self):
        expected = {
            "smoke-por-slow": ["vdd", "por_raw", "rst_n"],
            "smoke-temp-transfer": ["tset", "ptat"],
        }
        for slug, names in expected.items():
            with self.subTest(slug=slug):
                tb = load(testutil.SIM_DIR / slug)
                self.assertEqual(list(tb.waveform), names)
                self.assertEqual(tb.provenance()["waveform"], tb.waveform)
                self.assertEqual(tb.nominal_supply_v, 1.2)
                self.assertEqual(tb.supply_tolerance, 0)
                self.assertEqual(tb.temperatures_c, (27.0,))
                self.assertEqual(tb.corners, ("tt",))
                self.assertTrue(tb.evidence.is_characterization)
                validate_netlist(tb)
        self.assertEqual([p.name for p in cli.discover(testutil.SIM_DIR)], sorted(expected))

    def test_waveform_block_validation(self):
        base = json.loads((testutil.SIM_DIR / "smoke-por-slow" / "testbench" / "tb.json").read_text())
        cases = {
            "must be a JSON object": None,
            "unknown signal name\\(s\\) 'rstn'": {"rstn": "v(rstn)"},
            "must map to a non-blank": {"vdd": "   "},
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for message, block in cases.items():
                with self.subTest(message=message):
                    exp = root / message[:8]
                    (exp / "testbench").mkdir(parents=True)
                    (exp / "testbench" / "tb.spice").write_text("V1 vdd 0 1.2\n")
                    (exp / "testbench" / "tb.json").write_text(
                        json.dumps({**base, "netlist": "tb.spice", "waveform": block}))
                    with self.assertRaisesRegex(ValueError, message):
                        load(exp)

    def test_smoke_scenarios_name_loaded_testbenches(self):
        self.assertEqual([s.slug for s in smoke.SCENARIOS],
                         ["smoke-por-slow", "smoke-temp-transfer"])
        self.assertTrue(all(s.directory.is_dir() for s in smoke.SCENARIOS))
        self.assertTrue(smoke.IDEAL_DECK.is_file())
        text = smoke.IDEAL_DECK.read_text()
        self.assertIn(".subckt ideal_temp_por vdd vss por_raw rst_n ptat tset", text)
        self.assertIn("SMOKE DECK ONLY", text)
        self.assertNotIn(".include", text)
        self.assertNotIn(".lib", text)


class CliSmokeTests(unittest.TestCase):
    def test_missing_pdk_skips_with_an_explicit_reason(self):
        env = {k: v for k, v in os.environ.items() if k != "SG13G2_PDK_PATH"}
        env["SG13G2_PDK_PATH"] = "/nonexistent/ihp-sg13g2"
        out = io.StringIO()
        with mock.patch.dict(os.environ, env, clear=True), contextlib.redirect_stdout(out):
            code = cli.main(["smoke"])
        self.assertEqual(code, 0)
        self.assertRegex(out.getvalue(), r"^SKIP: smoke needs the PDK and ngspice: .*SG13G2_PDK_PATH")
        self.assertIn("missing:", out.getvalue())

    def test_broken_limits_file_is_an_error_not_a_skip(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "limits.json"
            bad.write_text('{"levels": {}}')
            err = io.StringIO()
            with mock.patch.object(smoke, "missing_tools", return_value=None), \
                    contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                code = cli.main(["smoke", "--limits", str(bad)])
            self.assertEqual(code, 1)
            self.assertIn("section 'levels' is missing 'por_mid_frac'", err.getvalue())

    def test_missing_limits_file_is_an_error_even_without_a_pdk(self):
        with tempfile.TemporaryDirectory() as tmp:
            limits = Path(tmp) / "missing.json"
            out, err = io.StringIO(), io.StringIO()
            with mock.patch.dict(os.environ, {"SG13G2_PDK_PATH": str(Path(tmp) / "missing-pdk")}), \
                    contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = cli.main(["smoke", "--limits", str(limits)])
            self.assertEqual(code, 1)
            self.assertIn(str(limits), err.getvalue())
            self.assertEqual(out.getvalue(), "")

    def test_malformed_pdk_config_is_not_a_skip(self):
        with mock.patch.object(smoke, "find_pdk", side_effect=PdkConfigError("bad pdk.json")):
            self.assertIsNone(smoke.missing_tools())
        with mock.patch.object(smoke, "find_pdk", side_effect=PdkNotFound("Looked for x")):
            reason = smoke.missing_tools()
        self.assertTrue(reason.startswith("Looked for x"))
        self.assertIn("SG13G2_PDK_PATH", reason)


class ReportCheckTests(unittest.TestCase):
    def test_an_unswept_axis_fails_its_by_axis_check(self):
        for kind in ("min_spread_pct_by_axis", "max_spread_pct_by_axis"):
            with self.subTest(kind=kind):
                checks = {"vptat": {kind: {"temperature": 10.0}}}
                failures = report.evaluate_checks(checks, [], {}, None)
                self.assertEqual(len(failures), 1, failures)
                failure = failures[0]
                self.assertEqual(
                    (failure["measurement"], failure["kind"], failure["axis"], failure["at"]),
                    ("vptat", kind, "temperature", "axis:temperature"),
                )
                self.assertIsNone(failure["value"])
                self.assertIn("never swept", failure["note"])

    def test_a_swept_axis_passes_while_an_unswept_one_fails(self):
        results = [
            runner.PointResult(point=corners.PvtPoint(corners.CORNERS["tt"], temp_c, 1.2),
                               status="ok", measurements={"vptat": value})
            for temp_c, value in ((-40.0, 0.5), (27.0, 0.6), (125.0, 0.7))
        ]
        checks = {"vptat": {"min_spread_pct_by_axis": {"temperature": 10.0, "supply": 10.0}}}
        failures = report.evaluate_checks(
            checks, results, report.summarize(results, ["vptat"]),
            report.axis_sensitivity(results, ["vptat"]),
        )
        self.assertEqual([(f["axis"], f["at"]) for f in failures],
                         [("supply", "axis:supply")])


if __name__ == "__main__":
    unittest.main()
