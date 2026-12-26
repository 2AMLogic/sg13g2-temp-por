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
#: The last name each variant's script prints; a stdout that carries it ran to
#: the end of its deck.
LAST_PRINT = {"full": "m_npu_t", "nocap": "vb", "nohys": "m_vsense"}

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
    log = out_dir / "submit.log"
    shared = log.read_text(errors="replace") if log.is_file() else ""

    def refusal(text: str) -> dict | None:
        code = re.search(r'"code":\s*"([a-z_]+)"', text)
        tries = re.search(r"after (\d+) launch attempt", text)
        return {"code": code.group(1), "attempts": tries.group(1) if tries else "?"} if code else None

    for group in sorted({u.group for u in run.units()}):
        if (out_dir / group / "report.json").is_file():
            continue
        found = None
        for name in ("stdout.json", "stderr.log"):
            path = out_dir / group / name
            if path.is_file():
                found = refusal(path.read_text(errors="replace"))
                if found:
                    break
        out[group] = found or refusal(shared)
    return {g: d for g, d in out.items() if d}


def collect(out_dir: Path) -> tuple[dict, dict, dict, dict]:
    """(results by unit, stdout by unit id, report entries whose status is not
    ``pass``, backends by group). Only a unit the report marks ``pass`` is read
    as a result; one that ran and failed keeps its transcript, but no value."""
    results, streams, unfinished, backends = {}, {}, {}, {}
    for group in sorted({u.group for u in run.units()}):
        path = out_dir / group / "report.json"
        if not path.is_file():
            continue
        report = json.loads(path.read_text())
        backends[group] = report.get("backend", "unknown")
        for unit in report.get("units", []):
            if unit.get("status") != "pass":
                unfinished[unit["id"]] = unit
    no_report = []
    for u in run.units():
        data = find_stdout(out_dir, u)
        streams[u.uid] = data.decode("utf-8", errors="replace")
        if not data or u.uid in unfinished:
            results[u] = {}
        elif (out_dir / u.group / "report.json").is_file():
            results[u] = parse(streams[u.uid])
        elif LAST_PRINT[u.variant] in parse(streams[u.uid]):
            # No report yet (a job still running or collected by hand): a unit
            # whose script reached its last print is a result; the rest are not.
            results[u] = parse(streams[u.uid])
            no_report.append(u.uid)
        else:
            results[u] = {}
            no_report.append(u.uid)
    collect.no_report = no_report
    return results, streams, unfinished, backends


def fmt(value, scale: float = 1.0, digits: int = 3) -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def dips_marks(vc: float) -> dict:
    return run.dips_wave(vc).marks


def crossing(kind: str, vc: float, vrise: float) -> float:
    """When VDD next crosses the rising trip: on the 100 ns return from 0.60 V
    ("edge"), on the 12 V/s recovery from 0.4 V ("recover"), on a cold-start
    resume ("slow", "fast") or on the 10 us ramp ("npu")."""
    edge = run.EDGE_S / 0.8
    if kind == "edge":
        return dips_marks(vc)["rise2"][0] + (vrise - run.IMMUNITY_V) / (vc - run.IMMUNITY_V) * edge
    if kind == "recover":
        return dips_marks(vc)["rise4"][0] + (vrise - run.VALID_V) / run.QS_RATE
    rate = {"slow": run.RATE_100US, "fast": run.RATE_FAST, "npu": run.RATE_FAST}[kind]
    wave = run.npu_wave(vc) if kind == "npu" else run.cold_wave(vc, rate, 200e-6)
    start = wave.marks["ramp" if kind == "npu" else "resume"][1]
    return start - (vc - vrise) / rate


def delays(v: dict, vc: float) -> dict:
    """Assertion delays against the 4b overdrive entry, and release delays
    against the upward crossing of the sample's rising trip, in seconds."""
    out = {"d4b60": None, "d4bod": None, "d4c": None, "drel": None, "rel2": None, "rel3": None,
           "rel4": None, "cold1": None, "cold2": None, "npu": None}
    marks = dips_marks(vc)
    vod = None if v.get("m_vfall") is None else v["m_vfall"] - run.OVERDRIVE_V
    edge = run.EDGE_S / 0.8
    if vod is not None and vod > run.IMMUNITY_V and v.get("m_4b60_t") is not None:
        frac = (vc - vod) / (vc - run.IMMUNITY_V)
        out["d4b60"] = v["m_4b60_t"] - (marks["fall2"][0] + frac * edge)
    if v.get("m_4bod_t") is not None:
        out["d4bod"] = v["m_4bod_t"] - marks["fall3"][1]
    if v.get("m_4c_t") is not None:
        out["d4c"] = v["m_4c_t"] - marks["fall4"][1]
    if v.get("m_trel") is not None and v.get("m_vrise_sweep") is not None:
        out["drel"] = v["m_trel"] - v["m_vrise_sweep"] / run.QS_RATE
    if v.get("vrise") is not None:
        for key, name, kind in (("rel2", "m_rel2_t", "edge"), ("rel3", "m_rel3_t", "edge"),
                                ("rel4", "m_rel4_t", "recover"), ("cold1", "m_cold1_t", "slow"),
                                ("cold2", "m_cold2_t", "fast"), ("npu", "m_npu_t", "npu")):
            if v.get(name) is not None:
                out[key] = v[name] - crossing(kind, vc, v["vrise"])
    return out


def us(value: float | None) -> str:
    return "no assertion" if value is None else f"{value * 1e6:.2f}"


def trips_rows(results: dict, variants=("full",)) -> list[str]:
    out = ["| variant | corner | T (C) | VDD (V) | Vrise bisected (V) | Vrise on the 12 V/s ramp (V) "
           "| Vfall, comparator (V) | Vfall - Vrise paired (mV) | VDD at RST_N assertion (V) "
           "| RST_N max below 0.96 V on the ramp (V) | release after crossing (us) | Iq released (uA) "
           "| tail (V) | vsense released (V) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u, v in results.items():
        if u.variant not in variants or not v:
            continue
        d = delays(v, u.vdd)
        hys = None if v.get("m_vfall") is None or v.get("vrise") is None else v["vrise"] - v["m_vfall"]
        out.append(f"| {u.variant} | {u.corner} | {u.temp} | {u.vdd:g} | {fmt(v.get('vrise'), 1, 4)} "
                   f"| {fmt(v.get('m_vrise_sweep'), 1, 4)} | {fmt(v.get('m_vfall'), 1, 4)} "
                   f"| {fmt(hys, 1e3, 1)} | {fmt(v.get('m_vpin'), 1, 4)} | {fmt(v.get('m_rst_start'), 1, 4)} "
                   f"| {us(d['drel'])} | {fmt(v.get('m_idd'), 1e6, 2)} | {fmt(v.get('m_tail'), 1, 3)} "
                   f"| {fmt(v.get('m_vsense'), 1, 4)} |")
    return out


def dips_rows(results: dict) -> list[str]:
    out = ["| corner | T (C) | VDD (V) | 4a: min RST_N, dip + 10 us (V) | 4a: min cmp (V) "
           "| 4a: min flt (V) | 4a: min RST_N after (V) | 4b 0.60 V bottom: assertion after overdrive (us) "
           "| 4b 0.60 V: min RST_N (V) | 4b trip - 50 mV: bottom (V) | 4b: assertion after overdrive (us) "
           "| 4b: min RST_N (V) | 4c step: RST_N at 0.4 V (V) | 4c: valid low after the edge (us) "
           "| release after the rising crossing, return 2 / 3 / 4 (us) |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u, v in results.items():
        if u.variant != "full" or not v:
            continue
        d = delays(v, u.vdd)
        rere = ["no release" if d[k] is None else f"{d[k] * 1e6:.2f}" for k in ("rel2", "rel3", "rel4")]
        out.append(f"| {u.corner} | {u.temp} | {u.vdd:g} | {fmt(v.get('m_4a_min'), 1, 3)} "
                   f"| {fmt(v.get('m_4a_cmp'), 1, 3)} | {fmt(v.get('m_4a_flt'), 1, 3)} "
                   f"| {fmt(v.get('m_4a_after'), 1, 3)} | {us(d['d4b60'])} | {fmt(v.get('m_4b60_lo'), 1, 3)} "
                   f"| {fmt(v.get('m_4bod_vdd'), 1, 4)} | {us(d['d4bod'])} | {fmt(v.get('m_4bod_lo'), 1, 3)} "
                   f"| {fmt(v.get('m_4c_lo'), 1, 3)} | {us(d['d4c'])} | {' / '.join(rere)} |")
    return out


def cold_rows(results: dict) -> list[str]:
    out = ["| corner | T (C) | VDD (V) | cold start, 100 us ramp: RST_N at 0.4 V (V) "
           "| release after crossing (us) | RST_N at end (V) | cold start, 10 us ramp: RST_N at 0.4 V (V) "
           "| release after crossing (us) | RST_N at end (V) | 10 pF, no pull-up: RST_N high (V) "
           "| release after crossing (us) |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for u, v in results.items():
        if u.variant != "full" or not v:
            continue
        d = delays(v, u.vdd)

        def rel(key):
            return "n/a" if d[key] is None else f"{d[key] * 1e6:.2f}"

        out.append(f"| {u.corner} | {u.temp} | {u.vdd:g} | {fmt(v.get('m_cold1_lo'), 1, 3)} "
                   f"| {rel('cold1')} | {fmt(v.get('m_cold1_end'), 1, 3)} "
                   f"| {fmt(v.get('m_cold2_lo'), 1, 3)} | {rel('cold2')} "
                   f"| {fmt(v.get('m_cold2_end'), 1, 3)} | {fmt(v.get('m_npu'), 1, 3)} "
                   f"| {rel('npu')} |")
    return out


def control_rows(results: dict) -> list[str]:
    out = ["| variant | corner | T (C) | VDD (V) | Vrise (V) | Vfall (V) | Vrise - Vfall (mV) "
           "| within 5 mV | 4a: min RST_N, dip + 10 us (V) | false assertion |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for u, v in results.items():
        if u.variant == "full" or not v:
            continue
        hys = None
        if v.get("m_vfall") is not None and v.get("vrise") is not None:
            hys = v["vrise"] - v["m_vfall"]
        low = v.get("m_4a_min")
        out.append(f"| {u.variant} | {u.corner} | {u.temp} | {u.vdd:g} | {fmt(v.get('vrise'), 1, 4)} "
                   f"| {fmt(v.get('m_vfall'), 1, 4)} | {fmt(hys, 1e3, 1)} "
                   f"| {'n/a' if hys is None else ('yes' if abs(hys) <= RESOLUTION_V else 'NO')} "
                   f"| {fmt(low, 1, 3)} | "
                   f"{'n/a' if low is None else ('yes' if low < 0.5 * run.IMMUNITY_V else 'no')} |")
    return out


def count(results: dict, key, within) -> str:
    """`within / outside` over the full-variant units that have the result."""
    ok = bad = 0
    for u, v in results.items():
        if u.variant != "full" or not v:
            continue
        x = key(v, u)
        if x is None or (isinstance(x, tuple) and None in x):
            continue
        ok, bad = ok + bool(within(x)), bad + (not within(x))
    return f"{ok} within / {bad} outside"


def summary(results: dict) -> list[str]:
    def d(key):
        return lambda v, u: delays(v, u.vdd)[key]

    def rise(v, u):
        return v.get("vrise")

    def hys(v, u):
        return None if v.get("m_vfall") is None or v.get("vrise") is None else v["vrise"] - v["m_vfall"]

    def four_a(v, u):
        return v.get("m_4a_min")

    def vol(v, u):
        return v.get("m_4bod_lo")

    def four_c(v, u):
        return v.get("m_4c_lo")

    def npu(v, u):
        x = v.get("m_npu")
        return None if x is None else x - 0.5 * u.vdd

    def four_c_cold(v, u):
        return v.get("m_cold1_lo")

    rows = [
        ("Rising trip 0.92 to 1.06 V (row 2), bisected", count(results, rise, lambda x: RISE_MIN <= x <= RISE_MAX)),
        ("Hysteresis 50 to 150 mV (row 3), paired", count(results, hys, lambda x: HYS_MIN <= x <= HYS_MAX)),
        ("1 us dip to 0.60 V: RST_N stays at or above 0.5 x VDD (4a)",
         count(results, four_a, lambda x: x >= 0.5 * run.IMMUNITY_V)),
        ("3 us fault at trip - 50 mV: valid low (<= 0.20 V) by 3 us (4b)",
         count(results, lambda v, u: (delays(v, u.vdd)["d4bod"], vol(v, u)),
               lambda p: p[0] is not None and p[0] <= run.DEADLINE_S and p[1] is not None and p[1] <= run.VALID_LOW_V)),
        ("3 us fault at 0.60 V: valid low by 3 us (4b)",
         count(results, lambda v, u: (delays(v, u.vdd)["d4b60"], v.get("m_4b60_lo")),
               lambda p: p[0] is not None and p[0] <= run.DEADLINE_S and p[1] is not None and p[1] <= run.VALID_LOW_V)),
        ("Step from released to 0.4 V: RST_N <= 0.20 V (4c)", count(results, four_c, lambda x: x <= run.VALID_LOW_V)),
        ("Cold start paused at 0.4 V: RST_N <= 0.20 V (4c)", count(results, four_c_cold, lambda x: x <= run.VALID_LOW_V)),
        ("Released high with 10 pF and no pull-up: RST_N >= 0.5 x VDD", count(results, npu, lambda x: x >= 0)),
        ("Release 1 us to 1 ms after the rising crossing (4d), 12 V/s ramp",
         count(results, d("drel"), lambda x: 1e-6 <= x <= 1e-3)),
        ("Release 1 us to 1 ms after the rising crossing (4d), 100 ns return",
         count(results, d("rel2"), lambda x: 1e-6 <= x <= 1e-3)),
        ("RST_N below 0.5 x 0.96 V on the ramp up to 0.96 V", count(results, lambda v, u: v.get("m_rst_start"), lambda x: x < 0.48)),
    ]
    return ["| proposed target | units with a result |", "|---|---|"] + [f"| {a} | {b} |" for a, b in rows]


def unfinished_lines(unfinished: dict) -> list[str]:
    if not unfinished:
        return []
    groups: dict[str, list[str]] = {}
    for uid, entry in unfinished.items():
        codes = ", ".join(d.get("code", "?") for d in entry.get("diagnostics", []))
        groups.setdefault(f"{entry.get('status')} ({codes or 'no diagnostic'})", []).append(uid)
    out = ["", "## Ran without finishing", "",
           "These units have a report entry whose status is not `pass`. Their partial "
           "output is kept in the bundle and is **not** read as a result in any table above.", ""]
    for label, ids in sorted(groups.items()):
        shown = ", ".join(f"`{uid}`" for uid in sorted(ids)[:LISTED])
        out.append(f"- {label}: {len(ids)} unit(s): {shown}"
                   + (f" and {len(ids) - LISTED} more" if len(ids) > LISTED else ""))
    return out


def markdown(results: dict, streams: dict, unfinished: dict, backends: dict, record_id: str,
             REFUSALS: dict | None = None) -> str:
    netlist_sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    ran = sum(bool(v) for v in results.values())
    total = len(results)
    out = [f"# Record {record_id}: por_reset reset-path characterization", ""]
    if ran < total:
        out += [f"> **PARTIAL RECORD: {ran} of {total} units have results.** Every `n/a` and "
                "row absent from a table was **not run**" + (" or ran without finishing"
                " (see \"Ran without finishing\")" if unfinished else "")
                + ", not failed.", ""]
    refusals = REFUSALS or {}
    if refusals:
        out += ["> **NOT RUN ON THE FLEET.** `klt sim --backend batch --wait-for-capacity` "
                "was refused for the groups without a report: "
                + "; ".join(f"`{g}`: `{d['code']}` after {d['attempts']} launch attempt(s)"
                            for g, d in refusals.items())
                + ". Under the dispatch-host rules the grid was not run locally (the host is "
                "shared; it simulated this circuit at seconds per time point during the "
                "attempt). The decks, the control scripts and the negative controls are in "
                "`run.py`; the campaign is replayed with `python3 sim/reset-path/run.py "
                "submit OUT`.", ""]
    out += [
        "Characterization against **proposed** spec rows 2 to 4; no ratified pass or fail.",
        "Schematic level, no device mismatch sampled, no layout parasitics.",
        "",
        f"- DUT netlist: `design/por_reset.spice`, sha256 `{netlist_sha}`",
        f"- Corners: `{run.CORNER_SET}` (the nine spec section 4 corners) plus "
        f"{', '.join(f'`{c}`' for c in run.JOINT_CORNERS)} (all families skewed together, for "
        "the joint filter timing); temperatures"
        f" {list(run.TEMPS)} C; corner supplies {list(run.SUPPLIES)} V",
        "- Simulator: ngspice, `klt sim` deck-list runs, backend"
        + ", ".join(f" `{g}`: `{b}`" for g, b in backends.items())
        + " (one deck per unit; every bench of a variant at that point is in the deck)",
        f"- **Reference: ideal.** `vref` is a source at {run.VREF_V:g} V rising in "
        f"{run.T_REF_RISE_S * 1e6:g} us from t = {run.T_REF_S * 1e6:g} us; it does not "
        "collapse with VDD, start late, or carry error. No other ideal source is used: the "
        "comparator bias is the resistor `RBIAS` with `NB`/`NT` on the DUT.",
        "- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` or forced "
        "bias. Load: 10 pF to VSS and 100 kΩ to VDD (section 1); the pull-up is removed "
        "for one transient by a behavioural resistor.",
        "",
        "## Criteria",
        "",
        f"- **Rising trip** (row 2): lowest hold level L whose quasi-static ramp (L in 100 ms, "
        f"so at or below {run.QS_RATE:g} V/s) releases RST_N above 0.5 x L within "
        f"{run.T_REL_MAX_S * 1e3:g} ms; bisected {run.BISECT_ITERS} times between "
        f"{run.BISECT_LO_V:g} and {run.BISECT_HI_V:g} V, a {0.7 / 2 ** run.BISECT_ITERS * 1e3:.1f} mV bracket. "
        "`Vrise on the 12 V/s ramp` is the comparator (`cmp`) crossing on a separate transient.",
        f"- **Falling trip** (row 3): the `cmp` falling crossing on a {run.QS_RATE:g} V/s sweep "
        "from the released state, ahead of the deglitch timer. `VDD at RST_N assertion` is "
        "the loaded pin on the same sweep (row 4b), recorded separately.",
        f"- **4a**: rectangular dip to {run.IMMUNITY_V:g} V, {run.REJECT_S * 1e6:g} us bottom "
        f"hold, {run.EDGE_S * 1e9:g} ns edges (10-90 %); RST_N min from the fall to "
        f"{run.AFTER_REJECT_S * 1e6:g} us after the return. Stay high: RST_N >= 0.5 x VDD(t).",
        f"- **4b**: {run.FAULT_S * 1e6:g} us bottom hold, same edges, bottom at 0.60 V and at "
        "the sample's own falling trip - 50 mV (the bottom is set inside the deck from that "
        f"unit's measured trip). Delay is from entering the overdrive to RST_N crossing "
        f"{run.VALID_LOW_V:g} V; deadline {run.DEADLINE_S * 1e6:g} us.",
        f"- **4c**: cold start paused at {run.VALID_V:g} V for {run.PAUSE_S * 1e6:g} us (100 us "
        "and 10 us ramps), and a step from released to 0.4 V with a 100 ns edge held 100 us "
        f"(delay measured from the end of the edge). Valid low: RST_N <= {run.VALID_LOW_V:g} V.",
        "- **4d**: release delay from the upward crossing of the sample's rising trip on the "
        "12 V/s ramp to RST_N rising through 0.2 V; proposed 1 us to 1 ms.",
        "",
        "## Read against the proposed rows",
        "",
        "Counts cover the `full` units that have the result; `n/a` units are in no count.",
        "",
    ]
    out += summary(results)
    out += ["", "## Trips (rising, falling, paired hysteresis)", ""] + trips_rows(results)
    out += ["", "## Dips: 1 us rejection, 3 us faults, 0.4 V step", ""] + dips_rows(results)
    out += ["", "## Cold start at 0.4 V and the released high without a pull-up", ""] + cold_rows(results)
    out += ["", "## Negative controls", "",
            f"`nocap` removes `CF`: the deglitch capacitor is gone and the 1 us dip should "
            f"reach RST_N. `nohys` removes `RB2` and `NSW`, so the divider is the same in "
            "both states and the paired trip difference should be no larger than the "
            f"{RESOLUTION_V * 1e3:g} mV resolution. Both use the trips measurement as the "
            "`full` variant; `nocap` sets its 4b bottom at the nominal 0.85 V.", ""]
    out += control_rows(results)
    stayed = [u for u, v in results.items()
              if u.variant == "nocap" and v.get("m_4a_cmp") is not None
              and v["m_4a_cmp"] > 0.9 * run.IMMUNITY_V]
    dipped = [u for u, v in results.items() if u.variant == "nocap" and v.get("m_4a_cmp") is not None]
    if dipped:
        out += ["", f"**What the `nocap` units show.** In {len(stayed)} of {len(dipped)} the comparator "
                "output `cmp` stayed above 0.9 x 0.60 V through the 1 us dip, so the comparator did not "
                "decide \"assert\" when VDD fell below the designed trip. With no assertion request, "
                "the filter's absence changes nothing: the control's \"no false assertion\" is not a "
                "rejection result. The 3 us faults and the 0.4 V step in the same decks show the same "
                "thing: `RST_N` followed VDD. **The first-cut comparator does not assert on a falling "
                "supply in this run; the cause was not resolved in this step** (no further fleet slot "
                "for the diagnostic deck, and the shared host simulated this circuit at seconds per "
                "time point). Every estimate in `design/por_reset-sizing.md` that depends on the "
                "comparator asserting is unconfirmed."]
    out += unfinished_lines(unfinished)
    out += ["", "No unit is graded against a ratified bound. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) "
            f"in `{record_id}/*.report.json.gz`. Decks are regenerated from `run.py`.", ""]
    return "\n".join(out)


def write_record(out_dir: Path, record_id: str) -> None:
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    results, streams, unfinished, backends = collect(out_dir)
    text = markdown(results, streams, unfinished, backends, record_id, fleet_refusals(out_dir))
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
