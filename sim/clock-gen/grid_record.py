#!/usr/bin/env python3
"""Append-only record of the clock_gen grid (issue #90).

    python3 sim/clock-gen/grid.py record OUT ID

writes `records/ID.md` and `records/ID/`: every graded unit (`units.json.gz`),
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


def reason(r: dict) -> str:
    if not r.get("completed"):
        return f"did not finish: {r.get('solver_message')}"
    return (r.get("problems") or ["no passing grade"])[0]


def unsampled_only(r: dict) -> bool:
    """A non-pass whose every problem is a phase transition the fine-tick
    stretch did not contain (or contained once unresolved): the per-period
    counting itself raised nothing."""
    problems = r.get("problems") or []
    return (bool(r.get("completed")) and not r.get("pass") and len(problems) == r.get("n_problems")
            and all(p.startswith("no resolved handover for ") for p in problems))


def table(wave: str, results: dict) -> list[str]:
    brown = wave == "brownout"
    lines = ["| corner | T (C) | VDD (V) | pass | f_osc (kHz) | f_chop (kHz) | startup (us) | "
             + ("recovery (us) | " if brown else "")
             + "I_gen (uA) | overlap (ns) | dead (ns) | timing misses |",
             "|" + "---|" * (12 if brown else 11)]
    for u in run.grid_units(wave):
        r = results.get(u.uid)
        head = [u.corner, str(u.temp), f"{u.vdd:.2f}"]
        if r is None:
            cells = head + ["NO RESULT"] + ["-"] * (8 if brown else 7)
        else:
            misses = ", ".join(sorted({f"{m['what']} {m['value_s'] * 1e9:.2f} ns"
                                       for m in r.get("misses", []) if "value_s" in m})) or "none seen"
            cells = head + ["yes" if r.get("pass") else "**no**", num(r.get("f_osc_hz"), 1e-3),
                            num(r.get("f_chop_hz"), 1e-3), began(r, "startup"),
                            *([began(r, "recovery")] if brown else []), num(r.get("iclk_a"), 1e6, 3),
                            num(worst(r, "overlap"), 1e9), num(worst(r, "dead"), 1e9),
                            misses if r.get("completed") else "-"]
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def span(values, scale=1.0, digits=2) -> str:
    values = [v for v in values if v is not None]
    return f"{min(values) * scale:.{digits}f} to {max(values) * scale:.{digits}f}" if values else "-"


def summary(wave: str, results: dict) -> list[str]:
    units = run.grid_units(wave)
    got = [results[u.uid] for u in units if u.uid in results]
    done = [r for r in got if r.get("completed")]
    passed = [r for r in done if r.get("pass")]
    freq = [r.get("f_chop_hz") for r in done]
    inside = [f for f in freq if f is not None and TESTED_CHOP_HZ[0] <= f <= TESTED_CHOP_HZ[1]]
    timing = [r for r in done if any("value_s" in m for m in r.get("misses", []))]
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
    short = [r for r in done if unsampled_only(r)]
    if short:
        lines.append(f"- {len(short)} of the non-passes raised **only** \"no resolved handover\": every chop period "
                     f"counted, but the last {run.TIMING_S * 1e6:g} us (sized for the nominal period) did not hold all "
                     f"three phase transitions at their chop frequency ({span([r.get('f_chop_hz') for r in short], 1e-3)} "
                     "kHz). Their handover timing is not measured. The declared rule is kept, so they are not a pass.")
    if wave == "brownout":
        rec = [r for r in done if (r.get("recovery") or {}).get("pass")]
        lines.append(f"- Recovery after the dip: valid at {len(rec)} of {len(units)} points, "
                     f"{span([r['recovery']['startup_s'] for r in rec], 1e6)} us after VDD is back.")
    failed = [(u, results.get(u.uid)) for u in units if not results.get(u.uid, {}).get("pass")]
    if failed:
        lines += ["", "Points that are not a pass:", ""]
        lines += [f"- `{u.uid}`: {reason(r) if r else 'not run: no job holding it returned (see Runs)'}" for u, r in failed]
    return lines


def markdown(results: dict, record_id: str, jobs: list[dict], refused: list[str] = ()) -> str:
    waves = [w for w in WAVES if any(u.uid in results for u in run.grid_units(w))]
    counts = "; ".join(f"`{w}` {sum(bool(results.get(u.uid, {}).get('pass')) for u in run.grid_units(w))} of 99"
                       for w in waves)
    not_run = [w for w in WAVES if w not in waves]
    lines = [f"# Clock generator over the 99-point grid, {record_id}", "",
             f"> **Points meeting the counting conditions: {counts}."
             + (f" Not run over the grid: {', '.join(f'`{w}`' for w in not_run)}." if not_run else "") + "**", "",
             "Schematic level, from a discharged rail (`uic`; no external clock, reset, `.ic`, `.nodeset` "
             "or forced bias), with the core's switch-gate load. **Mismatch was not sampled** and there are "
             "no layout parasitics. No spec row or bound is graded.", "",
             f"- Generator `design/clock_gen.spice` sha256 `{run.sha256_of(run.NETLIST)}`.",
             f"- Core netlist `design/ptat_ctat_core.spice` (load sizes; driven in the real-clock record) "
             f"sha256 `{run.sha256_of(run.CORE_NETLIST)}`.", "",
             "## Conditions, written down before the runs (`sim/clock-gen/run.py`)", "",
             f"- Corners {', '.join(run.grid_corners())} x {', '.join(map(str, run.GRID_TEMPS))} C x "
             f"{', '.join(f'{v:.2f}' for v in run.GRID_SUPPLIES)} V = 99 points per waveform.",
             f"- Maximum step {run.STEPS['max'] * 1e9:g} ns only: **no half-step convergence run on the grid** "
             f"(at `tt` the #88 record found dead time moving by more than its tolerance). `.options {run.SOLVER}`.",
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
            lines += [*summary(w, results), "", *table(w, results), ""]
        else:
            lines += [f"**Not run at any of the 99 points.** At `tt`, 27 C, 1.20 V record `{TT_RECORD}` "
                      "(same generator and core netlists) has the transient aborting before the rail at both "
                      "steps: `Timestep too small` at 42.49 ms (100 ns step, node `xdut.ro2`) and at "
                      "50.80 ms (50 ns, node `xdut.oscb`). Startup on a 100 ms ramp is not measured anywhere. "
                      "This is not a pass.", ""]
    lines += ["## Runs", "", "| job | units | instance | runner klt |", "|---|---|---|---|"]
    lines += [f"| {j['job_id']} | {j['units']} | {j['instance']} | {j['klt']} |" for j in jobs]
    if refused:
        lines += ["", "Submissions that returned no unit: " + "; ".join(f"`{x}`" for x in refused) + "."]
    lines += ["", "## Reproducing", "", "```sh",
              *[f"python3 sim/clock-gen/grid.py submit sim/clock-gen/_build/grid {w}" for w in waves],
              "python3 sim/clock-gen/grid.py collect sim/clock-gen/_build/grid", "```", "",
              f"Decks, logs, graded results and fleet reports are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def tar_gz(path: Path, files: dict[str, Path]) -> None:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w") as tar:
        for name, source in sorted(files.items()):
            data = source.read_bytes()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    path.write_bytes(gzip.compress(buffer.getvalue(), mtime=0))


def write_record(out: Path, record_id: str) -> None:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", record_id):
        raise SystemExit(f"invalid record ID: {record_id}")
    target = HERE / "records" / record_id
    document = HERE / "records" / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    results, decks, logs, jobs, extra, refused = {}, {}, {}, [], {}, []
    for job in sorted(p.parent for p in out.glob("*/job*/request.json")):
        tag = f"{job.parent.name}-{job.name}"
        report = json.loads((job / "report.json").read_text()) if (job / "report.json").is_file() else {}
        if not report.get("units"):
            refused.append(f"{tag}: {(report.get('error') or {}).get('code') or 'no report when recorded'}")
            continue   # a refused submission: no unit ran
        remote = (report.get("environment") or {}).get("remote") or {}
        jobs.append({"job_id": remote.get("job_id"), "units": len(report.get("units", [])),
                     "instance": remote.get("instance_type"), "klt": remote.get("runner_klt_version")})
        for name in ("request.json", "sources.json", "report.json"):
            if (job / name).is_file():
                extra[f"{tag}.{name}.gz"] = (job / name).read_bytes()
        for uid, (source, result) in run.completed_attempts(job).items():
            results[uid] = result
            for name, group in ((f"{uid}.spice", decks), ("stdout.txt", logs), ("stderr.txt", logs)):
                if (source / name).is_file():
                    group[name if group is decks else f"{uid}.{name}"] = source / name
    if not results:
        raise SystemExit(f"no results under {out}")
    text = markdown(results, record_id, jobs, refused)
    target.mkdir(parents=True)
    (target / "units.json.gz").write_bytes(gzip.compress(json.dumps(results).encode(), mtime=0))
    tar_gz(target / "decks.tar.gz", decks)
    tar_gz(target / "logs.tar.gz", logs)
    for name, data in extra.items():
        (target / name).write_bytes(gzip.compress(data, mtime=0))
    document.write_text(text)
