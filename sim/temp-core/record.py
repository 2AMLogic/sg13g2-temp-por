"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{<group>.report.json,stdout.json}.gz
and refuses to overwrite either. A unit with a missing value stays visible as
"not run" or "failed"; nothing here grades a result against a ratified bound.
"""

from __future__ import annotations

import functools
import gzip
import hashlib
import json
import re
from pathlib import Path

import breakdown
import run
from harness.measurements import read_measurements

HERE = Path(__file__).resolve().parent
SETTLE_BAND_K = 0.3          # sequence mean within this of the final value
LOOP_CLOSED_V = 5e-3         # |V(a) - V(b)| that counts as a closed loop
HEADROOM_V = 0.10
SLOPE_MIN = 1.0e-3
FIRST_RECORD = "2026-12-25-tt-local"   # the first cut's recorded tt values
RATIO = 11.0                            # R2 / R1, the PTAT gain
IQ_BUDGET_A = 10e-6                     # proposed row 6 (whole macro)
IQ_OTHER_A = (("reset path, released, ideal reference", 6.35e-6),
              ("oscillator and phase divider, budget only", 1.0e-6))
MIM_F_PER_M2 = 1.5e-15 * 1e12           # spec row 7: 1.5 fF/um2

parse = functools.partial(read_measurements, prefix="m_")


def first_cut_tt() -> dict:
    """{uid: values} of the first cut's recorded tt units (fast10us)."""
    path = HERE / "records" / FIRST_RECORD / "stdout.json.gz"
    streams = json.loads(gzip.decompress(path.read_bytes()))
    out = {}
    for u in run.units():
        if u.corner == "tt" and u.group in run.WAVES + ("controls",):
            text = streams.get(u.uid, "")
            if text and completed(text, u):
                out[u] = parse(text)
    return out


def aborted(text: str, out_dir: Path | None = None, u=None) -> str:
    """The solver's reason a transient stopped early, or "not run"."""
    for source in (text, diagnostics(out_dir, u) if out_dir and u else ""):
        match = re.search(r"(?:timestep too small|Timestep too small); time = (\S+), "
                          r"timestep = \S+: (trouble with [^\n]*)", source)
        if match:
            return f"timestep too small at {float(match.group(1)):.3g} s, {match.group(2).strip()}"
    match = re.search(r"^(?:Error|\*\*.*(?:rror|NaN))[^\n]*", text, re.M)
    if match:
        return match.group(0).strip()
    return "stopped without a message" if text else "not run"


def diagnostics(out_dir: Path, u) -> str:
    """The engine's stderr tail that `klt sim` recorded for one unit, from the
    last solver attempt that has a result file for it."""
    found = ""
    for attempt in range(len(run.SOLVERS)):
        directory = out_dir / f"retry{attempt}" if attempt else out_dir
        path = directory / u.group / "artifacts" / u.uid / "unit.json"
        if path.is_file():
            try:
                found = " ".join(d.get("message", "") for d in
                                 json.loads(path.read_text())["result"].get("diagnostics", []))
            except (KeyError, ValueError):
                pass
    return found


def si(value: str) -> float:
    """A netlist number with an SI suffix (1530u, 0.5e-6)."""
    scale = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3}
    suffix = value[-1].lower()
    return float(value[:-1]) * scale[suffix] if suffix in scale else float(value)


def passive_area(text: str) -> tuple[float, float]:
    """(MIM area, resistor body area) in um2 of an exported netlist."""
    mim = res = 0.0
    for ln in text.splitlines():
        parts = ln.split()
        if len(parts) > 3 and parts[0].startswith("X"):
            params = dict(p.split("=") for p in parts[1:] if "=" in p)
            if "cap_cmim" in parts[1:6] or "rppd" in parts[1:6]:
                area = si(params["w"]) * si(params["l"]) * 1e12
                if "cap_cmim" in parts[1:6]:
                    mim += area
                else:
                    res += area
    return mim, res


def completed(text: str, u: run.Unit) -> bool:
    """Whether the transient reached its stop time. An aborted ngspice run still
    evaluates every `meas`, over a truncated window, and prints zeros."""
    match = re.search(r"^m_ptat\s*=.*\bto=\s*(\S+)", text, re.M)
    return bool(match) and float(match.group(1)) >= run.stop_time(u.wave, u.vdd) * (1 - 1e-6)


def find_stdout(out_dir: Path, u: run.Unit) -> bytes:
    path = out_dir / u.group / "artifacts" / u.uid / "stdout.bin"
    return path.read_bytes() if path.is_file() else b""


def collect(out_dir: Path) -> tuple[dict, dict]:
    """({unit: values}, {unit id: raw stdout}). Takes the first solver attempt
    whose transient reached its stop time; a unit with none has no values. The
    key "attempt" is the index into run.SOLVERS that produced them."""
    values, streams = {}, {}
    for u in run.units():
        values[u] = {}
        for attempt in range(len(run.SOLVERS)):
            directory = out_dir / f"retry{attempt}" if attempt else out_dir
            text = find_stdout(directory, u).decode("utf-8", errors="replace")
            if not text:
                continue
            streams[u.uid] = text
            if completed(text, u):
                values[u] = {**parse(text), "attempt": attempt}
                break
    return values, streams


def fmt(value, scale: float = 1.0, digits: int = 3) -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def span(items, scale: float = 1.0, digits: int = 3) -> str:
    items = [i for i in items if i is not None]
    if not items:
        return "n/a"
    return f"{min(items) * scale:.{digits}f} to {max(items) * scale:.{digits}f}"


def error_k(v_t, v_trim, temp) -> float | None:
    """Spec row 5 error with one ideal continuous gain trim at 27 C / 1.20 V."""
    if v_t is None or not v_trim:
        return None
    return run.T0 * v_t / v_trim - (temp + 273.15)


def active(v: dict) -> bool:
    return (v.get("iq1") is not None and v["iq1"] >= run.ACTIVE_A
            and abs(v.get("ab", 1.0)) <= LOOP_CLOSED_V)


def settle_us(v: dict) -> float | None:
    """Time after the supply settles until every later sequence mean of PTAT
    stays within SETTLE_BAND_K of the final window (None: not within the
    observed sequences)."""
    cycles = [v.get(f"cyc{k}") for k in range(run.SETTLE_CYCLES)]
    final = v.get("ptat")
    if final is None or None in cycles:
        return None
    band = SETTLE_BAND_K * final / run.T0
    last_bad = max((k for k, c in enumerate(cycles) if abs(c - final) > band), default=-1)
    if last_bad == run.SETTLE_CYCLES - 1:
        return None
    return (last_bad + 1) * run.SEQ_S * 1e6


class Grid:
    def __init__(self, values: dict):
        self.by = {(u.variant, u.wave, u.corner, u.temp, u.vdd): v for u, v in values.items()}

    def get(self, variant, wave, corner, temp, vdd) -> dict:
        return self.by.get((variant, wave, corner, temp, vdd), {})


def markdown(out_dir: Path, values: dict, record_id: str, streams: dict | None = None) -> str:
    streams = streams or {}
    g = Grid(values)
    corners = [c.name for c in run.resolve_corners([run.CORNER_SET])]
    full = {u: v for u, v in values.items() if u.variant == "full"}
    # the first cut: its recorded tt units, and this campaign's reruns (ss, ff)
    recorded = first_cut_tt()
    fc = {**recorded, **{u: v for u, v in values.items() if u.variant == "fc"}}
    base = {(u.corner, u.temp, u.vdd): v for u, v in fc.items()
            if u.corner in ("tt", "ss", "ff") and u.wave == "fast10us"
            and not u.uid.startswith("fc_")}
    fc_trim = {c: base.get((c, 27, 1.2), {}).get("ptat") for c in ("tt", "ss", "ff")}
    done = sum(v.get("ptat") is not None for v in values.values())
    out = [f"# Record {record_id}: ptat_ctat_core characterization", ""]
    if done < len(values):
        missing = [u.uid for u, v in values.items() if v.get("ptat") is None]
        out += [f"> **PARTIAL RECORD: {done} of {len(values)} units have results.** "
                "`n/a` means no result (not run, or the run did not finish), not a "
                "measured failure. Units without a result: "
                + ", ".join(f"`{m}`" for m in missing[:40])
                + (f" and {len(missing) - 40} more" if len(missing) > 40 else "") + ".", ""]
    note = out_dir / "NOTE.md"
    if note.is_file():
        out += [note.read_text().rstrip(), ""]
    sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    jobs = []
    for path in sorted(out_dir.glob("**/report.json")):
        report = json.loads(path.read_text() or "{}")
        jobs.append(f"{path.parent.relative_to(out_dir)}: `{report.get('backend', 'unknown')}`")
    out += [
        "Reported against **proposed** rows 5 and 6; no ratified pass or fail.",
        "Schematic level. **Junction (`pnpMPA`) mismatch is not modelled** (spec "
        "section 5), no device mismatch is sampled, and there are no layout "
        "parasitics, so this record states no 3-sigma accuracy.",
        "",
        f"- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `{sha}`",
        f"- Bias: `design/por_vref.spice`, sha256 "
        f"`{hashlib.sha256(run.REF_NETLIST.read_bytes()).hexdigest()}`, simulated with the "
        "core in every unit (`Xref` and `Xdut` share `nbias`); the first-cut units "
        f"(`fc*`) simulate the frozen `a72ccdf` core alone, sha256 `{breakdown.SHA256}`",
        f"- Corner set `{run.CORNER_SET}` (spec section 4 nine corners); temperatures "
        f"{list(run.TEMPS)} C; supplies {list(run.SUPPLIES)} V",
        "- `klt sim` deck-list runs and backend: " + ("; ".join(jobs) or "none"),
        "- Start state: transient `uic` from 0 V; no `.ic`, `.nodeset` or forced "
        "bias. Solver options, tried in order until the transient finishes; units "
        "finished per setting: " + "; ".join(
            f"`{o[0]}`{' + reference junctions selft=0' if o[2] else ''}: "
            f"{sum(v.get('attempt') == k for v in values.values())}"
            for k, o in enumerate(run.SOLVERS)) + ". With the reference in the deck a "
        "unit can stop on the reference's `npn13G2` startup junction (\"The temperature "
        "limiting function received NaN\", the VBIC self-heating limiter), as "
        "`sim/por-vref-startup` recorded; those units are listed below with the "
        "solver's message.",
        f"- Clocks: ideal, rail-referenced; chop {1 / run.CHOP_S / 1e3:.0f} kHz, DEM "
        f"sequence {run.SEQ_S * 1e6:.0f} us. **The on-die oscillator is budgeted in "
        "the design note and not simulated.**",
        "- Ramps: `fast10us` (0.12 V/us) and `slow100ms` (12 V/s), 2 ms hold. "
        "**In `slow100ms` the clocks are held static (chop 0, DEM state 1) during "
        "the ramp and start when the supply arrives**; a clocked 100 ms ramp is "
        "not covered. `brownout`: released 300 us, 100 ns fall to 0.30 V, 100 us, "
        "return at 0.12 V/us, 2 ms hold. These are startup checks, not the spec "
        "section 3 dip grid (no dip-window step bound).",
        f"- Averages are over {run.AVG_SEQS} whole cancellation sequences at the end "
        "of the hold (more than 1 ms after the ramp).",
        "- **Gain trim: ideal continuous gain** (not a finite code), one per corner "
        "at 27 C / 1.20 V from the `fast10us` unit, held for every temperature "
        "and supply: `E(T) = 300.15 * V(T) / V(27 C, 1.20 V) - T`. Code "
        "quantisation and saturation are not included.",
        "",
        "## Startup",
        "",
        f"Active: |I_E(Q1)| >= {run.ACTIVE_A * 1e6:g} uA and |V(a) - V(b)| <= "
        f"{LOOP_CLOSED_V * 1e3:g} mV in the final window.",
        "",
        "| waveform | units | with a result | bias active at end | not active |",
        "|---|---|---|---|---|",
    ]
    for wave in run.WAVES:
        units = {u: v for u, v in full.items() if u.group == wave}
        ran = {u: v for u, v in units.items() if v.get("ptat") is not None}
        bad = [f"{u.corner}/{u.temp}C/{u.vdd}V" for u, v in ran.items() if not active(v)]
        out.append(f"| {wave} | {len(units)} | {len(ran)} "
                   f"| {sum(active(v) for v in ran.values())} | {', '.join(bad) or 'none'} |")
    out += unfinished(out_dir, values, streams)
    dips = [v for u, v in full.items() if u.group == "brownout" and v.get("iq1_before") is not None]
    out += ["", "Brown-out detail over the units that ran: I_E(Q1) before the dip "
            f"{span([v.get('iq1_before') for v in dips], 1e6)} uA, at the 0.30 V bottom "
            f"{span([v.get('iq1_dip') for v in dips], 1e6, 4)} uA.", "",
            "## PTAT, CTAT and temperature error at every point", "",
            "Values from `fast10us`. Slope is (V(125) - V(-40)) / 165 K at that supply. "
            "`curv` is PTAT at 27 C minus the straight line through the -40 and "
            "125 C points (CTAT likewise). Headroom is min(V, VDD - V) less half "
            "the peak-to-peak ripple.", "",
            "The last two columns are the first cut's error after its own 27 C / 1.20 V "
            "trim (recorded tt values, or this campaign's reruns of the frozen netlist at "
            "`ss` and `ff`; `n/a` where neither exists) and, at +125 C, the `pt`-branch "
            "cascode's drain-source voltage `sp - pt` (mV): below about 0.1 V at 125 C "
            "the cascode no longer pins the output mirror's drain to the other two.",
            "", "Second cut:", "",
            "| corner | VDD | PTAT -40/27/125 (V) | slope (mV/K) | PTAT curv (mV) "
            "| E -40 (K) | E 27 (K) | E 125 (K) | CTAT -40/27/125 (V) "
            "| CTAT slope (mV/K) | CTAT curv (mV) | PTAT headroom (V) | CTAT headroom (V) "
            "| cascode sp-pt at 125 C (mV) |",
            "|" + "---|" * 14]
    errors, heads = [], {"ptat": [], "ctat": []}
    slopes = []
    for corner in corners:
        trim = g.get("full", "fast10us", corner, 27, 1.2).get("ptat")
        for vdd in run.SUPPLIES:
            pts = {t: g.get("full", "fast10us", corner, t, vdd) for t in run.TEMPS}
            cells, extra = [corner, f"{vdd}"], {}
            for name in ("ptat", "ctat"):
                v = [pts[t].get(name) for t in run.TEMPS]
                slope = curv = None
                if None not in v:
                    slope = (v[2] - v[0]) / 165
                    curv = v[1] - (v[0] + slope * 67)
                room = []
                for t in run.TEMPS:
                    x, pp = pts[t].get(name), pts[t].get(f"{name}_pp")
                    if x is not None and pp is not None:
                        h = min(x, vdd - x) - pp / 2
                        room.append(h)
                        heads[name].append((h, corner, t, vdd))
                extra[name] = ("/".join(fmt(x) for x in v), slope, curv,
                               min(room) if len(room) == 3 else None)
            errs = [error_k(pts[t].get("ptat"), trim, t) for t in run.TEMPS]
            errors += [(e, corner, t, vdd) for e, t in zip(errs, run.TEMPS) if e is not None]
            p, c = extra["ptat"], extra["ctat"]
            if p[1] is not None:
                slopes.append(p[1])
            cells += [p[0], fmt(p[1], 1e3), fmt(p[2], 1e3, 2)]
            cells += [fmt(e, 1, 2) for e in errs]
            cells += [c[0], fmt(c[1], 1e3), fmt(c[2], 1e3, 2), fmt(p[3]), fmt(c[3])]
            hot = pts[125]
            cells += [fmt(None if None in (hot.get("sp"), hot.get("pt"))
                          else hot["sp"] - hot["pt"], 1e3, 0)]
            out.append("| " + " | ".join(cells) + " |")

    def worst(items, key):
        if not items:
            return "n/a"
        v, corner, t, vdd = key(items)
        return f"{v:.3f} at {corner} / {t} C / {vdd} V"

    out += ["", "First cut beside it, error after its own 27 C / 1.20 V trim (K):", "",
            "| corner | VDD | E -40 (K) | E 27 (K) | E 125 (K) | source |", "|---|---|---|---|---|---|"]
    for corner in ("tt", "ss", "ff"):
        for vdd in run.SUPPLIES:
            errs = [error_k(base.get((corner, temp, vdd), {}).get("ptat"), fc_trim[corner], temp)
                    for temp in run.TEMPS]
            src = "recorded" if any(u.corner == corner for u in recorded) else "rerun"
            out.append(f"| {corner} | {vdd} | " + " | ".join(fmt(e, 1, 2) for e in errs)
                       + f" | {src} |" if fc_trim[corner] else
                       f"| {corner} | {vdd} | n/a | n/a | n/a | no 27 C / 1.20 V value |")

    out += ["", f"- Error range: {worst(errors, min)} to {worst(errors, max)} (K)",
            f"- PTAT slope: {span(slopes, 1e3)} mV/K (proposed row 5: >= "
            f"{SLOPE_MIN * 1e3:g})",
            f"- Smallest PTAT headroom: {worst(heads['ptat'], min)}; smallest CTAT "
            f"headroom: {worst(heads['ctat'], min)}; values are volts (proposed: >= {HEADROOM_V} V)",
            "- Named points at 1.08 V, PTAT at +125 C: "
            + ", ".join(f"{c} {fmt(g.get('full', 'fast10us', c, 125, 1.08).get('ptat'))}"
                        for c in corners),
            "- Named points at 1.08 V, CTAT at -40 C: "
            + ", ".join(f"{c} {fmt(g.get('full', 'fast10us', c, -40, 1.08).get('ctat'))}"
                        for c in corners),
            "", "## Signed error at tt, 1.20 V", "",
            "| T (C) | PTAT (V) | CTAT (V) | E (K) |", "|---|---|---|---|"]
    trim = g.get("full", "fast10us", "tt", 27, 1.2).get("ptat")
    for t in (-40, 0, 27, 50, 85, 125):
        v = g.get("full", "fast10us", "tt", t, 1.2)
        out.append(f"| {t} | {fmt(v.get('ptat'), 1, 4)} | {fmt(v.get('ctat'), 1, 4)} "
                   f"| {fmt(error_k(v.get('ptat'), trim, t), 1, 2)} |")

    def control(variant, t):
        if variant == "full":
            return g.get("full", "fast10us", "tt", t, 1.2)
        return g.get(variant, "ctrl", "tt", t, 1.2)

    def ctrl_error(variant, t):
        # Each die is trimmed at 27 C with its own inserted error present.
        return error_k(control(variant, t).get("ptat"), control(variant, 27).get("ptat"), t)

    def diff(a, b):
        return None if a is None or b is None else a - b

    for vos, off_v, on_v, agree_k in ((run.VOS_V, "off_vos", "on_vos", run.AGREE_K),
                                      (run.VOS5_V, "off_vos5", "on_vos5", run.AGREE5_K)):
        out += ["", f"## Inserted-offset control: {vos * 1e3:+g} mV (tt, 1.20 V)", "",
                f"`{vos * 1e3:+g} mV` in series with the core amplifier input, inside "
                "the input chopper. Each die is trimmed at 27 C with the offset present. "
                "Hand calculation, written before the runs: the loop forces "
                "`I*R1 = dVBE + Vos`, so `E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = "
                f"{run.DVBE_PER_K * 1e6:g} uV/K`, which gives {run.hand_error(vos, -40):+.2f} K "
                f"at -40 C and {run.hand_error(vos, 125):+.2f} K at +125 C. Offset-induced "
                "error = error with the offset minus error without it, same clock state. "
                f"**Agreement tolerance, set before the runs: +/-{agree_k} K.**", "",
                "| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) "
                "| within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |",
                "|" + "---|" * 9]
        for t in (-40, 125):
            hand = run.hand_error(vos, t)
            off0, off1 = ctrl_error("off", t), ctrl_error(off_v, t)
            on0, on1 = ctrl_error("full", t), ctrl_error(on_v, t)
            induced = diff(off1, off0)
            agree = "n/a" if induced is None else ("yes" if abs(induced - hand) <= agree_k else "**no**")
            out.append(f"| {t} | {hand:.2f} | {fmt(off0, 1, 2)} | {fmt(off1, 1, 2)} "
                       f"| {fmt(induced, 1, 2)} | {agree} | {fmt(on0, 1, 2)} | {fmt(on1, 1, 2)} "
                       f"| {fmt(diff(on1, on0), 1, 2)} |")
    out += ["", "## Buffer-offset and mirror-mismatch controls (tt, 1.20 V)", "",
            f"`bvos`: {run.BUF_VOS_V * 1e3:+g} mV at the PTAT buffer input. `mm`: output "
            f"mirror `M3` {run.MIRROR_MISMATCH:.0%} wider. A mirror error that is a "
            "pure current ratio is mostly removed by the 27 C gain trim, so the "
            "untrimmed shift of PTAT at 27 C is listed as well.", "",
            "| case | untrimmed PTAT shift at 27 C (mV) | induced E at -40 C (K) "
            "| induced E at 125 C (K) |", "|---|---|---|---|"]
    for label, variant, base in (
            ("buffer offset, cancellation off", "off_bvos", "off"),
            ("buffer offset, cancellation on", "on_bvos", "full"),
            ("mirror mismatch, cancellation off", "off_mm", "off"),
            ("mirror mismatch, cancellation on", "on_mm", "full")):
        shift = diff(control(variant, 27).get("ptat"), control(base, 27).get("ptat"))
        out.append(f"| {label} | {fmt(shift, 1e3, 2)} "
                   f"| {fmt(diff(ctrl_error(variant, -40), ctrl_error(base, -40)), 1, 2)} "
                   f"| {fmt(diff(ctrl_error(variant, 125), ctrl_error(base, 125)), 1, 2)} |")
    out += ["", "## Supply current, ripple and settling", "",
            "`IDD` includes core, buffers, startup and clock-driven switches, with the "
            "section 1 analog loads; it excludes the oscillator. Settling: time after "
            "the supply arrives until every later sequence mean of PTAT stays within "
            f"+/-{SETTLE_BAND_K} K of the final value (observed for "
            f"{run.SETTLE_CYCLES * run.SEQ_S * 1e6:.0f} us).", "",
            "| waveform | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) "
            "| settling (us) | units not settled |", "|" + "---|" * 7]
    for wave in run.WAVES:
        for t in run.TEMPS:
            rows = [v for u, v in full.items()
                    if u.group == wave and u.temp == t and v.get("ptat") is not None]
            settle = [settle_us(v) for v in rows]
            out.append(f"| {wave} | {t} | {span([v.get('idd') for v in rows], 1e6, 2)} "
                       f"| {span([v.get('ptat_pp') for v in rows], 1e3, 2)} "
                       f"| {span([v.get('ctat_pp') for v in rows], 1e3, 2)} "
                       f"| {span(settle, 1, 0)} | {sum(s is None for s in settle)} |")
    q = g.get("full", "fast10us", "tt", 27, 1.2)
    q25 = g.get("full", "fast10us", "tt", run.QUOTED_TEMP, 1.2)
    drift = [abs(v[f"{n}_x2"] / v[n] - 1) for v in full.values() for n in ("ptat", "idd")
             if v.get(n) and v.get(f"{n}_x2") is not None]
    out += ["", f"Quoted row 6 point (`tt`, 25 C, 1.20 V; nearest run 27 C where 25 C "
            f"is missing): **{fmt(q25.get('idd'), 1e6, 2)} uA** (27 C: "
            f"{fmt(q.get('idd'), 1e6, 2)} uA) over {run.AVG_SEQS * run.SEQ_S * 1e6:.0f} us. "
            "Largest change of a mean (PTAT or IDD) when the window is doubled, over "
            f"all full-circuit units: {'n/a' if not drift else f'{max(drift):.3%}'}."]
    out += current_table(g, fc)
    out += breakdown_table(g, fc, streams)
    out += area_table()
    out += ["", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz`; decks are regenerated by `run.py`.", ""]
    return "\n".join(out)


def unfinished(out_dir: Path, values: dict, streams: dict) -> list[str]:
    """Every unit without a result, with the solver's message."""
    rows = [(u, aborted(streams.get(u.uid, ""), out_dir, u))
            for u, v in values.items() if v.get("ptat") is None]
    out = ["", "## Units that did not finish", "",
           f"{len(rows)} of {len(values)} units have no result. A unit that stopped is "
           "not a measured failure and is not a pass; its message is the last solver "
           "diagnostic in its output.", ""]
    by_msg: dict[str, list[str]] = {}
    for u, msg in rows:
        by_msg.setdefault(msg, []).append(u.uid)
    for msg, uids in sorted(by_msg.items(), key=lambda kv: -len(kv[1])):
        out.append(f"- **{msg}** ({len(uids)}): " + ", ".join(f"`{x}`" for x in sorted(uids)[:60])
                   + (f" and {len(uids) - 60} more" if len(uids) > 60 else ""))
    return out


def current_table(g: Grid, fc: dict) -> list[str]:
    """Total VDD current of reference + core against the proposed row 6 budget."""
    rows = []
    for t in (25, 27, 125):
        v = g.get("full", "fast10us", "tt", t, 1.2)
        rows.append((t, v.get("idd"), v.get("vref")))
    i27 = next((i for t, i, _ in rows if t == 27), None)
    out = ["", "## Supply current against the budget", "",
           "`IDD` is the total into the VDD pin of the reference (`por_vref`) and the "
           "core with both buffers, startup and the section 1 analog loads, averaged over "
           f"{run.AVG_SEQS} whole cancellation sequences; the oscillator is not in the deck. "
           "The first cut's core alone drew 6.49 uA at 27 C and 8.44 uA at 125 C "
           f"({FIRST_RECORD}). The reference alone drew 5.8 to 7.4 uA over its grid "
           "(2026-12-26-pvt-spec).", "",
           "| T (C) | reference + core (uA) | vref (V) | proposed row 6 (uA) |",
           "|---|---|---|---|"]
    for t, i, vref in rows:
        out.append(f"| {t} | {fmt(i, 1e6, 2)} | {fmt(vref, 1, 3)} | {IQ_BUDGET_A * 1e6:g} |")
    out += ["", "Beside it, the other consumers of the proposed 10 uA (recorded or budgeted, "
            "not simulated here): " + "; ".join(f"{name} {i * 1e6:.2f} uA" for name, i in IQ_OTHER_A)
            + f". With the reference and core at 27 C ({"n/a" if i27 is None else f"{i27 * 1e6:.2f}"} uA) "
            "the macro exceeds row 6 before the reset path and oscillator are counted: "
            "**row 6 is not met by this design**, and no change inside this issue's "
            "scope (the core) can make the whole macro fit.", ""]
    return out


def breakdown_table(g: Grid, fc: dict, streams: dict) -> list[str]:
    """The first cut's supply-induced error at 125 C split by idealisation."""
    def e(variant, vdd, trim):
        v = g.get(variant, "fast10us", "tt", 125, vdd).get("ptat")
        return error_k(v, trim, 125)
    trim = next((v.get("ptat") for u, v in fc.items() if u.uid == "full_fast10us_tt_27_120"), None)
    first = {vdd: e("fc", vdd, trim) for vdd in (1.08, 1.2)}
    if None in first.values():
        # no rerun of the frozen core at tt: its recorded tt values
        first = {vdd: error_k(next((v.get("ptat") for u, v in fc.items()
                                    if u.uid == f"full_fast10us_tt_125_{round(vdd * 100)}"), None), trim, 125)
                 for vdd in (1.08, 1.2)}
    recorded = {1.08: -1.363, 1.2: 0.283}
    out = ["", "## First cut: the 1.08 V error at 125 C by term", "",
           f"The frozen first cut (`a72ccdf`, sha256 `{breakdown.SHA256[:12]}`) at `tt`, "
           "125 C, with the trim of its recorded 27 C / 1.20 V point "
           f"({fmt(trim, 1, 4)} V). Each variant replaces one limit by an ideal element "
           "(breakdown.py); its share is the supply-induced error it removes: "
           "[E(1.08 V) - E(1.20 V)] of the first cut minus the same difference of the "
           "variant. The loop-gain term is also read directly from the recorded residual "
           "V(a) - V(b) (`ab`), which enters the PTAT as -R2/R1 * d(ab).", "",
           "| variant | idealised | E 125 C, 1.08 V (K) | E 125 C, 1.20 V (K) | supply-induced (K) | share (K) |",
           "|---|---|---|---|---|---|"]
    shares, partial = {}, False
    for v in breakdown.VARIANTS:
        e1, e2 = e(v, 1.08, trim), e(v, 1.2, trim)
        share = mark = None
        if None not in (e1, e2, first[1.08], first[1.2]):
            share = (first[1.08] - first[1.2]) - (e1 - e2)
        elif None not in (e1, first[1.08], first[1.2]) and v != "fc":
            # without the variant's 1.20 V run, assume it leaves E(1.20 V) alone
            share, mark, partial = first[1.08] - e1, " *", True
        shares[v] = share
        out.append(f"| `{v}` | {breakdown.idealisation(v)} | {fmt(e1, 1, 2)} | {fmt(e2, 1, 2)} "
                   f"| {fmt(None if None in (e1, e2) else e1 - e2, 1, 2)} "
                   f"| {fmt(share, 1, 2)}{mark or ''} |")
    if partial:
        out.append("")
        out[-1] = ("")
        out.append("`*` only the 1.08 V unit ran; the share assumes the variant "
                   "leaves the 1.20 V error unchanged.")
    ab = {vdd: g.get("fc", "fast10us", "tt", 125, vdd).get("ab") for vdd in (1.08, 1.2)}
    if None not in ab.values():
        out += ["", f"Residual V(a) - V(b) of the first cut at 125 C: {ab[1.08] * 1e3:.3f} mV at "
                f"1.08 V and {ab[1.2] * 1e3:.3f} mV at 1.20 V; through -{RATIO:g} x d(ab) that is "
                f"{-RATIO * (ab[1.08] - ab[1.2]) * 1e3:+.3f} mV of PTAT, or "
                f"{run.T0 * -RATIO * (ab[1.08] - ab[1.2]) / (trim or 1) * 1e0:+.2f} K"
                " of supply-induced error (a positive value opposes the cascode term)."]
    known = [s for k, s in shares.items() if k != "fc" and s is not None]
    total = first[1.08] - first[1.2]
    if None not in (first[1.08], first[1.2]):
        out += ["", f"Total supply-induced error of the first cut at 125 C: {total:+.2f} K "
                f"(recorded: {recorded[1.08] - recorded[1.2]:+.2f} K); explained by the "
                f"variants that ran: {sum(known):+.2f} K over {len(known)} variants; "
                f"remainder against the total: **{total - sum(known):+.2f} K**. The shares "
                "are each measured against the unmodified first cut and need not add to "
                "the total where two limits act on the same node; the loop-gain variant "
                "did not finish." if known else
                "No variant has a result: no share is measured."]
    return out


def area_table() -> list[str]:
    out = ["", "## Area of the passive devices (not laid out)", "",
           "| | MIM (um2) | resistor bodies (um2) | MIM capacitance (pF) |", "|---|---|---|---|"]
    for label, text in (("first cut", breakdown.NETLIST.read_text()),
                        ("second cut", run.NETLIST.read_text())):
        mim, res = passive_area(text)
        out.append(f"| {label} | {mim:.0f} | {res:.0f} | {mim * MIM_F_PER_M2:.1f} |")
    out += ["", "The first cut's note put its MIM at about 18 000 um2, close to half of the "
            "proposed 0.04 mm2 for the whole macro (row 7). The MIM capacitance uses the "
            "row 7 density of 1.5 fF/um2; the resistor bodies are w x l before heads and "
            "spacing.", ""]
    return out


def write_record(out_dir: Path, record_id: str) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    values, streams = collect(out_dir)
    text = markdown(out_dir, values, record_id, streams)
    bundle.mkdir(parents=True)
    for path in sorted(out_dir.glob("**/report.json")):
        name = "-".join(path.parent.relative_to(out_dir).parts)
        (bundle / f"{name}.report.json.gz").write_bytes(
            gzip.compress(path.read_bytes(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)
