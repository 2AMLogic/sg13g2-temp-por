"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{report,stdout,stderr}.json.gz, and
refuses to overwrite either. A unit with a missing measurement stays visible
as such; nothing here grades a result against a spec bound. Given an earlier
record id, the record also says what it supersedes and by how much the two
differ on the units that have results in both.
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
ABORT_RE = re.compile(r"timestep too small|singular matrix|could not converge|no convergence",
                      re.IGNORECASE)


def parse(text: str) -> dict:
    """Measurement name -> value from one unit's ngspice stdout."""
    found = {}
    for line in text.splitlines():
        match = MEAS_RE.match(line)
        if match:
            found[match.group(1)] = float(match.group(2))
    return found


def read_text(directory: Path, uid: str, name: str) -> str:
    """One unit's ``stdout.bin`` or ``stderr.bin`` under a run directory."""
    path = directory / "artifacts" / uid / name
    return path.read_bytes().decode("utf-8", errors="replace") if path.is_file() else ""


def read_results(streams: dict, entries: dict) -> tuple[dict, dict]:
    """({(variant, kind): {(corner, temp, vdd): values}}, {id: non-``pass`` entry}).

    Only a unit the report marks ``pass`` is read as a result. A unit that
    ran and failed keeps its transcript (it is in the bundle) but no value.
    """
    results, unfinished = {}, {}
    for uid, variant, kind, corner, temp, vdd in run.units():
        entry = entries.get(uid)
        if entry is not None and entry.get("status") != "pass":
            unfinished[uid] = entry
        values = {} if uid in unfinished else parse(streams.get(uid, ""))
        results.setdefault((variant, kind), {})[(corner.name, temp, vdd)] = values
    return results, unfinished


def report_attempt(path: Path) -> int:
    """The solver attempt a bundled ``report*`` file belongs to."""
    digits = path.name.removeprefix("report").split(".")[0].removeprefix("-retry")
    return int(digits) if digits else 0


def load_previous(record_id: str) -> tuple[str, Campaign]:
    """(id, campaign) of an archived record, read back from its bundle."""
    return record_id, Campaign.of_record(record_id)


class Campaign:
    """One grid run and its retries. A unit is read from the first attempt at
    which it passed, and an unfinished one from its last run."""

    def __init__(self, runs):
        self.runs: list[tuple[int, dict]] = []
        self.entries: dict[str, dict] = {}
        self.attempts: dict[str, int] = {}
        self.streams: dict[str, str] = {}
        self.errors: dict[str, str] = {}
        for attempt, report, entries, stdout, stderr in sorted(runs, key=lambda run: run[0]):
            self.runs.append((attempt, report))
            for uid, entry in entries.items():
                if self.entries.get(uid, {}).get("status") == "pass":
                    continue
                self.entries[uid], self.attempts[uid] = entry, attempt
                self.streams[uid], self.errors[uid] = stdout(uid), stderr(uid)
        for uid, *_ in run.units():
            self.streams.setdefault(uid, "")
            self.errors.setdefault(uid, "")
        self.results, self.unfinished = read_results(self.streams, self.entries)

    @classmethod
    def of_run(cls, out_dir: Path) -> Campaign:
        """The campaign written under ``out_dir`` by ``submit`` and ``retry``."""
        runs = []
        for attempt, directory in enumerate(run.campaign_runs(out_dir)):
            report = json.loads((directory / "report.json").read_text())
            runs.append((attempt, report, {unit["id"]: unit for unit in report.get("units", [])},
                         lambda uid, d=directory: read_text(d, uid, "stdout.bin"),
                         lambda uid, d=directory: read_text(d, uid, "stderr.bin")))
        return cls(runs)

    @classmethod
    def of_record(cls, record_id: str) -> Campaign:
        """The archived record ``record_id``, read back from its bundle."""
        bundle = HERE / "records" / record_id

        def archived(name: str) -> dict:
            path = bundle / name
            return json.loads(gzip.decompress(path.read_bytes())) if path.is_file() else {}

        streams, errors = archived("stdout.json.gz"), archived("stderr.json.gz")
        runs = []
        for path in sorted(bundle.glob("report*.json.gz"), key=report_attempt):
            report = json.loads(gzip.decompress(path.read_bytes()))
            runs.append((report_attempt(path), report, {unit["id"]: unit for unit in report.get("units", [])},
                         streams.get, errors.get))
        return cls(runs)

    @property
    def report(self) -> dict:
        """The `klt` report of the first run."""
        return self.runs[0][1]

    def retried(self) -> list[tuple[str, int]]:
        """(id, attempt) of the units a later attempt took over, sorted by id."""
        return sorted((uid, attempt) for uid, attempt in self.attempts.items() if attempt > 0)


def attempt_text(attempt: int) -> str:
    """The setting of one solver attempt, as the decks carry it."""
    options, cold_q3 = run.SOLVERS[attempt]
    text = f"`.options {options}`" if options else "no `.options` line"
    return text + (" and Q3 simulated without self-heating (`selft=0`)" if cold_q3 else "")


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


def abort_line(text: str) -> str | None:
    """The engine line that says why a unit's analysis stopped."""
    for line in text.splitlines():
        if ABORT_RE.search(line):
            return " ".join(line.split()).removeprefix("doAnalyses: TRAN: ")
    return None


def unfinished_lines(unfinished: dict, errors: dict) -> list[str]:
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
           "in any table above. Each is followed by the engine line from its "
           "stderr that says why the analysis stopped, when there is one.", ""]
    for label, ids in sorted(groups.items()):
        out.append(f"- Units with {label} ({len(ids)})")
        for uid in sorted(ids):
            line = abort_line(errors.get(uid, ""))
            out.append(f"  - `{uid}`" + (f": {line}" if line else ""))
    return out


def attempt_lines(campaign: Campaign) -> list[str]:
    """The record section for the retries, when there were any."""
    retried = campaign.retried()
    if not retried:
        return []
    passed = [(uid, attempt) for uid, attempt in retried
              if campaign.entries[uid].get("status") == "pass"]
    out = ["", "## Solver attempts", "",
           "A unit that did not finish was rerun at the next setting and is read "
           "from the first attempt at which it passed:", ""]
    out += [f"- Attempt {n}: {attempt_text(n)}" for n in range(1, 1 + max(a for _, a in retried))]
    out += ["", f"{len(passed)} of the {len(retried)} rerun units finished at a later attempt, "
           "so they ran with a different setting from the rest of the grid: "
           + (", ".join(f"`{uid}` (attempt {attempt})" for uid, attempt in passed) or "none")
           + f". The other {len(retried) - len(passed)} finished at no attempt; they are listed "
           "under \"Ran without finishing\" with the engine line of their last attempt.", ""]
    return out


def difference(old: dict, new: dict, keys: list | None) -> tuple[dict, set[str]]:
    """Over the (variant, kind) ``keys`` of ``new`` (all of them when None):
    (measurement -> (units with the value in both records, largest absolute
    difference, largest difference relative to the larger magnitude),
    measurements that only the new results hold)."""
    stats: dict[str, tuple[int, float, float]] = {}
    added: set[str] = set()
    for key, units in new.items():
        if keys is not None and key not in keys:
            continue
        for point, now in units.items():
            if not now:
                continue
            before = old.get(key, {}).get(point)
            if not before:
                continue
            added |= now.keys() - before.keys()
            for name in before.keys() & now.keys():
                gap = abs(now[name] - before[name])
                scale = max(abs(now[name]), abs(before[name]))
                count, largest, relative = stats.get(name, (0, 0.0, 0.0))
                stats[name] = (count + 1, max(largest, gap),
                               max(relative, gap / scale if scale else 0.0))
    return stats, added


def supersedes_lines(previous: tuple[str, Campaign], results: dict, unfinished: dict) -> list[str]:
    """What this record replaces in an earlier one, and how the two differ."""
    previous_id, earlier = previous
    old, old_unfinished = earlier.results, earlier.unfinished

    def listed(ids: list[str]) -> str:
        return ", ".join(f"`{uid}`" for uid in ids)

    recovered = sorted(set(old_unfinished) - set(unfinished))
    still = sorted(set(old_unfinished) & set(unfinished))
    fate = []
    if recovered:
        fate.append(f"{len(recovered)} have results here ({listed(recovered)})")
    if still:
        fate.append(f"{len(still)} are still unfinished and listed below with the "
                    f"engine's line ({listed(still)})")
    stats, added = difference(old, results, None)
    out = ["", f"## Supersedes `{previous_id}`", "",
           f"This record replaces `{previous_id}` as the record of this campaign. "
           "That record and its bundle are unchanged.", "",
           f"- **Solver option.** Every transient deck now carries {attempt_text(0)} "
           "(10 fF from each node to ground; ngspice's default is none), and the units "
           "that still aborted were retried as \"Solver attempts\" describes. The DC "
           "sweep decks are unchanged.",
           f"- **Unfinished units.** `{previous_id}` had {len(old_unfinished)} without results; "
           + ("; ".join(fate) if fate else "every unit that finished there finishes here") + ".",
           ]
    if added:
        out.append("- **Added measurements.** " + ", ".join(f"`{n}`" for n in sorted(added))
                   + " (the junction values at the end of the ramp).")
    out += comparison_lines(previous_id, old, results)
    return out


SCOPES = (("Full circuit, `slow100ms`", lambda key: key == ("full", "slow100ms")),
          ("Full circuit, `fast10us`", lambda key: key == ("full", "fast10us")),
          ("DC sweep and negative controls", lambda key: key[0] != "full" or key[1] == "dc"))


def comparison_lines(previous_id: str, old: dict, new: dict) -> list[str]:
    """The option's effect on the units with results in both records, per scope."""
    out = ["", f"Effect of the option on the units with results in both records: largest "
           f"difference, this record against `{previous_id}`."]
    for title, holds in SCOPES:
        keys = [key for key in new if holds(key)]
        stats, _ = difference(old, new, keys)
        if not stats:
            continue
        units = sum(1 for key in keys for point, now in new[key].items() if now and old.get(key, {}).get(point))
        out += ["", f"**{title}** ({units} units in both):", "",
                "| measurement | units | largest absolute difference | largest relative difference |",
                "|---|---|---|---|"]
        for name, (count, largest, relative) in sorted(stats.items()):
            out.append(f"| `{name}` | {count} | {largest:.3g} | {100 * relative:.3g} % |")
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
    return [f"Fleet job `{remote['job_id']}` on `{remote.get('instance_type')}` "
            f"({remote.get('capacity') or 'spot'}), worker pool "
            f"{report['environment'].get('max_workers')}, job state "
            f"`{remote.get('state')}` after {remote.get('elapsed_seconds')} s"]


def markdown(campaign: Campaign, record_id: str,
             previous: tuple[str, dict, dict] | None = None) -> str:
    report, results, unfinished = campaign.report, campaign.results, campaign.unfinished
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
        f"- Transient solver options: {attempt_text(0)} on every transient deck "
        "(10 fF from each node to ground). The DC sweep decks carry none.",
        *[f"- {line}" for line in fleet_lines(report)],
        *[f"- Retry {attempt}: {line}" for attempt, retry in campaign.runs[1:]
          for line in fleet_lines(retry)],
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
    ramp_ms = run.ramp_end_time(hot_ramp) * 1000
    hold_ms = run.hold_sample_time(hot_ramp) * 1000
    out += [
        "",
        "## VBE and junction current at +125 C",
        "",
        f"Model card validity floor: VBE = {run.VBE_FLOOR_V} V. **A value marked "
        "EXTRAPOLATION lies below it, and every result that depends on that "
        "junction at that corner is an extrapolation of the model.** Values were "
        f"sampled at {ramp_ms:g} ms, the end of the {ramp_ms:g} ms ramp to 1.20 V. "
        f"The end-of-hold sample at {hold_ms:g} ms is in the bundle.",
        "",
        "| corner | VBE Q1 (V) | I_C Q1 (uA) | VBE Q2 (V) | I_C Q2 (uA) |",
        "|---|---|---|---|---|",
    ]

    def vbe(x):
        mark = "" if x is None or x >= run.VBE_FLOOR_V else " EXTRAPOLATION"
        return fmt(x) + mark

    for (corner, temp, vdd), v in results[("full", hot_ramp)].items():
        if temp == 125 and vdd == 1.2 and v:
            out.append(f"| {corner} | {vbe(v.get('vbe_q1_ramp'))} | {fmt(v.get('ic1_ramp'), 1e6)} "
                       f"| {vbe(v.get('vbe_q2_ramp'))} | {fmt(v.get('ic2_ramp'), 1e6)} |")
    if previous is not None:
        out += supersedes_lines(previous, results, unfinished)
    out += ["", "## Run status", "",
            "| variant | bench | units | units with a value missing |", "|---|---|---|---|"]
    for (variant, kind), units in results.items():
        names = set().union(*units.values()) if units else set()
        short = sum(1 for v in units.values() if not v or set(v) != names)
        out.append(f"| {variant} | {kind} | {len(units)} | {short} |")
    out += attempt_lines(campaign)
    out += unfinished_lines(unfinished, campaign.errors)
    out += ["", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz`, its stderr in `{record_id}/stderr.json.gz`, "
            f"and the `klt sim` reports (deck hashes, job id) in `{record_id}/report*.json.gz`. "
            "Decks are regenerated from `run.py`.", ""]
    return "\n".join(out)


def write_record(out_dir: Path, record_id: str, previous_id: str | None = None) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    previous = load_previous(previous_id) if previous_id else None
    campaign = Campaign(out_dir)
    text = markdown(campaign, record_id, previous)
    bundle.mkdir(parents=True)
    for attempt, report in campaign.runs:
        name = "report.json.gz" if attempt == 0 else f"report-retry{attempt}.json.gz"
        (bundle / name).write_bytes(gzip.compress(json.dumps(report, sort_keys=True).encode(),
                                                  mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(campaign.streams, sort_keys=True).encode(), mtime=0))
    (bundle / "stderr.json.gz").write_bytes(
        gzip.compress(json.dumps(campaign.errors, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)
