#!/usr/bin/env python3
"""The 100 ms supply ramp at tt, 27 C, 1.20 V: solver variants (issue #90).

    python3 sim/clock-gen/slowramp.py submit OUT      # slow100ms variants and fast10us controls, one klt sim job each
    python3 sim/clock-gen/slowramp.py collect OUT     # grade every job under OUT
    python3 sim/clock-gen/slowramp.py probe OUT       # what the probe's waveform shows at its last point
    python3 sim/clock-gen/slowramp.py record OUT ID   # append records/ID*

Written down before the run (run.py `SOLVER_VARIANTS`, `SLOW_RAMP_UNITS`):

- Every unit is run.py's `slow100ms_max` or the grid's `fast10us_max_tt_27_120`
  at tt, 27 C, 1.20 V, from the discharged rail; only the deck's `.options`
  line differs, by variant. `baseline` carries run.SOLVER, so its two units
  repeat the #88 and grid results of the same names.
- `probe` keeps the baseline solver and also saves the ring, buffer and
  divider nodes (run.PROBE_SIGNALS); it is reported, not graded.
- A variant is a candidate only if its `slow100ms` unit passes and its
  `fast10us` control passes with f_osc, I_gen, overlap and dead time within
  run.py's declared tolerances (FREQ_TOL, CURRENT_TOL, TIMING_TOL_S) of the
  baseline `fast10us` unit of the same submission. A slow unit that stopped,
  timed out or aborted is not a pass, whatever it reached.
"""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import json
import re
import struct
import sys
import tarfile
from bisect import bisect_left
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_slowramp", HERE / "run.py")
grid_record = _load("clock_gen_grid_record_slowramp", HERE / "grid_record.py")

WAVES = ("slow100ms", "fast10us")
PROBE = "probe_slow100ms_max"
PROBE_TAIL_S = 2e-3        # of the probe's waveform, before its last point, kept in the record
TAIL_WINDOW_S = 200e-6     # of that, what the probe summary describes


def submit(out: Path) -> int:
    out.mkdir(parents=True, exist_ok=True)
    codes = []
    with ThreadPoolExecutor(len(WAVES)) as pool:
        for code in pool.map(lambda w: run.submit(out / w / "job0", "",
                                                  candidates=tuple(u for u in run.SLOW_RAMP_UNITS if u.wave == w)), WAVES):
            codes.append(code)
    print("klt exit codes", dict(zip(WAVES, codes)))
    return max(codes)


def job_dirs(out: Path) -> list[Path]:
    return sorted(p.parent for p in out.glob("*/job*/request.json"))


def collect(out: Path) -> dict[str, dict]:
    results = {}
    for job in job_dirs(out):
        if not (job / "report.json").is_file():
            print(job, "no report", file=sys.stderr)
            continue
        results.update(run.collect(job))
    return results


def latest(out: Path, uid: str) -> Path | None:
    link = out / uid / "latest"
    try:
        return link.resolve(strict=True) if link.is_symlink() else None
    except OSError:
        return None


# ---------------------------------------------------------------------------
# Reading the probe
# ---------------------------------------------------------------------------

def trim_raw(raw: Path, lo: float) -> tuple[bytes, int]:
    """A valid raw file holding the points of `raw` from `lo` on, and how
    many points were dropped."""
    data = raw.read_bytes()
    head, marker, blob = data.partition(b"\nBinary:\n")
    fields = dict(ln.split(":", 1) for ln in head.decode().splitlines() if ":" in ln)
    nvar, npt = int(fields["No. Variables"]), int(fields["No. Points"])
    if len(blob) != 8 * nvar * npt:
        raise ValueError(f"{raw}: raw header does not match the data")
    times = [struct.unpack_from("<d", blob, k * 8 * nvar)[0] for k in range(npt)]
    first = bisect_left(times, lo)
    kept = blob[first * 8 * nvar:]
    text = head.decode()
    text, n = re.subn(r"^No\. Points: \d+", f"No. Points: {npt - first}", text, flags=re.M)
    if n != 1:
        raise ValueError(f"{raw}: raw header lacks its point count")
    return text.encode() + marker + kept, first


def probe_summary(raw: Path, uid: str) -> dict:
    """What the probe's last TAIL_WINDOW_S show, node by node."""
    names, values, nvar = run.read_raw(raw, title=f"* clock_gen {uid}")
    t = values[0::nvar]
    keys = ("osc", "chop", "p1", "p2", "p3", "vdd")
    y = {key: values[names.index(name)::nvar] for key, name in zip(keys, run.SIGNALS)}
    lo = t[-1] - TAIL_WINDOW_S
    first = bisect_left(t, lo)
    out = {"points": len(t), "t_last_s": t[-1], "vdd_last_v": y["vdd"][-1], "window_s": [lo, t[-1]],
           "points_in_window": len(t) - first,
           "max_gap_in_window_s": max((b - a for a, b in zip(t[first:], t[first + 1:])), default=0.0),
           "min_gap_in_window_s": min((b - a for a, b in zip(t[first:], t[first + 1:])), default=0.0),
           "gaps_under_1ns_in_window": sum(1 for a, b in zip(t[first:], t[first + 1:]) if b - a < 1e-9),
           "nodes": {}}
    for name in run.SIGNALS + run.PROBE_SIGNALS:
        sig = values[names.index(name)::nvar]
        tail = sig[first:]
        whole = sig[bisect_left(t, 0.0):]
        rises, falls = run.crossings(t, sig, 0.5 * y["vdd"][-1])
        in_win = lambda edges: sum(1 for x in edges if x >= lo)  # noqa: E731
        out["nodes"][name] = {"last_v": sig[-1], "min_v": min(tail), "max_v": max(tail),
                              "rises_in_window": in_win(rises), "falls_in_window": in_win(falls),
                              "rises_total": len(rises), "first_rise_s": rises[0] if rises else None}
    return out


def step_pattern(raw: Path, uid: str) -> dict:
    """Timestep sizes over the probe's run: where the solver spent its steps."""
    names, values, nvar = run.read_raw(raw, title=f"* clock_gen {uid}")
    t = values[0::nvar]
    vdd = values[names.index(run.SIGNALS[5])::nvar]
    out = {"points": len(t), "t_last_s": t[-1], "vdd_last_v": vdd[-1]}
    marks = [0.0, 10e-3, 20e-3, 25e-3, 30e-3, 35e-3, 40e-3, 41e-3, 42e-3, 42.4e-3, 42.49e-3, t[-1]]
    marks = sorted(set(m for m in marks if m <= t[-1])) + [t[-1]]
    rows = []
    for a, b in zip(marks, marks[1:]):
        i, j = bisect_left(t, a), bisect_left(t, b)
        gaps = [x - w for w, x in zip(t[i:max(j, 1)], t[i + 1:j + 1])]
        rows.append({"from_s": a, "to_s": b, "points": max(0, j - i),
                     "median_gap_s": sorted(gaps)[len(gaps) // 2] if gaps else None,
                     "min_gap_s": min(gaps, default=None), "max_gap_s": max(gaps, default=None)})
    out["bands"] = rows
    return out


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def num(x, scale=1.0, digits=2) -> str:
    return "-" if x is None else f"{x * scale:.{digits}f}"


def worst(r: dict, kind: str):
    return grid_record.worst(r, kind)


def moves(control: dict | None, baseline: dict | None) -> dict:
    """Does the variant's fast10us control move the graded results?"""
    out = {"f_rel": None, "i_rel": None, "overlap_delta_s": None, "dead_delta_s": None,
           "pass": None, "within": None}
    if not (control and baseline and control.get("completed") and baseline.get("completed")):
        return out
    out["pass"] = bool(control.get("pass"))
    if control.get("f_osc_hz") and baseline.get("f_osc_hz"):
        out["f_rel"] = (control["f_osc_hz"] - baseline["f_osc_hz"]) / baseline["f_osc_hz"]
    if control.get("iclk_a") and baseline.get("iclk_a"):
        out["i_rel"] = (control["iclk_a"] - baseline["iclk_a"]) / baseline["iclk_a"]
    if control.get("pass") and baseline.get("pass"):
        for kind, key in (("overlap", "overlap_delta_s"), ("dead", "dead_delta_s")):
            a, b = worst(control, kind), worst(baseline, kind)
            if a is not None and b is not None:
                out[key] = a - b
    failed = any(out[k] is not None and abs(out[k]) > tol for k, tol in
                 (("f_rel", run.FREQ_TOL), ("i_rel", run.CURRENT_TOL),
                  ("overlap_delta_s", run.TIMING_TOL_S), ("dead_delta_s", run.TIMING_TOL_S)))
    missing = out["f_rel"] is None or out["i_rel"] is None or not out["pass"] or not baseline.get("pass")
    out["within"] = None if missing else not failed
    return out


def slow_outcome(r: dict | None) -> dict:
    """How the slow unit ended, in words the record can quote."""
    if r is None:
        return {"state": "not returned", "text": "not returned"}
    t = r.get("tlast")
    vdd = None if t is None else run.supply_at(Unit_supply(r), t)
    if r.get("completed") and r.get("exit", 0) == 0:
        state = "completed" if r.get("pass") else "completed, not passing"
    elif "killed at the" in (r.get("solver_message") or ""):
        state = "timed out"
    else:
        state = "aborted"
    return {"state": state, "tlast_s": t, "vdd_v": vdd, "wall_s": r.get("wall_s"),
            "message": r.get("solver_message") or (r.get("problems") or [""])[0],
            "points": r.get("points"), "pass": r.get("pass"), "n_problems": r.get("n_problems"),
            "f_osc_hz": r.get("f_osc_hz"), "f_chop_hz": r.get("f_chop_hz"), "iclk_a": r.get("iclk_a"),
            "startup_s": (r.get("startup") or {}).get("startup_s"),
            "text": f"{state} at {num(t, 1e3, 3)} ms (VDD {num(vdd, 1, 3)} V): {r.get('solver_message') or (r.get('problems') or [''])[0]}"}


def Unit_supply(r: dict):  # noqa: N802
    return run.Unit(r["wave"], r["step"], r.get("variant", "full"), r.get("corner") or run.CORNER,
                    r.get("temperature_c", run.TEMP), r.get("vdd", run.VDD), r.get("hold_s")).supply


def variants_of(results: dict) -> list[str]:
    return [v for v in run.SOLVER_VARIANTS if f"{v}_slow100ms_max" in results]


def markdown(results: dict, record_id: str, jobs: list[dict], probe: dict | None, steps: dict | None) -> str:
    variants = variants_of(results)
    candidates = [v for v in variants if v != "probe" and (results[f"{v}_slow100ms_max"].get("pass")
                                                          and (moves(results.get(f"{v}_fast10us_max_tt_27_120"),
                                                                    results.get("baseline_fast10us_max_tt_27_120"))["within"])) ]
    outcomes = {v: slow_outcome(results.get(f"{v}_slow100ms_max")) for v in variants}
    finished = [o for o in outcomes.values() if o["state"] == "completed"]
    if candidates:
        verdict = (f"COMPLETED at tt with {', '.join(candidates)}, whose fast10us control stays within the declared "
                   "tolerances of the baseline.")
    elif finished:
        verdict = ("COMPLETED at tt, but no variant is a candidate: every variant that reached the stop time "
                   "either fails the counting conditions or moves its fast10us control beyond the declared tolerances.")
    else:
        span = sorted(o["tlast_s"] for o in outcomes.values() if o.get("tlast_s") is not None)
        where = (f"last points {span[0] * 1e3:.2f} to {span[-1] * 1e3:.2f} ms" if span else "no waveform")
        verdict = (f"NOT COMPLETED at tt: {len(variants)} variants, none reached the stop time ({where}). "
                   "All 99 `slow100ms` grid points stay not run.")
    baseline = results.get("baseline_fast10us_max_tt_27_120")
    lines = [f"# The 100 ms ramp at tt: solver variants, {record_id}", "",
             f"> **{verdict}**", "",
             "Schematic level, from a discharged rail (`uic`; no external clock, reset, `.ic`, `.nodeset` or forced "
             "bias), with the core's switch-gate load, `tt`, 27 C, 1.20 V. **Mismatch was not sampled**; no layout "
             "parasitics. No spec row or bound is graded. The circuit is unchanged throughout: a redesign would be "
             "a new issue.", "",
             "## Inputs", "",
             f"- Generator `design/clock_gen.spice` SHA-256 `{baseline.get('netlist_sha256')}`." if baseline else "- Generator unavailable.",
             f"- Core netlist `design/ptat_ctat_core.spice` SHA-256 (load sizes) `{baseline.get('core_netlist_sha256')}`." if baseline else "",
             f"- Switch-gate load SHA-256 `{baseline.get('load_sha256')}`." if baseline else "",
             f"- ngspice `{baseline.get('ngspice_version')}`, IHP-Open-PDK `{baseline.get('pdk_version')}`." if baseline else "",
             "", "| variant | deck `.options` |", "|---|---|",
             *[f"| `{v}` | `{s}` |" for v, s in run.SOLVER_VARIANTS.items()], "",
             "## Conditions, written down before the run (`sim/clock-gen/run.py`, `slowramp.py`)", "",
             f"- `slow100ms`: VDD PWL 0 us: 0 V, 100 ms: 1.2 V; stop {run.Unit('slow100ms', 'max').stop * 1e3:.4f} ms; "
             f"steady window [{run.Unit('slow100ms', 'max').window[0] * 1e3:.4f}, {run.Unit('slow100ms', 'max').window[1] * 1e3:.4f}] ms; "
             f"maximum step {run.SLOW_STEPS['max'] * 1e9:g} ns.",
             f"- `fast10us` control: the grid unit `fast10us_max_tt_27_120` (200 us hold, maximum step {run.STEPS['max'] * 1e9:g} ns).",
             f"- Counting, startup and handover rules as in `{grid_record.TT_RECORD}` and the grid record. A variant is a "
             f"candidate only if its slow unit passes and its control's f_osc is within {run.FREQ_TOL:.0%}, I_gen within "
             f"{run.CURRENT_TOL:.0%}, and overlap and dead time within {run.TIMING_TOL_S * 1e9:g} ns of the baseline's "
             "(`moves()` in slowramp.py).",
             "- A stopped, aborted or timed-out slow unit is not a pass, whatever it reached.", ""]
    lines += ["## `slow100ms` outcomes", "",
              "| variant | outcome | last point (ms) | VDD there (V) | wall (s) | points |", "|---|---|---|---|---|---|"]
    for v in variants:
        o = outcomes[v]
        lines.append(f"| `{v}` | {o['state']} | {num(o['tlast_s'], 1e3, 3)} | {num(o['vdd_v'], 1, 3)} | "
                     f"{num(o['wall_s'], 1, 0)} | {num(o['points'], 1, 0)} |")
    lines += ["", "Solver messages:", ""]
    for v in variants:
        o = outcomes[v]
        lines.append(f"- `{v}_slow100ms_max`: {o['text']}")
    for v in variants:
        if outcomes[v]["state"] == "completed":
            r = results[f"{v}_slow100ms_max"]
            lines += ["", f"### `{v}_slow100ms_max`, completed", "",
                      f"counting {'pass' if r.get('pass') else 'FAIL'}; f_osc {num(r.get('f_osc_hz'), 1e-3)} kHz, "
                      f"f_chop {num(r.get('f_chop_hz'), 1e-3)} kHz, startup after the rail "
                      f"{num((r.get('startup') or {}).get('startup_s'), 1e6)} us, I_gen {num(r.get('iclk_a'), 1e6, 3)} uA, "
                      f"overlap {num(worst(r, 'overlap'), 1e9)} ns, dead time {num(worst(r, 'dead'), 1e9)} ns.",
                      *(["", "Problems:", "", *[f"- {p}" for p in (r.get('problems') or [])[:12]]] if r.get("problems") else [])]
    lines += ["", "## `fast10us` controls against the baseline", "",
              "| variant | control | f_osc (kHz) | f_chop (kHz) | I_gen (uA) | overlap (ns) | dead (ns) | df/f | dI/I | d overlap (ns) | d dead (ns) | within the tolerances |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for v in run.SOLVER_VARIANTS:
        if v == "probe":
            continue
        uid = f"{v}_fast10us_max_tt_27_120"
        r = results.get(uid)
        if r is None:
            lines.append(f"| `{v}` | not returned | - | - | - | - | - | - | - | - | - | - |")
            continue
        m = moves(r, baseline)
        verdict_cell = ("-" if m["within"] is None else "yes" if m["within"] else "**no**")
        label = "pass" if r.get("pass") else "FAIL"
        lines.append(f"| `{v}` | {label} | {num(r.get('f_osc_hz'), 1e-3)} | {num(r.get('f_chop_hz'), 1e-3)} | "
                     f"{num(r.get('iclk_a'), 1e6, 3)} | {num(worst(r, 'overlap'), 1e9)} | {num(worst(r, 'dead'), 1e9)} | "
                     f"{num(m['f_rel'], 100, 2)}% | {num(m['i_rel'], 100, 2)}% | {num(m['overlap_delta_s'], 1e9)} | "
                     f"{num(m['dead_delta_s'], 1e9)} | {verdict_cell} |")
    lines += ["", "The baseline row is the reference itself (zero by construction). A blank delta means the control "
              "or the baseline did not pass, so there is nothing to compare.", ""]
    if probe:
        lines += ["## The probe at its last point", "",
                  f"`{PROBE}` saves the ring (`ro1` to `ro5`), buffer (`ob0`, `ob1`, `oscb`) and divider (`tm`, `ts`, "
                  "`tq`, `chopb`) nodes beside the bench signals. Its waveform has {probe['points']} points and ends at "
                  f"{probe['t_last_s'] * 1e3:.4f} ms, VDD {probe['vdd_last_v']:.3f} V. Over its last "
                  f"{TAIL_WINDOW_S * 1e6:g} us the samples come {probe['min_gap_in_window_s'] * 1e9:.3f} to "
                  f"{probe['max_gap_in_window_s'] * 1e9:.1f} ns apart ({probe['gaps_under_1ns_in_window']} gaps under 1 ns "
                  f"of {probe['points_in_window']}), so the solver was cutting its step there.", "",
                  "| node | last (V) | min (V) | max (V) | rises in the last 200 us | falls in the last 200 us | first rise (ms) |",
                  "|---|---|---|---|---|---|---|"]
        for name, n in probe["nodes"].items():
            lines.append(f"| `{name}` | {n['last_v']:.4f} | {n['min_v']:.4f} | {n['max_v']:.4f} | "
                         f"{n['rises_in_window']} | {n['falls_in_window']} | {num(n['first_rise_s'], 1e3, 3)} |")
    if steps:
        lines += ["", "Where the points went (median sample gap per band of the ramp):", "",
                  "| from (ms) | to (ms) | points | median gap | min gap | max gap |", "|---|---|---|---|---|---|"]
        fmt = lambda g: "-" if g is None else f"{g * 1e9:.1f} ns"  # noqa: E731
        for b in steps["bands"]:
            lines.append(f"| {b['from_s'] * 1e3:.2f} | {b['to_s'] * 1e3:.2f} | {b['points']} | "
                         f"{fmt(b['median_gap_s'])} | {fmt(b['min_gap_s'])} | {fmt(b['max_gap_s'])} |")
    lines += ["", "## Runs", "", "| submission | fleet job | returned | instance | runner klt | state |",
              "|---|---|---|---|---|---|"]
    lines += [f"| {j['tag']} | {j['job_id'] or '-'} | {len(j['returned'])} | {j['instance'] or '-'} | "
              f"{j['klt'] or '-'} | {j['state']} |" for j in jobs]
    lines += ["", "## Reproducing", "", "```sh",
              "python3 sim/clock-gen/slowramp.py submit sim/clock-gen/_build/slowramp",
              "python3 sim/clock-gen/slowramp.py collect sim/clock-gen/_build/slowramp",
              "python3 sim/clock-gen/slowramp.py probe sim/clock-gen/_build/slowramp", "```", "",
              f"Decks, logs, graded results, fleet reports and the last {PROBE_TAIL_S * 1e3:g} ms of the probe's "
              f"waveform are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def record_files(out: Path, results: dict) -> dict[str, Path]:
    files = {}
    for job in job_dirs(out):
        tag = f"{job.parent.name}-{job.name}"
        for name in ("request.json", "sources.json", "report.json"):
            if (job / name).is_file():
                files[f"{tag}.{name}.gz"] = job / name
    decks, logs = {}, {}
    for uid in results:
        directory = latest(out, uid)
        if directory is None:
            continue
        if (directory / f"{uid}.spice").is_file():
            decks[f"{uid}.spice"] = directory / f"{uid}.spice"
        for name in ("stdout.txt", "stderr.txt"):
            if (directory / name).is_file():
                logs[f"{uid}.{name}"] = directory / name
    return files, decks, logs


def write_record(out: Path, record_id: str) -> None:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", record_id):
        raise SystemExit(f"invalid record ID: {record_id}")
    target = HERE / "records" / record_id
    document = HERE / "records" / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    results = collect(out)
    if not results:
        raise SystemExit(f"no collected results under {out}")
    jobs = []
    for job in job_dirs(out):
        report_path = job / "report.json"
        has_report = report_path.is_file()
        report = json.loads(report_path.read_text()) if has_report else {}
        jobs.append(grid_record.job_summary(f"{job.parent.name}-{job.name}", run.requested_units(job), report, has_report))
    probe, steps = None, None
    directory = latest(out, PROBE)
    if directory is not None and (directory / f"{PROBE}.raw").is_file():
        raw = directory / f"{PROBE}.raw"
        probe, steps = probe_summary(raw, PROBE), step_pattern(raw, PROBE)
    text = markdown(results, record_id, jobs, probe, steps)
    files, decks, logs = record_files(out, results)
    target.mkdir(parents=True)
    (target / "units.json.gz").write_bytes(gzip.compress(json.dumps(results).encode(), mtime=0))
    grid_record.tar_gz(target / "decks.tar.gz", decks)
    grid_record.tar_gz(target / "logs.tar.gz", logs)
    for name, path in files.items():
        (target / name).write_bytes(gzip.compress(path.read_bytes(), mtime=0))
    if directory is not None and (directory / f"{PROBE}.raw").is_file():
        data, dropped = trim_raw(directory / f"{PROBE}.raw", probe["t_last_s"] - PROBE_TAIL_S)
        (target / f"{PROBE}.tail.raw.gz").write_bytes(gzip.compress(data, mtime=0))
        (target / "probe.json.gz").write_bytes(gzip.compress(json.dumps(
            {"summary": probe, "steps": steps, "tail_from_s": probe["t_last_s"] - PROBE_TAIL_S,
             "tail_dropped_points": dropped,
             "tail_sha256": hashlib.sha256(data).hexdigest()}, indent=1).encode(), mtime=0))
    document.write_text(text)


def main(argv: list[str]) -> int:
    if argv[:1] == ["submit"] and len(argv) == 2:
        return submit(Path(argv[1]).resolve())
    if argv[:1] == ["collect"] and len(argv) == 2:
        out = Path(argv[1]).resolve()
        results = collect(out)
        for uid, r in sorted(results.items()):
            print(uid, "pass" if r.get("pass") else "FAIL", slow_outcome(r)["text"][:160])
        return 0
    if argv[:1] == ["probe"] and len(argv) == 2:
        out = Path(argv[1]).resolve()
        directory = latest(out, PROBE)
        if directory is None or not (directory / f"{PROBE}.raw").is_file():
            print("no probe waveform", file=sys.stderr)
            return 1
        print(json.dumps({"summary": probe_summary(directory / f"{PROBE}.raw", PROBE),
                          "steps": step_pattern(directory / f"{PROBE}.raw", PROBE)}, indent=1))
        return 0
    if argv[:1] == ["record"] and len(argv) == 3:
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
