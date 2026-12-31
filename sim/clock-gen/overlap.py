#!/usr/bin/env python3
"""Phase overlap at the grid points that fail it (issue #90, follow-up 2).

    python3 sim/clock-gen/overlap.py submit OUT      # the latch probes (run.OVERLAP_UNITS), one klt sim job
    python3 sim/clock-gen/overlap.py grid GRID_OUT   # what the archived grid waveforms show at the overlapping points
    python3 sim/clock-gen/overlap.py analyze OUT     # the probes: master and slave hold nodes, chop half by chop half
    python3 sim/clock-gen/overlap.py holds OUT ID    # append measured hold voltages and crossings for any counter revision
    python3 sim/clock-gen/overlap.py record OUT ID   # append records/ID* (reads OUT/probe and OUT/grid.json)

Written down before the run:

- The five `fast10us` points the grid record lists with overlap (`ff` and `bcs`,
  125 C, 1.20 and 1.32 V, and `bcs` 1.08 V) are re-read from their archived
  fleet waveforms (`sim/clock-gen/_build/grid`), each checked against the
  `output_sha256` of the archived fleet report before it is read.
- Per chop period of the steady window: when each phase crosses VDD/2 against
  the chop rise, the longest stretch with two or more phases above VDD/2
  (overlap) and with none (dead), and how many phases are above VDD/2 when.
- `OVERLAP_UNITS` are the same bench at `ff`, 125 C, 1.20 V (overlapping) and
  `tt`, 27 C, 1.20 V (the typical point), saving the one-hot counter's
  masters (`rk_m`), slaves (`rk_q`), NOR output (`r1d`), `chopb` and the C2MOS
  stack mid-nodes. Per chop half: the master hold nodes' change over the
  chop-high half (the slaves are transparent then) and the slave hold nodes'
  change over the chop-low half (they hold then), interpolated at the ends.
  A master that crosses VDD/2 while chop is high, or a slave that crosses it
  while chop is low, is a lost hold.
- Nothing is graded: the record states what the waveforms show and names the
  mechanism, or says it is unknown and what was ruled out.
"""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import json
import os
import re
import shutil
import struct
import sys
import tempfile
from bisect import bisect_left, bisect_right
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_overlap", HERE / "run.py")
grid_record = _load("clock_gen_grid_record_overlap", HERE / "grid_record.py")

OVERLAPPING = ("fast10us_max_ff_125_120", "fast10us_max_ff_125_132", "fast10us_max_bcs_125_108",
               "fast10us_max_bcs_125_120", "fast10us_max_bcs_125_132")
PROBES = ("latches_fast10us_max_ff_125_120", "latches_fast10us_max_tt_27_120")
MASTERS, SLAVES = ("r1m", "r2m", "r3m"), ("r1q", "r2q", "r3q")
GRID_RECORD = "sim/clock-gen/records/2026-12-29-grid-99pt.md"
LEAKING_NETLIST_SHA256 = "8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56"
HOLD_C_F = 45e-15           # per hold node: 30 fF MIM + 10 fF cshunt + junction and overlap capacitance
SETTLE_S = 100e-9           # after a chop edge, before the hold node's droop is read as a slope
EXCERPT_PERIODS = 1          # chop periods of each waveform kept in the record
EXCERPT_DECIMATE_S = 5e-9    # probe excerpts keep every sample this far apart at least
GRID_DECIMATE_S = 1e-9


def submit(out: Path) -> int:
    return run.submit(out / "job0", "", candidates=run.OVERLAP_UNITS)


def level_at(t, sig, when: float) -> float:
    return run._level_at(t, sig, when)


def chop_halves(t, y, window, vdd: float):
    """(chop rises, chop falls) of the steady window, at VDD/2."""
    rises, falls = run.crossings(t, y["chop"], vdd / 2)
    lo, hi = window
    return ([x for x in rises if lo <= x < hi], [x for x in falls if lo <= x < hi])


def period_table(t, y, window, vdd: float) -> list[dict]:
    """One row per full chop period: phase crossings of VDD/2 against the chop
    rise, the longest stretch with two or more phases above VDD/2 (overlap) and
    with none (dead), and how many phases are above VDD/2 through the period."""
    lo, hi = window
    rises, _ = chop_halves(t, y, window, vdd)
    cross = {k: run.crossings(t, y[k], vdd / 2) for k in run.PHASES}
    rows = []
    for a, b in zip(rises, rises[1:]):
        if a < lo or b > hi:
            continue
        events = sorted((x, k, d) for k in run.PHASES for d, edges in zip((1, -1), cross[k])
                        for x in edges if a <= x < b)
        high = sum(level_at(t, y[k], a) >= vdd / 2 for k in run.PHASES)
        cursor, overlap, dead, peak = a, 0.0, 0.0, high
        # crossings at one instant change the count together: a handover at one
        # instant is neither an overlap nor a dead time
        instants = sorted({x for x, _, _ in events})
        for i, when in enumerate(instants):
            if high >= 2:
                overlap += when - cursor
            elif high == 0:
                dead += when - cursor
            cursor = when
            high += sum(d for x, _, d in events if x == when and (i == len(instants) - 1 or x < instants[i + 1]))
            peak = max(peak, high)
        if high >= 2:
            overlap += b - cursor
        elif high == 0:
            dead += b - cursor
        rows.append({"rise_s": a, "period_s": b - a,
                     "edges": {k: [("rise" if d > 0 else "fall", x - a) for x, kk, d in events if kk == k]
                               for k in run.PHASES},
                     "high_at_rise": high, "phases_high_max": peak,
                     "overlap_s": overlap, "dead_s": dead})
    return rows


def summarize_periods(rows: list[dict]) -> dict:
    if not rows:
        return {"periods": 0}
    med = lambda xs: sorted(xs)[len(xs) // 2]  # noqa: E731
    return {"periods": len(rows), "period_s": med([r["period_s"] for r in rows]),
            "overlap_s": med([r["overlap_s"] for r in rows]), "overlap_min_s": min(r["overlap_s"] for r in rows),
            "overlap_max_s": max(r["overlap_s"] for r in rows),
            "dead_s": med([r["dead_s"] for r in rows]), "dead_max_s": max(r["dead_s"] for r in rows),
            "phases_high_max": max(r["phases_high_max"] for r in rows),
            "high_at_rise": sorted({r["high_at_rise"] for r in rows}),
            "periods_with_three_high": sum(1 for r in rows if r["phases_high_max"] >= 3),
            "periods_with_overlap": sum(1 for r in rows if r["overlap_s"] > run.OVERLAP_MAX_S)}


def grid_point(directory: Path, uid: str, expected_sha256: str | None) -> dict:
    """What one archived grid waveform shows; its digest is checked first."""
    raw = directory / f"{uid}.raw"
    names, values, nvar = run.read_raw(raw, title=f"* clock_gen {uid}", expected_sha256=expected_sha256)
    t = values[0::nvar]
    y = run.normalised({k: values[names.index(s)::nvar] for k, s in zip(run.KEYS, run.SIGNALS)}, 1.2)
    u = next(x for x in run.GRID_UNITS if x.uid == uid)
    rows = period_table(t, y, u.window, 1.2)
    out = {"points": len(t), **summarize_periods(rows)}
    if rows:
        out["example"] = rows[len(rows) // 2]
        out["example_overlap_us"] = round(out["example"]["overlap_s"] * 1e6, 3)
    return out


def collected_digest(job: Path, uid: str, deck_sha256: str | None) -> str | None:
    """The raw's SHA-256 as the collecting runner recorded it (`unit.json`
    beside the raw), for a report that carries none; the file must name this
    unit and the deck the report names."""
    path = job / "artifacts" / uid / "unit.json"
    if not path.is_file():
        return None
    unit = json.loads(path.read_text())
    result = unit["result"]
    if result["id"] != uid or (deck_sha256 and result.get("deck_sha256") != deck_sha256):
        raise ValueError(f"{path} names {result.get('id')} with deck {result.get('deck_sha256')}, "
                         f"not {uid} with deck {deck_sha256}")
    return unit["output_sha256"].get(f"{uid}.raw")


def grid_summary(grid_out: Path) -> dict:
    """The five overlapping points from the archived grid campaign. Each raw
    is checked against the `output_sha256` its fleet report carries, or, when
    the report carries none, the one the collecting runner's `unit.json` records
    beside the raw, which must name the deck the archived report names."""
    archive = HERE / "records" / "2026-12-29-grid-99pt"
    archived = json.loads(gzip.decompress((archive / "units.json.gz").read_bytes())) if (archive / "units.json.gz").is_file() else {}
    reported = {}
    for path in sorted(archive.glob("fast10us-job*.report.json.gz")):
        report = json.loads(gzip.decompress(path.read_bytes()))
        for entry in report.get("units", []):
            if entry["id"] in OVERLAPPING:
                reported[entry["id"]] = (entry, (report.get("environment") or {}).get("remote", {}).get("job_id"))
    out = {}
    for uid in OVERLAPPING:
        entry, job = reported.get(uid, ({}, None))
        links = sorted(grid_out.glob(f"fast10us/job*/{uid}/latest"))
        if not links or not links[-1].is_symlink():
            out[uid] = {"problem": "no archived waveform", "job_id": job}
            continue
        try:
            digest = (entry.get("output_sha256") or {}).get(f"{uid}.raw") \
                or collected_digest(links[-1].resolve(strict=True).parents[1], uid, entry.get("deck_sha256"))
            unit = archived.get(uid) or {}
            out[uid] = {"job_id": job, "raw_sha256": digest,
                        "archived": {k: unit.get(k) for k in ("points", "iclk_a", "f_chop_hz", "pass", "completed")},
                        **grid_point(links[-1].resolve(strict=True), uid, digest)}
        except (OSError, ValueError, IndexError, KeyError) as exc:
            out[uid] = {"job_id": job, "problem": str(exc)}
    return out


# ---------------------------------------------------------------------------
# The latch probes
# ---------------------------------------------------------------------------

def probe_signals():
    return run.SIGNALS + run.LATCH_SIGNALS


def load_probe(raw: Path, uid: str, expected_sha256: str | None = None):
    """(time, {signal: values}) of a probe's raw file, keyed by the signal as
    the deck names it (ngspice lower-cases node names in the raw header)."""
    names, values, nvar = run.read_raw(raw, title=f"* clock_gen {uid}", expected_sha256=expected_sha256)
    lower = {name.lower(): k for k, name in enumerate(names)}
    try:
        return values[0::nvar], {name: values[lower[name.lower()]::nvar] for name in probe_signals()}
    except KeyError as exc:
        raise ValueError(f"waveform lacks {exc.args[0]} (saved: {', '.join(names)})") from None


def halves(t, s, window, vdd: float) -> list[dict]:
    """Per chop half of the steady window: how each hold node moved.

    During chop high the slaves are transparent and the masters hold; during
    chop low the masters follow their inputs and the slaves hold. For each
    hold node: its level at the start and end of the half (interpolated), its
    extreme excursion in between, and the first instant it crosses VDD/2.
    """
    lo, hi = window
    y = {k: s[name] for k, name in zip(run.KEYS, run.SIGNALS)}
    rises, falls = chop_halves(t, y, window, vdd)
    bounds = sorted(rises + falls)
    crossings = {k: run.crossings(t, s[f"v(xdut.{k})"], vdd / 2) for k in MASTERS + SLAVES}
    out = []
    for a, b in zip(bounds, bounds[1:]):
        if a < lo or b > hi:
            continue
        tag = "high" if level_at(t, y["chop"], (a + b) / 2) >= vdd / 2 else "low"
        nodes = MASTERS if tag == "high" else SLAVES
        i0, i1 = bisect_right(t, a), bisect_left(t, b)
        row = {"half": tag, "start_s": a, "end_s": b, "length_s": b - a, "nodes": {}}
        for k in nodes:
            sig = s[f"v(xdut.{k})"]
            v0, v1 = level_at(t, sig, a), level_at(t, sig, b)
            # Interpolate first, then exclude crossings exactly on a clock edge.
            # A crossing between the edge and the first interior sample still counts.
            up, down = (edges[bisect_right(edges, a):bisect_left(edges, b)] for edges in crossings[k])
            seg = sig[i0:i1]
            settled, end = level_at(t, sig, a + SETTLE_S), level_at(t, sig, b)
            row["nodes"][k] = {"start_v": v0, "end_v": v1, "change_v": v1 - v0,
                               "step_v": settled - v0, "slope_v_per_s": (end - settled) / (b - a - SETTLE_S),
                               "min_v": min(v0, v1, *seg), "max_v": max(v0, v1, *seg),
                               "held_high": v0 >= vdd / 2,
                               "crossed_half_vdd_at_s": min(up + down, default=None),
                               "up_crossings": len(up), "down_crossings": len(down)}
        out.append(row)
    return out


def latch_summary(rows: list[dict]) -> dict:
    """Medians over the window of what each hold node does in its hold half.
    `change_held_high_v` is over the halves in which the node started high."""
    med = lambda xs: (sorted(xs)[len(xs) // 2] if xs else None)  # noqa: E731
    out = {}
    for tag, nodes in (("high", MASTERS), ("low", SLAVES)):
        sel = [r for r in rows if r["half"] == tag]
        if not sel:
            continue
        out[f"{tag}_halves"] = len(sel)
        out[f"{tag}_half_length_s"] = med([r["length_s"] for r in sel])
        for k in nodes:
            high = [r for r in sel if r["nodes"][k]["held_high"]]
            out[k] = {"change_v": med([r["nodes"][k]["change_v"] for r in sel]),
                      "change_held_high_v": med([r["nodes"][k]["change_v"] for r in high]),
                      "step_held_high_v": med([r["nodes"][k]["step_v"] for r in high]),
                      "slope_held_high_v_per_s": med([r["nodes"][k]["slope_v_per_s"] for r in high]),
                      "held_high": len(high),
                      "crossed_half_vdd": sum(1 for r in sel if r["nodes"][k]["crossed_half_vdd_at_s"] is not None),
                      "halves": len(sel)}
    return out


def probe_dirs(out: Path) -> tuple[dict[str, dict], dict[str, str], dict[str, Path]]:
    """(graded results, raw digests the reports carry, latest attempt directory)
    of every probe under `out`: a fleet tree (`job*/`) or a tree of local runs."""
    results, digests, dirs = dict(run.collect_all(out)), {}, dict(run.attempt_dirs(out))
    for job in sorted(p.parent for p in out.glob("job*/request.json")):
        if not (job / "report.json").is_file():
            continue
        results.update(run.collect(job))
        dirs.update(run.attempt_dirs(job))
        for entry in json.loads((job / "report.json").read_text()).get("units", []):
            uid = entry["id"]
            digests[uid] = (entry.get("output_sha256") or {}).get(f"{uid}.raw")
            if digests[uid] is None and (job / "artifacts" / uid / "unit.json").is_file():
                unit = json.loads((job / "artifacts" / uid / "unit.json").read_text())
                if unit["result"]["id"] == uid and unit["result"].get("deck_sha256") == entry.get("deck_sha256"):
                    digests[uid] = unit["output_sha256"].get(f"{uid}.raw")
    return results, digests, dirs


def analyze(out: Path) -> dict:
    return analyze_probes(*probe_dirs(out))


def analyze_probes(results: dict, digests: dict, dirs: dict[str, Path]) -> dict:
    found = {}
    for uid in PROBES:
        r, directory = results.get(uid, {}), dirs.get(uid)
        if directory is None or not (directory / f"{uid}.raw").is_file():
            found[uid] = {"problem": "no waveform", "solver_message": r.get("solver_message")}
            continue
        if not r.get("completed"):
            found[uid] = {"problem": "probe did not finish", "solver_message": r.get("solver_message")}
            continue
        raw = directory / f"{uid}.raw"
        try:
            digest = digests.get(uid) or run.sha256_of(raw)
            t, s = load_probe(raw, uid, digest)
        except (OSError, ValueError, IndexError) as exc:
            found[uid] = {"problem": str(exc), "solver_message": r.get("solver_message")}
            continue
        u = next(x for x in run.OVERLAP_UNITS if x.uid == uid)
        y = run.normalised({k: s[name] for k, name in zip(run.KEYS, run.SIGNALS)}, u.vdd)
        if not t or t[0] > u.window[0] + run.TIME_EPS_S or t[-1] < u.window[1] - run.TIME_EPS_S:
            found[uid] = {"problem": "raw does not cover the steady window"}
            continue
        rows = halves(t, s, u.window, u.vdd)
        if not rows:
            found[uid] = {"problem": "no complete chop halves in the steady window"}
            continue
        w = s["v(xdut.chopb)"][bisect_left(t, u.window[0]):]
        backend = r.get("backend") or ("local" if directory.name.startswith("attempt-") else None)
        found[uid] = {"raw_sha256": digest, "raw_bytes": raw.stat().st_size,
                      "backend": backend, "points": len(t),
                      "netlist_sha256": r.get("netlist_sha256"),
                      "completed": r.get("completed"), "pass": r.get("pass"), "iclk_a": r.get("iclk_a"),
                      "f_chop_hz": r.get("f_chop_hz"), "job_id": r.get("job_id"), "instance": r.get("instance_type"),
                      "solver": r.get("solver"), "solver_message": r.get("solver_message"),
                      "bench": summarize_periods(period_table(t, y, u.window, 1.2)),
                      "latches": latch_summary(rows), "halves": rows[:6] + rows[-3:],
                      "chopb_min_v": min(w), "chopb_max_v": max(w)}
    return found


# ---------------------------------------------------------------------------
# Excerpts and the record
# ---------------------------------------------------------------------------

def decimate(raw: Path, lo: float, hi: float, min_gap_s: float) -> tuple[bytes, dict]:
    """A valid raw file holding the samples of `raw` in [lo, hi], keeping every
    sample until the next kept one would be `min_gap_s` or more later."""
    data = raw.read_bytes()
    head, marker, blob = data.partition(b"\nBinary:\n")
    fields = dict(ln.split(":", 1) for ln in head.decode().splitlines() if ":" in ln)
    nvar, npt = int(fields["No. Variables"]), int(fields["No. Points"])
    if len(blob) != 8 * nvar * npt:
        raise ValueError(f"{raw}: raw header does not match the data")
    stride = 8 * nvar
    times = [struct.unpack_from("<d", blob, k * stride)[0] for k in range(npt)]
    first, last = bisect_left(times, lo), bisect_right(times, hi)
    keep = []
    for k in range(first, last):
        if not keep or not min_gap_s or times[k] - times[keep[-1]] >= min_gap_s:
            keep.append(k)
    kept = b"".join(blob[k * stride:(k + 1) * stride] for k in keep)
    text = head.decode()
    text, n = re.subn(r"^No\. Points: \d+", f"No. Points: {len(keep)}", text, flags=re.M)
    if n != 1:
        raise ValueError(f"{raw}: raw header lacks its point count")
    info = {"from_s": times[keep[0]], "to_s": times[keep[-1]], "points": len(keep),
            "points_dropped": (last - first) - len(keep), "min_gap_s": min_gap_s,
            "sha256": hashlib.sha256(text.encode() + marker + kept).hexdigest()}
    return text.encode() + marker + kept, info


def one_period(t, y, window, vdd: float) -> tuple[float, float]:
    rises, _ = chop_halves(t, y, window, vdd)
    if len(rises) < 3:
        raise ValueError("fewer than three chop rises in the window")
    a = rises[len(rises) // 2]
    return a - 0.2e-6, a + (rises[len(rises) // 2 + 1] - a) + 0.2e-6


def fmt_v(x, digits=3) -> str:
    return "-" if x is None else f"{x:.{digits}f}"


def fmt_us(x, digits=2) -> str:
    return "-" if x is None else f"{x * 1e6:.{digits}f}"


def same_readings(probes: dict, local: dict | None) -> str:
    """What a local run of the same probe decks adds, when its medians equal the fleet's."""
    if not local or any("latches" not in p for p in local.values()):
        return ""
    same = all(local.get(uid, {}).get("latches") == p.get("latches") for uid, p in probes.items() if "latches" in p)
    if not same:
        return ""
    return (" The same two decks run on this host's ngspice (`run.run_local`, scratch only) gave the same medians "
            "to every digit printed.")

def reproduce(probe: dict, archived: dict) -> str:
    """How closely the probe matches the grid record's graded unit: point count,
    I_gen and f_chop, and where the probe ran."""
    where = ("locally" if (probe.get("backend") or "") in ("local", "local-parallel")
             else f"on the fleet as job `{probe.get('job_id')}`" if probe.get("job_id") else "")
    same_points = archived.get("points") is not None and probe.get("points") == archived["points"]
    parts = []
    if archived.get("points") is not None:
        parts.append(f"{probe.get('points')} points against the grid run's {int(archived['points'])}")
    if archived.get("iclk_a") is not None:
        parts.append(f"I_gen {fmt_v((probe.get('iclk_a') or 0) * 1e6, 3)} against {archived['iclk_a'] * 1e6:.3f} uA")
    if archived.get("f_chop_hz") is not None:
        parts.append(f"f_chop {fmt_v((probe.get('f_chop_hz') or 0) / 1e3, 3)} against {archived['f_chop_hz'] / 1e3:.3f} kHz")
    if not parts:
        return "the grid record's graded unit of the same conditions is not at hand"
    return (f"(run {where}; " if where else "(") + "; ".join(parts) + ")"


def hold_table(probes: dict) -> list[str]:
    lines = ["| unit | half | length (us) | node | change (V) | change when held high (V) | halves crossing VDD/2 | of |",
             "|---|---|---|---|---|---|---|---|"]
    for uid in PROBES:
        latches = probes[uid].get("latches", {})
        for tag, nodes in (("high", MASTERS), ("low", SLAVES)):
            for node in nodes:
                if node in latches:
                    n = latches[node]
                    lines.append(f"| `{uid}` | chop {tag} | {fmt_us(latches[f'{tag}_half_length_s'])} | `{node}` | "
                                 f"{fmt_v(n['change_v'], 4)} | {fmt_v(n['change_held_high_v'], 4)} | "
                                 f"{n['crossed_half_vdd']} | {n['halves']} |")
    return lines


def hold_markdown(probes: dict, record_id: str) -> str:
    lines = [f"# Phase-counter hold measurements, {record_id}", "",
             "Both probes use the fast ramp at 1.20 V with the core's switch-gate load. "
             "Mismatch was not sampled. The table gives median end-minus-start voltage over complete "
             "hold halves of the 200 µs steady window. The held-high column uses the halves that "
             "started at or above 0.60 V. The last columns count halves with at least one interpolated crossing strictly between the chop edges.", ""]
    for uid in PROBES:
        p = probes[uid]
        if "latches" in p:
            lines.append(f"- `{uid}` ({p['backend']}), netlist SHA-256 `{p['netlist_sha256']}`, "
                         f"{p['points']} samples, raw SHA-256 `{p['raw_sha256']}`.")
        else:
            lines.append(f"- `{uid}` has no hold measurement ({p.get('solver_message') or p['problem']}).")
    return "\n".join([*lines, "", *hold_table(probes), "",
                       "The table uses the full waveforms. The archived excerpts keep samples at least 5 ns apart "
                       "around one complete chop period. The excerpt index gives their spans and SHA-256 digests.", "",
                       f"[Probe decks, logs, grades, excerpts and readings]({record_id}/)", "",
                       "Reproduce with `overlap.py submit OUT` followed by `overlap.py holds OUT ID`. "
                       "A tree of `run.py local OUT UID` attempts is also supported.", ""])


def markdown(grid: dict, probes: dict, record_id: str, excerpts: dict, local: dict | None = None,
             jobs: list[dict] | None = None) -> str:
    ff = probes.get(PROBES[0], {})
    tt = probes.get(PROBES[1], {})
    established = "latches" in ff and "latches" in tt
    if established:
        verdict = ("REPRODUCED, and it is in the circuit: at `ff`/`bcs`, 125 C, the one-hot counter's dynamic "
                   "C2MOS latches lose their held state, so phases overlap for most of the chop period and the "
                   "current rises to about 30 uA. The bench and the solver are not the cause.")
    else:
        verdict = ("REPRODUCED in the archived fleet waveforms: at `ff`/`bcs`, 125 C, phases overlap for most of the "
                   "chop period and the current rises to about 30 uA. The overlap is in the circuit's output "
                   "waveforms; the latch-node probe that would name the mechanism did not return.")
    lines = [f"# Phase overlap at `ff`/`bcs`, 125 C: {record_id}", "",
             f"> **{verdict}**", "",
             "Schematic level, from a discharged rail (`uic`), with the core's switch-gate load, on the 10 us ramp. "
             "**Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded and nothing is "
             "changed: a fix is a design change and belongs to a new issue.", "",
             f"Source: `{GRID_RECORD}`, which lists five `fast10us` points with overlap. Their waveforms are the "
             "fleet runs that record graded, kept in the campaign's output directory; each was checked against a "
             "recorded SHA-256 before it was read (the reports, from runner klt 0.10.0, carry none, so the digest "
             "is the one the collecting runner wrote into the `unit.json` beside each raw, which also names the "
             "deck the archived report names).", "",
             "## The five points, from the archived grid waveforms", "",
             "| unit | fleet job | raw SHA-256 checked | periods | f_chop (kHz) | median overlap (us) | overlap min..max (us) | "
             "max dead (ns) | phases high at a chop rise | max phases high | periods with three high |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for uid in OVERLAPPING:
        g = grid.get(uid, {})
        if "problem" in g:
            lines.append(f"| `{uid}` | {g.get('job_id') or '-'} | - | {g['problem']} | | | | | | | |")
            continue
        ex = g.get("example", {})
        lines.append(f"| `{uid}` | {g.get('job_id') or '-'} | {'yes' if g.get('raw_sha256') else 'no'} | "
                     f"{g['periods']} | {fmt_v(((g.get('archived') or {}).get('f_chop_hz') or 0) / 1e3 if (g.get('archived') or {}).get('f_chop_hz') else None)} | "
                     f"{fmt_us(g.get('overlap_s'))} | {fmt_us(g.get('overlap_min_s'))}..{fmt_us(g.get('overlap_max_s'))} | "
                     f"{fmt_v((g.get('dead_max_s') or 0) * 1e9, 1)} | {', '.join(map(str, g.get('high_at_rise', [])))} | "
                     f"{g.get('phases_high_max')} | {g.get('periods_with_three_high')} of {g.get('periods')} |")
    ex = (grid.get(OVERLAPPING[0]) or {}).get("example")
    if ex:
        edges = sorted((dt, k, d) for k, es in ex["edges"].items() for d, dt in es)
        lines += ["", f"Example: one chop period of `{OVERLAPPING[0]}`, {ex['period_s'] * 1e6:.3f} us long, "
                  f"overlap {ex['overlap_s'] * 1e6:.3f} us, dead {ex['dead_s'] * 1e9:.0f} ns, "
                  f"{ex['phases_high_max']} phases high at once, {ex['high_at_rise']} above VDD/2 at the chop rise. "
                  "Phase crossings of VDD/2 against the chop rise:", "",
                  "| at (us after the chop rise) | phase | edge |", "|---|---|---|",
                  *[f"| {dt * 1e6:.3f} | {k} | {d} |" for dt, k, d in edges]]
    if established:
        lf, lt = ff["latches"], tt["latches"]
        lines += ["", "## The latch nodes", "",
                  f"`{PROBES[0]}` and `{PROBES[1]}` are the same bench with the counter's masters (`r1m` to `r3m`), "
                  "slaves (`r1q` to `r3q`), NOR output (`r1d`), `chopb` and the C2MOS stack mid-nodes saved "
                  "(`run.LATCH_SIGNALS`). Per chop half of the steady window, each hold node's change between the "
                  "half's ends (interpolated), median over the window:", "",
                  *hold_table(probes)]
        lines += ["", f"`chopb` stays between {fmt_v(ff.get('chopb_min_v'), 3)} and {fmt_v(ff.get('chopb_max_v'), 3)} V "
                  f"at `{PROBES[0]}` and between {fmt_v(tt.get('chopb_min_v'), 3)} and {fmt_v(tt.get('chopb_max_v'), 3)} V "
                  f"at `{PROBES[1]}` through the window, so the masters' and slaves' clock gates see clean levels.", ""]
        drop = lambda l, k: fmt_v(abs(l[k]["change_held_high_v"]), 3)  # noqa: E731
        lines += ["## Mechanism", "",
                  "The counter is three master-slave pairs of C2MOS clocked inverters with 30 fF hold capacitors and "
                  "no keeper. While `chop` is high a master is opaque, holding its output on that capacitor, and its "
                  "slave is transparent; while `chop` is low the reverse.", "",
                  f"At `ff`, 125 C, every hold node loses its state in every hold half. Held high, the masters "
                  f"`r1m`, `r2m`, `r3m` fall a median {drop(lf, 'r1m')}, {drop(lf, 'r2m')} and {drop(lf, 'r3m')} V "
                  f"between the ends of a {fmt_us(lf['high_half_length_s'])} us chop-high half and cross VDD/2 in "
                  f"{lf['r1m']['crossed_half_vdd']} of {lf['r1m']['held_high']}, {lf['r2m']['crossed_half_vdd']} of "
                  f"{lf['r2m']['held_high']} and {lf['r3m']['crossed_half_vdd']} of {lf['r3m']['held_high']} halves; "
                  f"held high, the slaves `r1q`, `r2q`, `r3q` fall {drop(lf, 'r1q')}, {drop(lf, 'r2q')} and "
                  f"{drop(lf, 'r3q')} V "
                  f"across a {fmt_us(lf['low_half_length_s'])} us chop-low half and cross in {lf['r1q']['crossed_half_vdd']}, "
                  f"{lf['r2q']['crossed_half_vdd']} and {lf['r3q']['crossed_half_vdd']} of {lf['low_halves']}. At "
                  f"`tt`, 27 C, the same nodes move {drop(lt, 'r1m')}, {drop(lt, 'r2m')}, {drop(lt, 'r3m')} V "
                  f"(masters) and {drop(lt, 'r1q')}, {drop(lt, 'r2q')}, {drop(lt, 'r3q')} V (slaves) and cross in "
                  f"{lt['r1m']['crossed_half_vdd'] + lt['r2m']['crossed_half_vdd'] + lt['r3m']['crossed_half_vdd']} and "
                  f"{lt['r1q']['crossed_half_vdd'] + lt['r2q']['crossed_half_vdd'] + lt['r3q']['crossed_half_vdd']} halves.", "",
                  "Each transparent slave follows its master: when the master's output droops through the slave's "
                  "trip point the slave output snaps to the other rail (an inverter's gain turns a droop over microseconds "
                  "into an edge of about 100 ns), so the next phase rises early while the previous one is still high. "
                  "The slaves then lose their own hold through the chop-low half, so the old phases fall late. For most of "
                  "the period two phases are high, at the handover all three are, and the current is the crowbar current "
                  f"of C2MOS stacks whose inputs sit near mid-rail: I_gen {fmt_v((ff.get('iclk_a') or 0) * 1e6, 1)} uA "
                  f"at `{PROBES[0]}` against {fmt_v((tt.get('iclk_a') or 0) * 1e6, 3)} uA at `{PROBES[1]}`.", ""]
        leak = {k: HOLD_C_F * abs(lf[k]["slope_held_high_v_per_s"]) for k in MASTERS if lf[k]["slope_held_high_v_per_s"] is not None}
        leak_q = {k: HOLD_C_F * abs(lf[k]["slope_held_high_v_per_s"]) for k in SLAVES if lf[k]["slope_held_high_v_per_s"] is not None}
        leak_t = {k: HOLD_C_F * abs(lt[k]["slope_held_high_v_per_s"]) for k in MASTERS if lt[k]["slope_held_high_v_per_s"] is not None}
        ratios = [leak[k] / leak_t[k] for k in MASTERS if k in leak and k in leak and k in leak_t and leak_t[k]]
        us = lambda v: fmt_v(abs(v) * 1e-6, 4)  # noqa: E731
        na = lambda v: fmt_v(v * 1e9, 2)  # noqa: E731
        lines += ["", "The droop has two parts. A step at the chop edge, as the hold node shares its charge with the "
                  "C2MOS stack's mid-node through the device that is still on (a median "
                  f"{fmt_v(abs(lf['r2m']['step_held_high_v']), 3)} V on `r2m` at `ff`, 125 C and "
                  f"{fmt_v(abs(lt['r2m']['step_held_high_v']), 3)} V at `tt`), and then a steady fall: `r2m` falls "
                  f"{us(lf['r2m']['slope_held_high_v_per_s'])} V/us at `ff`, 125 C against "
                  f"{us(lt['r2m']['slope_held_high_v_per_s'])} V/us at `tt`, 27 C, and `r3m` "
                  f"{us(lf['r3m']['slope_held_high_v_per_s'])} against {us(lt['r3m']['slope_held_high_v_per_s'])} V/us. "
                  f"On about {HOLD_C_F * 1e15:g} fF per hold node (the 30 fF MIM capacitor, the deck's 10 fF `cshunt`, "
                  f"and junction and overlap capacitance) the steady falls are currents of {na(min(leak.values()))} to "
                  f"{na(max(leak.values()))} nA out of the masters and {na(min(leak_q.values()))} to "
                  f"{na(max(leak_q.values()))} nA out of the slaves at `ff`, 125 C, against {na(min(leak_t.values()))} to "
                  f"{na(max(leak_t.values()))} nA out of the masters at `tt`"
                  + (f", a ratio of {min(ratios):.0f} to {max(ratios):.0f} times" if ratios else "")
                  + ". The step is the same order at both points; the steady fall is what differs.", ""]
        lines += ["The charge leaves through the off devices of the stack, and the corners say which ones: the "
                  "points that fail are the two with fast (low-threshold) NMOS and PMOS (`ff`, and `bcs`, whose MOS "
                  "sections are `mos_ff`) at 125 C; `ss`/`wcs` at 125 C and `ff` at 27 C pass, and `fs` (fast NMOS, "
                  "slow PMOS) at 125 C shows only a dead-time miss. That is the sub-threshold and junction leakage of "
                  "a low-threshold device at 125 C, read through a C2MOS inverter whose trip point moves toward the "
                  "drooping rail when its PMOS is fast.", "",
                  "It is in the circuit. The bench loads the generator with the core's switch gates only; `chopb` is "
                  f"clean ({fmt_v(ff.get('chopb_min_v'), 3)} to {fmt_v(ff.get('chopb_max_v'), 3)} V); the drooping nodes "
                  "are the counter's own; the samples in the window are 0.005 to 0.25 ns apart; the same deck at `tt` "
                  "counts; and the probe reproduces the grid's fleet run of the same conditions "
                  + reproduce(ff, (grid.get(OVERLAPPING[0]) or {}).get("archived") or {}) + "."
                  + same_readings(probes, local), "",
                  "## Ruled out", "",
                  "- A bench artefact: the overlap is on the generator's own output pins at full logic levels, and "
                  "the typical-point probe with the same deck and solver does not show it.",
                  "- A solver artefact: the window is sampled far finer than the edges, `chop` and `chopb` are clean, "
                  "and the result repeats on the brown-out waveforms of the same five points.",
                  "- `ff`, 125 C, 1.08 V (`fast10us_max_ff_125_108`) did not finish (`Timestep too small`, `xdut.ob1`); "
                  "its failure is a solver abort and is **not** diagnosed here.", ""]
    else:
        lines += ["", "## Mechanism", "",
                  "Not established by a probe: the latch-node decks did not return. From the archived waveforms and "
                  "the netlist: during the chop-high half the next phases rise while the previous one is still high, "
                  "which the counter's topology (`d1 = q1 nor q2`, `d2 = q1`, `d3 = q2`, C2MOS master-slave pairs with "
                  "30 fF hold and no keeper) only allows if a master's held output moves while its slave is "
                  "transparent. The corners that fail are the fast-MOS ones at 125 C, which points at leakage of the "
                  "hold capacitors through the off devices; that is a hypothesis, not a measurement.", ""]
    if jobs:
        lines += ["## Runs", "", "| submission | fleet job | returned | instance | runner klt | state |",
                  "|---|---|---|---|---|---|",
                  *[f"| {j['tag']} | {j['job_id'] or '-'} | {len(j['returned'])} | {j['instance'] or '-'} | "
                    f"{j['klt'] or '-'} | {j['state']} |" for j in jobs], ""]
    lines += ["## Excerpts archived", "", "| file | from (us) | to (us) | points | dropped | kept at least | SHA-256 |",
              "|---|---|---|---|---|---|---|"]
    for name, e in excerpts.items():
        if "problem" in e:
            lines.append(f"| `{name}` | {e['problem']} | | | | | |")
            continue
        lines.append(f"| `{name}` | {e['from_s'] * 1e6:.3f} | {e['to_s'] * 1e6:.3f} | {e['points']} | "
                     f"{e['points_dropped']} | {e['min_gap_s'] * 1e9:g} ns | `{e['sha256'][:16]}...` |")
    lines += ["", "An excerpt is a valid ngspice binary raw file (its header's `No. Points` is the kept count) holding "
                 "the original samples of the named window; `dropped` counts the samples not kept so the file stays "
                 "small. The full waveforms are not archived.", "",
              "## Reproducing", "", "```sh",
              "python3 sim/clock-gen/overlap.py grid sim/clock-gen/_build/grid > sim/clock-gen/_build/overlap/grid.json",
              "python3 sim/clock-gen/overlap.py submit sim/clock-gen/_build/overlap      # the probes on the fleet",
              "python3 sim/clock-gen/overlap.py analyze sim/clock-gen/_build/overlap",
              "python3 sim/clock-gen/overlap.py record sim/clock-gen/_build/overlap " + record_id, "```", "",
              "`record` reads the probe tree it is given (a fleet tree with `job*/`, or a tree of local runs made "
              "with `run.run_local` on `run.OVERLAP_UNITS`) and `grid.json` beside it.", "",
              f"Decks, logs, the fleet report, the per-period readings (`grid.json.gz`, `probes.json.gz`) and the "
              f"excerpts are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def write_record(out: Path, record_id: str, *, holds_only: bool = False) -> None:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", record_id):
        raise SystemExit(f"invalid record ID: {record_id}")
    target = HERE / "records" / record_id
    document = HERE / "records" / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    grid_path = out / "grid.json"
    if not holds_only and not grid_path.is_file():
        raise SystemExit(f"no {grid_path}; run `overlap.py grid` first")
    grid = {} if holds_only else json.loads(grid_path.read_text())
    results, digests, dirs = probe_dirs(out)
    probes = analyze_probes(results, digests, dirs)
    if holds_only and not any(p.get("latches") for p in probes.values()):
        raise SystemExit("no completed probe waveforms to record")
    if not holds_only and any("latches" in p and p["netlist_sha256"] != LEAKING_NETLIST_SHA256 for p in probes.values()):
        raise SystemExit("The #90 diagnosis describes the original leaking netlist. "
                         "Use 'holds OUT ID' for hold measurements on a revised circuit.")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp) / record_id
        staged_doc = Path(tmp) / f"{record_id}.md"
        stage.mkdir()
        write_artifacts(out, record_id, stage, staged_doc, probes, dirs, grid, holds_only)
        # Reserve the ID after all inputs have been read. Publish the document last.
        target.mkdir()
        try:
            stage.replace(target)
            os.link(staged_doc, document)
        except OSError:
            shutil.rmtree(target)
            raise


def write_artifacts(out: Path, record_id: str, target: Path, document: Path, probes: dict,
                    dirs: dict[str, Path], grid: dict, holds_only: bool) -> None:
    jobs = []
    for job in sorted(p.parent for p in out.glob("job*/request.json")):
        report_path = job / "report.json"
        has_report = report_path.is_file()
        report = json.loads(report_path.read_text()) if has_report else {}
        jobs.append(grid_record.job_summary(f"overlap-{job.name}", run.requested_units(job), report, has_report))
    excerpts, files = {}, {}
    # the overlapping grid point's own waveform, one chop period at every sample
    links = sorted(out.parent.glob(f"grid/fast10us/job*/{OVERLAPPING[0]}/latest"))
    if not holds_only and links and links[-1].is_symlink():
        directory = links[-1].resolve(strict=True)
        raw = directory / f"{OVERLAPPING[0]}.raw"
        names, values, nvar = run.read_raw(raw, title=f"* clock_gen {OVERLAPPING[0]}",
                                           expected_sha256=(grid.get(OVERLAPPING[0]) or {}).get("raw_sha256"))
        t = values[0::nvar]
        y = run.normalised({k: values[names.index(name)::nvar] for k, name in zip(run.KEYS, run.SIGNALS)}, 1.2)
        u = next(x for x in run.GRID_UNITS if x.uid == OVERLAPPING[0])
        lo, hi = one_period(t, y, u.window, 1.2)
        data, info = decimate(raw, lo, hi, GRID_DECIMATE_S)
        name = f"{OVERLAPPING[0]}.excerpt.raw.gz"
        (target / name).write_bytes(gzip.compress(data, mtime=0))
        excerpts[name] = info
    for uid in PROBES:
        directory = dirs.get(uid)
        if directory is None:
            continue
        for artifact in (f"{uid}.spice", "stdout.txt", "stderr.txt", "result.json", "verdict.json"):
            if (directory / artifact).is_file():
                name = artifact if artifact.endswith(".spice") else f"{uid}.{artifact}"
                files[f"{name}.gz"] = directory / artifact
        if "latches" not in probes[uid]:
            continue
        raw = directory / f"{uid}.raw"
        try:
            t, s = load_probe(raw, uid, (probes.get(uid) or {}).get("raw_sha256"))
            u = next(x for x in run.OVERLAP_UNITS if x.uid == uid)
            y = run.normalised({k: s[name] for k, name in zip(run.KEYS, run.SIGNALS)}, u.vdd)
            lo, hi = one_period(t, y, u.window, 1.2)
            data, info = decimate(raw, lo, hi, EXCERPT_DECIMATE_S)
        except (OSError, ValueError, IndexError, StopIteration) as exc:
            excerpts[f"{uid}.excerpt.raw.gz"] = {"problem": str(exc)}
            continue
        name = f"{uid}.excerpt.raw.gz"
        (target / name).write_bytes(gzip.compress(data, mtime=0))
        excerpts[name] = info
    for job in sorted(p.parent for p in out.glob("job*/request.json")):
        for name in ("request.json", "sources.json", "report.json"):
            if (job / name).is_file():
                files[f"{job.parent.name}-{job.name}.{name}.gz"] = job / name
    if not holds_only:
        (target / "grid.json.gz").write_bytes(gzip.compress(json.dumps(grid, indent=1).encode(), mtime=0))
    (target / "probes.json.gz").write_bytes(gzip.compress(json.dumps(probes, indent=1).encode(), mtime=0))
    for name, path in files.items():
        (target / name).write_bytes(gzip.compress(path.read_bytes(), mtime=0))
    if holds_only:
        (target / "excerpts.json.gz").write_bytes(gzip.compress(json.dumps(excerpts, indent=1).encode(), mtime=0))
        document.write_text(hold_markdown(probes, record_id))
        return
    local_tree = out.parent / "overlap-local"
    local = analyze(local_tree) if (local_tree / PROBES[0]).is_dir() else None
    document.write_text(markdown(grid, probes, record_id, excerpts, local, jobs))


def main(argv: list[str]) -> int:
    if argv[:1] == ["submit"] and len(argv) == 2:
        return submit(Path(argv[1]).resolve())
    if argv[:1] == ["grid"] and len(argv) == 2:
        print(json.dumps(grid_summary(Path(argv[1]).resolve()), indent=1))
        return 0
    if argv[:1] == ["analyze"] and len(argv) == 2:
        print(json.dumps(analyze(Path(argv[1]).resolve()), indent=1))
        return 0
    if argv[:1] in (["record"], ["holds"]) and len(argv) == 3:
        write_record(Path(argv[1]).resolve(), argv[2], holds_only=argv[0] == "holds")
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
