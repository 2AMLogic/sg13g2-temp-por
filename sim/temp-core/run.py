#!/usr/bin/env python3
"""Characterization of design/ptat_ctat_core (issue #26), via `klt sim`.

    python3 sim/temp-core/run.py generate           # testbench/ circuit bodies
    python3 sim/temp-core/run.py submit OUT [REGEX] # batch job(s), one per group
    python3 sim/temp-core/run.py local OUT REGEX    # one-corner probes, here
    python3 sim/temp-core/run.py remaining OUT [N]  # batch: issue #85, solver N
    python3 sim/temp-core/run.py retry OUT          # rerun aborted units here
    python3 sim/temp-core/run.py record OUT ID      # append records/ID*
    python3 sim/temp-core/run.py sweep OUT          # batch job: half/nominal/twice chop
    python3 sim/temp-core/run.py sweep-retry OUT    # rerun aborted units and matched controls here
    python3 sim/temp-core/run.py sweep-record OUT ID  # append records/ID* (sweep)

Every unit is one transient from a discharged rail (`uic`; no `.ic`,
`.nodeset` or forced bias). The core takes its bias from `design/por_vref`,
so every unit simulates the reference and the core together (issue #85); the
first-cut units (`fc*`, breakdown.py) simulate the frozen `a72ccdf` core
alone, as its record did. Results are reported against proposed spec rows;
nothing here applies a ratified pass or fail. Standard library only; PVT
sections come from sim/harness/corners.py.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
sys.path.insert(0, str(HERE))
import breakdown  # noqa: E402
from harness.corners import FAMILIES, resolve_corners  # noqa: E402
from harness.pdk import committed_family_libs  # noqa: E402

NETLIST = ROOT / "design" / "ptat_ctat_core.spice"
REF_NETLIST = ROOT / "design" / "por_vref.spice"
# The second cut as merged in PR #94, before the PTAT buffer was resized.
SECOND_NETLIST = HERE / "second-cut" / "ptat_ctat_core-7f1d04b.spice"
BENCH = HERE / "testbench"
CORNER_SET = "spec"
TEMPS = (-40, 27, 125)
SUPPLIES = (1.08, 1.2, 1.32)
CURVE_TEMPS = (0, 50, 85)          # signed error at tt, 1.20 V (spec section 4)
QUOTED_TEMP = 25                   # row 6 quoted point (tt, 25 C, 1.20 V)
WAVES = ("slow100ms", "fast10us", "brownout")

# Clocks (ideal, rail-referenced). One chop period; DEM advances once per chop
# period over three states, so one complete cancellation sequence is 3 periods.
CHOP_S = 5e-6
SEQ_S = 3 * CHOP_S
EDGE_S = 10e-9
# Ideal-clock sweep (issue #89): chop periods at half, nominal and twice the
# nominal chop frequency. Edges, solver and hold do not scale with them.
SWEEP_CHOPS = (2 * CHOP_S, CHOP_S, CHOP_S / 2)
SWEEP_GROUP = "chopsweep"
HOLD_S = 2e-3                      # hold after each ramp (spec section 3)
CTRL_HOLD_S = 0.6e-3               # hold for the control units
AVG_SEQS = 4                       # averaging window: 4 and 8 whole sequences
SETTLE_CYCLES = 40                 # sequences averaged after the ramp end

# Inserted-offset control. Written down before the runs (see hand_error()).
VOS_V = 2e-3                       # in series with the core amplifier input
VOS5_V = 5e-3                      # same, the deliberate 5 mV of issue #85
BUF_VOS_V = 2e-3                   # in series with the PTAT buffer input
MIRROR_MISMATCH = 0.02             # M3 (output mirror) width, +2 %
AGREE_K = 0.35                     # |measured - predicted| offset-induced error
AGREE5_K = 0.5                     # same for VOS5_V: the loop's other
                                   # residuals scale with the offset (2.5x)
DVBE_PER_K = 181.9e-6              # nf (1.015) * k/q * ln 8
T0 = 300.15
ACTIVE_A = 0.2e-6                  # |I_E(Q1)| that counts as "active"

FAMILY_LIBS = committed_family_libs(("mos_lv", "mos_hv", "hbt", "res", "cap"))
IQ1 = "@q.xdut.xq1.qpnpmpa[ie]"
# Solver options, tried in order: a unit whose transient aborts ("timestep too
# small") is rerun with the next one by `retry`. Each entry is (options, step
# class, reference junctions without self-heating). Attempt 0 is the first
# cut's setting. With the reference in the deck it aborts at some units on the
# reference's `npn13G2` junctions ("The temperature limiting function received
# NaN", the VBIC self-heating limiter), at any temperature and late in the
# hold; sim/por-vref-startup met the same abort, and its `selft=0` variant on
# Q3 alone only moved it to Q2. Attempt 1 keeps the options and simulates all
# three reference junctions with `selft=0` (each carries under 1 uA, so
# self-heating is below a millikelvin). Attempts 2 and 3 are the reference's
# own setting (10 fF cshunt and a tenth of the step).
SOLVERS = (("rshunt=1e12 cshunt=1e-15 itl4=100 method=gear", "coarse", False),
           ("rshunt=1e12 cshunt=1e-15 itl4=100 method=gear", "coarse", True),
           ("rshunt=1e12 cshunt=1e-14 itl4=100", "fine", False),
           ("rshunt=1e12 cshunt=1e-14 itl4=100 method=gear", "fine", False),
           ("rshunt=1e11 cshunt=2e-15 itl4=100 method=gear", "coarse", False),
           # Attempt 5 (issue #136): once the slow ramp ends in the intended
           # state, the reference's `npn13G2` stops attempts 0-4 as the clocks
           # start at -40 C / 1.08 V. 100 fF of cshunt carries it through with
           # self-heating kept.
           ("rshunt=1e12 cshunt=1e-13 itl4=100 method=gear", "mid", False),
           # With the limited tail, keep attempt 5's shunt capacitance and use
           # backward Euler with a 1 us slow-ramp cap. The reference VBIC
           # model then completes the clocked hold at tt, ss and ff.
           ("rshunt=1e12 cshunt=1e-13 itl4=100 method=gear maxord=1", "ramp1us", False))
#: largest step by step class: (fast10us / ctrl / brownout, slow100ms)
STEPS = {"coarse": ("500n", "50u"), "fine": ("50n", "5u"),
         "mid": ("500n", "20u"), "ramp1us": ("500n", "1u")}

NGSPICE_INIT = ["set num_threads=1"]

#: variant -> (clocks running?, core offset V, buffer offset V, M3 width factor)
VARIANTS = {
    "full": (True, 0.0, 0.0, 1.0),
    "off": (False, 0.0, 0.0, 1.0),
    "off_vos": (False, VOS_V, 0.0, 1.0),
    "on_vos": (True, VOS_V, 0.0, 1.0),
    "off_vos5": (False, VOS5_V, 0.0, 1.0),
    "on_vos5": (True, VOS5_V, 0.0, 1.0),
    "off_bvos": (False, 0.0, BUF_VOS_V, 1.0),
    "on_bvos": (True, 0.0, BUF_VOS_V, 1.0),
    "off_mm": (False, 0.0, 0.0, 1 + MIRROR_MISMATCH),
    "on_mm": (True, 0.0, 0.0, 1 + MIRROR_MISMATCH),
}


class Unit(NamedTuple):
    uid: str
    group: str     # batch job it belongs to
    variant: str
    wave: str
    corner: str
    temp: int
    vdd: float
    chop_s: float = CHOP_S   # period of the ideal clocks


def hand_error(vos: float, temp: float) -> float:
    """Temperature error a core-amplifier offset produces after the 27 C trim.

    The loop forces I*R1 = dVBE + vos, so V_PTAT = G*(s*T + vos) and
    E(T) = vos*(T0 - T)/(s*T0 + vos), with s = dVBE/T.
    """
    return vos * (T0 - (temp + 273.15)) / (DVBE_PER_K * T0 + vos)


def unit(group, variant, wave, corner, temp, vdd, chop_s: float = CHOP_S) -> Unit:
    uid = f"{variant}_{wave}_{corner}_{str(temp).replace('-', 'm')}_{round(vdd * 100)}"
    if chop_s != CHOP_S:
        uid += f"_{1 / chop_s / 1e3:.0f}k"
    return Unit(uid, group, variant, wave, corner, temp, vdd, chop_s)


def units() -> list[Unit]:
    corners = [c.name for c in resolve_corners([CORNER_SET])]
    out = [unit(w, "full", w, c, t, v)
           for w in WAVES for c in corners for t in TEMPS for v in SUPPLIES]
    out += [unit("controls", "full", "fast10us", "tt", t, 1.2)
            for t in CURVE_TEMPS + (QUOTED_TEMP,)]
    out += [unit("controls", variant, "ctrl", "tt", t, 1.2)
            for variant in VARIANTS for t in TEMPS
            # "full" with no insertion is already the fast10us unit.
            if variant != "full"]
    # The frozen first cut: the baseline column at ss and ff, and the 1.08 V
    # breakdown (one idealisation each, tt, 125 C, both supplies).
    out += [unit("firstcut", "fc", "fast10us", c, t, v)
            for c in breakdown.FIRST_CUT_CORNERS for t in TEMPS for v in SUPPLIES]
    out += [unit("diag", v, "fast10us", "tt", t, w)
            for v in breakdown.VARIANTS for t, w in breakdown.DIAG_POINTS]
    return out


def remaining_units() -> list[Unit]:
    """The units issue #85 still needs: the 27-point error table on the current
    core (``full``), the second cut as merged (``sc``) and the first cut
    (``fc``), the first cut's breakdown pairs, the 5 mV control with chopping
    off and on, the 25 C current points and the three -40 C / 1.08 V starts."""
    points = [(c, t, v) for c in ("tt", "ss", "ff") for t in TEMPS for v in SUPPLIES]
    out = [unit(f"r_{v}", v, "fast10us", c, t, s)
           for v in ("full", "sc", "fc") for c, t, s in points]
    out += [unit("r_diag", v, "fast10us", "tt", t, w)
            for v in breakdown.VARIANTS if v != "fc"
            for t, w in breakdown.DIAG_POINTS]
    out += [unit("r_ctrl", v, "ctrl", "tt", t, 1.2)
            for v in ("off", "off_vos5", "on_vos5") for t in TEMPS]
    out += [unit("r_ctrl", v, "fast10us", "tt", QUOTED_TEMP, 1.2) for v in ("full", "sc")]
    out += [unit("r_start", "full", w, "tt", -40, 1.08) for w in ("slow100ms", "brownout")]
    # Control for the slow ramp: the same start on the second cut as merged.
    out.append(unit("r_start", "sc", "slow100ms", "tt", -40, 1.08))
    # One batch job per solver attempt: a job asks the shared fleet for one
    # instance, and twelve small jobs were all refused or timed out.
    return [u._replace(group="r_all") for u in out]


def diagnostic_reference(u: Unit, attempt: int) -> bool:
    """Whether this attempt disables self-heating on the reference junctions."""
    return SOLVERS[attempt][2] and not breakdown.is_first_cut(u.variant)


def sweep_units() -> list[Unit]:
    """The ideal-clock sweep (issue #89): the full circuit on `fast10us` at
    `tt`, 1.20 V, at half, nominal and twice the chop frequency. Nominal is
    rerun in the same job so every column describes one run."""
    return [unit(SWEEP_GROUP, "full", "fast10us", "tt", t, 1.2, c)
            for c in SWEEP_CHOPS for t in TEMPS]


def timing(wave: str, vdd: float) -> tuple[float, float, list[tuple[float, float]]]:
    """(clock start, supply settled time, VDD PWL points); tstop follows."""
    scale = vdd / 1.2
    if wave == "slow100ms":
        ramp = 0.1 * scale
        return ramp, ramp, [(0, 0), (ramp, vdd)]
    ramp = 10e-6 * scale
    if wave in ("fast10us", "ctrl"):
        return 0.0, ramp, [(0, 0), (ramp, vdd)]
    # brownout: released at vdd, 100 ns fall to 0.30 V, 100 us, back at 0.12 V/us.
    fall = ramp + 300e-6
    bottom = fall + 100e-9
    rise = bottom + 100e-6
    back = rise + (vdd - 0.3) / 0.12e6
    return 0.0, back, [(0, 0), (ramp, vdd), (fall, vdd), (bottom, 0.3),
                       (rise, 0.3), (back, vdd)]


def stop_time(wave: str, vdd: float) -> float:
    return timing(wave, vdd)[1] + (CTRL_HOLD_S if wave == "ctrl" else HOLD_S)


def clock_sources(running: bool, start: float, chop_s: float = CHOP_S) -> list[str]:
    """Rail-referenced chop and one-hot DEM phases. Stopped: chop=0, p1=1.
    The three rotation phases scale with the chop period; the edges do not."""
    e, t, seq = f"{EDGE_S:g}", start, 3 * chop_s
    if not running:
        raw = ["0", "1", "0", "0"]
    else:
        raw = [f"PULSE(0 1 {t:.9g} {e} {e} {chop_s / 2 - EDGE_S:.9g} {chop_s:g})",
               # p1 is static-on until the clock starts.
               f"PULSE(1 0 {t + chop_s:.9g} {e} {e} {2 * chop_s - EDGE_S:.9g} {seq:g})",
               f"PULSE(0 1 {t + chop_s:.9g} {e} {e} {chop_s:g} {seq:g})",
               f"PULSE(0 1 {t + 2 * chop_s:.9g} {e} {e} {chop_s:g} {seq:g})"]
    lines = []
    for name, src in zip(("chop", "p1", "p2", "p3"), raw):
        lines += [f"V{name} {name}_raw 0 {src}",
                  f"B{name} {name} 0 V=v(vdd)*v({name}_raw)"]
    return lines


def plain(text: str) -> list[str]:
    """An exported netlist without its provenance and pin comments."""
    return [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]


def dut_netlist(variant: str, text: str | None = None) -> list[str]:
    """Select and edit the variant's core, using supplied text in place of the live netlist."""
    if breakdown.is_first_cut(variant):
        return breakdown.netlist(variant)
    if variant == "sc":
        return plain(SECOND_NETLIST.read_text())
    _, vos, bvos, width = VARIANTS[variant]
    lines = plain(NETLIST.read_text() if text is None else text)

    def edit(name: str, old: str, new: str) -> None:
        hits = [i for i, ln in enumerate(lines) if ln.split()[:1] == [name]]
        if len(hits) != 1 or f" {old} " not in lines[hits[0]]:
            raise SystemExit(f"cannot edit {name}: {old!r} not found")
        lines[hits[0]] = lines[hits[0]].replace(f" {old} ", f" {new} ", 1)

    for offset, name, gate in ((vos, "XAMN1", "Ag1"), (bvos, "XBMN1", "Bg1")):
        if offset:
            edit(name, gate, f"{gate}_os")
            end = lines.index(".ends")
            lines.insert(end, f"Vos{gate} {gate}_os {gate} {offset:g}")
    if width != 1.0:
        edit("XM3", "w=20u", f"w={20 * width:g}u")
    return lines


def body(variant: str, wave: str, vdd: float, attempt: int = 0,
         chop_s: float = CHOP_S) -> str:
    start, _, points = timing(wave, vdd)
    lines = [f"* ptat_ctat_core {wave} bench, variant '{variant}', VDD {vdd} V "
             "(generated by run.py)",
             "Vdd vdd 0 PWL(" + " ".join(f"{t:.9g} {v:g}" for t, v in points) + ")"]
    running = (True if breakdown.is_first_cut(variant) or variant == "sc"
               else VARIANTS[variant][0])
    lines += clock_sources(running, start, chop_s)
    lines += ["* spec section 1 analog load",
              "Clp ptat 0 10p", "Rlp ptat 0 10meg", "Clc ctat 0 10p", "Rlc ctat 0 10meg"]
    if breakdown.is_first_cut(variant):
        lines += ["Xdut vdd 0 ptat ctat chop p1 p2 p3 ptat_ctat_core"]
    else:
        lines += ["* bias from the reference (design/por_vref.spice)",
                  "Xref vdd 0 vref nbias por_vref"]
        ref = plain(REF_NETLIST.read_text())
        if SOLVERS[attempt][2]:
            ref = [ln + " selft=0" if ln.split()[:1] in (["XQ1"], ["XQ2"], ["XQ3"]) else ln
                   for ln in ref]
        lines += ref
        lines += ["Xdut vdd 0 ptat ctat chop p1 p2 p3 nbias ptat_ctat_core"]
    lines += dut_netlist(variant)
    return "\n".join(lines) + "\n"


def measurements(u: Unit) -> list[str]:
    """Averages over whole cancellation sequences at the unit's own clock."""
    _, settled, _ = timing(u.wave, u.vdd)
    end = stop_time(u.wave, u.vdd)
    seq = 3 * u.chop_s
    cmds = [f"let iq1 = abs({IQ1})", "let idd = -i(vdd)", "let ab = v(xdut.a)-v(xdut.b)"]
    # The first cut made its own bias and ran without the reference.
    ref = not breakdown.is_first_cut(u.variant)

    def avg(name, vec, lo, hi, kind="AVG"):
        # A result named like a signal would shadow it in later measurements.
        cmds.append(f"meas tran m_{name} {kind} {vec} from={lo:.9g} to={hi:.9g}")

    lo = end - AVG_SEQS * seq
    for name, vec in (("ptat", "v(ptat)"), ("ctat", "v(ctat)"), ("idd", "idd"),
                      ("iq1", "iq1"), ("ab", "ab")):
        avg(name, vec, lo, end)
    if ref:
        # Reference output and bias, and the core's cascode drain voltages.
        for name, vec in (("vref", "v(vref)"), ("nbias", "v(nbias)"),
                          ("pt", "v(xdut.pt)"), ("sa", "v(xdut.sa)"),
                          ("sp", "v(xdut.sp)"), ("vc", "v(xdut.vc)")):
            avg(name, vec, lo, end)
    for name, vec in (("ptat", "v(ptat)"), ("idd", "idd")):
        avg(f"{name}_x2", vec, end - 2 * AVG_SEQS * seq, end)
    for name, vec in (("ptat", "v(ptat)"), ("ctat", "v(ctat)")):
        avg(f"{name}_pp", vec, lo, end, "PP")
    if u.wave != "ctrl":
        for k in range(SETTLE_CYCLES):
            avg(f"cyc{k}", "v(ptat)", settled + k * seq, settled + (k + 1) * seq)
    if u.wave == "brownout":
        points = timing(u.wave, u.vdd)[2]
        fall, rise = points[2][0], points[4][0]
        avg("iq1_before", "iq1", fall - AVG_SEQS * seq, fall)
        avg("iq1_dip", "iq1", rise - AVG_SEQS * seq, rise)
        # No crossing time of the ACTIVE_A threshold is measured: clock-edge
        # current spikes cross it, so a crossing is not the recovery time.
    return cmds


def deck(u: Unit, attempt: int = 0) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host."""
    variant_dir = "$PDK_ROOT/ihp-sg13g2"
    pdk = f"{variant_dir}/libs.tech/ngspice"
    corner = resolve_corners([u.corner])[0]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f".lib {variant_dir}/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()]
    lines += [f".temp {u.temp}", f".options {SOLVERS[attempt][0]}",
              body(u.variant, u.wave, u.vdd, attempt, u.chop_s).rstrip("\n")]
    lines += [".control", "set numdgt=10", "set measureprec=10"]
    lines += [f"pre_osdi {pdk}/osdi/{n}.osdi" for n in ("psp103", "psp103_nqs", "r3_cmc")]
    lines.append("save v(ptat) v(ctat) v(xdut.a) v(xdut.b) i(vdd) " + IQ1
                 + ("" if breakdown.is_first_cut(u.variant) else
                    " v(vref) v(nbias) v(xdut.pt) v(xdut.sa) v(xdut.sp) v(xdut.vc)"))
    # The fast-waveform step cap scales with the chop period (a tenth of it on
    # the coarse class), so the ripple is sampled as densely at every sweep
    # frequency as at nominal.
    fast, slow = STEPS[SOLVERS[attempt][1]]
    tmax = slow if u.wave == "slow100ms" else f"{float(fast[:-1]) * u.chop_s / CHOP_S:.7g}n"
    lines.append(f"tran {tmax} {stop_time(u.wave, u.vdd):.9g} 0 {tmax} uic")
    lines += measurements(u) + [".endc", ".end", ""]
    rest = "\n".join(lines)
    return f"{title(u.uid, rest)}\n{rest}"


def title(uid: str, rest: str) -> str:
    """A deck's first line. ngspice prints it in its transcript, so the digest
    of the rest of the deck ties a transcript to the netlist and the solver
    setting that produced it; the unit id alone is reused by every revision."""
    return f"* ptat_ctat_core {uid} deck {hashlib.sha256(rest.encode()).hexdigest()}"


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/ (at VDD = 1.2 V)."""
    pairs = [("full", w) for w in WAVES] + [(v, "ctrl") for v in VARIANTS if v != "full"]
    pairs += [(v, "fast10us") for v in breakdown.VARIANTS]
    return {f"{v}_{w}.spice": body(v, w, 1.2) for v, w in pairs}


def write_campaign(out: Path, group: str, members: list[Unit], attempt: int = 0) -> Path:
    directory = out / group
    (directory / "decks").mkdir(parents=True, exist_ok=True)
    entries = []
    for u in members:
        (directory / "decks" / f"{u.uid}.spice").write_text(deck(u, attempt))
        entries.append({"id": u.uid, "deck": f"decks/{u.uid}.spice",
                        "timeout_s": 5400 if u.wave == "slow100ms" else 2400})
    request = directory / "request.json"
    request.write_text(json.dumps(
        {"models": {"pdk": "ihp-sg13g2"}, "decks": entries,
         "options": {"ngspice_init": NGSPICE_INIT}}, indent=1) + "\n")
    return request


def submit(out: Path, pattern: str, backend: str = "batch", attempt: int = 0,
           only: set[str] | None = None, campaign: list[Unit] | None = None) -> int:
    """One `klt sim` deck-list request per group of ``campaign`` (the nine-corner
    grid by default). Batch groups are submitted concurrently; local ones run one
    after another, two units at a time."""
    wait = os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")
    groups: dict[str, list[Unit]] = {}
    for u in units() if campaign is None else campaign:
        if re.search(pattern, u.uid) and (only is None or u.uid in only):
            groups.setdefault(u.group, []).append(u)
    jobs = []
    for group, members in groups.items():
        request = write_campaign(out, group, members, attempt)
        extra = (["--wait-for-capacity", wait] if backend == "batch"
                 else ["--max-workers", "2"])
        cmd = ["klt", "sim", str(request), "--backend",
               "batch" if backend == "batch" else "local-parallel", *extra,
               "-o", str(out / group / "artifacts"),
               "--report-out", str(out / group / "report.json"), "--format", "json"]
        with open(out / group / "stdout.json", "w") as fh:
            jobs.append((group, subprocess.Popen(cmd, stdout=fh)))
        if backend != "batch":
            jobs[-1][1].wait()
    status = 0
    for group, job in jobs:
        code = job.wait()
        print(f"{group}: klt exit {code}")
        status = status or code
    return status


def retry(out: Path, campaign: list[Unit] | None = None, verify=None,
          one_at_a_time: bool = False) -> int:
    """Rerun, here, attempted units of ``campaign`` (the nine-corner grid by
    default) until they finish with the schematic model.

    Attempts are counted per unit, from the simulator's own report of a run: a
    unit whose submission failed or was interrupted keeps that solver setting,
    and is resubmitted into a directory of its own. Returns nonzero when a
    submission leaves a unit without such a report.

    ``verify`` decides which outputs count, and must be the recorder's for this
    campaign (`verify_output` by default). ``one_at_a_time`` submits each
    pending unit on its own, so that only one simulation runs here at once."""
    from record import (DECK_MISMATCH, NO_DECK_HASH, attempt_dirs, completed, entries,
                        find_stdout, fresh_dir, ran, verify_output)

    tried, complete, used = set(), set(), set()
    verify = verify or verify_output

    def inspect(u: Unit, attempt: int, directory: Path) -> None:
        data, rows = find_stdout(directory, u), entries(directory, u)
        if not data and not rows:
            return
        tried.add(u.uid)
        expected = deck(u, attempt)
        if ran(expected, rows):
            used.add((u.uid, attempt))
        saved = directory / u.group / "decks" / f"{u.uid}.spice"
        has_deck = saved.is_file()
        if has_deck and saved.read_bytes() != expected.encode():
            raise SystemExit(f"{u.uid} at attempt {attempt}: {saved} differs from the current deck; "
                             "use the matching generator or start a fresh campaign")
        _, reason = verify(expected, data, rows)
        if reason == DECK_MISMATCH:
            raise SystemExit(f"{u.uid} at attempt {attempt}: {reason}; "
                             "use the matching generator or start a fresh campaign")
        if reason == NO_DECK_HASH and not has_deck:
            raise SystemExit(f"{u.uid} at attempt {attempt}: no submitted deck or recorded deck hash")
        if not data:
            return
        if reason:
            print(f"{u.uid} at attempt {attempt}: output not accepted ({reason})", file=sys.stderr)
        elif not diagnostic_reference(u, attempt) and completed(data.decode(errors="replace"), u):
            complete.add(u.uid)

    members = units() if campaign is None else campaign
    for attempt in range(len(SOLVERS)):
        for directory in attempt_dirs(out, attempt):
            for u in members:
                inspect(u, attempt, directory)
    pending = {u.uid: u for u in members if u.uid in tried - complete}
    for attempt in range(1, len(SOLVERS)):
        wanted = {uid for uid in pending if (uid, attempt) not in used}
        if not wanted:
            continue
        batches = [{uid} for uid in pending if uid in wanted] if one_at_a_time else [wanted]
        for batch in batches:
            directory = fresh_dir(out, attempt)
            directory.mkdir(parents=True)
            code = submit(directory, "", "local", attempt, set(batch), campaign)
            for uid in [uid for uid in pending if uid in batch]:
                inspect(pending[uid], attempt, directory)
                if uid in complete:
                    del pending[uid]
            lost = sorted(uid for uid in batch - complete if (uid, attempt) not in used)
            if lost:
                print(f"retry{attempt}: submission left no run evidence (klt exit {code}) "
                      f"for {lost}; rerun to resume", file=sys.stderr)
                return code or 1
    print(f"still without a schematic-model result: {sorted(pending) or 'none'}")
    return 0


def sweep_controls(out: Path) -> int:
    """Run, here, the matched nominal-clock controls: a unit that finished only
    on another solver setting (other shunt capacitance, say) is compared with
    the nominal-clock unit of its temperature rerun on that same setting, under
    ``out``/control<attempt>."""
    from record import (collect, collect_controls, needed_controls, unused,
                        verify_allowing_no_stdout_hash)

    values, _ = collect(out, sweep_units(), verify_allowing_no_stdout_hash)
    for u, attempt in needed_controls(values):
        if "ptat" not in collect_controls(out, values)[0].get((u.temp, attempt), {}):
            submit(unused(out / f"control{attempt}"), "", "local", attempt, {u.uid}, [u])
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["submit"] and len(argv) in (2, 3):
        return submit(Path(argv[1]).resolve(), argv[2] if len(argv) == 3 else "")
    if argv[:1] == ["remaining"] and len(argv) in (2, 3):
        # Batch only; one directory per solver attempt, as `retry` lays them out.
        out, attempt = Path(argv[1]).resolve(), int(argv[2]) if len(argv) == 3 else 0
        return submit(out / f"retry{attempt}" if attempt else out, "", "batch",
                      attempt, campaign=remaining_units())
    if argv[:1] == ["local"] and len(argv) == 3:
        return submit(Path(argv[1]).resolve(), argv[2], "local")
    if argv[:1] == ["retry"] and len(argv) == 2:
        return retry(Path(argv[1]).resolve())
    if argv[:1] == ["record"] and len(argv) == 3:
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    if argv[:1] == ["sweep"] and len(argv) == 2:
        return submit(Path(argv[1]).resolve(), "", campaign=sweep_units())
    if argv[:1] == ["sweep-retry"] and len(argv) == 2:
        from record import verify_allowing_no_stdout_hash
        out = Path(argv[1]).resolve()
        return (retry(out, sweep_units(), verify_allowing_no_stdout_hash, one_at_a_time=True)
                or sweep_controls(out))
    if argv[:1] == ["sweep-record"] and len(argv) == 3:
        from record import write_sweep_record
        write_sweep_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
