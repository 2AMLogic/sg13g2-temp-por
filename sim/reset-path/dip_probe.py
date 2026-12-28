#!/usr/bin/env python3
"""Transient probe of the reset filter's internal nodes (issue #83).

    python3 sim/reset-path/dip_probe.py CORNER TEMP VDD OUT [--netlist FILE]

Measures both cold-start pauses at one corner and temperature (the 10 µs
and 100 µs ramp rates, each with a 100 µs pause at 0.4 V), then the released-state
1 µs dip to 0.60 V with its recovery, the 3 µs fault at 0.60 V and the
released-to-0.4 V step of run.py's dips bench. It writes the supply, the
comparator's internal nodes, the filter node and the loaded pin through the
released-state events with `wrdata`. It reports a cold pin peak only after
checking the supply extrema and largest time step across the pause. The deck
uses run.py's ideal reference and section 1 load. Pass `--netlist` to probe
a candidate subcircuit in place of the export.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402
from harness.graders import crossings  # noqa: E402
from harness.measurements import read_measurements  # noqa: E402

import run  # noqa: E402

#: Node order of the wrdata columns.
NODES = ("vdd", "vsense", "oa", "na", "tail", "nb", "cmp_b", "cmp", "flt", "rst_i", "rst_n")
INTERNAL = {"vdd": "v(vdd)", "rst_n": "v(rst_n)"}
SETTLE_S = 200e-6            # released hold before the dip: 167 τ, no 2 ms wait
AFTER_S = 6e-6               # traced past the end of each recovery edge
STEP_TRACE_S = 12e-6         # traced into the 0.4 V hold
FINE_S = 5e-9                # 5 ns samples in every traced window
COLD_RAMPS = (("cold100", run.RATE_100US), ("cold10", run.RATE_FAST))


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
    vectors = [INTERNAL.get(n, f"v(xdut.{n})") for n in NODES]
    # Keep the campaign's sources, selectors and load. Only the dip PWL is shorter.
    body = [run.pwl("pdip", w.points) if line.startswith("Vpdip ") else line
            for line in run.body("full", vc, netlist=netlist).splitlines()]
    lines = [f"* por_reset filter probe {corner} {temp} {vc:g}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in run.FAMILY_LIBS.items()],
             f".temp {temp}", *body, ".save " + " ".join(vectors),
             *clock(windows), ".control",
             *[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in run.OSDI],
             "set num_threads=1", "set numdgt=12", "set measureprec=12",
             *[f"let const.rec{i} = 0" for i in range(len(run.RECOVERY))],
             "alter vl = 0"]
    for i, (name, rate) in enumerate(COLD_RAMPS, 1):
        marks = run.cold_wave(vc, rate).marks
        start, stop = marks["ramp"][1], marks["resume"][0]
        bounds = f"FROM={run._f(start)} TO={run._f(stop)}"
        lines += [f"alter vc{i} = 1", *run.transient(run._f(FINE_S), stop),
                  f"meas tran m_{name}_max MAX v(rst_n) {bounds}",
                  f"meas tran m_{name}_vmin MIN v(vdd) {bounds}",
                  f"meas tran m_{name}_vmax MAX v(vdd) {bounds}",
                  *run.max_step(f"m_{name}_step", start, stop), f"alter vc{i} = 0"]
    lines += ["alter vd = 1", *run.transient(run._f(run.DIP_MAX_STEP_S), w.t),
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
    return read_wrdata(out.read_text()), cold_peaks(result.stdout)


def cold_peaks(stdout: str) -> dict[str, float]:
    """Accept a peak only from a resolved plateau at the intended supply."""
    measurements = read_measurements(stdout)
    peaks = {}
    for name, _ in COLD_RAMPS:
        prefix = f"m_{name}_"
        try:
            low, high, step, peak = (measurements[prefix + key] for key in ("vmin", "vmax", "step", "max"))
        except KeyError as missing:
            raise ValueError(f"{name} missing measurement {missing}") from missing
        if not run.VALID_V - 1e-9 <= low <= high <= run.VALID_V + 1e-9:
            raise ValueError(f"{name} VDD ranged from {low} to {high} V during the pause")
        if not 0 < step <= FINE_S + 1e-16:
            raise ValueError(f"{name} pause has a largest sample interval of {step} s")
        peaks[name] = peak
    return peaks


def half_rail_crossing(times: list[float], signal: list[float], rail: list[float],
                       direction: str) -> float | None:
    """First crossing of signal minus half its instantaneous rail, in µs from the fall."""
    margin = [v - supply / 2 for v, supply in zip(signal, rail)]
    events = crossings(times, margin, 0.0, direction)
    return events[0] * 1e6 if events else None


def summary(v: dict, vc: float, cold: dict) -> list[str]:
    """Extremes and crossings per event, in µs from the start of the fall."""
    w, windows = wave(vc)
    out = ["cold start, highest pin in the 0.4 V pause: "
           + ", ".join(f"{name.removeprefix('cold')} µs ramp {cold[name] * 1e3:.2f} mV" for name, _ in COLD_RAMPS)]
    for name in ("dip", "fault", "step"):
        a, b = w.marks[f"fall_{name}"][0], windows[name][1]
        idx = [i for i, t in enumerate(v["time"]) if a <= t <= b]
        t0 = a
        flt, pin = [v["flt"][i] for i in idx], [v["rst_n"][i] for i in idx]
        vdd = [v["vdd"][i] for i in idx]
        cmp_, cmp_b = [v["cmp"][i] for i in idx], [v["cmp_b"][i] for i in idx]
        k = min(range(len(flt)), key=lambda j: flt[j])
        low = next((j for j, x in enumerate(pin) if x <= run.VALID_LOW_V), None)
        times = [v["time"][i] - t0 for i in idx]
        out.append(f"{name}: flt min {min(flt):.3f} V at {(v['time'][idx[k]] - t0) * 1e6:.3f} µs; "
                   f"pin min {min(pin):.3f} V / max {max(pin):.3f} V; "
                   f"cmp falls below half rail at {fmt(half_rail_crossing(times, cmp_, vdd, 'fall'))} µs, "
                   f"rises at {fmt(half_rail_crossing(times, cmp_, vdd, 'rise'))} µs; "
                   f"cmp_b rises at {fmt(half_rail_crossing(times, cmp_b, vdd, 'rise'))} µs; "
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
