"""Turn the `klt sim` reports of one brown-out / mismatch campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{report,stdout,stderr}.json.gz and
stderr-failed.json.gz (the stderr of every attempt that did not pass), and
refuses to overwrite either. A unit with a missing measurement stays visible
as such; nothing here grades a result against a spec bound. The criteria the
record applies are written down in run.py (settling band, active current,
wrong state) and restated in the record's "Criteria" section.
"""

from __future__ import annotations

import functools
import gzip
import hashlib
import json
import re
import statistics
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple

import run
from harness.measurements import read_measurements
from harness.por_vref import STARTUP

HERE = Path(__file__).resolve().parent
ABORT_RE = re.compile(r"timestep too small|singular matrix|could not converge|no convergence",
                      re.IGNORECASE)
parse = functools.partial(read_measurements, prefix="")


def read_text(directory: Path, uid: str, name: str) -> str:
    path = directory / "artifacts" / uid / name
    return path.read_bytes().decode("utf-8", errors="replace") if path.is_file() else ""


def attempt_of(directory: Path) -> int:
    """The solver attempt a job directory belongs to (``retryN`` below it or 0)."""
    for parent in directory.parents:
        if parent.name.startswith("retry") and parent.name.removeprefix("retry").isdigit():
            return int(parent.name.removeprefix("retry"))
    return 0


class Experiment(NamedTuple):
    attempt: int
    entry: dict
    stdout: str
    stderr: str


class Uncollected(NamedTuple):
    directory: str
    units: set[str]
    refused: bool

    def description(self) -> str:
        state = "launch refused" if self.refused else "no report collected, job may be active"
        return f"{self.directory} ({state}, {len(self.units)} requested units)"


def missing_inputs(u: run.Unit, values: dict) -> list[str]:
    if u.kind == "dc":
        return [] if values.get("vref_120", 0) > 0 else ["positive vref_120"]
    missing = [name for name in ("vref_end", "ic1_end") if name not in values]
    if values.get("reached") != 1:
        missing.append("reached = 1")
    return missing


class Candidate(NamedTuple):
    """One schematic-model run of one unit: everything read from it stays together."""
    attempt: int
    entry: dict
    stdout: str
    stderr: str
    values: dict | None        # classifiable measurements, else None
    missing: list[str]         # what a passing run lacks to be classifiable
    directory: Path | None = None  # the job it was read from


class Campaign:
    """Every job under one output directory and its retries. A unit is read from
    the first schematic-model attempt that is classifiable with a complete
    recovery measurement, else from the first classifiable one, else from its
    last passing or last run."""

    def __init__(self, runs):
        """``runs``: (attempt, directory, report, stdout reader, stderr reader)."""
        self.jobs: list[tuple[int, Path, dict]] = []
        self.entries: dict[str, dict] = {}
        self.attempts: dict[str, int] = {}
        self.streams: dict[str, str] = {}
        self.errors: dict[str, str] = {}
        self.failures: dict[str, dict[int, tuple[dict, str]]] = {}
        self.model_variants: dict[str, Experiment] = {}
        self.pending: list[Uncollected] = []
        self.grid = run.units_by_id()
        self.measured: dict[str, dict] = {}
        self.incomplete: dict[str, list[str]] = {}
        self.untimed: set[str] = set()
        self.superseded: dict[str, dict[int, Candidate]] = {}
        self.thread_settings: dict[str, list[str] | None] = {}
        self.out_dir: Path | None = None
        self.sources: dict[str, Path | None] = {}  # the job each unit's chosen run came from
        self.bundles: tuple[str, ...] = ()         # the records read with --from: the baseline
        self.baseline_drawn: set[str] = set()      # units they report
        self.baseline_unfinished: set[str] = set()  # of those, the ones none of them classifies
        candidates: dict[str, list[Candidate]] = defaultdict(list)
        for attempt, directory, report, stdout, stderr in sorted(runs, key=lambda r: r[0]):
            units = report.get("units") if isinstance(report, dict) else None
            if not isinstance(units, list) or not units:
                raise ValueError(f"{directory}: report contains no unit list")
            if not 0 <= attempt < len(run.SOLVERS):
                raise ValueError(f"unexpected solver attempt {attempt} in {directory}")
            self.jobs.append((attempt, directory, report))
            for entry in units:
                uid = entry["id"]
                if uid not in self.grid:
                    raise SystemExit(f"incompatible campaign: unknown unit {uid}")
                if run.SOLVERS[attempt][2]:
                    self.model_variants[uid] = Experiment(attempt, entry, stdout(uid), stderr(uid))
                    continue
                passed = entry.get("status") == "pass"
                error = stderr(uid)
                if not passed:
                    self.failures.setdefault(uid, {})[attempt] = (entry, error)
                stream, values, missing = stdout(uid), None, []
                if passed:
                    parsed = parse(stream, run.measurement_names(self.grid[uid]))
                    missing = missing_inputs(self.grid[uid], parsed)
                    values = None if missing else parsed
                candidates[uid].append(Candidate(attempt, entry, stream, error, values, missing, directory))
        self._select(candidates)
        self.unfinished = {uid: e for uid, e in self.entries.items() if e.get("status") != "pass"}

    def _select(self, candidates: dict[str, list[Candidate]]) -> None:
        dc = {}
        for uid, runs in candidates.items():
            u = self.grid[uid]
            if u.kind == "dc":
                for c in runs:
                    if c.values is not None:
                        dc.setdefault((u.corner, u.temp), c.values)
        for uid, runs in candidates.items():
            u = self.grid[uid]
            dc_ref = dc_reference(dc, u.corner, u.temp)
            usable = [c for c in runs if c.values is not None]
            complete = [c for c in usable if not lacks_recovery(u, c.values, dc_ref)]
            passed = [c for c in runs if c.entry.get("status") == "pass"]
            chosen = (complete or usable or passed[-1:] or runs[-1:])[0 if usable else -1]
            self.entries[uid], self.attempts[uid] = chosen.entry, chosen.attempt
            self.sources[uid] = chosen.directory
            self.streams[uid], self.errors[uid] = chosen.stdout, chosen.stderr
            if chosen.values is not None:
                self.measured[uid] = chosen.values
                if not complete:
                    self.untimed.add(uid)
                others = {c.attempt: c for c in usable if c is not chosen}
                if others:
                    self.superseded[uid] = others
            elif chosen.missing:
                self.incomplete[uid] = chosen.missing

    @classmethod
    def of_run(cls, out_dir: Path, bundles: tuple[str, ...] = ()) -> Campaign:
        """Every job under ``out_dir`` and, with ``bundles``, every job the
        named records archived, under ``out_dir/from/<record>/`` so that
        ``origin`` can tell a unit's run from this campaign's own."""
        runs = []
        baseline_runs = []
        pending = []
        thread_settings = {}
        for directory in run.job_dirs(out_dir):
            report_path = directory / "report.json"
            request = directory / "request.json"
            report = json.loads(report_path.read_text()) if report_path.is_file() else None
            if request.is_file():
                payload = json.loads(request.read_text())
                thread_settings[str(directory)] = (payload.get("options") or {}).get("ngspice_init")
                requested = {deck["id"] for deck in payload["decks"]}
                reported = {entry["id"] for entry in report["units"]} if report else set()
                missing = requested - reported
                if missing:
                    pending.append(Uncollected(str(directory.relative_to(out_dir)), missing,
                                               run.failed(directory)))
            elif report is None:
                raise ValueError(f"{directory}: missing request and report, cannot identify units")
            if report is not None:
                runs.append((attempt_of(directory), directory, report,
                             lambda uid, d=directory: read_text(d, uid, "stdout.bin"),
                             lambda uid, d=directory: read_text(d, uid, "stderr.bin")))
        for record_id in bundles:
            archived, archived_init = bundle_runs(record_id, out_dir / "from" / record_id)
            runs += archived
            baseline_runs += archived
            thread_settings.update(archived_init)
        if not runs and not pending:
            raise SystemExit(f"no requests or collected reports under {out_dir}")
        reject_repeated_jobs(out_dir, runs)
        campaign = cls(runs)
        campaign.pending = pending
        campaign.thread_settings = thread_settings
        campaign.out_dir = out_dir
        if bundles:
            baseline = cls(baseline_runs)
            campaign.bundles = tuple(bundles)
            campaign.baseline_drawn = set(baseline.entries)
            campaign.baseline_unfinished = set(baseline.entries) - set(baseline.measured)
        return campaign

    def origin(self, uid: str) -> str:
        """The record whose bundle the attempt a unit is read from was archived
        in; empty for a job of this campaign."""
        source = self.sources.get(uid)
        if source is None:
            return ""
        parts = source.relative_to(self.out_dir).parts
        return parts[1] if parts[0] == "from" else ""

    def verify_decks(self, netlist: str) -> None:
        """Bind the reported deck hashes to this generator, regenerating every
        deck from ``netlist``, the export as this record read it. A collection
        the fleet could not verify (an interrupted job) carries no deck hash,
        so the deck the request submitted is hashed where it lies."""
        for attempt, directory, report in self.jobs:
            for entry in report["units"]:
                uid = entry["id"]
                u = self.grid[uid]
                versions = (False, True) if u.kind == "wave" else (False,)
                recorded = entry.get("deck_sha256")
                if recorded is None:
                    submitted = directory / "decks" / str(entry.get("deck") or "")
                    recorded = (hashlib.sha256(submitted.read_bytes()).hexdigest()
                                if entry.get("deck") and submitted.is_file() else None)
                if recorded is None or not any(
                        hashlib.sha256(run.deck(u, attempt, netlist, legacy=v).encode()).hexdigest() == recorded
                        for v in versions):
                    raise SystemExit(f"incompatible campaign: deck hash for {uid} at attempt "
                                     f"{attempt} does not match this generator")

    @property
    def report(self) -> dict:
        return self.jobs[0][2]


def reject_repeated_jobs(out_dir: Path, runs: list[tuple]) -> None:
    """One fleet job read twice (two records that archive it, or a record and
    the job's own directory) would count each of its units as two runs."""
    seen: dict[str, str] = {}
    for _, directory, report, _, _ in runs:
        job = ((report.get("environment") or {}).get("remote") or {}).get("job_id")
        if not job:
            continue
        where = str(directory.relative_to(out_dir))
        if job in seen:
            raise SystemExit(f"job {job} is read twice, from {seen[job]} and {where}: pass only one "
                             "--from record that archives it, and none for a job already under OUT")
        seen[job] = where


def reject_repeated_passes(jobs: list[tuple[int, dict]], where: str) -> None:
    """A bundle names a unit's streams by unit and attempt alone, so two passing
    runs of one unit at one attempt cannot both be archived and replayed."""
    seen = set()
    for attempt, report in jobs:
        for entry in report["units"]:
            if entry.get("status") != "pass":
                continue
            key = (entry["id"], attempt)
            if key in seen:
                raise SystemExit(f"{where}: {entry['id']} passed more than once at attempt {attempt}; "
                                 "a bundle cannot tell those runs' output apart")
            seen.add(key)


def bundle_runs(record_id: str, base: Path) -> tuple[list[tuple], dict[str, list[str] | None]]:
    """The jobs a record's bundle archived, under ``base``, as the runs
    ``Campaign`` reads. The bundle keeps one stdout per unit (the attempt it was
    read from, named in the stream's circuit line), the stdout of its other
    classifiable attempts and the stderr of every failed attempt, so each
    report entry gets the stream of its own attempt and nothing else.
    Returns the runs and their ``ngspice_init`` settings. A bundle with Q3
    model experiments is refused: their streams are archived apart and are not
    replayed, so reading it would drop that evidence."""
    bundle = HERE / "records" / record_id
    if (bundle / "model-experiments.json.gz").is_file():
        raise SystemExit(f"record {record_id} holds Q3 model experiments (model-experiments.json.gz); "
                         "--from supports only records without them")

    def load(name: str) -> dict:
        path = bundle / name
        return json.loads(gzip.decompress(path.read_bytes())) if path.is_file() else {}

    stdout, stderr = load("stdout.json.gz"), load("stderr.json.gz")
    others, failed = load("stdout-other-attempts.json.gz"), load("stderr-failed.json.gz")

    def stream_of(uid: str, attempt: int) -> str:
        other = others.get(uid, {}).get(str(attempt))
        if other is not None:
            return other
        kept = stdout.get(uid, "")
        found = re.search(r"^Circuit: .* attempt (\d+)\s*$", kept, re.MULTILINE)
        return kept if found and int(found[1]) == attempt else ""

    runs, inits = [], {}
    jobs = load("reports.json.gz")
    reject_repeated_passes([(int(j["attempt"]), j["report"]) for j in jobs], f"record {record_id}")
    for job in jobs:
        attempt = int(job["attempt"])
        directory = base / str(job["directory"])
        report = job["report"]
        inits[str(directory)] = job.get("ngspice_init")
        passed = {e["id"] for e in report["units"] if e.get("status") == "pass"}
        runs.append((attempt, directory, report,
                     lambda uid, a=attempt: stream_of(uid, a),
                     # A failed run of the same unit and attempt in another job is not this one's.
                     lambda uid, a=attempt, ok=passed: stderr.get(uid, "") if uid in ok
                     else failed.get(str(a), {}).get(uid, stderr.get(uid, ""))))
    if not runs:
        raise SystemExit(f"record {record_id} has no archived reports")
    return runs, inits


def fmt(value, scale: float = 1.0, digits: int = 3) -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def attempt_text(attempt: int) -> str:
    options, step, cold_q3 = run.SOLVERS[attempt]
    text = f"`.options {options}`" if options else "no `.options` line"
    if step != 1:
        text += f", every largest step cut to {step:g} of the deck's own"
    return text + (" and Q3 simulated without self-heating (`selft=0`)" if cold_q3 else "")


def abort_line(text: str) -> str | None:
    for line in text.splitlines():
        if ABORT_RE.search(line):
            return " ".join(line.split()).removeprefix("doAnalyses: TRAN: ")
    return None


def failure_text(attempt: int, entry: dict, stderr: str, uid: str = "") -> str:
    tail = "\n".join(d.get("message", "") for d in entry.get("diagnostics", []))
    line = abort_line(stderr) or abort_line(tail)
    nan = "; the VBIC temperature limiter received NaN first" * (
        "temperature limiting function received NaN" in stderr)
    codes = {d.get("code") for d in entry.get("diagnostics", [])}
    if line is None and "batch_job_interrupted" in codes:
        line = ("batch job interrupted (Spot reclaimed) before this unit's completion was "
                "verified; its partial output is not a result")
    if entry.get("timed_out"):
        timeout = run.job_size(run.units_by_id()[uid].group)[1] if uid else 600
        line = f"killed at the {timeout:g} s deck timeout"
    model = "Q3 `selft=0` model variant" if run.SOLVERS[attempt][2] else "schematic Q3 model"
    return f"attempt {attempt}, {model}: " + (line or "cause unverified (no abort line kept)") + nan


def status_label(entry: dict) -> str:
    codes = ", ".join(d.get("code", "?") for d in entry.get("diagnostics", []))
    label = f"{entry.get('status')} ({codes or 'no diagnostic'})"
    return label + (f", exit {entry['exit_code']}" if entry.get("exit_code") is not None else "")


# --- criteria ---------------------------------------------------------------------------------

def started(v: dict, dc_ref: float | None, band: bool = True) -> bool | None:
    """Q1 current at or above the threshold and, with ``band``, `vref` within
    the band of the same-campaign DC value. A mismatch draw is judged on its
    current alone (``band=False``): its `vref` spread is the measurement, not
    a verdict. ``None`` when an input is missing."""
    dc_ref = v.get("vref_dc", dc_ref)
    ic1, vref = v.get("ic1_end"), v.get("vref_end")
    if ic1 is None or vref is None:
        return None
    if not band:
        return ic1 >= run.ACTIVE_IC_A
    if dc_ref is None or dc_ref <= 0:
        return None
    return ic1 >= run.ACTIVE_IC_A and dc_ref * (1 - run.BAND) <= vref <= dc_ref * (1 + run.BAND)


def released_before_dip(v: dict, dc_ref: float | None) -> str:
    """Whether the unit was in the correct state 1 us before the fall."""
    sample = {"ic1_end": v.get("ic1_predip"), "vref_end": v.get("vref_predip")}
    ok = started(sample, v.get("vref_dc", dc_ref))
    return {True: "correct", False: "not correct", None: "undetermined"}[ok]


def wrong_state(v: dict, dc_ref: float | None) -> str:
    """A name for how the unit ended, when it is not the correct state."""
    dc_ref = v.get("vref_dc", dc_ref)
    ic1, vref = v.get("ic1_end"), v.get("vref_end")
    su = v.get("v_su_on_end")
    if ic1 is None or vref is None or dc_ref is None or dc_ref <= 0:
        return "undetermined"
    if ic1 < run.ACTIVE_IC_A:
        if vref < 0.5 * dc_ref:
            return "off: no Q1 current, vref collapsed"
        return "degenerate: no Q1 current, vref held up by R3 current alone"
    if su is not None and su > 0.5 * run.VC:
        return "startup switch still on: vref held high"
    return f"active but out of band ({(vref / dc_ref - 1) * 100:+.1f} %)"


def settling(v: dict, t_recover: float | None, dc_ref: float | None = None) -> tuple[float | None, float | None, float | None]:
    """(settling time s, overshoot V, undershoot V) after the recovery at ``t_recover``."""
    if t_recover is None or v.get("vref_end") is None:
        return None, None, None
    last_out = v.get("t_last_out_dc")
    t_settle = None
    if last_out is not None and v.get("vref_dc", 0) > 0:
        t_settle = max(last_out - t_recover, 0.0)
    elif dc_ref and dc_ref > 0 and "vmin_rec" in v and "vmax_rec" in v:
        # Legacy decks retained both extrema. They can prove a zero settling
        # time, but cannot locate a crossing of the DC band.
        if dc_ref * (1 - run.BAND) <= v["vmin_rec"] <= v["vmax_rec"] <= dc_ref * (1 + run.BAND):
            t_settle = 0.0
    over = None if v.get("vmax_rec") is None else v["vmax_rec"] - v["vref_end"]
    under = None if v.get("vmin_rec") is None else v["vref_end"] - v["vmin_rec"]
    return t_settle, over, under


def lacks_recovery(u: run.Unit, v: dict, dc_ref: float | None) -> bool:
    """Whether a recovering waveform lacks its extrema, or lacks a settling time
    its end state calls for."""
    if u.kind != "wave" or run.WAVES[u.name].t_recover is None:
        return False
    if "vmax_rec" not in v or "vmin_rec" not in v:
        return True
    return (started(v, dc_ref) is not False
            and settling(v, run.WAVES[u.name].t_recover, dc_ref)[0] is None)


def extrapolation(v: dict) -> str:
    """The label of an active end state whose Q1 or Q2 VBE (the diode-connected
    `na` and `ne` nodes) is below the model's range; empty otherwise."""
    q1, q2 = v.get("v_na_end"), v.get("v_ne_end")
    if q1 is None or q2 is None or v.get("ic1_end", 0) < run.ACTIVE_IC_A:
        return ""
    if min(q1, q2) >= run.VBE_FLOOR:
        return ""
    return f"model extrapolation: VBE Q1/Q2 {q1:.4f}/{q2:.4f} V"


def extrapolation_note() -> str:
    return (f"- **Model range**: the npn13G2 forward-active VBE range starts at {run.VBE_FLOOR:g} V "
            "(`design/por_vref-sizing.md`). A result labelled *model extrapolation* keeps its "
            "electrical state verdict, but Q1 or Q2 sits below that range at the end of the hold.")


def dc_reference(dc: dict, corner: str, temp: int) -> float | None:
    return dc.get((corner, temp), {}).get("vref_120")


def lowest_in_tolerance(v: dict) -> str:
    top = v.get("vdd_out_max")
    if top is None:
        return "n/a"
    if top >= run.DC_TOP - run.DC_STEP / 2:
        return "none"
    if top < run.DC_BOTTOM:
        return f"<= {run.DC_BOTTOM:.3f}"
    return f"{top + run.DC_STEP:.3f}"


def stats(values: list[float]) -> dict:
    """count, mean, sample sigma, min, max of a list; sigma is None below two values."""
    if not values:
        return {"n": 0, "mean": None, "sigma": None, "min": None, "max": None}
    return {"n": len(values), "mean": statistics.fmean(values),
            "sigma": statistics.stdev(values) if len(values) > 1 else None,
            "min": min(values), "max": max(values)}


def sgn(value, scale: float, digits: int, unit: str) -> str:
    return "n/a" if value is None else f"{value * scale:+.{digits}f}{unit}"


def plain(value, scale: float, digits: int, unit: str = "") -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}{unit}"


# --- sections ----------------------------------------------------------------------------------

def fleet_lines(campaign: Campaign) -> list[str]:
    lines = [f"- Uncollected units: {job.description()}." for job in campaign.pending]
    groups = defaultdict(int)
    for _, _, report in campaign.jobs:
        env = report.get("environment") or {}
        remote = env.get("remote") or {}
        if remote.get("job_id"):
            key = tuple(str(remote.get(k) or "unknown") for k in ("instance_type", "capacity", "state"))
            groups[(*key, str(env.get("max_workers") or "unknown"))] += 1
    for (instance, capacity, state, workers), count in sorted(groups.items()):
        lines.append(f"- Fleet: {count} job(s) on `{instance}` ({capacity}), "
                     f"worker pool {workers}, state {state}.")
    if any(len(r["units"]) < r.get("unit_count", 0) for _, _, r in campaign.jobs):
        lines.append("- Report scope: each report in `reports.json.gz` lists only this record's units "
                     "of its job; its header counters (`unit_count`, `passed`, `errored`, `timed_out`, "
                     "`status`) and the job state above describe the whole submitted job.")
    threads = defaultdict(int)
    for init in campaign.thread_settings.values():
        threads["; ".join(f"`{line}`" for line in init or []) or "none requested"] += 1
    for setting, count in sorted(threads.items()):
        lines.append(f"- Simulator threads per deck worker (`options.ngspice_init`): {setting}, "
                     f"{count} job(s).")
    return lines


def criteria_lines() -> list[str]:
    return [
        "", "## Criteria", "",
        f"- **Supplies**: every waveform at the {run.VC:g} V nominal rail only. The `od` bottoms "
        f"are `vfall` - 50 mV with **`vfall` = {run.VFALL:g} V**, the reset path's typical falling "
        "trip (`design/por_reset-sizing.md`); the reference alone has no trip.",
        f"- **Active current**: Q1 collector current >= {run.ACTIVE_IC_A * 1e6:g} uA.",
        f"- **Settling band**: +/-{run.BAND:.0%} of the reference's own DC `v(vref)` at "
        f"{run.VC:g} V, same corner and temperature. Timed decks sweep the full circuit first, "
        "then reset before the transient. Earlier decks use the companion DC unit for state "
        "classification and have no DC-referenced timing scalar.",
        "- **Correct state** at a sample time: active current AND `v(vref)` inside the band.",
        extrapolation_note(),
        "- **Wrong state** at the end: anything else, named by `wrong_state` below with the "
        "node voltages. A `nostartup` copy or a mismatch draw that never reached the "
        "correct state before a dip is a *start-up* miss, not a *restart* miss.",
        "- **Settling time**: from the end of the last return to the corner supply (the end of "
        "the ramp for a plain ramp) to the last instant `v(vref)` is outside the band; 0 when "
        "it never leaves the band after that instant. It is read only for a correct end state.",
        "- **Overshoot**: the largest `v(vref)` after the recovery minus its end value. "
        "**Undershoot**: the end value minus the smallest `v(vref)` over the same recovery window. "
        "Both relative to the end value, so a restart from 0 V shows its start-up overshoot.",
        "- **Time step**: the section 3 fine step (a tenth of the falling edge) from 100 ns before "
        f"the fall through the bottom hold and the first {run.FINE_RETURN_S * 1e6:g} us of the "
        "return; the section 3 ramp step over a fast ramp and the first "
        f"{run.HOLD_FINE_S * 1e6:g} us of its hold; elsewhere at most {run.ORDINARY_STEP * 1e6:g} us, "
        f"or {run.SLOW_STEP * 1e6:g} us on a deck with a 12 V/s segment. A bottom hold longer than "
        f"{run.LONG_HOLD_S * 1e3:g} ms keeps the fine step only for its first {run.BOTTOM_FINE_S * 1e6:g} us "
        "and again around the return, and runs at the ordinary step in between. Each unit prints the "
        "largest step it took inside and outside the fine window.",
        "",
    ]


def dc_lines(dc: dict) -> list[str]:
    out = ["", "## DC reference (full circuit, continuation from 1.32 V down)", "",
           f"DC sweep {run.DC_TOP} V down to {run.DC_BOTTOM} V in {run.DC_STEP * 1000:g} mV steps: "
           "where an already-started reference holds. Timed decks repeat this calibration "
           "before the transient.", "",
           "| corner | T (C) | vref 1.20 V | I_C(Q1) (uA) | IDD (uA) | lowest VDD in tolerance (V) |",
           "|---|---|---|---|---|---|"]
    for (corner, temp), v in sorted(dc.items()):
        if v:
            out.append(f"| {corner} | {temp} | {fmt(v.get('vref_120'), 1, 4)} "
                       f"| {fmt(v.get('ic1_120'), 1e6)} | {fmt(v.get('idd_120'), -1e6)} "
                       f"| {lowest_in_tolerance(v)} |")
    labelled = [f"{c}/{t}: {extrapolation({**v, 'ic1_end': v.get('ic1_120', 0)})}"
                for (c, t), v in sorted(dc.items())
                if v and extrapolation({**v, "ic1_end": v.get("ic1_120", 0)})]
    if labelled:
        out += ["", "DC points outside the model range: " + "; ".join(labelled) + "."]
    return out


def wave_row(w, v: dict, dc_ref: float | None, variant: str) -> str:
    """One table row: end state, settling, over- and undershoot, with the
    pre-dip state for the control."""
    if not v:
        label = "no result" if v is None else "undetermined"
        return f"- | - | - | - | {label} | - | - | -"
    if w.wid == "qs-sweep":
        return (f"{plain(v.get('vref_hold'), 1, 4)} | {plain(v.get('vdd_dropout'), 1, 3)} "
                f"| {plain(v.get('vref_end'), 1, 4)} | {plain(v.get('ic1_end'), 1e6, 3)} "
                "| no return (ends at 0.40 V) | - | - | -")
    pre = released_before_dip(v, dc_ref) if w.t_recover is not None and w.stim.bottom_v is not None else "-"
    verdict = started(v, dc_ref)
    t_settle, over, under = settling(v, w.t_recover, dc_ref)
    state = "undetermined"
    if verdict is True:
        state = "correct"
    elif verdict is False:
        state = f"**{wrong_state(v, dc_ref)}**"
    if verdict is not None and extrapolation(v):
        state += f" ({extrapolation(v)})"
    timing = plain(t_settle, 1e6, 1, " us") if verdict is True else "-"
    return (f"{pre} | {plain(v.get('vref_bottom'), 1, 3)} | {plain(v.get('vref_end'), 1, 4)} "
            f"| {plain(v.get('ic1_end'), 1e6, 3)} | {state} | {timing} "
            f"| {sgn(over, 1e3, 1, ' mV')} | {sgn(under, 1e3, 1, ' mV')} |")


def wave_tables(campaign: Campaign, dc: dict, variant: str) -> list[str]:
    out = []
    for corner in run.CORNERS:
        for temp in run.TEMPS:
            tail = f"{corner}_{str(temp).replace('-', 'm')}"
            wids = run.WAVES if variant == "full" else run.CONTROL_WAVES
            rows = []
            for wid in wids:
                uid = f"{variant}_{wid}_{tail}"
                v = campaign.measured.get(uid)
                if uid in campaign.incomplete:
                    v = {}  # report exists but lacks the endpoint measurements
                rows.append((wid, v))
            out += ["", f"### {variant}, {corner}, {temp} C", "",
                    "| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) "
                    "| I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |",
                    "|---|---|---|---|---|---|---|---|---|"]
            dc_ref = dc_reference(dc, corner, temp)
            for wid, v in rows:
                out.append(f"| `{wid}` | " + wave_row(run.WAVES[wid], v, dc_ref, variant))
            missing = [wid for wid, v in rows if v is None]
            if missing:
                out += ["", f"No result for {len(missing)}: " + ", ".join(f"`{m}`" for m in missing)]
    return out


def step_lines(campaign: Campaign) -> list[str]:
    """The largest steps the units took, against the limits they were given."""
    inside, outside, worst_in, worst_out = 0.0, 0.0, "", ""
    for uid, v in campaign.measured.items():
        if campaign.grid[uid].kind != "wave":
            continue
        w = run.WAVES[campaign.grid[uid].name]
        limit = w.fine[0][2] if w.fine else None
        if limit and v.get("step_window") is not None and v["step_window"] > inside:
            inside, worst_in = v["step_window"], f"`{uid}` (limit {limit * 1e9:.4g} ns)"
        if v.get("step_out") is not None and v["step_out"] > outside:
            outside, worst_out = v["step_out"], f"`{uid}` (limit {w.tmax * 1e6:g} us)"
    out = []
    if worst_in:
        out.append(f"- Largest step inside a fine window: {inside * 1e9:.4g} ns, {worst_in}.")
    if worst_out:
        out.append(f"- Largest step outside: {outside * 1e6:.4g} us, {worst_out}.")
    return out or ["- No time-step measurements available."]


def restart_summary(campaign: Campaign, dc: dict) -> list[str]:
    """Counts for the full circuit and the nostartup control over the dips."""
    out = ["", "## Restart verdicts over every dip", ""]
    for variant in run.VARIANTS_WAVE:
        restarts = dict(cases=0, correct=0, wrong=0, never=0, off_band=0, undetermined=0, wrong_after_correct=[])
        extrapolated = 0
        for uid in sorted(campaign.measured.keys() | campaign.incomplete.keys()):
            v = campaign.measured.get(uid, {})
            u = campaign.grid[uid]
            if u.variant != variant or u.kind != "wave":
                continue
            w = run.WAVES[u.name]
            if w.t_recover is None or w.stim.bottom_v is None:
                continue
            pre = released_before_dip(v, dc_reference(dc, u.corner, u.temp))
            verdict = started(v, dc_reference(dc, u.corner, u.temp))
            restarts["cases"] += 1
            extrapolated += bool(extrapolation(v))
            if pre == "undetermined":
                restarts["undetermined"] += 1
                continue
            if pre != "correct":
                restarts["never" if v.get("ic1_predip", 0) < run.ACTIVE_IC_A else "off_band"] += 1
                continue
            if verdict is True:
                restarts["correct"] += 1
            elif verdict is False:
                restarts["wrong"] += 1
                restarts["wrong_after_correct"].append(uid)
            else:
                restarts["undetermined"] += 1
        out.append(f"- **{variant}**: {restarts['cases']} reported dip units; correct before "
                   f"the dip and correct after it: {restarts['correct']}; correct before and "
                   f"**wrong after**: {restarts['wrong']}; not correct before the dip (so no "
                   f"restart was asked of it): {restarts['never'] + restarts['off_band']}, of which "
                   f"{restarts['never']} never started (no Q1 current {run.PREDIP_S * 1e6:g} us before "
                   f"the fall) and {restarts['off_band']} were active but outside the band; "
                   f"undetermined: {restarts['undetermined']}."
                   + (f" Of these units, {extrapolated} end in a model extrapolation."
                      if extrapolated else ""))
        if variant == "nostartup":
            out.append("  - Failed restarts (correct before, wrong after): "
                       + (", ".join(f"`{x}`" for x in restarts["wrong_after_correct"]) or "none"))
    return out


def discharge_lines(campaign: Campaign) -> list[str]:
    """Node voltages at the end of a 0 V bottom: partly discharged or not."""
    out = ["", "## Partly discharged restart (0 V dips)", "",
           "DUT node voltages (V) at the end of the bottom hold, just before the return, for the "
           "full circuit at tt / 27 C, and the supply at the same instant. `z-10ms-12Vps` holds "
           "0 V for 10 ms and is the discharged reference; `z-1us-100ns` holds it for 1 us.", "",
           "| waveform | vdd | na | ne | vg | nb | nl | tail | nbias | su_c | su_s | su_on |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for wid in ("z-1us-100ns", "z-3us-100ns", "z-100us-100ns", "z-1us-0p12Vpus", "z-10ms-12Vps"):
        for corner, temp in (("tt", 27), ("ss", -40), ("ff", 125)):
            v = campaign.measured.get(f"full_{wid}_{corner}_{str(temp).replace('-', 'm')}")
            if not v:
                continue
            cells = [plain(v.get("vdd_bottom"), 1, 4)] + [
                plain(v.get(f"v_{n}_bottom"), 1, 4)
                for n in ("na", "ne", "vg", "nb", "nl", "tail", "nbias", "su_c", "su_s", "su_on")]
            out.append(f"| `{wid}` {corner}/{temp} | " + " | ".join(cells) + " |")
    return out


def mm_points(campaign: Campaign) -> dict[tuple[str, int, str], list[tuple[int, dict | None]]]:
    """Every mismatch point's full-circuit draws: ``(seed, values or None)`` by
    seed; ``None`` is a draw with no classifiable result."""
    points = defaultdict(list)
    for uid in sorted(campaign.entries):
        u = campaign.grid[uid]
        if u.kind == "mm" and u.variant == "full":
            points[(u.corner, u.temp, u.name)].append((u.seed, campaign.measured.get(uid)))
    return {key: sorted(draws) for key, draws in points.items()}


def point_summary(campaign: Campaign, corner: str, temp: int, ramp: str) -> dict:
    """The populations and statistics one mismatch point reports."""
    draws = mm_points(campaign).get((corner, temp, ramp), [])
    plain = mm_plain(campaign, corner, temp, ramp)
    classified = [(k, v) for k, v in draws if v is not None]
    ok = [(k, v) for k, v in classified if started(v, plain, band=False)]
    ramp_s = run.MM_RAMPS[ramp][0]
    return {"corner": corner, "temp": temp, "ramp": ramp, "draws": draws, "plain": plain,
            "classified": classified, "ok": ok,
            "bad": [k for k, v in classified if started(v, plain, band=False) is False],
            "unfinished": [k for k, v in draws if v is None],
            "settled": stats([v["vref_end"] for _, v in ok]),
            "endpoints": stats([v["vref_end"] for _, v in classified]),
            "peak": stats([v["vref_peak"] for _, v in ok if "vref_peak" in v]),
            "activation": stats([run.VC * min(1.0, max(0.0, v["t_active"] / ramp_s))
                                 for _, v in ok if "t_active" in v])}


def point_text(p: dict) -> str:
    """One point's line: counts, the started draws' spread and the controls."""
    outside = sum(bool(extrapolation(v)) for _, v in p["ok"])
    s = p["settled"]
    return (f"**{p['corner']}, {p['temp']} C, `{p['ramp']}`**: {len(p['draws'])} draws attempted, seeds "
            f"{min(k for k, _ in p['draws'])} to {max(k for k, _ in p['draws'])}; {len(p['classified'])} "
            f"classified, {len(p['unfinished'])} unfinished or incomplete; started {len(p['ok'])}, "
            f"**not started {len(p['bad'])}**"
            + (f" (seeds {', '.join(map(str, p['bad']))})" if p["bad"] else "")
            + f"; `vref` mean {fmt(s['mean'], 1, 4)} V, sigma {fmt(s['sigma'], 1e3, 2)} mV, "
            f"min {fmt(p['endpoints']['min'], 1, 4)} max {fmt(p['endpoints']['max'], 1, 4)}; "
            f"plain-section value {fmt(p['plain'], 1, 4)} V; `vref` peak mean {fmt(p['peak']['mean'], 1, 3)} V "
            f"sigma {fmt(p['peak']['sigma'], 1e3, 1)} mV; supply at activation mean "
            f"{fmt(p['activation']['mean'], 1, 3)} V sigma {fmt(p['activation']['sigma'], 1e3, 1)} mV."
            + (f" Model extrapolation (Q1 or Q2 VBE below {run.VBE_FLOOR:g} V) in {outside} started draws."
               if outside else ""))


def mm_tables(campaign: Campaign) -> list[str]:
    out = ["", "## Mismatch: 200 draws at tt, ss and ff, -40 / 27 / 125 C", "",
           "Each deck carries `.options seed=<k>` after the title line, the PDK `*_mismatch` "
           "sections and `mm_ok` at its default of 1 on every instance, so the same die `k` is "
           "drawn at every point. Means and sample sigmas use started draws with the indicated "
           "measurement. The end-voltage range includes both started and failed starts. "
           "Unfinished or incomplete draws lack the measurements to classify their state. `vref` is the "
           "end of the hold (200 ms after a 100 ms ramp, 300 us after a 10 us ramp).", ""]
    points = {(c, t, r): point_summary(campaign, c, t, r) for c, t, r in mm_points(campaign)}
    worst_sigma, worst_fail = None, None
    for (corner, temp, ramp), p in sorted(points.items()):
        s = p["settled"]
        if s["sigma"] is not None and (worst_sigma is None or s["sigma"] > worst_sigma[0]):
            worst_sigma = (s["sigma"], corner, temp, ramp)
        if p["classified"] and (worst_fail is None or len(p["bad"]) > worst_fail[0]):
            worst_fail = (len(p["bad"]), corner, temp, ramp, len(p["classified"]))
        out += [point_text(p), ""]
    if not points:
        out += ["No schematic mismatch draw has a collected endpoint in this campaign.", ""]
    if worst_sigma:
        out += [f"Largest `vref` spread among the draws that finished: **{worst_sigma[1]} / "
                f"{worst_sigma[2]} C / `{worst_sigma[3]}`** at {worst_sigma[0] * 1e3:.2f} mV (1 sigma).", ""]
    if worst_fail:
        out += [f"Most draws that did not start: **{worst_fail[1]} / {worst_fail[2]} C / "
                f"`{worst_fail[3]}`** with {worst_fail[0]} of {worst_fail[4]} classified draws.", ""]
    return out


def mm_plain(campaign: Campaign, corner: str, temp: int, ramp: str) -> float | None:
    """The plain-section transient's `vref` at the end of its hold: the band
    centre for a mismatch draw's state description (``corner`` may carry `_mm``)."""
    v = campaign.measured.get(f"plain_{ramp}_{corner.removesuffix('_mm')}_{str(temp).replace('-', 'm')}")
    return v.get("vref_end") if v else None


def mm_uid(corner: str, temp: int, ramp: str, seed: int) -> str:
    return f"full_{ramp}_{corner}_{str(temp).replace('-', 'm')}_s{seed:03d}"


def point_complete(p: dict) -> bool:
    """Whether every seed 1 to ``MM_SAMPLES`` of a point has a classified result."""
    return set(range(1, run.MM_SAMPLES + 1)) <= {k for k, _ in p["classified"]}


def point_status(p: dict) -> str:
    if point_complete(p):
        return "completed"
    done = sum(k <= run.MM_SAMPLES for k, _ in p["classified"])
    return f"partial ({done} of {run.MM_SAMPLES} seeds classified)"


def mm_point_lines(campaign: Campaign) -> list[str]:
    """One mismatch point completed on the slow ramp (``MM_POINT``): its count
    against the fast ramp at the same point, the per-seed table with each
    result's origin, attempt and deck, the selection the original aborts made,
    and the cross-check of a second setting."""
    corner, temp = MM_POINT
    slow = point_summary(campaign, corner, temp, "slow100ms")
    fast = point_summary(campaign, corner, temp, "fast10us")
    for ramp, p in (("slow100ms", slow), ("fast10us", fast)):
        if not p["draws"]:
            raise SystemExit(f"mm-point needs reports of {corner}, {temp} C on both ramps and has none "
                             f"for `{ramp}`: add --from RECORD for the record that drew it")
    drawn = {mm_uid(corner, temp, "slow100ms", k) for k, _ in slow["draws"] if k <= run.MM_SAMPLES}
    if not campaign.bundles or drawn - campaign.baseline_drawn:
        raise SystemExit("mm-point compares against the record that drew the point: name it with "
                         "--from RECORD (its bundle must report every `slow100ms` seed)")
    s, f = slow["settled"], fast["settled"]
    out = ["", f"## The point: {corner}, {temp} C, `slow100ms` {point_status(slow)}",
           "", point_text(slow), "",
           f"- **Distinct classified seeds on `slow100ms`: {len(slow['classified'])}** of "
           f"{len(slow['draws'])} attempted"
           + (f"; unfinished: {len(slow['unfinished'])}." if slow["unfinished"] else "; none unfinished.")]
    extra = [k for k, _ in slow["draws"] if k > run.MM_SAMPLES]
    if extra:
        out += [f"- Seeds above {run.MM_SAMPLES} are used: {len(extra)} (seeds {min(extra)} to "
                f"{max(extra)}). The {len(slow['unfinished'])} original seeds still unfinished are "
                "listed below and are not replaced silently."]
    else:
        out += [f"- No seed above {run.MM_SAMPLES} is drawn: every classified seed is one of the "
                f"{run.MM_SAMPLES} the earlier record drew, so no draw replaces an aborted one."]
    fast_map = dict(fast["classified"])
    gaps = [(v["vref_end"] - fast_map[k]["vref_end"], k) for k, v in slow["classified"] if k in fast_map]
    difference = s['mean'] - f['mean'] if s['mean'] is not None and f['mean'] is not None else None
    out += ["", f"**The {len(fast['draws'])}-seed `fast10us` result at the same point**:", "", point_text(fast), "",
            f"- `slow100ms` against `fast10us`: {len(slow['classified'])} against {len(fast['classified'])} "
            f"classified; `vref` mean {fmt(s['mean'], 1, 4)} V against {fmt(f['mean'], 1, 4)} V "
            f"({sgn(difference, 1e3, 2, ' mV')}); sample sigma {fmt(s['sigma'], 1e3, 2)} mV against "
            f"{fmt(f['sigma'], 1e3, 2)} mV."]
    if gaps:
        worst, seed = max((abs(g), k) for g, k in gaps)
        within = sum(abs(g) <= 1e-7 for g, _ in gaps)
        out += [f"- Over the {len(gaps)} seeds classified on both ramps, {within} settle to the same "
                f"voltage within 100 nV (median {statistics.median(abs(g) for g, _ in gaps) * 1e9:.4g} nV)."]
        if worst > 1e-7:
            uid = mm_uid(corner, temp, "slow100ms", seed)
            others = [c.values["vref_end"] for c in campaign.superseded.get(uid, {}).values()]
            out += [f"  - The largest gap is seed {seed} at {worst * 1e3:.2f} mV: its `su_on` node, "
                    f"the startup switch's gate, reads {fmt(campaign.measured[uid].get('v_su_on_end'), 1, 3)} V "
                    f"at 200 ms against {fmt(fast_map[seed].get('v_su_on_end'), 1, 3)} V at 300 us, so on "
                    "that die the startup circuit has not fully released by the end of the slow ramp's hold"
                    + (f"; two solver settings agree on that value within "
                       f"{max(abs(v - campaign.measured[uid]['vref_end']) for v in others) * 1e9:.4g} nV."
                       if others else ".")]
    # The seeds the baseline left unfinished, and those of them with a result now.
    aborted = sorted(k for k, _ in slow["draws"]
                     if mm_uid(corner, temp, "slow100ms", k) in campaign.baseline_unfinished)
    recovered = [k for k in aborted if mm_uid(corner, temp, "slow100ms", k) in campaign.measured]
    if recovered:
        first = stats([fast_map[k]["vref_end"] for k in aborted if k in fast_map])
        rest = stats([v["vref_end"] for k, v in fast["classified"] if k not in aborted])
        gap = first['mean'] - rest['mean'] if first['n'] and rest['n'] else None

        def left_out(p: dict) -> float | None:
            """The point's mean less its mean without the retried seeds."""
            kept = stats([v["vref_end"] for k, v in p["ok"] if k not in aborted])
            return p["settled"]["mean"] - kept["mean"] if kept["n"] else None

        out += [f"- **Selection the original aborts made**: the {len(aborted)} seeds that aborted on "
                f"`slow100ms` at every setting the earlier record tried are not a random subset of the "
                f"{run.MM_SAMPLES}: on `fast10us` their `vref` mean is "
                f"{fmt(first['mean'], 1, 4)} V (sigma {fmt(first['sigma'], 1e3, 2)} mV, n = {first['n']}) "
                f"against {fmt(rest['mean'], 1, 4)} V (sigma {fmt(rest['sigma'], 1e3, 2)} mV, n = {rest['n']}) "
                f"for the other seeds, a difference between the two groups of {sgn(gap, 1e3, 2, ' mV')}. "
                f"Including them moves the mean from that of the other seeds by "
                f"{sgn(left_out(fast), 1e3, 2, ' mV')} on `fast10us` and "
                f"{sgn(left_out(slow), 1e3, 2, ' mV')} on `slow100ms`. No replacement seeds were drawn, "
                "so what drawing others in their place would have given is not known."
                + (f" {len(aborted) - len(recovered)} of the {len(aborted)} are still unfinished on "
                   "`slow100ms`." if len(recovered) < len(aborted) else "")]
    cross = {}
    for k, v in slow["classified"]:
        uid = mm_uid(corner, temp, "slow100ms", k)
        for a, c in campaign.superseded.get(uid, {}).items():
            if run.SOLVERS[a] != run.SOLVERS[campaign.attempts[uid]]:
                cross.setdefault(k, []).append((a, abs(c.values["vref_end"] - v["vref_end"])))
    if cross:
        runs_ = [r for found in cross.values() for r in found]
        attempts = sorted({a for a, _ in runs_})
        out += [f"- **Cross-check at a second setting**: {len(cross)} of the point's seeds also "
                "finished at attempt " + ", ".join(str(a) for a in attempts) + " ("
                + "; ".join(attempt_text(a) for a in attempts) + "); their end voltages agree with "
                f"the results read here within {max(d for _, d in runs_) * 1e9:.4g} nV. "
                "The record reads the first setting that finished each draw and keeps the other in "
                "`stdout-other-attempts.json.gz`.", ""]
    out += ["", "### Every seed of the point", "",
            "`vref` and `I_C(Q1)` at the end of the hold. *Read from* names the record whose bundle "
            "holds the stream; the attempt is the solver setting and the deck is its SHA-256 prefix. "
            "The last column is the same die's end voltage on the slow ramp less its value on the "
            "fast ramp.", "",
            "| seed | `slow100ms` read from | attempt | deck | vref end (V) | I_C(Q1) end (uA) | started "
            "| `fast10us` read from | attempt | vref end (V) | slow - fast (nV) |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]

    def cells(uid: str) -> list[str]:
        v = campaign.measured.get(uid)
        entry = campaign.entries.get(uid, {})
        origin = campaign.origin(uid)
        source = f"record `{origin}`" if origin else "this record"
        head = [source, str(campaign.attempts.get(uid, "")), str(entry.get("deck_sha256", ""))[:12]]
        if v is None:
            return head + ["unfinished", "unfinished", "-"]
        return head + [fmt(v["vref_end"], 1, 6), fmt(v["ic1_end"], 1e6, 4),
                       {True: "yes", False: "**no**", None: "undetermined"}[started(v, None, band=False)]]

    seeds = sorted({k for k, _ in slow["draws"]} | {k for k, _ in fast["draws"]})
    for k in seeds:
        us, uf = mm_uid(corner, temp, "slow100ms", k), mm_uid(corner, temp, "fast10us", k)
        vs, vf = campaign.measured.get(us), campaign.measured.get(uf)
        gap = None if vs is None or vf is None else (vs["vref_end"] - vf["vref_end"]) * 1e9
        right = cells(uf)
        right = [right[0], right[1], right[3]] if uf in campaign.entries else ["-"] * 3
        out.append(f"| {k} | " + " | ".join(cells(us) + right) + f" | {sgn(gap, 1, 1, '')} |")
    return out


def mm_control_lines(campaign: Campaign) -> list[str]:
    out = ["", "### Mismatch-off control and the resistor deviation", "",
           "`mm_off` is the mismatch deck with `mm_ok=0` on every instance, run at seeds 1 to "
           f"{run.MM_CONTROL_SAMPLES}; `plain` is the same transient under the plain sections. "
           "A spread of exactly 0 across the seeds is the control passing.", "",
           "| corner | T (C) | ramp | mm_off draws | mm_off vref spread (V) | mm_off mean vref (V) "
           "| plain vref (V) | mm_off - plain (mV) | mismatch mean (V) |",
           "|---|---|---|---|---|---|---|---|---|"]
    groups = defaultdict(list)
    for uid, v in campaign.measured.items():
        u = campaign.grid[uid]
        if u.kind == "mm" and u.variant == "mm_off":
            groups[(u.corner, u.temp, u.name)].append(v)
    for (corner, temp, ramp), draws in sorted(groups.items()):
        base = corner.removesuffix("_mm")
        vals = [d["vref_end"] for d in draws if d.get("vref_end") is not None]
        plain_v = mm_plain(campaign, base, temp, ramp)
        full = [v["vref_end"] for uid, v in campaign.measured.items()
                if uid.startswith(f"full_{ramp}_{base}_mm_") and f"_{str(temp).replace('-', 'm')}_s" in uid
                and v.get("vref_end") is not None and started(v, plain_v, band=False)]
        out.append(f"| {base} | {temp} | `{ramp}` | {len(vals)} | {plain(max(vals) - min(vals) if len(vals) > 1 else None, 1, 6)} "
                   f"| {fmt(stats(vals)['mean'], 1, 4)} | {fmt(plain_v, 1, 4)} "
                   f"| {sgn(stats(vals)['mean'] - plain_v if vals and plain_v else None, 1e3, 1, '')} "
                   f"| {fmt(stats(full)['mean'], 1, 4)} |")
    if not groups:
        out += ["", "No control draw has a result in this campaign.", ""]
    out += ["", "**Model limitations carried by every number above** (spec section 5):", "",
            "- `npn13G2` mismatch is one term, `agauss(1, 0.1, s)` on the VBIC area: a 10 % 1-sigma "
            "spread of every current that does not scale with emitter count (not a Pelgrom model). "
            "Q1 (`Nx=1`) and Q2 (`Nx=8`) therefore draw the same absolute spread, and no "
            "matched-device data says whether that over- or understates silicon. Every spread "
            "in this section depends on it.",
            "- `rppd` mismatch is `gauss(1, 1, s)` on the sheet-resistance, width and length "
            "sigma counts: its mean is 1, not 0, so a `_mismatch` section raises every resistor "
            "slightly even with the spread off. The `mm_off - plain` column measures that shift; "
            "the plain sections are unaffected.",
            "- `cap_cmim` mismatch is `agauss(1, 0.01, s)` scaled by 1/sqrt(area in um^2).",
            "- The MOS mismatch is the PDK's Pelgrom model (per instance, 1/sqrt(m L W)).",
            "- A draw is judged started on its Q1 current alone; no `vref` band applies to a "
            "mismatch draw, whose spread is the measurement.", ""]
    return out


def wrong_state_lines(campaign: Campaign, dc: dict) -> list[str]:
    """Every unit that ended in a wrong state: node voltages, the smallest
    repair, and the rerun that shows it."""
    out = ["", "## Wrong states and repairs", "",
           "Node voltages at the end of the hold (V). The repair for a `nostartup` unit is the "
           "startup circuit itself: the `full` unit of the same waveform, corner and temperature "
           "is the rerun. For a mismatch draw that did not start, the paired draw on the other "
           "ramp is tried, then the same seed under the `full` circuit's plain sections is not "
           "available (a plain section has no draw).", ""]
    rows = []
    for uid, v in sorted(campaign.measured.items()):
        u = campaign.grid[uid]
        if u.kind == "dc" or (u.kind == "mm" and u.variant != "full"):
            continue
        if not in_part(u, "mm" if not dc else "waves"):
            continue
        dc_ref = (mm_plain(campaign, u.corner, u.temp, u.name) if u.kind == "mm"
                  else dc_reference(dc, u.corner, u.temp))
        if u.kind == "wave" and run.WAVES[u.name].wid == "qs-sweep":
            continue
        if started(v, dc_ref, band=u.kind != "mm") is False:
            rows.append((uid, u, v, dc_ref))
    if not rows:
        return out + ["No wrong state was established from the available measurements.", ""]
    out += ["| unit | end state | na | ne | vg | nb | nl | tail | nbias | su_c | su_s | su_on "
            "| repair | rerun |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for uid, u, v, dc_ref in rows:
        nodes = [plain(v.get(f"v_{n}_end"), 1, 4)
                 for n in ("na", "ne", "vg", "nb", "nl", "tail", "nbias", "su_c", "su_s", "su_on")]
        repair, rerun = repair_of(campaign, u, dc)
        out.append(f"| `{uid}` | {wrong_state(v, dc_ref)} | " + " | ".join(nodes)
                   + f" | {repair} | {rerun} |")
    return out


def repair_of(campaign: Campaign, u, dc: dict) -> tuple[str, str]:
    if u.variant == "nostartup":
        twin = f"full_{u.name}_{u.corner}_{str(u.temp).replace('-', 'm')}"
        v = campaign.measured.get(twin)
        verdict = started(v, dc_reference(dc, u.corner, u.temp)) if v else None
        return ("the startup circuit (`full` variant, the smallest change: every other device is "
                "already present)", {True: f"`{twin}`: correct", False: f"`{twin}`: still wrong",
                                     None: f"`{twin}`: no result"}[verdict])
    if u.kind == "mm":
        other = [r for r in run.MM_RAMPS if r != u.name][0]
        twin = f"full_{other}_{u.corner}_{str(u.temp).replace('-', 'm')}_s{u.seed:03d}"
        v = campaign.measured.get(twin)
        verdict = started(v, None, band=False) if v else None
        return (f"the same die `{u.seed}` on the `{other}` ramp",
                {True: f"`{twin}`: correct", False: f"`{twin}`: still wrong",
                 None: f"`{twin}`: no result"}[verdict])
    return "none found: the full circuit on this waveform", "no rerun"


def unfinished_lines(campaign: Campaign) -> list[str]:
    out = []
    groups: dict[str, list[str]] = defaultdict(list)
    for uid, entry in campaign.unfinished.items():
        groups[status_label(entry)].append(uid)
    if groups:
        out += ["", "## Ran without finishing", "",
                "These units have no passing schematic-model attempt. "
                "Their partial output is kept in the bundle and is **not** read as a result "
                "anywhere above. Each attempt is followed by the engine line that says why.", ""]
        for label, ids in sorted(groups.items()):
            out.append(f"- Units with {label} ({len(ids)})")
            for uid in sorted(ids):
                out += [f"  - `{uid}`", *[f"    - {failure_text(n, *f, uid)}" for n, f in
                                          sorted(campaign.failures.get(uid, {}).items())]]
    recovered = sorted(campaign.failures.keys() & campaign.measured.keys())
    if recovered:
        out += ["", "### Failed attempts of units that also have a passing attempt", ""]
        for uid in recovered:
            out += [f"- `{uid}`", *[f"    - {failure_text(n, *f, uid)}" for n, f in
                                    sorted(campaign.failures[uid].items())]]
    if campaign.incomplete:
        out += ["", "## Undetermined units with incomplete output", ""]
        for uid, missing in sorted(campaign.incomplete.items()):
            out.append(f"- `{uid}` (attempt {campaign.attempts[uid]}): missing " + ", ".join(missing))
    return out


def attempt_lines(campaign: Campaign) -> list[str]:
    retried = sorted((uid, a) for uid, a in campaign.attempts.items()
                     if a > 0 or uid in campaign.superseded)
    if not retried:
        return []
    passed = [(uid, a) for uid, a in retried if a > 0 and uid in campaign.measured]
    repeated = [uid for uid, a in retried if a == 0 and uid in campaign.measured]
    unclassified = sum(uid not in campaign.measured for uid, _ in retried)
    out = ["", "## Solver attempts", "",
           "A unit that did not finish, or lacked a recovery measurement, was rerun at a later "
           "setting. It is read whole from the first schematic-model attempt with complete "
           "measurements, else from the first classifiable one:", ""]
    out += [f"- Attempt {n}: {attempt_text(n)}" for n in range(1, 1 + max(
        [a for _, a in retried] + [a for others in campaign.superseded.values() for a in others]))]
    out += ["", f"{len(passed)} of the {len(retried)} rerun units finished at a later attempt, "
            "so they ran with a different setting from the rest of the grid: "
            + (", ".join(f"`{uid}` (attempt {a})" for uid, a in passed) or "none")
            + f". {unclassified} have no classifiable result."
            + (f" {len(repeated)} ran more than once and are read from attempt 0: "
               + ", ".join(f"`{uid}`" for uid in repeated) + "." if repeated else ""), ""]
    for uid, others in sorted(campaign.superseded.items()):
        for attempt, c in sorted(others.items()):
            out.append(f"- `{uid}` is read from attempt {campaign.attempts[uid]}. Attempt {attempt} "
                       f"also classified, not used: vref end {fmt(c.values.get('vref_end'), 1, 4)} V, "
                       f"I_C(Q1) {fmt(c.values.get('ic1_end'), 1e6)} uA.")
    return out


def model_variant_lines(campaign: Campaign) -> list[str]:
    if not campaign.model_variants:
        return []
    out = ["", "## Q3 model experiment", "",
           f"Attempt {run.MODEL_VARIANT} disables Q3 self-heating (`selft=0`). The schematic tables and "
           "repair verdicts exclude these runs. Raw output is in `model-experiments.json.gz`.", ""]
    for uid, experiment in sorted(campaign.model_variants.items()):
        v = parse(experiment.stdout, {"vref_end", "vref_120"})
        out.append(f"- `{uid}` (attempt {experiment.attempt}, {status_label(experiment.entry)}), "
                   f"vref (V): {fmt(v.get('vref_end', v.get('vref_120')), 1, 4)}")
    return out


def coverage_lines(campaign: Campaign, part: str) -> list[str]:
    out = ["", "## Coverage", "", "| group | units | with a schematic-model result |", "|---|---|---|"]
    total = defaultdict(lambda: [0, 0])
    for u in run.units():
        if not in_part(u, part):
            continue
        total[u.group][0] += 1
        if u.uid in campaign.measured:
            total[u.group][1] += 1
    for group, (n, ok) in sorted(total.items()):
        out.append(f"| {group} | {n} | {ok} |")
    out.append(f"| **all** | {sum(n for n, _ in total.values())} | "
               f"{sum(ok for _, ok in total.values())} |")
    return out


#: record part -> the unit groups it covers; ``mm-point`` is one mismatch
#: point (both ramps and its controls) named by ``MM_POINT``.
PARTS = {"waves": ("full", "nostartup", "dc"), "mm": ("mm-tt", "mm-ss", "mm-ff", "mm-ctl")}
MM_POINT = ("ff_mm", -40)


def in_part(u, part: str) -> bool:
    if part == "mm-point":
        corner, temp = MM_POINT
        return u.kind == "mm" and u.temp == temp and u.corner in (corner, corner.removesuffix("_mm"))
    return u.group in PARTS[part]


def filter_campaign(campaign: Campaign, part: str) -> Campaign:
    """The same campaign restricted to one record part's units."""
    keep = {uid for uid, u in campaign.grid.items() if in_part(u, part)}
    for name in ("entries", "attempts", "streams", "errors", "measured", "failures", "incomplete", "model_variants",
                 "superseded"):
        setattr(campaign, name, {uid: v for uid, v in getattr(campaign, name).items() if uid in keep})
    campaign.untimed &= keep
    campaign.pending = [job._replace(units=job.units & keep) for job in campaign.pending if job.units & keep]
    campaign.unfinished = {uid: e for uid, e in campaign.unfinished.items() if uid in keep}
    campaign.jobs = [(a, d, {**r, "units": [e for e in r["units"] if e["id"] in keep]})
                     for a, d, r in campaign.jobs]
    campaign.jobs = [j for j in campaign.jobs if j[2]["units"]]
    selected = {str(d) for _, d, _ in campaign.jobs}
    selected |= {str(campaign.out_dir / job.directory) for job in campaign.pending}
    campaign.thread_settings = {d: init for d, init in campaign.thread_settings.items() if d in selected}
    return campaign


def startup_identity(sha: str, records: Path = HERE.parent / "por-vref-startup" / "records") -> str:
    """What the start-up records say about a netlist of hash ``sha``."""
    matching, other = [], []
    for path in sorted(records.glob("*.md")):
        found = re.search(r"DUT netlist: `design/por_vref\.spice`, sha256 `([0-9a-f]{64})`",
                          path.read_text())
        if found:
            (matching if found[1] == sha else other).append(f"`{path.stem}`")
    if matching:
        return "the same netlist as start-up record(s) " + ", ".join(matching)
    if other:
        return ("**differs** from every start-up record (" + ", ".join(other)
                + "), so they do not describe this circuit")
    return "no start-up record hash was found to compare it with"


def waves_markdown(campaign: Campaign, record_id: str) -> list[str]:
    raw = run.NETLIST.read_bytes()
    campaign.verify_decks(run.netlist_text(raw))
    dc = {(u.corner, u.temp): campaign.measured.get(u.uid, {})
          for u in run.units() if u.kind == "dc"}
    sha = hashlib.sha256(raw).hexdigest()
    out = [f"# Record {record_id}: por_vref on brown-outs, restarts and partly discharged restarts", "",
           "Characterization against **proposed** spec rows; no pass/fail verdict, no spec row or "
           "bound is claimed or changed, and the section 4 coverage ladder is not claimed. "
           "Schematic level, typical devices (no mismatch sampled; that is the companion mismatch "
           "record), no layout parasitics.",
           "",
           f"- DUT netlist: `design/por_vref.spice`, sha256 `{sha}`; {startup_identity(sha)}.",
           "- Units: `tt`, `ss`, `ff` at -40, 27, 125 C; the full circuit on every waveform, the "
           "`nostartup` copy on every dip and restart; the DC sweep at the same nine points.",
           "- Simulator: ngspice, `klt sim` deck-list requests, backend "
           f"`{campaign.report.get('backend', 'unknown')}`, one deck per unit, scalar output only.",
           f"- Initial transient solver setting: {attempt_text(0)}. The DC sweep decks carry none.",
           *fleet_lines(campaign),
           "- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` or forced "
           "bias. Every dip starts from a released W-100us power-up and a 2 ms hold.",
           *criteria_lines()]
    out += dc_lines(dc)
    out += ["", "## Waveforms on the full circuit", "",
            "Each table is one (corner, temperature) point. `qs-sweep` ends at 0.40 V and never "
            "returns, so it has no settling verdict: it shows `vref` at the end of the released "
            "hold, the supply at which `vref` left the band on the way down, and its end values.",
            *step_lines(campaign)]
    out += wave_tables(campaign, dc, "full")
    out += restart_summary(campaign, dc)
    out += ["", "## `nostartup` control on every dip and restart", "",
            "`nostartup` removes " + ", ".join(f"`{n[1:]}`" for n in STARTUP)
            + ". A copy that was not in the correct state before the dip never started and is "
            "not a failed restart; the column says which.", ""]
    out += wave_tables(campaign, dc, "nostartup")
    out += discharge_lines(campaign)
    out += wrong_state_lines(campaign, dc)
    out += attempt_lines(campaign)
    out += model_variant_lines(campaign)
    out += unfinished_lines(campaign)
    out += coverage_lines(campaign, "waves")
    return out


def mm_markdown(campaign: Campaign, record_id: str) -> list[str]:
    raw = run.NETLIST.read_bytes()
    campaign.verify_decks(run.netlist_text(raw))
    out = [f"# Record {record_id}: por_vref under device mismatch", "",
           "Characterization against **proposed** spec rows; no pass/fail verdict, no spec row or "
           "bound is claimed or changed, and the section 4 coverage ladder is not claimed. "
           "Schematic level, no layout parasitics.",
           "",
           f"- DUT netlist: `design/por_vref.spice`, sha256 `{hashlib.sha256(raw).hexdigest()}`.",
           f"- Corners: `{run.MM_CORNERS[0]}`, `{run.MM_CORNERS[1]}`, `{run.MM_CORNERS[2]}` (the "
           "three MOS corners with every passive and junction family at its `_mismatch` twin), "
           f"-40, 27, 125 C, {run.VC:g} V; {run.MM_SAMPLES} draws per point and ramp; controls at "
           f"{run.MM_CONTROL_SAMPLES} draws.",
           "- Ramps: `slow100ms` (0 V to 1.2 V in 100 ms, held to 200 ms) and `fast10us` (10 us, "
           "held to 300 us), both from `uic` with every node at 0 V.",
           "- Seed: `.options seed=<k>`, k = 1..200, written on line 2 of the deck after the title "
           "(ngspice treats line 1 as the title). The same k is the same die at every point.",
           "- Simulator: ngspice, `klt sim` deck-list requests, backend "
           f"`{campaign.report.get('backend', 'unknown')}`, one deck per unit, scalar output only.",
           f"- Initial transient solver setting: {attempt_text(0)}.",
           *fleet_lines(campaign),
           "- Why these corners and points: `ss` is the slowest corner to activate in the "
           "deterministic start-up record (57.2 ms on the 100 ms ramp against 53.3 ms for `ff`) "
           "and the slow MOS pair has the lowest amplifier transconductance, so a given input "
           "offset moves `vref` most there; `ff` activates earliest and overshoots most; `tt` is "
           "the nominal. The two worst-case points followed from the second December 28 record and "
           "its correction: `ff` / 125 C had the largest settled-voltage sigma on both ramps "
           "(25.89 mV `slow100ms`, 23.82 mV `fast10us`) with 103 of 200 `slow100ms` draws "
           "unfinished, and `ff` / -40 C had the most unfinished `slow100ms` draws (141 of 200), "
           "so those two spreads were the least supported. `tt` is run at all three temperatures "
           "and this campaign runs every corner at every temperature; the per-point spreads below "
           "are what the draws gave, and the worst points are named from them, not from the "
           "corners' reputations. A point counts toward a draw count only with its endpoint "
           "measured; the tables say how many of the 200 seeds each point classified.",
           "", "## Criteria", "",
           f"- **Started**: Q1 collector current >= {run.ACTIVE_IC_A * 1e6:g} uA at the end of the "
           "hold. No `vref` band applies to a mismatch draw: its spread is the measurement.",
           "- **Not started**: Q1 current below threshold with a measured endpoint. "
           "Incomplete endpoint measurements leave the draw undetermined.",
           "- **Settled voltage**: `v(vref)` at the end of the hold.",
           extrapolation_note(), ""]
    out += mm_tables(campaign)
    out += mm_control_lines(campaign)
    out += wrong_state_lines(campaign, {})
    out += attempt_lines(campaign)
    out += model_variant_lines(campaign)
    out += unfinished_lines(campaign)
    out += coverage_lines(campaign, "mm")
    return out


def point_markdown(campaign: Campaign, record_id: str) -> list[str]:
    """The record of one mismatch point completed on the slow ramp: what this
    record adds over the record it continues, and the whole point."""
    raw = run.NETLIST.read_bytes()
    campaign.verify_decks(run.netlist_text(raw))
    corner, temp = MM_POINT
    body = mm_point_lines(campaign)
    recovered = {uid for uid in campaign.baseline_unfinished & campaign.measured.keys()
                 if campaign.grid[uid].kind == "mm" and uid.startswith(f"full_slow100ms_{corner}_")}
    others = [uid for uid in campaign.measured if not campaign.origin(uid) and uid not in recovered]
    status = point_status(point_summary(campaign, corner, temp, "slow100ms"))
    out = [f"# Record {record_id}: por_vref under device mismatch at {corner}, {temp} C, `slow100ms` "
           f"{status}", "",
           "Characterization against **proposed** spec rows; no pass/fail verdict, no spec row or "
           "bound is claimed or changed, and the section 4 coverage ladder is not claimed. "
           "Schematic level, no layout parasitics.", "",
           f"- DUT netlist: `design/por_vref.spice`, sha256 `{hashlib.sha256(raw).hexdigest()}`.",
           f"- Point: `{corner}` at {temp} C, {run.VC:g} V; `slow100ms` (0 V to 1.2 V in 100 ms, held to "
           "200 ms) with `fast10us` (10 us, held to 300 us) at the same point for comparison, both "
           "from `uic` with every node at 0 V.",
           f"- Seed: `.options seed=<k>`, k = 1..{run.MM_SAMPLES}, written on line 2 of the deck after "
           "the title (ngspice treats line 1 as the title). The same k is the same die at every point.",
           "- What this record adds: the draws of this point that "
           + ", ".join(f"record `{e}`" for e in campaign.bundles)
           + f" left unfinished on `slow100ms`, rerun here ({len(recovered)} unit(s) with a result). "
           + (f"{len(others)} other unit(s) of the point are also read from this record's jobs; every "
              "remaining number is read from the baseline's bundle"
              if others else "Every other number of the point is that record's own, read from its bundle")
           + " and marked *read from* it in the table. Both ramps' criteria and the model limitations "
           "are restated below.",
           "- Simulator: ngspice, `klt sim` deck-list requests, backend "
           f"`{campaign.report.get('backend', 'unknown')}`, one deck per unit, scalar output only.",
           f"- Initial transient solver setting: {attempt_text(0)}.",
           *fleet_lines(campaign),
           "", "## Criteria", "",
           f"- **Started**: Q1 collector current >= {run.ACTIVE_IC_A * 1e6:g} uA at the end of the "
           "hold. No `vref` band applies to a mismatch draw: its spread is the measurement.",
           "- **Not started**: Q1 current below threshold with a measured endpoint. "
           "Incomplete endpoint measurements leave the draw undetermined.",
           "- **Settled voltage**: `v(vref)` at the end of the hold.",
           extrapolation_note(), ""]
    out += body
    out += mm_control_lines(campaign)
    out += wrong_state_lines(campaign, {})
    out += attempt_lines(campaign)
    out += model_variant_lines(campaign)
    out += unfinished_lines(campaign)
    out += coverage_lines(campaign, "mm-point")
    return out


def markdown(campaign: Campaign, record_id: str, part: str = "waves") -> str:
    body = {"waves": waves_markdown, "mm": mm_markdown, "mm-point": point_markdown}[part]
    out = body(campaign, record_id)
    tail = [f"Raw per-unit ngspice output is in `{record_id}/stdout.json.gz`, stderr in "
            f"`{record_id}/stderr.json.gz`, the stderr of failed attempts in "
            f"`{record_id}/stderr-failed.json.gz`, and the `klt sim` reports (deck hashes, job "
            "ids) in `reports.json.gz`; a job archived from an earlier record names it in its "
            "directory (`from/<record>/...`). Decks are regenerated from `run.py`. Output of other "
            "classifiable attempts, when there are any, is in `stdout-other-attempts.json.gz`.", ""]
    return "\n".join(out + tail)


def write_record(out_dir: Path, record_id: str, part: str = "waves",
                 bisect: Path | None = None, bundles: tuple[str, ...] = ()) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    campaign = filter_campaign(Campaign.of_run(out_dir, bundles), part)
    if not campaign.jobs:
        raise SystemExit(f"no collected {part} reports under {out_dir}")
    reject_repeated_passes([(a, {"units": [e for e in r["units"] if in_part(campaign.grid[e["id"]], part)]})
                            for a, _, r in campaign.jobs], str(out_dir))
    text = markdown(campaign, record_id, part)
    bisect_bytes = bisect.read_bytes() if bisect is not None else None
    if bisect_bytes is not None:
        probe = json.loads(bisect_bytes)
        text += "\n## Fleet timing probe\n\n"
        text += f"Supplied report: `{record_id}/fleet-bisect.json.gz`.\n\n"
        text += "| Unit | Deck SHA-256 | Status | Duration (s) |\n|---|---|---|---|\n"
        for entry in probe["units"]:
            text += (f"| `{entry['id']}` | `{entry['deck_sha256']}` | {entry['status']} "
                     f"| {fmt(entry.get('duration_s'))} |\n")
    bundle.mkdir(parents=True)
    if bisect_bytes is not None:
        (bundle / "fleet-bisect.json.gz").write_bytes(gzip.compress(bisect_bytes, mtime=0))
    if campaign.model_variants:
        models = {uid: exp._asdict() for uid, exp in campaign.model_variants.items()}
        (bundle / "model-experiments.json.gz").write_bytes(gzip.compress(json.dumps(models).encode(), mtime=0))
    (bundle / "reports.json.gz").write_bytes(gzip.compress(json.dumps(
        [{"attempt": a, "directory": str(d.relative_to(out_dir)), "report": r,
          "ngspice_init": campaign.thread_settings.get(str(d))}
         for a, d, r in campaign.jobs], sort_keys=True).encode(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(campaign.streams, sort_keys=True).encode(), mtime=0))
    (bundle / "stderr.json.gz").write_bytes(
        gzip.compress(json.dumps(campaign.errors, sort_keys=True).encode(), mtime=0))
    if campaign.superseded:
        others = {uid: {str(a): c.stdout for a, c in by.items()} for uid, by in campaign.superseded.items()}
        (bundle / "stdout-other-attempts.json.gz").write_bytes(
            gzip.compress(json.dumps(others, sort_keys=True).encode(), mtime=0))
    failed: dict[str, dict[str, str]] = {}
    for uid, by_attempt in campaign.failures.items():
        for attempt, (_, stderr) in by_attempt.items():
            failed.setdefault(str(attempt), {})[uid] = stderr
    (bundle / "stderr-failed.json.gz").write_bytes(
        gzip.compress(json.dumps(failed, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(f"wrote {md} and {bundle}")
