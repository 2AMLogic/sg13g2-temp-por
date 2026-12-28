#!/usr/bin/env python3
"""Append-only record of the clock_gen feasibility bench (issue #97).

    python3 sim/clock-gen/run.py record OUT ID   # from run.py

writes `records/ID.md` and `records/ID/` (every unit's verdict and stdout,
gzipped). Nothing here grades a spec row: the record states the conditions
written down in run.py before the runs, the results, and whether each unit
passed those conditions. Standard library only.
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


def _f(x, scale=1.0, unit="", fmt="{:.3f}"):
    return "-" if x is None else fmt.format(x * scale) + unit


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


def markdown(results: dict, record_id: str) -> str:
    fast = run.Unit("fast10us", "max")
    units = [u for u in run.UNITS if u.uid in results]
    passed = [u for u in units if results[u.uid].get("pass")]
    lines = [f"# Clock generator TT feasibility, {record_id}", "",
             (f"> **{'PASS' if len(passed) == len(run.UNITS) else 'FAIL'}: {len(passed)} of {len(run.UNITS)} units pass.**"
              if len(units) == len(run.UNITS) else
              f"> **PARTIAL RECORD: {len(units)} of {len(run.UNITS)} units have results; {len(passed)} passes.**"),
             "",
             "`tt` schematic-level feasibility at 27 C and 1.20 V, starting from a discharged rail "
             "(`uic`, with no external clock, reset, `.ic`, `.nodeset` or forced bias). "
             "**Mismatch was not sampled**. Comparisons to the design note's current budget "
             "are informational.",
             "",
             "## Circuit and load",
             "",
             "- Generator (`design/clock_gen.spice`): five-stage capacitor-loaded ring, C2MOS "
             "divide-by-two and one-hot phase counter.",
             "- Load (`design/ptat_ctat_core.spice`): each switch gate is represented by a MOSFET of "
             "the core device's size, with drain, source and bulk tied to its rail. `chop` drives "
             "eight 4/0.3 PMOS and eight 2/0.3 NMOS gates. Each phase drives three 2/0.3 NMOS gates. "
             "The four replica complement inverters drive the corresponding complement gates "
             "from their separately measured supply `ldd`.",
             "",
             "## Conditions, written down before the runs (`sim/clock-gen/run.py`)",
             "",
             f"- Supply: a PWL ramp from 0 V to 1.20 V in 10 us (`fast10us`) or 100 ms (`slow100ms`), then flat. "
             f"Stop time ramp + {run.SETTLE_S * 1e6:g} us + {run.HOLD_S * 1e3:g} ms; the window is the last "
             f"{run.HOLD_S * 1e3:g} ms, so it lies after VDD has reached 1.20 V: "
             f"[{fast.window[0] * 1e3:.2f}, {fast.window[1] * 1e3:.2f}] ms for the fast ramp and "
             f"[{run.Unit('slow100ms', 'max').window[0] * 1e3:.2f}, {run.Unit('slow100ms', 'max').window[1] * 1e3:.2f}] ms for the slow one.",
             f"- Counting: a signal is high after rising through {run.V_HI:g} V and low after falling "
             f"through {run.V_LO:g} V (linear interpolation between samples); `osc`, `chop`, `p1`, `p2`, "
             f"`p3` and `vdd` are saved. Over every full chop period in the window: exactly "
             f"{run.OSC_RISES_PER_CHOP} oscillator rising crossings, one in each chop half; exactly "
             f"{run.PHASE_EDGES_PER_CHOP} phase crossings, all within {run.GUARD_S * 1e9:g} ns before "
             f"or {run.HANDOVER_S * 1e6:g} us after the chop rising crossing; exactly one phase high; "
             "and the high phase advancing p1 -> p2 -> p3 -> p1. The oscillator node is `xdut.osc`.",
             f"- Solver settings from the archived decks: {solver_text(results)}.",
             "- Waveforms must cover both window endpoints and stay within the sampling bound "
             "reported for each unit below.",
             "",
             "## Run inputs",
             "",
             "| unit | ngspice | IHP-Open-PDK | transient step cap (ns) | window step bound (ns) |",
             "|---|---|---|---|---|",
             *[f"| `{u.uid}` | {results[u.uid].get('ngspice_version', 'unknown')} | "
               f"{results[u.uid].get('pdk_version', 'unknown')} | "
               f"{_f(results[u.uid].get('slow_tmax_s') or results[u.uid].get('tmax_s'), 1e9, fmt='{:g}')} | "
               f"{_f(results[u.uid].get('window_step_s'), 1e9, fmt='{:g}')} |" for u in units],
             "",
             "| unit | generator netlist SHA-256 | core netlist SHA-256 | deck SHA-256 |",
             "|---|---|---|---|",
             *[f"| `{u.uid}` | `{results[u.uid].get('netlist_sha256', 'unknown')}` | "
               f"`{results[u.uid].get('core_netlist_sha256', 'unknown')}` | "
               f"`{results[u.uid].get('deck_sha256', 'unknown')}` |" for u in units],
             "",
             "## Results",
             "",
             "| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | I_VDD (uA) | I_load (uA) | I_gen (uA) | chop periods | max step in window (ns) | last phase edge after chop rise (ns) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u in units:
        r = results[u.uid]
        row = (u.uid, int(bool(r.get("pass"))), _f(r.get("points"), fmt="{:.0f}"),
               _f(r.get("wall_s"), fmt="{:.0f}"), _f(r.get("f_osc_hz"), 1e-3, fmt="{:.2f}"),
               _f(r.get("f_chop_hz"), 1e-3, fmt="{:.2f}"), _f(r.get("idd_a"), 1e6),
               _f(r.get("ild_a"), 1e6), _f(r.get("iclk_a"), 1e6), r.get("periods", "-"),
               _f(r.get("max_gap_s"), 1e9, fmt="{:.1f}"), _f(r.get("handover_max_s"), 1e9, fmt="{:.0f}"))
        lines.append("| " + " | ".join([f"`{row[0]}`", *map(str, row[1:])]) + " |")
    lines += ["", "I_VDD is the whole bench's supply current averaged over the window; I_load the "
              "four load inverters' share through `Vld`; I_gen = I_VDD - I_load. The count covers "
              "every full chop period in the window; the partial periods at the window edges are "
              "left out.", ""]
    for u in units:
        r = results[u.uid]
        if not r.get("pass"):
            problem = ". ".join(r.get("problems", [])[:3]) or "No passing grade was recorded"
            lines.append(f"- **`{u.uid}` did not pass.** {problem}."
                         + (f" Solver message `{r['solver_message']}`." if r.get("solver_message") else ""))
    lines.append("")
    a, b = results.get("fast10us_max"), results.get("fast10us_half")
    if a and b and a.get("pass") and b.get("pass"):
        df = (b["f_osc_hz"] - a["f_osc_hz"]) / a["f_osc_hz"] * 100
        di = (b["iclk_a"] - a["iclk_a"]) / a["iclk_a"] * 100
        lines += ["### Fast ramp step comparison", "",
                  f"Halving the maximum step changes oscillator frequency by {df:+.2f} % "
                  f"and generator current by {di:+.2f} %.", ""]
    budget = next((results[u.uid] for u in units if u.wave == "fast10us" and u.step == "max" and results[u.uid].get("pass")), None)
    if budget:
        i = budget["iclk_a"]
        lines += ["### Current against the design-note budget", "",
                  f"The loaded generator draws {i * 1e6:.2f} uA at 1.20 V and 27 C (`fast10us_max`), "
                  f"against the {run.CURRENT_BUDGET_A * 1e6:.1f} uA budget of `design/ptat_ctat_core-note.md` "
                  f"for the oscillator and divider: {'within' if i <= run.CURRENT_BUDGET_A else 'over'} the budget by "
                  f"{abs(i - run.CURRENT_BUDGET_A) * 1e9:.0f} nA. The load's gate charge is included, the "
                  "load inverters' own current is not. A comparison, not a spec verdict.", ""]
    lines += ["## Reproducing", "",
              "Set `PDK_ROOT` to the installed IHP-Open-PDK root. Run the units individually "
              "with ngspice and use a fresh output directory.", "", "```sh",
              *[f"CLOCK_GEN_SOLVER={shlex.quote(r['solver'])} "
                f"python3 sim/clock-gen/run.py local sim/clock-gen/_build/replay {u.wave} {u.step}"
                for u in units if (r := results[u.uid]).get('solver')],
              "python3 sim/clock-gen/run.py check sim/clock-gen/_build/replay",
              "```", "",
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
        rendered = stage / "record.md"
        rendered.write_text(markdown(results, record_id).rstrip() + "\n")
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
