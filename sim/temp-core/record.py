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

import run
from harness.measurements import read_measurements

HERE = Path(__file__).resolve().parent
SETTLE_BAND_K = 0.3          # sequence mean within this of the final value
LOOP_CLOSED_V = 5e-3         # |V(a) - V(b)| that counts as a closed loop
HEADROOM_V = 0.10
SLOPE_MIN = 1.0e-3

parse = functools.partial(read_measurements, prefix="m_")


def completed(text: str, u: run.Unit) -> bool:
    """Whether the transient reached its stop time. An aborted ngspice run still
    evaluates every `meas`, over a truncated window, and prints zeros."""
    match = re.search(r"^m_ptat\s*=.*\bto=\s*(\S+)", text, re.M)
    return bool(match) and float(match.group(1)) >= run.stop_time(u.wave, u.vdd) * (1 - 1e-6)


def find_stdout(out_dir: Path, u: run.Unit) -> bytes:
    path = out_dir / u.group / "artifacts" / u.uid / "stdout.bin"
    return path.read_bytes() if path.is_file() else b""


def find_stderr(out_dir: Path, u: run.Unit) -> bytes:
    """One unit's ngspice stderr; the report's diagnostics for it when the
    file is empty (a unit killed at its time limit writes nothing there)."""
    path = out_dir / u.group / "artifacts" / u.uid / "stderr.bin"
    text = path.read_bytes() if path.is_file() else b""
    if text.strip():
        return text
    report = out_dir / u.group / "report.json"
    if not report.is_file():
        return b""
    for entry in json.loads(report.read_text() or "{}").get("units", []):
        if entry.get("id") == u.uid:
            return "\n".join(d.get("message", "") for d in entry.get("diagnostics", [])).encode()
    return b""


#: what an ngspice stderr or a unit's diagnostics say when it stopped early
ABORT_RE = re.compile(r"timestep too small|aborted|error|did not complete|killed|timed out", re.I)


def solver_message(stderr: str) -> str:
    """The first line of one unit's ngspice stderr that says why it stopped."""
    line = next((ln.strip() for ln in stderr.splitlines() if ABORT_RE.search(ln)), "")
    return line or "no solver message in stderr"


def unfinished(out_dir: Path, u: run.Unit) -> tuple[str, str]:
    """(state, solver message) of a unit without a result, from the last
    solver attempt that produced a stdout."""
    directory = None
    for attempt in range(len(run.SOLVERS)):
        candidate = out_dir / f"retry{attempt}" if attempt else out_dir
        if find_stdout(candidate, u):
            directory = candidate
    if directory is None:
        return "not run", "-"
    stderr = find_stderr(directory, u).decode("utf-8", errors="replace")
    return "ran, did not finish", solver_message(stderr)


def collect(out_dir: Path, campaign: list[run.Unit] | None = None) -> tuple[dict, dict]:
    """({unit: values}, {unit id: raw stdout}) over ``campaign``, the nine-corner
    grid by default. Takes the first solver attempt whose transient reached its
    stop time; a unit with none has no values. The key "attempt" is the index
    into run.SOLVERS that produced them."""
    values, streams = {}, {}
    for u in run.units() if campaign is None else campaign:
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


def needed_controls(values: dict) -> list[tuple[run.Unit, int]]:
    """(nominal-clock unit, solver attempt) pairs a sweep needs so that every
    frequency shift compares two runs on one solver setting."""
    nominal = {u.temp: (u, v) for u, v in values.items() if u.chop_s == run.CHOP_S}
    need = []
    for u, v in values.items():
        ref, ref_v = nominal.get(u.temp, (None, {}))
        if ("attempt" in v and "attempt" in ref_v and v["attempt"] != ref_v["attempt"]
                and (ref, v["attempt"]) not in need):
            need.append((ref, v["attempt"]))
    return need


def collect_controls(out_dir: Path, values: dict) -> tuple[dict, dict]:
    """({(temp, attempt): values}, {stream name: raw stdout}) of the matched
    nominal-clock controls under ``out_dir``/control<attempt>."""
    controls, streams = {}, {}
    for u, attempt in needed_controls(values):
        text = find_stdout(out_dir / f"control{attempt}", u).decode("utf-8", errors="replace")
        if not text:
            continue
        streams[f"control{attempt}/{u.uid}"] = text
        if completed(text, u):
            controls[u.temp, attempt] = parse(text)
    return controls, streams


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


def diff(a, b):
    return None if a is None or b is None else a - b


def active(v: dict) -> bool:
    return (v.get("iq1") is not None and v["iq1"] >= run.ACTIVE_A
            and abs(v.get("ab", 1.0)) <= LOOP_CLOSED_V)


def settle_us(v: dict, chop_s: float = run.CHOP_S) -> float | None:
    """Time after the supply settles until every later sequence mean of PTAT
    stays within SETTLE_BAND_K of the final window (None: not within the
    observed sequences), in sequences of the unit's own chop period."""
    cycles = [v.get(f"cyc{k}") for k in range(run.SETTLE_CYCLES)]
    final = v.get("ptat")
    if final is None or None in cycles:
        return None
    band = SETTLE_BAND_K * final / run.T0
    last_bad = max((k for k, c in enumerate(cycles) if abs(c - final) > band), default=-1)
    if last_bad == run.SETTLE_CYCLES - 1:
        return None
    return (last_bad + 1) * 3 * chop_s * 1e6


class Grid:
    def __init__(self, values: dict):
        self.by = {(u.variant, u.wave, u.corner, u.temp, u.vdd, u.chop_s): v
                   for u, v in values.items()}

    def get(self, variant, wave, corner, temp, vdd, chop_s=run.CHOP_S) -> dict:
        return self.by.get((variant, wave, corner, temp, vdd, chop_s), {})


def markdown(out_dir: Path, values: dict, record_id: str) -> str:
    g = Grid(values)
    corners = [c.name for c in run.resolve_corners([run.CORNER_SET])]
    full = {u: v for u, v in values.items() if u.variant == "full"}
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
        f"- Corner set `{run.CORNER_SET}` (spec section 4 nine corners); temperatures "
        f"{list(run.TEMPS)} C; supplies {list(run.SUPPLIES)} V",
        "- `klt sim` deck-list runs and backend: " + ("; ".join(jobs) or "none"),
        "- Start state: transient `uic` from 0 V; no `.ic`, `.nodeset` or forced "
        "bias. Solver options, tried in order until the transient finishes (the "
        "`pnpMPA` model otherwise aborts with \"timestep too small\"); units "
        "finished per setting: " + "; ".join(
            f"`{o}`: {sum(v.get('attempt') == k for v in values.values())}"
            for k, o in enumerate(run.SOLVERS)) + ".",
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
    dips = [v for u, v in full.items() if u.group == "brownout" and v.get("iq1_before") is not None]
    out += ["", "Brown-out detail over the units that ran: I_E(Q1) before the dip "
            f"{span([v.get('iq1_before') for v in dips], 1e6)} uA, at the 0.30 V bottom "
            f"{span([v.get('iq1_dip') for v in dips], 1e6, 4)} uA.", "",
            "## PTAT, CTAT and temperature error at every point", "",
            "Values from `fast10us`. Slope is (V(125) - V(-40)) / 165 K at that supply. "
            "`curv` is PTAT at 27 C minus the straight line through the -40 and "
            "125 C points (CTAT likewise). Headroom is min(V, VDD - V) less half "
            "the peak-to-peak ripple.", "",
            "| corner | VDD | PTAT -40/27/125 (V) | slope (mV/K) | PTAT curv (mV) "
            "| E -40 (K) | E 27 (K) | E 125 (K) | CTAT -40/27/125 (V) "
            "| CTAT slope (mV/K) | CTAT curv (mV) | PTAT headroom (V) | CTAT headroom (V) |",
            "|" + "---|" * 13]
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
            out.append("| " + " | ".join(cells) + " |")

    def worst(items, key):
        if not items:
            return "n/a"
        v, corner, t, vdd = key(items)
        return f"{v:.3f} at {corner} / {t} C / {vdd} V"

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

    out += ["", "## Inserted-offset control (tt, 1.20 V)", "",
            f"`{run.VOS_V * 1e3:+g} mV` in series with the core amplifier input, inside "
            "the input chopper. Each die is trimmed at 27 C with the offset present. "
            "Hand calculation: the loop forces `I*R1 = dVBE + Vos`, so "
            "`E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = "
            f"{run.DVBE_PER_K * 1e6:g} uV/K`. Offset-induced error = error with the "
            "offset minus error without it, same clock state. "
            f"**Agreement tolerance, set before the runs: +/-{run.AGREE_K} K.**", "",
            "| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) "
            "| within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |",
            "|" + "---|" * 9]

    for t in (-40, 125):
        hand = run.hand_error(run.VOS_V, t)
        off0, off1 = ctrl_error("off", t), ctrl_error("off_vos", t)
        on0, on1 = ctrl_error("full", t), ctrl_error("on_vos", t)
        induced = diff(off1, off0)
        agree = "n/a" if induced is None else ("yes" if abs(induced - hand) <= run.AGREE_K else "**no**")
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
            rows = [(u, v) for u, v in full.items()
                    if u.group == wave and u.temp == t and v.get("ptat") is not None]
            settle = [settle_us(v, u.chop_s) for u, v in rows]
            out.append(f"| {wave} | {t} | {span([v.get('idd') for _, v in rows], 1e6, 2)} "
                       f"| {span([v.get('ptat_pp') for _, v in rows], 1e3, 2)} "
                       f"| {span([v.get('ctat_pp') for _, v in rows], 1e3, 2)} "
                       f"| {span(settle, 1, 0)} | {sum(s is None for s in settle)} |")
    q = g.get("full", "fast10us", "tt", 27, 1.2)
    drift = [abs(v[f"{n}_x2"] / v[n] - 1) for v in full.values() for n in ("ptat", "idd")
             if v.get(n) and v.get(f"{n}_x2") is not None]
    out += ["", f"Nearest run to the row 6 quoted point (`tt`, 27 C rather than 25 C, "
            f"1.20 V): **{fmt(q.get('idd'), 1e6, 2)} uA** over "
            f"{run.AVG_SEQS * run.SEQ_S * 1e6:.0f} us. Largest change of a mean (PTAT "
            f"or IDD) when the window is doubled, over all full-circuit units: "
            f"{'n/a' if not drift else f'{max(drift):.3%}'}.",
            "", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz`; decks are regenerated by `run.py`.", ""]
    return "\n".join(out)


BASELINE = HERE / "records" / "2026-12-25-tt-local"   # nominal-clock tt, 1.20 V run


def baseline_values() -> dict:
    """{temp: values} of the nominal-clock `fast10us` tt, 1.20 V units in the
    baseline record's stdout bundle; empty if that bundle is not there."""
    path = BASELINE / "stdout.json.gz"
    if not path.is_file():
        return {}
    streams = json.loads(gzip.decompress(path.read_bytes()))
    out = {}
    for t in run.TEMPS:
        uid = run.unit("fast10us", "full", "fast10us", "tt", t, 1.2).uid
        if uid in streams:
            out[t] = parse(streams[uid])
    return out


def sweep_markdown(out_dir: Path, values: dict, record_id: str) -> str:
    """The ideal-clock frequency sweep (issue #89): half, nominal and twice the
    chop frequency side by side at each temperature, one nominal-clock trim."""
    chops, k = run.SWEEP_CHOPS, run.SWEEP_CHOPS.index(run.CHOP_S)
    hz = {c: 1 / c / 1e3 for c in chops}
    names = {c: ("half" if c > run.CHOP_S else "twice" if c < run.CHOP_S else "nominal")
             for c in chops}
    by = {(u.chop_s, u.temp): v for u, v in values.items()}
    done = [u for u, v in values.items() if v.get("ptat") is not None]
    out = [f"# Record {record_id}: ptat_ctat_core at half, nominal and twice the chop frequency", ""]
    if len(done) < len(values):
        out += [f"> **PARTIAL RECORD: {len(done)} of {len(values)} units have results.** "
                "`n/a` means no result (not run, or the run did not finish), not a "
                "measured failure. Units without a result are listed below.", ""]
    note = out_dir / "NOTE.md"
    if note.is_file():
        out += [note.read_text().rstrip(), ""]
    sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    jobs = []
    for path in sorted(out_dir.glob("**/report.json")):
        report = json.loads(path.read_text() or "{}")
        jobs.append(f"{path.parent.relative_to(out_dir)}: `{report.get('backend', 'unknown')}`")
    if all(by.get((run.CHOP_S, t), {}).get("ptat") is not None for t in run.TEMPS):
        provenance = ("nominal is rerun in the same job as half and twice, so all "
                      "three columns describe one run.")
    else:
        provenance = ("nominal is submitted in the same job as half and twice, but "
                      "not every nominal unit has a result: a nominal cell marked `*` "
                      f"is borrowed from `{BASELINE.name}` and is not from this run.")
    out += [
        "A comparison, not a spec check: no unit is graded and no bound is applied.",
        "Schematic level, `fast10us` ramp (0.12 V/us, 2 ms hold), `tt`, 1.20 V. "
        "**Junction (`pnpMPA`) mismatch is not modelled**, no device mismatch is "
        "sampled, and there are no layout parasitics.",
        "",
        f"- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `{sha}`",
        f"- Temperatures {list(run.TEMPS)} C; {provenance}",
        "- `klt sim` deck-list runs and backend: " + ("; ".join(jobs) or "none"),
        "- Solver options, tried in order until the transient finishes; units "
        "finished per setting: " + "; ".join(
            f"`{o}`: {sum(v.get('attempt') == i for v in values.values())}"
            for i, o in enumerate(run.SOLVERS)) + ".",
        "",
        "| clock | chop frequency | chop period (us) | cancellation sequence (us) "
        "| step cap (ns) | averaging window (us) | settling observed for (us) |",
        "|---|---|---|---|---|---|---|"]
    for c in chops:
        seq = 3 * c
        out.append(f"| {names[c]} | {hz[c]:.0f} kHz | {c * 1e6:g} | {seq * 1e6:g} "
                   f"| {c / 10 * 1e9:.7g} | {run.AVG_SEQS * seq * 1e6:g} "
                   f"| {run.SETTLE_CYCLES * seq * 1e6:g} |")
    trim = by.get((run.CHOP_S, 27), {}).get("ptat")
    base = baseline_values()
    record = BASELINE.parent / f"{BASELINE.name}.md"
    same = bool(base) and record.is_file() and sha in record.read_text()
    trim_from = "this run"
    if trim is None and same:
        # The baseline is this netlist on this waveform at the nominal clock,
        # so its 27 C PTAT is the nominal-clock trim when the rerun has none.
        trim, trim_from = base.get(27, {}).get("ptat"), f"`{BASELINE.name}`, whose record " \
            "states this netlist sha256 (the rerun's nominal-clock 27 C unit has no result)"
    out += [
        "",
        f"Ideal, rail-referenced clocks; the three DEM rotation phases scale with "
        f"the chop period, the {run.EDGE_S * 1e9:g} ns edges do not. Averages are over "
        f"{run.AVG_SEQS} whole cancellation sequences at each clock, at the end of "
        "the hold.",
        "",
        "## PTAT error and CTAT at each temperature",
        "",
        f"**Gain trim: the nominal-clock ({hz[run.CHOP_S]:.0f} kHz) 27 C PTAT, "
        f"`{fmt(trim, 1, 4)} V` from {trim_from}, held at every "
        "frequency**: `E(T) = 300.15 * V(T) / V_nom(27 C) - T`. Redoing the trim at "
        "each frequency would make the 27 C error zero by construction, so the "
        "nominal column's 27 C error is the reference. *E shift* is the error at "
        "that frequency less the nominal-clock error at the same temperature; "
        "*CTAT shift* is the same difference in mV. The spec defines no `CTAT` "
        "temperature error, so `CTAT` is given as a voltage.",
        "",
        "| T (C) | PTAT half / nominal / twice (V) | E half / nominal / twice (K) "
        "| E shift half / twice (K) | CTAT half / nominal / twice (V) "
        "| CTAT shift half / twice (mV) |",
        "|---|---|---|---|---|---|"]

    borrowed = set()
    controls, _ = collect_controls(out_dir, values)
    attempts = {(u.chop_s, u.temp): v.get("attempt") for u, v in values.items()}
    notes = []

    def shifts(pt, e, ct, t):
        """The E and CTAT shift cells. A frequency whose unit ran on another
        solver setting than the nominal-clock one is compared with the matched
        control, or not at all."""
        cells_e, cells_ct = [], []
        for i, c in enumerate(chops):
            if i == k:
                continue
            own, ref = attempts.get((c, t)), attempts.get((run.CHOP_S, t))
            ref_e, ref_ct, mark = e[k], ct[k], ""
            if own is not None and ref is not None and own != ref:
                control = controls.get((t, own), {})
                ref_e = error_k(control.get("ptat"), trim, t)
                ref_ct = control.get("ctat")
                mark = "†" * (len(notes) + 1)
                result = ("has no result, so no shift is stated" if ref_e is None else
                          f"gives PTAT `{control['ptat']:.6f} V` and CTAT "
                          f"`{fmt(ref_ct, 1, 6)} V`")
                notes.append(f"{mark} {t} C, {names[c]}: the {hz[c]:.0f} kHz unit ran on "
                             f"`{run.SOLVERS[own]}`, the nominal column on "
                             f"`{run.SOLVERS[ref]}`. Both shifts are taken against a "
                             f"matched control, the {hz[run.CHOP_S]:.0f} kHz unit rerun "
                             f"on `{run.SOLVERS[own]}`, which {result}.")
            cells_e.append(fmt(diff(e[i], ref_e), 1, 2) + mark)
            cells_ct.append(fmt(diff(ct[i], ref_ct), 1e3, 2) + mark)
        return "/".join(cells_e), "/".join(cells_ct)

    def column(c, t, name):
        """One cell; the nominal column may borrow the baseline's value."""
        x = by.get((c, t), {}).get(name)
        if x is None and c == run.CHOP_S and same:
            x = base.get(t, {}).get(name)
            if x is not None:
                borrowed.add((t, name))
        return x

    def cells(items, t, name, digits):
        return "/".join(fmt(x, 1, digits) + ("*" if i == k and (t, name) in borrowed else "")
                       for i, x in enumerate(items))

    for t in run.TEMPS:
        pt = [column(c, t, "ptat") for c in chops]
        ct = [column(c, t, "ctat") for c in chops]
        e = [error_k(x, trim, t) for x in pt]
        e_shift, ct_shift = shifts(pt, e, ct, t)
        out.append(f"| {t} | {cells(pt, t, 'ptat', 4)} | {cells(e, t, 'ptat', 2)} "
                   f"| {e_shift} | {cells(ct, t, 'ctat', 4)} | {ct_shift} |")
    for note_line in notes:
        out += ["", note_line]
    if borrowed:
        out += ["", f"`*` nominal-clock value from `{BASELINE.name}`, the rerun having none."]
    if base:
        out += ["", f"Nominal rerun against `{BASELINE.name}` (its record "
                + ("states" if same else "does not state") + " this netlist sha256):", "",
                "| T (C) | PTAT rerun (V) | PTAT baseline (V) | difference (mV) "
                "| CTAT rerun (V) | CTAT baseline (V) | difference (mV) |",
                "|---|---|---|---|---|---|---|"]
        for t in run.TEMPS:
            b, n = base.get(t, {}), by.get((run.CHOP_S, t), {})
            out.append(f"| {t} | {fmt(n.get('ptat'), 1, 4)} | {fmt(b.get('ptat'), 1, 4)} "
                       f"| {fmt(diff(n.get('ptat'), b.get('ptat')), 1e3, 2)} "
                       f"| {fmt(n.get('ctat'), 1, 4)} | {fmt(b.get('ctat'), 1, 4)} "
                       f"| {fmt(diff(n.get('ctat'), b.get('ctat')), 1e3, 2)} |")
    missing = [u for u, v in values.items() if v.get("ptat") is None]
    out += ["", "## Units without a result", "",
            "A unit that did not finish is named with its solver message and is "
            "not a pass." if missing else "Every unit finished.", ""]
    if missing:
        out += ["| unit | state | solver message |", "|---|---|---|"]
        for u in missing:
            state, message = unfinished(out_dir, u)
            quoted = f"`{message}`" if message != "-" else "-"
            out.append(f"| `{u.uid}` | {state} | {quoted} |")
    out += ["", "## Supply current, ripple and settling", "",
            "| clock | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) "
            "| settling (us) |", "|---|---|---|---|---|---|"]
    for c in chops:
        for t in run.TEMPS:
            w = by.get((c, t), {})
            out.append(f"| {names[c]} | {t} | {fmt(w.get('idd'), 1e6, 2)} "
                       f"| {fmt(w.get('ptat_pp'), 1e3, 2)} | {fmt(w.get('ctat_pp'), 1e3, 2)} "
                       f"| {fmt(settle_us(w, c), 1, 0)} |")
    out += ["", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz`; decks are regenerated by `run.py`.", ""]
    return "\n".join(out)


def append(out_dir: Path, record_id: str, text: str, streams: dict) -> None:
    """Write records/<ID>.md plus records/<ID>/{<group>.report.json,stdout.json}.gz
    and refuse to overwrite either."""
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    bundle.mkdir(parents=True)
    for path in sorted(out_dir.glob("**/report.json")):
        name = "-".join(path.parent.relative_to(out_dir).parts)
        (bundle / f"{name}.report.json.gz").write_bytes(
            gzip.compress(path.read_bytes(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)


def write_record(out_dir: Path, record_id: str) -> None:
    values, streams = collect(out_dir)
    append(out_dir, record_id, markdown(out_dir, values, record_id), streams)


def write_sweep_record(out_dir: Path, record_id: str) -> None:
    values, streams = collect(out_dir, run.sweep_units())
    streams.update(collect_controls(out_dir, values)[1])
    append(out_dir, record_id, sweep_markdown(out_dir, values, record_id), streams)
