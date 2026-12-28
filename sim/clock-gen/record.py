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
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys_path = HERE.parent
import sys  # noqa: E402

sys.path.insert(0, str(sys_path))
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
        by.setdefault(r.get("solver") or run.SOLVER, []).append(uid)
    if len(by) == 1:
        return f"`.options {run.SOLVER}` in every deck"
    return "; ".join(f"`.options {s}` in {', '.join(f'`{u}`' for u in us)}" for s, us in by.items())


def markdown(results: dict, record_id: str, ngspice: str, pdk: str) -> str:
    fast = run.Unit("fast10us", "max")
    units = [u for u in run.UNITS if u.uid in results]
    passed = [u for u in units if results[u.uid].get("pass")]
    lines = [f"# Record {record_id}: clock_gen at tt, a loaded generator whose transient completes and counts by two",
             "",
             (f"> **{'PASS' if len(passed) == len(run.UNITS) else 'FAIL'}: {len(passed)} of {len(run.UNITS)} units pass.** "
              if len(units) == len(run.UNITS) else
              f"> **PARTIAL RECORD: {len(units)} of {len(run.UNITS)} units have results; {len(passed)} passes.** "
              "`n/a` means the unit was not run, not that it failed. ")
             + "A unit passes only if its transient reached the stated stop time and every full chop period "
             "in its window met the counting conditions below. An aborted transient is a failure and its "
             "solver message is quoted.",
             "",
             "`tt` feasibility results at 27 C and 1.20 V, schematic level, from a discharged rail "
             "(`uic`; no `.ic`, `.nodeset`, external clock, reset or forced bias). **Mismatch was not "
             "sampled**, no other corner or temperature was run, and there are no layout parasitics. "
             "No spec row or bound is graded here; the current is compared with the design note's "
             "budget as a number, not as a verdict.",
             "",
             "## Circuit and load",
             "",
             f"- Generator: `design/clock_gen.spice` (`clock_gen`), sha256 "
             f"`{next(iter(results.values())).get('netlist_sha256', '?')}`: a five-stage ring on "
             "12.5 um MIM capacitors, buffered to `osc`; a divide-by-two of two C2MOS latches "
             "(dynamic, 30 fF hold capacitors, no feedback device) giving `chop`; a one-hot ring "
             "counter of three more on chop rising edges (`d1 = q1 nor q2`, `d2 = q1`, `d3 = q2`; "
             "every one of its eight states reaches the one-hot cycle within two clocks).",
             f"- Load: the core's switch-gate inputs, as sized in `design/ptat_ctat_core.spice`, "
             f"sha256 `{next(iter(results.values())).get('core_netlist_sha256', '?')}`. Every gate "
             "of the issue's table is a real device of that size with drain, source and bulk on its "
             "rail (no channel current; the driver sees its gate capacitance): `chop` drives 8 PMOS "
             "4/0.3 and 8 NMOS 2/0.3, each `pk` drives 3 NMOS 2/0.3. The four complement inverters "
             "(PMOS 2/0.13, NMOS 1/0.13) are the core's own and drive the complement gates "
             "(`chopb`: 8 PMOS 4/0.3 and 8 NMOS 2/0.3; each `pkb`: 3 PMOS 4/0.3) from `ldd`, a copy "
             "of the supply through a 0 V source, so **the reported generator current excludes the "
             "inverters' own supply current but includes the gate charge their inputs take from the "
             "generator's output drivers**.",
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
             f"- Solver: {solver_text(results)}. Second-order Gear (`method=gear` alone) and "
             "trapezoidal both abort this deck with \"timestep too small\" at a ring, buffer or "
             "latch node, in the quiet ramp as well as while the clock runs, at every cshunt, "
             "gmin, rshunt, reltol, vntol and itl setting tried; first-order Gear with 10 fF of "
             "`cshunt` completed every probe (160 us at 500 ns, 100 ns and 20 ns steps; 1.11 ms at "
             "20 ns). The capacitors stand in for the junction and overlap capacitance of the "
             "latches' stack mid-nodes, which are near-floating while a latch is opaque, and they "
             "slow the ring by about 5 % (397.9 kHz without them on the ring alone). "
             "`abstol=1e-9` A relaxes the convergence floor for the same nodes.",
             "- Step scheme: the fast ramp runs one plain cap, 20 ns (`max`) and 10 ns (`half`). "
             "The slow ramp keeps a 200 ns cap while the rail is too low for the ring to run, and an "
             "isolated XSPICE `triangle` source (the reset-path scheme: it drives a 1 k resistor and "
             f"touches neither the DUT nor its supply) sets a breakpoint every {run.SLOW_FINE_S * 1e9:g} ns "
             f"from {run.TICK_FROM_S * 1e3:g} ms, where VDD = 0.96 V, to the end.",
             "",
             "## Results",
             "",
             "| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | I_VDD (uA) | I_load (uA) | I_gen (uA) | chop periods | max step in window (ns) | last phase edge after chop rise (ns) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u in units:
        r = results[u.uid]
        if r.get("pass"):
            lines.append(
                f"| `{u.uid}` | 1 | {int(r['points'])} | {r['wall_s']:.0f} | {_f(r['f_osc_hz'], 1e-3, fmt='{:.2f}')} | "
                f"{_f(r['f_chop_hz'], 1e-3, fmt='{:.2f}')} | {_f(r['idd_a'], 1e6)} | {_f(r['ild_a'], 1e6)} | "
                f"{_f(r['iclk_a'], 1e6)} | {r['periods']} | {_f(r['max_gap_s'], 1e9, fmt='{:.1f}')} | "
                f"{_f(r['handover_max_s'], 1e9, fmt='{:.0f}')} |")
        else:
            lines.append(f"| `{u.uid}` | 0 | {_f(r.get('points'), fmt='{:.0f}')} | {_f(r.get('wall_s'), fmt='{:.0f}')} | - | - | - | - | - | - | - | - |")
    lines += ["", "I_VDD is the whole bench's supply current averaged over the window; I_load the "
              "four load inverters' share through `Vld`; I_gen = I_VDD - I_load. The count covers "
              "every full chop period in the window; the partial periods at the window edges are "
              "left out.", ""]
    for u in units:
        r = results[u.uid]
        if not r.get("pass"):
            lines.append(f"- **`{u.uid}` did not pass:** {'; '.join(r.get('problems', [])[:3])}"
                         + (f"; solver message `{r['solver_message']}`" if r.get("solver_message") else ""))
    slow = results.get("slow100ms_max")
    if slow and not slow.get("pass"):
        lines += ["", "The slow ramp's abort is in its quiet part, before the ring runs (VDD = "
                  f"{1.2 * slow['tlast'] / run.WAVES['slow100ms']:.2f} V). Three earlier attempts of this "
                  "record's session aborted the same way at 29.0, 31.2 and 34.2 ms under the other "
                  "Gear order and 1 us and 200 ns caps; `design/clock_gen-note.md` says what is "
                  "known about it. The fast ramp crosses that voltage in one 20 ns step. **This is "
                  "a failure of the third acceptance check of #97, not a result in either direction "
                  "about the circuit at full rail.**"]
    lines.append("")
    # half-step comparison
    for wave in run.WAVES:
        if f"{wave}_half" not in {u.uid for u in run.UNITS}:
            continue
        a, b = results.get(f"{wave}_max"), results.get(f"{wave}_half")
        if a and b and a.get("pass") and b.get("pass"):
            df = (b["f_osc_hz"] - a["f_osc_hz"]) / a["f_osc_hz"] * 100
            di = (b["iclk_a"] - a["iclk_a"]) / a["iclk_a"] * 100
            lines += [f"### {wave}: maximum step against half", "",
                      "| step | f_osc (kHz) | I_gen (uA) | points | wall (s) |", "|---|---|---|---|---|",
                      f"| 20 ns | {a['f_osc_hz'] * 1e-3:.2f} | {a['iclk_a'] * 1e6:.3f} | {int(a['points'])} | {a['wall_s']:.0f} |"
                      if wave == "fast10us" else
                      f"| {run.SLOW_FINE_S * 1e9:g} ns tick ({run.SLOW_TMAX * 1e9:g} ns elsewhere) | {a['f_osc_hz'] * 1e-3:.2f} | {a['iclk_a'] * 1e6:.3f} | {int(a['points'])} | {a['wall_s']:.0f} |",
                      f"| 10 ns | {b['f_osc_hz'] * 1e-3:.2f} | {b['iclk_a'] * 1e6:.3f} | {int(b['points'])} | {b['wall_s']:.0f} |"
                      if wave == "fast10us" else
                      f"| 10 ns tick (200 ns elsewhere) | {b['f_osc_hz'] * 1e-3:.2f} | {b['iclk_a'] * 1e6:.3f} | {b['points']} | {b['wall_s']:.0f} |",
                      "",
                      f"Halving the step moves the oscillator frequency by {df:+.2f} % and the generator "
                      f"current by {di:+.2f} %. The count itself is step-independent: both pass. "
                      "The frequency is the count-derived value over the window, not a zero-crossing fit.", ""]
        elif a or b:
            lines += [f"### {wave}: maximum step against half", "",
                      "Both steps did not pass, so there is no half-step comparison for this waveform.", ""]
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
              "```sh", f"export PDK_ROOT=<open_pdks root>    # ihp-sg13g2 {pdk}",
              "python3 sim/clock-gen/run.py generate",
              *[f"python3 sim/clock-gen/run.py local sim/clock-gen/_build/record {u.wave} {u.step}" for u in run.UNITS],
              "python3 sim/clock-gen/run.py record sim/clock-gen/_build/record " + record_id,
              "```", "",
              f"Single decks run locally with `ngspice -b` ({run.NGSPICE_MIN_MAJOR} or later; this record: "
              f"ngspice-{ngspice}, IHP-Open-PDK {pdk}, `tt`). `set num_threads=1` is in every deck: "
              "the OpenMP threads made a 3000-point probe 300 times slower on a loaded worker.",
              ""]
    return "\n".join(lines)


def write_record(out: Path, record_id: str) -> None:
    results = run.collect(out)
    if not results:
        raise SystemExit(f"no results under {out}")
    directory = HERE / "records"
    target = directory / record_id
    if target.exists() or (directory / f"{record_id}.md").exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    directory.mkdir(exist_ok=True)
    target.mkdir()
    for uid, r in results.items():
        d = out / uid
        deck = d / f"{uid}.spice"
        if deck.exists():
            r["solver"] = run.solver_of(deck)
        (target / f"{uid}.verdict.json.gz").write_bytes(gzip.compress(json.dumps(r, indent=1).encode(), mtime=0))
        for name in ("stdout.txt", "stderr.txt"):
            if (d / name).exists():
                (target / f"{uid}.{name}.gz").write_bytes(gzip.compress((d / name).read_bytes(), mtime=0))
        deck = d / f"{uid}.spice"
        if deck.exists():
            (target / f"{uid}.spice.gz").write_bytes(gzip.compress(deck.read_bytes(), mtime=0))
    (directory / f"{record_id}.md").write_text(
        markdown(results, record_id, run.ngspice_version(), _pdk_version()) + "\n")


def _pdk_version() -> str:
    root = run.os.environ.get("PDK_ROOT")
    for candidate in (root, str(Path.home() / "share" / "pdk"), "/usr/share/pdk"):
        marker = Path(candidate) / "ihp-sg13g2" / ".fetched-version" if candidate else None
        if marker and marker.exists():
            return marker.read_text().strip()
    return "unknown"


if __name__ == "__main__":
    raise SystemExit(run.main(["record", *sys.argv[1:]]))
