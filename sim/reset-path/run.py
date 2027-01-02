#!/usr/bin/env python3
"""Characterization of design/por_reset (issue #25), via `klt sim`.

    python3 sim/reset-path/run.py generate            # testbench/ circuit bodies
    python3 sim/reset-path/run.py submit OUT [REGEX] [--units-per-job N] [--in-flight K]
                                                      # batch job(s), one per group or slice
    python3 sim/reset-path/run.py local OUT REGEX     # one-point probes, here
    python3 sim/reset-path/run.py record OUT ID [--subset-reason TEXT]

Every unit is a set of transients from a discharged rail (`uic`; no `.ic`,
`.nodeset` or forced bias) with an **ideal** reference source: its level and
its arrival time are bench parameters, not a designed circuit. One deck per
(corner, temperature, supply) holds every bench of a variant, so each unit's
4b fault bottom is that sample's own measured falling trip minus 50 mV.
Results are reported against proposed spec rows 2 to 4; nothing here applies
a ratified pass or fail. Standard library only; PVT sections come from
sim/harness/corners.py.
"""

from __future__ import annotations

import argparse
import errno
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time
from collections.abc import Iterable
from enum import Enum
from pathlib import Path
from textwrap import dedent
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

NETLIST = ROOT / "design" / "por_reset.spice"
BENCH = HERE / "testbench"
CORNER_SET = "spec"
#: The all-family corners beside the nine section 4 corners: the filter timing
#: depends on resistor and capacitor extremes together with the MOS corners,
#: which the single-axis section 4 points never combine.
JOINT_CORNERS = ("bcs", "wcs")
TEMPS = (-40, 27, 125)
SUPPLIES = (1.08, 1.2, 1.32)

# Bench parameters of the ideal reference (not a designed circuit).
VREF_V = 0.75               # level at the vref pin
T_REF_S = 0.0               # the reference rises from t = 0 ...
T_REF_RISE_S = 1e-6         # ... in 1 us, and then stays

# Written-down criteria of the benches (spec rows 2 to 4, all proposed).
BISECT_LO_V, BISECT_HI_V = 0.60, 1.30   # 8 halvings -> 2.7 mV, finer than the 5 mV resolution
BISECT_ITERS = 8
#: The 12 V/s return needs a bracket narrow enough to resolve the 1 µs release
#: floor: 16 halvings -> 10.7 µV, 0.9 µs at that rate.
REL4_BISECT_ITERS = 16
T_REL_MIN_S = 1e-6          # row 4d: earliest a latched pin may leave valid low
T_REL_MAX_S = 1e-3          # row 4d: a hold level releases within this
QS_RATE = 12.0              # V/s: quasi-static ramp and sweep (section 3)
RATE_100US = 1.2 / 100e-6   # V/s: W-100us, brings a dip waveform to its released state
RATE_FAST = 0.12e6          # V/s: W-fast
HOLD_S = 2e-3               # hold after a ramp or a recovery (section 3)
PAUSE_S = 100e-6            # 4c pause / hold at 0.4 V
EDGE_S = 100e-9             # dip edges, 10-90 %
WORKERS = 8                 # ngspice processes per fleet instance (one per physical core)
UNIT_TIMEOUT_S = 3300       # the full TT deck with the 10 ns return took 2570 s
FLEET_JOB_CEILING_S = 3600  # max_job_seconds in the archived sim fleet reports
JOB_OVERHEAD_S = 120        # klt's per-job startup allowance
POLL_S = 5                  # how often a capped submit checks its batch jobs
#: An analysis ngspice aborts is retried on these settings, in order, until one
#: reaches its stop time; the rung that completed is printed as `recoveries_N`.
#: At -40 C in the slow MOS corners trapezoidal steps at the default tolerance
#: now and then stop with "Timestep too small" at `xdut.vsense` on a crossing of
#: the comparator, and no single setting removes it: `method=gear` passed three
#: such decks and failed in two others, as did `cshunt`, and `itl4` or `trtol`
#: changed nothing. The default tolerance is restored after each analysis.
RECOVERY = ("reltol=1.2e-3", "reltol=1.5e-3", "reltol=2e-3", "method=gear")
#: Before a single transient: drop every earlier plot.
FRESH = ["destroy all", "let const.reached = 0"]
#: Before a bisection trial, whose stop time is a vector of the constant plot.
SEARCH = ["destroy all", "setplot const", "let const.reached = 0"]
JOB_FILES = ("request.json", "report.json", "stdout.json", "stderr.log")
IMMUNITY_V = 0.60           # 4a bottom
REJECT_S = 1e-6             # 4a bottom hold
FAULT_S = 3e-6              # 4b bottom holds run here
VALID_V = 0.40              # 4c supply
VALID_LOW_V = 0.20          # 4c: RST_N <= 0.20 V
OVERDRIVE_V = 0.05          # 4b: bottom at the falling trip - 50 mV
FAULT_QUANTUM_V = 1e-6      # the deck floors that bottom to the microvolt
#: Covers the residual measurement's rounding before flooring to a microvolt.
FAULT_FLOOR_GUARD_V = 1e-8
FAULT_BOTTOM = f"floor((const.fault_bottom - {FAULT_FLOOR_GUARD_V:g}) * 1e6) / 1e6"
DEADLINE_S = 3e-6           # 4b
AFTER_REJECT_S = 10e-6      # 4a: stay high for 10 us after recovery
FINE_S = 10e-9              # time step for 100 ns edges, adjacent holds and the 12 V/s return
DIP_MAX_STEP_S = 2e-6       # ordinary ngspice tmax on the dip transient
REL4_SEARCH_STEP_S = 20e-6  # the 12 V/s bracket search replays the dips without the fine clock
PAD_S = 100e-9              # dip window: 100 ns before the fall, 100 ns after the return
NPU_HOLD_S = T_REL_MAX_S + 20e-6    # no-pull-up bench: past the release deadline

FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "hbt": "cornerHBT.lib",
               "res": "cornerRES.lib", "cap": "cornerCAP.lib"}
OSDI = ("psp103", "psp103_nqs", "r3_cmc")
#: Unexpanded on purpose: PDK paths resolve on the executing host.
PDK_NGSPICE = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
#: variant -> benches it runs
VARIANTS = {"full": ("trips", "dips", "cold", "npu"),
            "nocap": ("dips",),      # every deglitch capacitor and its switch removed
            "nohys": ("trips",)}     # switched divider resistor removed
CONTROL_VARIANTS = ("nocap", "nohys")


class FaultFloor(Enum):
    """Deck variants for fresh runs and byte-for-byte archive verification."""

    CURRENT = "current"
    FIXED_OFFSET = "fixed-offset"  # 2026-12-28-fault-floor campaign
    LEGACY = "legacy"              # earlier campaigns and candidate comparisons


def corners() -> list[str]:
    return [c.name for c in resolve_corners([CORNER_SET])] + list(JOINT_CORNERS)


class Unit(NamedTuple):
    uid: str
    variant: str   # circuit it simulates, and the batch job group it runs in
    corner: str
    temp: int
    vdd: float


def unit(variant: str, corner: str, temp: int, vdd: float) -> Unit:
    uid = f"{variant}_{corner}_{str(temp).replace('-', 'm')}_{round(vdd * 100)}"
    return Unit(uid, variant, corner, temp, vdd)


def parse_point(name: str) -> tuple[str, int, float]:
    """The corner, temperature and supply of a `unit` ID without its variant."""
    corner, temp, supply = name.rsplit("_", 2)
    return corner, int(temp.replace("m", "-")), int(supply) / 100


def units() -> list[Unit]:
    out = [unit("full", c, t, v) for c in corners() for t in TEMPS for v in SUPPLIES]
    out += [unit(variant, c, t, 1.2) for variant in CONTROL_VARIANTS
            for c in corners() for t in TEMPS]
    return out


class Wave:
    """A piecewise-linear stimulus and the (start, end) of its named edges."""

    def __init__(self) -> None:
        self.points: list[tuple[float, float]] = [(0.0, 0.0)]
        self.marks: dict[str, tuple[float, float]] = {}

    @property
    def t(self) -> float:
        return self.points[-1][0]

    def hold(self, duration: float) -> None:
        self.points.append((self.t + duration, self.points[-1][1]))

    def to(self, level: float, *, edge: float | None = None, rate: float | None = None,
           name: str | None = None) -> None:
        t0, v0 = self.points[-1]
        duration = edge / 0.8 if edge is not None else abs(level - v0) / rate
        self.points.append((t0 + duration, level))
        if name:
            self.marks[name] = (t0, t0 + duration)


def trips_wave(vc: float = 1.2) -> Wave:
    """12 V/s to the corner supply, 2 ms hold, 12 V/s down to 0.4 V, 2 ms hold."""
    w = Wave()
    w.to(vc, rate=QS_RATE, name="ramp")
    w.hold(HOLD_S)
    w.to(VALID_V, rate=QS_RATE, name="sweep")
    w.hold(HOLD_S)
    return w


def dips_wave(vc: float) -> Wave:
    """Released at vc, then 4a, 4b at 0.60 V, 4b at the sample's overdrive
    bottom (added by the gate source), and the 4c step; 2 ms between."""
    w = Wave()
    w.to(vc, rate=RATE_100US, name="ramp")
    w.hold(HOLD_S)
    w.to(IMMUNITY_V, edge=EDGE_S, name="fall1")
    w.hold(REJECT_S)
    w.to(vc, edge=EDGE_S, name="rise1")
    w.hold(HOLD_S)
    w.to(IMMUNITY_V, edge=EDGE_S, name="fall2")
    w.hold(FAULT_S)
    w.to(vc, edge=EDGE_S, name="rise2")
    w.hold(HOLD_S)
    w.to(0.0, edge=EDGE_S, name="fall3")
    w.hold(FAULT_S)
    w.to(vc, edge=EDGE_S, name="rise3")
    w.hold(HOLD_S)
    w.to(VALID_V, edge=EDGE_S, name="fall4")
    w.hold(PAUSE_S)
    w.to(vc, rate=QS_RATE, name="rise4")
    w.hold(HOLD_S)
    return w


def gate_wave(marks: dict[str, tuple[float, float]]) -> Wave:
    """1 during the third dip's bottom, ramping over its edges."""
    w = Wave()
    (f0, f1), (r0, r1) = marks["fall3"], marks["rise3"]
    w.points += [(f0, 0.0), (f1, 1.0), (r0, 1.0), (r1, 0.0)]
    return w


def cold_wave(vc: float, rate: float, hold: float = HOLD_S) -> Wave:
    """4c at cold start: ramp to 0.4 V, pause 100 us, resume to vc, hold."""
    w = Wave()
    w.to(VALID_V, rate=rate, name="ramp")
    w.hold(PAUSE_S)
    w.to(vc, rate=rate, name="resume")
    w.hold(hold)
    return w


def npu_wave(vc: float) -> Wave:
    """Startup, sustained dip and recovery with only the 10 pF load. Both holds
    outlast the latest permitted release (row 4d)."""
    w = Wave()
    w.to(vc, rate=RATE_FAST, name="ramp")
    w.hold(NPU_HOLD_S)
    w.to(IMMUNITY_V, edge=EDGE_S, name="fall")
    w.hold(10e-6)
    w.to(vc, edge=EDGE_S, name="rise")
    w.hold(NPU_HOLD_S)
    return w


def pwl(name: str, points: list[tuple[float, float]]) -> str:
    body = " ".join(f"{t:.12g} {v:.9g}" for t, v in points)
    return f"V{name} {name} 0 PWL({body})"


def breakpoint_clock(windows: Iterable[tuple[float, float]], step: float,
                     gate: str, model: str) -> list[str]:
    """Cards for ngspice's triangle model to set breakpoints inside `windows`.

    `windows` are ordered (start, stop) times, sampled at `step`. `gate` is
    the expression that drives the clock and `model` names its model card.
    Driving an isolated resistor leaves the DUT and its supply untouched.
    """
    points = [(0., 0.)]
    for start, stop in windows:
        points += [(start - 2 * step, 0.), (start - step, 1.),
                   (stop + step, 1.), (stop + 2 * step, 0.)]
    return [pwl("windows", points), f"Bclock_en clock_en 0 V = {gate}",
            f"Aclock clock_en tick {model}", "Rtick tick 0 1k",
            f".model {model} triangle(cntl_array=[0 1] "
            f"freq_array=[1 {_f(1.01 / step)}])"]


def dip_clock(vc: float, *, with_return: bool = True) -> list[str]:
    """Use the ngspice triangle model's temporary breakpoints in dip windows.

    A compact gate waveform selects the clock only on the dip transient.
    The fourth window runs through 100 ns after the 12 V/s return ends: the
    fine step is not relaxed on that return. `with_return=False` ends that
    window 100 ns after the 0.4 V hold instead, for a deck that does not
    trace the return.
    """
    windows = dip_windows(vc)
    stop = windows["rel4"][1] if with_return else windows["4c_hold"][1]
    ordered = [windows[f"dip{i}"] for i in (1, 2, 3)] + [(windows["4c_hold"][0], stop)]
    return breakpoint_clock(ordered, FINE_S, "v(d)*v(windows)", "dip_clock")


def dut_netlist(variant: str, text: str) -> list[str]:
    """The exported netlist with the variant's one change."""
    lines = [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]
    if variant == "nocap":
        # Every deglitch capacitor goes, with the switch that couples C2 to
        # the supply: a fast supply step would otherwise still reach the
        # filter node through the capacitor left in place.
        lines = [ln for ln in lines if not ln.startswith(("XCF ", "XC2 ", "XPS "))]
    elif variant == "nohys":
        # RB2 and the switch go; RB then reaches vss directly in both states.
        lines = [ln for ln in lines if not ln.startswith(("XRB2 ", "XNSW "))]
        hits = [i for i, ln in enumerate(lines) if ln.startswith("XRB vsense rb2 vss ")]
        if len(hits) != 1:
            raise SystemExit("cannot rewire XRB: the divider bottom line was not found")
        lines[hits[0]] = lines[hits[0]].replace(" vsense rb2 vss ", " vsense vss vss ")
    elif variant != "full":
        raise ValueError(variant)
    return lines


def sources(vc: float) -> list[str]:
    """Select a supply waveform or clamp a search ramp at the hold level."""
    dips = dips_wave(vc)
    resume = dips.marks["rise4"][0]
    return ["* waveform gains (altered between transients)",
            "Vh h 0 0", "Vl l 0 1", "Vd d 0 0", "Vb b 0 0", "Vc1 c1 0 0", "Vc2 c2 0 0", "Vn n 0 0",
            "Vl4 l4 0 0", "Vs s 0 1",
            f"Vrate search_rate 0 {QS_RATE}", "Vpause search_pause 0 0",
            f"Bsearch search 0 V = v(s) * min(v(h), v(search_rate) * (time - "
            f"min(max(time - {VALID_V}/v(search_rate), 0), v(search_pause))))",
            "* the 12 V/s return's own bracket search, which replaces the plain ramp "
            "search (vs = 0): the dips through the 0.4 V hold (the fault bottom still "
            "arrives through v(b)*v(pgate)), then a 12 V/s rise from 0.4 V to the level",
            "Bsearch4 search4 0 V = v(l4) * (v(pdip4) + min(max(v(h) - "
            f"{VALID_V}, 0), v(search_rate) * max(time - {_f(resume)}, 0)))",
            "Vrl rl 0 100k",
            pwl("ptri", trips_wave(vc).points),
            pwl("pdip", dips.points),
            pwl("pdip4", [p for p in dips.points if p[0] <= resume]),
            pwl("pgate", gate_wave(dips.marks).points),
            pwl("pcold1", cold_wave(vc, RATE_100US).points),
            pwl("pcold2", cold_wave(vc, RATE_FAST).points),
            pwl("pnpu", npu_wave(vc).points),
            "Bv vddx 0 V = v(search) + v(search4) + v(l)*v(ptri) + v(d)*v(pdip) + v(b)*v(pgate) "
            "+ v(c1)*v(pcold1) + v(c2)*v(pcold2) + v(n)*v(pnpu)",
            "Vsense vdd vddx 0",
            pwl("vref", [(0.0, 0.0)] + ([(T_REF_S, 0.0)] if T_REF_S else [])
                + [(T_REF_S + T_REF_RISE_S, VREF_V)])]


def body(variant: str, vc: float, *, netlist: str | None = None) -> str:
    """Everything between the models and the control block, at one supply."""
    lines = [f"* por_reset bench, variant '{variant}', VDD {vc:g} V (generated by run.py)",
             *sources(vc),
             "Xdut vdd 0 vref rst_n por_reset",
             "* spec section 1 reset load: 10 pF to VSS and 100 kΩ to VDD (the "
             "pull-up is a behavioural resistor so a transient can remove it)",
             "Cload rst_n 0 10p",
             "Bload vdd rst_n I = v(vdd, rst_n) / v(rl)"]
    lines += dut_netlist(variant, NETLIST.read_text() if netlist is None else netlist)
    return "\n".join(lines) + "\n"


def _f(x: float) -> str:
    return f"{x:.12g}"


def attempt(tran: str, check: str, prepare: list[str]) -> list[str]:
    """One transient analysis, then a retry per rung of RECOVERY while the
    check says it did not reach its stop time. `prepare` drops earlier plots
    and selects the plot the tran line reads its variables from."""
    lines = [tran, check]
    for i, option in enumerate(RECOVERY):
        lines += ["if const.reached eq 0", f"  option {option}", *[f"  {ln}" for ln in prepare],
                  f"  {tran}", f"  {check}", "  if const.reached",
                  f"    let const.rec{i} = const.rec{i} + 1", "  end", "end"]
    return [*prepare, *lines, "option reltol=1e-3 method=trap"]


def transient(step: str, stop: float) -> list[str]:
    """Reject an aborted analysis before measuring a partial window."""
    # An analysis that dies at its first point leaves no `time` vector, and a
    # failed expression does not stop the script. Drop earlier plots and
    # require positive evidence that this transient reached its stop time.
    tran = f"tran {step} {_f(stop)} 0 {step} uic"
    return [*attempt(tran, f"let const.reached = time[length(time)-1] ge {_f(stop - 1e-12)}",
                     FRESH), "if const.reached eq 0", "  quit 1", "end"]


def rising_search(key: str, rate: float, step: str, pause: float = 0., start: float = 0.,
                  base: float = 0., iters: int = BISECT_ITERS) -> list[str]:
    """Bracket release using the applicable ramp and optional 0.4 V pause.

    The rail leaves `base` at `start`, so it reaches the search level at
    `start + (level - base) / rate + pause`.
    """
    # const survives new transient plots. Record each completed endpoint even
    # when the other endpoint fails to bracket or its simulation stops early.
    return dedent(f"""
        setplot const
        alter vrate = {rate:g}
        alter vpause = {_f(pause)}
        let lo = {BISECT_LO_V}
        let hi = {BISECT_HI_V}
        let it = 0
        let bracket = 1
        while it lt 2 or (it lt {2 + iters} and bracket)
          if it eq 0
            let level = lo
          else
            if it eq 1
              let level = hi
            else
              let level = (hi + lo) / 2
            end
          end
          let check = {_f(start)} + (level - {_f(base)}) / {rate:g} + {_f(pause + T_REL_MAX_S)}
          let stop = check + {step}
          alter vh = level
          let reached = 0
          let pin = -1e9
{chr(10).join("          " + ln for ln in attempt(f"tran {step} $&stop 0 {step} uic", "let const.reached = time[length(time)-1] ge const.check", SEARCH))}
          if const.reached
            let since_check = time - const.check
            meas tran held_pin FIND v(rst_n) WHEN since_check=0 RISE=1
            let const.pin = held_pin
          end
          if const.pin lt -1e8
            * No completed hold, or no pin value: this trial moves no bound.
            setplot const
            let bracket = 0
          else
            let released = (const.pin ge (0.5 * const.level))
            if const.it lt 2
              let const.bracket = const.bracket and (released eq const.it)
              if const.it eq 0
                let {key}_lo_pin = const.pin
                print {key}_lo_pin
              else
                let {key}_hi_pin = const.pin
                print {key}_hi_pin
              end
            else
              if released
                let const.hi = const.level
              else
                let const.lo = const.level
              end
            end
          end
          destroy $curplot
          setplot const
          let it = it + 1
        end
        alter vh = 0
        if bracket
          let {key}_lo = lo
          let {key}_hi = hi
          let {key} = (lo + hi) / 2
          print {key}_lo {key}_hi {key}
        end
    """).strip().splitlines()


def trips_script(vc: float, *, floor: FaultFloor = FaultFloor.CURRENT) -> list[str]:
    """Bracket the quasi-static rising trip and sweep down for its paired trip."""
    w = trips_wave(vc)
    a, b = w.marks["sweep"]
    sweep = f"FROM={_f(a)} TO={_f(b)}"
    valid_start = _f(VALID_V / QS_RATE)
    lines = [
        "alter vl = 0", *rising_search("vrise", QS_RATE, "20u"),
        "alter vl = 1", *transient("10u", w.t),
        "let cmp_margin = v(xdut.cmp) - 0.5 * v(vdd)",
        "let pin_margin = v(rst_n) - 0.5 * v(vdd)",
        f"meas tran m_rst_hi FIND v(rst_n) AT={_f(a)}",
        "let last = length(time) - 1", "let prior = last - 1",
        f"let in_range = time[1,last] gt {valid_start}",
        f"let prior_valid = time[0,prior] ge {valid_start}",
    ]
    # A valid round trip is low at 0.4 V, high at the crest and low at
    # the end of the bottom hold, with exactly two half-rail transitions.
    for node in ("cmp", "pin"):
        margin = f"{node}_margin"
        lines += [
            f"meas tran {node}_initial FIND {margin} AT={valid_start}",
            f"let high = ({margin} gt 0) or (({margin} eq 0) and (v(vdd) gt {VALID_V}))",
            # For the interval straddling 0.4 V, count from the state at
            # that boundary. An earlier transition is outside the pin spec.
            f"let before = high[0,prior] * prior_valid + ({node}_initial gt 0) * (1 - prior_valid)",
            "let edges = abs(high[1,last] - before) * in_range",
            f"let m_{node}_edges = nint(mean(edges) * last)",
            f"meas tran {node}_crest FIND {margin} AT={_f(a)}",
            f"let m_{node}_cycle = (m_{node}_edges eq 2) and ({node}_initial le 0) "
            f"and ({node}_crest ge 0) and (high[last] eq 0)",
            f"print m_{node}_edges m_{node}_cycle",
        ]
    return lines + [
        "if m_cmp_cycle and m_pin_cycle",
        f"  meas tran m_vfall FIND v(vdd) WHEN cmp_margin=0 FALL=1 {sweep}",
        *fault_bottom_lines(sweep, floor), "end",
        f"meas tran m_vpin FIND v(vdd) WHEN v(rst_n)=0.2 FALL=1 FROM={_f(a)} TO={_f(w.t)}",
        f"meas tran m_vrise_sweep FIND v(vdd) WHEN cmp_margin=0 RISE=1 FROM={_f(VALID_V/QS_RATE)} TO={_f(a)}",
        *release_measures("ramp", VALID_V/QS_RATE, a),
        "meas tran m_rst_start MAX v(rst_n) FROM=0 TO=80m",
        "let idd = -i(vsense)", f"meas tran m_idd AVG idd FROM={_f(a-1.5e-3)} TO={_f(a-0.5e-3)}",
        f"meas tran m_tail FIND v(xdut.tail) AT={_f(a)}",
        f"meas tran m_vsense FIND v(xdut.vsense) AT={_f(a)}",
    ]


def fault_bottom_lines(sweep: str, floor: FaultFloor) -> list[str]:
    """Recover the low digits of the falling trip before setting the fault level."""
    if floor is FaultFloor.LEGACY:
        return [f"  let const.fault_bottom = m_vfall - {OVERDRIVE_V}"]
    if floor is FaultFloor.FIXED_OFFSET:
        return ["  let vfall_off = v(vdd) - 0.9",
                f"  meas tran m_vfall_off FIND vfall_off WHEN cmp_margin=0 FALL=1 {sweep}",
                f"  let const.fault_bottom = 0.9 + m_vfall_off - {OVERDRIVE_V}"]
    # ngspice 47 returns seven significant digits from meas in the script.
    # Measure the residual from that coarse result at the same crossing:
    # for a trip below 1.32 V it is at most 0.5 µV, resolving sub-picovolt detail.
    return ["  let vfall_residual = v(vdd) - m_vfall",
            f"  meas tran m_vfall_residual FIND vfall_residual WHEN cmp_margin=0 FALL=1 {sweep}",
            f"  let const.fault_bottom = (m_vfall - {OVERDRIVE_V}) + m_vfall_residual"]


def release_measures(tag: str, start: float, stop: float) -> list[str]:
    """Leaving valid low and first/extra high crossings on this recovery only."""
    window = f"FROM={_f(start)} TO={_f(stop)}"
    return [
        f"meas tran m_{tag}_start FIND v(rst_n) AT={_f(start)}",
        f"meas tran m_{tag}_t WHEN v(rst_n)={VALID_LOW_V} RISE=1 {window}",
        f"meas tran m_{tag}_low_again WHEN v(rst_n)={VALID_LOW_V} FALL=1 {window}",
        f"meas tran m_{tag}_high WHEN pin_margin=0 RISE=1 {window}",
        f"meas tran m_{tag}_again WHEN pin_margin=0 FALL=1 {window}",
        f"meas tran m_{tag}_end FIND pin_margin AT={_f(stop - 1e-12)}",
    ]


def dip_windows(vc: float) -> dict[str, tuple[float, float]]:
    """Measurement windows, including both halves of the fourth dip."""
    m = dips_wave(vc).marks
    windows = {f"dip{i}": (m[f"fall{i}"][0] - PAD_S, m[f"rise{i}"][1] + PAD_S + AFTER_REJECT_S)
               for i in range(1, 4)}
    resume, recovered = m["rise4"]
    windows["4c_hold"] = (m["fall4"][0] - PAD_S, resume)
    windows["rel4"] = (resume, recovered + PAD_S)
    return windows


def hold_ticks(window: tuple[float, float] | None = None) -> str:
    """Point the hold tick source at a 0.4 V hold, or park it beyond any stop
    time. A pulse train costs nothing in the transients that do not use it,
    which matters for the many bisection trials."""
    start, stop = window or (1e3, 1e3)
    start, stop = start - PAD_S, stop + PAD_S
    count = max(1, round((stop - start) / (4 * FINE_S)) + 1)
    return (f"alter @vhold[pulse] = [ 0 1 {_f(start)} {_f(FINE_S)} {_f(FINE_S)} "
            f"{_f(FINE_S)} {_f(4 * FINE_S)} {count} ]")


def max_step(key: str, start: float, stop: float) -> list[str]:
    """The largest time step the trace took anywhere in [start, stop]."""
    return ["let last = length(time) - 1", "let prior = last - 1",
            "let t_from = time[0, prior]", "let t_to = time[1, last]",
            f"let steps = (t_to - t_from) * (t_to gt {_f(start)}) * (t_from lt {_f(stop)})",
            f"let {key} = vecmax(steps)", f"print {key}"]


def dips_script(vc: float, with_trips: bool, *, with_return: bool = True,
                floor: FaultFloor = FaultFloor.CURRENT) -> list[str]:
    """The dips transient and its measurements, followed by the 12 V/s
    return's bracket search unless `with_return` is false."""
    w = dips_wave(vc)
    m = w.marks
    lower_limit = str(VALID_V)
    bottom = FAULT_BOTTOM
    if floor is FaultFloor.CURRENT and with_trips:
        # Interpolation can place exact equality a few floating-point bits
        # below 0.4 V. Admit that round-off and clamp the stimulus to the rail.
        lower_limit = f"({VALID_V} - 1e-14)"
        bottom = f"max({VALID_V}, {bottom})"
    elif floor is FaultFloor.LEGACY:
        bottom = "floor(const.fault_bottom * 1e6) / 1e6"
    eligible = f"if const.fault_bottom ge {lower_limit} and const.fault_bottom lt {vc}"
    # With no eligible falling decision, make the third slot a flat rail.
    lines = ["alter vd = 1", "alter vl = 0", f"alter vb = {vc}"]
    if with_trips:
        lines += [eligible, f"  alter vb = {bottom}", "end"]
    lines += [*transient(_f(DIP_MAX_STEP_S), w.t),
              "let pin_margin = v(rst_n) - 0.5 * v(vdd)"]
    for key, (start, stop) in dip_windows(vc).items():
        lines += max_step(f"m_{key}_step", start, stop)
    a, b = m["fall1"][0], m["rise1"][1]
    lines += [f"meas tran m_4a_start FIND pin_margin AT={_f(a)}",
              f"meas tran m_4a_margin MIN pin_margin FROM={_f(a)} TO={_f(b + AFTER_REJECT_S)}",
              f"meas tran m_4a_min MIN v(rst_n) FROM={_f(a)} TO={_f(b + AFTER_REJECT_S)}",
              f"meas tran m_4a_cmp MIN v(xdut.cmp) FROM={_f(a)} TO={_f(b)}",
              f"meas tran m_4a_flt MIN v(xdut.flt) FROM={_f(a)} TO={_f(b + AFTER_REJECT_S)}",
              f"meas tran m_4a_after MIN v(rst_n) FROM={_f(b + AFTER_REJECT_S)} TO={_f(m['fall2'][0] - 1e-6)}"]
    for i, tag in ((2, "4b60"), (3, "4bod"), (4, "4c")):
        a, b = m[f"fall{i}"][0], m[f"rise{i}"][0]
        if i == 3:
            lines.append(eligible)
        lines.append(f"let m_{tag}_t = -1")
        lines += [f"meas tran m_{tag}_start FIND pin_margin AT={_f(a)}",
                  f"meas tran m_{tag}_t WHEN v(rst_n)={VALID_LOW_V} FALL=1 FROM={_f(a)} TO={_f(b)}",
                  f"meas tran m_{tag}_lo MIN v(rst_n) FROM={_f(a)} TO={_f(b)}",
                  f"meas tran m_{tag}_vdd MIN v(vdd) FROM={_f(a)} TO={_f(b)}"]
        # The pin starts released, so any rise through valid low in this
        # window follows an assertion. ngspice finds the crossing on the
        # samples; a printed assertion time is too coarse to mask them with.
        lines.append(f"meas tran m_{tag}_relapse WHEN v(rst_n)={VALID_LOW_V} RISE=1 "
                     f"FROM={_f(a)} TO={_f(b)}")
        if i == 4:
            lines += [eligible,
                      f"  let deadline = {_f(a)} + {_f(EDGE_S/0.8)} * ({vc} - const.fault_bottom) / ({vc} - {VALID_V}) + {_f(DEADLINE_S)}",
                      "  let elapsed = time - deadline",
                      "  meas tran pin_at_deadline FIND v(rst_n) WHEN elapsed=0 RISE=1",
                      "  let hold_pin = (time lt deadline)*pin_at_deadline + (time ge deadline)*v(rst_n)",
                      f"  meas tran m_4c_max MAX hold_pin FROM={_f(a)} TO={_f(b)}",
                      "end"]
        stop = m[f"fall{i+1}"][0] if i < 4 else w.t
        lines += release_measures(f"rel{i}", b, stop)
        if i == 3:
            lines.append("end")
    # The 12 V/s return's crossing gets its own bracket: replay this rail
    # through the 0.4 V hold (the fault bottom above still drives the third
    # dip) and rise at 12 V/s to a search level, in place of the plain ramp
    # search. vd = 0 also parks the fine clock, so the search runs at
    # REL4_SEARCH_STEP_S like the other searches. A deck that does not trace
    # the return leaves this out: the replay would run at the fine step.
    if with_return:
        lines += ["alter vd = 0", "alter vs = 0", "alter vl4 = 1",
                  *rising_search("vrise_rel4", QS_RATE, _f(REL4_SEARCH_STEP_S),
                                 start=m["rise4"][0], base=VALID_V, iters=REL4_BISECT_ITERS),
                  "alter vl4 = 0", "alter vs = 1"]
    return lines


def cold_script(vc: float) -> list[str]:
    lines = ["alter vd = 0", "alter vb = 0"]
    for i, rate, step in ((1, RATE_100US, "0.5u"), (2, RATE_FAST, "50n")):
        w = cold_wave(vc, rate)
        a, b = w.marks["ramp"][1], w.marks["resume"][0]
        lines += [*rising_search(f"vrise_cold{i}", rate, step, PAUSE_S),
                  f"alter vc{i} = 1", hold_ticks((a, b)), *transient(step, w.t), hold_ticks(),
                  f"meas tran m_cold{i}_max MAX v(rst_n) FROM={_f(a)} TO={_f(b)}",
                  *max_step(f"m_cold{i}_hold_step", a, b),
                  "let pin_margin = v(rst_n) - 0.5 * v(vdd)",
                  *release_measures(f"cold{i}", b, w.t),
                  f"meas tran m_cold{i}_pin FIND v(rst_n) AT={_f(w.t - 1e-12)}",
                  f"alter vc{i} = 0"]
    return lines


def npu_script(vc: float) -> list[str]:
    """The rising crossing lies on the supply edge, so the release deadline is
    between T_REL_MAX after the edge starts and T_REL_MAX after it ends."""
    w = npu_wave(vc)
    lines = ["alter vn = 1", "alter vrl = 1e15", *transient("10n", w.t),
             f"meas tran m_npu_low FIND v(rst_n) AT={_f(w.marks['rise'][0])}"]
    for key, edge in (("m_npu", "ramp"), ("m_npu_recovered", "rise")):
        a, b = w.marks[edge]
        lines += [f"meas tran {key} FIND v(rst_n) AT={_f(a + T_REL_MAX_S)}",
                  f"meas tran {key}_late FIND v(rst_n) AT={_f(b + T_REL_MAX_S)}"]
    return lines


def lib_lines(corner: str) -> list[str]:
    """The deck-scope `.lib` lines of a corner, in FAMILY_LIBS order."""
    sections = dict(zip(FAMILIES, resolve_corners([corner])[0].sections))
    return [f".lib {PDK_NGSPICE}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()]


def osdi_lines() -> list[str]:
    """The `pre_osdi` lines. They go inside the control block: on ngspice 47 a
    top-level `pre_osdi` card fails and inside `.control` they must precede
    the first analysis (sim/harness/README.md, SG13G2 layer)."""
    return [f"pre_osdi {PDK_NGSPICE}/osdi/{n}.osdi" for n in OSDI]


def control(variant: str, vc: float, *, floor: FaultFloor = FaultFloor.CURRENT) -> list[str]:
    lines = ["set num_threads=1", "set numdgt=12", "set measureprec=12", "let fault_bottom = -1"]
    lines += [f"let const.rec{i} = 0" for i in range(len(RECOVERY))]
    lines += osdi_lines()
    benches = VARIANTS[variant]
    if "trips" in benches:
        lines += trips_script(vc, floor=floor)
    if "dips" in benches:
        lines += dips_script(vc, "trips" in benches, floor=floor)
    if "cold" in benches:
        lines += cold_script(vc)
    if "npu" in benches:
        lines += npu_script(vc)
    return lines


def deck(u: Unit, *, netlist: str | None = None, floor: FaultFloor = FaultFloor.CURRENT) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host.
    Historical floor variants reproduce the originally recorded deck."""
    lines = [f"* por_reset {u.uid}"]
    lines += lib_lines(u.corner)
    lines.append(f".temp {u.temp}")
    lines.append(body(u.variant, u.vdd, netlist=netlist).rstrip("\n"))
    # Retain only the vectors used by measurements and diagnostics.
    lines.append(".save v(vdd) v(rst_n) v(xdut.cmp) v(xdut.flt) "
                 "v(xdut.tail) v(xdut.vsense) i(vsense)")
    if "dips" in VARIANTS[u.variant]:
        lines += dip_clock(u.vdd)
        lines += [f"Vhold hold 0 PULSE(0 1 1000 {_f(FINE_S)} {_f(FINE_S)} {_f(FINE_S)} "
                  f"{_f(4 * FINE_S)} 1)", "Rhold hold 0 1k"]
    lines += [".control", *control(u.variant, u.vdd, floor=floor)]
    lines += [f"let recoveries_{i} = const.rec{i}" for i in range(len(RECOVERY))]
    lines += [f"print {' '.join(f'recoveries_{i}' for i in range(len(RECOVERY)))}"]
    # klt reports can omit the stdout digest. Bind the final output marker to
    # all simulation inputs, including the exported DUT and the control script.
    fingerprint = hashlib.sha256("\n".join(lines).encode()).hexdigest()
    lines += [f"echo reset_path_complete {fingerprint}", ".endc", ".end", ""]
    return "\n".join(lines)


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/ (at VDD = 1.2 V)."""
    return {f"{v}.spice": body(v, 1.2) for v in VARIANTS}


def slice_dirs(directory: Path) -> list[Path]:
    """Numbered slices in submission order, including reserved directories."""
    parts = (p for p in directory.glob("[0-9]*") if re.fullmatch(r"[0-9]{2,}", p.name) and p.is_dir())
    return sorted(parts, key=lambda p: int(p.name))


def job_dirs(out: Path, group: str) -> list[Path]:
    """A group's job directories, in submission order: the group directory
    itself when a job ran there, then each numbered slice below it."""
    directory = out / group
    whole = [directory] if any((directory / n).is_file() for n in JOB_FILES) else []
    parts = [p for p in slice_dirs(directory) if (p / "request.json").is_file()]
    return whole + parts


def write_campaign(directory: Path, members: list[Unit]) -> Path:
    (directory / "decks").mkdir(parents=True, exist_ok=True)
    entries = []
    for u in members:
        (directory / "decks" / f"{u.uid}.spice").write_text(deck(u))
        entries.append({"id": u.uid, "deck": f"decks/{u.uid}.spice", "timeout_s": UNIT_TIMEOUT_S})
    request = directory / "request.json"
    payload = {"models": {"pdk": "ihp-sg13g2"}, "decks": entries, "options": {"max_workers": WORKERS}}
    request.write_text(json.dumps(payload, indent=1) + "\n")
    return request


def batch_unit_limit() -> int:
    """How many decks can use their full timeout on the requested worker pool."""
    raw = os.environ.get("KLT_BATCH_MAX_JOB_SECONDS", "").strip() or FLEET_JOB_CEILING_S
    try:
        ceiling = float(raw)
        if not math.isfinite(ceiling) or ceiling <= 0:
            raise ValueError
    except ValueError:
        raise SystemExit("KLT_BATCH_MAX_JOB_SECONDS must be a positive, finite number of seconds") from None
    ceiling = min(ceiling, FLEET_JOB_CEILING_S)
    waves = math.floor((ceiling - JOB_OVERHEAD_S) / UNIT_TIMEOUT_S)
    if waves < 1:
        raise SystemExit(f"A {UNIT_TIMEOUT_S} s deck plus {JOB_OVERHEAD_S} s startup "
                         f"exceeds the {ceiling:g} s batch job ceiling")
    return waves * WORKERS


def slices(members: list[Unit], size: int) -> list[list[Unit]]:
    """Balanced contiguous parts of at most `size` units."""
    count = (len(members) + size - 1) // size
    return [members[i * len(members) // count:(i + 1) * len(members) // count] for i in range(count)]


def submit(out: Path, pattern: str, backend: str = "batch", units_per_job: int | None = None,
           in_flight: int | None = None) -> int:
    """Split batch groups to fit the fleet ceiling on the requested worker pool.

    `units_per_job` can further limit slice size. Small groups keep their
    whole-group directory unless slicing is explicitly requested. Batch jobs
    run concurrently, up to `in_flight` at a time when set.
    """
    if any(n is not None and n < 1 for n in (units_per_job, in_flight)):
        print("--units-per-job and --in-flight must be positive integers", file=sys.stderr)
        return 2
    size = units_per_job
    if backend == "batch":
        limit = batch_unit_limit()
        size = limit if size is None else min(size, limit)
    wait = os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")
    groups: dict[str, list[Unit]] = {}
    for u in units():
        if re.search(pattern, u.uid):
            groups.setdefault(u.variant, []).append(u)
    if not groups:
        print(f"No reset-path units match {pattern!r}", file=sys.stderr)
        return 2
    jobs = []
    fresh_groups = []
    for group, members in groups.items():
        directory = out / group
        if size is None or (units_per_job is None and len(members) <= size):
            jobs.append((directory, group, members))
            continue
        if units_per_job is None:
            # Automatic slicing retains the default submit's fresh-group guarantee.
            fresh_groups.append(directory)
            start = 0
        else:
            # Explicit slices append beside prior attempts and their diagnostics.
            existing = slice_dirs(directory)
            start = int(existing[-1].name) + 1 if existing else 0
        for i, part in enumerate(slices(members, size), start):
            jobs.append((directory / f"{i:02d}", f"{group}/{i:02d}", part))
    # Reports and unit directories belong to one invocation. Refuse reuse even
    # when an earlier attempt crashed before writing a report.
    reserved = []
    try:
        for directory in fresh_groups + [directory for directory, _, _ in jobs]:
            directory.mkdir(parents=True, exist_ok=False)
            reserved.append(directory)
    except OSError as exc:
        for directory in reversed(reserved):
            try:
                directory.rmdir()
            except OSError as cleanup:
                if cleanup.errno != errno.ENOTEMPTY:  # a concurrent submit added a slice
                    raise
        if isinstance(exc, FileExistsError):
            raise SystemExit(f"{exc.filename} already exists: use a fresh output directory") from exc
        raise

    def launch(directory: Path, label: str, members: list[Unit]):
        request = write_campaign(directory, members)
        extra = (["--wait-for-capacity", wait] if backend == "batch"
                 else ["--max-workers", "2"])
        cmd = ["klt", "sim", str(request), "--backend",
               "batch" if backend == "batch" else "local-parallel", *extra,
               "-o", str(directory / "artifacts"),
               "--report-out", str(directory / "report.json"), "--format", "json"]
        # klt prints its progress and a refused launch to stderr: keep both.
        with open(directory / "stdout.json", "w") as out_fh, \
                open(directory / "stderr.log", "w") as err_fh:
            job = subprocess.Popen(cmd, stdout=out_fh, stderr=err_fh)
        print(f"{label}: klt sim started ({len(members)} units)", flush=True)
        return job

    status = 0
    if backend != "batch" or in_flight is None:
        # Every batch job in flight at once; local ones one at a time.
        running = []
        for directory, label, members in jobs:
            job = launch(directory, label, members)
            if backend == "batch":
                running.append((label, job))
            else:
                code = job.wait()
                print(f"{label}: klt exit {code}", flush=True)
                status = status or code
        for label, job in running:
            code = job.wait()
            print(f"{label}: klt exit {code}", flush=True)
            status = status or code
        return status
    pending = list(jobs)
    running = []
    while pending or running:
        while pending and len(running) < in_flight:
            directory, label, members = pending.pop(0)
            running.append((label, launch(directory, label, members)))
        while running:
            time.sleep(POLL_S)
            for item in running[:]:
                code = item[1].poll()
                if code is not None:
                    running.remove(item)
                    print(f"{item[0]}: klt exit {code}", flush=True)
                    status = status or code
            if running and pending and len(running) < in_flight:
                break
    return status


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["submit"]:
        parser = argparse.ArgumentParser(prog="run.py submit", allow_abbrev=False)
        parser.add_argument("out", type=Path, metavar="OUT")
        parser.add_argument("pattern", nargs="?", default="", metavar="REGEX")
        parser.add_argument("--units-per-job", type=int, metavar="N",
                            help="maximum units per slice, subject to the fleet job ceiling")
        parser.add_argument("--in-flight", type=int, metavar="K",
                            help="maximum simultaneous batch jobs")
        args = parser.parse_args(argv[1:])
        return submit(args.out.resolve(), args.pattern, units_per_job=args.units_per_job,
                      in_flight=args.in_flight)
    if argv[:1] == ["local"] and len(argv) == 3:
        return submit(Path(argv[1]).resolve(), argv[2], "local")
    if argv[:1] == ["record"] and (len(argv) == 3 or
                                  (len(argv) == 5 and argv[3] == "--subset-reason")):
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2], argv[4] if len(argv) == 5 else None)
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
