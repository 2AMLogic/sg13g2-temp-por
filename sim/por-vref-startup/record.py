"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{report,stdout}.json.gz, and
refuses to overwrite either. A unit with a missing measurement stays visible
as such; nothing here grades a result against a spec bound.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

import run

HERE = Path(__file__).resolve().parent

MEAS_RE = re.compile(r"^(\w+)\s*=\s*([-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?)(?:\s|$)")


def parse(text: str) -> dict:
    """Measurement name -> value from one unit's ngspice stdout."""
    found = {}
    for line in text.splitlines():
        match = MEAS_RE.match(line)
        if match:
            found[match.group(1)] = float(match.group(2))
    return found


def collect(out_dir: Path) -> tuple[dict, dict, dict, dict]:
    """(klt report, {(variant, kind): {(corner, temp, vdd): values}}, stdout by id,
    report entries of the units whose status is not ``pass``).

    Only a unit the report marks ``pass`` is read as a result. A unit that
    ran and failed keeps its transcript (it is in the bundle) but no value.
    """
    report = json.loads((out_dir / "report.json").read_text())
    entries = {unit["id"]: unit for unit in report.get("units", [])}
    results, streams, unfinished = {}, {}, {}
    for uid, variant, kind, corner, temp, vdd in run.units():
        path = out_dir / "artifacts" / uid / "stdout.bin"
        data = path.read_bytes() if path.is_file() else b""
        streams[uid] = data.decode("utf-8", errors="replace")
        entry = entries.get(uid)
        if entry is not None and entry.get("status") != "pass":
            unfinished[uid] = entry
        values = {} if uid in unfinished else parse(streams[uid])
        results.setdefault((variant, kind), {})[(corner.name, temp, vdd)] = values
    return report, results, streams, unfinished


def fmt(value, scale: float = 1.0, digits: int = 3) -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def has_active_current(v: dict) -> bool:
    ic1 = v.get("ic1_end")
    return ic1 is not None and ic1 >= run.ACTIVE_IC_A


def has_started(v: dict, vref_dc: float | None) -> bool:
    """Q1 current at or above the threshold and vref within tolerance of DC."""
    vref = v.get("vref_end")
    if vref is None or not vref_dc:
        return False
    return has_active_current(v) and abs(vref / vref_dc - 1) <= run.TOLERANCE


def dc_reference(dc: dict, corner: str, temp: int, vdd: float) -> float | None:
    return dc[(corner, temp, None)].get(f"vref_{round(vdd * 100)}")


def lowest_in_tolerance(out_max) -> str:
    """Text for the lowest swept supply that stays within tolerance."""
    if out_max is None:
        return "n/a"
    if out_max >= run.DC_TOP - run.DC_STEP / 2:
        return "none"
    if out_max < run.DC_BOTTOM:
        return f"<= {run.DC_BOTTOM:.3f}"
    return f"{out_max + run.DC_STEP:.3f}"


def span(rows: list[float]) -> str:
    return f"{min(rows):.3f} to {max(rows):.3f}" if rows else "n/a"


def unfinished_lines(unfinished: dict) -> list[str]:
    """The record section for units that ran without the engine exiting 0."""
    if not unfinished:
        return []
    groups: dict[str, list[str]] = {}
    for uid, entry in unfinished.items():
        codes = ", ".join(d.get("code", "?") for d in entry.get("diagnostics", []))
        label = f"{entry.get('status')} ({codes or 'no diagnostic'})"
        if entry.get("exit_code") is not None:
            label += f", exit {entry['exit_code']}"
        groups.setdefault(label, []).append(uid)
    out = ["", "## Ran without finishing", "",
           "These units have a report entry whose status is not `pass`. Their "
           "partial output is kept in the bundle and is **not** read as a result "
           "in any table above. The report's per-unit `diagnostics` contain any "
           "captured engine messages and output tails.", ""]
    for label, ids in sorted(groups.items()):
        out.append(f"- Units with {label} ({len(ids)})")
        out.extend(f"  - `{uid}`" for uid in sorted(ids))
    return out


def cold_lines(results: dict, dc: dict) -> list[str]:
    """I_C(Q1) at the coldest temperature near the end of each hold, per corner."""
    cold = min(run.TEMPS)
    supplies = " / ".join(f"{v:g}" for v in run.SUPPLIES)
    out = ["", f"At {cold} C, per corner: I_C(Q1) at the end of the hold in uA, at "
            f"VDD {supplies} V. `not started` marks a point that missed the startup "
            "criterion. `n/a` marks a point with no result.", "",
            "| corner | " + " | ".join(run.RAMPS) + " |",
            "|---|" + "---|" * len(run.RAMPS)]
    for corner in run.resolve_corners([run.CORNER_SET]):
        cells = []
        for kind in run.RAMPS:
            units = results[("full", kind)]
            parts = []
            for vdd in run.SUPPLIES:
                v = units.get((corner.name, cold, vdd))
                if not v or v.get("ic1_end") is None:
                    parts.append("n/a")
                else:
                    started = has_started(v, dc_reference(dc, corner.name, cold, vdd))
                    parts.append(f"{v['ic1_end'] * 1e6:.3f}" + ("" if started else " (not started)"))
            cells.append(" / ".join(parts))
        out.append(f"| {corner.name} | " + " | ".join(cells) + " |")
    return out


def fleet_lines(report: dict) -> list[str]:
    """The fleet job a batch report came from; nothing for a local run."""
    remote = (report.get("environment") or {}).get("remote") or {}
    if not remote.get("job_id"):
        return []
    return [f"- Fleet job `{remote['job_id']}` on `{remote.get('instance_type')}` "
            f"({remote.get('capacity') or 'spot'}), worker pool "
            f"{report['environment'].get('max_workers')}, job state "
            f"`{remote.get('state')}` after {remote.get('elapsed_seconds')} s"]


def markdown(report: dict, results: dict, record_id: str, unfinished: dict) -> str:
    dc = results[("full", "dc")]
    out = [f"# Record {record_id}: por_vref startup and DC characterization", ""]
    netlist_sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    total = sum(len(units) for units in results.values())
    ran = sum(bool(v) for units in results.values() for v in units.values())
    if ran < total:
        missing = ("Every `n/a` and row absent from a table was **not run**, "
                   "not failed." if not unfinished else
                   "Every `n/a` and row absent from a table was **not run**, or ran "
                   "without the engine exiting 0 (see \"Ran without finishing\"); "
                   "neither is a measured failure.")
        out += [f"> **PARTIAL RECORD: {ran} of {total} units have results.** {missing} "
                "Counts below cover only the units that ran.", ""]
    out += [
        "Characterization against **proposed** spec rows; no pass/fail verdict.",
        "Schematic-level, typical mismatch (none sampled), no layout parasitics.",
        "",
        f"- DUT netlist: `design/por_vref.spice`, sha256 `{netlist_sha}`",
        f"- Corner set: `{run.CORNER_SET}` (the spec section 4 nine corners); "
        f"temperatures {run.TEMPS} C",
        f"- Simulator: ngspice, `klt sim` deck-list request, backend "
        f"`{report.get('backend', 'unknown')}` (one deck per unit)",
        *fleet_lines(report),
        "- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` "
        "or forced bias. Ramps: 0 V to 1.08 / 1.20 / 1.32 V in 100 ms (then "
        "held 100 ms) and in 10 us (then held 90 us).",
        "",
        "## Criteria",
        "",
        f"- **Active current**: Q1 collector current >= {run.ACTIVE_IC_A * 1e6:g} uA.",
        "- **Nominal reference**: the DC `v(vref)` at VDD = 1.2 V, same corner and "
        "temperature.",
        f"- **DC sweep tolerance**: +/-{run.TOLERANCE:.0%} of that nominal.",
        "- **Started**: at the end of the hold, active current AND `v(vref)` within "
        f"+/-{run.TOLERANCE:.0%} of the DC value at the same supply.",
        "",
        "## Startup, full circuit",
        "",
    ]
    for kind in run.RAMPS:
        units = {k: v for k, v in results[("full", kind)].items() if v}
        ok = [key for key, v in units.items() if has_started(v, dc_reference(dc, *key))]
        bad = sorted(set(units) - set(ok))
        out.append(f"- `{kind}`: **{len(ok)} of {len(units)}** points started."
                   + (" Not started: " + "; ".join(
                       f"{c}/{t}C/{s}V" for c, t, s in bad) if bad else ""))
    out += ["", "Ranges over the units that ran:", "",
            "| ramp | T (C) | I_C(Q1) end (uA) | vref end (V) | vref peak (V) "
            "| supply at activation (V) | IDD end (uA) |",
            "|---|---|---|---|---|---|---|"]
    for kind, (tramp, _, _) in run.RAMPS.items():
        units = results[("full", kind)]
        for temp in run.TEMPS:
            rows = [(k, v) for k, v in units.items() if k[1] == temp]

            def col(name, scale=1.0):
                return span([v[name] * scale for _, v in rows if v.get(name) is not None])

            vact = [min(k[2], k[2] * v["t_active"] / tramp)
                    for k, v in rows if v.get("t_active") is not None]
            out.append(f"| {kind} | {temp} | {col('ic1_end', 1e6)} | {col('vref_end')} "
                       f"| {col('vref_peak')} | {span(vact)} | {col('idd_end', -1e6)} |")
    out += cold_lines(results, dc)
    out += [
        "",
        "`vref peak` is the largest value during the ramp and hold: the startup "
        "switch pulls the mirror gate low, so the output overshoots before the "
        "amplifier takes over.",
        "",
        "## Negative controls (same discharged start)",
        "",
        "`nostartup` removes " + ", ".join(f"`{n[1:]}`" for n in run.STARTUP)
        + ". `disabled` keeps every device and adds 1 ohm from the mirror gate "
        "`vg` to `vdd` (the startup switch then drives that short, so IDD is "
        "large).",
        "",
        "| variant | ramp | points | points active | points started | max I_C(Q1) end (uA) "
        "| max vref end (V) |",
        "|---|---|---|---|---|---|---|",
    ]
    for variant in ("nostartup", "disabled"):
        for kind in run.RAMPS:
            units = {k: v for k, v in results[(variant, kind)].items() if v}
            ic = [v["ic1_end"] for v in units.values() if v.get("ic1_end") is not None]
            vr = [v["vref_end"] for v in units.values() if v.get("vref_end") is not None]
            active = sum(has_active_current(v) for v in units.values())
            started = sum(has_started(v, dc_reference(dc, *key)) for key, v in units.items())
            out.append(f"| {variant} | {kind} | {len(units)} "
                       f"| {active} | {started} | {fmt(max(ic, default=None), 1e6, 6)} "
                       f"| {fmt(max(vr, default=None), 1.0, 4)} |")
    out += [
        "",
        "## DC: reference against supply and temperature",
        "",
        f"DC sweep {run.DC_TOP} V down to {run.DC_BOTTOM} V in "
        f"{run.DC_STEP * 1000:g} mV steps. This is a continuation from a biased "
        "point, so it shows where an already-started reference holds, not "
        "whether it starts.",
        "",
        "| corner | T (C) | vref 0.92 V | vref 1.08 V | vref 1.2 V (nominal) "
        "| vref 1.32 V | lowest VDD in tolerance (V) |",
        "|---|---|---|---|---|---|---|",
    ]
    for (corner, temp, _), v in dc.items():
        if not v:
            continue
        out.append(f"| {corner} | {temp} | {fmt(v.get('vref_92'), 1, 4)} "
                   f"| {fmt(v.get('vref_108'), 1, 4)} | {fmt(v.get('vref_120'), 1, 4)} "
                   f"| {fmt(v.get('vref_132'), 1, 4)} "
                   f"| {lowest_in_tolerance(v.get('vdd_out_max'))} |")
    hot_ramp = "slow100ms"
    ramp_ms = run.RAMPS[hot_ramp][0] * 1000
    sample_ms = run.hold_sample_time(hot_ramp) * 1000
    out += [
        "",
        "## VBE and junction current at +125 C",
        "",
        f"Model card validity floor: VBE = {run.VBE_FLOOR_V} V. **A value marked "
        "EXTRAPOLATION lies below it, and every result that depends on that "
        "junction at that corner is an extrapolation of the model.** Values were "
        f"sampled at {sample_ms:g} ms from ramp start, during the hold after the "
        f"rail reached 1.20 V at {ramp_ms:g} ms.",
        "",
        "| corner | VBE Q1 (V) | I_C Q1 (uA) | VBE Q2 (V) | I_C Q2 (uA) |",
        "|---|---|---|---|---|",
    ]

    def vbe(x):
        mark = "" if x is None or x >= run.VBE_FLOOR_V else " EXTRAPOLATION"
        return fmt(x) + mark

    for (corner, temp, vdd), v in results[("full", hot_ramp)].items():
        if temp == 125 and vdd == 1.2 and v:
            out.append(f"| {corner} | {vbe(v.get('vbe_q1'))} | {fmt(v.get('ic1_end'), 1e6)} "
                       f"| {vbe(v.get('vbe_q2'))} | {fmt(v.get('ic2_end'), 1e6)} |")
    out += ["", "## Run status", "",
            "| variant | bench | units | units with a value missing |", "|---|---|---|---|"]
    for (variant, kind), units in results.items():
        names = set().union(*units.values()) if units else set()
        short = sum(1 for v in units.values() if not v or set(v) != names)
        out.append(f"| {variant} | {kind} | {len(units)} | {short} |")
    out += unfinished_lines(unfinished)
    out += ["", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz` and the `klt sim` report (deck hashes, "
            f"job id) in `{record_id}/report.json.gz`. Decks are regenerated from "
            "`run.py`.", ""]
    return "\n".join(out)


def write_record(out_dir: Path, record_id: str) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    report, results, streams, unfinished = collect(out_dir)
    text = markdown(report, results, record_id, unfinished)
    bundle.mkdir(parents=True)
    (bundle / "report.json.gz").write_bytes(
        gzip.compress((out_dir / "report.json").read_bytes(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)
