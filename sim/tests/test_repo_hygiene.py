#!/usr/bin/env python3
"""Controls for `sim/tools/repo_hygiene.py`, the repo-hygiene gate CI runs.

    python3 -m unittest discover -s sim/tests -t sim/tests

Each check is driven both ways: the committed tree must be clean, and a
defect planted in a temporary directory must be caught and named. The FILL
placeholder is assembled at run time here too, so neither this file nor the
module under test ever holds the bytes the scan forbids -- and a test that
asserts that keeps it so. Standard library only.
"""

from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "sim" / "tools"))
import repo_hygiene as C  # noqa: E402

PLANTED = C.FILL_MARKER + " who reviews this "
VENDORED_PREFIXES = tuple(directory + "/" for directory in C.VENDORED_DIRS)
NO_STATUS = "README.md: expected exactly one '## Status' section, found {}"
NO_FENCE = "README.md Status: must open with a fenced code block, before any prose"
TWO_LINES = (
    f"README.md Status: fence must hold exactly two lines, '{C.AREA_KEY} <value>' "
    f"then '{C.STAGE_KEY} <value>'"
)
STAGE_RULE = "'Design stage:' must be exactly one of"
AREA_RULE = "'Area (measured, post-layout):' must be 'not yet measured' or a number"
BAD_STAGES = (
    "bronze",
    "silver",
    "T1",
    "sim-validated",
    "Spec",
    "SPEC",
    "spec | schematic-sim",
    "spec/schematic-sim",
    "spec, schematic-sim",
    "spec to schematic-sim",
    "spec (targeting silicon)",
    "schematic-sim or layout-DRC-LVS-clean",
    "pre-silicon",
    "post-layout",
    "",
)
BAD_AREAS = (
    "≤ 0.04 mm²",
    "<= 0.04 mm²",
    "~0.04 mm²",
    "about 0.04 mm²",
    "0.04 mm² (estimated)",
    "0.04 mm² target",
    "0.04",
    "1.059",
    "TBD",
    "not yet",
    "",
)
ASCII_SQUARE_AREAS = ("0.04 mm^2", "1.059 mm2", "40000 um2")
STATUS_EXAMPLES = (
    ("backtick fence", "```markdown\n## Status\n```\n"),
    (
        "quoted section in a longer backtick fence",
        (
            "````markdown\n## Status\n\n```\n"
            f"{C.AREA_KEY} {C.AREA_UNMEASURED}\n{C.STAGE_KEY} spec\n```\n````\n"
        ),
    ),
    ("tilde fence", "~~~markdown\n## Status\n~~~\n"),
    ("indented fence", "  ```markdown\n## Status\n  ```\n"),
    ("info string keeps a fence open", "```text\n```markdown\n## Status\n```\n"),
)


def readme(
    area: str = C.AREA_UNMEASURED,
    stage: str = "spec",
    *,
    before: str = "",
    after: str = "",
    fence: bool = True,
) -> str:
    fields = f"{C.AREA_KEY} {area}\n{C.STAGE_KEY} {stage}"
    block = f"```\n{fields}\n```" if fence else fields
    return f"# block\n\n## Status\n\n{before}{block}\n\n{after}"


def problems_for(stage: str = "spec", area: str = C.AREA_UNMEASURED) -> list[str]:
    return C.check_readme_status(readme(area=area, stage=stage))


def one_line_problem(key: str, count: int) -> str:
    return f"README.md Status: '{key}' must begin exactly one line of the section, found {count}"


def git_checkout(tmp: str) -> Path:
    root = Path(tmp)
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    return root


class FillMarkerTests(unittest.TestCase):
    def test_committed_tree_has_no_fill_placeholder(self):
        self.assertEqual(C.check_fill_markers(REPO), [])

    def test_planted_placeholder_is_caught_with_its_file_and_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / "docs" / "plan.md").write_text(
                "# plan\n\nsomething\n" + PLANTED + "-->\n", encoding="utf-8"
            )
            self.assertEqual(
                C.check_fill_markers(root, tracked=["docs/plan.md"]),
                ["docs/plan.md:4: unfilled FILL placeholder"],
            )

    def test_vendored_paths_are_skipped_whichever_way_they_arrive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            planted = []
            for directory in C.VENDORED_DIRS:
                rel = f"{directory}/nested/notes.md"
                (root / rel).parent.mkdir(parents=True)
                (root / rel).write_text(PLANTED, encoding="utf-8")
                planted.append(rel)
            (root / "own.md").write_text("clean", encoding="utf-8")
            self.assertEqual(C.check_fill_markers(root, tracked=planted + ["own.md"]), [])
            self.assertEqual(C.check_fill_markers(root, tracked=["own.md"]), [])
            for rel in planted:
                self.assertTrue(C.is_vendored(rel))
            self.assertFalse(C.is_vendored("own.md"))
            self.assertFalse(C.is_vendored(".loomish/own.md"))
            self.assertFalse(C.is_vendored("design/.loomish.sch"))

    def test_own_source_and_this_test_never_hold_the_placeholder(self):
        for path in (Path(C.__file__), Path(__file__)):
            self.assertNotIn(C.FILL_MARKER.encode(), path.read_bytes(), path.name)
        self.assertEqual(C.FILL_MARKER.encode(), b"<!-- " + b"FILL:")

    def test_tracked_listing_is_repo_relative_and_reaches_vendored_dirs(self):
        tracked = C.list_tracked_files(REPO)
        self.assertIn("README.md", tracked)
        self.assertIn("sim/tools/repo_hygiene.py", tracked)
        self.assertTrue(all(not p.startswith("/") for p in tracked))
        vendored = [p for p in tracked if C.is_vendored(p)]
        self.assertTrue(vendored, "the committed checkout tracks vendored tooling")
        self.assertTrue(all(p.startswith(VENDORED_PREFIXES) for p in vendored))
        self.assertEqual(
            C.check_fill_markers(REPO), C.check_fill_markers(REPO, tracked=tracked)
        )

    def test_tracked_path_absent_from_the_working_tree_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(C.check_fill_markers(Path(tmp), tracked=["gone.md"]), [])

    def test_non_checkout_root_is_an_error_not_a_pass(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(RuntimeError):
            C.check_fill_markers(Path(tmp))


class JsonFileTests(unittest.TestCase):
    def test_committed_json_parses(self):
        self.assertEqual(C.check_json_files(REPO), [])

    def test_invalid_json_is_caught_and_named(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "layout").mkdir()
            (root / "layout" / "toolchain.json").write_text('{"a": 1,}', encoding="utf-8")
            problems = C.check_json_files(root)
            self.assertEqual(len(problems), 1)
            self.assertIn("layout/toolchain.json: not valid JSON", problems[0])

    def test_missing_required_file_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(
                C.check_json_files(Path(tmp)),
                ["layout/toolchain.json: required JSON file is missing"],
            )

    def test_optional_globs_tolerate_absence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "layout").mkdir()
            (root / "layout" / "toolchain.json").write_text("{}", encoding="utf-8")
            self.assertEqual(C.check_json_files(root), [])

    def test_optional_glob_files_are_validated_once_present(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "layout").mkdir()
            (root / "layout" / "toolchain.json").write_text("{}", encoding="utf-8")
            (root / "signoff").mkdir()
            (root / "signoff" / "block-manifest.json").write_text("{", encoding="utf-8")
            (root / "flow").mkdir()
            (root / "flow" / "ok.json").write_text("[]", encoding="utf-8")
            problems = C.check_json_files(root)
            self.assertEqual(len(problems), 1)
            self.assertIn("signoff/block-manifest.json: not valid JSON: ", problems[0])


LISTED_FENCES = (
    ("bullet", "- ```markdown\n  ## Status\n  ```\n\n"),
    ("ordered", "1. ```markdown\n   ## Status\n   ```\n\n"),
    ("nested", "- - ~~~\n    ## Status\n    ~~~\n\n"),
)
NOT_FENCES = (
    ("inline code span", "```sample```"),
    ("fence in html comment", "<!--\n```markdown\n-->"),
)


class ReadmeStatusTests(unittest.TestCase):
    def test_committed_readme_conforms(self):
        text = (REPO / "README.md").read_text(encoding="utf-8")
        self.assertEqual(C.check_readme_status(text), [])

    def test_every_ladder_rung_is_accepted(self):
        for stage in C.DESIGN_STAGES:
            self.assertEqual(problems_for(stage=stage), [], stage)
        self.assertEqual(
            C.DESIGN_STAGES,
            ("spec", "schematic-sim", "layout-DRC-LVS-clean", "extracted-verified", "silicon"),
        )

    def test_invalid_design_stage_token_is_caught(self):
        for stage in BAD_STAGES:
            self.assertEqual(len(problems_for(stage=stage)), 1, stage)
            self.assertIn(STAGE_RULE, problems_for(stage=stage)[0])

    def test_area_is_unmeasured_or_a_number_with_units(self):
        for area in (C.AREA_UNMEASURED, "1.059 mm²", "0.04 mm²", "0.04mm²", "40000 um²"):
            self.assertEqual(problems_for(area=area), [], area)
        for area in BAD_AREAS:
            self.assertEqual(len(problems_for(area=area)), 1, area)
            self.assertIn(AREA_RULE, problems_for(area=area)[0])

    def test_ascii_square_unit_spelling_is_rejected_with_a_superscript_hint(self):
        for area in ASCII_SQUARE_AREAS:
            problems = problems_for(area=area)
            self.assertEqual(len(problems), 1, area)
            self.assertIn(AREA_RULE, problems[0])
            self.assertIn("superscript ²", problems[0])
            self.assertIn(f"got {area!r}", problems[0])

    def test_section_must_open_with_the_fence(self):
        for before in ("Status is fine.\n\n", "<!-- a note -->\n\n", "| a | b |\n|---|---|\n"):
            self.assertEqual(C.check_readme_status(readme(before=before)), [NO_FENCE], before)
        self.assertEqual(C.check_readme_status(readme(fence=False)), [NO_FENCE])
        self.assertEqual(C.check_readme_status("## Status\n\n"), [NO_FENCE])

    def test_unclosed_fence_is_caught(self):
        text = readme().replace("```\n\n", "\n")
        self.assertEqual(
            C.check_readme_status(text), ["README.md Status: status fence is never closed"]
        )

    def test_fence_holds_exactly_the_two_keys_in_order(self):
        two = f"{C.AREA_KEY} {C.AREA_UNMEASURED}\n{C.STAGE_KEY} spec"
        shapes = {
            "reordered": f"{C.STAGE_KEY} spec\n{C.AREA_KEY} {C.AREA_UNMEASURED}",
            "area only": f"{C.AREA_KEY} {C.AREA_UNMEASURED}",
            "stage only": f"{C.STAGE_KEY} spec",
            "extra line": two + "\nnote: hi",
            "renamed key": two.replace("Area (measured, post-layout)", "Area"),
            "indented key": "  " + two.replace("\n", "\n  "),
        }
        for name, fields in shapes.items():
            text = f"## Status\n\n```\n{fields}\n```\n"
            self.assertEqual(C.check_readme_status(text), [TWO_LINES], name)
        blank_line_inside = readme().replace("\n" + C.STAGE_KEY, "\n\n" + C.STAGE_KEY)
        self.assertEqual(C.check_readme_status(blank_line_inside), [])

    def test_missing_or_duplicate_status_section_is_caught(self):
        self.assertEqual(
            C.check_readme_status("# block\n\n## Overview\n\nprose\n"), [NO_STATUS.format(0)]
        )
        self.assertEqual(C.check_readme_status(""), [NO_STATUS.format(0)])
        self.assertEqual(
            C.check_readme_status(readme() + "\n## Status\n\nagain\n"), [NO_STATUS.format(2)]
        )

    def test_status_heading_must_be_exactly_level_two_named_status(self):
        for heading in ("### Status", "## Status update", "## Design status", "# Status"):
            text = readme().replace("## Status", heading)
            self.assertEqual(C.check_readme_status(text), [NO_STATUS.format(0)], heading)

    def test_status_heading_inside_a_fenced_example_is_not_counted(self):
        for name, example in STATUS_EXAMPLES:
            for where, text in (("before", example + readme()), ("after", readme() + example)):
                self.assertEqual(C.check_readme_status(text), [], f"{name} {where}")

    def test_fenced_status_example_alone_is_no_real_status_section(self):
        for name, example in STATUS_EXAMPLES:
            self.assertEqual(C.check_readme_status(example), [NO_STATUS.format(0)], name)
        self.assertEqual(C.check_readme_status("```markdown\n## Status\n"), [NO_STATUS.format(0)])

    def test_duplicate_real_status_sections_still_fail_around_a_fenced_example(self):
        again = "\n## Status\n\n"
        for name, example in STATUS_EXAMPLES:
            for text in (readme() + again + example, example + readme() + again):
                self.assertEqual(C.check_readme_status(text), [NO_STATUS.format(2)], name)

    def test_fenced_heading_does_not_end_the_status_section(self):
        example = "```markdown\n## Notes\n```\n\n"
        self.assertEqual(
            C.check_readme_status(readme(after=example + f"{C.STAGE_KEY} spec\n")),
            [one_line_problem(C.STAGE_KEY, 2)],
        )
        next_section = example + f"## Next\n\n{C.STAGE_KEY} spec\n"
        self.assertEqual(C.check_readme_status(readme(after=next_section)), [])

    def test_key_lines_inside_a_fenced_example_are_not_counted(self):
        quoted = STATUS_EXAMPLES[1][1]
        self.assertEqual(C.check_readme_status(readme(after=quoted)), [])
        duplicated = readme(after=f"{C.AREA_KEY} {C.AREA_UNMEASURED}\n\n" + quoted)
        self.assertEqual(C.check_readme_status(duplicated), [one_line_problem(C.AREA_KEY, 2)])

    def test_list_item_fence_is_recognised_as_a_fence(self):
        for name, example in LISTED_FENCES:
            self.assertEqual(C.check_readme_status(example + readme()), [], name)
            self.assertEqual(C.check_readme_status(readme() + example), [], name)
            self.assertEqual(C.check_readme_status(example), [NO_STATUS.format(0)], name)

    def test_unfenced_lookalikes_do_not_open_a_fence(self):
        for name, lookalike in NOT_FENCES:
            self.assertEqual(C.check_readme_status(lookalike + readme()), [], name)
            duplicated = readme(after=f"{lookalike}\n{C.STAGE_KEY} silicon\n")
            self.assertEqual(
                C.check_readme_status(duplicated), [one_line_problem(C.STAGE_KEY, 2)], name
            )

    def test_list_fence_ends_with_its_list_item(self):
        unclosed = "- ```markdown\n  ## Status\n\nNext paragraph.\n\n"
        self.assertEqual(C.check_readme_status(unclosed + readme()), [])

    def test_key_must_begin_exactly_one_rendered_line(self):
        note = f"<!--\n    {C.STAGE_KEY} exactly one token, from the ladder\n"
        note += f"    {C.AREA_KEY} the as-built area\n-->\n\n**Draft.**\n"
        self.assertEqual(C.check_readme_status(readme(after=note)), [])
        duplicated = readme(after=f"{C.STAGE_KEY} spec\n\n")
        self.assertEqual(
            C.check_readme_status(duplicated), [one_line_problem(C.STAGE_KEY, 2)]
        )
        duplicated = readme(after=f"see below.\n\n{C.AREA_KEY} {C.AREA_UNMEASURED}\n")
        self.assertEqual(
            C.check_readme_status(duplicated), [one_line_problem(C.AREA_KEY, 2)]
        )


class RunAllTests(unittest.TestCase):
    def test_committed_tree_is_clean(self):
        self.assertEqual(C.run_all(REPO), [])

    def test_main_is_zero_on_the_committed_tree_from_any_cwd(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(C.main([]), 0)
        self.assertTrue(out.getvalue().startswith("ok: repo hygiene"))

    def test_main_reports_every_problem_and_exits_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = git_checkout(tmp)
            (root / "README.md").write_text(
                readme(stage="bronze", area="≤ 0.04 mm²"), encoding="utf-8"
            )
            (root / "keep.md").write_text(PLANTED, encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(C.main(["--root", str(root)]), 1)
            lines = out.getvalue().splitlines()
            self.assertEqual(lines[-1], "repo hygiene: 4 problem(s)")
            self.assertEqual(lines[0], "FAIL: keep.md:1: unfilled FILL placeholder")
            self.assertEqual(lines[1], "FAIL: layout/toolchain.json: required JSON file is missing")
            self.assertTrue(lines[2].startswith("FAIL: README.md Status: "))
            self.assertTrue(lines[3].startswith("FAIL: README.md Status: "))
            self.assertIn(AREA_RULE, lines[2])
            self.assertIn(STAGE_RULE, lines[3])

    def test_main_is_zero_on_a_clean_fresh_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = git_checkout(tmp)
            (root / "layout").mkdir()
            (root / "layout" / "toolchain.json").write_text("{}", encoding="utf-8")
            (root / "README.md").write_text(
                readme(stage="silicon", area="1.059 mm²"), encoding="utf-8"
            )
            subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(C.main(["--root", str(root)]), 0)
            self.assertTrue(out.getvalue().startswith("ok: repo hygiene"))

    def test_missing_readme_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = git_checkout(tmp)
            self.assertIn("README.md: missing", C.run_all(root))

    def test_non_checkout_root_fails_loudly(self):
        with tempfile.TemporaryDirectory() as tmp:
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                self.assertEqual(C.main(["--root", tmp]), 1)
            self.assertIn("git ls-files failed", err.getvalue())


if __name__ == "__main__":
    unittest.main()
