#!/usr/bin/env python3
"""Transient probe of the reset filter's internal nodes (issue #83).

    python3 sim/reset-path/dip_probe.py CORNER TEMP VDD OUT [--netlist FILE]

Runs, at one corner and temperature: both cold-start pauses of run.py's cold
bench (10 µs and 100 µs ramps to 0.4 V, 100 µs pause), then the released-state
1 µs dip to 0.60 V with its recovery, the 3 µs fault at 0.60 V and the
released-to-0.4 V step of run.py's dips bench. It writes the supply, the
comparator's internal nodes, the filter node and the loaded pin around each
event with `wrdata`, and prints the highest loaded pin of each pause. The deck
is run.py's (ideal reference, section 1 load, fine clock in the event
windows); `--netlist` probes a candidate subcircuit in place of the export.
Standard library only; one corner, one analysis: a local debug probe, never
a grid.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

import run  # noqa: E402

#: Node order of the wrdata columns.
NODES = ("vdd", "vsense", "oa", "na", "tail", "nb", "cmp_b", "cmp", "flt", "rst_i", "rst_n")
INTERNAL = {"vdd": "v(vdd)", "rst_n": "v(rst_n)"}
SETTLE_S = 200e-6            # released hold before the dip: 167 τ, no 2 ms wait
AFTER_S = 6e-6               # traced past the end of each recovery edge
STEP_TRACE_S = 12e-6         # traced into the 0.4 V hold
FINE_S = 5e-6 / 1000         # 5 ns samples in every traced window
COLD_S = (run.RATE_100US, run.RATE_FAST)


def wave(vc: float) -> tuple[run.Wave, dict[str, tuple[float, float]]]:
    """Ramp, released hold, 1 µs dip, 3 µs fault, step to 0.4 V; the traced windows."""
    w = run.Wave()
    w.to(vc, rate=run.RATE_100US, name="ramp")
    w.hold(SETTLE_S)
    windows = {}
    for name, hold in (("dip", run.REJECT_S), ("fault", run.FAULT_S)):
        w.to(run.IMMUNITY_V, edge=run.EDGE_S, name=f"fall_{name}")
        w.hold(hold)
        w.to(vc, edge=run.EDGE_S, name=f"rise_{name}")
        a, b = w.marks[f"fall_{name}"][0], w.marks[f"rise_{name}"][1]
        windows[name] = (a - run.PAD_S, b + AFTER_S)
        w.hold(SETTLE_S)
    w.to(run.VALID_V, edge=run.EDGE_S, name="fall_step")
    a, b = w.marks["fall_step"]
    windows["step"] = (a - run.PAD_S, b + STEP_TRACE_S)
    w.hold(STEP_TRACE_S)
    return w, windows


def cold_windows(rate: float) -> tuple[run.Wave, dict[str, tuple[float, float]]]:
    """run.cold_wave at one rate, with the pause's start (the measured hold) named."""
    w = run.cold_wave(1.2, rate)
    a, b = w.marks["ramp"][1], w.marks["resume"][1]
    return w, {"cold_pause": (a - 2e-6, a + 10e-6), "cold_resume": (b - 2e-6, b + 10e-6)}


def clock(windows: dict[str, tuple[float, float]]) -> list[str]:
    points = [(0.0, 0.0)]
    for start, stop in windows.values():
        points += [(start - 2 * FINE_S, 0.0), (start - FINE_S, 1.0),
                   (stop + FINE_S, 1.0), (stop + 2 * FINE_S, 0.0)]
    return [run.pwl("windows", points), "Bclock_en clock_en 0 V = v(windows)",
            "Aclock clock_en tick dip_clock", "Rtick tick 0 1k",
            f".model dip_clock triangle(cntl_array=[0 1] freq_array=[1 {run._f(1.01 / FINE_S)}])"]


def deck(corner: str, temp: int, vc: float, netlist: str, out: Path) -> str:
    c = resolve_corners([corner])[0]
    sections = dict(zip(FAMILIES, c.sections))
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    w, windows = wave(vc)
    colds = {f"cold{round(1.2 / rate * 1e6)}": cold_windows(rate) for rate in COLD_S}
    vectors = [INTERNAL.get(n, f"v(xdut.{n})") for n in NODES]
    # run.py's sources with its dips waveform replaced by this probe's (same gain vd).
    source_lines = [ln for ln in run.sources(vc) if not ln.startswith("Vpdip ")]
    lines = [f"* por_reset filter probe {corner} {temp} {vc:g}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in run.FAMILY_LIBS.items()],
             f".temp {temp}", *source_lines, run.pwl("pdip", w.points),
             "Xdut vdd 0 vref rst_n por_reset",
             "* spec section 1 reset load: 10 pF to VSS and 100 kΩ to VDD",
             "Cload rst_n 0 10p", "Bload vdd rst_n I = v(vdd, rst_n) / v(rl)",
             *run.dut_netlist("full", netlist), ".save " + " ".join(vectors)]
    # Each cold ramp has its own gain source summed into the rail.
    for name, (cw, _) in colds.items():
        lines += [run.pwl(f"p{name}", cw.points), f"Vv{name} v{name} 0 0",
                  f"B{name}x {name}x 0 V = v(v{name})*v(p{name})"]
    lines[lines.index(next(ln for ln in lines if ln.startswith("Bv vddx 0 ")))] = (
        "Bv vddx 0 V = v(search) + v(search4) + v(l)*v(ptri) + v(d)*v(pdip) + v(b)*v(pgate) "
        "+ v(c1)*v(pcold1) + v(c2)*v(pcold2) + v(n)*v(pnpu) + "
        + " + ".join(f"v({name}x)" for name in colds))
    lines += [*clock(windows), ".control",
              *[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in run.OSDI],
              "set num_threads=1", "set numdgt=12", "set measureprec=12",
              f"let fault_bottom = -1", *[f"let const.rec{i} = 0" for i in range(len(run.RECOVERY))]]
    for name, (cw, cwin) in colds.items():
        hold = (cwin["cold_pause"][0], cwin["cold_pause"][0] + run.PAUSE_S - 2e-6)
        lines += [f"alter v{name} = 1", run.hold_ticks(cwin["cold_pause"]),
                  *run.transient(run._f(run.DIP_MAX_STEP_S), cw.t),
                  run.hold_ticks(),
                  f"meas tran m_{name}_max MAX v(rst_n) FROM={run._f(hold[0])} TO={run._f(hold[1])}",
                  f"alter v{name} = 0", "destroy all"]
    lines += ["alter vd = 1", "alter vl = 0", "alter vb = 0",
              *run.transient(run._f(run.DIP_MAX_STEP_S), w.t),
              f"wrdata {out} " + " ".join(vectors), ".endc", ".end", ""]
    return "\n".join(lines)


def read_wrdata(text: str) -> dict[str, list[float]]:
    rows = [[float(x) for x in ln.split()] for ln in text.splitlines() if ln.strip()]
    if not rows or len(rows[0]) != 2 * len(NODES):
        raise ValueError(f"expected {2 * len(NODES)} columns, got {len(rows[0]) if rows else 0}")
    return {n: [r[2 * i + 1] for r in rows] for i, n in enumerate(NODES)} | {"time": [r[0] for r in rows]}


def probe(corner: str, temp: int, vc: float, netlist: str, directory: Path) -> tuple[dict, dict]:
    """The dips vectors and the highest loaded pin of each cold pause (V)."""
    directory.mkdir(parents=True, exist_ok=True)
    tag = f"{corner}_{str(temp).replace('-', 'm')}_{round(vc * 100)}"
    path, out = directory / f"dip_{tag}.spice", directory / f"dip_{tag}.txt"
    path.write_text(deck(corner, temp, vc, netlist, out))
    result = subprocess.run(["ngspice", "-b", str(path)], capture_output=True, text=True, timeout=1800)
    if result.returncode or not out.is_file():
        raise RuntimeError(result.stdout[-2000:] + result.stderr[-2000:])
    cold = {m.group(1): float(m.group(2)) for m in re.finditer(r"m_(cold\d+)_max\s*=\s*([-+0-9.eE]+)", result.stdout)}
    return read_wrdata(out.read_text()), cold


def summary(v: dict, vc: float, cold: dict) -> list[str]:
    """Extremes and crossings per event, in µs from the start of the fall."""
    w, windows = wave(vc)
    out = ["cold start, highest pin in the 0.4 V pause: "
           + ", ".join(f"{round(1.2 / r * 1e6)} µs ramp {cold[f'cold{round(1.2 / r * 1e6)}'] * 1e3:.2f} mV"
                       for r in COLD_S)]
    for name in ("dip", "fault", "step"):
        a, b = w.marks[f"fall_{name}"][0], windows[name][1]
        idx = [i for i, t in enumerate(v["time"]) if a <= t <= b]
        t0 = a
        flt, pin = [v["flt"][i] for i in idx], [v["rst_n"][i] for i in idx]
        vdd = [v["vdd"][i] for i in idx]
        cmp_, cmp_b = [v["cmp"][i] for i in idx], [v["cmp_b"][i] for i in idx]
        k = min(range(len(flt)), key=lambda j: flt[j])
        low = next((j for j, x in enumerate(pin) if x <= run.VALID_LOW_V), None)
        half = [x / 2 for x in vdd]

        def cross(seq, ref, falling: bool):
            """First interpolated crossing of `ref` (a level or a per-sample vector), in µs from the fall."""
            level = [ref] * len(seq) if isinstance(ref, (int, float)) else ref
            for j in range(len(seq) - 1):
                above, nxt = seq[j] > level[j], seq[j + 1] > level[j + 1]
                if above != nxt and (not nxt) == falling:
                    dt = v["time"][idx[j + 1]] - v["time"][idx[j]]
                    return (v["time"][idx[j]] - t0 + (seq[j] - level[j]) / (seq[j] - seq[j + 1]) * dt) * 1e6
            return None
        out.append(f"{name}: flt min {min(flt):.3f} V at {(v['time'][idx[k]] - t0) * 1e6:.3f} µs; "
                   f"pin min {min(pin):.3f} V / max {max(pin):.3f} V; "
                   f"cmp falls below half rail at {fmt(cross(cmp_, half, True))} µs, "
                   f"rises at {fmt(cross(cmp_, half, False))} µs; "
                   f"cmp_b rises at {fmt(cross(cmp_b, half, False))} µs; "
                   f"pin <= 0.20 V at {fmt(None if low is None else (v['time'][idx[low]] - t0) * 1e6)} µs")
    return out


def fmt(x):
    return "never" if x is None else f"{x:.3f}"


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="dip_probe.py", allow_abbrev=False)
    p.add_argument("corner"); p.add_argument("temp", type=int); p.add_argument("vdd", type=float)
    p.add_argument("out", type=Path); p.add_argument("--netlist", type=Path, default=run.NETLIST)
    a = p.parse_args(argv)
    v, cold = probe(a.corner, a.temp, a.vdd, a.netlist.read_text(), a.out)
    print(f"{a.corner} {a.temp} °C, VDD {a.vdd:g} V ({a.netlist.name})")
    for line in summary(v, a.vdd, cold):
        print("  " + line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
