"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{report,stdout,stderr}.json.gz and
stderr-failed.json.gz (stderr of every attempt that did not pass), and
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


def parse(text: str, names: set[str] | None = None) -> dict:
    """Measurement name -> value from one unit's ngspice stdout."""
    found = {}
    for line in text.splitlines():
        match = MEAS_RE.match(line)
        if match and (names is None or match[1] in names):
            found[match.group(1)] = float(match.group(2))
    return found


def measurement_names(variant: str, kind: str) -> set[str]:
    """Names emitted by the deck's meas and print commands."""
    names = set()
    for command in run.measurements(variant, kind):
        words = command.split()
        if words[0] == "meas":
            names.add(words[2])
        elif words[0] == "print":
            names.add(words[1])
    return names


def read_text(directory: Path, uid: str, name: str) -> str:
    """One unit's ``stdout.bin`` or ``stderr.bin`` under a run directory."""
    path = directory / "artifacts" / uid / name
    return path.read_bytes().decode("utf-8", errors="replace") if path.is_file() else ""


def report_attempt(path: Path) -> int:
    """The solver attempt a bundled ``report*`` file belongs to."""
    digits = path.name.removeprefix("report").split(".")[0].removeprefix("-retry")
    return int(digits) if digits else 0


def load_previous(record_id: str) -> tuple[str, Campaign]:
    """(id, campaign) of an archived record, read back from its bundle."""
    return record_id, Campaign.of_record(record_id)


class Campaign:
    """One grid run and its retries. A unit is read from the first attempt at
    which it passed with the schematic model, and an unfinished one from its
    last run."""

    #: The record whose reports ``run.py resume`` wrote back as the earlier attempts.
    resumed_from: str | None = None

    def __init__(self, runs, failed_stderr: dict | None = None, later_stdout: dict | None = None):
        """``failed_stderr`` maps attempt (as text) -> unit id -> stderr; by
        default each run's own ``stderr`` reader supplies it, and a failed
        attempt that also supplies the selected result is read once.
        ``later_stdout`` maps attempt -> unit id -> stdout of a pass after the
        attempt the unit is read from; by default each run's own ``stdout``
        reader supplies it."""
        self.runs: list[tuple[int, dict]] = []
        self.report_bytes: dict[int, bytes] = {}
        self.entries: dict[str, dict] = {}
        self.attempts: dict[str, int] = {}
        self.streams: dict[str, str] = {}
        self.errors: dict[str, str] = {}
        #: unit id -> attempt -> (report entry, stderr), attempts before the
        #: selected one that did not pass.
        self.failures: dict[str, dict[int, tuple[dict, str]]] = {}
        #: unit id -> values, and unit id -> attempt: a pass with the schematic
        #: model after the attempt the unit is read from.
        self.later: dict[str, dict] = {}
        self.later_attempts: dict[str, int] = {}
        self.later_stdout: dict[str, str] = {}
        #: unit id -> attempt -> (report entry, stderr), attempts after the
        #: selected one that did not pass.
        self.later_failures: dict[str, dict[int, tuple[dict, str]]] = {}
        names = {key: measurement_names(*key) for key in run.plan()}
        grid = {uid: params for uid, *params in run.units()}
        for attempt, raw_report, stdout, stderr in sorted(runs, key=lambda run: run[0]):
            self.report_bytes[attempt] = raw_report
            report = json.loads(raw_report)
            if attempt != len(self.runs) or attempt >= len(run.SOLVERS):
                raise ValueError(f"unexpected solver attempt {attempt}")
            units = report.get("units") if isinstance(report, dict) else None
            if not isinstance(units, list) or not units:
                raise ValueError(f"attempt {attempt} report contains no unit list")
            self.runs.append((attempt, report))
            for entry in units:
                uid = entry["id"]
                selected = self.entries.get(uid, {})
                passed = entry.get("status") == "pass"
                chosen = selected.get("status") == "pass"
                # A pass with the schematic model replaces a Q3 model-variant pass.
                replaces = (passed and chosen and run.SOLVERS[self.attempts[uid]][1]
                            and not run.SOLVERS[attempt][1])
                captured = None
                if not passed:
                    live = failed_stderr is None
                    text = (stderr(uid) if live
                            else failed_stderr.get(str(attempt), {}).get(uid, ""))
                    later = self.later_failures if chosen else self.failures
                    later.setdefault(uid, {})[attempt] = (entry, text)
                    if chosen:
                        continue
                    if live:
                        captured = text
                elif chosen and not replaces:
                    # A unit with a result, measured again: the first result stands.
                    if not run.SOLVERS[attempt][1] and uid in grid and uid not in self.later_attempts:
                        stream = (stdout(uid) if later_stdout is None
                                  else later_stdout.get(attempt, {}).get(uid, ""))
                        self.later_attempts[uid] = attempt
                        self.later_stdout[uid] = stream
                        self.later[uid] = parse(stream, names[tuple(grid[uid][:2])])
                    continue
                self.entries[uid], self.attempts[uid] = entry, attempt
                self.streams[uid], self.errors[uid] = stdout(uid), (
                    stderr(uid) if captured is None else captured)
        self.unfinished = {uid: e for uid, e in self.entries.items() if e.get("status") != "pass"}
        self.measured: dict[str, dict] = {}
        self.model_variants: set[str] = set()
        self.results: dict = {}
        names = {key: measurement_names(*key) for key in run.plan()}
        for uid, variant, kind, corner, temp, vdd in run.units():
            self.streams.setdefault(uid, "")
            self.errors.setdefault(uid, "")
            values = {}
            if self.entries.get(uid, {}).get("status") == "pass":
                values = parse(self.streams[uid], names[(variant, kind)])
            if values:
                self.measured[uid] = values
                if variant != "nostartup" and run.SOLVERS[self.attempts[uid]][1]:
                    self.model_variants.add(uid)
                    values = {}  # Only schematic-model results enter the grid tables.
            self.results.setdefault((variant, kind), {})[(corner.name, temp, vdd)] = values

    def verify_decks(self, netlist: str) -> None:
        """Bind solver, model and sample-time descriptions to the reported deck hashes,
        regenerating every deck from ``netlist``, the export as this record read it."""
        grid = {uid: params for uid, *params in run.units()}
        for attempt, report in self.runs:
            for entry in report["units"]:
                uid = entry["id"]
                if uid not in grid:
                    raise SystemExit(f"incompatible campaign: unknown unit {uid}")
                expected = run.deck(*grid[uid], attempt, netlist)
                if entry.get("deck_sha256") != hashlib.sha256(expected.encode()).hexdigest():
                    raise SystemExit(f"incompatible campaign: deck hash for {uid} at attempt "
                                     f"{attempt} does not match this generator")

    @classmethod
    def of_run(cls, out_dir: Path) -> Campaign:
        """The campaign written under ``out_dir`` by ``submit`` and ``retry``."""
        runs = []
        for attempt, directory in enumerate(run.campaign_runs(out_dir)):
            runs.append((attempt, (directory / "report.json").read_bytes(),
                         lambda uid, d=directory: read_text(d, uid, "stdout.bin"),
                         lambda uid, d=directory: read_text(d, uid, "stderr.bin")))
        campaign = cls(runs)
        marker = out_dir / "resumed-from"
        if marker.is_file():
            campaign.resumed_from = marker.read_text().strip()
        return campaign

    @classmethod
    def of_record(cls, record_id: str) -> Campaign:
        """The archived record ``record_id``, read back from its bundle."""
        bundle = HERE / "records" / record_id

        def transcripts(name: str) -> dict:
            data = json.loads(gzip.decompress((bundle / name).read_bytes()))
            if not isinstance(data, dict) or not all(isinstance(v, str) for v in data.values()):
                raise ValueError(f"{name} must map unit IDs to transcripts")
            return data

        def by_attempt(name: str) -> dict | None:
            """attempt (as text) -> unit id -> transcript; ``None`` when absent."""
            path = bundle / name
            if not path.exists():
                return None  # Older bundles hold the selected attempt's streams only.
            data = json.loads(gzip.decompress(path.read_bytes()))
            if not isinstance(data, dict) or not all(
                    isinstance(units, dict) and all(isinstance(v, str) for v in units.values())
                    for units in data.values()):
                raise ValueError(f"{name} must map attempts to unit transcripts")
            return data

        try:
            streams = transcripts("stdout.json.gz")
            errors = transcripts("stderr.json.gz") if (bundle / "stderr.json.gz").exists() else {}
            paths = [bundle / "report.json.gz", *bundle.glob("report-retry*.json.gz")]
            failed = by_attempt("stderr-failed.json.gz")
            if failed is None:
                # The one stderr per unit belongs to the last attempt that ran it.
                last: dict[str, int] = {}
                failed = {}
                for path in sorted(paths, key=report_attempt):
                    for unit in json.loads(gzip.decompress(path.read_bytes()))["units"]:
                        last[unit["id"]] = report_attempt(path)
                for uid, attempt in last.items():
                    failed.setdefault(str(attempt), {})[uid] = errors.get(uid, "")
            later = {int(n): units for n, units in (by_attempt("stdout-later.json.gz") or {}).items()}
            return cls(((report_attempt(p), gzip.decompress(p.read_bytes()),
                         lambda uid: streams.get(uid, ""), lambda uid: errors.get(uid, ""))
                        for p in paths), failed, later)
        except (OSError, EOFError, ValueError, KeyError, TypeError) as error:
            raise SystemExit(f"cannot read record {record_id}: {error}") from error

    @property
    def report(self) -> dict:
        """The `klt` report of the first run."""
        return self.runs[0][1]

    def retried(self) -> list[tuple[str, int]]:
        """(id, attempt) of the units a later attempt took over, sorted by id."""
        return sorted((uid, attempt) for uid, attempt in self.attempts.items() if attempt > 0)


def attempt_text(attempt: int) -> str:
    """The setting of one solver attempt, as the decks carry it."""
    options, cold_q3, step = run.SOLVERS[attempt]
    text = f"`.options {options}`" if options else "no `.options` line"
    if step != 1:
        text += (f", the largest step cut to {run.max_step('slow100ms', attempt)} on the 100 ms ramp "
                 f"and {run.max_step('fast10us', attempt)} on the 10 us one")
    return text + (" and Q3 simulated without self-heating (`selft=0`)" if cold_q3 else "")


def fmt(value, scale: float = 1.0, digits: int = 3) -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def has_active_current(v: dict) -> bool:
    ic1 = v.get("ic1_end")
    return ic1 is not None and ic1 >= run.ACTIVE_IC_A


def has_started(v: dict, vref_dc: float | None) -> bool | None:
    """Q1 current at or above the threshold and vref within tolerance of DC.
    ``None`` (undetermined) when an input the verdict needs is missing."""
    vref = v.get("vref_end")
    if vref is None or v.get("ic1_end") is None:
        return None
    if not has_active_current(v):
        return False
    if not vref_dc:
        return None
    return abs(vref / vref_dc - 1) <= run.TOLERANCE


def dc_reference(dc: dict, corner: str, temp: int, vdd: float) -> float | None:
    return dc.get((corner, temp, None), {}).get(f"vref_{round(vdd * 100)}")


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


def failure_text(uid: str, attempt: int, entry: dict, stderr: str) -> str:
    """One failed attempt: the model it simulated and why it stopped."""
    if uid.startswith("nostartup_"):
        model = "no Q3 in this variant"
    elif run.SOLVERS[attempt][1]:
        model = "Q3 `selft=0` model variant"
    else:
        model = "schematic Q3 model"
    tail = "\n".join(d.get("message", "") for d in entry.get("diagnostics", []))
    line = abort_line(stderr) or abort_line(tail)
    # ngspice's VBIC prints this once, ahead of the abort, when a Newton iterate goes NaN.
    nan = "; the VBIC temperature limiter received NaN first" * (
        "temperature limiting function received NaN" in stderr)
    return (f"attempt {attempt}, {model}: "
            + (line or "cause unverified (no abort line in the retained output)") + nan)


def status_label(entry: dict) -> str:
    codes = ", ".join(d.get("code", "?") for d in entry.get("diagnostics", []))
    label = f"{entry.get('status')} ({codes or 'no diagnostic'})"
    if entry.get("exit_code") is not None:
        label += f", exit {entry['exit_code']}"
    return label


def unfinished_lines(unfinished: dict, failures: dict) -> list[str]:
    """The record sections for attempts that ran without the engine exiting 0."""
    out = []

    def attempts(uid: str) -> list[str]:
        return [f"    - {failure_text(uid, n, *failure)}"
                for n, failure in sorted(failures.get(uid, {}).items())]

    if unfinished:
        groups: dict[str, list[str]] = {}
        for uid, entry in unfinished.items():
            groups.setdefault(status_label(entry), []).append(uid)
        out += ["", "## Ran without finishing", "",
                "These units have a report entry whose status is not `pass` at every "
                "attempt. Their partial output is kept in the bundle and is **not** read "
                "as a result in any table above. Each attempt is followed by the engine "
                "line that says why the analysis stopped.", ""]
        for label, ids in sorted(groups.items()):
            out.append(f"- Units with {label} ({len(ids)})")
            for uid in sorted(ids):
                out += [f"  - `{uid}`", *attempts(uid)]
    recovered = sorted(set(failures) - set(unfinished))
    if recovered:
        out += ["", "## Failed attempts of units that later passed", ""]
        for uid in recovered:
            out += [f"- `{uid}`", *[line[2:] for line in attempts(uid)]]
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
           "from the first attempt at which it passed with the schematic model:", ""]
    out += [f"- Attempt {n}: {attempt_text(n)}" for n in range(1, 1 + max(a for _, a in retried))]
    out += ["", f"{len(passed)} of the {len(retried)} rerun units finished at a later attempt, "
           "so they ran with a different setting from the rest of the grid: "
           + (", ".join(f"`{uid}` (attempt {attempt})" for uid, attempt in passed) or "none")
           + f". The other {len(retried) - len(passed)} finished at no attempt; they are listed "
           "under \"Ran without finishing\" with the engine line of each attempt.", ""]
    return out


def difference(old: dict, new: dict, keys: list) -> tuple[dict, set[str]]:
    """Over the (variant, kind) ``keys`` of ``new``:
    (measurement -> (units with the value in both records, largest absolute
    difference, largest difference relative to the larger magnitude),
    measurements that only the new results hold)."""
    stats: dict[str, tuple[int, float, float]] = {}
    added: set[str] = set()
    for key in keys:
        for point, now in new[key].items():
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


def supersedes_lines(previous: tuple[str, Campaign], campaign: Campaign) -> list[str]:
    """What this record replaces in an earlier one, and how the two differ."""
    previous_id, earlier = previous
    aborted = set(earlier.unfinished)
    recovered = aborted.intersection(campaign.measured)
    out = ["", f"## Supersedes `{previous_id}`", "",
           f"This record updates `{previous_id}` where the schematic model yielded measurements. "
           f"The initial transient decks use {attempt_text(0)} and request junction samples at ramp end."]
    if campaign.resumed_from == previous_id:
        out += ["", "Both records share one set of runs at the units they both measured, "
                "so the tables below show no difference there."]
    if aborted:
        out += ["", f"The earlier campaign recorded {len(aborted)} aborted units.", ""]
    for label, ids in (
        ("Schematic-model results", recovered - campaign.model_variants),
        ("Q3 model-variant results only", recovered & campaign.model_variants),
        ("Aborted again", aborted.intersection(campaign.unfinished)),
        ("Passed without measured values", aborted.intersection(campaign.entries)
         - recovered - campaign.unfinished.keys()),
        ("Absent from this campaign", aborted - campaign.entries.keys()),
    ):
        if ids:
            out.append(f"- **{label} ({len(ids)})** " + ", ".join(f"`{uid}`" for uid in sorted(ids)) + ".")
    out += comparison_lines(previous_id, earlier.results, campaign.results)
    return out


SCOPES = (("Full circuit, `slow100ms`", lambda key: key == ("full", "slow100ms")),
          ("Full circuit, `fast10us`", lambda key: key == ("full", "fast10us")),
          ("DC sweep and negative controls", lambda key: key[0] != "full" or key[1] == "dc"))


def difference_table(stats: dict) -> list[str]:
    """The rows of one table of largest differences."""
    return [f"| `{name}` | {count} | {largest:.3g} | {100 * relative:.3g} % |"
            for name, (count, largest, relative) in sorted(stats.items())]


def comparison_lines(previous_id: str, old: dict, new: dict) -> list[str]:
    """Differences over units with schematic-model results in both records."""
    added: set[str] = set()
    out = []
    for title, holds in SCOPES:
        keys = [key for key in new if holds(key)]
        stats, scope_added = difference(old, new, keys)
        added.update(scope_added)
        if not stats:
            continue
        units = sum(1 for key in keys for point, now in new[key].items() if now and old.get(key, {}).get(point))
        out += ["", f"**{title}** ({units} units in both):", "",
                "| measurement | units | largest absolute difference | largest relative difference |",
                "|---|---|---|---|", *difference_table(stats)]
    if not out:
        return ["", "The records share no measured quantity at the same schematic-model point."]
    intro = ["", f"The tables give the largest measured differences from `{previous_id}` over "
             "matching schematic-model points. They exclude Q3 model variants."]
    if added:
        names = ", ".join(f"`{name}`" for name in sorted(added))
        intro += ["", f"Additional measurements at shared points include {names}."]
    return intro + out


def verdict_text(verdict: bool | None) -> str:
    return {True: "started", False: "not started", None: "undetermined"}[verdict]


def later_lines(campaign: Campaign) -> list[str]:
    """The record section for units a later attempt measured again."""
    grid = {uid: params for uid, *params in run.units()}
    again = {uid: values for uid, values in campaign.later.items() if values}
    if not again and not campaign.later_failures:
        return []
    out = ["", "## Units measured again at a later solver setting", "",
           "A later attempt ran these units again although they already had a result, "
           "to show what the setting changes. The tables above keep each unit's first "
           "result. A difference below is the later measurement minus the first one.", ""]
    first, later = {}, {}
    for uid, values in again.items():
        variant, kind, corner, temp, vdd = grid[uid]
        point = (corner.name, temp, vdd)
        first.setdefault((variant, kind), {})[point] = campaign.measured[uid]
        later.setdefault((variant, kind), {})[point] = values
    for attempt in sorted(set(campaign.later_attempts.values())):
        count = sum(1 for n in campaign.later_attempts.values() if n == attempt)
        out.append(f"- Attempt {attempt}, {attempt_text(attempt)}: {count} units ran again.")
    for title, holds in SCOPES:
        keys = [key for key in later if holds(key)]
        stats, _ = difference(first, later, keys)
        if not stats:
            continue
        count = sum(1 for key in keys for point, now in later[key].items() if now and first.get(key, {}).get(point))
        out += ["", f"**{title}** ({count} units measured again):", "",
                "| measurement | units | largest absolute difference | largest relative difference |",
                "|---|---|---|---|", *difference_table(stats)]
    if campaign.later_failures:
        out += ["", "Ran again without finishing; only the first result remains:", ""]
        for uid in sorted(campaign.later_failures):
            out += [f"- `{uid}`", *[f"    - {failure_text(uid, n, *failure)}"
                                     for n, failure in sorted(campaign.later_failures[uid].items())]]
    return out


def closed_lines(previous: tuple[str, Campaign], campaign: Campaign) -> list[str]:
    """The points an earlier record left without a schematic-model result, as
    this record finds them."""
    previous_id, earlier = previous
    left = sorted(set(earlier.unfinished) | earlier.model_variants)
    if not left:
        return []
    grid = {uid: params for uid, *params in run.units()}
    dc = campaign.results[("full", "dc")]
    out = ["", f"## Points `{previous_id}` left without a schematic-model result", "",
           "End of the hold, from zero initial conditions with the schematic devices. "
           "`DC` is the full circuit's reference at the same corner, temperature and "
           "supply. A point this record did not measure keeps no verdict.", "",
           "| unit | attempt | I_C(Q1) end (uA) | VREF end (V) | DC VREF (V) | startup |",
           "|---|---|---|---|---|---|"]
    for uid in left:
        values = campaign.measured.get(uid)
        if not values or grid[uid][1] == "dc":
            out.append(f"| `{uid}` | - | - | - | - | no schematic-model result |")
            continue
        corner, temp, vdd = grid[uid][2:]
        verdict = has_started(values, dc_reference(dc, corner.name, temp, vdd))
        out.append(f"| `{uid}` | {campaign.attempts[uid]} | {fmt(values.get('ic1_end'), 1e6)} "
                   f"| {fmt(values.get('vref_end'), 1, 4)} "
                   f"| {fmt(dc_reference(dc, corner.name, temp, vdd), 1, 4)} | {verdict_text(verdict)} |")
    variants = sorted(earlier.model_variants)
    if variants:
        out += ["", f"`{previous_id}` measured {', '.join(f"`{uid}`" for uid in variants)} only with Q3 "
                "self-heating off; any value here is from the schematic model."]
    return out


def cold_lines(results: dict, dc: dict) -> list[str]:
    """I_C(Q1) at the coldest temperature near the end of each hold, per corner."""
    cold = min(run.TEMPS)
    supplies = " / ".join(f"{v:g}" for v in run.SUPPLIES)
    out = ["", f"At {cold} C, per corner: I_C(Q1) at the end of the hold in uA, at "
            f"VDD {supplies} V. `not started` marks a point that missed the startup "
            "criterion, and `undetermined` one that lacks an input to it. `n/a` marks a "
            "point with no result.", "",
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
                    mark = {True: "", False: " (not started)", None: " (undetermined)"}[started]
                    parts.append(f"{v['ic1_end'] * 1e6:.3f}{mark}")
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


def model_variant_lines(campaign: Campaign) -> list[str]:
    """Report successful Q3 overrides apart from the schematic-model grid."""
    if not campaign.model_variants:
        return []
    lines = ["", "## Q3 model experiment", "",
             "These units disabled Q3 self-heating (`selft=0`). The schematic-model attempts "
             "yielded no paired measurement to bound the effect at these points.", ""]
    dc = campaign.results[("full", "dc")]
    for uid, _, kind, corner, temp, vdd in run.units():
        if uid not in campaign.model_variants:
            continue
        v = campaign.measured[uid]
        line = f"- `{uid}` (attempt {campaign.attempts[uid]})"
        if kind != "dc":
            dc_uid = f"{uid.split('_')[0]}_dc_{corner.name}_{str(temp).replace('-', 'm')}"
            ref = None
            if dc_uid in campaign.model_variants:
                ref = campaign.measured[dc_uid].get(f"vref_{round(vdd * 100)}")
            outcome = {True: "started against same-model DC", False: "did not start",
                       None: "startup undetermined, no same-model DC reference"}[has_started(v, ref)]
            line += (f" measured {fmt(v.get('ic1_end'), 1e6)} uA in Q1 and "
                     f"{fmt(v.get('vref_end'))} V at VREF at the end of the hold "
                     f"({outcome}).")
            schematic = dc_reference(dc, corner.name, temp, vdd)
            if schematic and "vref_end" in v:
                line += (f" The schematic-model DC value at this supply is {fmt(schematic)} V, "
                         "a different model.")
        else:
            line += f" measured VREF of {fmt(v.get('vref_120'))} V at 1.20 V."
        lines.append(line)
    return lines


def markdown(campaign: Campaign, record_id: str,
             previous: tuple[str, Campaign] | None = None) -> str:
    raw = run.NETLIST.read_bytes()
    campaign.verify_decks(run.netlist_text(raw))
    report, results, unfinished = campaign.report, campaign.results, campaign.unfinished
    dc = results[("full", "dc")]
    out = [f"# Record {record_id}: por_vref startup and DC characterization", ""]
    netlist_sha = hashlib.sha256(raw).hexdigest()
    total = sum(len(units) for units in results.values())
    ran = len(campaign.measured)
    if ran < total:
        out += [f"> **PARTIAL RECORD: {ran} of {total} units have results.** "
                "Missing measurements carry no startup verdict.", ""]
    if campaign.model_variants:
        out += [f"{ran - len(campaign.model_variants)} units have schematic-model results. "
                f"The Q3 model experiment accounts for {len(campaign.model_variants)} more.", ""]
    out += [
        "Characterization against **proposed** spec rows; no pass/fail verdict.",
        "Schematic-level, typical mismatch (none sampled), no layout parasitics.",
        "",
        f"- DUT netlist: `design/por_vref.spice`, sha256 `{netlist_sha}`",
        f"- Corner set: `{run.CORNER_SET}` (the spec section 4 nine corners); "
        f"temperatures {run.TEMPS} C",
        f"- Simulator: ngspice, `klt sim` deck-list request, backend "
        f"`{report.get('backend', 'unknown')}` (one deck per unit)",
        f"- Initial transient solver setting: {attempt_text(0)} "
        "(10 fF from each node to ground). The DC sweep decks carry none.",
        *[f"- {line}" for line in fleet_lines(report)],
        *[f"- Retry {attempt}: {line}" for attempt, retry in campaign.runs[1:]
          for line in fleet_lines(retry)],
        *([f"- Continued from record `{campaign.resumed_from}`: its reports are this "
           "campaign's earlier attempts (`run.py resume`)"] if campaign.resumed_from else []),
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
        "## Startup, full circuit with the schematic Q3 model",
        "",
    ]
    for kind in run.RAMPS:
        units = {k: v for k, v in results[("full", kind)].items() if v}
        verdicts = {key: has_started(v, dc_reference(dc, *key)) for key, v in units.items()}
        ok, bad, unknown = (sorted(k for k, got in verdicts.items() if got is want)
                            for want in (True, False, None))

        def points(keys):
            return "; ".join(f"{c}/{t}C/{s}V" for c, t, s in keys)

        out.append(f"- `{kind}`: **{len(ok)} of {len(ok) + len(bad)}** "
                   f"{'determined ' if unknown else ''}points started."
                   + (f" Not started: {points(bad)}." if bad else "")
                   + (f" Undetermined ({len(unknown)}, missing a same-model input): "
                      f"{points(unknown)}." if unknown else ""))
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
    ]
    out += model_variant_lines(campaign)
    out += [
        "", "## Negative controls (same discharged start)",
        "",
        "`nostartup` removes " + ", ".join(f"`{n[1:]}`" for n in run.STARTUP)
        + ". `disabled` keeps every device and adds 1 ohm from the mirror gate "
        "`vg` to `vdd` (the startup switch then drives that short, so IDD is "
        "large).",
        "",
        "| variant | ramp | points | points active | points started | startup undetermined "
        "| max I_C(Q1) end (uA) | max vref end (V) |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for variant in ("nostartup", "disabled"):
        for kind in run.RAMPS:
            units = {k: v for k, v in results[(variant, kind)].items() if v}
            ic = [v["ic1_end"] for v in units.values() if v.get("ic1_end") is not None]
            vr = [v["vref_end"] for v in units.values() if v.get("vref_end") is not None]
            active = sum(has_active_current(v) for v in units.values())
            verdicts = [has_started(v, dc_reference(dc, *key)) for key, v in units.items()]
            out.append(f"| {variant} | {kind} | {len(units)} "
                       f"| {active} | {verdicts.count(True)} | {verdicts.count(None)} "
                       f"| {fmt(max(ic, default=None), 1e6, 6)} "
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
        "junction at that corner is an extrapolation of the model.** The decks request "
        f"junction samples at {ramp_ms:g} ms, the end of the {ramp_ms:g} ms ramp to 1.20 V. "
        f"The end-of-hold measurements use {hold_ms:g} ms.",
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
        out += supersedes_lines(previous, campaign)
        out += closed_lines(previous, campaign)
    out += ["", "## Schematic-model grid coverage", "",
            "| variant | bench | units | units with a value missing |", "|---|---|---|---|"]
    for (variant, kind), units in results.items():
        names = set().union(*units.values()) if units else set()
        short = sum(1 for v in units.values() if not v or set(v) != names)
        out.append(f"| {variant} | {kind} | {len(units)} | {short} |")
    out += attempt_lines(campaign)
    out += later_lines(campaign)
    out += unfinished_lines(unfinished, campaign.failures)
    out += ["", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz`, its stderr in `{record_id}/stderr.json.gz`, "
            f"the stderr of failed attempts in `{record_id}/stderr-failed.json.gz`, "
            f"and the `klt sim` reports (deck hashes, job id) in `{record_id}/report*.json.gz`. "
            "Decks are regenerated from `run.py`.", ""]
    return "\n".join(out)


def write_record(out_dir: Path, record_id: str, previous_id: str | None = None) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    previous = load_previous(previous_id) if previous_id else None
    campaign = Campaign.of_run(out_dir)
    text = markdown(campaign, record_id, previous)
    bundle.mkdir(parents=True)
    for attempt, raw_report in campaign.report_bytes.items():
        name = "report.json.gz" if attempt == 0 else f"report-retry{attempt}.json.gz"
        (bundle / name).write_bytes(gzip.compress(raw_report, mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(campaign.streams, sort_keys=True).encode(), mtime=0))
    (bundle / "stderr.json.gz").write_bytes(
        gzip.compress(json.dumps(campaign.errors, sort_keys=True).encode(), mtime=0))
    failed: dict[str, dict[str, str]] = {}
    for uid, by_attempt in campaign.failures.items():
        for attempt, (_, stderr) in by_attempt.items():
            failed.setdefault(str(attempt), {})[uid] = stderr
    (bundle / "stderr-failed.json.gz").write_bytes(
        gzip.compress(json.dumps(failed, sort_keys=True).encode(), mtime=0))
    if campaign.later:
        again: dict[str, dict[str, str]] = {}
        for uid, attempt in campaign.later_attempts.items():
            again.setdefault(str(attempt), {})[uid] = campaign.later_stdout.get(uid, "")
        (bundle / "stdout-later.json.gz").write_bytes(
            gzip.compress(json.dumps(again, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)
