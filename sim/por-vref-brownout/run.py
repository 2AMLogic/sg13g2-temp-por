#!/usr/bin/env python3
"""Brown-out, restart and mismatch benches for design/por_vref (issue #86), via `klt sim`.

    python3 sim/por-vref-brownout/run.py local OUT UNIT          # one-unit probe, here
    python3 sim/por-vref-brownout/run.py submit OUT [REGEX]      # batch jobs, sharded
    python3 sim/por-vref-brownout/run.py retry OUT [REGEX]       # aborted units, next solver setting
    python3 sim/por-vref-brownout/run.py record OUT ID [--part waves|mm|mm-point]  # append records/ID*

Three kinds of unit, each one ngspice deck that prints scalars only:

- ``wave``: one spec section 3 supply waveform (``sim/harness/supply.py``) at
  1.20 V on the reference alone, or one of the added 0 V dips, 0.40 V holds and
  partly discharged restarts, for the ``full`` circuit and the ``nostartup``
  copy, at ``tt`` / ``ss`` / ``ff`` and -40 / 27 / 125 C.
- ``dc``: the full circuit's DC sweep from 1.32 V down, the settled reference
  each wrong-state verdict is measured against.
- ``mm``: a mismatch draw. The deck carries ``.options seed=<k>`` after the
  title line (line 1 is the title, so a seed there is silently ignored) and
  the PDK ``*_mismatch`` sections. ``full`` samples ``k`` = 1..N at
  ``tt_mm`` / ``ss_mm`` / ``ff_mm``; ``mm_off`` is the same deck with
  ``mm_ok=0`` on every instance (the mismatch-off control); ``plain`` is the
  same deck under the plain sections.

The fine time step of section 3 is kept through each fast edge and bottom
hold and for the first ``FINE_RETURN_S`` of a slow return; a bottom hold
longer than ``LONG_HOLD_S`` keeps it only for its first ``BOTTOM_FINE_S`` and
again around the return, because nothing fast happens in the middle. Beyond
the windows the deck's ordinary step applies. The reference has no comparator
edge to resolve on a 12 V/s return, and the step the run took in each region
is printed.
Standard library only; waveforms and PVT sections come from sim/harness.
"""

from __future__ import annotations

import argparse
import io
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SIM = ROOT / "sim"
sys.path.insert(0, str(SIM))
from harness import supply  # noqa: E402
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

NETLIST = ROOT / "design" / "por_vref.spice"
VC = 1.2                        # the one corner supply these benches run at
VFALL = 0.90                    # the reset path's typical falling trip (design/por_reset-sizing.md)
CORNERS = ("tt", "ss", "ff")
TEMPS = (-40, 27, 125)
MM_CORNERS = tuple(f"{c}_mm" for c in CORNERS)
MM_SAMPLES = 200                # draws per (corner, temperature) for the full circuit
MM_CONTROL_SAMPLES = 10         # draws per point for the mismatch-off control
SEED_BASE = 0                   # deck seed = SEED_BASE + k; the same die k at every point

# Written-down criteria of the record.
ACTIVE_IC_A = 0.2e-6            # Q1 collector current that counts as "active"
VBE_FLOOR = 0.65                # npn13G2 forward-active VBE range starts here (design/por_vref-sizing.md)
BAND = 0.02                     # settling band and wrong-state tolerance, fraction of the reference
DC_TOP, DC_BOTTOM, DC_STEP = 1.32, 0.60, 0.005
FINE_RETURN_S = 200e-6          # fine step kept this far into a slow return
PREDIP_S = 1e-6                 # sample of the released state before the fall
SLOW_STEP = 5e-6                # ordinary step on a deck with a 12 V/s segment
ORDINARY_STEP = 1e-6            # ordinary step everywhere else
HOLD_FINE_S = 50e-6             # a fast ramp keeps its step this far into the hold
MM_HOLD_FINE_S = 30e-6          # the mismatch fast ramp keeps 50 ns this far
BOTTOM_FINE_S = 100e-6          # a long bottom hold keeps its step this far in
LONG_HOLD_S = 1e-3              # a longer bottom hold runs at the ordinary step between the windows

#: Instances that make up the startup circuit (removed in the negative control).
STARTUP = ("XQ3", "XMSP1", "XMSP2", "XMSPD1", "XMSPD2", "XMSPD3", "XMSPD4",
           "XMSPD5", "XMSPD6", "XMSIP", "XMSIN", "XMSUSW")
NODES = ("na", "ne", "vg", "nb", "nl", "tail", "nbias")
#: Reported nodes that are ports of the reference (besides vref).
PORT_NODES = ("nbias",)
STARTUP_NODES = ("su_c", "su_s", "su_m1", "su_m2", "su_m3", "su_m4", "su_m5", "su_on")

#: attempt -> (.options line or None, largest step factor, Q3 simulated without self-heating).
#: Rungs 0 to 3 keep the schematic Q3 model; rung 4 is a Q3 model variant and
#: is reported apart from the grid. Rung 3 (a twentieth of the deck's step) is the
#: start-up bench's setting for the units that abort where a slow ramp starts
#: the reference (`por-vref-startup/run.py` SOLVERS[3]). Rungs 5 and 6 are
#: schematic rungs for the draws that still abort on Q3's self-heating limiter
#: at every smaller step: a seventh of the truncation-error tolerance with 100
#: Newton iterations per step at the default tolerances, and the convergence
#: tolerances tightened 10- to 1000-fold. Both finished the probed seeds with the
#: same end voltage to 1e-7 V. Numbered after the model variant so that the
#: attempts the archived records name keep their meaning.
SOLVERS = (("cshunt=1e-14", 1.0, False), ("cshunt=1e-14 maxord=1", 1.0, False),
           ("cshunt=1e-14 maxord=1", 0.2, False), ("cshunt=1e-14 maxord=1", 0.05, False),
           ("cshunt=1e-14 maxord=1", 0.2, True),
           ("cshunt=1e-14 maxord=1 trtol=1 itl4=100", 1.0, False),
           ("cshunt=1e-14 maxord=1 chgtol=1e-16 reltol=1e-5 abstol=1e-15", 1.0, False))
#: The rung that simulates Q3 without self-heating, a model variant.
MODEL_VARIANT = next(i for i, rung in enumerate(SOLVERS) if rung[2])

FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "hbt": "cornerHBT.lib",
               "res": "cornerRES.lib", "cap": "cornerCAP.lib"}
Q1 = "@q.xdut.xq1.qnpn13g2[ic]"
Q2 = "@q.xdut.xq2.qnpn13g2[ic]"

#: mismatch ramps: name -> (ramp time s, stop time s, ordinary step s, fine window or None)
MM_RAMPS = {"slow100ms": (0.1, 0.2, 20e-6, None),
            "fast10us": (10e-6, 300e-6, 0.5e-6, (0.0, MM_HOLD_FINE_S, 50e-9))}

WORKERS = 8                     # ngspice processes per fleet instance
#: One simulator thread per deck worker. In the request, not in the deck, so
#: deck hashes do not depend on it.
NGSPICE_INIT = ["set num_threads=1"]
FLEET_JOB_CEILING_S = 3600
JOB_OVERHEAD_S = 120
#: group -> (units per batch job, per-unit timeout s). The fleet's whole-job
#: ceiling bounds a request: floor((3600 - 120) / timeout) * workers units.
JOB_SIZES = {"full": (40, 600), "nostartup": (40, 600), "dc": (9, 300), "mm-ctl": (60, 120)}
MM_JOB = (200, 120)
JOB_FILES = ("request.json", "report.json", "stdout.json", "stderr.log")
NOT_LAUNCHED = ("batch_no_capacity", "batch_concurrency_cap", "batch_capacity_invalid")


def us(seconds: float) -> str:
    """A hold length as a waveform-id suffix: ``3us``, ``1ms``."""
    return f"{seconds * 1e3:g}ms" if seconds >= 1e-3 else f"{seconds * 1e6:g}us"


class Wave:
    """One supply waveform with the fine-step windows and ordinary step this bench uses."""

    def __init__(self, stim: supply.Stimulus, fine: tuple[tuple[float, float, float], ...] | None,
                 tmax: float, t_recover: float | None):
        self.stim, self.fine, self.tmax, self.t_recover = stim, fine, tmax, t_recover

    def __getattr__(self, name):
        return getattr(self.stim, name)


def _dip(wid: str, kind: str, bottom: float, hold: float, *, fall_edge: float = supply.EDGE_S,
         return_edge: float | None = None, return_rate: float | None = None,
         scored: bool = True) -> supply.Stimulus:
    """`supply.dip` for any bottom from 0 V up, with a continuous hold (no
    duplicate point when the hold is 0 s)."""
    if not 0 <= bottom < VC:
        raise ValueError(f"{wid}: dip bottom {bottom} V is not below the {VC} V supply")
    if (return_edge is None) == (return_rate is None):
        raise ValueError(f"{wid}: give exactly one of return_edge and return_rate")
    tr = supply._Trace()
    tr.to(VC, rate=supply.ramp_rate(supply.STARTUP), name="ramp")
    tr.hold(supply.HOLD_S)
    fall = tr.to(bottom, edge=fall_edge, name="fall")
    if hold:
        tr.hold(hold)
    else:
        tr.points.append((tr.t, tr.points[-1][1]))
    back = tr.to(VC, rate=return_rate, edge=return_edge, name="return")
    tr.hold(supply.HOLD_S)
    return supply.Stimulus(wid, kind, VC, tuple(tr.points), tuple(tr.segments), 1e-6, scored,
                           bottom, hold, (fall.t0 - supply.WINDOW_PAD_S, back.t1 + supply.WINDOW_PAD_S,
                                          fall_edge / 10))


def added_waveforms() -> list[supply.Stimulus]:
    """The waveforms the section 3 catalogue lacks: 0 V dips of several lengths
    and returns, and 0.40 V holds other than the 100 us of `4c-step`."""
    out = [_dip(f"z-{us(h)}-100ns", "restart", 0.0, h, return_edge=supply.EDGE_S)
           for h in (1e-6, 3e-6, 100e-6)]
    out += [_dip(f"z-{us(h)}-0p12Vpus", "restart", 0.0, h, return_rate=supply.RATE_FAST)
            for h in (1e-6, 100e-6)]
    out += [_dip("z-10ms-12Vps", "restart", 0.0, 10e-3, return_rate=supply.RATE_SLOW)]
    out += [_dip(f"vl-{us(h)}-0p12Vpus", "valid-low", supply.VALID_V, h, return_rate=supply.RATE_FAST)
            for h in (3e-6, 1e-3)]
    return out


def catalogue() -> list[Wave]:
    """Every waveform of this bench at VC, in a stable order.

    Each carries its fine-step windows ``(start, end, step)`` or ``None`` and
    the ordinary step ``tmax``: a dip keeps its section 3 fine step from 100 ns
    before the fall through the bottom hold and the first ``FINE_RETURN_S`` of
    the return, unless the hold is longer than ``LONG_HOLD_S``; then the step
    is kept only for the first ``BOTTOM_FINE_S`` of the hold and again around
    the return, and the middle of the hold runs at ``tmax``. A ramp faster
    than 1 ms keeps its section 3 step over the ramp and the first
    ``HOLD_FINE_S`` of the hold; a 12 V/s segment sets ``tmax`` to
    ``SLOW_STEP`` and everything else to 1 us.
    """
    out = []
    for s in supply.catalogue(VC, VFALL) + added_waveforms():
        segs = {seg.name: seg for seg in s.segments}
        slow = any(seg.rate <= supply.RATE_SLOW * 1.5 for seg in s.segments)
        tmax = SLOW_STEP if slow else ORDINARY_STEP
        fine, t_rec = None, None
        if s.window:
            fall, back = segs["fall"], segs["return"]
            pad, step = supply.WINDOW_PAD_S, s.window[2]
            start = fall.t0 - pad
            end = min(s.window[1], back.t0 + FINE_RETURN_S + pad)
            if s.bottom_hold > LONG_HOLD_S:
                fine = ((start, fall.t1 + BOTTOM_FINE_S, step), (back.t0 - pad, end, step))
            else:
                fine = ((start, end, step),)
            t_rec = back.t1
        elif s.kind != "sweep":  # the quasi-static sweep never returns: no recovery to time
            end = segs["resume"].t1 if "resume" in segs else segs["ramp"].t1
            t_rec = end
            if s.max_step < ORDINARY_STEP and not slow:
                fine = ((0.0, end + HOLD_FINE_S, s.max_step),)
        out.append(Wave(s, fine, tmax, t_rec))
    return out


WAVES = {w.wid: w for w in catalogue()}
#: Waveforms the nostartup copy runs on: every dip and restart, not the plain ramps.
CONTROL_WAVES = tuple(wid for wid, w in WAVES.items() if w.kind not in ("ramp", "sweep"))
VARIANTS_WAVE = ("full", "nostartup")


def dut_netlist(variant: str, text: str, cold_q3: bool = False, *, dc_first: bool = False) -> str:
    """The DUT netlist of one variant, derived from the exported netlist."""
    lines = [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]
    if cold_q3:
        lines = [f"{ln} selft=0" if ln.split()[:1] == ["XQ3"] else ln for ln in lines]
    if variant == "nostartup":
        names = [ln.split()[0] for ln in lines if ln.strip()]
        missing = [n for n in STARTUP if n not in names]
        if missing:
            raise SystemExit(f"startup instance(s) not in netlist: {missing}")
        startup = [ln for ln in lines if ln.strip() and ln.split()[0] in STARTUP]
        lines = [ln for ln in lines if ln not in startup]
        if dc_first:
            # Enable the startup devices for the band calibration only. reset
            # re-evaluates the conditional before the negative-control transient.
            end = next(i for i, ln in enumerate(lines) if ln.lower().startswith(".ends"))
            lines[end:end] = [".if (dc_calibration)", *startup, ".endif"]
    elif variant == "mm_off":
        lines = [f"{ln} mm_ok=0" if ln.startswith("X") else ln for ln in lines]
    elif variant not in ("full", "plain"):
        raise ValueError(variant)
    return "\n".join(lines) + "\n"


class Unit(NamedTuple):
    uid: str
    group: str     # batch job family it belongs to
    variant: str   # full | nostartup | mm_off | plain
    kind: str      # wave | dc | mm
    name: str      # waveform id, "dc" or ramp name
    corner: str
    temp: int
    seed: int | None


def units() -> list[Unit]:
    out = []
    for corner in CORNERS:
        for temp in TEMPS:
            tail = f"{corner}_{str(temp).replace('-', 'm')}"
            out.append(Unit(f"full_dc_{tail}", "dc", "full", "dc", "dc", corner, temp, None))
            for wid in WAVES:
                out.append(Unit(f"full_{wid}_{tail}", "full", "full", "wave", wid, corner, temp, None))
            for wid in CONTROL_WAVES:
                out.append(Unit(f"nostartup_{wid}_{tail}", "nostartup", "nostartup", "wave", wid,
                                corner, temp, None))
            for ramp in MM_RAMPS:
                for k in range(1, MM_SAMPLES + 1):
                    out.append(Unit(f"full_{ramp}_{corner}_mm_{str(temp).replace('-', 'm')}_s{k:03d}",
                                    f"mm-{corner}", "full", "mm", ramp, f"{corner}_mm", temp,
                                    SEED_BASE + k))
                for k in range(1, MM_CONTROL_SAMPLES + 1):
                    out.append(Unit(f"mm_off_{ramp}_{corner}_mm_{str(temp).replace('-', 'm')}_s{k:03d}",
                                    "mm-ctl", "mm_off", "mm", ramp, f"{corner}_mm", temp, SEED_BASE + k))
                out.append(Unit(f"plain_{ramp}_{tail}", "mm-ctl", "plain", "mm", ramp, corner, temp, None))
    return out


def netlist_text(raw: bytes) -> str:
    """The exported netlist's ``raw`` bytes as the decks carry them, decoded and
    newline-normalized exactly as ``NETLIST.read_text()`` returns the file."""
    return io.TextIOWrapper(io.BytesIO(raw), encoding=io.text_encoding(None)).read()


def _f(x: float) -> str:
    return f"{x:.12g}"


def pwl(name: str, points, node: str | None = None) -> str:
    """A voltage source ``V<name>`` on node ``node`` (default ``name``) as a PWL."""
    body = " ".join(f"{t:.12g} {v:.9g}" for t, v in points)
    return f"V{name} {node or name} 0 PWL({body})"


def nodes(variant: str) -> tuple[str, ...]:
    return NODES + (STARTUP_NODES if variant in ("full", "mm_off", "plain") else ())


def vector(node: str) -> str:
    """The voltage of a DUT node. A port is the top-level net it connects to:
    ngspice has no ``xdut.<port>`` vector."""
    return f"v({node})" if node in PORT_NODES else f"v(xdut.{node})"


def end_values(variant: str, at: float) -> list[str]:
    return [f"meas tran v_{n}_end FIND {vector(n)} AT={_f(at)}" for n in nodes(variant)]


def guard(stop: float) -> list[str]:
    """Reject an aborted analysis before measuring a partial window: an
    analysis that dies at its first point leaves no `time` vector."""
    return [f"let reached = time[length(time)-1] ge {_f(stop - 1e-12)}", "print reached",
            "if reached eq 0", "  quit 1", "end"]


def tail(variant: str, at: float) -> list[str]:
    """The reference, junction and supply values and every DUT node at ``at``."""
    return [f"meas tran vref_end FIND v(vref) AT={_f(at)}",
            f"meas tran ic1_end FIND {Q1} AT={_f(at)}",
            f"meas tran ic2_end FIND {Q2} AT={_f(at)}",
            f"meas tran idd_end FIND i(vdd) AT={_f(at)}",
            *end_values(variant, at)]


def steps(windows) -> list[str]:
    """The largest time step that starts inside and outside the fine windows
    (``diff`` and ``sum`` do not exist in this ngspice's control language)."""
    lines = ["let dt = time[1, length(time) - 1] - time[0, length(time) - 2]",
             "let tm = time[0, length(time) - 2]"]
    if windows:
        masks = [f"(tm ge {_f(a)}) * (tm le {_f(b)})" for a, b, _ in windows]
        inside = masks[0] if len(masks) == 1 else f"(({' + '.join(masks)}) gt 0)"
        lines += [f"let dtw = dt * {inside}", f"let dto = dt * (1 - {inside})",
                  "let step_window = vecmax(dtw)", "let step_out = vecmax(dto)"]
    else:
        lines += ["let step_window = 0", "let step_out = vecmax(dt)"]
    return lines


#: names `steps` prints
STEP_NAMES = ("step_window", "step_out")
#: names the settling block of `wave_control` prints
SETTLE_NAMES = ("vmax_rec", "vmin_rec", "vref_dc", "t_last_out_dc",
                "tpeak", "vmin_after", "t_last_out")


def wave_control(u: Unit, attempt: int, *, legacy: bool = False) -> list[str]:
    """The measurements of one waveform unit: the tran line, the abort guard,
    the meas commands, the vector reductions and one print of their names."""
    w = WAVES[u.name]
    step = w.tmax * SOLVERS[attempt][1]
    stop = w.tstop
    segs = {s.name: s for s in w.segments}
    meas = tail(u.variant, stop * 0.99999)
    if u.variant == "full":
        meas.append(f"meas tran t_active WHEN {Q1}={ACTIVE_IC_A:g} RISE=1")
    lets = []
    if "fall" in segs:
        fall, back = segs["fall"], segs["return"]
        pre = fall.t0 - PREDIP_S
        meas += [f"meas tran vref_predip FIND v(vref) AT={_f(pre)}",
                 f"meas tran ic1_predip FIND {Q1} AT={_f(pre)}",
                 f"meas tran idd_predip FIND i(vdd) AT={_f(pre)}",
                 f"meas tran vref_bottom FIND v(vref) AT={_f(back.t0)}",
                 f"meas tran vdd_bottom FIND v(vdd) AT={_f(back.t0)}",
                 f"meas tran ic1_bottom FIND {Q1} AT={_f(back.t0)}",
                 f"meas tran idd_bottom FIND i(vdd) AT={_f(back.t0)}",
                 *[f"meas tran v_{n}_bottom FIND {vector(n)} AT={_f(back.t0)}"
                   for n in nodes(u.variant)]]
    if u.name == "qs-sweep":
        hold_end = segs["return"].t0
        meas.append(f"meas tran vref_hold FIND v(vref) AT={_f(hold_end)}")
        lets += [f"let vdd_dropout = vecmax(v(vdd) * (abs(v(vref) / vref_hold - 1) gt {BAND}) "
                 f"* (time ge {_f(hold_end)}))"]
    if w.t_recover is not None:
        lets.append(f"let rec = (time ge {_f(w.t_recover)})")
        if legacy:  # Reproduce earlier deck hashes when recording mixed campaigns.
            lets += ["let vrec = v(vref) * rec",
                     "let vmax_rec = vecmax(vrec)",
                     "let vmin_rec = vecmin(v(vref) + 100 * (1 - rec))",
                     "let tpeak = vecmax(time * (vrec ge (vmax_rec - 1e-9)) * rec)",
                     "let vmin_after = vecmin(v(vref) + 100 * (time lt tpeak))",
                     f"let t_last_out = vecmax(time * (abs(v(vref) / vref_end - 1) gt {BAND}) * rec)"]
        else:
            meas += [f"meas tran vmax_rec MAX v(vref) from={_f(w.t_recover)} to={_f(stop)}",
                     f"meas tran vmin_rec MIN v(vref) from={_f(w.t_recover)} to={_f(stop)}"]
            lets += ["let vref_dc = dc1.vref_120",
                     f"let outside_dc = (v(vref) lt vref_dc * {1 - BAND}) or (v(vref) gt vref_dc * {1 + BAND})",
                     "let t_last_out_dc = vecmax(time * outside_dc * rec)"]
    lines = []
    if w.t_recover is not None and not legacy:
        lines += ["save v(vref)", DC_SWEEP, "let vref_120 = 0", DC_REFERENCE,
                  "if vref_120 le 0", "  echo Missing positive full-circuit DC reference", "  quit 1", "end"]
        if u.variant == "nostartup":
            lines.append("alterparam dc_calibration=0")
        lines.append("reset")
    lines += [save_line(u.variant), f"tran {_f(step)} {_f(stop)} 0 {_f(step)} uic", *guard(stop), *meas, *lets,
              *steps(w.fine)]
    # Only scalars: a printed vector would write a line per time point.
    scalars = SETTLE_NAMES + STEP_NAMES + ("vdd_dropout",)
    names = [ln.split()[1] for ln in lets if ln.split()[1] in scalars]
    lines.append("print " + " ".join(names + list(STEP_NAMES)))
    return lines


DC_SWEEP = f"dc Vdd {DC_TOP} {DC_BOTTOM} -{DC_STEP}"
DC_REFERENCE = f"meas dc vref_120 FIND v(vref) AT={VC}"


def dc_control(u: Unit) -> list[str]:
    nom = round((DC_TOP - VC) / DC_STEP)
    return [DC_SWEEP, DC_REFERENCE,
            f"meas dc ic1_120 FIND {Q1} AT={VC}",
            f"meas dc idd_120 FIND i(vdd) AT={VC}",
            *[f"meas dc v_{n}_end FIND {vector(n)} AT={VC}" for n in nodes("full")],
            f"let vdd_out_max = vecmax(v(vdd) * (abs(v(vref) / v(vref)[{nom}] - 1) gt {BAND}))",
            "print vref_120 ic1_120 idd_120 vdd_out_max "
            + " ".join(f"v_{n}_end" for n in nodes("full"))]


def save_line(variant: str) -> str:
    """The vectors a deck keeps: the supply, the DUT nodes it measures, the junction currents."""
    vectors = ["v(vdd)", "v(vref)", *[vector(n) for n in nodes(variant)],
               "i(vdd)", Q1, Q2]
    return "save " + " ".join(vectors)


def mm_control(u: Unit, attempt: int) -> list[str]:
    ramp, stop, step, fine = MM_RAMPS[u.name]
    step *= SOLVERS[attempt][1]
    meas = tail("full", stop * 0.99999) + [
        f"meas tran vref_peak MAX v(vref) from=0 to={_f(stop)}",
        f"meas tran vref_ramp FIND v(vref) AT={_f(ramp)}",
        f"meas tran t_active WHEN {Q1}={ACTIVE_IC_A:g} RISE=1"]
    return [f"tran {_f(step)} {_f(stop)} 0 {_f(step)} uic", *guard(stop), *meas]


def deck(u: Unit, attempt: int = 0, netlist: str | None = None, *, legacy: bool = False) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host."""
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    options, _, cold_q3 = SOLVERS[attempt]
    corner = resolve_corners([u.corner])[0]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f"* por_vref {u.kind} {u.uid} attempt {attempt}"]
    if u.seed is not None:
        lines.append(f".options seed={u.seed}")
    lines += [f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()]
    lines.append(f".temp {u.temp}")
    # `nbias` (issue #85) is the reference's bias output; these benches leave it open.
    if u.kind == "wave":
        w = WAVES[u.name]
        dc_first = u.variant == "nostartup" and w.t_recover is not None and not legacy
        if dc_first:
            lines.append(".param dc_calibration=1")
        lines.append(pwl("dd", w.points, "vdd"))  # Vdd on vdd: its current is i(vdd)
        lines.append("Xdut vdd 0 vref nbias por_vref")
        lines.append(dut_netlist(u.variant, NETLIST.read_text() if netlist is None else netlist,
                                 cold_q3, dc_first=dc_first).rstrip("\n"))
        if w.fine:
            lines += supply.tick_source(w.fine[0])
            if len(w.fine) > 1:
                lines += supply.tick_source(w.fine[1], "tick2")
        control = wave_control(u, attempt, legacy=legacy)
    elif u.kind == "dc":
        lines.append(f"Vdd vdd 0 {DC_TOP}")
        lines.append("Xdut vdd 0 vref nbias por_vref")
        lines.append(dut_netlist("full", NETLIST.read_text() if netlist is None else netlist).rstrip("\n"))
        control = dc_control(u)
    else:
        ramp = MM_RAMPS[u.name][0]
        lines.append(pwl("dd", [(0.0, 0.0), (ramp, VC)], "vdd"))
        lines.append("Xdut vdd 0 vref nbias por_vref")
        lines.append(dut_netlist(u.variant, NETLIST.read_text() if netlist is None else netlist,
                                 cold_q3).rstrip("\n"))
        if MM_RAMPS[u.name][3]:
            lines += supply.tick_source(MM_RAMPS[u.name][3])
        control = mm_control(u, attempt)
    if u.kind != "dc" and options:
        lines.append(f".options {options}")
    lines += [".control", "set numdgt=10", "set measureprec=10"]
    lines += [f"pre_osdi {pdk}/osdi/{n}.osdi" for n in ("psp103", "psp103_nqs", "r3_cmc")]
    if u.kind != "wave":
        lines.append(save_line(u.variant))
    lines += [*control, ".endc", ".end", ""]
    return "\n".join(lines)


def measurement_names(u: Unit) -> set[str]:
    """Names one unit's deck prints."""
    text = deck(u)
    names = set()
    for line in text.splitlines():
        words = line.split()
        if words[:1] == ["print"]:
            names |= set(words[1:])
        elif words[:2] in (["meas", "tran"], ["meas", "dc"]):
            names.add(words[2])
    return names


_UNITS = {u.uid: u for u in units()}


def units_by_id() -> dict[str, Unit]:
    """Every unit by id, built once."""
    return _UNITS


def select(pattern: str) -> list[Unit]:
    return [u for u in units() if re.search(pattern, u.uid)]


def job_dirs(out: Path) -> list[Path]:
    """Every job directory under ``out``: the group directory when a job ran
    there, then each numbered slice, for every group, then the retries."""
    found = []
    bases = out.iterdir() if out.is_dir() else ()
    for base in sorted(p for p in bases if p.is_dir() and not p.name.startswith("retry")):
        if any((base / n).is_file() for n in JOB_FILES):
            found.append(base)
        parts = [p for p in base.glob("[0-9]*") if re.fullmatch(r"[0-9]{2,}", p.name) and p.is_dir()]
        found += [p for p in sorted(parts, key=lambda p: int(p.name)) if (p / "request.json").is_file()]
    for retry in sorted(p for p in out.glob("retry*") if p.is_dir()):
        found += job_dirs(retry)
    return found


def job_size(group: str) -> tuple[int, int]:
    """(units per job, per-unit timeout s) of one group, kept inside the
    fleet's whole-job ceiling on the requested worker pool."""
    per_job, timeout = JOB_SIZES.get(group, MM_JOB)
    raw = os.environ.get("KLT_BATCH_MAX_JOB_SECONDS", "").strip() or FLEET_JOB_CEILING_S
    ceiling = min(float(raw), FLEET_JOB_CEILING_S)
    limit = math.floor((ceiling - JOB_OVERHEAD_S) / timeout) * WORKERS
    if limit < 1:
        raise SystemExit(f"a {timeout} s deck plus {JOB_OVERHEAD_S} s startup exceeds the "
                         f"{ceiling:g} s batch job ceiling")
    return min(per_job, limit), timeout


#: The purchase model the fleet is asked for (``spot`` writes no ``batch`` key).
capacity = "spot"


def write_job(directory: Path, members: list[Unit], attempt: int) -> Path:
    """Write the unit decks and the deck-list request of one batch job. Every
    deck is rendered from one read of the exported netlist."""
    (directory / "decks").mkdir(parents=True, exist_ok=False)
    netlist = NETLIST.read_text()
    _, timeout = job_size(members[0].group)
    entries = []
    for u in members:
        (directory / "decks" / f"{u.uid}.spice").write_text(deck(u, attempt, netlist))
        entries.append({"id": u.uid, "deck": f"decks/{u.uid}.spice", "timeout_s": timeout})
    request = directory / "request.json"
    payload = {"models": {"pdk": "ihp-sg13g2"}, "decks": entries,
               "options": {"max_workers": WORKERS, "mem_per_worker_mb": 1500,
                           "ngspice_init": NGSPICE_INIT}}
    if capacity != "spot":
        payload["batch"] = {"capacity": capacity}
    request.write_text(json.dumps(payload, indent=1) + "\n")
    return request


def jobs_for(members: list[Unit], out: Path, tag: str = "") -> list[tuple[Path, list[Unit]]]:
    """(directory, units) of every batch job: grouped, then sliced to fit the job
    ceiling. ``tag`` tells a later partial submission's directories apart."""
    groups: dict[str, list[Unit]] = {}
    for u in members:
        groups.setdefault(u.group, []).append(u)
    jobs = []
    for group, units_ in groups.items():
        size, _ = job_size(group)
        parts = [units_[i:i + size] for i in range(0, len(units_), size)]
        for i, part in enumerate(parts):
            base = out / f"{group}{tag}"
            directory = base if len(parts) == 1 else base / f"{i:02d}"
            jobs.append((directory, part))
    return jobs


def launch(directory: Path, request: Path) -> tuple[subprocess.Popen, list[str]]:
    wait = os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")
    cmd = ["klt", "sim", str(request), "--backend", "batch", "--wait-for-capacity", wait,
           "-o", str(directory / "artifacts"), "--report-out", str(directory / "report.json"),
           "--format", "json"]
    out_fh = open(directory / "stdout.json", "w")
    err_fh = open(directory / "stderr.log", "w")
    return subprocess.Popen(cmd, stdout=out_fh, stderr=err_fh), cmd


def submit(out: Path, pattern: str, attempt: int = 0, in_flight: int = 6,
           only: set[str] | None = None, dry: bool = False, tag: str = "") -> int:
    """Write every job's decks and request, launch them on the fleet and wait."""
    members = [u for u in select(pattern) if only is None or u.uid in only]
    if not members:
        print(f"No units match {pattern!r}", file=sys.stderr)
        return 2
    if dry:
        out = out / "preview"
    jobs = jobs_for(members, out, tag)
    for directory, _ in jobs:
        directory.mkdir(parents=True, exist_ok=False)
    running, status = [], 0
    pending = list(jobs)
    while pending or running:
        while pending and len(running) < in_flight:
            directory, part = pending.pop(0)
            request = write_job(directory, part, attempt)
            if dry:
                print(f"preview {directory}: {len(part)} units", flush=True)
                continue
            job, cmd = launch(directory, request)
            print(f"{directory.relative_to(out)}: launched {len(part)} units", flush=True)
            running.append((directory, job))
        if running:
            directory, job = running.pop(0)
            code = job.wait()
            for fh in (job.stdout, job.stderr):
                if fh:
                    fh.close()
            print(f"{directory.relative_to(out)}: klt exit {code}", flush=True)
            status = status or code
    return status


def failed(directory: Path) -> bool:
    """Whether a job directory holds no report because no job was launched."""
    if (directory / "report.json").exists():
        return False
    try:
        return json.loads((directory / "stdout.json").read_text())["error"]["code"] in NOT_LAUNCHED
    except (OSError, ValueError, KeyError, TypeError):
        return False


def retry(out: Path, pattern: str, attempt: int, in_flight: int, dry: bool = False,
          missing_timing: bool = False, tag: str = "", bundles: tuple[str, ...] = (),
          again: bool = False) -> int:
    """Retry reported units without usable schematic results and, with
    ``missing_timing``, units whose endpoint has no complete recovery
    measurement. With ``again``, also rerun, as a cross-check at this setting,
    units that failed at a schematic attempt and have since been classified.
    ``bundles`` are record ids whose archived reports are read as part of the
    campaign, so the unfinished units of an earlier record can be retried. An
    uncollected request may be live; leave recovery of that request to the
    operator."""
    from record import Campaign
    if not 1 <= attempt < len(SOLVERS):
        raise SystemExit(f"retry attempt must be between 1 and {len(SOLVERS) - 1}")
    campaign = Campaign.of_run(out, bundles)
    # Before any request is written: a retry from a different generator could not be recorded.
    campaign.verify_decks(netlist_text(NETLIST.read_bytes()))
    uncollected = set()
    for job in campaign.pending:
        matching = {uid for uid in job.units if re.search(pattern, uid)}
        if matching:
            print(job.description(), flush=True)
            uncollected.update(matching)
    reported = campaign.entries.keys() | campaign.model_variants.keys()
    retryable = reported - campaign.measured.keys()
    untimed = {uid for uid in campaign.untimed if re.search(pattern, uid)} - uncollected
    if missing_timing:
        retryable |= untimed
    elif untimed:
        print(f"{len(untimed)} unit(s) have an endpoint but no complete recovery measurement; "
              "--missing-timing reruns them.", flush=True)
    if again:
        retryable |= reported & campaign.measured.keys() & campaign.failures.keys()
    retryable -= uncollected
    members = {uid for uid in retryable if re.search(pattern, uid)}
    if not members:
        print("No reported units to retry.")
        return int(bool(uncollected))
    status = submit(out / f"retry{attempt}", "", attempt, in_flight, members, dry=dry, tag=tag)
    return status or int(bool(uncollected))


def read_text(directory: Path, uid: str, name: str) -> str:
    path = directory / "artifacts" / uid / name
    return path.read_bytes().decode("utf-8", errors="replace") if path.is_file() else ""


def local(out: Path, uid: str, attempt: int = 0) -> int:
    """Run one unit here with ngspice (a debug probe, never a grid)."""
    member = next((u for u in units() if u.uid == uid), None)
    if member is None:
        print(f"no unit {uid!r}", file=sys.stderr)
        return 2
    directory = out / uid
    directory.mkdir(parents=True, exist_ok=True)
    (directory / f"{uid}.spice").write_text(deck(member, attempt))
    cmd = ["ngspice", "-b", f"{uid}.spice"]
    env = dict(os.environ)
    if not env.get("PDK_ROOT"):
        from harness.pdk import find_pdk
        env["PDK_ROOT"] = str(find_pdk(SIM).path.parent)  # the fleet sets it; a probe resolves it
    with open(directory / "stdout.bin", "w") as out_fh, open(directory / "stderr.bin", "w") as err_fh:
        code = subprocess.run(cmd, cwd=directory, stdout=out_fh, stderr=err_fh, check=False,
                              env=env).returncode
    print((directory / "stdout.bin").read_text()[-4000:])
    return code


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="run.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("local"); p.add_argument("out", type=Path); p.add_argument("unit")
    p.add_argument("--attempt", type=int, default=0)
    for name in ("submit", "retry"):
        p = sub.add_parser(name); p.add_argument("out", type=Path); p.add_argument("pattern", nargs="?", default="")
        p.add_argument("--in-flight", type=int, default=6)
        p.add_argument("--dry-run", action="store_true")
        p.add_argument("--capacity", choices=("spot", "on-demand"), default="spot",
                       help="on-demand runs outside the Spot vCPU budget, at on-demand rates")
        if name == "submit":
            p.add_argument("--tag", default="", help="appended to each job directory, for a partial "
                           "submission that must not collide with an earlier one")
        else:
            p.add_argument("--attempt", type=int, required=True)
            p.add_argument("--missing-timing", action="store_true",
                           help="also rerun units with an endpoint but no recovery timing or extrema")
            p.add_argument("--tag", default="", help="appended to each job directory, to rerun an "
                           "attempt whose earlier job directory is kept")
            p.add_argument("--from", dest="bundles", action="append", default=[], metavar="RECORD",
                           help="a record whose archived reports are read as part of the campaign, "
                           "so its unfinished units can be retried (repeatable)")
            p.add_argument("--again", action="store_true",
                           help="also rerun units that failed at a schematic attempt and have since "
                           "been classified: a cross-check at this setting, not a replacement")
    p = sub.add_parser("record"); p.add_argument("out", type=Path); p.add_argument("id")
    p.add_argument("--part", choices=("waves", "mm", "mm-point"), default="waves")
    p.add_argument("--from", dest="bundles", action="append", default=[], metavar="RECORD",
                   help="a record whose archived reports complete this campaign (repeatable)")
    p.add_argument("--bisect", type=Path, help="the fleet-speed report the record cites")
    args = parser.parse_args(argv)
    if args.command in ("submit", "retry") and args.in_flight < 1:
        parser.error("--in-flight must be positive")
    out = args.out.resolve()
    if args.command == "local":
        return local(out, args.unit, args.attempt)
    globals()["capacity"] = getattr(args, "capacity", "spot")
    if args.command == "submit":
        return submit(out, args.pattern, 0, args.in_flight, dry=args.dry_run, tag=args.tag)
    if args.command == "retry":
        return retry(out, args.pattern, args.attempt, args.in_flight, dry=args.dry_run,
                     missing_timing=args.missing_timing, tag=args.tag,
                     bundles=tuple(args.bundles), again=args.again)
    from record import write_record
    write_record(out, args.id, args.part, args.bisect, tuple(args.bundles))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
