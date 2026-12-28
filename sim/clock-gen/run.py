#!/usr/bin/env python3
"""Feasibility bench of design/clock_gen (issue #97), at tt, 27 C, 1.20 V.

    python3 sim/clock-gen/run.py generate             # testbench/ circuit bodies
    python3 sim/clock-gen/run.py local OUT WAVE STEP  # one deck, here (ngspice -b)
    python3 sim/clock-gen/run.py check OUT            # count every result under OUT
    python3 sim/clock-gen/run.py record OUT ID        # append records/ID*

WAVE is `fast10us` or `slow100ms` (a 0 to 1.20 V ramp, then a flat rail);
STEP is `max` or `half`. Every unit is one transient from the discharged
rail (`uic`; no `.ic`, `.nodeset`, external clock, reset or forced bias).
The generator drives a copy of the core's switch-gate inputs (see
`load_lines`). The count check is written down here, before any run: see
`count()`. Standard library only; PVT sections come from sim/harness/corners.py.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import time
from array import array
from bisect import bisect_left, bisect_right
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

NETLIST = ROOT / "design" / "clock_gen.spice"
CORE_NETLIST = ROOT / "design" / "ptat_ctat_core.spice"   # the load's source
BENCH = HERE / "testbench"
VDD = 1.2
TEMP = 27
CORNER = "tt"

# Supply waveforms: the ramp of `sim/temp-core/run.py timing()`, then flat.
WAVES = {"fast10us": 10e-6, "slow100ms": 100e-3}
SETTLE_S = 100e-6     # between the ramp end and the window
HOLD_S = 1e-3         # the counting window, at full rail
# The fast ramp uses each cap throughout. The slow ramp has a global cap
# and an isolated XSPICE triangle source to enforce the finer window cap.
STEPS = {"max": 20e-9, "half": 10e-9}
UNIT_SPECS = (("fast10us", "max"), ("fast10us", "half"), ("slow100ms", "max"))
SLOW_TMAX = 200e-9
SLOW_FINE_S = 50e-9      # the tick's step on the slow ramp (first-order Gear is slow)
TICK_FROM_S = 80e-3

# Counting conditions, stated before the runs.
V_HI = 0.65           # V; a signal is high after it rises through this
V_LO = 0.55           # V; ... and low after it falls through this
HANDOVER_S = 1e-6     # every phase edge lies within this after a chop rise ...
GUARD_S = 100e-9      # ... or this before it (the edges track chop's own crossing)
RAIL_V = 2e-3         # |VDD - 1.20 V| allowed in the window
OSC_RISES_PER_CHOP = 2
PHASE_EDGES_PER_CHOP = 2
PHASE_ORDER = {(1, 0, 0): 0, (0, 1, 0): 1, (0, 0, 1): 2}

SOLVER = "rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9"
CURRENT_BUDGET_A = 1.0e-6   # design note: oscillator and divider at 1.2 V, 27 C
FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "mos_hv": "cornerMOShv.lib",
               "hbt": "cornerHBT.lib", "res": "cornerRES.lib",
               "cap": "cornerCAP.lib"}
OSDI = ("psp103", "psp103_nqs", "r3_cmc")
SIGNALS = ("v(xdut.osc)", "v(chop)", "v(p1)", "v(p2)", "v(p3)", "v(vdd)")
NGSPICE_MIN_MAJOR = 46
TIME_EPS_S = 1e-15   # allow rounding at window endpoints and in timestep differences


class Unit(NamedTuple):
    wave: str
    step: str

    @property
    def uid(self) -> str:
        return f"{self.wave}_{self.step}"

    @property
    def ramp(self) -> float:
        return WAVES[self.wave]

    @property
    def stop(self) -> float:
        return self.ramp + SETTLE_S + HOLD_S

    @property
    def window(self) -> tuple[float, float]:
        """The counting window: the last millisecond, after the ramp."""
        return self.stop - HOLD_S, self.stop

    @property
    def tmax(self) -> float:
        return STEPS[self.step]

    @property
    def window_step(self) -> float:
        return SLOW_FINE_S if self.wave == "slow100ms" else self.tmax


UNITS = tuple(Unit(w, s) for w, s in UNIT_SPECS)


# ---------------------------------------------------------------------------
# The bench circuit
# ---------------------------------------------------------------------------

def load_lines() -> list[str]:
    """The core's switch-gate inputs, as the core netlist sizes them.

    Every gate of the issue's load table is a real device of that size with
    drain, source and bulk on its rail, so it carries no channel current and
    shows the driver its gate capacitance. The four complement inverters are
    the core's own (XMIP0/XMIN0 for chop, XMIPk/XMINk for pk); they switch the
    complement gates from `ldd`, a copy of the supply through a 0 V source,
    so their current is measured apart (`i(vld)`).
    """
    lines = ["Vld vdd ldd 0", "Vls lvss 0 0",
             "* core switch-gate load: gates as sized in design/ptat_ctat_core.spice"]
    for i in range(8):
        lines += [f"XMLCP{i} ldd chop ldd ldd sg13_lv_pmos w=4u l=0.3u ng=1 m=1",
                  f"XMLCB{i} ldd chopbl ldd ldd sg13_lv_pmos w=4u l=0.3u ng=1 m=1",
                  f"XMLCN{i} lvss chop lvss lvss sg13_lv_nmos w=2u l=0.3u ng=1 m=1",
                  f"XMLCD{i} lvss chopbl lvss lvss sg13_lv_nmos w=2u l=0.3u ng=1 m=1"]
    lines += ["XMLCIP chopbl chop ldd ldd sg13_lv_pmos w=2u l=0.13u ng=1 m=1",
              "XMLCIN chopbl chop lvss lvss sg13_lv_nmos w=1u l=0.13u ng=1 m=1"]
    for k in (1, 2, 3):
        for i in range(3):
            lines += [f"XMLP{k}N{i} lvss p{k} lvss lvss sg13_lv_nmos w=2u l=0.3u ng=1 m=1",
                      f"XMLP{k}B{i} ldd p{k}bl ldd ldd sg13_lv_pmos w=4u l=0.3u ng=1 m=1"]
        lines += [f"XMLP{k}IP p{k}bl p{k} ldd ldd sg13_lv_pmos w=2u l=0.13u ng=1 m=1",
                  f"XMLP{k}IN p{k}bl p{k} lvss lvss sg13_lv_nmos w=1u l=0.13u ng=1 m=1"]
    return lines


def dut_netlist(text: str) -> list[str]:
    """The exported netlist without its comments and pin declarations."""
    return [ln for ln in text.splitlines() if not ln.startswith(("*",))]


def tick_lines(u: Unit) -> list[str]:
    """Schedule the finer steps on the final segment of the slow ramp.

    The triangle model sets breakpoints at its corners; while `win` is high
    they come every `tmax`, so no step can be longer. The source drives an
    isolated resistor and touches neither the DUT nor its supply.
    """
    if u.wave != "slow100ms":
        return []
    fine = SLOW_FINE_S
    stop = u.stop
    points = [(0.0, 0.0), (TICK_FROM_S - 2 * fine, 0.0), (TICK_FROM_S - fine, 1.0),
              (stop + fine, 1.0), (stop + 2 * fine, 0.0)]
    return ["Vwin win 0 PWL(" + " ".join(f"{t:.12g} {v:g}" for t, v in points) + ")",
            "Atick win tick tick_model", "Rtick tick 0 1k",
            f".model tick_model triangle(cntl_array=[0 1] "
            f"freq_array=[1 {1.01 / (4 * fine):.9g}])"]


def body(u: Unit, text: str | None = None) -> str:
    """Circuit body at this unit's supply waveform (no libraries or control)."""
    text = NETLIST.read_text() if text is None else text
    lines = [f"* clock_gen {u.uid} bench (generated by run.py): ramp to {VDD:g} V "
             f"in {u.ramp:g} s, then flat",
             f"Vdd vdd 0 PWL(0 0 {u.ramp:.9g} {VDD:g})",
             "Xdut vdd 0 chop p1 p2 p3 clock_gen",
             *load_lines(), *dut_netlist(text), *tick_lines(u)]
    return "\n".join(lines) + "\n"


def control(u: Unit) -> list[str]:
    lo, hi = u.window
    tmax = SLOW_TMAX if u.wave == "slow100ms" else u.tmax
    return ["set num_threads=1", "set filetype=binary",
            *[f"pre_osdi $PDK_ROOT/ihp-sg13g2/libs.tech/ngspice/osdi/{n}.osdi" for n in OSDI],
            "save " + " ".join(SIGNALS) + " i(vdd) i(vld)",
            f"tran {tmax:g} {u.stop:.9g} 0 {tmax:g} uic",
            "let n = length(time)", "print n",
            "let tlast = time[n - 1]", "print tlast",
            f"meas tran m_idd AVG i(vdd) from={lo:.9g} to={hi:.9g}",
            f"meas tran m_ild AVG i(vld) from={lo:.9g} to={hi:.9g}",
            "write raw_file " + " ".join(SIGNALS) + " i(vdd) i(vld)", "quit"]


def deck(u: Unit, raw_file: str = "run.raw", text: str | None = None, solver: str | None = None) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host."""
    solver = solver or os.environ.get("CLOCK_GEN_SOLVER", SOLVER)
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = resolve_corners([CORNER])[0]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f"* clock_gen {u.uid}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()],
             f".temp {TEMP}", f".options {solver}", body(u, text).rstrip("\n"),
             ".control", *control(u), ".endc", ".end", ""]
    return "\n".join(lines).replace("raw_file", raw_file)


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/ (the two ramps)."""
    return {f"clock_gen_{w}.spice": body(Unit(w, "max")) for w in WAVES}


# ---------------------------------------------------------------------------
# Reading a run
# ---------------------------------------------------------------------------

def read_raw(path: Path) -> tuple[list[str], array, int]:
    """(vector names, values, variables per point) of an ngspice binary raw
    file: `No. Points` rows of `No. Variables` little-endian float64, the
    first of each row the time."""
    data = path.read_bytes()
    marker = b"\nBinary:\n"
    head, _, blob = data.partition(marker)
    if not blob or len(blob) % 8:
        raise ValueError(f"{path}: not a binary raw file")
    fields = dict(ln.split(":", 1) for ln in head.decode().splitlines() if ":" in ln)
    try:
        nvar = int(fields["No. Variables"])
        npt = int(fields["No. Points"])
    except KeyError as exc:
        raise ValueError(f"{path}: raw header lacks {exc.args[0]}") from None
    names = [ln.split()[1] for ln in head.decode().split("Variables:\n", 1)[1].splitlines()
             if ln.strip()][:nvar]
    if not names or names[0] != "time" or len(names) != nvar or len(blob) != 8 * nvar * npt:
        raise ValueError(f"{path}: raw header does not match the data")
    values = array("d")
    values.frombytes(blob)
    return names, values, nvar


def column(names: list[str], values: array, nvar: int, name: str, lo: float = -1.0) -> tuple[array, array]:
    """(time, signal) from the first point at or after `lo`."""
    try:
        k = names.index(name)
    except ValueError:
        raise ValueError(f"waveform lacks {name} (saved: {', '.join(names)})") from None
    time = values[0::nvar]
    first = bisect_left(time, lo) if lo > 0 else 0
    return time[first:], values[k + first * nvar::nvar]


def parse_measurements(stdout: str) -> dict[str, float]:
    """Every `m_<name> = <value>` the run printed; the last one wins."""
    out = {}
    for m in re.finditer(r"^\s*(m_\w+)\s*=\s*(-?[\d.]+e[-+]?\d+)", stdout, re.M):
        out[m[1]] = float(m[2])
    return out


def printed(stdout: str, name: str) -> float | None:
    m = re.search(rf"^{re.escape(name)}\s*=\s*(-?[0-9.e+-]+)", stdout, re.M)
    return float(m[1]) if m else None


def solver_message(stderr: str) -> str:
    """The first stderr line that says why a transient did not finish."""
    messages = [ln.strip() for ln in stderr.splitlines() if ln.strip()]
    for ln in messages:
        if any(word in ln.lower() for word in ("timestep too small", "abort", "error", "fatal")):
            return ln
    return messages[0] if messages else "no solver message in stderr"


# ---------------------------------------------------------------------------
# The counting check
# ---------------------------------------------------------------------------

def transitions(t, y) -> tuple[int | None, list[float], list[float]]:
    """Schmitt state at the first sample and the times of later state changes."""
    initial = 0 if y[0] <= V_LO else 1 if y[0] >= V_HI else None
    state = initial
    rises, falls = [], []
    for i in range(1, len(t)):
        a, b = y[i - 1], y[i]
        if state != 1 and b >= V_HI:
            if state == 0:
                rises.append(t[i - 1] + (V_HI - a) * (t[i] - t[i - 1]) / (b - a))
            state = 1
        elif state != 0 and b <= V_LO:
            if state == 1:
                falls.append(t[i - 1] + (V_LO - a) * (t[i] - t[i - 1]) / (b - a))
            state = 0
    return initial, rises, falls


def state_at(signal, when: float) -> int | None:
    initial, rises, falls = signal
    r, f = bisect_right(rises, when), bisect_right(falls, when)
    if r and (not f or rises[r - 1] > falls[f - 1]):
        return 1
    return 0 if f else initial


def count(t, y: dict[str, array], window: tuple[float, float], max_step_s: float) -> dict:
    """Grade each full chop period on a continuously sampled full-rail window."""
    lo, hi = window
    span = hi - lo
    problems = []
    verdict = {
        "window_s": [lo, hi], "span_s": span, "points_in_window": 0,
        "max_gap_s": None, "chop_rises": 0, "periods": 0, "covered_s": 0.0,
        "osc_rises_in_window": 0, "chop_period_s": None, "f_osc_hz": None,
        "f_chop_hz": None, "phase_sequence": [], "handover_max_s": None,
        "vdd_off_window_v": None,
    }

    def finish():
        return {**verdict, "pass": not problems, "problems": problems[:20],
                "n_problems": len(problems)}

    if len(t) < 2:
        problems.append("fewer than two samples in the waveform")
        return finish()
    if not all(math.isfinite(x) for x in t) or any(t[i] <= t[i - 1] for i in range(1, len(t))):
        problems.append("waveform times must be finite and strictly increasing")
        return finish()
    if t[0] > lo + TIME_EPS_S or t[-1] < hi - TIME_EPS_S:
        problems.append(f"waveform spans {t[0]:.6g} to {t[-1]:.6g} s, "
                        f"not the window {lo:.6g} to {hi:.6g} s")
        return finish()
    # Include the samples bracketing both endpoints when measuring gaps.
    start = max(0, bisect_right(t, lo) - 1)
    end = min(len(t) - 1, bisect_left(t, hi))
    max_gap = max((t[i] - t[i - 1] for i in range(start + 1, end + 1)), default=0.0)
    verdict.update(max_gap_s=max_gap, points_in_window=bisect_right(t, hi) - bisect_left(t, lo))
    if max_gap > max_step_s + TIME_EPS_S:
        problems.append(f"window sample gap {max_gap * 1e9:.3f} ns exceeds "
                        f"the {max_step_s * 1e9:g} ns bound")
        return finish()
    if any(len(sig) != len(t) or not all(math.isfinite(x) for x in sig) for sig in y.values()):
        problems.append("waveform signals must have a finite value at each sample")
        return finish()
    off = max(abs(v - VDD) for v in y["vdd"][start:end + 1])
    verdict["vdd_off_window_v"] = off
    if off > RAIL_V:
        problems.append(f"VDD is {off * 1e3:.1f} mV off {VDD:g} V in the window")

    _, osc_rises, _ = transitions(t, y["osc"])
    _, chop_rises, chop_falls = transitions(t, y["chop"])
    first, last = bisect_left(chop_rises, lo), bisect_left(chop_rises, hi)
    phase_names = ("p1", "p2", "p3")
    phases = [transitions(t, y[name]) for name in phase_names]
    edges_by_rise = [[] for _ in chop_rises]
    if last - first < 2:
        problems.append(f"{last - first} chop rising crossing(s) in the window")
    for name, (_, rises, falls) in zip(phase_names, phases):
        for edge in rises + falls:
            left = bisect_left(chop_rises, edge - HANDOVER_S)
            right = bisect_right(chop_rises, edge + GUARD_S)
            if right - left == 1:
                edges_by_rise[left].append(edge)
            elif lo <= edge < hi and last - first >= 2:
                problems.append(f"phase edge {name} at {edge * 1e6:.4f} us "
                                "is beside no chop rise or is beside more than one")

    osc_in_window = osc_rises[bisect_left(osc_rises, lo):bisect_left(osc_rises, hi)]
    seq, handovers, periods = [], [], []
    for i in range(first, last - 1):
        a, b = chop_rises[i:i + 2]
        falls = chop_falls[bisect_right(chop_falls, a):bisect_left(chop_falls, b)]
        before, after = bisect_left(osc_rises, a), bisect_left(osc_rises, b)
        us = f"chop period {a * 1e6:.4f}-{b * 1e6:.4f} us"
        n = after - before
        if n != OSC_RISES_PER_CHOP:
            problems.append(f"{us} has {n} oscillator rises")
        if len(falls) != 1:
            problems.append(f"{us} has {len(falls)} falling crossing(s)")
        else:
            if n == OSC_RISES_PER_CHOP and bisect_left(osc_rises, falls[0]) - before != 1:
                problems.append(f"the halves of the {us} do not each span one oscillator cycle")
            midpoint = (a + falls[0]) / 2
            state = tuple(state_at(phase, midpoint) for phase in phases)
            if state not in PHASE_ORDER:
                problems.append(f"phases p1,p2,p3 = {state} at {midpoint * 1e6:.4f} us")
            else:
                seq.append(PHASE_ORDER[state])
        edges = edges_by_rise[i]
        if len(edges) != PHASE_EDGES_PER_CHOP:
            problems.append(f"{us} has {len(edges)} phase edges")
        if edges:
            handovers.append(max(edges) - a)
        periods.append(b - a)
    for i in range(1, len(seq)):
        if seq[i] != (seq[i - 1] + 1) % 3:
            problems.append(f"phase order {seq[i - 1]} -> {seq[i]} at sequence index {i}")
    covered = sum(periods)
    if periods and (chop_rises[first] - lo > periods[0] + max_step_s
                    or hi - chop_rises[last - 1] > periods[-1] + max_step_s):
        problems.append(f"only {covered:.6g} s of the {span:.6g} s window holds full chop periods")

    def frequency(edges):
        return (len(edges) - 1) / (edges[-1] - edges[0]) if len(edges) >= 2 else None

    verdict.update(chop_rises=last - first, periods=len(periods), covered_s=covered,
                   osc_rises_in_window=len(osc_in_window),
                   chop_period_s=covered / len(periods) if periods else None,
                   f_osc_hz=frequency(osc_in_window), f_chop_hz=frequency(chop_rises[first:last]),
                   phase_sequence=seq, handover_max_s=max(handovers, default=None))
    return finish()


def check_result(result: dict, raw_path: Path) -> dict:
    """Grade one attempt; a completed simulator process is only a prerequisite."""
    u = Unit(result["wave"], result["step"])
    problems = list(result.get("problems", []))
    verdict = {}
    n_problems = len(problems)
    if not result.get("completed") or result.get("exit", 0) != 0:
        if not problems:
            problems.append("simulation did not complete")
            n_problems += 1
    else:
        try:
            names, values, nvar = read_raw(raw_path)
            t = values[0::nvar]
            y = {key: values[names.index(name)::nvar]
                 for key, name in zip(("osc", "chop", "p1", "p2", "p3", "vdd"), SIGNALS)}
            verdict = count(t, y, u.window, result.get("window_step_s", u.window_step))
        except (OSError, ValueError, IndexError) as exc:
            problems.append(f"unreadable waveform: {exc}")
            n_problems += 1
        else:
            problems.extend(verdict["problems"])
            n_problems += verdict["n_problems"]
        idd, ild = result.get("m_idd"), result.get("m_ild")
        if idd is None or ild is None or not all(math.isfinite(x) for x in (idd, ild)):
            problems.append("no supply-current measurement in the window")
            n_problems += 1
        else:
            # ngspice reports i(Vdd) negative into the circuit, i(Vld) positive.
            verdict.update(idd_a=-idd, ild_a=ild, iclk_a=-idd - ild)
    return {**verdict, "uid": u.uid, "pass": not n_problems, "problems": problems[:20],
            "n_problems": n_problems, "points": result.get("points"), "wall_s": result.get("wall_s"),
            "tlast_s": result.get("tlast"), "stop_s": u.stop}


# ---------------------------------------------------------------------------
# Running
# ---------------------------------------------------------------------------

def solver_of(deck_path: Path) -> str | None:
    """The `.options` line of a deck, as it ran."""
    for ln in deck_path.read_text(errors="replace").splitlines():
        if ln.startswith(".options "):
            return ln[len(".options "):]
    return None


def ngspice_version() -> str:
    try:
        out = subprocess.run(["ngspice", "-v"], capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    m = re.search(r"\*\* ngspice-(\d+)", out)
    return m[1] if m else out.strip().splitlines()[0] if out.strip() else "unknown"


def pdk_version() -> str:
    root = os.environ.get("PDK_ROOT")
    if root:
        marker = Path(root) / "ihp-sg13g2" / ".fetched-version"
        if marker.is_file():
            return marker.read_text().strip()
    return "unknown"


def write_json(path: Path, data: dict) -> None:
    # Publish only complete JSON documents to concurrent readers.
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        json.dump(data, stream, indent=1)
        stream.write("\n")
    Path(stream.name).replace(path)


def attempt_dirs(out: Path) -> dict[str, Path]:
    """Resolve each latest attempt once; support pre-existing flat output trees."""
    found = {}
    for u in UNITS:
        unit_dir = out / u.uid
        latest = unit_dir / "latest"
        if latest.is_symlink():
            found[u.uid] = latest.resolve(strict=True)
        elif (unit_dir / "result.json").is_file():
            found[u.uid] = unit_dir
    return found


def run_local(out: Path, u: Unit) -> dict:
    """Save the deck, logs, raw and grade together in a new attempt directory."""
    unit_dir = out / u.uid
    unit_dir.mkdir(parents=True, exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix="attempt-", dir=unit_dir))
    # Publish at launch so a retry in progress cannot expose its predecessor's pass.
    link = unit_dir / (directory.name + ".link")
    link.symlink_to(directory.name, target_is_directory=True)
    link.replace(unit_dir / "latest")

    deck_path = directory / f"{u.uid}.spice"
    raw_path = directory / f"{u.uid}.raw"
    deck_path.write_text(deck(u, raw_path.name))
    t0 = time.monotonic()
    with (directory / "stdout.txt").open("w") as so, (directory / "stderr.txt").open("w") as se:
        try:
            code = subprocess.call(["ngspice", "-b", deck_path.name], cwd=directory, stdout=so, stderr=se)
        except OSError as exc:
            se.write(f"Could not start ngspice: {exc}\n")
            code = 127
    wall = time.monotonic() - t0
    stdout = (directory / "stdout.txt").read_text(errors="replace")
    stderr = (directory / "stderr.txt").read_text(errors="replace")
    points, tlast = printed(stdout, "n"), printed(stdout, "tlast")
    if (points is None or tlast is None) and raw_path.is_file():
        # A signaled simulator may have written the raw file before flushing
        # its stdout. Recover only measurements the waveform actually contains.
        try:
            _, values, nvar = read_raw(raw_path)
        except (OSError, ValueError, IndexError):
            pass
        else:
            points = len(values) // nvar
            tlast = values[-nvar]
    problems = []
    if tlast is None or not math.isfinite(tlast) or tlast < u.stop - 1e-9:
        problems.append(f"did not reach the stop time {u.stop:.6g} s: last point {tlast}")
    if code:
        problems.append(f"ngspice exited with status {code}")
    if "aborted" in stderr.lower():
        problems.append("ngspice reported an aborted analysis")
    if not raw_path.is_file():
        problems.append("no raw file")
    result = {
        "uid": u.uid, "wave": u.wave, "step": u.step, "deck": str(deck_path),
        "deck_sha256": hashlib.sha256(deck_path.read_bytes()).hexdigest(),
        "netlist_sha256": hashlib.sha256(NETLIST.read_bytes()).hexdigest(),
        "core_netlist_sha256": hashlib.sha256(CORE_NETLIST.read_bytes()).hexdigest(),
        "solver": solver_of(deck_path), "tmax_s": SLOW_TMAX if u.wave == "slow100ms" else u.tmax,
        "window_step_s": u.window_step, "tick_from_s": TICK_FROM_S if u.wave == "slow100ms" else None,
        "ngspice_version": ngspice_version(), "pdk_version": pdk_version(),
        "stop_s": u.stop, "window_s": list(u.window), "ramp_s": u.ramp,
        "exit": code, "wall_s": wall, "points": points, "tlast": tlast,
        **parse_measurements(stdout), "solver_message": solver_message(stderr) if problems else None,
        "completed": not problems, "problems": problems,
    }
    verdict = check_result(result, raw_path)
    write_json(directory / "verdict.json", verdict)
    write_json(directory / "result.json", result)
    return {**result, **verdict}


def completed_attempts(out: Path) -> dict[str, tuple[Path, dict]]:
    """Return one consistent artifact directory and grade per finished attempt."""
    found = {}
    for uid, directory in attempt_dirs(out).items():
        result_file = directory / "result.json"
        if not result_file.is_file():
            continue
        r = json.loads(result_file.read_text())
        verdict_file = directory / "verdict.json"
        if r.get("completed") and r.get("exit", 0) == 0 and verdict_file.is_file():
            r.update(json.loads(verdict_file.read_text()))
        else:
            r["pass"] = False
        found[uid] = directory, r
    return found


def collect(out: Path) -> dict[str, dict]:
    """uid -> result with its grade, for every available unit under out."""
    return {uid: result for uid, (_, result) in completed_attempts(out).items()}


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["local"] and len(argv) == 4:
        out = Path(argv[1]).resolve()
        u = Unit(argv[2], argv[3])
        if u not in UNITS:
            print(f"unknown unit: {u.uid}", file=sys.stderr)
            return 2
        r = run_local(out, u)
        print(json.dumps({k: r[k] for k in ("uid", "completed", "pass", "points", "wall_s",
                                           "tlast", "solver_message", "problems")}))
        return 0 if r["pass"] else 1
    if argv[:1] == ["check"] and len(argv) == 2:
        out = Path(argv[1]).resolve()
        directories = attempt_dirs(out)
        if not directories:
            print(f"no attempts under {out}", file=sys.stderr)
            return 1
        passed = True
        for uid, directory in directories.items():
            result_file = directory / "result.json"
            if not result_file.is_file():
                print(uid, "FAIL (no finished attempt)")
                passed = False
                continue
            r = json.loads(result_file.read_text())
            v = check_result(r, directory / f"{uid}.raw")
            write_json(directory / "verdict.json", v)
            print(uid, "PASS" if v["pass"] else "FAIL", v["n_problems"], "problems")
            if not v["pass"]:
                print(r.get("solver_message") or "; ".join(v["problems"]))
                passed = False
        return 0 if passed else 1
    if argv[:1] == ["record"] and len(argv) == 3:
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
