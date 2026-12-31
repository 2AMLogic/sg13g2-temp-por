#!/usr/bin/env python3
"""Append-only record of the clock_gen grid (issue #90).

    python3 sim/clock-gen/grid.py record OUT ID

writes `records/ID.md` and `records/ID/`: displayed units (`units.json.gz`),
all collected retry grades when present (`retries.json.gz`),
the decks and simulator logs (`decks.tar.gz`, `logs.tar.gz`) and each job's
request, sources and fleet report. A grid point with no passing result is
listed with its reason and is not a pass. No spec row is graded.
"""

from __future__ import annotations

import gzip
import importlib.util
import io
import json
import re
import tarfile
from collections import defaultdict
from collections.abc import Mapping
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_grid_record", HERE / "run.py")

# The chop frequencies sim/temp-core/records/2026-12-28-tt-chop-sweep-pinned.md
# drove the core at (tt, 1.20 V, -40/27/125 C, first-cut core netlist).
TESTED_CHOP_HZ = (100e3, 400e3)
TESTED_RECORD = "sim/temp-core/records/2026-12-28-tt-chop-sweep-pinned.md"
TT_RECORD = "2026-12-28-tt-three-waveforms"
WAVES = ("fast10us", "brownout", "slow100ms")


def num(x, scale=1.0, digits=2) -> str:
    return "-" if x is None else f"{x * scale:.{digits}f}"


def worst(r: dict, kind: str):
    values = [h.get(k) for h in (r.get("timing") or {}).values()
              for k in (f"worst_{kind}_s", f"observed_{kind}_s")]
    return max((v for v in values if v is not None), default=None)


def began(r: dict, key: str) -> str:
    s = r.get(key) or {}
    return num(s["startup_s"], 1e6) if s.get("pass") else "not valid"


def timing_misses(r: dict) -> list[dict]:
    return [m for m in r.get("misses", []) if m["what"] in ("overlap", "dead_time")]


def timing_text(r: dict) -> str:
    return ", ".join(sorted({f"{m['what']} {m['value_s'] * 1e9:.2f} ns" for m in timing_misses(r)}))


def reason(r: dict) -> str:
    if r.get("collected") is False:
        return "fleet unit returned, grade not collected"
    if not r.get("completed"):
        return f"did not finish: {r.get('solver_message') or (r.get('problems') or ['unknown'])[0]}"
    first = (r.get("problems") or ["no passing grade"])[0]
    timing = timing_text(r)
    return f"{first}; {timing}" if timing else first


def incomplete_handover(r: dict) -> bool:
    """The counting problems consist entirely of unresolved transitions."""
    problems = r.get("problems") or []
    return (bool(r.get("completed")) and not r.get("pass") and bool(problems)
            and len(problems) == r.get("n_problems")
            and all(p.startswith("no resolved handover for ") for p in problems))


def missing_reason(uid: str, jobs: list[dict], ambiguous: dict[str, list[str]]) -> str:
    if uid in ambiguous:
        return f"ambiguous retry order ({', '.join(ambiguous[uid])})"
    if any(uid in j["returned"] for j in jobs):
        return "fleet unit returned, grade not collected"
    if any(uid in j["requested"] for j in jobs):
        return "requested, no fleet unit returned"
    return "not requested"


def table(wave: str, results: dict, ambiguous: dict[str, list[str]]) -> list[str]:
    brown = wave == "brownout"
    lines = ["| corner | T (C) | VDD (V) | counting | f_osc (kHz) | f_chop (kHz) | startup (us) | "
             + ("recovery (us) | " if brown else "")
             + "I_gen (uA) | overlap (ns) | dead (ns) | timing misses |",
             "|" + "---|" * (12 if brown else 11)]
    for u in run.grid_units(wave):
        r = results.get(u.uid)
        head = [u.corner, str(u.temp), f"{u.vdd:.2f}"]
        if r is None:
            cells = head + ["AMBIGUOUS RETRY" if u.uid in ambiguous else "NO RESULT"] + ["-"] * (8 if brown else 7)
        else:
            cells = head + ["yes" if r.get("pass") else "**no**", num(r.get("f_osc_hz"), 1e-3),
                            num(r.get("f_chop_hz"), 1e-3), began(r, "startup"),
                            *([began(r, "recovery")] if brown else []), num(r.get("iclk_a"), 1e6, 3),
                            num(worst(r, "overlap"), 1e9), num(worst(r, "dead"), 1e9),
                            (timing_text(r) or "none seen") if r.get("completed") else "-"]
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def span(values, scale=1.0, digits=2) -> str:
    values = [v for v in values if v is not None]
    return f"{min(values) * scale:.{digits}f} to {max(values) * scale:.{digits}f}" if values else "-"


def summary(wave: str, results: dict, jobs: list[dict], ambiguous: dict[str, list[str]]) -> list[str]:
    units = run.grid_units(wave)
    got = [results[u.uid] for u in units if u.uid in results]
    done = [r for r in got if r.get("completed")]
    passed = [r for r in done if r.get("pass")]
    freq = [r.get("f_chop_hz") for r in done]
    inside = [f for f in freq if f is not None and TESTED_CHOP_HZ[0] <= f <= TESTED_CHOP_HZ[1]]
    timing = [r for r in done if timing_misses(r)]
    at_budget = [(u, results[u.uid]) for u in units
                 if (u.temp, u.vdd) == (run.TEMP, run.VDD) and results.get(u.uid, {}).get("iclk_a") is not None]
    over = [u.corner for u, r in at_budget if r["iclk_a"] > run.CURRENT_BUDGET_A]
    lines = [f"- Points: {len(units)}. With a result: {len(got)}. Reached the stop time: {len(done)}. "
             f"**Met the counting conditions: {len(passed)}.** Points with a timing-limit miss: {len(timing)}.",
             f"- f_chop: {span(freq, 1e-3)} kHz. f_osc: {span([r.get('f_osc_hz') for r in done], 1e-3)} kHz.",
             f"- Startup after the rail (passing points): "
             f"{span([(r.get('startup') or {}).get('startup_s') for r in passed], 1e6)} us.",
             f"- I_gen over all finished points: {span([r.get('iclk_a') for r in done], 1e6, 3)} uA.",
             f"- **Current against the 1.0 uA budget** (27 C, 1.20 V, {len(at_budget)} of 11 corners "
             f"measured): {span([r['iclk_a'] for _, r in at_budget], 1e6, 3)} uA; over at "
             f"{len(over)} ({', '.join(over) or 'none'}).",
             f"- **Against the #89 range** (chop {TESTED_CHOP_HZ[0] / 1e3:g} to {TESTED_CHOP_HZ[1] / 1e3:g} kHz): "
             f"{len(inside)} of {len(units)} points are inside it, {len([f for f in freq if f is not None]) - len(inside)} "
             f"outside, {len(units) - len([f for f in freq if f is not None])} have no frequency."]
    short = [r for r in done if incomplete_handover(r)]
    if short:
        dead = sum(any(m["what"] == "dead_time" for m in timing_misses(r)) for r in short)
        any_miss = sum(bool(timing_misses(r)) for r in short)
        observed = f"Of these points, {dead} had observed dead time above {run.DEAD_MAX_S * 1e9:g} ns."
        if any_miss != dead:
            observed += f" The total with any timing-limit miss was {any_miss}."
        lines.append(f"- Incomplete handover coverage accounts for {len(short)} counting non-passes. The "
                     f"{run.TIMING_S * 1e6:g} us fine-sampled window did not resolve all three transitions "
                     f"at these frequencies ({span([r.get('f_chop_hz') for r in short], 1e-3)} kHz). {observed}")
    if wave == "brownout":
        rec = [r for r in done if (r.get("recovery") or {}).get("pass")]
        lines.append(f"- Recovery after the dip: valid at {len(rec)} of {len(units)} points, "
                     f"{span([r['recovery']['startup_s'] for r in rec], 1e6)} us after VDD is back.")
    failed = [(u, results.get(u.uid)) for u in units if not results.get(u.uid, {}).get("pass")]
    if failed:
        lines += ["", "Points that are not a pass:", ""]
        lines += [f"- `{u.uid}`: {reason(r) if r else missing_reason(u.uid, jobs, ambiguous)}" for u, r in failed]
    return lines


INPUT_LABELS = {
    "netlist_sha256": "Generator `design/clock_gen.spice` SHA-256",
    "core_netlist_sha256": "Core netlist `design/ptat_ctat_core.spice` SHA-256 (load sizes)",
    "load_sha256": "Switch-gate load SHA-256",
    "solver": "Deck `.options`",
}


def input_summary(attempts: list[dict]) -> list[str]:
    lines = []
    for field, label in INPUT_LABELS.items():
        groups = defaultdict(list)
        for attempt in attempts:
            groups[attempt.get(field)].append(attempt)
        if not groups:
            lines.append(f"- {label} unavailable.")
        elif len(groups) == 1 and None not in groups:
            lines.append(f"- {label} `{next(iter(groups))}`.")
        else:
            lines.append(f"- {label} varies across collected attempts or is missing.")
            for value, group in sorted(groups.items(), key=lambda item: item[0] or ""):
                units = ", ".join(f"`{r['attempt']}/{r['uid']}`" for r in group)
                lines.append(f"  - " + (f"`{value}`" if value else "Unavailable") + f" at {units}.")
    return lines


def no_waveform_results(wave: str, jobs: list[dict]) -> str:
    uids = {u.uid for u in run.grid_units(wave)}
    returned = uids.intersection(uid for job in jobs for uid in job["returned"])
    requested = uids.intersection(uid for job in jobs for uid in job["requested"])
    if returned:
        return f"Fleet units returned for {len(returned)} of 99 points. Grades remain uncollected."
    if requested:
        return f"Requested {len(requested)} of 99 points. No fleet unit returned."
    return "No grid units were requested."


# ngspice messages that mean the solver itself gave up. A run cut short by a
# time budget, or with no message, is a coverage gap.
SOLVER_FAILURES = ("timestep too small", "singular matrix", "iteration limit", "doanalyses")


def solver_failed(r: dict) -> bool:
    message = (r.get("solver_message") or "").lower()
    return not r.get("completed") and any(word in message for word in SOLVER_FAILURES)


def compare_counting(before: dict, after: dict) -> list[str]:
    lines = []
    for wave in ("fast10us", "brownout"):
        grid = [u.uid for u in run.grid_units(wave)]
        # Like for like: only points graded on both sides are compared. A point either
        # side lacks is missing coverage, neither a pass nor a non-pass.
        now_graded, was_graded = ([uid for uid in grid if uid in g and g[uid].get("collected") is not False]
                                  for g in (after, before))
        uids = [uid for uid in now_graded if uid in was_graded]
        passed_now = {uid for uid in now_graded if after[uid].get("pass")}
        passed_then = {uid for uid in was_graded if before[uid].get("pass")}
        coverage = (f"This run graded {len(now_graded)} of {len(grid)} points ({len(passed_now)} passed "
                    f"counting) and the baseline {len(was_graded)} of {len(grid)} ({len(passed_then)} passed).")
        if not uids:
            lines += [f"**`{wave}`**: no point is graded on both sides, so no comparison is made. {coverage}", ""]
            continue
        old = [uid for uid in uids if uid in passed_then]
        new = passed_now.intersection(uids)
        lost = [uid for uid in old if uid not in new]
        if len(uids) < len(grid):
            lead = (f"**`{wave}`**: partial coverage. {coverage} Graded on both: {len(uids)}. "
                    f"On those only, counting went from {len(old)} to {len(new)} of {len(uids)}. "
                    f"Baseline passes not graded now: {len(passed_then.difference(now_graded))}. "
                    f"New passes not graded on the baseline: {len(passed_now.difference(was_graded))}.")
        else:
            lead = (f"**`{wave}`** went from {len(old)} of {len(grid)} to {len(new)} of {len(grid)} "
                    "meeting the counting conditions.")
        lines += [f"{lead} Previously passing points without a new pass: {len(lost)}.", ""]
        for uid in lost:
            lines.append(f"- `{uid}`: {reason(after[uid])}")
        if lost:
            lines.append("")
        stopped = [uid for uid in uids if before.get(uid, {}).get("completed")
                   and not after.get(uid, {}).get("completed")]
        aborted = [uid for uid in stopped if solver_failed(after.get(uid, {}))]
        gaps = [uid for uid in stopped if uid not in aborted]
        for found, label, heading in (
                (aborted, "convergence loss", "Points that reached their stop time before and fail in the solver now"),
                (gaps, "coverage gap",
                 "Points that reached their stop time before with no finished run or solver failure now")):
            lines += [f"{heading}: {len(found)}.", ""]
            for uid in found:
                then = "passed counting" if before[uid].get("pass") else "failed: " + reason(before[uid])
                now = reason(after[uid])
                lines.append(f"- `{uid}`: {label}. Now: {now}. Baseline finished and {then}")
            if found:
                lines.append("")
        both = [uid for uid in uids if before.get(uid, {}).get("completed")
                and after.get(uid, {}).get("completed")]
        for kind, label in (("overlap", "overlap"), ("dead_time", "dead-time")):
            was, now_ = (sum(any(m["what"] == kind for m in g[uid].get("misses", [])) for uid in both)
                         for g in (before, after))
            lines.append(f"Of {len(both)} points finished in both, {was} had a {label} miss before and {now_} have one now.")
        lines.append("")
    return lines


def full_window_timing(results: dict, jobs: list[dict], ambiguous: dict) -> list[str]:
    requested = {uid for job in jobs for uid in job["requested"]}
    units = [u for u in run.FULL_WINDOW_UNITS if u.uid in requested or u.uid in results]
    if not units:
        return []
    lines = ["## Hot-corner timing across each steady window", "",
             "These supplementary runs use a 0.5 ns maximum step. The grid totals use the original "
             "20 ns decks. Overlap and dead time are the larger of the resolved-handover and "
             "whole-window observations. The limits are 1 ns and 5 ns respectively.", "",
             "| unit | counting | window | fully resolved | max gap (ns) | overlap (ns) | dead (ns) | timing misses | wall (s) | raw bytes |",
             "|---|---|---|---|---:|---:|---:|---|---:|---:|"]
    notes = []
    for u in units:
        r = results.get(u.uid, {})
        if not r.get("pass"):
            notes.append(f"- `{u.uid}` — {reason(r) if r else missing_reason(u.uid, jobs, ambiguous)}")
        counting = ("yes" if r.get("pass") else "no") if r else "ungraded"
        for window in u.windows:
            h = (r.get("timing") or {}).get(window, {})
            measured = {"timing": {window: h}}
            resolved = {True: "yes", False: "no", None: "—"}[h.get("window_resolved")]
            misses = ", ".join(m["what"] for m in run.timing_misses(h))
            cells = [f"`{u.uid}`", counting, window, resolved,
                     num(h.get("window_max_gap_s"), 1e9, 3), num(worst(measured, "overlap"), 1e9, 3),
                     num(worst(measured, "dead"), 1e9, 3), (misses or "none observed") if h else "—",
                     num(r.get("wall_s"), digits=1),
                     str(r.get("raw_bytes", "—"))]
            lines.append("| " + " | ".join(cells) + " |")
    return [*lines, "", *notes, ""]


def markdown(results: dict, record_id: str, jobs: list[dict],
             retries: dict[str, list[dict]] | None = None,
             ambiguous: dict[str, list[str]] | None = None) -> str:
    retries, ambiguous = retries or {}, ambiguous or {}
    attempts = [r for uid, r in results.items() if uid not in retries]
    attempts.extend(r for group in retries.values() for r in group if r.get("collected") is not False)
    waves = [w for w in WAVES if any(u.uid in results or u.uid in ambiguous for u in run.grid_units(w))]
    counts = "; ".join(f"`{w}` {sum(bool(results.get(u.uid, {}).get('pass')) for u in run.grid_units(w))} of 99"
                       for w in waves) or "none measured"
    missing = [w for w in WAVES if w not in waves]
    lines = [f"# Clock generator over the 99-point grid, {record_id}", "",
             f"> **Points meeting the counting conditions: {counts}."
             + (f" No collected grades: {', '.join(f'`{w}`' for w in missing)}." if missing else "") + "**", "",
             "Schematic level, from a discharged rail (`uic`; no external clock, reset, `.ic`, `.nodeset` "
             "or forced bias), with the core's switch-gate load. **Mismatch was not sampled** and there are "
             "no layout parasitics. No spec row or bound is graded.", "",
             *input_summary(attempts), "",
             "## Conditions, written down before the runs (`sim/clock-gen/run.py`)", "",
             f"- Corners {', '.join(run.grid_corners())} x {', '.join(map(str, run.GRID_TEMPS))} C x "
             f"{', '.join(f'{v:.2f}' for v in run.GRID_SUPPLIES)} V = 99 points per waveform.",
             f"- Maximum step {run.STEPS['max'] * 1e9:g} ns only: **no half-step convergence run on the grid** "
             f"(at `tt` the #88 record found dead time moving by more than its tolerance).",
             f"- Steady window {run.GRID_HOLD_S * 1e6:g} us (the #88 units used {run.HOLD_S * 1e3:g} ms).",
             "- Logic thresholds scale with VDD/1.2. Ramps keep the 1.20 V slew rate (10 us x VDD/1.2). "
             "Brown-out: 100 ns fall to 0.30 V, 100 us there, return at 0.12 V/us, at every supply.",
             f"- Counting, startup and handover rules are those of record `{TT_RECORD}`, unchanged, "
             f"including the idle limits (two **nominal** periods) and overlap <= {run.OVERLAP_MAX_S * 1e9:g} ns, "
             f"dead time <= {run.DEAD_MAX_S * 1e9:g} ns. Handovers are resolved at a "
             f"{run.TIMING_TICK_S['max'] * 1e9:g} ns tick over the last {run.TIMING_S * 1e6:g} us of each window; "
             "`overlap` and `dead` are the worst of those and of what the whole window's samples show "
             "(a lower bound there).", "",
             "The fine-tick stretch was not rescaled for slow corners; see the notes under each waveform.", "",
            "## #89 range", "",
             f"`{TESTED_RECORD}` drove the core at chop 100 to 400 kHz, `tt`, 1.20 V, -40/27/125 C, on the "
             "**first-cut** core netlist `0f9621e9...`. It is **not measured** on the netlist above, so "
             "lying inside that range does not show the current core works at that frequency.", ""]
    for w in WAVES:
        lines += [f"## `{w}`", ""]
        if w in waves:
            lines += [*summary(w, results, jobs, ambiguous), "", *table(w, results, ambiguous), ""]
        else:
            lines += [no_waveform_results(w, jobs), ""]
            if w == "slow100ms":
                lines += [f"In the separate `tt`, 27 C, 1.20 V record `{TT_RECORD}`, the 100 ms transient "
                          "aborted before reaching the rail at both steps: `Timestep too small` at "
                          "42.49 ms (100 ns step, node `xdut.ro2`) and at 50.80 ms (50 ns, node `xdut.oscb`).", ""]
    lines += full_window_timing(results, jobs, ambiguous)
    lines += ["## Runs", "", "| submission | fleet job | returned | instance | runner klt | state |",
              "|---|---|---|---|---|---|"]
    lines += [f"| {j['tag']} | {j['job_id'] or '-'} | {len(j['returned'])} | {j['instance'] or '-'} | "
              f"{j['klt'] or '-'} | {j['state']} |" for j in jobs]
    if retries:
        lines += ["", "When a unit has multiple returned attempts, the table uses the latest recorded "
                  "submission time, including failures. A pending grade leaves the point ungraded. If a submission time is missing "
                  "or the latest time is tied, the unit is marked ambiguous. All collected retry grades are "
                  "in `retries.json.gz` and their decks and logs are grouped by submission.", ""]
        for uid, group in retries.items():
            selected = results.get(uid, {}).get("attempt")
            outcomes = ", ".join(f"`{r['attempt']}` ({'counted' if r.get('pass') else reason(r)})" for r in group)
            lines.append(f"- `{uid}`: {outcomes}. " +
                         (f"Displayed `{selected}`." if selected else "Ambiguous submission order."
                          if uid in ambiguous else "Latest grade pending collection."))
    timing_ids = {uid for job in jobs for uid in job["requested"]}
    timing_commands = []
    for wave in ("fast10us", "brownout"):
        ids = [u.uid for u in run.FULL_WINDOW_UNITS if u.wave == wave and u.uid in timing_ids]
        if ids:
            timing_commands.append(f"python3 sim/clock-gen/grid.py timing sim/clock-gen/_build/grid {wave} "
                                   f"'^({'|'.join(ids)})$'")
    lines += ["", "## Reproducing", "", "```sh",
              *[f"python3 sim/clock-gen/grid.py submit sim/clock-gen/_build/grid {w}" for w in waves],
              *timing_commands,
              "python3 sim/clock-gen/grid.py collect sim/clock-gen/_build/grid", "```", "",
              f"Decks, logs, graded results and fleet reports are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def tar_gz(path: Path, files: Mapping[str, Path | bytes]) -> None:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as tar:
        for name, source in sorted(files.items()):
            data = source if isinstance(source, bytes) else source.read_bytes()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    path.write_bytes(gzip.compress(buffer.getvalue(), mtime=0))


def job_summary(tag: str, requested: list[str], report: dict, has_report: bool) -> dict:
    remote = (report.get("environment") or {}).get("remote") or {}
    returned = [entry["id"] for entry in report.get("units", [])]
    state = (report.get("error") or {}).get("code")
    if not state:
        state = "fleet report returned" if returned else "fleet report returned no units" if has_report else "no fleet report"
    return {"tag": tag, "job_id": remote.get("job_id"), "requested": requested, "returned": returned,
            "instance": remote.get("instance_type"), "klt": remote.get("runner_klt_version"),
            "submitted_at": remote.get("client_submitted_at"), "state": state}


def submission_time(job: dict) -> datetime | None:
    try:
        stamp = datetime.fromisoformat(job.get("submitted_at") or "")
    except ValueError:
        return None
    return stamp if stamp.utcoffset() is not None else None


def select_attempts(attempts: dict[str, list[dict]], jobs: list[dict]) -> tuple[dict, dict, dict]:
    times = {job["tag"]: submission_time(job) for job in jobs}
    returned = defaultdict(list)
    for job in jobs:
        for uid in job["returned"]:
            returned[uid].append(job["tag"])
    results, retries, ambiguous = {}, {}, {}
    for uid, collected in sorted(attempts.items()):
        tags = {r["attempt"] for r in collected}
        group = [*collected, *({"uid": uid, "attempt": tag, "collected": False}
                              for tag in returned[uid] if tag not in tags)]
        if len(group) == 1:
            results[uid] = group[0]
            continue
        retries[uid] = group
        stamps = [times[r["attempt"]] for r in group]
        if None in stamps or stamps.count(max(stamps)) != 1:
            ambiguous[uid] = [r["attempt"] for r in group]
        else:
            latest = group[stamps.index(max(stamps))]
            if latest.get("collected") is not False:
                results[uid] = latest
    return results, retries, ambiguous


def write_record(out: Path, record_id: str, baseline: str | None = None) -> None:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", record_id):
        raise SystemExit(f"invalid record ID: {record_id}")
    target = HERE / "records" / record_id
    document = HERE / "records" / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    attempts, paths, jobs, extra = defaultdict(list), {}, [], {}
    for job in sorted(p.parent for p in out.glob("*/job*/request.json")):
        tag = f"{job.parent.name}-{job.name}"
        # One read per file: the summary must describe the bytes that are archived.
        captured = {name: (job / name).read_bytes()
                    for name in ("request.json", "sources.json", "report.json") if (job / name).is_file()}
        has_report = "report.json" in captured
        report = json.loads(captured["report.json"].decode()) if has_report else {}
        request = json.loads(captured["request.json"].decode()) if "request.json" in captured else {"decks": []}
        requested = [entry["id"] for entry in request["decks"]]
        details = job_summary(tag, requested, report, has_report)
        jobs.append(details)
        extra.update({f"{tag}.{name}.gz": data for name, data in captured.items()})
        for uid, (path, result) in run.completed_attempts(job).items():
            if uid in details["returned"]:
                if result.get("variant") == "fullwindow":
                    raw = path / f"{uid}.raw"
                    if raw.is_file():
                        result["raw_bytes"] = raw.stat().st_size
                attempts[uid].append({**result, "attempt": tag})
                paths[tag, uid] = path
    if not jobs:
        raise SystemExit(f"no submissions under {out}")
    results, retries, ambiguous = select_attempts(attempts, jobs)
    text = markdown(results, record_id, jobs, retries, ambiguous)
    if baseline:
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", baseline):
            raise SystemExit(f"invalid baseline ID: {baseline}")
        previous = json.loads(gzip.decompress((HERE / "records" / baseline / "units.json.gz").read_bytes()))
        text += "\n".join(["", f"## Counting against [`{baseline}`]({baseline}.md)", "",
                           *compare_counting(previous, results)])
    decks, logs = {}, {}
    for (tag, uid), path in paths.items():
        prefix = f"{tag}/" if uid in retries else ""
        deck = path / f"{uid}.spice"
        if deck.is_file():
            decks[prefix + deck.name] = deck
        for name in ("stdout.txt", "stderr.txt"):
            if (path / name).is_file():
                logs[f"{prefix}{uid}.{name}"] = path / name

    target.mkdir(parents=True)
    (target / "units.json.gz").write_bytes(gzip.compress(json.dumps(results).encode(), mtime=0))
    if retries:
        (target / "retries.json.gz").write_bytes(gzip.compress(json.dumps(retries).encode(), mtime=0))
    tar_gz(target / "decks.tar.gz", decks)
    tar_gz(target / "logs.tar.gz", logs)
    for name, data in extra.items():
        (target / name).write_bytes(gzip.compress(data, mtime=0))
    document.write_text(text)
