#!/usr/bin/env python3
"""Append-only record of the clock_gen bench (issues #97, #88).

    python3 sim/clock-gen/run.py record OUT ID   # from run.py

writes `records/ID.md` and `records/ID/` (every unit's verdict and stdout,
gzipped, and the klt report when the run went through the fleet). Nothing
here grades a spec row: the record states the conditions written down in
run.py before the runs, the results, whether each unit passed those
conditions and whether it stayed inside the declared limits. Standard
library only.
"""

from __future__ import annotations

import gzip
import json
import os
import re
import shlex
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
import sys  # noqa: E402

sys.path.insert(0, str(HERE.parent))
import importlib.util  # noqa: E402


def _run():
    spec = importlib.util.spec_from_file_location("clock_gen_run_record", HERE / "run.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _run()

STANDING = {"slow100ms": "Its recorded result stands: `2026-12-28-tt-three-waveforms` aborted at 42.49 ms "
            "(`max`) and 50.80 ms (`half`), `Timestep too small`, and no solver variant in "
            "`2026-12-29-tt-slow-ramp-solver-variants` completes it. It is a failure, not a measurement."}


def _f(x, scale=1.0, unit="", fmt="{:.3f}"):
    return "-" if x is None else fmt.format(x * scale) + unit


def _s(x, scale=1.0, fmt="{:.3f}"):
    """A time in the unit suggested by its size."""
    if x is None:
        return "-"
    for factor, unit in ((1e3, "ms"), (1e6, "us"), (1e9, "ns")):
        if abs(x * factor) >= 1:
            return f"{x * factor:.3f} {unit}"
    return f"{x * 1e12:.2f} ps"


def _pwl(points) -> str:
    return ", ".join(f"{t * 1e6:g} us: {v:g} V" if t < 1e-3 else f"{t * 1e3:g} ms: {v:g} V" for t, v in points)


def solver_text(results: dict) -> str:
    """Which decks ran under which `.options`, from the decks themselves."""
    by = {}
    for uid, r in results.items():
        by.setdefault(r.get("solver"), []).append(uid)
    entries = []
    for settings, units in by.items():
        name = " ".join(f"`{uid}`" for uid in units)
        text = f"`.options {settings}`" if settings else "No recorded `.options`"
        entries.append(f"{text} in {name}")
    return ". ".join(entries)


def startup_cell(r: dict, key: str) -> str:
    s = r.get(key) or {}
    if not s.get("pass"):
        return "not valid"
    return f"{_s(s['startup_s'])} (VDD {_f(s['vdd_at_valid_v'], fmt='{:.2f}')} V)"


def control_text(r: dict) -> str:
    """What the negative control showed, from its own outcome."""
    outcome = r.get("control")
    if not r.get("completed"):
        return (f"**Inconclusive:** it did not finish ({r.get('solver_message')}). A simulator abort "
                "shows neither a stopped nor an illegal state.")
    if r.get("control_reason"):
        return f"**{outcome.capitalize()} response:** {r['control_reason']}."
    if outcome == "expected":
        return "The earlier grader found no counting period. The cause was not recorded."
    if outcome == "unexpected":
        start = r.get("first_valid") or {}
        return ("**Unexpected response:** chop periods count with the startup path removed"
                + (f", from {_s(start.get('t_valid_s'))}" if start.get("pass") else "") + ".")
    return "**Inconclusive:** the waveform does not cover the run, or this result has no control grade."


def replay_commands(results: dict) -> list[str]:
    """Recreate the selected units with their recorded solver and execution method."""
    runner = "python3 sim/clock-gen/run.py"
    root = "sim/clock-gen/_build/replay"
    commands, submissions = [], {}
    for u in run.ALL_UNITS:
        if u.uid not in results:
            continue
        r = results[u.uid]
        solver, backend = r.get("solver"), r.get("backend")
        if not solver:
            commands.append(f"# {u.uid}: solver unavailable; use the archived deck.")
        elif backend is None and u.variant == "full":
            commands.append(f"CLOCK_GEN_SOLVER={shlex.quote(solver)} {runner} local {root} {u.wave} {u.step}")
        elif backend in ("batch", "local", "local-parallel"):
            submissions.setdefault((backend, solver, r.get("job_id")), []).append(u.uid)
        else:
            commands.append(f"# {u.uid}: use the archived deck for this execution method.")
    for n, ((backend, solver, _), ids) in enumerate(submissions.items(), start=1):
        selection = shlex.quote("^(" + "|".join(ids) + ")$")
        local = "" if backend == "batch" else " --local"
        commands.append(f"CLOCK_GEN_SOLVER={shlex.quote(solver)} {runner} submit {root}-{n} {selection}{local}")
    return commands


def markdown(results: dict, record_id: str, unreturned: list[str] = ()) -> str:
    units = [u for u in run.UNITS if u.uid in results]
    control = results.get(run.CONTROL.uid)
    passed = [u for u in units if results[u.uid].get("pass")]
    complete = [u for u in units if results[u.uid].get("completed")]
    within = [u for u in units if results[u.uid].get("pass") and results[u.uid].get("within_limits")]
    unassessed = [u for u in passed if "within_limits" not in results[u.uid]]
    unshown = [u for u in passed if "within_limits" in results[u.uid] and results[u.uid]["within_limits"] is None]
    if len(units) == len(run.UNITS):
        head = (f"**{'PASS' if len(passed) == len(run.UNITS) else 'FAIL'}: {len(passed)} of "
                f"{len(run.UNITS)} units reach their stop time and count by two; "
                f"{len(within)} of those stay inside the declared limits"
                + (f"; {len(unshown)} show no miss but their timing limits are not shown over the whole window"
                   if unshown else "")
                + (f"; the limits were not assessed for {len(unassessed)}" if unassessed else "") + ".**")
    else:
        head = (f"**PARTIAL RECORD: {len(units)} of {len(run.UNITS)} units have results; "
                f"{len(passed)} passes, {len(within)} within limits"
                + (f", {len(unshown)} with timing limits not shown over the whole window" if unshown else "")
                + ".**")
    if unreturned:
        head = ("**FAIL: INCOMPLETE FLEET CAMPAIGN. Requested but not in the fleet report: "
                + ", ".join(f"`{uid}`" for uid in unreturned)
                + ".** Any result shown for one of them comes from a separate run (see its backend).\n> "
                + head)
    waves = [w for w in run.WAVES if any(u.wave == w for u in units)]
    lines = [f"# Clock generator at tt on {len(waves)} supply waveform{'s' if len(waves) != 1 else ''} "
             f"({', '.join(f'`{w}`' for w in waves)}), {record_id}", "",
             f"> {head}", "",
             "A unit passes only if its transient reached the stated stop time and every full chop "
             "period of every steady window met the counting conditions below; a unit that passes can "
             "still miss a declared limit (timing or current), which is listed as a miss.",
             "",
             "`tt` schematic-level results at 27 C and 1.20 V, from a discharged rail (`uic`, with no "
             "external clock, reset, `.ic`, `.nodeset` or forced bias). **Mismatch was not sampled**, "
             "no other corner or temperature was run, and there are no layout parasitics. No spec row "
             "or bound is graded here; the current is compared with the design note's budget as a "
             "number, not as a verdict.",
             "",
             "## Circuit and load", "",
             "- Generator (`design/clock_gen.spice`): five-stage capacitor-loaded ring, C2MOS "
             "divide-by-two and one-hot phase counter. Netlist SHA-256 "
             f"`{next((results[u.uid].get('netlist_sha256') for u in units if u.variant == 'full' and results[u.uid].get('netlist_sha256')), 'unknown')}`.",
             "- Load (`design/ptat_ctat_core.spice`): each switch gate is represented by a MOSFET of "
             "the core device's size, with drain, source and bulk tied to its rail. `chop` drives "
             "eight 4/0.3 PMOS and eight 2/0.3 NMOS gates. Each phase drives three 2/0.3 NMOS gates. "
             "The four replica complement inverters drive the corresponding complement gates "
             "from their separately measured supply `ldd`. Core netlist SHA-256 "
             f"`{next((results[u.uid].get('core_netlist_sha256') for u in units if results[u.uid].get('core_netlist_sha256')), 'unknown')}`.",
             "",
             "## Conditions, written down before the runs (`sim/clock-gen/run.py`)", ""]
    for w in run.WAVES:
        u = run.Unit(w, "max")
        lines.append(f"- Supply `{w}`: VDD PWL {_pwl(u.supply)}"
                     + (f" (a 100 ns fall to {run.DIP_V:g} V, 100 us at the bottom, back at "
                        f"{run.DIP_RATE_V_PER_S / 1e6:g} V/us)" if w == "brownout" else "")
                     + f". Stop {u.stop * 1e3:.4f} ms; steady windows: "
                     + ", ".join(f"{name} [{lo * 1e3:.4f}, {hi * 1e3:.4f}] ms" for name, (lo, hi) in u.windows.items())
                     + ". The last window is the measurement window.")
    lines += [
        f"- Counting: a signal is high after rising through {run.V_HI:g} V and low after falling "
        f"through {run.V_LO:g} V (linear interpolation between samples); `osc`, `chop`, `p1`, `p2`, "
        f"`p3` and `vdd` are saved. Over every full chop period in a steady window: exactly "
        f"{run.OSC_RISES_PER_CHOP} oscillator rising crossings, one in each chop half; exactly "
        f"{run.PHASE_EDGES_PER_CHOP} phase crossings, all within {run.GUARD_S * 1e9:g} ns before "
        f"or {run.HANDOVER_S * 1e6:g} us after the chop rising crossing; exactly one phase high; "
        "and the high phase advancing p1 -> p2 -> p3 -> p1. The oscillator node is `xdut.osc`.",
        "- Sustained clocks: the maximum time without a rising crossing is "
        f"{run.CLOCK_IDLE_MAX_S['osc'] * 1e6:g} us for `osc` and "
        f"{run.CLOCK_IDLE_MAX_S['chop'] * 1e6:g} us for `chop` (two nominal periods each). "
        "Steady-window endpoints also bound the first and last gaps.",
        "- Startup time runs from the instant VDD first reaches 1.20 V to the earliest chop rise "
        "that begins sustained clocks. For `brownout`, recovery measures from the instant VDD is "
        "back at 1.20 V. `first valid` searches from 0 s. Each search requires at least "
        f"{len(run.PHASES)} consecutive full chop periods in phase order (one full phase cycle). "
        "From the selected rise through the next dip or the stop time, every full chop period "
        "must count in phase order and both clocks must meet the gap limits, including the "
        "interval after the last rise.",
        f"- Handover timing: each phase's crossings of VDD/2 = {run.V_MID:g} V are interpolated. "
        "Around every chop rising crossing of a steady window (from "
        f"{run.GUARD_S * 1e9:g} ns before it to {run.HANDOVER_S * 1e6:g} us after it), overlap is the "
        "time two or more phases are above VDD/2 and dead time the time none is. Limits adopted "
        f"from the first cut's candidates: overlap <= {run.OVERLAP_MAX_S * 1e9:g} ns and dead time "
        f"<= {run.DEAD_MAX_S * 1e9:g} ns. A handover counts as resolved only if no two of its samples "
        f"are further apart than the unit's tick ({run.TIMING_TICK_S['max'] * 1e9:g} ns at `max`, "
        f"{run.TIMING_TICK_S['half'] * 1e9:g} ns at `half`). New decks apply an isolated PULSE "
        f"over the last {run.TIMING_S * 1e6:g} us of every steady window. The worst values are over "
        "the handovers in that stretch only (the `handovers` column), not the whole window. A window "
        "must resolve p1 -> p2, p2 -> p3 and p3 -> p1, with exactly one phase high at each endpoint. "
        "Over the whole window, the longest run of consecutive samples with no phase, or two or more, "
        "above VDD/2 is a lower bound on dead time or overlap, and one over its limit is a miss. "
        "The limits are shown met only if the whole window is sampled at the tick; otherwise a unit "
        "with no miss is not counted as within limits.",
        f"- Steps: the maximum step is {run.STEPS['max'] * 1e9:g} ns at `max` and "
        f"{run.STEPS['half'] * 1e9:g} ns at `half` on the fast ramp and the brownout, and "
        f"{run.SLOW_STEPS['max'] * 1e9:g} ns and {run.SLOW_STEPS['half'] * 1e9:g} ns on the slow ramp.",
        f"- Convergence tolerances between `max` and `half`: |df|/f <= {run.FREQ_TOL * 100:g} %, "
        f"|dI|/I <= {run.CURRENT_TOL * 100:g} % and |d overlap|, |d dead time| <= {run.TIMING_TOL_S * 1e9:g} ns.",
        f"- Solver settings from the archived decks: {solver_text(results)}.",
        "- Waveforms must cover both window endpoints and stay within the sampling bound "
        "reported for each unit below. A startup, first-valid or recovery time is claimed only "
        "if the waveform covers its interval at that bound and the saved VDD follows the supply "
        f"within {run.RAIL_V * 1e3:g} mV.",
        "",
        "## Run inputs", "",
        "| unit | backend | job | instance | ngspice | IHP-Open-PDK | max step (ns) | tick (ns) | fine interval (us) |",
        "|---|---|---|---|---|---|---|---|---|"]
    for u in run.ALL_UNITS:
        if u.uid not in results:
            continue
        r = results[u.uid]
        lines.append(f"| `{u.uid}` | {r.get('backend') or 'local'} | {r.get('job_id') or '-'} | "
                     f"{r.get('instance_type') or '-'} | {r.get('ngspice_version', 'unknown')} | "
                     f"{r.get('pdk_version', 'unknown')} | {_f(r.get('tmax_s'), 1e9, fmt='{:g}')} | "
                     f"{_f(r.get('tick_s'), 1e9, fmt='{:g}')} | {_f(r.get('timing_span_s'), 1e6)} |")
    lines += ["", "| unit | generator netlist SHA-256 | core netlist SHA-256 | deck SHA-256 |",
              "|---|---|---|---|",
              *[f"| `{u.uid}` | `{results[u.uid].get('netlist_sha256') or 'unknown'}` | "
                f"`{results[u.uid].get('core_netlist_sha256') or 'unknown'}` | "
                f"`{results[u.uid].get('deck_sha256') or 'unknown'}` |" for u in units],
              "",
              "## Results", "",
              "| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | periods | startup | first valid from 0 s | "
              "recovery after the dip | I_VDD (uA) | I_load (uA) | I_gen (uA) | misses",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u in units:
        r = results[u.uid]
        recovery = startup_cell(r, "recovery") if u.wave == "brownout" else "-"
        lines.append("| " + " | ".join([
            f"`{u.uid}`", str(int(bool(r.get("pass")))), _f(r.get("points"), fmt="{:.0f}"),
            _f(r.get("wall_s"), fmt="{:.0f}"), _f(r.get("f_osc_hz"), 1e-3, fmt="{:.2f}"),
            _f(r.get("f_chop_hz"), 1e-3, fmt="{:.2f}"), str(r.get("periods", "-")),
            startup_cell(r, "startup"), startup_cell(r, "first_valid"), recovery,
            _f(r.get("idd_a"), 1e6), _f(r.get("ild_a"), 1e6), _f(r.get("iclk_a"), 1e6),
            ", ".join(f"{m['what']} {_f(m.get('value_s'), 1e9, 'ns') if 'value_s' in m else _f(m.get('value_a'), 1e6, 'uA')}"
                      for m in r.get("misses", [])) or ("-" if "misses" in r else "not assessed")]) + " |")
    lines += ["", "I_VDD is the whole bench's supply current averaged over the measurement window; "
               "I_load the four load inverters' share through `Vld`; I_gen = I_VDD - I_load, the "
               "loaded generator with the core's switch-gate charge included and the load inverters' "
               "own current left out. `first valid` is where the clocks first count from the "
               "discharged rail, with VDD there; `startup` runs from the rail.", ""]
    for u in units:
        r = results[u.uid]
        if not r.get("pass"):
            problem = ". ".join(r.get("problems", [])[:3]) or "No passing grade was recorded"
            lines.append(f"- **`{u.uid}` did not pass.** {problem}."
                         + (f" Solver message `{r['solver_message']}`." if r.get("solver_message") else ""))
    for w in run.WAVES:
        if w not in waves and w in STANDING:
            lines.append(f"- **`{w}` was not run in this campaign.** {STANDING[w]}")
    lines.append("")

    lines += ["### Handover timing", "",
              "| unit | window | handovers | resolved | worst overlap (ns) | worst dead time (ns) | "
              "max sample gap at a handover (ns) | transitions without a resolved measurement | "
              "seen over the whole window: overlap / dead time (ns, lower bounds) | whole window at the tick |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for u in units:
        r = results[u.uid]
        for name, h in (r.get("timing") or {}).items():
            lines.append(f"| `{u.uid}` | {name} | {h['n']} | {h['n_resolved']} | "
                         f"{_f(h['worst_overlap_s'], 1e9)} | {_f(h['worst_dead_s'], 1e9)} | "
                         f"{_f(h['max_gap_s'], 1e9, fmt='{:.3f}')} | "
                         f"{', '.join(h.get('missing_transitions', ['not recorded'])) or 'none'} | "
                         f"{_f(h.get('observed_overlap_s'), 1e9)} / {_f(h.get('observed_dead_s'), 1e9)} | "
                         f"{ {None: '-', True: 'yes', False: 'no'}[h.get('window_resolved')]} |")
    lines.append("")

    lines += ["### Maximum step against half", "",
              "| wave | f_osc max (kHz) | f_osc half (kHz) | df/f | I_gen max (uA) | I_gen half (uA) | dI/I | "
              "overlap max / half (ns) | dead max / half (ns) | within the tolerances |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    lines[-2] = lines[-2].replace("| wave |", "| wave | window |")
    lines[-1] += "---|"
    for w in run.WAVES:
        a, b = results.get(run.Unit(w, "max").uid), results.get(run.Unit(w, "half").uid)
        if not (a and b):
            continue
        windows = list(run.Unit(w, "max").windows)
        c = run.convergence(a, b, windows)
        decision = {None: "-", True: "yes", False: "no"}[c["within"]]
        if c["conditions"]:
            decision = "unassessed (" + ", ".join(c["conditions"]) + ")"
        for name in windows:
            ta, tb = (a.get("timing") or {}).get(name) or {}, (b.get("timing") or {}).get(name) or {}
            lines.append(f"| `{w}` | {name} | {_f(a.get('f_osc_hz'), 1e-3, fmt='{:.2f}')} | {_f(b.get('f_osc_hz'), 1e-3, fmt='{:.2f}')} | "
                         f"{_f(c['f_rel'], 100, '%', '{:+.2f}')} | {_f(a.get('iclk_a'), 1e6)} | {_f(b.get('iclk_a'), 1e6)} | "
                         f"{_f(c['i_rel'], 100, '%', '{:+.2f}')} | {_f(ta.get('worst_overlap_s'), 1e9)} / {_f(tb.get('worst_overlap_s'), 1e9)} | "
                         f"{_f(ta.get('worst_dead_s'), 1e9)} / {_f(tb.get('worst_dead_s'), 1e9)} | "
                         f"{decision} |")
    lines += ["", "The last column is one decision per wave over every window. `yes` means every "
               "comparison was made and passed; `no` means the two steps disagree by more than a "
               "declared tolerance; `-` means evidence is missing (a unit did not pass, or a window "
               "lacks timing for all three transitions) and none of the comparisons made failed. "
               "A pair with different or unknown run conditions is unassessed. The frequency and "
               "current columns are those of the measurement window.", ""]

    brown = [u for u in units if u.wave == "brownout"]
    if brown:
        lines += ["### Brown-out", "",
                  "| unit | startup before the dip | phases high at the bottom (level, V) | chop rises during the dip | "
                  "periods after the return | bad periods after the return | phase sequence after the return | recovery |",
                  "|---|---|---|---|---|---|---|---|"]
        for u in brown:
            r = results[u.uid]
            d = r.get("dip") or {}
            lines.append(f"| `{u.uid}` | {startup_cell(r, 'startup')} | "
                         f"{', '.join(_f(v, 1, fmt='{:.2f}') for v in d.get('phase_levels_at_bottom_v', [])) or '-'} | "
                         f"{d.get('chop_rises_in_dip', '-')} | {d.get('periods_after_return', '-')} | "
                         f"{d.get('bad_after_return', '-')} | {(r.get('recovery') or {}).get('sequence') or '-'} | {startup_cell(r, 'recovery')} |")
        lines += ["", "The phases are read at the end of the dip, just before VDD returns. A bad "
                   "period after the return is one that fails a per-period counting condition, zero or "
                   "several phases high included.", ""]

    if control is not None:
        r = control
        lines += ["### Negative control: the startup path disabled", "",
                  f"`{run.CONTROL.uid}` is the same deck with the first ring stage made like the "
                  "other four (NMOS 0.15 um instead of 0.18 um), so the ring has no built-in "
                  f"asymmetry to leave its metastable point. Netlist SHA-256 `{r.get('netlist_sha256') or 'unknown'}`. "
                  + control_text(r), ""]

    lines += ["### Current against the design-note budget", "",
              "| unit | I_gen (uA) | against the 1.0 uA budget |", "|---|---|---|"]
    for u in units:
        r = results[u.uid]
        i = r.get("iclk_a")
        if i is None:
            lines.append(f"| `{u.uid}` | - | not measured |")
            continue
        over = i > run.CURRENT_BUDGET_A
        lines.append(f"| `{u.uid}` | {i * 1e6:.3f} | "
                     f"{'over' if over else 'within'} by {abs(i - run.CURRENT_BUDGET_A) * 1e9:.0f} nA"
                     f"{' (miss)' if over else ''} |")
    lines += ["", "The budget of `design/ptat_ctat_core-note.md` is for the oscillator and divider "
               "alone at 1.20 V and 27 C. The load's gate charge is included, the load inverters' "
               "own current is not. A comparison, not a spec verdict.", "",
              "## Reproducing", "",
              "With the recorded sources, simulator and PDK, set `PDK_ROOT` to the installed root. "
              "Use fresh output directories to regenerate the recorded attempts.", "", "```sh",
              *replay_commands(results), "```", "",
              f"The exact input decks and logs are in [`{record_id}/`]({record_id}/). "
              "To replay a deck directly, decompress it into a scratch directory and run "
              "`ngspice -b <deck>` from that directory.", ""]
    return "\n".join(lines)


def write_record(out: Path, record_id: str) -> None:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", record_id):
        raise SystemExit(f"invalid record ID: {record_id}")
    attempts = run.completed_attempts(out)
    if not attempts:
        raise SystemExit(f"no results under {out}")
    directory = HERE / "records"
    target = directory / record_id
    document = directory / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    directory.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        stage = Path(tmp)
        artifacts = stage / "artifacts"
        artifacts.mkdir()
        results = {}
        for uid, (source, result) in attempts.items():
            result = result.copy()
            deck = source / f"{uid}.spice"
            if deck.is_file():
                if result.get("deck_sha256") and run.sha256_of(deck) != result["deck_sha256"]:
                    raise ValueError(f"{uid}: deck changed since the attempt")
                result["deck"] = deck.name
                result["solver"] = run.solver_of(deck)
            results[uid] = result
            (artifacts / f"{uid}.verdict.json.gz").write_bytes(
                gzip.compress(json.dumps(result, indent=1).encode(), mtime=0))
            for name in ("stdout.txt", "stderr.txt", f"{uid}.spice"):
                path = source / name
                if path.is_file():
                    suffix = "spice" if path == deck else name
                    (artifacts / f"{uid}.{suffix}.gz").write_bytes(
                        gzip.compress(path.read_bytes(), mtime=0))
        for name in ("report.json", "request.json", "sources.json"):
            path = out / name
            if path.is_file():
                (artifacts / f"{name}.gz").write_bytes(gzip.compress(path.read_bytes(), mtime=0))
        rendered = stage / "record.md"
        rendered.write_text(markdown(results, record_id, run.unreturned_units(out)).rstrip() + "\n")
        # Reserve the append-only ID after staging. Publish the index last.
        try:
            target.mkdir()
        except FileExistsError:
            raise SystemExit(f"record {record_id} already exists; records are append-only") from None
        try:
            artifacts.replace(target)
            os.link(rendered, document)
        except OSError:
            for path in target.iterdir():
                path.unlink()
            target.rmdir()
            raise


if __name__ == "__main__":
    raise SystemExit(run.main(["record", *sys.argv[1:]]))
