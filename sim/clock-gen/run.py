#!/usr/bin/env python3
"""Bench of design/clock_gen at tt, 27 C, 1.20 V (issues #97 and #88).

    python3 sim/clock-gen/run.py generate                 # testbench/ circuit bodies
    python3 sim/clock-gen/run.py local OUT WAVE STEP      # one deck, here (ngspice -b)
    python3 sim/clock-gen/run.py local OUT UID            # a specific grid point or probe
    python3 sim/clock-gen/run.py submit OUT [REGEX]       # matching decks through klt sim
    python3 sim/clock-gen/run.py collect OUT              # grade what a submit brought back
    python3 sim/clock-gen/run.py check OUT                # regrade; failure status if a unit fails
    python3 sim/clock-gen/run.py record OUT ID            # append records/ID*

WAVE is `fast10us`, `slow100ms` or `brownout`; STEP is `max` or `half`.
`submit` goes to the batch fleet (`--wait-for-capacity 600`); `--local` runs
the same decks here two at a time. The 99-point grid of issue #90 is run by grid.py
from the units declared here (`grid_units`), its slow-ramp solver variants by
slowramp.py (`SOLVER_VARIANTS`) and its phase-overlap probes by overlap.py
(`OVERLAP_UNITS`).

Every unit is one transient from the
discharged rail (`uic`; no `.ic`, `.nodeset`, external clock, reset or forced
bias). The generator drives a copy of the core's switch-gate inputs (see
`load_lines`). The checks are written down here, before any run: `count()`
over each steady window, `startup()` and `handovers()`. A first valid
crossing is claimed only over an interval the saved waveform covers, with VDD
following the supply (`coverage()`); the negative control has its own outcome
(`control_outcome()`). A submit records the identities of what it sent
(`sources.json`), and `collect` grades nothing it cannot match to them.
Standard library
only; PVT sections come from sim/harness/corners.py.
"""

from __future__ import annotations

import errno
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from array import array
from bisect import bisect_left, bisect_right
from itertools import pairwise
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

# Supply waveforms. The two ramps are sim/temp-core/run.py timing(); the
# brownout is its dip: the fast ramp, 300 us at the rail, a 100 ns fall to
# 0.30 V, 100 us at the bottom and a return at 0.12 V/us.
FAST_RAMP_S = 10e-6
SLOW_RAMP_S = 100e-3
DIP_V = 0.30
DIP_FALL_S = 100e-9
DIP_BOTTOM_S = 100e-6
DIP_RATE_V_PER_S = 0.12e6
SETTLE_S = 100e-6        # between a ramp end or a return and its steady window
PREDIP_S = 200e-6        # brownout: running time between the initial window and the fall
HOLD_S = 1e-3            # each unit's main steady window, at full rail
WAVES = ("fast10us", "slow100ms", "brownout")
# Maximum steps. The slow ramp keeps a coarser cap over its 100 ms: at
# 200 ns the transient aborts where the ring first starts (see the record).
STEPS = {"max": 20e-9, "half": 10e-9}
SLOW_STEPS = {"max": 100e-9, "half": 50e-9}
# Handover timing: the last TIMING_S of every steady window is sampled at
# most TIMING_TICK_S apart by an isolated tick source (see tick_lines).
TIMING_S = 20e-6  # at nominal frequency this includes all three phase changes
# ngspice restarts with a small step at every breakpoint and doubles it, so
# the samples come 0.03 to 0.5 ns apart at `max` (measured on the fleet).
TIMING_TICK_S = {"max": 0.5e-9, "half": 0.25e-9}
UNIT_SPECS = tuple((w, s) for w in WAVES for s in STEPS)
# The 99-point grid (issue #90): the reset-path campaign's corners, temperatures
# and supplies, at the `max` step, with a shorter hold so it is affordable.
# Stated before the grid runs: logic thresholds (V_HI, V_LO, V_MID) scale with
# VDD/1.2; ramps keep the 1.20 V slew rate (10 us * VDD/1.2, as
# sim/temp-core/run.py does); the brown-out bottom stays 0.30 V and its return
# 0.12 V/us at every supply.
GRID_TEMPS = (-40, 27, 125)
GRID_SUPPLIES = (1.08, 1.2, 1.32)
GRID_HOLD_S = 200e-6

# Counting conditions, stated before the runs.
V_HI = 0.65           # V; a signal is high after it rises through this
V_LO = 0.55           # V; ... and low after it falls through this
HANDOVER_S = 1e-6     # every phase edge lies within this after a chop rise ...
GUARD_S = 100e-9      # ... or this before it (the edges track chop's own crossing)
RAIL_V = 2e-3         # |VDD - 1.20 V| allowed in a steady window
OSC_RISES_PER_CHOP = 2
# Allow up to two nominal periods (400 kHz osc, 200 kHz chop) without a rise.
CLOCK_IDLE_MAX_S = {"osc": 5e-6, "chop": 10e-6}
PHASE_EDGES_PER_CHOP = 2
PHASE_ORDER = {(1, 0, 0): 0, (0, 1, 0): 1, (0, 0, 1): 2}
PHASES = ("p1", "p2", "p3")
PHASE_TRANSITIONS = tuple(zip(PHASES, PHASES[1:] + PHASES[:1]))
# Handover limits, adopted from the first cut's candidates: at VDD/2, no two
# phases high for longer than OVERLAP_MAX_S and no phase high for no longer
# than DEAD_MAX_S around a handover.
V_MID = 0.60
STILL_V = 10e-3        # a control clock moving no more than this peak to peak is stopped
OVERLAP_MAX_S = 1e-9
DEAD_MAX_S = 5e-9
# Convergence tolerances between the maximum step and half of it.
FREQ_TOL = 0.01        # |f_half - f_max| / f_max
CURRENT_TOL = 0.02     # |I_half - I_max| / I_max
TIMING_TOL_S = 0.2e-9  # |worst_half - worst_max| for overlap and dead time

SOLVER = "rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9"
CURRENT_BUDGET_A = 1.0e-6   # design note: oscillator and divider at 1.2 V, 27 C
FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "mos_hv": "cornerMOShv.lib",
               "hbt": "cornerHBT.lib", "res": "cornerRES.lib",
               "cap": "cornerCAP.lib"}
OSDI = ("psp103", "psp103_nqs", "r3_cmc")
SIGNALS = ("v(xdut.osc)", "v(chop)", "v(p1)", "v(p2)", "v(p3)", "v(vdd)")
KEYS = ("osc", "chop", "p1", "p2", "p3", "vdd")
PRINT_REL_TOL = 1e-5  # ngspice prints scalars to about seven figures
TIME_EPS_S = 1e-15   # allow rounding at window endpoints and in timestep differences
# The negative control: the ring's first stage made like the other four.
ASYMMETRIC = "XR1N ro2 ro1 vss vss sg13_lv_nmos w=0.18u l=12u ng=1 m=1"
SYMMETRIC = ASYMMETRIC.replace("w=0.18u", "w=0.15u")
# The batch fleet: one deck per worker, the whole-job ceiling above.
UNIT_TIMEOUT_S = 3300
WORKERS = 8
CAPACITY_WAIT_S = "600"


class Unit(NamedTuple):
    wave: str
    step: str
    variant: str = "full"
    corner: str = CORNER
    temp: int = TEMP
    vdd: float = VDD
    hold_s: float | None = None     # None: HOLD_S

    @property
    def uid(self) -> str:
        base = "_".join(x for x in ("" if self.variant == "full" else self.variant,
                                    self.wave, self.step) if x)
        if (self.corner, self.temp, self.vdd, self.hold_s) == (CORNER, TEMP, VDD, None):
            return base
        return f"{base}_{self.corner}_{str(self.temp).replace('-', 'm')}_{round(self.vdd * 100)}"

    @property
    def ramp(self) -> float:
        return (SLOW_RAMP_S if self.wave == "slow100ms" else FAST_RAMP_S) * (self.vdd / VDD)

    @property
    def supply(self) -> list[tuple[float, float]]:
        """VDD PWL points from 0 V."""
        v, r = self.vdd, self.ramp
        if self.wave != "brownout":
            return [(0.0, 0.0), (r, v)]
        fall = r + SETTLE_S + PREDIP_S
        bottom = fall + DIP_FALL_S
        rise = bottom + DIP_BOTTOM_S
        return [(0.0, 0.0), (r, v), (fall, v), (bottom, DIP_V), (rise, DIP_V),
                (rise + (v - DIP_V) / DIP_RATE_V_PER_S, v)]

    @property
    def dip(self) -> tuple[float, float, float, float] | None:
        """(fall, bottom, rise, back) of the brownout dip."""
        if self.wave != "brownout":
            return None
        p = self.supply
        return p[2][0], p[3][0], p[4][0], p[5][0]

    @property
    def stop(self) -> float:
        return self.supply[-1][0] + SETTLE_S + (HOLD_S if self.hold_s is None else self.hold_s)

    @property
    def windows(self) -> dict[str, tuple[float, float]]:
        """Steady windows at full rail; the last one is the measurement window."""
        if self.dip is None:
            return {"steady": (self.ramp + SETTLE_S, self.stop)}
        fall, _, _, back = self.dip
        return {"predip": (self.ramp + SETTLE_S, fall), "recovered": (back + SETTLE_S, self.stop)}

    @property
    def window(self) -> tuple[float, float]:
        return list(self.windows.values())[-1]

    @property
    def tmax(self) -> float:
        if self.variant == "fullwindow":
            return self.tick_s
        return (SLOW_STEPS if self.wave == "slow100ms" else STEPS)[self.step]

    @property
    def tick_s(self) -> float:
        return TIMING_TICK_S[self.step]

    @property
    def window_step(self) -> float:
        """Largest sample gap a steady window may contain."""
        return self.tmax


UNITS = tuple(Unit(w, s) for w, s in UNIT_SPECS)
CONTROL = Unit("fast10us", "max", "nostartup")
ALL_UNITS = UNITS + (CONTROL,)


def grid_corners() -> list[str]:
    """The corner list of sim/reset-path/run.py `corners()`."""
    return [c.name for c in resolve_corners(["spec"])] + ["bcs", "wcs"]


def grid_units(wave: str) -> list[Unit]:
    return [Unit(wave, "max", "full", c, t, v, GRID_HOLD_S)
            for c in grid_corners() for t in GRID_TEMPS for v in GRID_SUPPLIES]


GRID_UNITS = tuple(u for w in ("fast10us", "brownout", "slow100ms") for u in grid_units(w))
# The 100 ms ramp's solver variants at tt (issue #90, sim/clock-gen/slowramp.py):
# the `slow100ms_max` unit and the grid's `fast10us_max_tt_27_120` unit under
# each name, the deck's `.options` line being the variant's entry. `baseline`
# is SOLVER; `probe` is SOLVER with the ring, buffer and divider nodes saved
# as well (PROBE_SIGNALS), to see what the abort looks like. Stated before the
# runs; a variant is a candidate only if its slow unit passes and its fast
# control stays within the declared tolerances of the baseline's.
SOLVER_VARIANTS = {
    "baseline": SOLVER,
    "probe": SOLVER,
    "itl4": SOLVER.replace("itl4=100", "itl4=500"),
    "trtol": SOLVER + " trtol=3",
    "tight": SOLVER.replace("abstol=1e-9", "reltol=1e-4 vntol=1e-7 abstol=1e-11"),
    "cshunt13": SOLVER.replace("cshunt=1e-14", "cshunt=1e-13"),
    "gmin": SOLVER + " gmin=1e-9",
    "loose": SOLVER.replace("itl4=100", "itl4=500").replace("abstol=1e-9", "reltol=1e-2 vntol=1e-4 abstol=1e-8"),
    "lvltim": SOLVER + " lvltim=1",
}
PROBE_SIGNALS = tuple(f"v(xdut.{n})" for n in
                      ("ro1", "ro2", "ro3", "ro4", "ro5", "ob0", "ob1", "oscb", "tm", "ts", "tq", "chopb"))
# The phase-overlap probe at the grid points that overlap (`ff`, 125 C) beside
# the typical point: the one-hot counter's masters, slaves, NOR output and the
# C2MOS stack mid-nodes (sim/clock-gen/overlap.py).
LATCH_SIGNALS = tuple(f"v(xdut.{n})" for n in
                      ("chopb", "r1d", "r1m", "r1q", "r2m", "r2q", "r3m", "r3q",
                       "R1Ma", "R1Mb", "R1Sa", "R1Sb", "R2Ma", "R2Mb", "R2Sa", "R2Sb",
                       "R3Ma", "R3Mb", "R3Sa", "R3Sb"))
EXTRA_SIGNALS = {"probe": PROBE_SIGNALS, "latches": LATCH_SIGNALS}
SLOW_RAMP_UNITS = tuple(Unit(w, "max", v, CORNER, TEMP, VDD, GRID_HOLD_S if w == "fast10us" else None)
                        for v in SOLVER_VARIANTS for w in (("slow100ms",) if v == "probe" else ("slow100ms", "fast10us")))
OVERLAP_UNITS = tuple(Unit("fast10us", "max", "latches", c, t, VDD, GRID_HOLD_S) for c, t in (("ff", 125), ("tt", 27)))
# Supplement the 20 ns grid at the six hot supplies/corners in #135. The
# tick-sized maximum step resolves the entire pre-dip and recovered windows.
FULL_WINDOW_UNITS = tuple(u._replace(variant="fullwindow") for u in GRID_UNITS
                          if u.wave in ("fast10us", "brownout") and u.corner in ("ff", "bcs") and u.temp == 125)
KNOWN_UNITS = ALL_UNITS + GRID_UNITS + SLOW_RAMP_UNITS + OVERLAP_UNITS + FULL_WINDOW_UNITS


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


def netlist_text(u: Unit = Unit("fast10us", "max")) -> str:
    """The exported generator netlist, in the unit's variant."""
    text = NETLIST.read_text()
    if u.variant == "nostartup":
        if ASYMMETRIC not in text:
            raise SystemExit(f"{NETLIST} lacks the asymmetric first stage this bench disables")
        text = text.replace(ASYMMETRIC, SYMMETRIC)
    return text


def dut_netlist(text: str) -> list[str]:
    """The exported netlist without its comments and pin declarations."""
    return [ln for ln in text.splitlines() if not ln.startswith(("*",))]


def tick_lines(u: Unit) -> list[str]:
    """Sample the end of every steady window at most `tick_s` apart.

    A PWL or PULSE edge is a breakpoint the solver must stop at, so a train
    of them bounds the step. The source drives an isolated resistor and
    touches neither the DUT nor its supply. The pulse count (PULSE's eighth
    parameter) ends each train at its window's end; without it the train runs
    to the stop time and forces fine steps on everything that follows.
    """
    if u.tmax <= u.tick_s:
        return []  # the transient itself already bounds every sample gap
    lines = []
    tick = u.tick_s
    pulses = round(TIMING_S / (2 * tick))
    for name, (_, hi) in u.windows.items():
        lines += [f"Vtick{name} tick{name} 0 PULSE(0 1.2 {hi - TIMING_S:.9g} {tick:g} {tick:g} 0 "
                  f"{2 * tick:g} {pulses})",
                  f"Rtick{name} tick{name} 0 1k"]
    return lines


def body(u: Unit, text: str | None = None) -> str:
    """Circuit body at this unit's supply waveform (no libraries or control)."""
    text = netlist_text(u) if text is None else text
    pwl = " ".join(f"{t:.9g} {v:g}" for t, v in u.supply)
    lines = [f"* clock_gen {u.uid} bench (generated by run.py): supply points {pwl}",
             f"Vdd vdd 0 PWL({pwl})",
             "Xdut vdd 0 chop p1 p2 p3 clock_gen",
             *load_lines(), *dut_netlist(text), *tick_lines(u)]
    return "\n".join(lines) + "\n"


def control(u: Unit) -> list[str]:
    lo, hi = u.window
    saved = SIGNALS + EXTRA_SIGNALS.get(u.variant, ())
    return ["set num_threads=1", "set filetype=binary",
            *[f"pre_osdi $PDK_ROOT/ihp-sg13g2/libs.tech/ngspice/osdi/{n}.osdi" for n in OSDI],
            "save " + " ".join(saved) + " i(vdd) i(vld)",
            f"tran {u.tmax:g} {u.stop:.9g} 0 {u.tmax:g} uic",
            "let n = length(time)", "print n",
            "let tlast = time[n - 1]", "print tlast",
            f"meas tran m_idd AVG i(vdd) from={lo:.9g} to={hi:.9g}",
            f"meas tran m_ild AVG i(vld) from={lo:.9g} to={hi:.9g}",
            "write raw_file " + " ".join(saved) + " i(vdd) i(vld)", "quit"]


def deck(u: Unit, raw_file: str = "run.raw", text: str | None = None, solver: str | None = None) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host."""
    solver = solver or SOLVER_VARIANTS.get(u.variant) or os.environ.get("CLOCK_GEN_SOLVER", SOLVER)
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = resolve_corners([u.corner])[0]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f"* clock_gen {u.uid}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()],
             f".temp {u.temp}", f".options {solver}", body(u, text).rstrip("\n"),
             ".control", *control(u), ".endc", ".end", ""]
    return "\n".join(lines).replace("raw_file", raw_file)


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/ (the three waveforms)."""
    return {f"clock_gen_{w}.spice": body(Unit(w, "max")) for w in WAVES}


# ---------------------------------------------------------------------------
# Reading a run
# ---------------------------------------------------------------------------

def read_raw(path: Path, *, title: str | None = None,
             expected_sha256: str | None = None) -> tuple[list[str], array, int]:
    """`parse_raw` of the file at `path`. Validate any supplied identity against the bytes read."""
    data = path.read_bytes()
    if expected_sha256 is not None and hashlib.sha256(data).hexdigest() != expected_sha256:
        raise ValueError("raw output does not match the fleet report's digest")
    return parse_raw(data, path, title=title)


def parse_raw(data: bytes, path: Path, *, title: str | None = None) -> tuple[list[str], array, int]:
    """(vector names, values, variables per point) of an ngspice binary raw
    file's bytes: `No. Points` rows of `No. Variables` little-endian float64,
    the first of each row the time. `path` only names the file in errors."""
    marker = b"\nBinary:\n"
    head, _, blob = data.partition(marker)
    if not blob or len(blob) % 8:
        raise ValueError(f"{path}: not a binary raw file")
    header = head.decode()
    fields = dict(ln.split(":", 1) for ln in header.splitlines() if ":" in ln)
    if title is not None and fields.get("Title", "").strip() != title:
        raise ValueError(f"raw file is titled {fields.get('Title', '').strip()!r}, expected {title!r}")
    try:
        nvar = int(fields["No. Variables"])
        npt = int(fields["No. Points"])
    except KeyError as exc:
        raise ValueError(f"{path}: raw header lacks {exc.args[0]}") from None
    names = [ln.split()[1] for ln in header.split("Variables:\n", 1)[1].splitlines()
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


def waveforms(raw_path: Path) -> tuple[array, dict[str, array]]:
    """(time, {osc, chop, p1, p2, p3, vdd}) of a run's raw file."""
    names, values, nvar = read_raw(raw_path)
    t = values[0::nvar]
    try:
        y = {key: values[names.index(name)::nvar] for key, name in zip(KEYS, SIGNALS)}
    except ValueError:
        raise ValueError(f"waveform lacks a saved signal (saved: {', '.join(names)})") from None
    return t, y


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
# Counting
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


def crossings(t, y, level: float) -> tuple[list[float], list[float]]:
    """Rising and falling crossings of one level, interpolated between samples."""
    rises, falls = [], []
    above = y[0] >= level
    for i in range(1, len(t)):
        a, b = y[i - 1], y[i]
        if (b >= level) != above:
            (rises if b >= level else falls).append(t[i - 1] + (level - a) * (t[i] - t[i - 1]) / (b - a))
            above = b >= level
    return rises, falls


def state_at(signal, when: float) -> int | None:
    initial, rises, falls = signal
    r, f = bisect_right(rises, when), bisect_right(falls, when)
    if r and (not f or rises[r - 1] > falls[f - 1]):
        return 1
    return 0 if f else initial


def phase_edges(phases, chop_rises) -> tuple[list[list[float]], list[tuple[str, float]]]:
    """Phase edges grouped under the chop rise each lies beside, and the stray ones."""
    grouped = [[] for _ in chop_rises]
    stray = []
    for name, (_, rises, falls) in zip(PHASES, phases):
        for edge in rises + falls:
            left = bisect_left(chop_rises, edge - HANDOVER_S)
            right = bisect_right(chop_rises, edge + GUARD_S)
            if right - left == 1:
                grouped[left].append(edge)
            else:
                stray.append((name, edge))
    return grouped, stray


def clock_transitions(t, y) -> dict:
    return {name: transitions(t, y[name]) for name in CLOCK_IDLE_MAX_S}


def idle_intervals(clocks, lo: float, hi: float):
    """Find long intervals between observed rises, clipped to [lo, hi]."""
    for name, limit in CLOCK_IDLE_MAX_S.items():
        _, rises, _ = clocks[name]
        observed = rises[bisect_right(rises, lo):bisect_left(rises, hi)]
        for start, end in pairwise([lo, *observed, hi]):
            if end - start > limit + TIME_EPS_S:
                yield name, start, end


def idle_problem(name: str, start: float, end: float) -> str:
    return (f"{name} idle for {(end - start) * 1e6:.3f} us from {start * 1e6:.4f} to "
            f"{end * 1e6:.4f} us (limit {CLOCK_IDLE_MAX_S[name] * 1e6:g} us between rises)")


def period_grades(t, y, clocks, lo: float, hi: float) -> list[dict]:
    """The grades alone from `graded_periods()`."""
    return graded_periods(t, y, clocks, lo, hi)[0]


def graded_periods(t, y, clocks, lo: float, hi: float) -> tuple[list[dict], list[tuple[str, float]]]:
    """Grade every full chop period that lies in [lo, hi], and list every stray
    phase edge of the whole waveform, inside those periods or not.

    The one set of per-period rules behind `count()`, `startup()` and the
    brown-out states: `problems` (oscillator rises, phase state, edge count),
    `stray` (phase edges inside the period beside no single chop rise) and
    `order_problem` (the high phase does not follow that of the last period that had one).
    `ok` covers the first two, which belong to the period alone.
    """
    _, osc_rises, _ = clocks["osc"]
    _, chop_rises, chop_falls = clocks["chop"]
    phases = [transitions(t, y[name]) for name in PHASES]
    grouped, stray = phase_edges(phases, chop_rises)
    grades = []
    for i in range(len(chop_rises) - 1):
        a, b = chop_rises[i], chop_rises[i + 1]
        if a < lo or b > hi:
            continue
        problems = []
        falls = chop_falls[bisect_right(chop_falls, a):bisect_left(chop_falls, b)]
        before, after = bisect_left(osc_rises, a), bisect_left(osc_rises, b)
        n = after - before
        if n != OSC_RISES_PER_CHOP:
            problems.append(f"has {n} oscillator rises")
        state = None
        if len(falls) != 1:
            problems.append(f"has {len(falls)} falling crossing(s)")
        else:
            if n == OSC_RISES_PER_CHOP and bisect_left(osc_rises, falls[0]) - before != 1:
                problems.append("its halves do not each span one oscillator cycle")
            state = tuple(state_at(phase, (a + falls[0]) / 2) for phase in phases)
            if state not in PHASE_ORDER:
                problems.append(f"phases p1,p2,p3 = {state} at the midpoint")
        edges = sorted(grouped[i])
        if len(edges) != PHASE_EDGES_PER_CHOP:
            problems.append(f"has {len(edges)} phase edges")
        phase = PHASE_ORDER.get(state)
        previous = next((g["phase"] for g in reversed(grades) if g["phase"] is not None), None)
        order_problem = (f"phase order {previous} -> {phase}"
                         if None not in (previous, phase) and phase != (previous + 1) % 3 else None)
        inside = [f"phase edge {name} at {edge * 1e6:.4f} us is beside no chop rise or is beside more than one"
                  for name, edge in stray if a <= edge < b]
        grades.append({"rise": a, "end": b, "period_s": b - a, "osc_rises": n,
                       "phase": phase, "edges": edges,
                       "stray": inside, "order_problem": order_problem,
                       "ok": not problems and not inside,
                       "problems": [f"chop period {a * 1e6:.4f}-{b * 1e6:.4f} us " + p for p in problems]})
    return grades, stray


def count(t, y, window: tuple[float, float], max_step_s: float, vdd: float = VDD) -> dict:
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
    off = max(abs(v - vdd) for v in y["vdd"][start:end + 1])
    verdict["vdd_off_window_v"] = off
    if off > RAIL_V:
        problems.append(f"VDD is {off * 1e3:.1f} mV off {vdd:g} V in the window")

    clocks = clock_transitions(t, y)
    osc_rises = clocks["osc"][1]
    osc_in_window = osc_rises[bisect_left(osc_rises, lo):bisect_left(osc_rises, hi)]
    chop_rises = clocks["chop"][1]
    first, last = bisect_left(chop_rises, lo), bisect_left(chop_rises, hi)
    grades, stray = graded_periods(t, y, clocks, lo, hi)
    for name, edge in stray:
        if lo <= edge < hi:
            problems.append(f"phase edge {name} at {edge * 1e6:.4f} us "
                            "is beside no chop rise or is beside more than one")
    if last - first < 2:
        problems.append(f"{last - first} chop rising crossing(s) in the window")
    problems.extend(idle_problem(*interval) for interval in idle_intervals(clocks, lo, hi))
    seq = []
    for g in grades:
        problems.extend(g["problems"])
        if g["phase"] is not None:
            if g["order_problem"]:
                problems.append(f"{g['order_problem']} at sequence index {len(seq)}")
            seq.append(g["phase"])
    covered = sum(g["period_s"] for g in grades)

    def frequency(edges):
        return (len(edges) - 1) / (edges[-1] - edges[0]) if len(edges) >= 2 else None

    verdict.update(chop_rises=last - first, periods=len(grades), covered_s=covered,
                   osc_rises_in_window=len(osc_in_window),
                   chop_period_s=covered / len(grades) if grades else None,
                   f_osc_hz=frequency(osc_in_window), f_chop_hz=frequency(chop_rises[first:last]),
                   phase_sequence=seq,
                   handover_max_s=max((g["edges"][-1] - g["rise"] for g in grades if g["edges"]),
                                      default=None))
    return finish()


def startup(t, y, t_from: float, t_until: float) -> dict:
    """Startup time: from `t_from` to the first chop rising crossing after which
    every full chop period up to `t_until` counts, in phase order and with no
    stray phase edge or idle clock interval. That run of periods must hold at
    least one full phase cycle, else there is no startup."""
    clocks = clock_transitions(t, y)
    grades, stray = graded_periods(t, y, clocks, t_from, t_until)
    verdict = {"from_s": t_from, "until_s": t_until, "periods": len(grades),
               "t_valid_s": None, "startup_s": None, "bad_periods": None,
               "vdd_at_valid_v": None, "sequence": [], "pass": False}
    idle = list(idle_intervals(clocks, t_from, t_until))
    resumed = max((end for _, _, end in idle), default=t_from)
    first_good = len(grades)
    while first_good and grades[first_good - 1]["ok"] and grades[first_good - 1]["rise"] >= resumed:
        first_good -= 1
        # a wrong step into this period ends the run here; the period itself counts
        if grades[first_good]["order_problem"]:
            break
    # edges after the last full period have no grade to carry them
    if grades and any(grades[-1]["end"] <= edge < t_until for _, edge in stray):
        first_good = len(grades)
    # a wrong step ends the run one period in, so a short run shows no phase order
    if len(grades) - first_good < len(PHASES):
        verdict["problems"] = [idle_problem(name, start, end) for name, start, end in idle if end == t_until]
        if not verdict["problems"]:
            verdict["problems"] = [f"no run of {len(PHASES)} counting chop periods in phase order "
                                   f"reaches {t_until:.6g} s from {t_from:.6g} s"]
        return verdict
    t_valid = grades[first_good]["rise"]
    k = bisect_left(t, t_valid)
    vdd = y["vdd"][min(k, len(t) - 1)]
    verdict.update({"t_valid_s": t_valid, "startup_s": t_valid - t_from, "bad_periods": first_good,
                    "vdd_at_valid_v": vdd, "pass": True,
                    "sequence": [g["phase"] for g in grades[first_good:first_good + 6] if g["phase"] is not None]})
    return verdict


def supply_at(points: list[tuple[float, float]], when: float) -> float:
    """The PWL supply at `when`; it holds its end values outside its points."""
    k = bisect_right([p[0] for p in points], when)
    if k == 0:
        return points[0][1]
    if k == len(points):
        return points[-1][1]
    (t0, v0), (t1, v1) = points[k - 1], points[k]
    return v0 + (v1 - v0) * (when - t0) / (t1 - t0)


def coverage(t, y, u: Unit, lo: float, hi: float) -> list[str]:
    """Why the waveform is no evidence about [lo, hi]; empty if it is.

    It must span the interval with no sample gap above the unit's maximum
    step, hold finite signals, and show the VDD the deck applies (ramp, and
    dip for the brownout) at every sample.
    """
    if len(t) < 2:
        return ["fewer than two samples in the waveform"]
    if not all(math.isfinite(x) for x in t) or any(t[i] <= t[i - 1] for i in range(1, len(t))):
        return ["waveform times must be finite and strictly increasing"]
    # a `uic` transient saves its first point within one step of 0 s
    if t[0] > lo + u.tmax + TIME_EPS_S or t[-1] < hi - 1e-9:
        return [f"waveform spans {t[0]:.6g} to {t[-1]:.6g} s, not {lo:.6g} to {hi:.6g} s"]
    start = max(0, bisect_right(t, lo) - 1)
    end = min(len(t) - 1, bisect_left(t, hi))
    gap = max((t[i] - t[i - 1] for i in range(start + 1, end + 1)), default=0.0)
    if gap > u.tmax + TIME_EPS_S:
        return [f"sample gap {gap * 1e9:.3f} ns between {lo:.6g} and {hi:.6g} s exceeds "
                f"the {u.tmax * 1e9:g} ns bound"]
    if any(len(sig) != len(t) or not all(math.isfinite(x) for x in sig) for sig in y.values()):
        return ["waveform signals must have a finite value at each sample"]
    points = u.supply
    for i in range(start, end + 1):
        want = supply_at(points, t[i])
        if abs(y["vdd"][i] - want) > RAIL_V:
            return [f"saved VDD is {y['vdd'][i]:.3f} V at {t[i]:.6g} s where the supply is {want:.3f} V"]
    return []


def first_valid_crossing(t, y, u: Unit, t_from: float, t_until: float, covered_from: float) -> dict:
    """`startup()`, claimed only if the waveform covers [covered_from, t_until]."""
    problems = coverage(t, y, u, covered_from, t_until)
    if not problems:
        return startup(t, y, t_from, t_until)
    return {"from_s": t_from, "until_s": t_until, "periods": 0, "t_valid_s": None,
            "startup_s": None, "bad_periods": None, "vdd_at_valid_v": None,
            "sequence": [], "pass": False, "problems": problems}


def control_outcome(t, y, u: Unit, counting: dict) -> tuple[str, str]:
    """Look for sustained stopped clocks or illegal levels in the control window."""
    problems = coverage(t, y, u, 0.0, u.stop)
    if problems:
        return "inconclusive", problems[0]
    lo, hi = u.window
    # Include both bracketing samples so a constant state covers the endpoints.
    span = slice(max(0, bisect_right(t, lo) - 1), bisect_left(t, hi) + 1)
    for name in ("osc", "chop"):
        values = y[name][span]
        if max(values) <= V_LO or min(values) >= V_HI:
            return "expected", f"{name} stayed at one logic level throughout the steady window"
        if max(values) - min(values) <= STILL_V:
            return "expected", (f"{name} stayed stationary at {min(values):.3f} to {max(values):.3f} V "
                                "throughout the steady window")
    phase_samples = zip(*(y[name][span] for name in PHASES))
    if all(max(levels) <= V_LO or sum(v >= V_HI for v in levels) >= 2 for levels in phase_samples):
        return "expected", "every steady-window sample has all phases low or at least two high"
    if counting["pass"]:
        return "unexpected", "chop periods count with the startup path removed"
    if counting["f_osc_hz"] and counting["f_chop_hz"]:
        return "unexpected", "both clocks run with counting or timing errors: " + counting["problems"][0]
    return "inconclusive", "the trace establishes neither a stopped clock nor a sustained illegal state"


def handovers(t, y, window: tuple[float, float], tick_s: float, since: float | None = None) -> dict:
    """Overlap and dead time at every handover of a steady window.

    Each of p1 -> p2, p2 -> p3 and p3 -> p1 must be resolved at least once.
    A handover is the interval from GUARD_S before a chop rising crossing to
    HANDOVER_S after it. Each phase's crossings of V_MID are interpolated
    between samples; overlap is the time two or more phases are above V_MID
    and dead time the time none is. A handover is resolved only if no two of
    its samples are further apart than `tick_s`. Handovers whose interval
    starts before `since` are left out: there the deck has no fine tick.

    Exactly one phase must be high at both ends of the interval; otherwise
    the overlap or dead time runs across an end, the value read is only a
    lower bound, and that is a problem.

    No evidence is not a pass: a chop rise no phase is high before at VDD/2
    (`n_no_predecessor`, nothing to hand over from) is a problem, and so is
    a window with no handover to grade.
    """
    lo, hi = window
    chop_rises = transitions(t, y["chop"])[1]
    phase_cross = [crossings(t, y[name], V_MID) for name in PHASES]
    out = {"n": 0, "n_resolved": 0, "n_no_predecessor": 0, "max_gap_s": None,
           "worst_overlap_s": None, "worst_dead_s": None, "worst_rise_s": None,
           "overlap_rise_s": None, "list": [], "problems": []}
    for a in chop_rises:
        left, right = a - GUARD_S, a + HANDOVER_S
        if left < lo or right > hi or (since is not None and left < since):
            continue
        before = [name for name in PHASES if _level_at(t, y[name], left) >= V_MID]
        after = [name for name in PHASES if _level_at(t, y[name], right) >= V_MID]
        high = len(before)
        if high == 0:
            out["n_no_predecessor"] += 1
            out["problems"].append(f"chop rise at {a:.6g} s has no phase above {V_MID:g} V before it, "
                                   "so its handover is not measured")
            continue
        events = []
        for rises, falls in phase_cross:
            events += [(x, 1) for x in rises[bisect_right(rises, left):bisect_left(rises, right)]]
            events += [(x, -1) for x in falls[bisect_right(falls, left):bisect_left(falls, right)]]
        events.sort()
        cursor, overlap, dead, peak = left, 0.0, 0.0, high
        for when, change in events:
            if high >= 2:
                overlap += when - cursor
            elif high == 0:
                dead += when - cursor
            cursor, high = when, high + change
            peak = max(peak, high)
        if high >= 2:
            overlap += right - cursor
        elif high == 0:
            dead += right - cursor
        outgoing = before[0] if len(before) == 1 else None
        incoming = after[0] if len(after) == 1 else None
        for end, count_high in (("start", len(before)), ("end", len(after))):
            if count_high != 1:
                out["problems"].append(f"handover at {a:.6g} s has {count_high} phases above {V_MID:g} V "
                                       f"at the {end} of its interval")
        if outgoing and incoming and (outgoing, incoming) not in PHASE_TRANSITIONS:
            out["problems"].append(f"handover at {a:.6g} s goes from {outgoing} to {incoming}")
        out["n"] += 1
        i0, i1 = bisect_right(t, left), bisect_left(t, right)
        gap = max((t[i] - t[i - 1] for i in range(max(i0, 1), i1 + 1)), default=0.0)
        resolved = gap <= tick_s + TIME_EPS_S
        out["max_gap_s"] = max(out["max_gap_s"] or 0.0, gap)
        out["list"].append({"rise_s": a, "overlap_s": overlap, "dead_s": dead,
                            "outgoing": outgoing, "incoming": incoming,
                            "phases_high_max": peak, "max_gap_s": gap, "resolved": resolved})
        if not resolved:
            out["problems"].append(f"handover at {a:.6g} s is sampled {gap * 1e9:.3f} ns apart, "
                                   f"more than the {tick_s * 1e9:g} ns tick")
            continue
        out["n_resolved"] += 1
        if out["worst_overlap_s"] is None or overlap > out["worst_overlap_s"]:
            out.update(worst_overlap_s=overlap, overlap_rise_s=a)
        if out["worst_dead_s"] is None or dead > out["worst_dead_s"]:
            out.update(worst_dead_s=dead, worst_rise_s=a)
    measured = {(h["outgoing"], h["incoming"]) for h in out["list"] if h["resolved"]}
    out["missing_transitions"] = [f"{src} -> {dst}" for src, dst in PHASE_TRANSITIONS
                                  if (src, dst) not in measured]
    if not out["n"]:
        out["problems"].append(f"no handover measured between {lo if since is None else max(lo, since):.6g} "
                               f"and {hi:.6g} s")
    elif out["missing_transitions"]:
        out["problems"].append("no resolved handover for " + ", ".join(out["missing_transitions"]))
    return out


def _level_at(t, sig, when: float) -> float:
    """The signal at `when`, interpolated between its bracketing samples."""
    k = bisect_right(t, when)
    if k == 0:
        return sig[0]
    if k >= len(t):
        return sig[-1]
    a, b = t[k - 1], t[k]
    return sig[k - 1] if b == a else sig[k - 1] + (sig[k] - sig[k - 1]) * (when - a) / (b - a)


def window_timing(t, y, window: tuple[float, float], tick_s: float) -> dict:
    """What the samples of a whole steady window show about the handover limits.

    `observed_overlap_s` and `observed_dead_s` are the longest stretches of
    consecutive samples with two or more, or no, phases above V_MID: lower
    bounds whatever the sample spacing. Only a window sampled no further
    apart than `tick_s` throughout (`window_resolved`) can show the limits
    met; elsewhere a shorter violation can hide between samples.
    """
    lo, hi = window
    first, end = bisect_left(t, lo), bisect_right(t, hi)
    # every sample interval that reaches into the window
    after, last = bisect_right(t, lo + TIME_EPS_S), bisect_left(t, hi - TIME_EPS_S)
    gap = max((t[i] - t[i - 1] for i in range(max(after, 1), min(last + 1, len(t)))), default=None)
    covered = len(t) > 1 and t[0] <= lo + TIME_EPS_S and t[-1] >= hi - TIME_EPS_S
    out = {"window_max_gap_s": gap,
           "window_resolved": bool(covered and gap is not None and gap <= tick_s + TIME_EPS_S),
           "observed_overlap_s": 0.0, "observed_overlap_at_s": None,
           "observed_dead_s": 0.0, "observed_dead_at_s": None}
    p1, p2, p3 = (y[name] for name in PHASES)
    state = since = None
    for i in range(first, end):
        high = (p1[i] >= V_MID) + (p2[i] >= V_MID) + (p3[i] >= V_MID)
        now = "dead" if high == 0 else "overlap" if high > 1 else None
        if now != state:
            state, since = now, t[i]
        if now and t[i] - since > out[f"observed_{now}_s"]:
            out[f"observed_{now}_s"], out[f"observed_{now}_at_s"] = t[i] - since, since
    return out


def timing_misses(timing: dict) -> list[dict]:
    """Handover results outside the declared limits: the resolved handovers'
    worst values, and anything longer the whole window's samples show."""
    misses = []
    for what, limit, worst, at in (("overlap", OVERLAP_MAX_S, "worst_overlap_s", "overlap_rise_s"),
                                   ("dead_time", DEAD_MAX_S, "worst_dead_s", "worst_rise_s")):
        kind = what.split("_")[0]
        seen = [(timing.get(worst), timing.get(at)),
                (timing.get(f"observed_{kind}_s"), timing.get(f"observed_{kind}_at_s"))]
        value, when = max(((v, w) for v, w in seen if v is not None), key=lambda x: x[0], default=(None, None))
        if value is not None and value > limit:
            misses.append({"what": what, "value_s": value, "limit_s": limit, "at_s": when})
    return misses


def convergence(a: dict, b: dict, windows) -> dict:
    """Compare a wave's `max` and `half` units against the declared tolerances.

    `within` is False if any comparison fails, True only if every one was
    made (frequency, current, and overlap and dead time in each of `windows`)
    and passed, and None when evidence is missing.
    """
    out = {"f_rel": None, "i_rel": None, "timing": {}, "within": None, "conditions": []}
    for field in ("solver", "netlist_sha256", "core_netlist_sha256", "load_sha256",
                  "ngspice_version", "pdk_version", "corner", "temperature_c", "supply", "windows_s",
                  "timing_span_s"):
        values = a.get(field), b.get(field)
        if any(v in (None, "", "unknown") for v in values):
            out["conditions"].append(f"{field} unavailable")
        elif values[0] != values[1]:
            out["conditions"].append(f"{field} differs")
    for field in ("pdk_install_sha256", "osdi_sha256", "cpu_model", "backend"):
        if a.get(field) != b.get(field):
            out["conditions"].append(f"{field} differs")
    for field in ("tmax_s", "tick_s"):
        if not (a.get(field) and b.get(field) and a[field] == 2 * b[field]):
            out["conditions"].append(f"{field} lacks a max/half pair")
    if out["conditions"] or not (a.get("pass") and b.get("pass")):
        return out
    if not (a.get("f_osc_hz") and a.get("iclk_a")) or any(
            b.get(key) is None for key in ("f_osc_hz", "iclk_a")):
        return out
    out["f_rel"] = (b["f_osc_hz"] - a["f_osc_hz"]) / a["f_osc_hz"]
    out["i_rel"] = (b["iclk_a"] - a["iclk_a"]) / a["iclk_a"]
    failed = abs(out["f_rel"]) > FREQ_TOL or abs(out["i_rel"]) > CURRENT_TOL
    missing = False
    for window in windows:
        ta = (a.get("timing") or {}).get(window) or {}
        tb = (b.get("timing") or {}).get(window) or {}
        deltas = out["timing"][window] = {}
        for key, delta in (("worst_overlap_s", "overlap_delta_s"), ("worst_dead_s", "dead_delta_s")):
            if any(t.get(key) is None or t.get("missing_transitions") != [] for t in (ta, tb)):
                deltas[delta] = None
                missing = True
            else:
                deltas[delta] = tb[key] - ta[key]
                failed = failed or abs(deltas[delta]) > TIMING_TOL_S
    out["within"] = False if failed else None if missing else True
    return out


def unit_of(result: dict) -> Unit:
    return Unit(result["wave"], result["step"], result.get("variant", "full"),
                result.get("corner") or CORNER, result.get("temperature_c", TEMP),
                result.get("vdd", VDD), result.get("hold_s"))


def normalised(y: dict, vdd: float) -> dict:
    """The clock signals referred to a 1.20 V rail, so the thresholds scale with
    VDD; `vdd` itself is left as saved."""
    if vdd == VDD:
        return y
    k = VDD / vdd
    return {name: sig if name == "vdd" else array("d", (v * k for v in sig))
            for name, sig in y.items()}


def check_result(result: dict, raw_path: Path) -> dict:
    """Grade one attempt; a completed simulator process is only a prerequisite."""
    u = unit_of(result)
    problems = list(result.get("problems", []))
    misses = []
    verdict = {"uid": u.uid, "variant": u.variant, "windows": {}, "timing": {},
               "startup": None, "first_valid": None, "recovery": None, "dip": None}
    if u.variant == "nostartup":
        verdict["control"] = "inconclusive"
    n_problems = len(problems)
    if not result.get("completed") or result.get("exit", 0) != 0:
        if not problems:
            problems.append("simulation did not complete")
            n_problems += 1
    else:
        try:
            t, y = waveforms(raw_path)
            y = normalised(y, u.vdd)
            for name, w in u.windows.items():
                verdict["windows"][name] = count(t, y, w, u.window_step, u.vdd)
                problems.extend(verdict["windows"][name]["problems"])
                n_problems += verdict["windows"][name]["n_problems"]
                span = result.get("timing_span_s") or TIMING_S
                verdict["timing"][name] = handovers(t, y, w, u.tick_s, since=w[1] - span)
                verdict["timing"][name].update(window_timing(t, y, w, u.tick_s))
                problems.extend(verdict["timing"][name]["problems"])
                n_problems += len(verdict["timing"][name]["problems"])
                misses.extend({**m, "window": name} for m in timing_misses(verdict["timing"][name]))
        except (OSError, ValueError, IndexError, ZeroDivisionError) as exc:
            problems.append(f"unreadable waveform: {exc}")
            n_problems += 1
        else:
            until = u.stop if u.dip is None else u.dip[0]
            if u.variant == "nostartup":
                verdict["control"], verdict["control_reason"] = control_outcome(
                    t, y, u, verdict["windows"]["steady"])
            verdict["startup"] = first_valid_crossing(t, y, u, u.ramp, until, 0.0)
            verdict["first_valid"] = first_valid_crossing(t, y, u, 0.0, until, 0.0)
            if u.dip is not None:
                verdict["recovery"] = first_valid_crossing(t, y, u, u.dip[3], u.stop, u.dip[0])
                if not coverage(t, y, u, u.dip[0], u.stop):
                    verdict["dip"] = dip_states(t, y, u)
                    levels = verdict["dip"]["phase_levels_at_bottom_v"]
                    verdict["dip"]["phase_levels_at_bottom_v"] = [v * u.vdd / VDD for v in levels]
                for key in ("startup", "recovery"):
                    if not verdict[key]["pass"]:
                        problems.extend(f"{key}: {p}" for p in verdict[key]["problems"])
                        n_problems += 1
            elif not verdict["startup"]["pass"]:
                problems.extend(verdict["startup"]["problems"])
                n_problems += 1
            flat = verdict["windows"][list(u.windows)[-1]]
            verdict.update(f_osc_hz=flat["f_osc_hz"], f_chop_hz=flat["f_chop_hz"],
                           periods=flat["periods"], phase_sequence=flat["phase_sequence"],
                           max_gap_s=flat["max_gap_s"], chop_period_s=flat["chop_period_s"],
                           handover_max_s=flat["handover_max_s"])
        idd, ild = result.get("m_idd"), result.get("m_ild")
        if idd is None or ild is None or not all(math.isfinite(x) for x in (idd, ild)):
            problems.append("no supply-current measurement in the window")
            n_problems += 1
        else:
            # ngspice reports i(Vdd) negative into the circuit, i(Vld) positive.
            verdict.update(idd_a=-idd, ild_a=ild, iclk_a=-idd - ild)
            # the budget is quoted at 1.20 V, 27 C
            if (u.temp, u.vdd) == (TEMP, VDD) and verdict["iclk_a"] > CURRENT_BUDGET_A:
                misses.append({"what": "current", "value_a": verdict["iclk_a"],
                               "limit_a": CURRENT_BUDGET_A})
    return {**verdict, "uid": u.uid, "pass": not n_problems, "problems": problems[:30],
            "n_problems": n_problems, "misses": misses,
            # None: nothing missed, but the limits are not shown met (the unit did not pass,
            # or part of a steady window is sampled too coarsely to resolve a handover).
            "within_limits": False if misses else (True if not n_problems and verdict["timing"] and all(
                h["window_resolved"] for h in verdict["timing"].values()) else None),
            "points": result.get("points"), "wall_s": result.get("wall_s"),
            "tlast_s": result.get("tlast"), "stop_s": u.stop}


def dip_states(t, y, u: Unit) -> dict:
    """The divider's phases through the brownout dip: what the latches hold at
    the bottom, and how the one-hot cycle restarts after the return."""
    fall, _, rise, back = u.dip
    k = min(bisect_left(t, rise), len(t) - 1)
    clocks = clock_transitions(t, y)
    chop_rises = clocks["chop"][1]
    grades = period_grades(t, y, clocks, back, u.stop)
    return {"phase_levels_at_bottom_v": [y[name][k] for name in PHASES],
            "chop_rises_in_dip": bisect_left(chop_rises, back) - bisect_left(chop_rises, fall),
            "periods_after_return": len(grades),
            "illegal_after_return": sum(1 for g in grades if g["phase"] is None),
            "bad_after_return": sum(1 for g in grades if not g["ok"] or g["order_problem"])}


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
        try:
            if marker.is_file():
                return marker.read_text().strip() or "unknown"
        except (OSError, UnicodeError):
            pass
    return "unknown"


def write_json(path: Path, data: dict) -> None:
    # Publish only complete JSON documents to concurrent readers.
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        json.dump(data, stream, indent=1)
        stream.write("\n")
    Path(stream.name).replace(path)


def sha256_of(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def local_model_inputs() -> dict:
    """Identify the compiled compact models that the local deck loads."""
    identity: dict = {"pdk_version": pdk_version()}
    root = os.environ.get("PDK_ROOT")
    if root:
        osdi = Path(root) / "ihp-sg13g2" / "libs.tech" / "ngspice" / "osdi"
        hashes = {}
        for name in OSDI:
            path = osdi / f"{name}.osdi"
            try:
                hashes[path.name] = sha256_of(path)
            except OSError:
                hashes[path.name] = None   # keep ngspice's own diagnostic for an unreadable model
        identity["osdi_sha256"] = hashes
    return identity


def run_inputs(u: Unit, netlist: str) -> dict:
    """Freeze the source identities and run conditions when generating a deck."""
    return {"netlist_sha256": hashlib.sha256(netlist.encode()).hexdigest(),
            "core_netlist_sha256": hashlib.sha256(CORE_NETLIST.read_bytes()).hexdigest(),
            "load_sha256": hashlib.sha256("\n".join(load_lines()).encode()).hexdigest(),
            "temperature_c": u.temp, "corner": u.corner, "vdd": u.vdd, "hold_s": u.hold_s,
            "timing_span_s": max(hi - lo for lo, hi in u.windows.values()) if u.variant == "fullwindow" else TIMING_S,
            "tmax_s": u.tmax, "tick_s": u.tick_s,
            "windows_s": {k: list(v) for k, v in u.windows.items()},
            "supply": [list(point) for point in u.supply]}


def identity_problems(uid: str, stdout: str, raw_path: Path) -> list[str]:
    """Why the transcript and the raw file are not evidence about one run of `uid`.

    ngspice prints the deck's title line as `Circuit:` and writes it into the
    raw header. The printed point count and last time must also be those of
    the raw file, to the precision ngspice prints them with.
    """
    title = f"* clock_gen {uid}"
    problems = []
    named = {m.strip() for m in re.findall(r"^Circuit:(.*)$", stdout, re.M)}
    points, tlast = printed(stdout, "n"), printed(stdout, "tlast")
    if named - {title}:
        problems.append(f"the transcript is of {', '.join(sorted(named - {title}))}, not {title}")
    elif not named and (points is not None or tlast is not None or parse_measurements(stdout)):
        problems.append("the transcript does not name its circuit")
    if not raw_path.is_file():
        return problems
    try:
        _, values, nvar = read_raw(raw_path)
        head = raw_path.read_bytes().partition(b"\nBinary:\n")[0].decode()
        found = re.search(r"^Title:(.*)$", head, re.M)
        count_, last = len(values) // nvar, values[-nvar]
    except (OSError, ValueError, IndexError):
        return problems          # grading reports the unreadable waveform
    if not found or found[1].strip() != title:
        problems.append(f"the raw file is titled {found[1].strip() if found else None!r}, not {title!r}")
    for name, said, got in (("point count", points, count_), ("last time", tlast, last)):
        if said is not None and not math.isclose(said, got, rel_tol=PRINT_REL_TOL):
            problems.append(f"the transcript's {name} {said:.7g} is not the raw file's {got:.7g}")
    return problems


def base_result(u: Unit, deck_path: Path, stdout: str, stderr: str, exit: int,
                wall: float | None, raw_path: Path | None = None,
                sources: dict | None = None) -> dict:
    """What a run's files say about it, before its waveform is graded.

    `sources` holds the source identities and conditions saved with the deck;
    without it (a run here and now) they are read from the checkout.
    """
    if sources is None:
        sources = run_inputs(u, netlist_text(u))
    raw_path = raw_path or deck_path.parent / f"{u.uid}.raw"
    mismatched = identity_problems(u.uid, stdout, raw_path)
    # a contradicted transcript supplies no number about this unit
    transcript = "" if mismatched else stdout
    points, tlast = printed(transcript, "n"), printed(transcript, "tlast")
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
    problems = list(mismatched)
    if tlast is None or not math.isfinite(tlast) or tlast < u.stop - 1e-9:
        problems.append(f"did not reach the stop time {u.stop:.6g} s: last point {tlast}")
    if exit:
        problems.append(f"ngspice exited with status {exit}")
    if "aborted" in stderr.lower():
        problems.append("ngspice reported an aborted analysis")
    if not raw_path.is_file():
        problems.append("no raw file")
    return {
        "uid": u.uid, "wave": u.wave, "step": u.step, "variant": u.variant,
        "deck": deck_path.name,
        "deck_sha256": sha256_of(deck_path),
        "netlist_sha256": sources.get("netlist_sha256"),
        "core_netlist_sha256": sources.get("core_netlist_sha256"),
        "load_sha256": sources.get("load_sha256"),
        "temperature_c": sources.get("temperature_c"), "corner": sources.get("corner"),
        "vdd": u.vdd, "hold_s": u.hold_s,
        "solver": solver_of(deck_path) if deck_path.is_file() else None,
        "tmax_s": sources.get("tmax_s"), "tick_s": sources.get("tick_s"),
        "timing_span_s": sources.get("timing_span_s"),
        "window_step_s": u.window_step, "stop_s": u.stop, "window_s": list(u.window),
        "windows_s": sources.get("windows_s"), "ramp_s": u.ramp,
        "supply": sources.get("supply"), "dip_s": list(u.dip) if u.dip else None,
        "exit": exit, "wall_s": wall, "points": points, "tlast": tlast,
        **parse_measurements(transcript),
        "solver_message": solver_message(stderr) if problems else None,
        "completed": not problems, "problems": problems,
    }


def link_latest(unit_dir: Path, directory: Path) -> None:
    # Publish at launch so a retry in progress cannot expose its predecessor's pass.
    link = unit_dir / (directory.name + ".link")
    link.symlink_to(directory.name, target_is_directory=True)
    link.replace(unit_dir / "latest")


def run_local(out: Path, u: Unit, budget_s: float | None = None, started=None) -> dict:
    """Run the deck, then keep it with its logs, raw and grade in a new attempt.

    `budget_s` bounds the wall time; a unit killed at it exits 124, as under
    `timeout`, and is not a completion. The budget is written into the attempt
    (`budget.json`) before the run; `started` is called with its directory."""
    unit_dir = out / u.uid
    unit_dir.mkdir(parents=True, exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix="attempt-", dir=unit_dir))
    if budget_s is not None:
        write_json(directory / "budget.json", {"budget_s": budget_s})
    link_latest(unit_dir, directory)
    if started is not None:
        started(directory)
    deck_path = directory / f"{u.uid}.spice"
    netlist = netlist_text(u)
    sources = run_inputs(u, netlist)
    models = local_model_inputs()
    deck_path.write_text(deck(u, f"{u.uid}.raw", text=netlist))
    t0 = time.monotonic()
    with (directory / "stdout.txt").open("w") as so, (directory / "stderr.txt").open("w") as se:
        try:
            code = subprocess.call(["ngspice", "-b", deck_path.name], cwd=directory, stdout=so, stderr=se,
                                   **({} if budget_s is None else {"timeout": budget_s}))
        except subprocess.TimeoutExpired:
            se.write(f"\nngspice was killed at the {budget_s:g} s timeout\n")
            code = 124
        except OSError as exc:
            se.write(f"Could not start ngspice: {exc}\n")
            code = 127
    wall = time.monotonic() - t0
    result = base_result(u, deck_path, (directory / "stdout.txt").read_text(errors="replace"),
                         (directory / "stderr.txt").read_text(errors="replace"), code, wall, sources=sources)
    result.update(ngspice_version=ngspice_version(), **models)
    verdict = check_result(result, directory / f"{u.uid}.raw")
    write_json(directory / "verdict.json", verdict)
    write_json(directory / "result.json", result)
    return {**result, **verdict}


def attempt_dirs(out: Path) -> dict[str, Path]:
    """Resolve each latest attempt once; support pre-existing flat output trees."""
    found = {}
    for u in KNOWN_UNITS:
        unit_dir = out / u.uid
        latest = unit_dir / "latest"
        if latest.is_symlink():
            found[u.uid] = latest.resolve(strict=True)
        elif (unit_dir / "result.json").is_file():
            found[u.uid] = unit_dir
    return found


def job_dirs(out: Path) -> list[Path]:
    """Every submitted `<wave>/job*/` under a campaign tree, sorted by path,
    including jobs whose report has not arrived."""
    return sorted(p.parent for p in out.glob("*/job*/request.json"))


def submit(out: Path, pattern: str = "", backend: str = "batch",
           candidates: tuple[Unit, ...] = ALL_UNITS, *, submit_only: bool = False) -> int:
    """Write every matching deck and run the list through klt sim."""
    units = [u for u in candidates if re.search(pattern, u.uid)]
    if not units:
        print(f"No clock_gen units match {pattern!r}", file=sys.stderr)
        return 2
    request = out / "request.json"
    busy = f"{out} already has a campaign: use a fresh output directory"
    if request.exists():
        raise SystemExit(busy)
    decks = out / "decks"
    try:
        # Reserve the campaign before any shared file is written.
        decks.mkdir(parents=True)
    except FileExistsError:
        raise SystemExit(busy) from None
    local_inputs = local_model_inputs() if backend == "local" else {}
    entries, sources = [], {}
    for u in units:
        netlist = netlist_text(u)
        deck_path = decks / f"{u.uid}.spice"
        deck_path.write_text(deck(u, f"{u.uid}.raw", text=netlist))
        sources[u.uid] = {"deck_sha256": sha256_of(deck_path), **run_inputs(u, netlist), **local_inputs}
        entries.append({"id": u.uid, "deck": f"decks/{u.uid}.spice", "outputs": [f"{u.uid}.raw"],
                        "timeout_s": UNIT_TIMEOUT_S})
    write_json(out / "sources.json", sources)
    write_json(request, {"backend": backend, "models": {"pdk": "ihp-sg13g2"},
                         "decks": entries, "options": {"max_workers": WORKERS}})
    extra = (["--wait-for-capacity", os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", CAPACITY_WAIT_S)]
             if backend == "batch" else ["--max-workers", "2"])
    if submit_only:
        extra.append("--submit-only")
    report = out / ("receipt.json" if submit_only else "report.json")
    cmd = ["klt", "sim", str(request), "--backend", backend if backend == "batch" else "local-parallel",
           *extra, "-o", str(out / "artifacts"), "--report-out", str(report),
           "--format", "json"]
    print(f"klt sim started ({len(units)} units, {backend})", flush=True)
    with (out / "stdout.json").open("w") as so, (out / "stderr.log").open("w") as se:
        code = subprocess.call(cmd, stdout=so, stderr=se)
    print(f"klt sim exit {code}", flush=True)
    return code


def artifact_path(directory: Path, reported: str, filename: str, optional: bool = False) -> Path:
    """Accept klt's basename and unit-prefixed spellings for this exact input."""
    if reported not in (filename, f"{directory.name}/{filename}"):
        raise ValueError(f"unexpected artifact path for {filename}")
    path = (directory / filename).resolve()
    if path.parent != directory:
        raise ValueError(f"{filename} resolves outside {directory.name}")
    if not path.is_file() and not (optional and not path.exists()):
        raise ValueError(f"missing or unreadable {directory.name}/{filename}")
    return path


def stage_fleet_unit(out: Path, directory: Path, u: Unit, entry: dict, sent: dict):
    """Keep the unit's readable inputs and diagnose file errors before grading it."""
    artifacts = out / "artifacts" / u.uid
    problems, logs = [], {}
    for stream in ("stdout", "stderr"):
        try:
            path = artifact_path(artifacts, entry.get(stream), f"{stream}.bin")
            if entry.get(f"{stream}_sha256") not in (None, sha256_of(path)):
                raise ValueError(f"{u.uid}/{stream}.bin does not match the fleet report's digest")
            logs[stream] = path.read_text(errors="replace")
        except (OSError, RuntimeError, ValueError) as exc:
            problems.append(str(exc))
            logs[stream] = ""

    deck_name = f"{u.uid}.spice"
    digest = sent.get("deck_sha256")
    try:
        submitted = artifact_path(out / "decks", deck_name, deck_name)
        staged = directory / deck_name
        shutil.copyfile(submitted, staged)
        if not digest:
            problems.append("sources.json has no record of this unit's submitted deck")
        elif sha256_of(staged) != digest:
            problems.append("the submitted deck changed since submit")
        if entry.get("deck_sha256") != digest:
            problems.append("the fleet report's deck digest is not the submitted deck's")
        returned = artifact_path(artifacts, entry.get("deck", deck_name), deck_name, optional=True)
        if returned.exists() and sha256_of(returned) != digest:
            problems.append("the returned deck is not the submitted deck")
    except (OSError, RuntimeError, ValueError) as exc:
        problems.append(str(exc))

    raw_name = f"{u.uid}.raw"
    outputs = entry.get("outputs")
    if outputs:
        try:
            if not isinstance(outputs, list) or len(outputs) != 1:
                raise ValueError(f"expected one raw output for {u.uid}")
            raw = artifact_path(artifacts, outputs[0], raw_name)
            reported = (entry.get("output_sha256") or {}).get(raw_name)
            if reported not in (None, sha256_of(raw)):
                raise ValueError(f"{u.uid}/{raw_name} does not match the fleet report's digest")
            # Pin the verified input for later regrades, even if klt replaces its path.
            try:
                os.link(raw, directory / raw_name)
            except OSError as exc:
                if exc.errno != errno.EXDEV:
                    raise
                shutil.copyfile(raw, directory / raw_name)
        except (OSError, RuntimeError, ValueError) as exc:
            problems.append(str(exc))
    return logs["stdout"], logs["stderr"], problems


def collect(out: Path) -> dict[str, dict]:
    """Grade each unit of a submitted run from the files klt sim brought back."""
    out = out.resolve()
    report_path = out / "report.json"
    if not report_path.is_file():
        raise SystemExit(f"no {report_path}; run submit first")
    report = json.loads(report_path.read_text())
    environment = report.get("environment") or {}
    backend = report.get("backend") or "unknown"
    local = backend in ("local", "local-parallel") and environment.get("engine_host", "local") == "local"
    remote = environment.get("remote") or {}
    worker = remote.get("worker_environment") or {}
    pdk = (worker.get("pdk") or {}).get("install") or {}
    sources_path = out / "sources.json"
    sources = json.loads(sources_path.read_text()) if sources_path.is_file() else {}
    results = {}
    for entry in report.get("units", []):
        u = next((x for x in KNOWN_UNITS if x.uid == entry["id"]), None)
        if u is None:
            continue
        unit_dir = out / u.uid
        unit_dir.mkdir(parents=True, exist_ok=True)
        directory = Path(tempfile.mkdtemp(prefix="batch-", dir=unit_dir))
        deck_path = directory / f"{u.uid}.spice"
        sent = sources.get(u.uid) or {}
        stdout, stderr, problems = stage_fleet_unit(out, directory, u, entry, sent)
        exit = entry.get("exit_code")
        if entry.get("timed_out"):
            stderr += f"\nngspice was killed at the {UNIT_TIMEOUT_S:g} s timeout\n"
            exit = exit or 124
        raw = directory / f"{u.uid}.raw"
        if not raw.is_file():
            stderr += "\nngspice wrote no raw file\n"
        result = base_result(u, deck_path, stdout, stderr, exit, entry.get("duration_s"),
                             raw_path=raw, sources=sent)
        if problems:
            result["completed"] = False
            result["problems"] = problems + result["problems"]
        version = sent.get("pdk_version") if local else pdk.get("version")
        if local and "osdi_sha256" in sent:
            result["osdi_sha256"] = sent["osdi_sha256"]
        result.update(backend=backend, job_id=remote.get("job_id"),
                      instance_type=remote.get("instance_type"), cpu_model=worker.get("cpu_model"),
                      pdk_version=version or "unknown", pdk_install_sha256=pdk.get("sha256"),
                      ngspice_version=entry.get("engine_version") or environment.get("engine_version") or "unknown",
                      runner_klt_version=remote.get("runner_klt_version"),
                      capacity_wait_s=((remote.get("capacity_wait") or {}).get("waited_s")),
                      diagnostics=[d.get("code") for d in entry.get("diagnostics", [])])
        verdict = check_result(result, raw)
        for name, text in (("stdout.txt", stdout), ("stderr.txt", stderr)):
            (directory / name).write_text(text)
        write_json(directory / "verdict.json", verdict)
        write_json(directory / "result.json", result)
        link_latest(unit_dir, directory)
        results[u.uid] = {**result, **verdict}
    return results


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
            if verdict_file.is_file():
                r.update({k: v for k, v in json.loads(verdict_file.read_text()).items()
                          if k not in ("pass", "problems", "n_problems")})
        found[uid] = directory, r
    return found


def collect_all(out: Path) -> dict[str, dict]:
    """uid -> result with its grade, for every available unit under out."""
    return {uid: result for uid, (_, result) in completed_attempts(out).items()}


def requested_units(out: Path) -> list[str]:
    """The unit IDs of the submitted request; empty for a tree of local runs."""
    request = out / "request.json"
    if not request.is_file():
        return []
    return [entry["id"] for entry in json.loads(request.read_text())["decks"]]


def unreturned_units(out: Path) -> list[str]:
    """Requested units the fleet's own report does not contain. A later local
    run of one of them does not make the submitted campaign complete."""
    report = out / "report.json"
    units = json.loads(report.read_text()).get("units", []) if report.is_file() else []
    reported = {entry["id"] for entry in units}
    return [uid for uid in requested_units(out) if uid not in reported]


def regrade(out: Path) -> int:
    """Regrade the latest attempt of every unit under out; 1 if any fails, a
    requested unit has no attempt or is not in the fleet report, or the
    negative control does not respond as expected."""
    directories = attempt_dirs(out)
    if not directories:
        print(f"no attempts under {out}", file=sys.stderr)
        return 1
    passed = True
    unreturned = unreturned_units(out)
    for uid in requested_units(out):
        if uid not in directories or uid in unreturned:
            print(uid, "FAIL (requested, but no result came back)")
            passed = False
    for uid, directory in sorted(directories.items()):
        result_file = directory / "result.json"
        if not result_file.is_file():
            print(uid, "FAIL (no finished attempt)")
            passed = False
            continue
        r = json.loads(result_file.read_text())
        raw = directory / f"{uid}.raw"
        v = check_result(r, raw)
        write_json(directory / "verdict.json", v)
        if "control" in v:
            print(uid, "CONTROL", v["control"], v.get("control_reason", ""))
            if v["control"] != "expected":
                print(r.get("solver_message") or "; ".join(v["problems"]))
                passed = False
            continue
        print(uid, "PASS" if v["pass"] else "FAIL", v["n_problems"], "problems",
              "MISSES " + ", ".join(m["what"] for m in v["misses"]) if v["misses"]
              else "" if v["within_limits"]
              else "NO MISS SEEN; TIMING LIMITS NOT SHOWN outside the tick" if v["pass"]
              else "LIMITS NOT ASSESSED")
        if not v["pass"]:
            print(r.get("solver_message") or "; ".join(v["problems"]))
            passed = False
    return 0 if passed else 1


def summary(r: dict) -> str:
    return json.dumps({k: r.get(k) for k in ("uid", "completed", "pass", "within_limits", "points",
                                             "wall_s", "tlast", "solver_message", "problems", "misses",
                                             *(["control"] if "control" in r else []))})


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["local"] and len(argv) in (3, 4):
        out = Path(argv[1]).resolve()
        uid = "_".join(argv[2:])
        u = next((candidate for candidate in KNOWN_UNITS if candidate.uid == uid), None)
        if u is None:
            print(f"unknown unit: {uid}", file=sys.stderr)
            return 2
        r = run_local(out, u)
        print(summary(r))
        return 0 if r["pass"] else 1
    if argv[:1] == ["submit"]:
        args = [a for a in argv[1:] if not a.startswith("--")]
        flags = [a for a in argv[1:] if a.startswith("--")]
        if len(args) > 2 or flags not in ([], ["--local"]):
            print(__doc__, file=sys.stderr)
            return 2
        out = Path(args[0]).resolve() if args else Path("sim/clock-gen/_build/run").resolve()
        code = submit(out, args[1] if len(args) == 2 else "", "local" if flags else "batch")
        if not (out / "report.json").is_file():
            return code or 1
        results = collect(out)
        for r in results.values():
            print(summary(r))
        graded = regrade(out)
        return code or graded
    if argv[:1] == ["collect"] and len(argv) == 2:
        out = Path(argv[1]).resolve()
        for r in collect(out).values():
            print(summary(r))
        return regrade(out)
    if argv[:1] == ["check"] and len(argv) == 2:
        return regrade(Path(argv[1]).resolve())
    if argv[:1] == ["record"] and len(argv) == 3:
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
