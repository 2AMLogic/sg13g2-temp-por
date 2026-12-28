"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{report,stdout}.json.gz, and
refuses to overwrite either. A group submitted as slices (run.submit with
--units-per-job) is read one slice at a time and archived one job per file. A unit with a missing measurement stays visible
as such; nothing here grades a result against a ratified bound -- every
comparison is with a **proposed** spec row and is reported as within or
outside that proposal.
"""

from __future__ import annotations

import contextlib
import gzip
import hashlib
import json
import os
import re
from pathlib import Path

import run
from harness.measurements import read_measurements as parse

HERE = Path(__file__).resolve().parent
LISTED = 12

#: Proposed targets the tables are read against (spec rows 2 to 4).
RISE_MIN, RISE_MAX = 0.92, 1.06
HYS_MIN, HYS_MAX = 0.05, 0.15
RESOLUTION_V = 0.005
FAULT_RECOVERIES = {"4b60": "rel2", "4bod": "rel3", "4c": "rel4"}
RELEASE_WINDOWS = {"rel2": "dip2", "rel3": "dip3", "rel4": "rel4"}
#: The measured steps a release pass needs. The fourth dip window is measured in
#: two halves (run.dip_windows), and both must meet the section 3 bound.
RELEASE_STEPS = {"rel2": ("m_dip2_step",), "rel3": ("m_dip3_step",),
                 "rel4": ("m_4c_hold_step", "m_rel4_step")}
#: The falling decision is interpolated on the sweep's 10 µs time step.
FALL_STEP_V = run.QS_RATE * 10e-6
DUT_SHA = re.compile(r"^- DUT `design/por_reset\.spice`, SHA-256 `([0-9a-f]{64})`\.$", re.MULTILINE)
VERIFIED_UNITS = re.compile(r"^<!-- reset-path-verified-units: (\[.*\]) -->$", re.MULTILINE)


def dut_sha(markdown_path: Path) -> str | None:
    """The archived campaign's exported-netlist identity, if recorded."""
    if markdown_path.is_file():
        match = DUT_SHA.search(markdown_path.read_text())
        if match:
            return match[1]
    return None


def archived_passes(bundle: Path) -> dict[str, list[dict]]:
    """Passing report entries from a campaign bundle, grouped by unit ID."""
    passed = {}
    for report in sorted(bundle.glob("*-report.json.gz")):
        for entry in json.loads(gzip.decompress(report.read_bytes()))["units"]:
            if entry["status"] == "pass":
                passed.setdefault(entry["id"], []).append(entry)
    return passed


def verified_unit_line(ids: list[str]) -> str:
    """Persist the writer's verification decisions for later coverage replays."""
    return f"<!-- reset-path-verified-units: {json.dumps(sorted(ids))} -->"


def job_label(out_dir: Path, directory: Path) -> str:
    return str(directory.relative_to(out_dir)).replace(os.sep, "/")


def find_stdout(directory: Path, u: run.Unit) -> bytes:
    """The unit's ngspice stdout as collected under its own job directory."""
    path = directory / "artifacts" / u.uid / "stdout.bin"
    return path.read_bytes() if path.is_file() else b""


def aborted_analyses(directory: Path, u: run.Unit) -> list[str]:
    """ngspice's own abort lines from a unit that finished its deck anyway."""
    path = directory / "artifacts" / u.uid / "stderr.bin"
    if not path.is_file():
        return []
    return [line.strip() for line in path.read_text(errors="replace").splitlines()
            if line.startswith("doAnalyses") or "simulation(s) aborted" in line]


def job_facts(report: dict) -> dict:
    """Identity of one fleet job: what ran the units, and on which instance."""
    environment = report.get("environment", {})
    remote = environment.get("remote") or {}
    return {"job": remote.get("job_id"), "instance": remote.get("instance_type"),
            "pool": environment.get("max_workers"), "elapsed_s": remote.get("elapsed_seconds"),
            "state": remote.get("state")}


def bundle_name(out_dir: Path, path: Path) -> str:
    """An archive member per job file; a slice keeps its group and index."""
    return f"{job_label(out_dir, path)}.gz".replace("/", "-")


def fleet_refusals(out_dir: Path) -> dict:
    """Job -> the `klt sim` diagnostic that kept it from running, when the job
    has no report."""
    out = {}
    for group in run.VARIANTS:
        for directory in run.job_dirs(out_dir, group):
            if (directory / "report.json").is_file():
                continue
            for name in ("stdout.json", "stderr.log"):
                path = directory / name
                if not path.is_file():
                    continue
                data = path.read_text(errors="replace")
                code = re.search(r'"code":\s*"(batch_[a-z_]+)"|^\[(batch_[a-z_]+)\] batch backend failed:',
                                 data, re.MULTILINE)
                if code:
                    tries = re.search(r"after (\d+) launch attempt", data)
                    request = directory / "request.json"
                    decks = json.loads(request.read_text()).get("decks", []) if request.is_file() else []
                    out[job_label(out_dir, directory)] = {
                        "code": code.group(1) or code.group(2),
                        "attempts": tries.group(1) if tries else "?",
                        "units": [deck["id"] for deck in decks],
                        "path": path, "file": bundle_name(out_dir, path)}
                    break
    return out


def collect(out_dir: Path, *, netlist: str | None = None) -> tuple[dict, dict, dict, dict, dict, dict]:
    """Accept only a completed transcript named by a unique, matching report entry.

    A group split into slice jobs is read slice by slice. A verified result from
    an earlier slice stands; a unit that failed there is read again from a
    later slice that re-ran it."""
    if netlist is None:
        netlist = run.NETLIST.read_text()
    units = run.units()
    results = {u: {} for u in units}
    streams, unfinished, backends, jobs, aborted = {}, {}, {}, {}, {}
    for group in run.VARIANTS:
        for directory in run.job_dirs(out_dir, group):
            path = directory / "report.json"
            if not path.is_file():
                continue
            report = json.loads(path.read_text())
            backends[group] = report.get("backend", "unknown")
            jobs[job_label(out_dir, directory)] = job_facts(report)
            by_id = {}
            for entry in report.get("units", []):
                by_id.setdefault(entry["id"], []).append(entry)
            for u in (u for u in units if u.group == group and u.uid in by_id and not results[u]):
                entries = by_id[u.uid]
                entry = entries[0]
                data = find_stdout(directory, u)
                stream = data.decode("utf-8", errors="replace")
                streams[u.uid] = stream
                errors = aborted_analyses(directory, u)
                if errors:
                    aborted.setdefault(u.uid, errors)
                if entry.get("status") != "pass":
                    unfinished[u.uid] = entry
                    continue
                expected = run.deck(u, netlist=netlist)
                digest = hashlib.sha256(expected.encode()).hexdigest()
                marker = next(line[5:] for line in expected.splitlines() if line.startswith("echo reset_path_complete "))
                transcript = stream.splitlines()
                output_digest = entry.get("stdout_sha256")
                if (len(entries) != 1 or entry.get("deck") != f"{u.uid}.spice"
                        or entry.get("deck_sha256") != digest):
                    reason = "ambiguous_or_stale_deck"
                elif entry.get("stdout") != f"{u.uid}/stdout.bin" or (
                        output_digest and hashlib.sha256(data).hexdigest() != output_digest
                ):
                    reason = "wrong_stdout"
                elif (f"Circuit: * por_reset {u.uid}" not in transcript
                        or marker not in transcript):
                    reason = "incomplete_or_wrong_transcript"
                else:
                    results[u] = parse(stream)
                    unfinished.pop(u.uid, None)
                    continue
                unfinished[u.uid] = {"status": "unverified", "diagnostics": [{"code": reason}]}
    return results, streams, unfinished, backends, jobs, aborted


def fmt(value, scale=1.0, digits=3):
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def entry_time(v, vc, tag):
    """4b overdrive entry on the actual linear edge, including equality at the bottom."""
    trip, bottom = v.get("m_vfall"), v.get(f"m_{tag}_vdd")
    if trip is None or bottom is None or not run.VALID_V <= bottom < vc:
        return None
    vod = trip - run.OVERDRIVE_V
    if vod < bottom - ENTRY_TOLERANCE_V or vod >= vc:
        return None
    fall = {"4b60": "fall2", "4bod": "fall3", "4c": "fall4"}[tag]
    a, b = run.dips_wave(vc).marks[fall]
    return a + (vc - max(bottom, vod)) / (vc - bottom) * (b - a)


#: How far the measured fault bottom may sit above the recomputed overdrive
#: level and still count as entered. The historical criterion allowed only
#: round-off in voltages printed to twelve digits; records from
#: `2026-12-28-switched-coupling-grid` on are written with the deck's own
#: quantization (`entry_tolerance`), since the deck floors the bottom to the
#: microvolt and three archived bottoms landed 1 to 23 nV above the level.
ENTRY_TOLERANCE_V = 1e-11


@contextlib.contextmanager
def entry_tolerance(tolerance: float):
    """Score with this overdrive-entry tolerance inside the block."""
    global ENTRY_TOLERANCE_V
    before = ENTRY_TOLERANCE_V
    ENTRY_TOLERANCE_V = tolerance
    try:
        yield
    finally:
        ENTRY_TOLERANCE_V = before


def fault_latch_score(v, tag):
    """Check valid low after the first assertion, through the start of recovery."""
    hold_end = v.get(f"m_{FAULT_RECOVERIES[tag]}_start")
    if f"m_{tag}_relapse" in v or (hold_end is not None and hold_end > run.VALID_LOW_V):
        return False
    if f"m_{tag}_t" in v and hold_end is not None:
        return True
    return None


def fault_score(v, vc, tag):
    start = entry_time(v, vc, tag)
    low, prior = v.get(f"m_{tag}_lo"), v.get(f"m_{tag}_start")
    if start is None or prior is None or prior < 0 or low is None:
        return None
    if low > run.VALID_LOW_V:
        return False
    event = v.get(f"m_{tag}_t")
    if event is None:
        return None
    latched = fault_latch_score(v, tag)
    delay = event - start
    hold_window = "4c_hold" if tag == "4c" else RELEASE_WINDOWS[FAULT_RECOVERIES[tag]]
    window = f"m_{hold_window}_step"
    step = v.get(window, run.DIP_MAX_STEP_S)
    if latched is False or delay - step > run.DEADLINE_S:
        return False
    if latched and resolved(v, window) and delay + step <= run.DEADLINE_S:
        return True
    return None


def release_edge(v, vc, tag):
    """Start, bottom, slope, top and end of observation for this particular ramp."""
    if tag == "ramp":
        return 0., 0., run.QS_RATE, vc, run.trips_wave(vc).marks["sweep"][0]
    if tag.startswith("rel"):
        i = int(tag[-1])
        w = run.dips_wave(vc)
        a, b = w.marks[f"rise{i}"]
        bottom = v.get({"rel2": "m_4b60_vdd", "rel3": "m_4bod_vdd",
                        "rel4": "m_4c_vdd"}[tag])
        if bottom is None or bottom >= vc:
            return None
        end = w.marks[f"fall{i+1}"][0] if i < 4 else w.t
        return a, bottom, (vc - bottom) / (b - a), vc, end
    rate = run.RATE_100US if tag == "cold1" else run.RATE_FAST
    w = run.cold_wave(vc, rate)
    return w.marks["resume"][0], run.VALID_V, rate, vc, w.t


def rising_key(tag):
    return "vrise" if tag == "ramp" else f"vrise_{tag}"


def event_step(v, vc, tag, event):
    """Time step the trace used around a release event."""
    if tag in RELEASE_WINDOWS:
        window = RELEASE_WINDOWS[tag]
        end = run.dip_windows(vc)[window][1]
        step = v.get(f"m_{window}_step")
        if step is not None and step > 0 and event + step <= end:
            return step
        return run.DIP_MAX_STEP_S
    return {"ramp": 10e-6, "cold1": 0.5e-6, "cold2": 50e-9}[tag]


def release_rail(v, vc, tag):
    """VDD interval at which the pin reached half-rail, from the ideal supply edge."""
    edge, event = release_edge(v, vc, tag), v.get(f"m_{tag}_high")
    if edge is None or event is None:
        return None
    start, bottom, rate, top, _ = edge
    step = event_step(v, vc, tag, event)
    return tuple(min(max(bottom + rate * (t - start), bottom), top)
                 for t in (event - step, event + step))


def release_bounds(v, vc, tag):
    """Intervals for leaving low and reaching high, with bracket and step uncertainty.

    Without a bracket for this stimulus the crossing is only known to lie on
    the recovery edge, so the whole edge stands in for it."""
    key = rising_key(tag)
    edge = release_edge(v, vc, tag)
    if edge is None:
        return None
    start, bottom, rate, top, end = edge
    lo, hi = v.get(f"{key}_lo"), v.get(f"{key}_hi")
    if lo is None or hi is None:
        lo, hi = bottom, top
    if not bottom <= lo <= hi <= top:
        return None
    early, late = start + (lo - bottom) / rate, start + (hi - bottom) / rate

    def interval(event):
        if event is None:
            return None
        step = event_step(v, vc, tag, event)
        return event - late - step, event - early + step

    return interval(v.get(f"m_{tag}_t")), interval(v.get(f"m_{tag}_high")), end - late


def release_score(v, vc, tag):
    # The floor is absolute: no trip bracket is needed to show a release below it.
    rail = release_rail(v, vc, tag)
    if rail and rail[1] < RISE_MIN:
        return False
    prior, final = v.get(f"m_{tag}_start"), v.get(f"m_{tag}_end")
    if prior is None or final is None:
        return None
    fault = {"rel2": "4b60", "rel3": "4bod", "rel4": "4c"}.get(tag)
    if fault in FAULT_RECOVERIES and f"m_{fault}_t" in v:
        if fault_latch_score(v, fault) is False:
            return False
    if prior > run.VALID_LOW_V:
        # A previously asserted pin has already left low before the recovery.
        if fault is None or f"m_{fault}_t" in v:
            return False
        return None
    if f"m_{tag}_again" in v or f"m_{tag}_low_again" in v:
        return False
    by_deadline = high_by_ceiling_deadline(v, vc, tag)
    if by_deadline is False:
        return False
    bounds = release_bounds(v, vc, tag)
    if bounds is None:
        return None
    leaving, high, observed = bounds
    if (leaving and leaving[1] < run.T_REL_MIN_S) or (high and high[0] > run.T_REL_MAX_S):
        return False
    if high is None and final < 0 and observed >= run.T_REL_MAX_S:
        return False
    if both_events_miss(v, vc, tag):
        return False
    if leaving and leaving[0] >= run.T_REL_MIN_S and high and high[1] <= run.T_REL_MAX_S and final >= 0 \
            and rail and rail[0] >= RISE_MIN:
        # Section 3's step bound. An edge traced above the limit can show a
        # miss above but cannot qualify a pass.
        if not all(resolved(v, key) for key in RELEASE_STEPS.get(tag, ())):
            return None
        if vc >= RISE_MAX and by_deadline is None:
            return None
        return True
    return None


def both_events_miss(v, vc, tag):
    """True when no single rising crossing can satisfy both 4d limits: leaving
    low at least T_REL_MIN after it and half-rail within T_REL_MAX of it."""
    left, high = v.get(f"m_{tag}_t"), v.get(f"m_{tag}_high")
    if left is None:
        return False
    if high is not None:
        high_earliest = high - event_step(v, vc, tag, high)
    elif v.get(f"m_{tag}_end", 0.) < 0:
        high_earliest = release_edge(v, vc, tag)[4]     # not before observation ended
    else:
        return False
    left_latest = left + event_step(v, vc, tag, left)
    return high_earliest - left_latest > run.T_REL_MAX_S - run.T_REL_MIN_S


def high_by_ceiling_deadline(v, vc, tag):
    """Was half-rail reached by the row 2 deadline at 1.06 V plus 1 ms?"""
    edge = release_edge(v, vc, tag)
    if edge is None or vc < RISE_MAX:
        return None
    start, bottom, rate, _, end = edge
    # The ideal supply rises monotonically and remains at the corner rail.
    deadline = start + max(0., RISE_MAX - bottom) / rate + run.T_REL_MAX_S
    event = v.get(f"m_{tag}_high")
    if event is None:
        if end >= deadline and v.get(f"m_{tag}_end", 0.) < 0:
            return False
        return None
    step = event_step(v, vc, tag, event)
    if event - step > deadline:
        return False
    if event + step <= deadline:
        return True
    return None


def within(value, lower, upper):
    if value is not None:
        return lower <= value <= upper
    return None


def immunity_score(v):
    if v.get("m_4a_start", -1) >= 0:
        held = within(v.get("m_4a_margin"), 0, float("inf"))
        return None if held and not resolved(v, "m_dip1_step") else held
    return None


def resolved(v, key):
    """The largest observed interval met the bound for its window."""
    step = v.get(key)
    # Adjacent timestamps near 0.1 s lose a few bits on subtraction.
    return step is not None and 0 < step <= run.FINE_S + 1e-16


def cold_score(v, i):
    """A sampled excursion is evidence; a held claim also needs the resolution."""
    held = within(v.get(f"m_cold{i}_max"), -float("inf"), run.VALID_LOW_V)
    if held and not resolved(v, f"m_cold{i}_hold_step"):
        return None
    return held


def npu_score(v, vc):
    """Both the startup and the recovery must be high by the release deadline."""
    keys = ("m_npu", "m_npu_recovered")
    if any(v.get(f"{key}_late", vc) < vc / 2 for key in keys):
        return False
    if all(v.get(key, 0) >= vc / 2 and f"{key}_late" in v for key in keys):
        return True
    return None


def step_score(v):
    """Valid low from the deadline on, and from the first assertion on."""
    if v.get("m_4c_start", -1) < 0:
        return None
    latched = fault_latch_score(v, "4c")
    held = within(v.get("m_4c_max"), -float("inf"), run.VALID_LOW_V)
    if latched is False or held is False:
        return False
    return True if latched and held and resolved(v, "m_4c_hold_step") else None


def hysteresis(v):
    if "vrise" in v and "m_vfall" in v:
        return v["vrise"] - v["m_vfall"]
    return None


def interval_within(interval, lower, upper):
    """True or False only when the whole interval is on one side of the limits."""
    if interval is None:
        return None
    low, high = interval
    if lower <= low and high <= upper:
        return True
    if high < lower or low > upper:
        return False
    return None


def hysteresis_interval(v):
    lo, hi, fall = v.get("vrise_lo"), v.get("vrise_hi"), v.get("m_vfall")
    if lo is None or hi is None or fall is None:
        return None
    return lo - fall - FALL_STEP_V, hi - fall + FALL_STEP_V


def rising_score(v, key="vrise"):
    """A completed, failed endpoint is evidence even without a numerical trip."""
    low, high = v.get(f"{key}_lo_pin"), v.get(f"{key}_hi_pin")
    if ((low is not None and low >= run.BISECT_LO_V / 2)
            or (high is not None and high < run.BISECT_HI_V / 2)):
        return False
    bracket = v.get(f"{key}_lo"), v.get(f"{key}_hi")
    return interval_within(None if None in bracket else bracket, RISE_MIN, RISE_MAX)


def sweep_score(v):
    states = (v.get("m_cmp_cycle"), v.get("m_pin_cycle"))
    if 0 in states:
        return False
    return True if states == (1, 1) else None


def checks():
    """Proposed target -> its score for one unit's measurements and supply."""
    listed = [
        ("Bisected rising trip, 0.92 to 1.06 V", lambda v, vc: rising_score(v)),
        ("Rising trip, 100 µs paused startup", lambda v, vc: rising_score(v, "vrise_cold1")),
        ("Rising trip, 10 µs paused startup", lambda v, vc: rising_score(v, "vrise_cold2")),
        ("Row 3, one release and one assertion on the quasi-static sweep", lambda v, vc: sweep_score(v)),
        ("Paired hysteresis, 50 to 150 mV", lambda v, vc: interval_within(hysteresis_interval(v), HYS_MIN, HYS_MAX)),
        ("4a, high through the 1 µs dip and 10 µs recovery", lambda v, vc: immunity_score(v)),
        ("4b, 3 µs fault at 0.60 V", lambda v, vc: fault_score(v, vc, "4b60")),
        ("4b, 3 µs fault at falling trip − 50 mV", lambda v, vc: fault_score(v, vc, "4bod")),
        ("4c, step to 0.4 V", lambda v, vc: step_score(v)),
        ("4c, cold 100 µs ramp", lambda v, vc: cold_score(v, 1)),
        ("4c, cold 10 µs ramp", lambda v, vc: cold_score(v, 2)),
        ("Released high without pull-up", lambda v, vc: npu_score(v, vc)),
    ]
    return listed + [(f"4d, {label}", lambda v, vc, tag=tag: release_score(v, vc, tag))
                     for tag, label in RELEASES]


def summary(results):
    full = [(u, v) for u, v in results.items() if u.variant == "full"]
    out = ["| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |",
           "|---|---:|---:|---:|---:|"]
    for label, check in checks():
        scores = [check(v, u.vdd) for u, v in full if v]
        out.append(f"| {label} | {scores.count(True)} | {scores.count(False)} | "
                   f"{scores.count(None)} | {len(full) - len(scores)} |")
    return out


RELEASES = (("ramp", "12 V/s startup"), ("rel2", "return from 0.60 V"),
            ("rel3", "return from trip − 50 mV"), ("rel4", "12 V/s recovery from 0.4 V"),
            ("cold1", "100 µs paused startup"), ("cold2", "10 µs paused startup"))
#: The bench whose deck measures each release edge (run.VARIANTS).
RELEASE_BENCHES = {"ramp": "trips", "rel2": "dips", "rel3": "dips", "rel4": "dips",
                   "cold1": "cold", "cold2": "cold"}


def trip_bracket(v, key):
    lo, hi = v.get(f"{key}_lo"), v.get(f"{key}_hi")
    if lo is None or hi is None:
        return "n/a"
    # A sub-100 µV bracket (the sixteen-halving search) is shown at 0.1 µV.
    digits = 5 if hi - lo >= 1e-4 else 7
    return f"{fmt(lo, digits=digits)} to {fmt(hi, digits=digits)}"


def release_cells(v, vc, tag):
    """The rising bracket, the leaving-low and half-rail intervals, and the
    supply range at half-rail, as the four measurement cells of a release edge."""
    bounds = release_bounds(v, vc, tag)
    times = ["n/a" if i is None else f"{fmt(i[0], 1e6)} to {fmt(i[1], 1e6)}"
             for i in ((None, None) if bounds is None else bounds[:2])]
    rail = release_rail(v, vc, tag)
    at = "n/a" if rail is None else f"{fmt(rail[0])} to {fmt(rail[1])}"
    return [trip_bracket(v, rising_key(tag)), *times, at]


def measurement_tables(results):
    ran = [(u, v) for u, v in results.items() if v]
    out = ["## Paired trips", "",
           "| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | "
           "Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | "
           "Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |",
           "|---|---|---:|---:|---:|---|---:|---:|---|---|---|"]
    label = {True: "yes", False: "no", None: "n/a"}
    for u, v in ran:
        if "trips" in run.VARIANTS[u.variant]:
            resolution = (interval_within(hysteresis_interval(v), -RESOLUTION_V, RESOLUTION_V)
                          if u.variant == "nohys" else None)
            out += [f"| {u.uid} | {trip_bracket(v, 'vrise')} "
                    f"| {fmt(v.get('vrise'), digits=5)} | {fmt(v.get('m_vfall'), digits=5)} "
                    f"| {fmt(hysteresis(v), 1e3, 2)} | {label[resolution]} | {fmt(v.get('m_vpin'))} | {fmt(v.get('m_idd'), 1e6)} "
                    f"| {fmt(v.get('vrise_lo_pin'))} / {fmt(v.get('vrise_hi_pin'))} "
                    f"| {fmt(v.get('m_cmp_edges'), digits=0)} / {fmt(v.get('m_pin_edges'), digits=0)} "
                    f"| {label[sweep_score(v)]} |"]
    out += ["", "## 1 µs dip and recovery", "",
            "| Unit | Min pin (V) | Min comparator output during dip (V) | "
            "Min pin − VDD/2 through recovery (V) | Held high |",
            "|---|---:|---:|---:|---|"]
    dipping = [(u, v) for u, v in ran if "dips" in run.VARIANTS[u.variant]]
    for u, v in dipping:
        out.append(f"| {u.uid} | {fmt(v.get('m_4a_min'), digits=5)} "
                   f"| {fmt(v.get('m_4a_cmp'), digits=5)} | {fmt(v.get('m_4a_margin'))} "
                   f"| {label[immunity_score(v)]} |")
    out += ["", "## Largest step in each dip window (ns)", "",
            "| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |",
            "|---|---:|---:|---:|---:|---:|"]
    for u, v in dipping:
        steps = [fmt(v.get(f"m_dip{i}_step"), 1e9, 3)
                 if i != 3 or "m_4bod_vdd" in v else "n/a" for i in range(1, 4)]
        steps += [fmt(v.get(key), 1e9, 3) for key in ("m_4c_hold_step", "m_rel4_step")]
        out.append(f"| {u.uid} | " + " | ".join(steps) + " |")
    out += ["", "## 3 µs faults", "",
            "| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start "
            "of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |",
            "|---|---|---:|---:|---:|---:|---:|---|"]
    for u, v in dipping:
        for tag, fall, name in (("4b60", "fall2", "0.60 V"), ("4bod", "fall3", "trip − 50 mV")):
            start, t = entry_time(v, u.vdd, tag), v.get(f"m_{tag}_t")
            elapsed = None if t is None else t - run.dips_wave(u.vdd).marks[fall][0]
            delay = None if start is None or t is None else t - start
            again = v.get(f"m_{tag}_relapse")
            again = ("no" if t is not None else "n/a") if again is None else \
                fmt(again - run.dips_wave(u.vdd).marks[fall][0], 1e6)
            out.append(f"| {u.uid} | {name} | {fmt(v.get(f'm_{tag}_vdd'), digits=5)} "
                       f"| {fmt(v.get(f'm_{tag}_lo'), digits=5)} | {fmt(elapsed, 1e6)} "
                       f"| {fmt(delay, 1e6)} | {again} "
                       f"| {label[fault_score(v, u.vdd, tag)]} |")
    out += ["", "## Valid low and released high", "",
            "| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | "
            "Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | "
            "10 pF only: released / after 10 µs at 0.60 V / recovered (V) | "
            "Largest step in 100 µs / 10 µs / step holds (ns) |",
            "|---|---:|---:|---:|---:|---|---|"]
    for u, v in ran:
        if u.variant == "full":
            pins = [fmt(v.get(k), digits=5) for k in ("m_cold1_max", "m_cold2_max", "m_4c_max")]
            start, event = entry_time(v, u.vdd, "4c"), v.get("m_4c_t")
            pins.append(fmt(None if start is None or event is None else event - start, 1e6))
            pins.append(" / ".join(fmt(v.get(k), digits=5) for k in ("m_npu", "m_npu_low", "m_npu_recovered")))
            pins.append(" / ".join(fmt(v.get(k), 1e9, 2) for k in
                                   ("m_cold1_hold_step", "m_cold2_hold_step", "m_4c_hold_step")))
            out.append(f"| {u.uid} | " + " | ".join(pins) + " |")
    out += ["", "## Release delay intervals", "",
            "| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | "
            "VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |",
            "|---|---|---|---|---|---|---|---|"]
    for u, v in ran:
        for tag, name in RELEASES:
            if RELEASE_BENCHES[tag] not in run.VARIANTS[u.variant]:
                continue
            out.append(f"| {u.uid} | {name} | " + " | ".join(release_cells(v, u.vdd, tag))
                       + f" | {label[high_by_ceiling_deadline(v, u.vdd, tag)]} "
                       f"| {label[release_score(v, u.vdd, tag)]} |")
    return out


def aborted_lines(results: dict, aborted: dict) -> list[str]:
    """Units in which ngspice aborted an analysis, and what the retry ladder recovered."""
    rows = []
    for u, v in results.items():
        if not v:
            continue
        rungs = [f"{int(v[f'recoveries_{i}'])} at `{option}`"
                 for i, option in enumerate(run.RECOVERY) if v.get(f"recoveries_{i}")]
        if aborted.get(u.uid) or rungs:
            rows.append((u.uid, aborted.get(u.uid, []), rungs))
    if not rows:
        return []
    ladder = ", ".join(f"`{option}`" for option in run.RECOVERY)
    out = ["", "## Aborted analyses inside completed units", "",
           "ngspice aborted an analysis in each of these units; the deck then retried it on "
           f"{ladder}, in that order, and restored the default tolerance afterwards. An analysis "
           "no rung completed leaves the measurements it owed as `n/a` above, never counted as "
           "within: the bisected rising trip needs its 1.30 V search endpoint, and without it "
           "the sweep crossing is the only rising trip measured.", ""]
    for uid, lines, rungs in sorted(rows):
        out.append(f"- `{uid}`: {abort_summary(lines)}; "
                   + ("recovered " + ", ".join(rungs) if rungs else "no rung completed it"))
    return out


def abort_summary(lines: list[str]) -> str:
    """Count ngspice's abort lines, quote the first, and name any other message once."""
    errors = [ln for ln in lines if ln.startswith("doAnalyses")]
    others = sorted({ln for ln in lines if not ln.startswith("doAnalyses")})
    text = f"{len(errors)} abort line(s), the first: {errors[0]}" if errors else "no abort line kept"
    return text + ("; " + "; ".join(others) if others else "")


def unfinished_lines(unfinished: dict) -> list[str]:
    if not unfinished:
        return []
    groups: dict[str, list[str]] = {}
    for uid, entry in unfinished.items():
        codes = ", ".join(d.get("code", "?") for d in entry.get("diagnostics", []))
        groups.setdefault(f"{entry.get('status')} ({codes or 'no diagnostic'})", []).append(uid)
    out = ["", "## Ran without finishing", "",
           "These units have a failed, incomplete or unverified report entry. Their "
           "output is kept in the bundle and is **not** read as a result in any table above.", ""]
    for label, ids in sorted(groups.items()):
        shown = ", ".join(f"`{uid}`" for uid in sorted(ids)[:LISTED])
        out.append(f"- {label}: {len(ids)} unit(s): {shown}"
                   + (f" and {len(ids) - LISTED} more" if len(ids) > LISTED else ""))
    return out


def job_lines(jobs: dict) -> list[str]:
    """One line per job that returned a report."""
    out = []
    for label, facts in jobs.items():
        ran = f"{facts['job']}, {facts['instance']}" if facts["job"] else "on this host"
        out.append(f"- Job `{label}`: {ran}, pool of {facts['pool']}, {facts['elapsed_s']} s.")
    return out


def markdown(results: dict, unfinished: dict, backends: dict, record_id: str,
             refusals: dict | None = None, subset_reason: str | None = None,
             jobs: dict | None = None, aborted: dict | None = None,
             *, netlist_sha: str | None = None, coverage: tuple[str, ...] = ()) -> str:
    if netlist_sha is None:
        netlist_sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    ran = sum(bool(v) for v in results.values())
    total = len(results)
    out = [f"# Record {record_id}: por_reset reset-path characterization", ""]
    if ran < total:
        out += [f"> **PARTIAL RECORD: {ran} of {total} units have results.**", ""]
    if subset_reason:
        out += [subset_reason, ""]
    if refusals:
        for job, detail in refusals.items():
            units = detail.get("units", [])
            out.append(f"- `{job}` submission"
                       + (f" ({len(units)} units: {', '.join(f'`{uid}`' for uid in units)}): "
                          if units else ": ")
                       + f"{detail['code']} ({detail['attempts']} launch attempts). "
                       f"Diagnostic in `{record_id}/{detail['file']}`.")
        out.append("")
    out += [
        "Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, "
        "no mismatch or layout parasitics.",
        "",
        f"- DUT `design/por_reset.spice`, SHA-256 `{netlist_sha}`.",
        verified_unit_line([u.uid for u, values in results.items() if values]),
        f"- Ideal reference {run.VREF_V:g} V, starts at {run.T_REF_S:g} s and rises over "
        f"{run.T_REF_RISE_S*1e6:g} µs. The comparator bias comes from the DUT.",
        "- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground "
        "and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.",
        "- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. "
        "Negative controls use 1.20 V. Tables list the units with verified output.",
        "- ngspice via `klt sim`: " + ", ".join(f"{g} ({b})" for g, b in backends.items()),
        *job_lines(jobs or {}),
        "",
        *coverage,
        "## Measurement criteria",
        "",
        "- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint "
        "must reach half-rail by the 1 ms hold check before eight bisections. A completed hold "
        "with the wrong pin state counts outside even when there is no numerical trip. The falling "
        "decision is the comparator crossing half its instantaneous rail on the downward sweep from release. "
        "It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low "
        "after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.",
        "- The rising trip, the paired difference and the 5 mV control are scored on the whole "
        f"bisection bracket (the difference also carries ±{FALL_STEP_V*1e3:.2f} mV for the sweep's "
        "time step). An interval that straddles a limit is inconclusive.",
        "- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V "
        "and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).",
        "- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing "
        "or ineligible falling decision disables the latter fault. The delay starts on entry "
        "to overdrive"
        + (f", read within the deck's {run.FAULT_QUANTUM_V * 1e6:g} µV bottom quantization"
           if ENTRY_TOLERANCE_V > 1e-11 else "")
        + ". The pin must reach 0.20 V by the deadline and remain at or below "
        "0.20 V from the first assertion to the recovery edge.",
        "- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and "
        "from the 4b deadline to the end of the 100 µs step hold. The step must also stay at "
        "or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts "
        f"within only with a largest time step of at most {run.FINE_S*1e9:g} ns. The fourth dip uses "
        "that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, "
        "the whole dip window of section 3. Observed misses count, and excursions shorter "
        "than the step can go undetected.",
        "- The no-pull-up bench counts both the startup and the recovery: within if the pin "
        "is half-rail or more 1 ms after the supply edge starts, outside if it is below "
        "half-rail 1 ms after the edge ends.",
        "- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching "
        "half-rail within 1 ms. The paused startups each have a separate bracket at their "
        "own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail "
        "history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s "
        f"to the search level, through {run.REL4_BISECT_ITERS} halvings "
        f"({(run.BISECT_HI_V - run.BISECT_LO_V) / 2 ** run.REL4_BISECT_ITERS * 1e6:.1f} µV, "
        f"{(run.BISECT_HI_V - run.BISECT_LO_V) / 2 ** run.REL4_BISECT_ITERS / run.QS_RATE * 1e6:.2f} µs "
        "at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and "
        "end of the recovery edge bound their crossing. A timing interval that straddles a "
        "boundary is inconclusive. Both events share one crossing, so a pin that takes more than "
        "1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below "
        f"{RISE_MIN:g} V is outside whatever the trip uncertainty. Reaching half-rail more than "
        f"1 ms after VDD reaches {RISE_MAX:g} V also misses the independent row 2 deadline.",
        "- The nocap control removes every deglitch capacitor and the switch that couples one "
        "of them to the supply: CF, C2 and PS in this export. A negative 4a margin from a released state shows a "
        "false assertion. The nohys control bypasses RB2 permanently; compare its paired "
        "difference with the 5 mV resolution.",
        "- An analysis ngspice aborts is retried on " + ", ".join(f"`{o}`" for o in run.RECOVERY) +
        ", in that order, and the default tolerance is restored afterwards. Each retry that "
        "reached its stop time is counted under the unit below.",
        "",
        "## Counts against the proposed targets",
        "",
    ]
    out += summary(results) + [""] + measurement_tables(results)
    out += aborted_lines(results, aborted or {})
    out += unfinished_lines(unfinished)
    out += ["", "No unit is graded against a ratified bound. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) "
            f"in `{record_id}/*-report.json.gz`. Decks regenerate from `run.py` at the "
            "revision that created this record.", ""]
    return "\n".join(out)


def write_record(out_dir: Path, record_id: str, subset_reason: str | None = None) -> None:
    from differences import campaign_section

    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    if not out_dir.is_dir():
        raise SystemExit(f"campaign directory does not exist: {out_dir}")
    netlist = run.NETLIST.read_bytes()
    results, streams, unfinished, backends, jobs, aborted = collect(out_dir, netlist=netlist.decode())
    refusals = fleet_refusals(out_dir)
    ran = sum(bool(v) for v in results.values())
    failed = any(entry.get("status") in ("error", "timeout") for entry in unfinished.values())
    if not (ran or refusals or failed):
        raise SystemExit(f"no reset-path results, failed runs or fleet refusal found in {out_dir}")
    subset_reason = (subset_reason or "").strip()
    if ran < len(results) and not subset_reason:
        raise SystemExit(f"partial campaign ({ran} of {len(results)} units): provide --subset-reason")
    netlist_sha = hashlib.sha256(netlist).hexdigest()
    now = {u.uid: v for u, v in results.items() if v}
    with entry_tolerance(run.FAULT_QUANTUM_V):
        coverage = campaign_section(record_id, now, netlist_sha)
        text = markdown(results, unfinished, backends, record_id, refusals, subset_reason,
                        jobs, aborted, netlist_sha=netlist_sha, coverage=(*coverage, ""))
    paths = [directory / "report.json" for group in backends
             for directory in run.job_dirs(out_dir, group) if (directory / "report.json").is_file()]
    paths += [detail["path"] for detail in refusals.values()]
    files = {bundle_name(out_dir, path): gzip.compress(path.read_bytes(), mtime=0) for path in paths}
    files["stdout.json.gz"] = gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0)
    bundle.mkdir(parents=True)
    for name, data in files.items():
        (bundle / name).write_bytes(data)
    md.write_text(text)
    print(md)
