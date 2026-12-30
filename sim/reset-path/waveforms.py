#!/usr/bin/env python3
"""Comparator, filter and loaded-pin waveforms of two reset netlists (issue #83).

    python3 sim/reset-path/waveforms.py OUT RECORD_ID

Runs `dip_probe.py`'s deck locally, one corner at a time, for the earlier
export and the current one: the cold `wcs` step from 1.08 V and the 1 µs dip
at 1.32 V. Each netlist's deadline is taken from the falling trip its own
campaign measured at that point. Appends `records/RECORD_ID.md` with one SVG
per panel and the plotted samples. Needs `PDK_ROOT`.
"""

from __future__ import annotations

import bisect
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import dip_probe  # noqa: E402
import grid  # noqa: E402
import run  # noqa: E402

NETLISTS = {"earlier": HERE / "candidates" / "export_975cc744.spice", "export": run.NETLIST}
#: (file stem, event, supply, traced time from the start of the fall in s)
PANELS = (("step-wcs-m40-108", "step", 1.08, 45e-6), ("dip-wcs-m40-132", "dip", 1.32, 8e-6))
CORNER, TEMP = "wcs", -40
TRACES = (("cmp", "comparator cmp", "#c0392b"), ("flt", "filter flt", "#2471a3"),
          ("rst_n", "loaded pin RST_N", "#1e8449"), ("vdd", "VDD", "#777777"))
SAMPLES = 900
W, H, LEFT, TOP, GAP = 900, 200, 60, 40, 40


def trip(netlist: Path, vc: float) -> float:
    latest, _ = grid.merged(hashlib.sha256(netlist.read_bytes()).hexdigest())
    return latest[f"full_{CORNER}_m{-TEMP}_{round(vc * 100)}"]["m_vfall"]


def sample(v: dict, t0: float, span: float) -> dict[str, list[float]]:
    """Linear interpolation of each plotted node on an even time base."""
    times = [span * i / (SAMPLES - 1) for i in range(SAMPLES)]
    out = {"t_us": [round(t * 1e6, 4) for t in times]}
    for node, _, _ in TRACES:
        values = []
        for t in times:
            k = min(max(bisect.bisect_left(v["time"], t0 + t), 1), len(v["time"]) - 1)
            a, b = v["time"][k - 1], v["time"][k]
            f = 0.0 if b == a else min(max((t0 + t - a) / (b - a), 0.0), 1.0)
            values.append(round(v[node][k - 1] + f * (v[node][k] - v[node][k - 1]), 4))
        out[node] = values
    return out


def svg(title: str, rows: dict[str, dict], deadlines: dict[str, float | None], span: float) -> str:
    height = TOP + len(rows) * (H + GAP) + 20
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W + LEFT + 20}" height="{height}" '
           'font-family="sans-serif" font-size="12">', '<rect width="100%" height="100%" fill="white"/>',
           f'<text x="{LEFT}" y="16" font-size="14">{title}</text>']
    out += [f'<text x="{LEFT + 190 * i}" y="32" fill="{color}">{label}</text>'
            for i, (_, label, color) in enumerate(TRACES)]
    x = lambda t_us: LEFT + W * t_us / (span * 1e6)
    for i, (label, data) in enumerate(rows.items()):
        y0 = TOP + i * (H + GAP) + 16
        y = lambda volts: y0 + H * (1 - volts / 1.4)
        out.append(f'<text x="{LEFT}" y="{y0 - 3}">{label}</text>')
        for volts in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4):
            out.append(f'<path d="M{LEFT} {y(volts):.1f}H{LEFT + W}" stroke="#ddd"/>'
                       f'<text x="{LEFT - 34}" y="{y(volts) + 4:.1f}">{volts:.1f} V</text>')
        for k in range(9):
            t = span * 1e6 * k / 8
            out.append(f'<text x="{x(t) - 8:.1f}" y="{y0 + H + 14}">{t:g} µs</text>')
        if deadlines[label] is not None:
            at = x(deadlines[label])
            out.append(f'<path d="M{at:.1f} {y0}V{y0 + H}" stroke="black" stroke-dasharray="4 3"/>'
                       f'<text x="{at + 4:.1f}" y="{y0 + 12}">3 µs deadline</text>')
        for node, _, color in TRACES:
            points = " ".join(f"{x(t):.1f},{y(v):.1f}" for t, v in zip(data["t_us"], data[node]))
            out.append(f'<polyline fill="none" stroke="{color}" stroke-width="1.5" points="{points}"/>')
    return "\n".join([*out, "</svg>", ""])


def main(argv: list[str]) -> int:
    out, record_id = Path(argv[0]).resolve(), argv[1]
    bundle = HERE / "records" / record_id
    bundle.mkdir(exist_ok=False)
    dip_probe.STEP_TRACE_S = max(span for _, event, _, span in PANELS if event == "step")
    lines = [f"# Record {record_id}: comparator, filter and pin waveforms (issue #83)", "",
             f"Local single-point transients of `dip_probe.py`'s deck at `{CORNER}`, {TEMP} °C. "
             "Ideal reference, 10 pF and 100 kΩ load, schematic devices.", ""]
    lines += [f"- `{label}`: `{path.relative_to(HERE.parents[1])}`, SHA-256 "
              f"`{hashlib.sha256(path.read_bytes()).hexdigest()}`" for label, path in NETLISTS.items()]
    lines += ["", "| Panel | Netlist | Falling trip (V) | Pin ≤ 0.20 V, from overdrive entry (µs) | "
              "Max pin from deadline to end of trace (V) | Min pin through the event (V) |", "|---|---|---:|---:|---:|---:|"]
    samples = {}
    for stem, event, vc, span in PANELS:
        rows, deadlines = {}, {}
        w, _ = dip_probe.wave(vc)
        fall, fall_end = w.marks[f"fall_{event}"]
        for label, path in NETLISTS.items():
            v, _ = dip_probe.probe(CORNER, TEMP, vc, path.read_text(), out / label)
            vfall = trip(path, vc)
            times, pin = v["time"], v["rst_n"]
            # The probe's step never recovers: its trace ends inside the hold.
            stop = w.marks[f"rise_{event}"][0] if event == "dip" else fall + span
            during = [p for t, p in zip(times, pin) if fall <= t <= stop]
            delay = after = deadline = None
            if event == "step":
                level = run.VALID_V
                entry = fall + (vc - (vfall - run.OVERDRIVE_V)) / (vc - level) * (fall_end - fall)
                deadline = (entry + run.DEADLINE_S - fall) * 1e6
                low = next((t for t, p in zip(times, pin) if t >= fall and p <= run.VALID_LOW_V), None)
                delay = None if low is None else (low - entry) * 1e6
                after = max(p for t, p in zip(times, pin) if entry + run.DEADLINE_S <= t <= stop)
            key = f"{label} ({path.name})"
            rows[key], deadlines[key] = sample(v, fall, span), deadline
            samples[f"{stem}/{label}"] = rows[key]
            show = lambda value: "—" if value is None else f"{value:.3f}"
            lines.append(f"| `{stem}` | {label} | {vfall:.4f} | {show(delay)} | {show(after)} | {min(during):.3f} |")
        (bundle / f"{stem}.svg").write_text(svg(f"{event}, {CORNER} {TEMP} °C, {vc:g} V", rows, deadlines, span))
    lines += [""] + [f"![{stem}]({record_id}/{stem}.svg)" for stem, *_ in PANELS]
    lines += ["", f"The plotted samples are in `{record_id}/samples.json.gz`.", ""]
    (bundle / "samples.json.gz").write_bytes(gzip.compress(json.dumps(samples).encode(), mtime=0))
    (HERE / "records" / f"{record_id}.md").write_text("\n".join(lines))
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
