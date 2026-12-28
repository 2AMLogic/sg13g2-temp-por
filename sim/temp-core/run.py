#!/usr/bin/env python3
"""Characterization of design/ptat_ctat_core (issue #26), via `klt sim`.

    python3 sim/temp-core/run.py generate           # testbench/ circuit bodies
    python3 sim/temp-core/run.py submit OUT [REGEX] # batch job(s), one per group
    python3 sim/temp-core/run.py local OUT REGEX    # one-corner probes, here
    python3 sim/temp-core/run.py retry OUT          # rerun aborted units here
    python3 sim/temp-core/run.py record OUT ID      # append records/ID*
    python3 sim/temp-core/run.py sweep OUT          # batch job: half/nominal/twice chop
    python3 sim/temp-core/run.py sweep-retry OUT    # rerun aborted units and matched controls here
    python3 sim/temp-core/run.py sweep-record OUT ID  # append records/ID* (sweep)

Every unit is one transient from a discharged rail (`uic`; no `.ic`,
`.nodeset` or forced bias). Results are reported against proposed spec rows;
nothing here applies a ratified pass or fail. Standard library only; PVT
sections come from sim/harness/corners.py.
"""

from __future__ import annotations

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
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

NETLIST = ROOT / "design" / "ptat_ctat_core.spice"
BENCH = HERE / "testbench"
CORNER_SET = "spec"
TEMPS = (-40, 27, 125)
SUPPLIES = (1.08, 1.2, 1.32)
CURVE_TEMPS = (0, 50, 85)          # signed error at tt, 1.20 V (spec section 4)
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
BUF_VOS_V = 2e-3                   # in series with the PTAT buffer input
MIRROR_MISMATCH = 0.02             # M3 (output mirror) width, +2 %
AGREE_K = 0.35                     # |measured - predicted| offset-induced error
DVBE_PER_K = 181.9e-6              # nf (1.015) * k/q * ln 8
T0 = 300.15
ACTIVE_A = 0.2e-6                  # |I_E(Q1)| that counts as "active"

FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "mos_hv": "cornerMOShv.lib",
               "hbt": "cornerHBT.lib", "res": "cornerRES.lib",
               "cap": "cornerCAP.lib"}
IQ1 = "@q.xdut.xq1.qpnpmpa[ie]"
# Solver options, tried in order: a unit whose transient aborts ("timestep too
# small" on the pnpMPA model) is rerun with the next one by `retry`.
SOLVERS = ("rshunt=1e12 cshunt=1e-15 itl4=100 method=gear",
           "rshunt=1e12 cshunt=1e-15 itl4=100",
           "rshunt=1e12 cshunt=1e-14 itl4=100 method=gear",
           "rshunt=1e12 cshunt=1e-15 itl4=500 method=gear reltol=1e-4",
           "rshunt=1e11 cshunt=2e-15 itl4=100 method=gear")

NGSPICE_INIT = ["set num_threads=1"]

#: variant -> (clocks running?, core offset V, buffer offset V, M3 width factor)
VARIANTS = {
    "full": (True, 0.0, 0.0, 1.0),
    "off": (False, 0.0, 0.0, 1.0),
    "off_vos": (False, VOS_V, 0.0, 1.0),
    "on_vos": (True, VOS_V, 0.0, 1.0),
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
    out += [unit("controls", "full", "fast10us", "tt", t, 1.2) for t in CURVE_TEMPS]
    out += [unit("controls", variant, "ctrl", "tt", t, 1.2)
            for variant in VARIANTS for t in TEMPS
            # "full" with no insertion is already the fast10us unit.
            if variant != "full"]
    return out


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


def dut_netlist(variant: str, text: str) -> list[str]:
    """The exported netlist with the variant's inserted error."""
    _, vos, bvos, width = VARIANTS[variant]
    lines = [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]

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


def body(variant: str, wave: str, vdd: float, chop_s: float = CHOP_S) -> str:
    start, _, points = timing(wave, vdd)
    lines = [f"* ptat_ctat_core {wave} bench, variant '{variant}', VDD {vdd} V "
             "(generated by run.py)",
             "Vdd vdd 0 PWL(" + " ".join(f"{t:.9g} {v:g}" for t, v in points) + ")"]
    lines += clock_sources(VARIANTS[variant][0], start, chop_s)
    lines += ["Xdut vdd 0 ptat ctat chop p1 p2 p3 ptat_ctat_core",
              "* spec section 1 analog load",
              "Clp ptat 0 10p", "Rlp ptat 0 10meg", "Clc ctat 0 10p", "Rlc ctat 0 10meg"]
    lines += dut_netlist(variant, NETLIST.read_text())
    return "\n".join(lines) + "\n"


def measurements(u: Unit) -> list[str]:
    """Averages over whole cancellation sequences at the unit's own clock."""
    _, settled, _ = timing(u.wave, u.vdd)
    end = stop_time(u.wave, u.vdd)
    seq = 3 * u.chop_s
    cmds = [f"let iq1 = abs({IQ1})", "let idd = -i(vdd)", "let ab = v(xdut.a)-v(xdut.b)"]

    def avg(name, vec, lo, hi, kind="AVG"):
        # A result named like a signal would shadow it in later measurements.
        cmds.append(f"meas tran m_{name} {kind} {vec} from={lo:.9g} to={hi:.9g}")

    lo = end - AVG_SEQS * seq
    for name, vec in (("ptat", "v(ptat)"), ("ctat", "v(ctat)"), ("idd", "idd"),
                      ("iq1", "iq1"), ("ab", "ab")):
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
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = resolve_corners([u.corner])[0]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f"* ptat_ctat_core {u.uid}"]
    lines += [f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()]
    lines += [f".temp {u.temp}", f".options {SOLVERS[attempt]}",
              body(u.variant, u.wave, u.vdd, u.chop_s).rstrip("\n")]
    lines += [".control", "set numdgt=10", "set measureprec=10"]
    lines += [f"pre_osdi {pdk}/osdi/{n}.osdi" for n in ("psp103", "psp103_nqs", "r3_cmc")]
    lines.append("save v(ptat) v(ctat) v(xdut.a) v(xdut.b) i(vdd) " + IQ1)
    # Step cap: a tenth of the chop period, so the ripple is sampled as densely
    # at every sweep frequency as at nominal (500 ns there).
    tmax = "50u" if u.wave == "slow100ms" else f"{u.chop_s / 10 * 1e9:.7g}n"
    lines.append(f"tran {tmax} {stop_time(u.wave, u.vdd):.9g} 0 {tmax} uic")
    lines += measurements(u) + [".endc", ".end", ""]
    return "\n".join(lines)


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/ (at VDD = 1.2 V)."""
    pairs = [("full", w) for w in WAVES] + [(v, "ctrl") for v in VARIANTS if v != "full"]
    return {f"{v}_{w}.spice": body(v, w, 1.2) for v, w in pairs}


def write_campaign(out: Path, group: str, members: list[Unit], attempt: int = 0) -> Path:
    directory = out / group
    (directory / "decks").mkdir(parents=True, exist_ok=True)
    entries = []
    for u in members:
        (directory / "decks" / f"{u.uid}.spice").write_text(deck(u, attempt))
        entries.append({"id": u.uid, "deck": f"decks/{u.uid}.spice", "timeout_s": 2400})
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


def retry(out: Path, campaign: list[Unit] | None = None) -> int:
    """Rerun, here, every unit of ``campaign`` under ``out`` that ran but did
    not finish."""
    from record import completed, find_stdout

    def text(directory: Path, u: Unit) -> str:
        return find_stdout(directory, u).decode("utf-8", errors="replace")

    pending = {}
    for u in units() if campaign is None else campaign:
        stdout = text(out, u)
        if stdout and not completed(stdout, u):
            pending[u.uid] = u
    for attempt in range(1, len(SOLVERS)):
        if not pending:
            break
        directory = out / f"retry{attempt}"
        submit(directory, "", "local", attempt, set(pending), campaign)
        pending = {uid: u for uid, u in pending.items()
                   if not completed(text(directory, u), u)}
    print(f"still not finished: {sorted(pending) or 'none'}")
    return 0


def sweep_controls(out: Path) -> int:
    """Run, here, the matched nominal-clock controls: a unit that finished only
    on another solver setting (other shunt capacitance, say) is compared with
    the nominal-clock unit of its temperature rerun on that same setting, under
    ``out``/control<attempt>."""
    from record import collect, completed, find_stdout, needed_controls

    values, _ = collect(out, sweep_units())
    for u, attempt in needed_controls(values):
        directory = out / f"control{attempt}"
        if not completed(find_stdout(directory, u).decode("utf-8", errors="replace"), u):
            submit(directory, "", "local", attempt, {u.uid}, [u])
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["submit"] and len(argv) in (2, 3):
        return submit(Path(argv[1]).resolve(), argv[2] if len(argv) == 3 else "")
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
        out = Path(argv[1]).resolve()
        return retry(out, sweep_units()) or sweep_controls(out)
    if argv[:1] == ["sweep-record"] and len(argv) == 3:
        from record import write_sweep_record
        write_sweep_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
