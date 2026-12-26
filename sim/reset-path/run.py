#!/usr/bin/env python3
"""Characterization of design/por_reset (issue #25), via `klt sim`.

    python3 sim/reset-path/run.py generate            # testbench/ circuit bodies
    python3 sim/reset-path/run.py submit OUT [REGEX]  # batch job(s), one per group
    python3 sim/reset-path/run.py local OUT REGEX     # one-point probes, here
    python3 sim/reset-path/run.py record OUT ID       # append records/ID*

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
T_REL_MAX_S = 1e-3          # row 4d: a hold level releases within this
QS_RATE = 12.0              # V/s: quasi-static ramp and sweep (section 3)
RATE_100US = 1.2 / 100e-6   # V/s: W-100us, brings a dip waveform to its released state
RATE_FAST = 0.12e6          # V/s: W-fast
HOLD_S = 2e-3               # hold after a ramp or a recovery (section 3)
PAUSE_S = 100e-6            # 4c pause / hold at 0.4 V
EDGE_S = 100e-9             # dip edges, 10-90 %
IMMUNITY_V = 0.60           # 4a bottom
REJECT_S = 1e-6             # 4a bottom hold
FAULT_S = 3e-6              # 4b bottom holds run here
VALID_V = 0.40              # 4c supply
VALID_LOW_V = 0.20          # 4c: RST_N <= 0.20 V
OVERDRIVE_V = 0.05          # 4b: bottom at the falling trip - 50 mV
DEADLINE_S = 3e-6           # 4b
AFTER_REJECT_S = 10e-6      # 4a: stay high for 10 us after recovery
FINE_S = 10e-9              # time step inside a dip window (edge / 10)
PAD_S = 100e-9              # dip window: 100 ns before the fall, 100 ns after the return

FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "hbt": "cornerHBT.lib",
               "res": "cornerRES.lib", "cap": "cornerCAP.lib"}
OSDI = ("psp103", "psp103_nqs", "r3_cmc")
#: variant -> benches it runs
VARIANTS = {"full": ("trips", "dips", "cold", "npu"),
            "nocap": ("dips",),      # deglitch capacitor removed
            "nohys": ("trips",)}     # switched divider resistor removed
CONTROL_VARIANTS = ("nocap", "nohys")


def corners() -> list[str]:
    return [c.name for c in resolve_corners([CORNER_SET])] + list(JOINT_CORNERS)


class Unit(NamedTuple):
    uid: str
    group: str     # batch job it belongs to
    variant: str
    corner: str
    temp: int
    vdd: float


def unit(variant: str, corner: str, temp: int, vdd: float) -> Unit:
    uid = f"{variant}_{corner}_{str(temp).replace('-', 'm')}_{round(vdd * 100)}"
    return Unit(uid, variant, variant, corner, temp, vdd)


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


def trips_wave() -> Wave:
    """12 V/s to 1.2 V, 2 ms hold, 12 V/s down to 0.4 V, 2 ms hold."""
    w = Wave()
    w.to(1.2, rate=QS_RATE, name="ramp")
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
    """W-fast to vc, 100 us hold: the released high with 10 pF and no pull-up."""
    w = Wave()
    w.to(vc, rate=RATE_FAST, name="ramp")
    w.hold(100e-6)
    return w


def pwl(name: str, points: list[tuple[float, float]]) -> str:
    body = " ".join(f"{t:.12g} {v:.9g}" for t, v in points)
    return f"V{name} {name} 0 PWL({body})"


def tick_source(windows: list[tuple[float, float]]) -> list[str]:
    """A source whose corners are FINE_S apart inside each window, so the
    transient step is bounded there and free elsewhere."""
    points: list[tuple[float, float]] = [(0.0, 0.0)]
    for start, end in windows:
        t, level = start, 1.0
        while t < end:
            points.append((t, level))
            t, level = t + FINE_S, 1.0 - level
    points.append((points[-1][0] + FINE_S, 0.0))
    return [pwl("tick", points), "Rtick tick 0 1k"]


def dut_netlist(variant: str, text: str) -> list[str]:
    """The exported netlist with the variant's one change."""
    lines = [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]
    if variant == "nocap":
        lines = [ln for ln in lines if not ln.startswith("XCF ")]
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
    """Stimulus sources: fixed waveforms times alterable gains, summed by Bv."""
    dips = dips_wave(vc)
    return [f"* waveform gains (altered between transients)",
            "Vl l 0 1", "Vd d 0 0", "Vb b 0 0", "Vc1 c1 0 0", "Vc2 c2 0 0", "Vn n 0 0",
            f"Vrl rl 0 100k",
            pwl("ptri", trips_wave().points),
            pwl("pdip", dips.points),
            pwl("pgate", gate_wave(dips.marks).points),
            pwl("pcold1", cold_wave(vc, RATE_100US).points),
            pwl("pcold2", cold_wave(vc, RATE_FAST, 200e-6).points),
            pwl("pnpu", npu_wave(vc).points),
            "Bv vddx 0 V = v(l)*v(ptri) + v(d)*v(pdip) + v(b)*v(pgate) "
            "+ v(c1)*v(pcold1) + v(c2)*v(pcold2) + v(n)*v(pnpu)",
            "Vsense vdd vddx 0",
            pwl("vref", [(0.0, 0.0)] + ([(T_REF_S, 0.0)] if T_REF_S else [])
                + [(T_REF_S + T_REF_RISE_S, VREF_V)])]


def body(variant: str, vc: float) -> str:
    """Everything between the models and the control block, at one supply."""
    lines = [f"* por_reset bench, variant '{variant}', VDD {vc:g} V (generated by run.py)",
             *sources(vc),
             "Xdut vdd 0 vref rst_n por_reset",
             "* spec section 1 reset load: 10 pF to VSS and 100 kΩ to VDD (the "
             "pull-up is a behavioural resistor so a transient can remove it)",
             "Cload rst_n 0 10p",
             "Bload vdd rst_n I = v(vdd, rst_n) / v(rl)"]
    lines += dut_netlist(variant, NETLIST.read_text())
    return "\n".join(lines) + "\n"


def _f(x: float) -> str:
    return f"{x:.12g}"


def trips_script() -> list[str]:
    """Bisection on the hold level at a quasi-static ramp, then the 12 V/s sweep."""
    check = _f(trips_wave().marks["ramp"][1] + T_REL_MAX_S)
    end = _f(trips_wave().t)
    lines = ["* --- trips: bisect the lowest hold level that releases RST_N within t_rel,max",
             f"let lo = {BISECT_LO_V:g}", f"let hi = {BISECT_HI_V:g}", "let it = 0",
             f"dowhile it lt {BISECT_ITERS}",
             "  let mid = (lo + hi) / 2",
             "  let g = mid / 1.2",
             "  alter vl = $&g",
             f"  tran 20u {check} 0 20u uic",
             f"  meas tran m_rel FIND v(rst_n) AT={check}",
             "  let rel = (m_rel gt (0.5 * mid))",
             "  if $&rel gt 0",
             "    let hi = mid",
             "  else",
             "    let lo = mid",
             "  end",
             "  let it = it + 1",
             "end",
             "let vrise = (lo + hi) / 2",
             "alter vl = 1",
             f"tran 10u {end} 0 10u uic",
             "meas tran m_vrise_sweep FIND v(vdd) WHEN v(xdut.cmp)=0.5 RISE=1",
             "meas tran m_vfall FIND v(vdd) WHEN v(xdut.cmp)=0.5 FALL=1",
             "meas tran m_tdec WHEN v(xdut.cmp)=0.5 FALL=1",
             "meas tran m_vpin FIND v(vdd) WHEN v(rst_n)=0.2 FALL=1",
             "meas tran m_tpin WHEN v(rst_n)=0.2 FALL=1",
             "meas tran m_trel WHEN v(rst_n)=0.2 RISE=1",
             "meas tran m_rst_start MAX v(rst_n) FROM=0 TO=80m",
             f"meas tran m_rst_hi FIND v(rst_n) AT={_f(0.1 + HOLD_S - 100e-6)}",
             f"meas tran m_flt_hi FIND v(xdut.flt) AT={_f(0.1 + HOLD_S - 100e-6)}",
             f"meas tran m_rst_lo MIN v(rst_n) FROM={_f(trips_wave().marks['sweep'][1])} TO={end}",
             "let idd = -i(vsense)",
             "meas tran m_idd AVG idd FROM=100.5m TO=101.5m",
             f"meas tran m_tail FIND v(xdut.tail) AT={_f(0.1 + HOLD_S - 100e-6)}",
             f"meas tran m_nb FIND v(xdut.nb) AT={_f(0.1 + HOLD_S - 100e-6)}",
             f"meas tran m_vsense FIND v(xdut.vsense) AT={_f(0.1 + HOLD_S - 100e-6)}"]
    return lines + printed("trips", trips_names)


def dips_script(vc: float, with_trips: bool) -> tuple[list[str], list[float]]:
    """The dip transient and its measurements; also the fine-step windows."""
    w = dips_wave(vc)
    m = w.marks
    windows = [(m["fall1"][0] - PAD_S, m["rise1"][1] + PAD_S),
               (m["fall2"][0] - PAD_S, m["rise2"][1] + PAD_S),
               (m["fall3"][0] - PAD_S, m["rise3"][1] + PAD_S),
               (m["fall4"][0] - PAD_S, m["fall4"][1] + DEADLINE_S)]
    lines = ["* --- dips: 4a reject, 4b faults, 4c step, each from the released state",
             "alter vd = 1", "alter vl = 0"]
    if with_trips:
        lines.append("let vb = m_vfall - 0.05")
    else:
        lines.append(f"let vb = {0.90 - OVERDRIVE_V:g}")
    # 2 us outside the windows (the fine step there comes from the tick source).
    lines += ["alter vb = $&vb", f"tran 2u {_f(w.t)} 0 2u uic"]
    a, b = m["fall1"][0], m["rise1"][1]
    lines += [f"meas tran m_4a_min MIN v(rst_n) FROM={_f(a)} TO={_f(b + AFTER_REJECT_S)}",
              f"meas tran m_4a_cmp MIN v(xdut.cmp) FROM={_f(a)} TO={_f(b)}",
              f"meas tran m_4a_flt MIN v(xdut.flt) FROM={_f(a)} TO={_f(b + AFTER_REJECT_S)}",
              f"meas tran m_4a_after MIN v(rst_n) FROM={_f(b + AFTER_REJECT_S)} TO={_f(m['fall2'][0] - 1e-6)}"]
    for tag, fall, rise in (("4b60", "fall2", "rise2"), ("4bod", "fall3", "rise3")):
        a, b = m[fall][0], m[rise][0]
        lines += [f"meas tran m_{tag}_t WHEN v(rst_n)={VALID_LOW_V:g} FALL=1 FROM={_f(a)} TO={_f(b)}",
                  f"meas tran m_{tag}_lo MIN v(rst_n) FROM={_f(a)} TO={_f(b)}",
                  f"meas tran m_{tag}_cmp MIN v(xdut.cmp) FROM={_f(a)} TO={_f(b)}",
                  f"meas tran m_{tag}_vdd MIN v(vdd) FROM={_f(a)} TO={_f(b)}"]
    a, b = m["fall4"][0], m["rise4"][0]
    lines += [f"meas tran m_4c_t WHEN v(rst_n)={VALID_LOW_V:g} FALL=1 FROM={_f(a)} TO={_f(b)}",
              f"meas tran m_4c_lo FIND v(rst_n) AT={_f(b - 1e-6)}",
              f"meas tran m_4c_min MIN v(rst_n) FROM={_f(a)} TO={_f(b)}",
              f"meas tran m_4c_hi FIND v(rst_n) AT={_f(a - 1e-6)}"]
    for tag, rise, nxt in (("rel2", "rise2", "fall3"), ("rel3", "rise3", "fall4"),
                           ("rel4", "rise4", None)):
        start = m[rise][0]
        stop = w.t if nxt is None else m[nxt][0]
        lines.append(f"meas tran m_{tag}_t WHEN v(rst_n)={VALID_LOW_V:g} RISE=1 "
                     f"FROM={_f(start)} TO={_f(stop)}")
    lines += [f"meas tran m_rst_end FIND v(rst_n) AT={_f(w.t - 1e-6)}"]
    return lines + printed("dips", dips_names + ["vb"]), [x for pair in windows for x in pair]


def cold_script(vc: float) -> list[str]:
    slow, fast = cold_wave(vc, RATE_100US), cold_wave(vc, RATE_FAST, 200e-6)
    out = ["* --- 4c at cold start: pause at 0.4 V for 100 us, then resume",
           "alter vd = 0", "alter vc1 = 1", f"tran 0.5u {_f(slow.t)} 0 0.5u uic",
           f"meas tran m_cold1_lo FIND v(rst_n) AT={_f(slow.marks['resume'][0] - 1e-6)}",
           f"meas tran m_cold1_t WHEN v(rst_n)={VALID_LOW_V:g} RISE=1 FROM={_f(slow.marks['resume'][0])} TO={_f(slow.t)}",
           f"meas tran m_cold1_end FIND v(rst_n) AT={_f(slow.t - 1e-6)}",
           "alter vc1 = 0", "alter vc2 = 1", f"tran 50n {_f(fast.t)} 0 50n uic",
           f"meas tran m_cold2_lo FIND v(rst_n) AT={_f(fast.marks['resume'][0] - 1e-6)}",
           f"meas tran m_cold2_t WHEN v(rst_n)={VALID_LOW_V:g} RISE=1 FROM={_f(fast.marks['resume'][0])} TO={_f(fast.t)}",
           f"meas tran m_cold2_end FIND v(rst_n) AT={_f(fast.t - 1e-6)}",
           "alter vc2 = 0"]
    return out + printed("cold", cold_names)


def npu_script(vc: float) -> list[str]:
    w = npu_wave(vc)
    return ["* --- released high with 10 pF and the pull-up removed",
            "alter vn = 1", "alter vrl = 1e15", f"tran 10n {_f(w.t)} 0 10n uic",
            f"meas tran m_npu FIND v(rst_n) AT={_f(w.t - 1e-6)}",
            f"meas tran m_npu_t WHEN v(rst_n)=0.6 RISE=1",
            "alter vn = 0"] + printed("npu", npu_names)


trips_names = ["vrise", "m_vrise_sweep", "m_vfall", "m_tdec", "m_vpin", "m_tpin", "m_trel",
               "m_rst_start", "m_rst_hi", "m_flt_hi", "m_rst_lo", "m_idd", "m_tail", "m_nb",
               "m_vsense"]
dips_names = ["m_4a_min", "m_4a_cmp", "m_4a_flt", "m_4a_after",
              "m_4b60_t", "m_4b60_lo", "m_4b60_cmp", "m_4b60_vdd",
              "m_4bod_t", "m_4bod_lo", "m_4bod_cmp", "m_4bod_vdd",
              "m_4c_t", "m_4c_lo", "m_4c_min", "m_4c_hi", "m_rel2_t", "m_rel3_t", "m_rel4_t",
              "m_rst_end"]
cold_names = ["m_cold1_lo", "m_cold1_t", "m_cold1_end", "m_cold2_lo", "m_cold2_t", "m_cold2_end"]
npu_names = ["m_npu", "m_npu_t"]


def printed(bench: str, names: list[str]) -> list[str]:
    """One `print` per name: a measurement that found nothing prints an error
    line and the name stays absent from the unit's values."""
    return [f"print {n}" for n in names]


def control(variant: str, vc: float) -> list[str]:
    # The OSDI modules load at the top of the control block: on ngspice 47 a
    # top-level `pre_osdi` card fails and inside `.control` they must precede
    # the first analysis (sim/harness/README.md, SG13G2 layer).
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    lines = ["set numdgt=10", "set measureprec=10"]
    lines += [f"pre_osdi {pdk}/osdi/{n}.osdi" for n in OSDI]
    benches = VARIANTS[variant]
    if "trips" in benches:
        lines += trips_script()
    if "dips" in benches:
        dips, _ = dips_script(vc, "trips" in benches)
        lines += dips
    if "cold" in benches:
        lines += cold_script(vc)
    if "npu" in benches:
        lines += npu_script(vc)
    return lines


def deck(u: Unit) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host."""
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = resolve_corners([u.corner])[0]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f"* por_reset {u.uid}"]
    lines += [f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()]
    lines.append(f".temp {u.temp}")
    lines.append(body(u.variant, u.vdd).rstrip("\n"))
    if "dips" in VARIANTS[u.variant]:
        _, window = dips_script(u.vdd, "trips" in VARIANTS[u.variant])
        lines += tick_source(list(zip(window[::2], window[1::2])))
    lines += [".control", *control(u.variant, u.vdd), ".endc", ".end", ""]
    return "\n".join(lines)


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/ (at VDD = 1.2 V)."""
    return {f"{v}.spice": body(v, 1.2) for v in VARIANTS}


def write_campaign(out: Path, group: str, members: list[Unit]) -> Path:
    directory = out / group
    (directory / "decks").mkdir(parents=True, exist_ok=True)
    entries = []
    for u in members:
        (directory / "decks" / f"{u.uid}.spice").write_text(deck(u))
        entries.append({"id": u.uid, "deck": f"decks/{u.uid}.spice", "timeout_s": 2400})
    request = directory / "request.json"
    request.write_text(json.dumps(
        {"models": {"pdk": "ihp-sg13g2"}, "decks": entries}, indent=1) + "\n")
    return request


def submit(out: Path, pattern: str, backend: str = "batch") -> int:
    """One `klt sim` deck-list request per group. Batch groups are submitted
    concurrently; local ones run one after another, two units at a time."""
    wait = os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")
    groups: dict[str, list[Unit]] = {}
    for u in units():
        if re.search(pattern, u.uid):
            groups.setdefault(u.group, []).append(u)
    jobs = []
    for group, members in groups.items():
        request = write_campaign(out, group, members)
        extra = (["--wait-for-capacity", wait] if backend == "batch"
                 else ["--max-workers", "2"])
        cmd = ["klt", "sim", str(request), "--backend",
               "batch" if backend == "batch" else "local-parallel", *extra,
               "-o", str(out / group / "artifacts"),
               "--report-out", str(out / group / "report.json"), "--format", "json"]
        (out / group).mkdir(parents=True, exist_ok=True)
        # klt prints its progress and a refused launch to stderr: keep both.
        with open(out / group / "stdout.json", "w") as out_fh, \
                open(out / group / "stderr.log", "w") as err_fh:
            jobs.append((group, subprocess.Popen(cmd, stdout=out_fh, stderr=err_fh)))
        if backend != "batch":
            jobs[-1][1].wait()
    status = 0
    for group, job in jobs:
        code = job.wait()
        print(f"{group}: klt exit {code}")
        status = status or code
    return status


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
    if argv[:1] == ["record"] and len(argv) == 3:
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
