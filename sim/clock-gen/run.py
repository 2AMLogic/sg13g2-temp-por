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
import os
import re
import subprocess
import sys
import time
from array import array
from bisect import bisect_left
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
#: STEP -> maximum time step where the clock runs. The slow ramp keeps a
#: 200 ns cap while the rail is too low for the ring to run, and an isolated
#: XSPICE triangle source (`tick_lines`, the reset-path scheme) forces the
#: fine cap from TICK_FROM_S, where VDD = 0.96 V, to the end. The slow ramp
#: has one step only: its half-step check is the fast ramp's.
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
    """Force fine steps only where the clock runs (slow ramp only).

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
            "write raw_file " + " ".join(SIGNALS) + " i(vdd) i(vld)"]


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
    if len(names) != nvar or len(blob) != 8 * nvar * npt:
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
    for ln in stderr.splitlines():
        if "aborted" in ln or "timestep too small" in ln.lower() or "error" in ln.lower():
            return ln.strip()
    return "no solver message in stderr"


# ---------------------------------------------------------------------------
# The counting check
# ---------------------------------------------------------------------------

def crossings(t, y, level: float, direction: str) -> list[float]:
    """Interpolated times `y` crosses `level` ("rise": from below)."""
    out = []
    for i in range(1, len(t)):
        a, b = y[i - 1], y[i]
        if direction == "rise" and a < level <= b:
            out.append(t[i - 1] + (level - a) * (t[i] - t[i - 1]) / (b - a))
        elif direction == "fall" and a > level >= b:
            out.append(t[i - 1] + (level - a) * (t[i] - t[i - 1]) / (b - a))
    return out


def _index_at(t, when: float) -> int:
    k = bisect_left(t, when)
    return min(max(k, 0), len(t) - 1)


def count(t, y: dict[str, array], window: tuple[float, float]) -> dict:
    """Count oscillator cycles against chop periods and the phase sequence.

    A signal is high after rising through V_HI and low after falling through
    V_LO. A chop period is one chop rising crossing to the next. Over every
    period inside `window` the check requires: exactly OSC_RISES_PER_CHOP
    oscillator rising crossings, one in each chop half; exactly
    PHASE_EDGES_PER_CHOP phase crossings within GUARD_S before the chop rise
    or HANDOVER_S after it (a phase crossing near no chop rise is a fault);
    exactly one phase high at the middle of the high half; and the high phase
    advancing p1 -> p2 -> p3 -> p1. The waveform must span the window on the
    rail.
    """
    problems: list[str] = []
    osc, chop = y["osc"], y["chop"]
    phases = [(k, y[k]) for k in ("p1", "p2", "p3")]
    lo, hi = window
    span = hi - lo
    if len(t) < 2:
        return {"pass": False, "problems": ["fewer than two samples in the waveform"],
                "n_problems": 1, "window_s": [lo, hi], "span_s": span, "points_in_window": len(t),
                "max_gap_s": None, "chop_rises": 0, "periods": 0, "covered_s": 0.0,
                "osc_rises_in_window": 0, "chop_period_s": None, "f_osc_hz": None,
                "f_chop_hz": None, "phase_sequence": [], "handover_max_s": None,
                "vdd_off_window_v": None}
    if t[0] > lo + 1e-6 or t[-1] < hi - 1e-9:
        problems.append(f"waveform spans {t[0]:.6g} to {t[-1]:.6g} s, "
                        f"not the window {lo:.6g} to {hi:.6g} s")
    rail = y["vdd"]
    off = max(abs(v - VDD) for v in rail) if len(rail) else VDD
    if off > RAIL_V:
        problems.append(f"VDD is {off * 1e3:.1f} mV off {VDD:g} V in the window")

    rise = [x for x in crossings(t, chop, V_HI, "rise") if lo <= x < hi]
    fall = crossings(t, chop, V_LO, "fall")
    osc_rise = crossings(t, osc, V_HI, "rise")
    edges: list[tuple[float, str]] = []
    for name, sig in phases:
        edges += [(x, name) for x in crossings(t, sig, V_HI, "rise")]
        edges += [(x, name) for x in crossings(t, sig, V_LO, "fall")]
    edges.sort()
    if len(rise) < 2:
        problems.append(f"{len(rise)} chop rising crossing(s) in the window")

    def owner(e: float) -> int | None:
        """The index of the one chop rise a phase edge at `e` belongs to."""
        hits = [i for i, a in enumerate(rise) if a - GUARD_S <= e <= a + HANDOVER_S]
        return hits[0] if len(hits) == 1 else None

    seq: list[int] = []
    handovers: list[float] = []
    periods: list[float] = []
    for e, name in edges:
        if lo <= e < hi and owner(e) is None and len(rise) >= 2:
            problems.append(f"phase edge {name} at {e * 1e6:.4f} us is beside no chop rise")
    for i in range(len(rise) - 1):
        a, b = rise[i], rise[i + 1]
        if b > hi:
            break                         # the period leaves the window
        inner = [x for x in fall if a < x < b]
        us = f"chop period {a * 1e6:.4f}-{b * 1e6:.4f} us"
        n = sum(a <= x < b for x in osc_rise)
        if n != OSC_RISES_PER_CHOP:
            problems.append(f"{us} has {n} oscillator rises")
        if len(inner) != 1:
            problems.append(f"{us} has {len(inner)} falling crossing(s)")
            inner = []
        elif n == OSC_RISES_PER_CHOP and (sum(a <= x < inner[0] for x in osc_rise) != 1
                                          or sum(inner[0] <= x < b for x in osc_rise) != 1):
            problems.append(f"the halves of the {us} do not each span one oscillator cycle")
        e = [x for x in edges if owner(x[0]) == i]
        if len(e) != PHASE_EDGES_PER_CHOP:
            problems.append(f"{us} has {len(e)} phase edges "
                            f"{[(round(x[0] * 1e6, 4), x[1]) for x in e]}")
        if inner:
            k = _index_at(t, (a + inner[0]) / 2)
            state = tuple(int(sig[k] > V_HI) for _, sig in phases)
            if state not in PHASE_ORDER:
                problems.append(f"phases p1,p2,p3 = {state} at {(a + inner[0]) / 2 * 1e6:.4f} us")
            else:
                seq.append(PHASE_ORDER[state])
        periods.append(b - a)
        handovers.append(max(x[0] for x in e) - a if e else float("nan"))
    for i in range(1, len(seq)):
        if seq[i] != (seq[i - 1] + 1) % 3:
            problems.append(f"phase order {seq[i - 1]} -> {seq[i]} at sequence index {i}")
    covered = sum(periods)
    if not periods or covered < span - 2 * max(periods):
        problems.append(f"only {covered:.6g} s of the {span:.6g} s window holds full chop periods")
    gaps = [b - a for a, b in zip(t, t[1:]) if lo <= a < hi]
    freq = {}
    for name, xs in (("osc", osc_rise), ("chop", rise)):
        xs = [x for x in xs if lo <= x < hi]
        freq[name] = (len(xs) - 1) / (xs[-1] - xs[0]) if len(xs) > 2 else None
    return {
        "pass": not problems, "problems": problems[:20], "n_problems": len(problems),
        "window_s": [lo, hi], "span_s": span, "points_in_window": sum(lo <= x <= hi for x in t),
        "max_gap_s": max(gaps) if gaps else None,
        "chop_rises": len(rise), "periods": len(periods), "covered_s": covered,
        "osc_rises_in_window": sum(lo <= x < hi for x in osc_rise),
        "chop_period_s": sum(periods) / len(periods) if periods else None,
        "f_osc_hz": freq["osc"], "f_chop_hz": freq["chop"],
        "phase_sequence": seq[:6], "handover_max_s": max(handovers) if handovers else None,
        "vdd_off_window_v": off,
    }


def check_result(result: dict, raw_path: Path) -> dict:
    """Judge one finished run from its raw file and its printed numbers."""
    u = Unit(result["wave"], result["step"])
    problems = list(result.get("problems", []))
    names, values, nvar = read_raw(raw_path)
    t, _ = column(names, values, nvar, "time", u.window[0] - 1e-9)
    y = {}
    for key, name in zip(("osc", "chop", "p1", "p2", "p3", "vdd"), SIGNALS):
        y[key] = column(names, values, nvar, name, u.window[0] - 1e-9)[1]
    if len(t) >= 2:
        verdict = count(t, y, u.window)
    else:
        verdict = {"pass": False, "n_problems": 1, "periods": 0}
    for p in verdict.get("problems", []):
        problems.append(p)
    idd, ild = result.get("m_idd"), result.get("m_ild")
    if idd is None or ild is None:
        problems.append("no supply-current measurement in the window")
        idd = ild = None
    verdict.update({
        "uid": u.uid, "pass": not problems and result.get("completed", False),
        "problems": problems[:20], "n_problems": len(problems),
        # ngspice: i(Vdd) is negative into the circuit; i(Vld) is positive
        # from ldd back to vdd, so the load's current is +i(vld).
        "idd_a": None if idd is None else -idd, "ild_a": None if ild is None else ild,
        "iclk_a": None if idd is None else -idd - ild,
        "points": result.get("points"), "wall_s": result.get("wall_s"),
        "tlast_s": result.get("tlast"), "stop_s": u.stop,
    })
    return verdict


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


def run_local(out: Path, u: Unit) -> dict:
    """Write the deck, run it here, and keep what the run printed."""
    directory = out / u.uid
    directory.mkdir(parents=True, exist_ok=True)
    deck_path = directory / f"{u.uid}.spice"
    raw_path = directory / f"{u.uid}.raw"
    deck_path.write_text(deck(u, raw_path.name))
    t0 = time.time()
    with open(directory / "stdout.txt", "w") as so, open(directory / "stderr.txt", "w") as se:
        code = subprocess.call(["ngspice", "-b", deck_path.name], cwd=directory, stdout=so, stderr=se)
    wall = time.time() - t0
    stdout = (directory / "stdout.txt").read_text(errors="replace")
    stderr = (directory / "stderr.txt").read_text(errors="replace")
    result = {
        "uid": u.uid, "wave": u.wave, "step": u.step, "deck": str(deck_path),
        "deck_sha256": hashlib.sha256(deck_path.read_bytes()).hexdigest(),
        "netlist_sha256": hashlib.sha256(NETLIST.read_bytes()).hexdigest(),
        "core_netlist_sha256": hashlib.sha256(CORE_NETLIST.read_bytes()).hexdigest(),
        "solver": solver_of(deck_path), "tmax_s": u.tmax, "slow_tmax_s": SLOW_TMAX if u.wave == "slow100ms" else None,
        "tick_from_s": TICK_FROM_S if u.wave == "slow100ms" else None,
        "stop_s": u.stop, "window_s": list(u.window), "ramp_s": u.ramp,
        "exit": code, "wall_s": wall, "points": printed(stdout, "n"), "tlast": printed(stdout, "tlast"),
        **parse_measurements(stdout), "solver_message": solver_message(stderr) if "aborted" in stderr else None,
        "completed": False, "problems": [],
    }
    if result["tlast"] is None or result["tlast"] < u.stop - 1e-9:
        result["problems"].append(f"did not reach the stop time {u.stop:.6g} s: last point {result['tlast']}")
    elif not raw_path.exists():
        result["problems"].append("no raw file")
    else:
        result["completed"] = True
    (directory / "result.json").write_text(json.dumps(result, indent=1) + "\n")
    if result["completed"]:
        verdict = check_result(result, raw_path)
        (directory / "verdict.json").write_text(json.dumps(verdict, indent=1) + "\n")
    return result


def collect(out: Path) -> dict[str, dict]:
    """uid -> verdict (or result when unfinished) of every unit under `out`."""
    found = {}
    for u in UNITS:
        d = out / u.uid
        if (d / "result.json").exists():
            v = d / "verdict.json"
            r = json.loads((d / "result.json").read_text())
            if v.exists():
                r.update(json.loads(v.read_text()))
            found[u.uid] = r
    return found


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["local"] and len(argv) == 4:
        out = Path(argv[1]).resolve()
        u = Unit(argv[2], argv[3])
        r = run_local(out, u)
        print(json.dumps({k: r[k] for k in ("uid", "completed", "points", "wall_s", "tlast", "solver_message", "problems")}, indent=None))
        v = out / u.uid / "verdict.json"
        if v.exists():
            print(json.dumps(json.loads(v.open().read()), indent=None))
        return 0 if r["completed"] else 1
    if argv[:1] == ["check"] and len(argv) == 2:
        out = Path(argv[1]).resolve()
        for u in UNITS:
            d = out / u.uid
            if (d / "result.json").exists() and (d / f"{u.uid}.raw").exists():
                r = json.loads((d / "result.json").read_text())
                if not r.get("completed"):
                    print(u.uid, "FAIL (did not finish)", r.get("solver_message"))
                    continue
                v = check_result(r, d / f"{u.uid}.raw")
                (d / "verdict.json").write_text(json.dumps(v, indent=1) + "\n")
                print(u.uid, "PASS" if v["pass"] else "FAIL", v["n_problems"], "problems")
        return 0
    if argv[:1] == ["record"] and len(argv) == 3:
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
