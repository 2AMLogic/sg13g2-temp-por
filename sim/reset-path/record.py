"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus records/<ID>/{report,stdout}.json.gz, and
refuses to overwrite either. A unit with a missing measurement stays visible
as such; nothing here grades a result against a ratified bound -- every
comparison is with a **proposed** spec row and is reported as within or
outside that proposal.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
from pathlib import Path

import run

HERE = Path(__file__).resolve().parent
LISTED = 12

MEAS_RE = re.compile(r"^(\w+)\s*=\s*([-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?)(?:\s|$)")
#: Proposed targets the tables are read against (spec rows 2 to 4).
RISE_MIN, RISE_MAX = 0.92, 1.06
HYS_MIN, HYS_MAX = 0.05, 0.15
RESOLUTION_V = 0.005


def parse(text: str) -> dict:
    """Measurement name -> value from one unit's ngspice stdout."""
    found = {}
    for line in text.splitlines():
        match = MEAS_RE.match(line)
        if match:
            found[match.group(1)] = float(match.group(2))
    return found


def find_stdout(out_dir: Path, u: run.Unit) -> bytes:
    path = out_dir / u.group / "artifacts" / u.uid / "stdout.bin"
    return path.read_bytes() if path.is_file() else b""


def fleet_refusals(out_dir: Path) -> dict:
    """Group -> the `klt sim` diagnostic that kept its job from running, when
    the group has no report (the client's stdout holds the failure JSON)."""
    out = {}

    def refusal(text: str) -> dict | None:
        code = re.search(r'"code":\s*"([a-z_]+)"', text)
        tries = re.search(r"after (\d+) launch attempt", text)
        return {"code": code.group(1), "attempts": tries.group(1) if tries else "?"} if code else None

    for group in run.VARIANTS:
        if (out_dir / group / "report.json").is_file():
            continue
        found = None
        for name in ("stdout.json", "stderr.log"):
            path = out_dir / group / name
            if path.is_file():
                found = refusal(path.read_text(errors="replace"))
                if found:
                    break
        if found:
            out[group] = found
    return out


def collect(out_dir: Path) -> tuple[dict, dict, dict, dict]:
    """Accept only a completed transcript named by a unique, matching report entry."""
    units = run.units()
    results = {u: {} for u in units}
    streams, unfinished, backends = {}, {}, {}
    for group in run.VARIANTS:
        path = out_dir / group / "report.json"
        if not path.is_file():
            continue
        report = json.loads(path.read_text())
        backends[group] = report.get("backend", "unknown")
        by_id = {}
        for entry in report.get("units", []):
            by_id.setdefault(entry["id"], []).append(entry)
        for u in (u for u in units if u.group == group and u.uid in by_id):
            entries = by_id[u.uid]
            entry = entries[0]
            data = find_stdout(out_dir, u)
            stream = data.decode("utf-8", errors="replace")
            streams[u.uid] = stream
            if entry.get("status") != "pass":
                unfinished[u.uid] = entry
                continue
            expected = run.deck(u)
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
                continue
            unfinished[u.uid] = {"status": "unverified", "diagnostics": [{"code": reason}]}
    return results, streams, unfinished, backends


def fmt(value, scale=1.0, digits=3):
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def entry_time(v, vc, tag):
    """4b overdrive entry on the actual linear edge, including equality at the bottom."""
    trip, bottom = v.get("m_vfall"), v.get(f"m_{tag}_vdd")
    if trip is None or bottom is None or not run.VALID_V <= bottom < vc:
        return None
    vod = trip - run.OVERDRIVE_V
    # Allow round-off in voltages printed to twelve significant digits.
    if vod < bottom - 1e-11 or vod >= vc:
        return None
    fall = {"4b60": "fall2", "4bod": "fall3", "4c": "fall4"}[tag]
    a, b = run.dips_wave(vc).marks[fall]
    return a + (vc - max(bottom, vod)) / (vc - bottom) * (b - a)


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
    delay = event - start
    if delay + run.FINE_S <= run.DEADLINE_S:
        return True
    if delay - run.FINE_S > run.DEADLINE_S:
        return False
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


def release_bounds(v, vc, tag):
    """Intervals for leaving low and reaching high, with bracket and step uncertainty."""
    lo, hi = v.get("vrise_lo"), v.get("vrise_hi")
    edge = release_edge(v, vc, tag)
    if edge is None or lo is None or hi is None:
        return None
    start, bottom, rate, top, end = edge
    if not bottom <= lo <= hi <= top:
        return None
    early, late = start + (lo - bottom) / rate, start + (hi - bottom) / rate

    def interval(event):
        if event is None:
            return None
        if tag in ("rel2", "rel3"):
            fine_end = start + run.EDGE_S / 0.8 + run.AFTER_REJECT_S
            step = run.FINE_S if event + run.FINE_S < fine_end else 2e-6
        else:
            step = {"ramp": 10e-6, "rel4": 2e-6, "cold1": 0.5e-6,
                    "cold2": 50e-9}[tag]
        return event - late - step, event - early + step

    return interval(v.get(f"m_{tag}_t")), interval(v.get(f"m_{tag}_high")), end - late


def release_score(v, vc, tag):
    bounds = release_bounds(v, vc, tag)
    prior, final = v.get(f"m_{tag}_start"), v.get(f"m_{tag}_end")
    if bounds is None or prior is None or final is None:
        return None
    if prior > run.VALID_LOW_V:
        # A previously asserted pin has already left low before the recovery.
        fault = {"rel2": "4b60", "rel3": "4bod", "rel4": "4c"}.get(tag)
        if fault is None or f"m_{fault}_t" in v:
            return False
        return None
    leaving, high, observed = bounds
    if v.get(f"m_{tag}_again") is not None:
        return False
    if (leaving and leaving[1] < 1e-6) or (high and high[0] > run.T_REL_MAX_S):
        return False
    if high is None and final < 0 and observed >= run.T_REL_MAX_S:
        return False
    if leaving and leaving[0] >= 1e-6 and high and high[1] <= run.T_REL_MAX_S and final >= 0:
        return True
    return None


def within(value, lower, upper):
    if value is not None:
        return lower <= value <= upper
    return None


def immunity_score(v):
    if v.get("m_4a_start", -1) >= 0:
        return within(v.get("m_4a_margin"), 0, float("inf"))
    return None


def step_score(v):
    if v.get("m_4c_start", -1) >= 0:
        return within(v.get("m_4c_max"), -float("inf"), run.VALID_LOW_V)
    return None


def hysteresis(v):
    if "vrise" in v and "m_vfall" in v:
        return v["vrise"] - v["m_vfall"]
    return None


def summary(results):
    checks = [
        ("Bisected rising trip, 0.92 to 1.06 V", lambda v, vc: within(v.get("vrise"), RISE_MIN, RISE_MAX)),
        ("Paired hysteresis, 50 to 150 mV", lambda v, vc: within(hysteresis(v), HYS_MIN, HYS_MAX)),
        ("4a, high through the 1 µs dip and 10 µs recovery", lambda v, vc: immunity_score(v)),
        ("4b, 3 µs fault at 0.60 V", lambda v, vc: fault_score(v, vc, "4b60")),
        ("4b, 3 µs fault at falling trip − 50 mV", lambda v, vc: fault_score(v, vc, "4bod")),
        ("4c, step to 0.4 V", lambda v, vc: step_score(v)),
        ("4c, cold 100 µs ramp", lambda v, vc: within(v.get("m_cold1_max"), -float("inf"), run.VALID_LOW_V)),
        ("4c, cold 10 µs ramp", lambda v, vc: within(v.get("m_cold2_max"), -float("inf"), run.VALID_LOW_V)),
        ("Released high without pull-up", lambda v, vc: within(v.get("m_npu"), vc/2, float("inf"))),
    ]
    checks += [(f"4d, {label}", lambda v, vc, tag=tag: release_score(v, vc, tag))
               for tag, label in RELEASES]
    out = ["| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |",
           "|---|---:|---:|---:|---:|"]
    full = [(u, v) for u, v in results.items() if u.variant == "full"]
    for label, check in checks:
        scores = [check(v, u.vdd) for u, v in full if v]
        out.append(f"| {label} | {scores.count(True)} | {scores.count(False)} | "
                   f"{scores.count(None)} | {len(full) - len(scores)} |")
    return out


RELEASES = (("ramp", "12 V/s startup"), ("rel2", "return from 0.60 V"),
            ("rel3", "return from trip − 50 mV"), ("rel4", "12 V/s recovery from 0.4 V"),
            ("cold1", "100 µs paused startup"), ("cold2", "10 µs paused startup"))


def measurement_tables(results):
    ran = [(u, v) for u, v in results.items() if v]
    out = ["## Paired trips", "",
           "| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | "
           "Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) |",
           "|---|---|---:|---:|---:|---|---:|---:|"]
    label = {True: "yes", False: "no", None: "n/a"}
    for u, v in ran:
        if "trips" in run.VARIANTS[u.variant]:
            resolution = within(hysteresis(v), -RESOLUTION_V, RESOLUTION_V) if u.variant == "nohys" else None
            out += [f"| {u.uid} | {fmt(v.get('vrise_lo'), digits=5)} to {fmt(v.get('vrise_hi'), digits=5)} "
                    f"| {fmt(v.get('vrise'), digits=5)} | {fmt(v.get('m_vfall'), digits=5)} "
                    f"| {fmt(hysteresis(v), 1e3, 2)} | {label[resolution]} | {fmt(v.get('m_vpin'))} | {fmt(v.get('m_idd'), 1e6)} |"]
    out += ["", "## 1 µs dip and recovery", "",
            "| Unit | Min pin (V) | Min comparator output during dip (V) | "
            "Min pin − VDD/2 through recovery (V) | Held high |",
            "|---|---:|---:|---:|---|"]
    dipping = [(u, v) for u, v in ran if "dips" in run.VARIANTS[u.variant]]
    for u, v in dipping:
        out.append(f"| {u.uid} | {fmt(v.get('m_4a_min'), digits=5)} "
                   f"| {fmt(v.get('m_4a_cmp'), digits=5)} | {fmt(v.get('m_4a_margin'))} "
                   f"| {label[immunity_score(v)]} |")
    out += ["", "## 3 µs faults", "",
            "| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start "
            "of fall (µs) | Assertion from overdrive entry (µs) | Within 4b |",
            "|---|---|---:|---:|---:|---:|---|"]
    for u, v in dipping:
        for tag, fall, name in (("4b60", "fall2", "0.60 V"), ("4bod", "fall3", "trip − 50 mV")):
            start, t = entry_time(v, u.vdd, tag), v.get(f"m_{tag}_t")
            elapsed = None if t is None else t - run.dips_wave(u.vdd).marks[fall][0]
            delay = None if start is None or t is None else t - start
            out.append(f"| {u.uid} | {name} | {fmt(v.get(f'm_{tag}_vdd'), digits=5)} "
                       f"| {fmt(v.get(f'm_{tag}_lo'), digits=5)} | {fmt(elapsed, 1e6)} "
                       f"| {fmt(delay, 1e6)} | {label[fault_score(v, u.vdd, tag)]} |")
    out += ["", "## Valid low and released high", "",
            "| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | "
            "Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | "
            "10 pF only: released / after 10 µs at 0.60 V / recovered (V) |",
            "|---|---:|---:|---:|---:|---|"]
    for u, v in ran:
        if u.variant == "full":
            pins = [fmt(v.get(k), digits=5) for k in ("m_cold1_max", "m_cold2_max", "m_4c_max")]
            start, event = entry_time(v, u.vdd, "4c"), v.get("m_4c_t")
            pins.append(fmt(None if start is None or event is None else event - start, 1e6))
            pins.append(" / ".join(fmt(v.get(k), digits=5) for k in ("m_npu", "m_npu_low", "m_npu_recovered")))
            out.append(f"| {u.uid} | " + " | ".join(pins) + " |")
    out += ["", "## Release delay intervals", "",
            "| Unit | Edge | Leaving 0.20 V (µs) | Reaching half-rail (µs) | Within 4d |",
            "|---|---|---|---|---|"]
    for u, v in ran:
        if u.variant != "full":
            continue
        for tag, name in RELEASES:
            bounds = release_bounds(v, u.vdd, tag)
            intervals = (None, None) if bounds is None else bounds[:2]
            times = ["n/a" if i is None else f"{fmt(i[0], 1e6)} to {fmt(i[1], 1e6)}" for i in intervals]
            out.append(f"| {u.uid} | {name} | {' | '.join(times)} | {label[release_score(v, u.vdd, tag)]} |")
    return out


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


def markdown(results: dict, streams: dict, unfinished: dict, backends: dict, record_id: str,
             refusals: dict | None = None, subset_reason: str | None = None) -> str:
    netlist_sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    ran = sum(bool(v) for v in results.values())
    total = len(results)
    out = [f"# Record {record_id}: por_reset reset-path characterization", ""]
    if ran < total:
        out += [f"> **PARTIAL RECORD: {ran} of {total} units have results.**", ""]
    if subset_reason:
        out += [subset_reason, ""]
    if refusals:
        for group, detail in sorted(refusals.items()):
            out.append(f"- {group} submission: {detail['code']} ({detail['attempts']} launch attempts)")
        out.append("")
    out += [
        "Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, "
        "no mismatch or layout parasitics.",
        "",
        f"- DUT `design/por_reset.spice`, SHA-256 `{netlist_sha}`.",
        f"- Ideal reference {run.VREF_V:g} V, starts at {run.T_REF_S:g} s and rises over "
        f"{run.T_REF_RISE_S*1e6:g} µs. The comparator bias comes from the DUT.",
        "- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground "
        "and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.",
        "- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. "
        "Negative controls use 1.20 V. Tables list the units with verified output.",
        "- ngspice via `klt sim`: " + ", ".join(f"{g} ({b})" for g, b in backends.items()),
        "",
        "## Measurement criteria",
        "",
        "- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint "
        "must reach half-rail by the 1 ms hold check before eight bisections. The falling decision "
        "is the comparator crossing half its instantaneous rail on the downward sweep from release.",
        "- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V "
        "and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).",
        "- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing "
        "or ineligible falling decision disables the latter fault. The delay starts on entry "
        "to overdrive. A qualifying fault whose pin stays above 0.20 V misses the deadline.",
        "- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and "
        "from the 4b deadline to the end of the 100 µs step hold.",
        "- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching "
        "half-rail within 1 ms. Each interval uses the measured rising bracket and bounds the "
        "pin crossing by the transient step. A boundary-straddling interval is inconclusive.",
        "- The nocap control removes CF. A negative 4a margin from a released state shows a "
        "false assertion. The nohys control bypasses RB2 permanently; compare its paired "
        "difference with the 5 mV resolution.",
        "",
        "## Counts against the proposed targets",
        "",
    ]
    out += summary(results) + [""] + measurement_tables(results)
    out += unfinished_lines(unfinished)
    out += ["", "No unit is graded against a ratified bound. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) "
            f"in `{record_id}/*-report.json.gz`. Decks are regenerated from `run.py`.", ""]
    return "\n".join(out)


def write_record(out_dir: Path, record_id: str, subset_reason: str | None = None) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    results, streams, unfinished, backends = collect(out_dir)
    text = markdown(results, streams, unfinished, backends, record_id, fleet_refusals(out_dir), subset_reason)
    bundle.mkdir(parents=True)
    for path in sorted(out_dir.glob("*/report.json")) + sorted(out_dir.glob("*/stdout.json")):
        if path.name == "stdout.json" and (path.parent / "report.json").is_file():
            continue
        (bundle / f"{path.parent.name}-{path.name}.gz").write_bytes(
            gzip.compress(path.read_bytes(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)
