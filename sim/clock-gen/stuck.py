#!/usr/bin/env python3
"""The oscillator's rest state at tt (issue #88): stage curves and loop gain.

    python3 sim/clock-gen/stuck.py local OUT       # every deck here (ngspice -b), graded
    python3 sim/clock-gen/stuck.py record OUT ID   # append records/ID*

Three small-signal questions about the ring, from the exported netlist's own
lines at 27 C, each answered by its own ngspice deck:

1. Stage curves (`.dc`): the asymmetric first stage and a symmetric one, each
   driving the gates it drives in the ring. Their unity-gain inputs (V_IL,
   V_IH) and the outputs there (V_OH, V_OL) give the noise margin of every
   adjacent pair of stages. Where every margin is positive, any rest point of
   the ring has every node inside its stage's transition band, where the
   stage's gain exceeds one (design/clock_gen-note.md).
2. Loop gain (`.op`, `.ac`): the ring with its loop closed at DC through a 0 V
   source between the node stage 5 drives and the gate stage 1 reads, so the
   operating point is the closed ring's rest point. H = V(return) / V(inject)
   is the loop gain around it; the rest point has as many unstable poles as
   H's Nyquist plot makes clockwise encirclements of +1 (the zeros of 1 - H).
3. The negative control's waveform (`nostartup_fast10us_max`, the ring with
   its first stage made like the others): its transient aborts, and the part
   it did compute is graded for what the clocks did before the abort.

Standard library only; the PDK, corner and solver lines come from run.py.
"""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_stuck", HERE / "run.py")

STAGES = {"asym": (("XR1P", "XR1N"), ("XR2P", "XR2N")),
          "sym": (("XR5P", "XR5N"), ("XR1P", "XR1N", "XB0P", "XB0N"))}
RING = ("XR1P", "XR1N", "XRC1", "XR2P", "XR2N", "XRC2", "XR3P", "XR3N", "XRC3",
        "XR4P", "XR4N", "XRC4", "XR5P", "XR5N", "XRC5", "XB0P", "XB0N")
RING_ORDER = (("sym", "asym"), ("asym", "sym"), ("sym", "sym"))
CURVE_VDDS = (0.30, 1.08, 1.20, 1.32)
LOOP_VDDS = (0.30, 0.35, 0.40, 0.45, 0.50, 0.60, 0.70, 0.80, 0.90, 1.00, 1.08, 1.20, 1.32)
SWEEP_STEP_V = 2e-5
F_MIN_HZ, F_MAX_HZ, POINTS_PER_DECADE = 1.0, 1e9, 200
VARIANTS = ("full", "nostartup")
ARCHIVED_CONTROL = HERE / "records" / "2026-12-28-tt-three-waveforms" / "nostartup_fast10us_max.verdict.json.gz"
WINDING_TOLERANCE = 0.05


# ---------------------------------------------------------------------------
# Decks
# ---------------------------------------------------------------------------

def device_line(name: str, drain: str, gate: str, text: str) -> str:
    """The netlist's own line for `name`, with its drain and gate renamed."""
    line = next(ln for ln in run.dut_netlist(text) if ln.startswith(name + " "))
    parts = line.split()
    parts[1], parts[2] = drain, gate
    return " ".join(parts)


def deck_head(title: str, vdd: float) -> list[str]:
    """Libraries, temperature and solver as the bench decks have them, and the rail."""
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = run.resolve_corners([run.CORNER])[0]
    sections = dict(zip(run.FAMILIES, corner.sections))
    return [f"* {title}",
            *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in run.FAMILY_LIBS.items()],
            f".temp {run.TEMP}", f".options {run.SOLVER}", f"Vdd vdd 0 {vdd:g}", "Vss vss 0 0"]


def osdi_lines() -> list[str]:
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    return ["set num_threads=1", *[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in run.OSDI]]


def stage_deck(variant: str, vdd: float) -> str:
    """One ring stage driving the next stage's gate(s), swept input to output."""
    drive, loads = STAGES[variant]
    text = run.NETLIST.read_text()
    lines = [device_line(name, "out", "in", text) for name in drive]
    for name in loads:
        lines.append(device_line(name, "dum", "out", text))
    control = [*osdi_lines(), f"dc Vin 0 {vdd:g} {SWEEP_STEP_V:g}", "set numdgt=10",
               "wrdata curve.txt v(out)", "quit"]
    return "\n".join([*deck_head(f"clock_gen stage {variant} at {vdd:g} V", vdd),
                      f"Vin in 0 {vdd / 2:g}", *lines, ".control", *control, ".endc", ".end", ""])


def loop_deck(variant: str, vdd: float) -> str:
    """The ring and the buffer, with the loop closed through a 0 V source.

    Stage 5's output, its capacitor and the buffer read `brkout`; stage 1's
    gate reads `brkin`; `Vbrk` joins them. A copy of stage 1's gate hangs on
    `brkout`, so stage 5 drives the load it drives in the closed ring.
    """
    text = run.netlist_text(run.Unit("fast10us", "max", variant))
    lines = []
    for line in run.dut_netlist(text):
        name = line.split()[0]
        if name not in RING:
            continue
        if name in ("XR1P", "XR1N"):
            line = line.replace(" ro1 ", " brkin ")
        elif name in ("XR5P", "XR5N", "XRC5", "XB0P", "XB0N"):
            line = line.replace(" ro1 ", " brkout ")
        lines.append(line)
    replica = [device_line(name, "dum", "brkout", text).replace(name, "XD" + name, 1)
               for name in ("XR1P", "XR1N")]
    control = [*osdi_lines(), "op",
               "print " + " ".join(f"v({n})" for n in ("brkin", "brkout", "ro2", "ro3", "ro4", "ro5")),
               f"ac dec {POINTS_PER_DECADE} {F_MIN_HZ:g} {F_MAX_HZ:g}", "let H = v(brkout) / v(brkin)",
               "set numdgt=10", "wrdata loop.txt re(H) im(H)", "quit"]
    return "\n".join([*deck_head(f"clock_gen ring {variant} at {vdd:g} V", vdd),
                      "Vbrk brkout brkin DC 0 AC 1", *lines, *replica,
                      ".control", *control, ".endc", ".end", ""])


# ---------------------------------------------------------------------------
# Reading
# ---------------------------------------------------------------------------

def parse_wrdata(text: str) -> list[list[float]]:
    """Rows of an ngspice `wrdata` file: one scale column per vector."""
    rows = []
    for line in text.splitlines():
        if line.strip():
            rows.append([float(x) for x in line.split()])
    return rows


def curve_numbers(vin: list[float], vout: list[float]) -> dict:
    """V_OH, V_IL, V_M, V_IH and V_OL of one stage's DC transfer curve.

    The gain is -dv_out/dv_in between neighbouring samples; V_IL and V_IH
    are where it crosses one going up and coming down, interpolated, and
    V_OH and V_OL the output there. V_M is where the output meets the
    input. A curve whose gain never reaches one has no band: None.
    """
    gains = [-(b - a) / (y - x) for x, y, a, b in zip(vin, vin[1:], vout, vout[1:])]
    out = {"v_oh": None, "v_il": None, "v_m": None, "v_ih": None, "v_ol": None,
           "gain_max": max(gains, default=None), "gain_at_vm": None}
    diffs = [o - i for i, o in zip(vin, vout)]
    crossing = next((k for k in range(1, len(diffs)) if diffs[k - 1] * diffs[k] <= 0), None)
    if crossing is not None:
        x = diffs[crossing - 1] / (diffs[crossing - 1] - diffs[crossing])
        out["v_m"] = vin[crossing - 1] + x * (vin[crossing] - vin[crossing - 1])
        out["gain_at_vm"] = gains[min(crossing, len(gains) - 1)]
    up = [i for i in range(1, len(gains)) if gains[i - 1] < 1 <= gains[i]]
    down = [i for i in range(1, len(gains)) if gains[i - 1] >= 1 > gains[i]]
    if not up or not down:
        return out
    for key_v, key_o, index in (("v_il", "v_oh", up[0]), ("v_ih", "v_ol", down[-1])):
        x = (1 - gains[index - 1]) / (gains[index] - gains[index - 1])
        out[key_v] = vin[index] + x * (vin[index + 1] - vin[index])
        out[key_o] = vout[index] + x * (vout[index + 1] - vout[index])
    return out


def noise_margins(curves: dict[str, dict]) -> dict[str, dict]:
    """For each adjacent pair of ring stages, the two noise margins in volts."""
    out = {}
    for driver, receiver in RING_ORDER:
        d, r = curves.get(driver) or {}, curves.get(receiver) or {}
        high = None if d.get("v_oh") is None or r.get("v_ih") is None else d["v_oh"] - r["v_ih"]
        low = None if d.get("v_ol") is None or r.get("v_il") is None else r["v_il"] - d["v_ol"]
        out[f"{driver}->{receiver}"] = {"high_v": high, "low_v": low}
    return out


def nyquist(f: list[float], h: list[complex]) -> dict:
    """What the loop gain's Nyquist plot says about the rest point.

    `encirclements` is the number of clockwise turns H(jw) - 1 makes about
    the origin over w from 0 to infinity, doubled for the mirror half and
    rounded: the count of right-half-plane zeros of 1 - H, which is the count
    of unstable poles of the closed ring when H itself has none. The first
    crossing of the positive real axis (H real and above one) is where the
    plot passes +1; its |H| is the loop gain there.
    """
    args, previous = [], None
    for value in h:
        angle = math.atan2(value.imag - 0.0, value.real - 1.0)
        while previous is not None and angle - previous > math.pi:
            angle -= 2 * math.pi
        while previous is not None and previous - angle > math.pi:
            angle += 2 * math.pi
        args.append(angle)
        previous = angle
    winding = -(args[-1] - args[0]) / math.pi
    rounded = round(winding)
    first = None
    for i in range(1, len(f)):
        if h[i - 1].imag * h[i].imag < 0 and min(h[i - 1].real, h[i].real) > 1:
            x = h[i - 1].imag / (h[i - 1].imag - h[i].imag)
            first = {"f_hz": f[i - 1] * (f[i] / f[i - 1]) ** x,
                     "abs_h": h[i - 1].real + x * (h[i].real - h[i - 1].real)}
            break
    return {"encirclements": rounded, "winding": winding,
            "resolved": abs(winding - rounded) <= WINDING_TOLERANCE,
            "abs_h_dc": abs(h[0]), "first_positive_crossing": first}


def op_voltages(stdout: str) -> dict[str, float]:
    """The `print` lines of an `.op`: node -> volts."""
    out = {}
    for name, value in re.findall(r"^v\((\w+)\)\s*=\s*(-?[\d.e+-]+)", stdout, re.M):
        out[name] = float(value)
    return out


def control_grade(result: dict, raw_path: Path) -> dict:
    """What the control's waveform shows up to its last sample.

    The search for the first counting chop rise and the counting itself are
    run.py's, over [0, t_last] and the stretch from the first valid rise to
    t_last. A waveform that does not reach its last sample at the sampling
    bound yields no numbers.
    """
    u = run.CONTROL
    out = {"points": result.get("points"), "tlast_s": result.get("tlast"), "completed": result.get("completed"),
           "solver_message": result.get("solver_message"), "first_valid": None, "counted": None}
    if not raw_path.is_file():
        return out
    try:
        t, y = run.waveforms(raw_path)
    except (OSError, ValueError, IndexError) as exc:
        return {**out, "problems": [f"unreadable waveform: {exc}"]}
    tlast = t[-1]
    problems = run.coverage(t, y, u, 0.0, tlast)
    if problems:
        return {**out, "problems": problems}
    first = run.first_valid_crossing(t, y, u, 0.0, tlast, 0.0)
    out["first_valid"] = first
    if first["pass"]:
        out["counted"] = run.count(t, y, (first["t_valid_s"], tlast), u.window_step)
    return out


# ---------------------------------------------------------------------------
# Running
# ---------------------------------------------------------------------------

def ngspice(directory: Path, name: str, deck: str) -> tuple[dict, dict]:
    """Write and run one deck in `directory`; (its text's verdict, run facts)."""
    path = directory / f"{name}.spice"
    path.write_text(deck)
    t0 = time.monotonic()
    with (directory / f"{name}.stdout.txt").open("w") as so, (directory / f"{name}.stderr.txt").open("w") as se:
        code = subprocess.call(["ngspice", "-b", path.name], cwd=directory, stdout=so, stderr=se)
    wall = time.monotonic() - t0
    stdout = (directory / f"{name}.stdout.txt").read_text(errors="replace")
    return {"exit": code, "wall_s": wall, "solver_message": run.solver_message(
        (directory / f"{name}.stderr.txt").read_text(errors="replace")) if code else None,
        "stdout": stdout}, {"deck_sha256": run.sha256_of(path), "wall_s": wall, "exit": code}


def curves(out: Path) -> dict:
    results = {}
    for vdd in CURVE_VDDS:
        for variant in STAGES:
            name = f"stage_{variant}_{round(vdd * 100)}"
            directory = Path(tempfile.mkdtemp(prefix=f"{name}-", dir=out))
            text, facts = ngspice(directory, name, stage_deck(variant, vdd))
            numbers = {}
            if facts["exit"] == 0 and (directory / "curve.txt").is_file():
                rows = parse_wrdata((directory / "curve.txt").read_text())
                numbers = curve_numbers([r[0] for r in rows], [r[-1] for r in rows])
            results[f"{variant}@{vdd:g}"] = {"variant": variant, "vdd": vdd, **facts, **numbers,
                                             "directory": str(directory)}
            print(name, "exit", facts["exit"], f"{facts['wall_s']:.1f}s", numbers.get("v_il"), numbers.get("v_ih"))
    return results


def loops(out: Path) -> dict:
    results = {}
    for vdd in LOOP_VDDS:
        for variant in VARIANTS:
            name = f"loop_{variant}_{round(vdd * 100)}"
            directory = Path(tempfile.mkdtemp(prefix=f"{name}-", dir=out))
            text, facts = ngspice(directory, name, loop_deck(variant, vdd))
            entry = {"variant": variant, "vdd": vdd, **facts, "op_v": None, "nyquist": None}
            if facts["exit"] == 0 and (directory / "loop.txt").is_file():
                rows = parse_wrdata((directory / "loop.txt").read_text())
                f = [r[0] for r in rows]
                h = [complex(r[1], r[-1]) for r in rows]
                entry.update(op_v=op_voltages(text["stdout"]), nyquist=nyquist(f, h))
            results[f"{variant}@{vdd:g}"] = {**entry, "directory": str(directory)}
            n = entry["nyquist"] or {}
            print(name, "exit", facts["exit"], f"{facts['wall_s']:.1f}s",
                  "encirclements", n.get("encirclements"), "|H|", f"{n.get('abs_h_dc', 0):.3g}",
                  "first +real", n.get("first_positive_crossing"))
    return results


def control(out: Path) -> dict:
    """Run the control's own deck here and grade what it computed."""
    u = run.CONTROL
    directory = Path(tempfile.mkdtemp(prefix=f"{u.uid}-", dir=out))
    deck = run.deck(u, f"{u.uid}.raw")
    path = directory / f"{u.uid}.spice"
    path.write_text(deck)
    sources = run.run_inputs(u, run.netlist_text(u))
    t0 = time.monotonic()
    with (directory / "stdout.txt").open("w") as so, (directory / "stderr.txt").open("w") as se:
        code = subprocess.call(["ngspice", "-b", path.name], cwd=directory, stdout=so, stderr=se)
    wall = time.monotonic() - t0
    result = run.base_result(u, path, (directory / "stdout.txt").read_text(errors="replace"),
                             (directory / "stderr.txt").read_text(errors="replace"), code, wall,
                             raw_path=directory / f"{u.uid}.raw", sources=sources)
    result.update(backend="local", ngspice_version=run.ngspice_version(), pdk_version=run.pdk_version())
    grade = control_grade(result, directory / f"{u.uid}.raw")
    return {"result": result, "grade": grade, "directory": str(directory)}


def archived_control() -> dict:
    if not ARCHIVED_CONTROL.is_file():
        return {}
    with gzip.open(ARCHIVED_CONTROL, "rt") as stream:
        r = json.load(stream)
    return {k: r.get(k) for k in ("points", "tlast", "solver_message", "backend", "job_id", "deck_sha256")}


def local(out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    variants = {v: hashlib.sha256(run.netlist_text(run.Unit("fast10us", "max", v)).encode()).hexdigest()
                for v in VARIANTS}
    data = {"ngspice_version": run.ngspice_version(), "pdk_version": run.pdk_version(),
            "netlist_sha256": variants,
            "solver": run.SOLVER, "corner": run.CORNER, "temperature_c": run.TEMP,
            "sweep_step_v": SWEEP_STEP_V, "ac": {"f_min_hz": F_MIN_HZ, "f_max_hz": F_MAX_HZ,
                                                  "points_per_decade": POINTS_PER_DECADE},
            "curves": curves(out), "loops": loops(out), "control": control(out),
            "archived_control": archived_control()}
    run.write_json(out / "rest-state.json", data)
    return data


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def _f(x, fmt="{:.4f}"):
    return "-" if x is None else fmt.format(x)


def _si(x, unit=""):
    if x is None:
        return "-"
    for factor, prefix in ((1e9, "G"), (1e6, "M"), (1e3, "k"), (1.0, "")):
        if abs(x) / factor >= 1:
            return f"{x / factor:.3g} {prefix}{unit}"
    return f"{x * 1e3:.3g} m{unit}"


def _t(x):
    """A time in microseconds to three decimals."""
    return "-" if x is None else f"{x * 1e6:.3f} us"


def unstable_from(loops: dict) -> tuple[str, float | None]:
    """(how the unstable supplies are described, the lowest of them)."""
    measured = sorted({l["vdd"] for l in loops.values()})
    unstable = [v for v in measured if all(((loops.get(f"{x}@{v:g}") or {}).get("nyquist") or {}).get("encirclements", 0) > 0
                                           for x in VARIANTS if f"{x}@{v:g}" in loops)]
    if not unstable:
        return "at no supply measured", None
    if len(unstable) == len(measured):
        return f"at every supply measured ({unstable[0]:g} to {unstable[-1]:g} V)", unstable[0]
    return f"from {unstable[0]:g} V up", unstable[0]


def markdown(data: dict, record_id: str) -> str:
    curves_, loops_ = data["curves"], data["loops"]
    where, _ = unstable_from(loops_)
    lines = [f"# The clock_gen ring's rest state at tt, {record_id}", "",
             f"> **The ring has no stable rest point: {where}, its rest point carries an unstable "
             "pole pair, for the design's ring and for the control's alike; the control, its startup "
             "path removed, oscillates anyway before its solver aborts.**", "",
             "Small-signal analyses of `design/clock_gen.spice` at `tt`, 27 C, schematic level, "
             f"ngspice-{data['ngspice_version']}, IHP-Open-PDK {data['pdk_version']}, `.options {data['solver']}`. "
             "**Mismatch was not sampled**. Each deck is built from the netlist's own device lines by "
             "`sim/clock-gen/stuck.py`; they are not transient startup runs and force nothing in the "
             "main bench. No spec row is graded.", "",
             "## Stage curves", "",
             "Each stage type drives the gates it drives in the ring; the input is swept in "
             f"{data['sweep_step_v'] * 1e3:g} mV steps. V_IL and V_IH are the inputs where the stage's "
             "gain magnitude is one, V_OH and V_OL its output there, V_M where output meets input.", "",
             "| stage | VDD (V) | V_OH (V) | V_IL (V) | V_M (V) | V_IH (V) | V_OL (V) | max gain | gain at V_M |",
             "|---|---|---|---|---|---|---|---|---|"]
    for key, c in curves_.items():
        lines.append(f"| `{c['variant']}` | {c['vdd']:g} | {_f(c.get('v_oh'))} | {_f(c.get('v_il'))} | "
                     f"{_f(c.get('v_m'))} | {_f(c.get('v_ih'))} | {_f(c.get('v_ol'))} | "
                     f"{_f(c.get('gain_max'), '{:.1f}')} | {_f(c.get('gain_at_vm'), '{:.1f}')} |")
    lines += ["", "Noise margins of each adjacent pair (driver -> receiver): high = V_OH(driver) - V_IH(receiver), "
              "low = V_IL(receiver) - V_OL(driver). A pair without a band has no margin.", "",
              "| VDD (V) | pair | high margin (V) | low margin (V) |", "|---|---|---|---|"]
    for vdd in CURVE_VDDS:
        pair = {c["variant"]: c for c in curves_.values() if c["vdd"] == vdd}
        for name, m in noise_margins(pair).items():
            lines.append(f"| {vdd:g} | `{name}` | {_f(m['high_v'])} | {_f(m['low_v'])} |")
    lines += ["", "## Loop gain at the rest point", "",
              "The loop is closed at DC through a 0 V source between stage 5's output and stage 1's gate; "
              "`.op` is the closed ring's rest point (node volts below). H = V(return)/V(inject) is "
              "swept from 1 Hz to 1 GHz. `encirclements` counts the clockwise turns of H - 1 about the "
              "origin on the Nyquist plot: the number of unstable poles of the closed ring. "
              "`|H| at DC` is the loop gain at 1 Hz; the first positive-real crossing is where the plot "
              "passes +1.", "",
              "| ring | VDD (V) | ro1 (V) | ro2 (V) | ro3 (V) | ro4 (V) | ro5 (V) | \\|H\\| at DC | first +real crossing | \\|H\\| there | unstable poles |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for key, l in loops_.items():
        n, op = l.get("nyquist") or {}, l.get("op_v") or {}
        first = n.get("first_positive_crossing") or {}
        if l["exit"]:
            lines.append(f"| `{l['variant']}` | {l['vdd']:g} | did not run: {l['solver_message']} | | | | | | | | |")
            continue
        lines.append(f"| `{l['variant']}` | {l['vdd']:g} | {_f(op.get('brkin'))} | {_f(op.get('ro2'))} | "
                     f"{_f(op.get('ro3'))} | {_f(op.get('ro4'))} | {_f(op.get('ro5'))} | "
                     f"{_si(n.get('abs_h_dc'))} | {_si(first.get('f_hz'), 'Hz') if first else '-'} | "
                     f"{_si(first.get('abs_h')) if first else '-'} | {n.get('encirclements')} |")
    c, g = data["control"], data["control"]["grade"]
    r = c["result"]
    lines += ["", "`nostartup` is the control's ring (first stage made like the other four); `full` is the design's.", "",
              "## The negative control's waveform", "",
              f"`{run.CONTROL.uid}` ran here with `run.py`'s deck (backend local; the archived fleet run of "
              f"2026-12-28 stopped at the same place: {_f(data['archived_control'].get('points'), '{:.0f}')} points, "
              f"t_last {_f(data['archived_control'].get('tlast'), '{:.7g}')} s). It did not complete: "
              f"{r.get('solver_message')}. Up to its last sample, t_last = {_f(r.get('tlast'), '{:.7g}')} s, "
              f"{int(r.get('points'))} points:", ""]
    first = g.get("first_valid") or {}
    counted = g.get("counted") or {}
    if g.get("problems"):
        lines.append(f"- The waveform does not cover its run at the sampling bound: {g['problems'][0]}.")
    else:
        lines += [f"- First counting chop rise from 0 s: {_t(first.get('startup_s')) if first.get('pass') else 'none'}"
                  + (f" (VDD {first['vdd_at_valid_v']:.2f} V)" if first.get("pass") else "") + ".",
                  f"- From there to t_last: {'counts' if counted.get('pass') else 'does not count'} "
                  f"({counted.get('n_problems')} problems over {counted.get('periods')} chop periods); "
                  f"f_osc {_si(counted.get('f_osc_hz'), 'Hz')}, f_chop {_si(counted.get('f_chop_hz'), 'Hz')}; "
                  f"phase order {counted.get('phase_sequence', [])[:9]}{'...' if len(counted.get('phase_sequence', [])) > 9 else ''}."]
    lines += ["", "## Reproducing", "",
              "Set `PDK_ROOT` to the installed IHP-Open-PDK root; every deck runs here in seconds to minutes.", "",
              "```sh", "python3 sim/clock-gen/stuck.py local sim/clock-gen/_build/rest-state",
              "python3 sim/clock-gen/stuck.py record sim/clock-gen/_build/rest-state " + record_id, "```", "",
              f"The decks, their logs and the numbers are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def _archive(artifacts: Path, prefix: str, path: Path) -> None:
    (artifacts / f"{prefix}.{path.name}.gz").write_bytes(gzip.compress(path.read_bytes(), mtime=0))


def write_record(out: Path, record_id: str) -> None:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", record_id):
        raise SystemExit(f"invalid record ID: {record_id}")
    source = out / "rest-state.json"
    if not source.is_file():
        raise SystemExit(f"no {source}; run local first")
    data = json.loads(source.read_text())
    directory = HERE / "records"
    target, document = directory / record_id, directory / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    rendered = markdown(data, record_id).rstrip() + "\n"
    directory.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        stage = Path(tmp)
        artifacts = stage / "artifacts"
        artifacts.mkdir()
        (artifacts / "rest-state.json.gz").write_bytes(gzip.compress(json.dumps(data, indent=1).encode(), mtime=0))
        for group in ("curves", "loops"):
            for key, entry in data[group].items():
                for path in sorted(Path(entry["directory"]).iterdir()):
                    if path.suffix in (".spice", ".txt"):
                        _archive(artifacts, key.replace("@", "_at_"), path)
        for path in sorted(Path(data["control"]["directory"]).iterdir()):
            if path.suffix in (".raw", ".spice", ".txt"):
                _archive(artifacts, run.CONTROL.uid, path)
        (stage / "record.md").write_text(rendered)
        try:
            target.mkdir()
        except FileExistsError:
            raise SystemExit(f"record {record_id} already exists; records are append-only") from None
        try:
            artifacts.replace(target)
            os.link(stage / "record.md", document)
        except OSError:
            for path in target.iterdir():
                path.unlink()
            target.rmdir()
            raise


def main(argv: list[str]) -> int:
    if argv[:1] == ["local"] and len(argv) == 2:
        local(Path(argv[1]).resolve())
        return 0
    if argv[:1] == ["record"] and len(argv) == 3:
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
