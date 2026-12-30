#!/usr/bin/env python3
"""The 99-point clock_gen grid (issue #90), on the batch fleet.

    python3 sim/clock-gen/grid.py submit OUT WAVE [REGEX] [--submit-only]
    python3 sim/clock-gen/grid.py timing OUT WAVE [REGEX] [--submit-only]
    python3 sim/clock-gen/grid.py collect OUT              # grade every job under OUT
    python3 sim/clock-gen/grid.py record OUT ID [BASELINE] # append records/ID* and compare counting

Grid, supply scaling and hold are declared in run.py (`grid_units`).
"""

from __future__ import annotations

import importlib.util
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_grid", HERE / "run.py")
# Decks per job, to stay under the 3600 s whole-job ceiling on 8 workers.
CHUNK = {"fast10us": 33, "brownout": 25, "slow100ms": 8}


def submit(out: Path, wave: str, pattern: str = "", *, full_window: bool = False,
           submit_only: bool = False) -> int:
    candidates = run.FULL_WINDOW_UNITS if full_window else run.grid_units(wave)
    units = [u for u in candidates if u.wave == wave and re.search(pattern, u.uid)]
    if not units:
        print(f"no grid units match {pattern!r}", file=sys.stderr)
        return 2
    # A whole-window deck can take most of the job ceiling, so it gets its own job.
    size = 1 if full_window else CHUNK[wave]
    chunks = [tuple(units[i:i + size]) for i in range(0, len(units), size)]
    base = out / (f"fullwindow-{wave}" if full_window else wave)
    existing = [int(m[1]) for path in base.glob("job*") if (m := re.match(r"job(\d+)", path.name))]
    first = max(existing, default=-1) + 1
    with ThreadPoolExecutor(len(chunks)) as pool:
        jobs = [pool.submit(run.submit, base / f"job{n}", candidates=chunk, submit_only=submit_only)
                for n, chunk in enumerate(chunks, start=first)]
        codes = [job.result() for job in jobs]
    print("klt exit codes", codes)
    return max(codes)


def job_dirs(out: Path) -> list[Path]:
    return sorted(p.parent for p in out.glob("*/job*/request.json"))


def collect(out: Path) -> int:
    for job in job_dirs(out):
        if not (job / "report.json").is_file():
            print(job, "no report")
            continue
        for r in run.collect(job).values():
            print(r["uid"], "pass" if r["pass"] else "FAIL", r.get("f_osc_hz"), r.get("iclk_a"),
                  (r.get("problems") or [""])[0][:150])
    return 0


def main(argv: list[str]) -> int:
    submit_only = argv[:1] in (["submit"], ["timing"]) and "--submit-only" in argv
    if submit_only:
        argv = [a for a in argv if a != "--submit-only"]
    if argv[:1] in (["submit"], ["timing"]) and len(argv) in (3, 4):
        return submit(Path(argv[1]).resolve(), argv[2], argv[3] if len(argv) == 4 else "",
                      full_window=argv[0] == "timing", submit_only=submit_only)
    if argv[:1] == ["collect"] and len(argv) == 2:
        return collect(Path(argv[1]).resolve())
    if argv[:1] == ["record"] and len(argv) in (3, 4):
        grid_record = _load("clock_gen_grid_record", HERE / "grid_record.py")
        grid_record.write_record(Path(argv[1]).resolve(), *argv[2:])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
