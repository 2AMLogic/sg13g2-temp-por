#!/usr/bin/env python3
"""Repo-hygiene checks that CI runs on every push and pull request.

Three checks over the committed tree, each a function returning a list of
problems (empty == clean) so the unit tests can plant a defect in a temporary
directory and assert it is caught:

- :func:`check_fill_markers` -- no unfilled scaffold placeholder survives in a
  tracked file. The scaffold ships its templates with an HTML-comment FILL
  placeholder wherever only a human can supply the value; one that is still
  present in a committed file is a shipped unknown. The files scanned are the
  tracked files (``git ls-files``) minus the vendored tooling directories
  ``.loom``, ``.claude``, ``.codex`` and ``.agents``, which a resync rewrites
  and which are not this repo's content.
- :func:`check_json_files` -- every JSON file the flow reads by path parses:
  ``layout/toolchain.json`` (required), and ``signoff/*.json`` and
  ``flow/*.json`` (each tolerated absent until that directory lands).
- :func:`check_readme_status` -- the root ``README.md`` ``## Status`` section
  opens with the two-field machine-readable fence every block in the catalog
  publishes, in one fixed form so a chip-level integrator can grep it rather
  than parse prose. ``Area (measured, post-layout):`` is ``not yet measured``
  or a number followed by one unit word (square units as in ``1.059 mm²``, a
  superscript rather than ``mm^2`` or ``mm2``) -- never a target, a bound or
  an estimate -- and ``Design stage:`` is exactly one token of the five-rung
  ladder ``spec | schematic-sim | layout-DRC-LVS-clean | extracted-verified |
  silicon``: never a range, a hedge, a tier-grant word or free prose. The
  ``## Status`` heading is looked for outside fenced code blocks, so a README
  may document the section with a fenced Markdown example.

The FILL placeholder's bytes are assembled at run time (:data:`FILL_MARKER`)
rather than written as one literal, so this module's own source never holds
what it forbids -- a literal here would make the check flag itself.

Run from the repository root with ``python3 sim/tools/repo_hygiene.py``: the
exit status is ``0`` when clean and ``1`` with one ``FAIL`` line per problem
otherwise. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections.abc import Iterable, Sequence
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

README = "README.md"

VENDORED_DIRS = (".loom", ".claude", ".codex", ".agents")

FILL_MARKER = "<" + "!-- FILL:"

JSON_FILES = ("layout/toolchain.json",)
JSON_GLOBS = ("signoff/*.json", "flow/*.json")

AREA_KEY = "Area (measured, post-layout):"
STAGE_KEY = "Design stage:"
AREA_UNMEASURED = "not yet measured"
DESIGN_STAGES = (
    "spec",
    "schematic-sim",
    "layout-DRC-LVS-clean",
    "extracted-verified",
    "silicon",
)

_HEADING_RE = re.compile(r"^## (.+?)\s*$")
_FENCE_RE = re.compile(r"^```")
_FENCE_OPEN_RE = re.compile(
    r"^( {0,3}(?:(?:[-+*]|\d{1,9}[.)])[ \t]+)*)(`{3,}|~{3,})(.*)$"
)
_FENCE_CLOSE_RE = re.compile(r"^( *)(`{3,}|~{3,})[ \t]*$")
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_AREA_MEASURED_RE = re.compile(r"^(\d+(?:\.\d+)?)\s*([^\d\s]+)$")


def is_vendored(rel: str) -> bool:
    """True for a path inside one of :data:`VENDORED_DIRS` at the repo root."""
    return rel.startswith(tuple(directory + "/" for directory in VENDORED_DIRS))


def list_tracked_files(root: Path) -> list[str]:
    """Every tracked path, repo-relative with ``/`` separators, vendored or not.

    Raises ``RuntimeError`` when ``root`` is not a git checkout.
    """
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.decode("utf-8", "replace").strip()
        raise RuntimeError(f"git ls-files failed in {root}: {detail or result.returncode}")
    return [
        raw.decode("utf-8", "surrogateescape")
        for raw in result.stdout.split(b"\0")
        if raw
    ]


def check_fill_markers(root: Path, tracked: Iterable[str] | None = None) -> list[str]:
    """Unfilled FILL placeholders in tracked files, one problem per file.

    ``tracked`` is the list of repo-relative paths to scan; omitted, it is the
    checkout's own tracked files. Paths under a vendored directory are skipped
    whichever way they arrive, so a test can hand one in and see it ignored.
    A tracked path that is not a readable regular file (a gitlink, or a file
    deleted in the working tree) holds no content to scan and is skipped.
    """
    files = list_tracked_files(root) if tracked is None else sorted(tracked)
    needle = FILL_MARKER.encode()
    problems: list[str] = []
    for rel in files:
        if is_vendored(rel):
            continue
        try:
            data = (root / rel).read_bytes()
        except (FileNotFoundError, IsADirectoryError, PermissionError):
            continue
        if needle in data:
            line = data.count(b"\n", 0, data.find(needle)) + 1
            problems.append(f"{rel}:{line}: unfilled FILL placeholder")
    return problems


def check_json_files(root: Path) -> list[str]:
    """JSON files that do not parse, plus any required one that is missing."""
    problems: list[str] = []
    files: list[Path] = []
    for rel in JSON_FILES:
        path = root / rel
        if path.is_file():
            files.append(path)
        else:
            problems.append(f"{rel}: required JSON file is missing")
    for pattern in JSON_GLOBS:
        files.extend(sorted(path for path in root.glob(pattern) if path.is_file()))
    for path in files:
        rel = path.relative_to(root).as_posix()
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError) as exc:
            problems.append(f"{rel}: not valid JSON: {exc}")
    return problems


def _fence_opener(line: str) -> tuple[str, int, int] | None:
    """``(char, length, content column)`` when ``line`` opens a fenced block.

    The fence may follow list markers (``- ```markdown``), the column being
    where the list item's content starts. A backtick fence whose info string
    holds a backtick is an inline code span, not a fence.
    """
    match = _FENCE_OPEN_RE.match(line)
    if match is None:
        return None
    prefix, delimiter, info = match.groups()
    if delimiter[0] == "`" and "`" in info:
        return None
    column = len(prefix) if prefix.strip() else 0  # plain indentation is no list item
    return delimiter[0], len(delimiter), column


def _in_fence(lines: Sequence[str]) -> list[bool]:
    """Per line, whether it lies inside a fenced code block, delimiters included.

    A fence opens on a line of three or more backticks or tildes (optionally
    after list markers), followed by an info string, and closes on the next
    line of at least as many of the same character and nothing else, indented
    at most three columns past the opener's content. One that never closes runs
    to the end of the document, or to the first line that leaves the list item
    it opened in, as it renders. A delimiter inside an HTML comment opens
    nothing, since the comment is not rendered.
    """
    marks: list[bool] = []
    fence: tuple[str, int, int] | None = None
    in_comment = False
    for line in lines:
        if fence is not None:
            column = fence[2]
            indent = len(line) - len(line.lstrip(" "))
            if column and line.strip() and indent < column:
                fence = None  # the list item ended without closing its fence
            else:
                marks.append(True)
                match = _FENCE_CLOSE_RE.match(line)
                if (
                    match
                    and match.group(2)[0] == fence[0]
                    and len(match.group(2)) >= fence[1]
                    and len(match.group(1)) <= column + 3
                ):
                    fence = None
                continue
        opener = None if in_comment else _fence_opener(line)
        if opener is not None:
            fence = opener
            marks.append(True)
            continue
        marks.append(False)
        position = 0
        while True:
            token = "-->" if in_comment else "<!--"
            found = line.find(token, position)
            if found < 0:
                break
            in_comment = not in_comment
            position = found + len(token)
    return marks


def _status_section(text: str) -> tuple[str | None, int]:
    """The ``## Status`` body (after its heading, up to the next ``##``) and
    how many ``## Status`` headings the document carries.

    Headings count and bound the section only outside fenced code blocks, so a
    Markdown example that shows a ``##`` heading is neither taken for the
    section nor allowed to end it.
    """
    lines = text.splitlines()
    outside = [not mark for mark in _in_fence(lines)]
    starts = [
        index
        for index, line in enumerate(lines)
        if outside[index] and (match := _HEADING_RE.match(line)) and match.group(1) == "Status"
    ]
    if len(starts) != 1:
        return None, len(starts)
    start = starts[0]
    end = next(
        (
            index
            for index in range(start + 1, len(lines))
            if outside[index] and _HEADING_RE.match(lines[index])
        ),
        len(lines),
    )
    return "\n".join(lines[start + 1 : end]), 1


def _is_area_measured(value: str) -> bool:
    return _AREA_MEASURED_RE.match(value) is not None


def check_readme_status(text: str) -> list[str]:
    """Whether the README ``## Status`` fence conforms to the catalog form.

    The section must be unique and open with a fenced code block holding
    exactly ``AREA_KEY`` then ``STAGE_KEY``, each with a conforming value, and
    each key must begin exactly one rendered line of the section. HTML
    comments are not rendered (the scaffold's own explanation of the fields
    restates them inside one), nor is anything inside a later fenced block (a
    Markdown example quoting the fence).
    """
    problems: list[str] = []
    body, heading_count = _status_section(text)
    if body is None:
        return [f"{README}: expected exactly one '## Status' section, found {heading_count}"]

    lines = body.splitlines()
    fence_start = next((index for index, line in enumerate(lines) if line.strip()), None)
    if fence_start is None or not _FENCE_RE.match(lines[fence_start]):
        problems.append(f"{README} Status: must open with a fenced code block, before any prose")
        return problems
    fence_end = next(
        (index for index in range(fence_start + 1, len(lines)) if _FENCE_RE.match(lines[index])),
        None,
    )
    if fence_end is None:
        problems.append(f"{README} Status: status fence is never closed")
        return problems

    fields = [line for line in lines[fence_start + 1 : fence_end] if line.strip()]
    if len(fields) != 2 or not (
        fields[0].startswith(AREA_KEY) and fields[1].startswith(STAGE_KEY)
    ):
        problems.append(
            f"{README} Status: fence must hold exactly two lines, '{AREA_KEY} <value>' "
            f"then '{STAGE_KEY} <value>'"
        )
        return problems
    area = fields[0][len(AREA_KEY) :].strip()
    if area != AREA_UNMEASURED and not _is_area_measured(area):
        problems.append(
            f"{README} Status: '{AREA_KEY}' must be '{AREA_UNMEASURED}' or a number "
            f"followed by a one-word unit, square units written with a superscript ² "
            f"(1.059 mm², not mm^2 or mm2), got {area!r}"
        )
    stage = fields[1][len(STAGE_KEY) :].strip()
    if stage not in DESIGN_STAGES:
        problems.append(
            f"{README} Status: '{STAGE_KEY}' must be exactly one of "
            f"{' | '.join(DESIGN_STAGES)}, got {stage!r}"
        )

    rest = lines[fence_end + 1 :]
    prose = [line for line, mark in zip(rest, _in_fence(rest)) if not mark]
    rendered = _HTML_COMMENT_RE.sub("", "\n".join(lines[: fence_end + 1] + prose))
    for key in (AREA_KEY, STAGE_KEY):
        count = sum(1 for line in rendered.splitlines() if line.startswith(key))
        if count != 1:
            problems.append(
                f"{README} Status: '{key}' must begin exactly one line of the section, found {count}"
            )
    return problems


def run_all(root: Path) -> list[str]:
    """Every hygiene problem in the checkout at ``root``; empty == clean."""
    readme = root / README
    if readme.is_file():
        readme_problems = check_readme_status(readme.read_text(encoding="utf-8"))
    else:
        readme_problems = [f"{README}: missing"]
    return check_fill_markers(root) + check_json_files(root) + readme_problems


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="repo_hygiene.py",
        description="Repo-hygiene checks CI runs: unfilled FILL placeholders in tracked "
        "files, JSON syntax, and the README status fence. Exit 0 when clean, 1 otherwise.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help="repository root to check (default: the checkout this file lives in)",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        problems = run_all(root)
    except RuntimeError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    for problem in problems:
        print(f"FAIL: {problem}")
    if problems:
        print(f"repo hygiene: {len(problems)} problem(s)")
        return 1
    print(
        "ok: repo hygiene -- no unfilled FILL placeholders, JSON parses, "
        "README status fence conforms"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
