#!/usr/bin/env python3
"""Spec section 3 waveforms on the ideal stand-in, graded with P1-P4.

    python3 sim/por-supply/run.py submit OUT [REGEX] [--long]  # klt sim batch jobs, in shards
    python3 sim/por-supply/run.py local OUT UNIT      # one-unit probe, here
    python3 sim/por-supply/run.py grade OUT [REGEX] [--long]   # grade, write OUT/results.json

``submit`` and ``grade`` leave out the long 12 V/s units unless ``--long`` is
given. An artifact is named after the hash of its deck, so ``grade`` never
reads a waveform simulated with other parameters, trips or stimulus.

A unit is ``<waveform>@<corner supply>``. The DUT is the behavioral
``sim/decks/ideal_por_ptat.spice``: this exercises the bench and says nothing
about a design. Put OUT under ``sim/por-supply/_build/`` (git-ignored).
"""

from __future__ import annotations

import array
import gzip
import hashlib
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIM = HERE.parent
sys.path.insert(0, str(SIM))
from harness import por_checks, supply  # noqa: E402

IDEAL = SIM / "decks" / "ideal_por_ptat.spice"
#: Deck parameters the bench passes the stand-in. tglitch: the 1 us default asserts on the 4a pulse; 2.2 us rejects it
#: (ln 2 * tglitch = 1.52 us) and still meets the 3 us deadline.
PARAMS = {"vrise": 1.0, "vfall": 0.9, "tglitch": 2.2e-6}


def stand_in_trips(vrise: float, vfall: float, xm: float = 1e-3) -> tuple[float, float]:
    """The stand-in's quasi-static trips: the fold points of its soft Schmitt
    loop, a few mV inside its nominal ``vrise`` / ``vfall`` (``xm`` is the
    deck's switch width). A design's trips are measured per die instead."""
    span = vrise - vfall
    h = 0.5 * (1 - math.sqrt(1 - 2 * xm / span))    # h (1 - h) = xm / (2 span)
    offset = xm * math.atanh(2 * h - 1)
    return vfall + span * (1 - h) + offset, vfall + span * h - offset


VRISE, VFALL = stand_in_trips(PARAMS["vrise"], PARAMS["vfall"])
SIGNALS = {"vdd": "v(vdd)", "rst_n": "v(rst_n)"}


def circuit() -> list[str]:
    params = " ".join(f"{k}={v:g}" for k, v in PARAMS.items())
    return [IDEAL.read_text(),
            f"Xdut vdd 0 por_raw rst_n ptat tset ideal_temp_por {params}",
            "Vtset tset 0 27"]


def units(pattern: str = "") -> dict[str, supply.Stimulus]:
    out = {f"{s.wid}@{vc:g}": s for vc in supply.SUPPLIES
           for s in supply.catalogue(vc, VFALL)}
    return {k: s for k, s in out.items() if re.search(pattern, k)}


#: Units per batch job: one request for the whole set is more likely to be refused for fleet capacity.
SHARD_UNITS = 10
#: A dip window holding more fine steps than this is a "long" unit (~300 MB).
LONG_WINDOW_STEPS = 1e6


def is_long(stim: supply.Stimulus) -> bool:
    if not stim.window:
        return False
    start, end, max_step = stim.window
    return (end - start) / max_step > LONG_WINDOW_STEPS


def select(matched: dict[str, supply.Stimulus], long: bool) -> dict[str, supply.Stimulus]:
    return {k: s for k, s in matched.items() if long or not is_long(s)}


def deck_text(stim: supply.Stimulus) -> str:
    return supply.render_deck(stim, circuit(), SIGNALS)


def unit_dir(uid: str, deck: str) -> str:
    digest = hashlib.sha256(deck.encode()).hexdigest()[:8]
    return f"{uid.replace('@', '_at_')}-{digest}"


def write_request(out: Path, members: dict[str, supply.Stimulus], stem: str = "request") -> Path:
    (out / "decks").mkdir(parents=True, exist_ok=True)
    entries = []
    for uid, stim in members.items():
        deck = deck_text(stim)
        name = unit_dir(uid, deck)
        (out / "decks" / f"{name}.spice").write_text(deck)
        entries.append({"id": name, "deck": f"decks/{name}.spice",
                        "outputs": ["wave.txt.gz"], "timeout_s": 1500})
    request = out / f"{stem}.json"
    request.write_text(json.dumps({"models": {"pdk": "ihp-sg13g2"}, "decks": entries,
                                   "options": {"mem_per_worker_mb": 2000}}, indent=1) + "\n")
    return request


def simulate(out: Path, members: dict[str, supply.Stimulus], backend: str) -> int:
    wait = ["--wait-for-capacity", os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")]
    cmd = ["klt", "sim", "--backend", backend, "-o", str(out / "artifacts"), "--format", "json"]
    if backend == "batch":
        items = list(members.items())
        requests = [str(write_request(out, dict(items[i:i + SHARD_UNITS]), f"shard{i // SHARD_UNITS:02d}"))
                    for i in range(0, len(items), SHARD_UNITS)]
        cmd += ["--batch-set", *requests, "--max-in-flight", "3", "--capacity-retries", "1", *wait]
    else:
        cmd += [str(write_request(out, members)), "--report-out", str(out / "report.json")]
    with open(out / "stdout.json", "w") as fh:
        return subprocess.run(cmd, stdout=fh, check=False).returncode


def load_wave(path: Path) -> list[array.array]:
    """Columns of a gzipped ``wrdata`` file (compact: some have millions of rows)."""
    with gzip.open(path, "rt") as fh:
        columns = [array.array("d") for _ in fh.readline().split()]
        if len(columns) != 1 + len(SIGNALS):
            raise ValueError(f"{path}: unexpected header")
        for line in fh:
            for column, token in zip(columns, line.split(), strict=True):
                column.append(float(token))
    return columns


def grade_unit(stim: supply.Stimulus, path: Path, lim: por_checks.PorLimits) -> dict:
    t, vdd, rst = load_wave(path)
    if not t or t[-1] < stim.tstop * (1 - 1e-6):
        raise ValueError(f"{path}: transient stopped early")
    grades = por_checks.check_supply(t, vdd, rst, vc=stim.vc, vrise=VRISE, vfall=VFALL, lim=lim, window=stim.window)
    if any(g.verdict == "ERROR" for g in grades):  # nothing in the trace can be measured
        return {"samples": len(t), "verdict": "ERROR", "detail": grades[0].detail,
                "checks": {g.grader: {"verdict": g.verdict, "codes": g.codes} for g in grades}}
    measured = supply.measure_stimulus(stim, t, vdd, VFALL)
    grades.append(por_checks.check_bias(t, vdd, vc=stim.vc, lim=lim, bias={}, pins={}))
    info = grades[0].measurements
    row = {"samples": len(t), "stimulus": measured, "releases": info["releases"],
           "assertions": info["assertions"], "dips": info["dips"]}
    if not stim.scored:  # the 1 ns stress point: report the response, no verdict
        row["verdict"] = "NOT_SCORED"
        row["min_rst_over_vdd_in_window"] = min(
            r / v for x, v, r in zip(t, vdd, rst)
            if stim.window[0] <= x <= stim.window[1] + lim.post_dip_high_s)
        return row
    row["checks"] = {g.grader: {"verdict": g.verdict, "codes": g.codes} for g in grades}
    row["verdict"] = por_checks.overall(grades) if measured["matches"] else "ERROR"
    return row


def grade(out: Path, matched: dict[str, supply.Stimulus], long: bool = False) -> int:
    lim = por_checks.load_por_limits()
    rows = {}
    selected = select(matched, long)
    for uid, stim in selected.items():
        name = unit_dir(uid, deck_text(stim))
        path = next(iter(sorted(
            (out / "artifacts").rglob(f"{name}/**/wave.txt.gz"))), None)
        if path is None:
            continue
        try:
            rows[uid] = grade_unit(stim, path, lim)
        except (OSError, ValueError) as exc:
            rows[uid] = {"verdict": "ERROR", "detail": str(exc)}
        checks = rows[uid].get("checks", {})
        print(uid, rows[uid]["verdict"],
              " ".join(f"{k}={v['verdict']}{v['codes'] or ''}" for k, v in checks.items()),
              flush=True)
    (out / "results.json").write_text(json.dumps(
        {"label": por_checks.LABEL, "dut": IDEAL.name, "params": PARAMS,
         "sample_trips_v": {"rise": VRISE, "fall": VFALL}, "units": rows},
        indent=1) + "\n")
    missing = sorted(set(selected) - set(rows))
    counts: dict[str, int] = {}
    for row in rows.values():
        counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1
    print(f"graded {len(rows)} unit(s) {por_checks.LABEL}: {counts}; no waveform: {len(missing)}")
    return 0 if rows and not missing and set(counts) <= {"PASS", "NOT_SCORED"} else 1


def main(argv: list[str]) -> int:
    long = "--long" in argv
    argv = [a for a in argv if a != "--long"]
    if argv[:1] == ["submit"] and len(argv) in (2, 3):
        matched = units(argv[2] if len(argv) == 3 else "")
        members = select(matched, long)
        skipped = len(matched) - len(members)
        if skipped:
            print(f"left out {skipped} long unit(s); add --long to run them", file=sys.stderr)
        if not members:
            return 2
        return simulate(Path(argv[1]).resolve(), members, "batch")
    if argv[:1] == ["local"] and len(argv) == 3:
        matched = units()
        if argv[2] in matched:
            return simulate(Path(argv[1]).resolve(), {argv[2]: matched[argv[2]]}, "local")
    if argv[:1] == ["grade"] and len(argv) in (2, 3):
        return grade(Path(argv[1]).resolve(), units(argv[2] if len(argv) == 3 else ""), long)
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
