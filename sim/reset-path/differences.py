#!/usr/bin/env python3
"""Per-unit differences between records, for a record's campaign coverage.

    python3 sim/reset-path/differences.py RECORD_ID [EARLIER_ID ...]
        [--prior-coverage RECORD_ID ...]

Prints markdown: how each unit of RECORD_ID differs from the latest earlier
record that measured it (by default the three fleet records whose decks
predate the 10 ns return). Every proposed-target verdict that changed, the
measurements taken before the 12 V/s return that moved, and the return itself
with its bracket, step and 4d verdict. Pass any additional prior records in
commit order with --prior-coverage to include them in the coverage totals.
Standard library only.
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from collections.abc import Iterable
from pathlib import Path

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
import record  # noqa: E402
import run  # noqa: E402

#: Earlier records in commit order; the latest one that measured a unit is
#: its baseline.
EARLIER = ("2026-12-26-first-fleet-slices", "2026-12-26-retry-ladder-rerun-and-res-wcs",
           "2026-12-26-remaining-corners-and-nohys")
RETURN = "4d, 12 V/s recovery from 0.4 V"
#: The return's own bracket and step; the earlier decks have neither.
RETURN_KEYS = re.compile(r"^(vrise_rel4|m_rel4_)")
#: What a measurement name ends in: a `WHEN` crossing or a step is a time;
#: everything else that is not a count or the current is a voltage.
TIME_KEYS = re.compile(r"_(t|high|again|low_again|relapse|step)$")
COUNT_KEYS = re.compile(r"^(recoveries_\d|m_(cmp|pin)_(edges|cycle))$")
#: A smaller movement is not reported: the deck prints twelve significant
#: digits, so solver noise sits far below these.
TOLERANCE = {"V": 1e-6, "s": 1e-9, "A": 1e-12, "count": 0.5}
LABEL = {True: "within", False: "outside", None: "unscored"}
BENCHES = {"4a": "1 µs dip", "4b60": "0.60 V fault", "4bod": "trip − 50 mV fault",
           "4c": "0.4 V step", "4c_hold": "0.4 V hold", "rel2": "0.60 V return",
           "rel3": "trip − 50 mV return", "cold1": "cold 100 µs ramp",
           "cold2": "cold 10 µs ramp", "npu": "no pull-up", "npu_recovered": "no pull-up recovery",
           "ramp": "12 V/s startup", "dip1": "1 µs dip", "dip2": "0.60 V fault",
           "dip3": "trip − 50 mV fault"}
QUANTITIES = {"t": "assertion time", "high": "half-rail crossing", "again": "second half-rail crossing",
              "low_again": "leaving valid low again", "relapse": "relapse", "start": "pin at the start",
              "end": "margin at the end", "lo": "minimum pin", "vdd": "bottom", "max": "maximum pin",
              "margin": "margin", "min": "minimum pin", "cmp": "minimum comparator output",
              "flt": "minimum filter node", "after": "pin after recovery", "low": "pin at the dip",
              "late": "pin 1 ms after the edge", "pin": "pin at the end", "step": "largest step",
              "hold_step": "largest hold step"}
NAMED = {"vrise_lo": "rising bracket, low end", "vrise_hi": "rising bracket, high end",
         "vrise": "rising midpoint", "m_vfall": "falling decision", "m_vpin": "VDD at pin assertion",
         "m_idd": "released current", "m_cmp_edges": "comparator transitions",
         "m_pin_edges": "pin transitions", "m_rst_start": "maximum pin in the first 80 ms",
         "m_rst_hi": "pin at the sweep start", "m_tail": "tail node at the sweep start",
         "m_vsense": "divider node at the sweep start",
         "m_vrise_sweep": "comparator rising crossing on the sweep",
         "pin_at_deadline": "pin at the step deadline", "held_pin": "pin held to the step deadline",
         "cmp_crest": "comparator margin at the sweep crest", "pin_crest": "pin margin at the sweep crest",
         "cmp_initial": "comparator margin at 0.4 V on the ramp",
         "pin_initial": "pin margin at 0.4 V on the ramp", "vrise_lo_pin": "pin at the low search hold",
         "vrise_hi_pin": "pin at the high search hold"}


def gloss(key: str) -> str:
    """A measurement name in words; a name without an entry stays in code."""
    if key in NAMED:
        return NAMED[key]
    match = re.fullmatch(r"m_(ramp|rel\d|cold\d)_(t|high)", key)
    if match:
        event = "leaving valid low" if match.group(2) == "t" else "reaching half-rail"
        return f"{BENCHES[match.group(1)]} {event}"
    match = re.fullmatch(r"m_(npu_recovered|[a-z0-9]+)_(\w+)", key)
    if match and match.group(1) in BENCHES and match.group(2) in QUANTITIES:
        return f"{BENCHES[match.group(1)]} {QUANTITIES[match.group(2)]}"
    match = re.fullmatch(r"vrise_(cold\d)((?:_lo|_hi)?)(_pin)?", key)
    if match:
        end = {"_lo": " bracket, low end", "_hi": " bracket, high end",
               "": " midpoint"}[match.group(2)]
        hold = " pin at the search hold" if match.group(3) else ""
        return f"{BENCHES[match.group(1)]} rising{end}{hold}"
    match = re.fullmatch(r"recoveries_(\d)", key)
    if match:
        return f"retries at `{run.RECOVERY[int(match.group(1))]}`"
    return f"`{key}`"


def load(record_id: str) -> dict[str, dict]:
    """Unit -> measurements, from a record's archived ngspice output."""
    path = record.HERE / "records" / record_id / "stdout.json.gz"
    return {uid: record.parse(stream)
            for uid, stream in json.loads(gzip.decompress(path.read_bytes())).items()}


def traces_return(v: dict) -> bool:
    """The deck that took these measurements traced the return at 10 ns and
    bracketed its crossing."""
    return "vrise_rel4_lo" in v and record.resolved(v, "m_rel4_step")


def with_fine_return(results: Iterable[dict[str, dict]] | None = None) -> dict[str, set[str]]:
    """Variant -> units with a 10 ns return in the supplied results or the whole archive."""
    if results is None:
        results = (load(path.parent.name)
                   for path in sorted((record.HERE / "records").glob("*/stdout.json.gz")))
    out: dict[str, set[str]] = {variant: set() for variant in run.VARIANTS}
    for measurements in results:
        for uid, v in measurements.items():
            variant = uid.split("_", 1)[0]
            if variant in out and traces_return(v):
                out[variant].add(uid)
    return out


def verdict_changes(before: dict, after: dict, unit: run.Unit) -> list[tuple[str, str, str]]:
    """(target, earlier, now) for every proposed target before the return
    whose verdict differs."""
    out = []
    for label, check in record.checks():
        if label == RETURN:
            continue
        a, b = check(before, unit.vdd), check(after, unit.vdd)
        if a != b:
            out.append((label, LABEL[a], LABEL[b]))
    return out


def kind(key: str) -> str:
    if COUNT_KEYS.match(key):
        return "count"
    if key == "m_idd":
        return "A"
    return "s" if TIME_KEYS.search(key) else "V"


def show(key: str, value: float) -> str:
    scale = kind(key)
    if scale == "count":
        return f"{value:.0f}"
    if scale == "V":
        return f"{value:.6f} V"
    if scale == "A":
        return f"{value * 1e6:.3f} µA"
    if abs(value) < 1e-6:
        return f"{value * 1e9:.3f} ns"
    return f"{value * 1e6:.3f} µs"


def movement(key: str, before: float, after: float) -> str:
    if kind(key) == "count":
        return f"{gloss(key)} {before:.0f} → {after:.0f}"
    unit, scale = {"V": ("µV", 1e6), "s": ("ns", 1e9), "A": ("nA", 1e9)}[kind(key)]
    return f"{gloss(key)} {show(key, before)} → {show(key, after)} ({(after - before) * scale:+.1f} {unit})"


def moved(before: dict, after: dict) -> dict[str, list[tuple[float, str]]]:
    """Per kind, the shared measurements beyond tolerance: (size, text),
    largest first. The return's own measurements are left out."""
    out: dict[str, list[tuple[float, str]]] = {}
    for key in sorted(before.keys() & after.keys()):
        if RETURN_KEYS.match(key):
            continue
        a, b = before[key], after[key]
        size = abs(b - a)
        if size > TOLERANCE[kind(key)]:
            out.setdefault(kind(key), []).append((size, movement(key, a, b)))
    for rows in out.values():
        rows.sort(reverse=True)
    return out


def appeared(before: dict, after: dict) -> list[str]:
    """Measurements one deck has and the other lacks, outside the return. A
    retry rung only this deck took is left out (the record's aborted-analyses
    section lists it); one only the earlier deck took is listed here."""
    return [f"{'now' if key in after else 'no longer'} {gloss(key)}"
            for key in sorted(before.keys() ^ after.keys())
            if not RETURN_KEYS.match(key)
            and not (key.startswith("recoveries_") and key in after)]


def trip_cells(before: dict, after: dict) -> list[str]:
    """The rising bracket and the falling decision, earlier → now, when they
    moved; the bracket moves only when an end does."""
    out = []
    for keys in (("vrise_lo", "vrise_hi"), ("m_vfall",)):
        was, now = ([d.get(k) for k in keys] for d in (before, after))
        if was == now:
            out.append("unchanged" if was[0] is not None else "n/a")
        elif None in was or None in now:
            out.append(f"{fmt_bracket(was)} → {fmt_bracket(now)}")
        elif any(abs(b - a) > TOLERANCE["V"] for a, b in zip(was, now)):
            out.append(f"{fmt_bracket(was)} → {fmt_bracket(now)}")
        else:
            out.append("unchanged")
    return out


def fmt_bracket(values: list) -> str:
    if None in values:
        return "n/a" if values[0] is None else f"{values[0]:.6f} V"
    if len(values) == 1:
        return f"{values[0]:.6f} V"
    return f"{values[0]:.5f} to {values[1]:.5f} V"


def return_cells(unit: run.Unit, v: dict) -> list[str]:
    bounds = record.release_bounds(v, unit.vdd, "rel4")
    rail = record.release_rail(v, unit.vdd, "rel4")
    times = ["n/a" if i is None else f"{record.fmt(i[0], 1e6)} to {record.fmt(i[1], 1e6)}"
             for i in ((None, None) if bounds is None else bounds[:2])]
    return [record.fmt(v.get("m_rel4_step"), 1e9, 3), record.trip_bracket(v, "vrise_rel4"), *times,
            "n/a" if rail is None else f"{record.fmt(rail[0])} to {record.fmt(rail[1])}",
            LABEL[record.release_score(v, unit.vdd, "rel4")]]


def coverage(now: dict[str, dict], units: dict[str, run.Unit],
             prior: list[dict[str, dict]]) -> list[str]:
    """Report 10 ns coverage and grade the outstanding units from the archived measurements."""
    archives = [*prior, now]
    fine = with_fine_return(archives)
    grid = {variant: sum(u.variant == variant for u in units.values()) for variant in run.VARIANTS}
    full = [u for u in units.values() if u.variant == "full"]
    here = sum(traces_return(now.get(u.uid, {})) for u in full)
    total = len(fine["full"])
    summary = (f"The 12 V/s return from 0.4 V at 10 ns is measured in {total} of the "
               f"{grid['full']} `full` units: {here} in this record and {total - here} in earlier records.")
    outstanding = [u for u in full if u.uid not in fine["full"]]
    if outstanding:
        latest = {uid: v for archive in archives for uid, v in archive.items() if v}
        scores = {u.uid: record.release_score(latest.get(u.uid, {}), u.vdd, "rel4")
                  for u in outstanding}
        verdicts = list(scores.values())
        counts = ", ".join(f"{verdicts.count(score)} {LABEL[score]}"
                           for score in (False, None, True) if score in verdicts)
        summary += (f" The other {len(outstanding)} still need the 10 ns return. "
                    f"Their archived row 4d results are {counts}.")
        misses = [f"`{uid}`" for uid, score in scores.items() if score is False]
        if misses:
            summary += f" The units already outside row 4d are {', '.join(misses)}."
    controls = [f"`{variant}` {len(fine[variant])} of {grid[variant]}" for variant in run.CONTROL_VARIANTS]
    return [f"{summary} The controls: {', '.join(controls)}; the `nocap` deck replays the dips "
            "and brackets its return the same way, the `nohys` deck runs no dip bench and measures none."]


def section(record_id: str, earlier: tuple[str, ...] = EARLIER,
            *, prior_coverage: tuple[str, ...] = ()) -> list[str]:
    """The campaign coverage of one record: the return, then the differences."""
    comparisons = [load(rid) for rid in earlier]
    baseline = {uid: v for results in comparisons for uid, v in results.items()}
    prior = comparisons + [load(rid) for rid in prior_coverage]
    now = load(record_id)
    units = {u.uid: u for u in run.units()}
    ran = sorted(uid for uid, v in now.items() if v and units[uid].variant == "full")
    changes = {uid: verdict_changes(baseline.get(uid, {}), now[uid], units[uid])
               for uid in ran if baseline.get(uid)}
    kept = [uid for uid in changes if not changes[uid]]
    flipped = [uid for uid in ran if changes.get(uid)]
    links = ", ".join(f"[{e}]({e}.md)" for e in reversed(earlier))
    out = ["## Campaign coverage", "", *coverage(now, units, prior), "",
           "### The 12 V/s return in this record", "",
           "| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | "
           "Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |",
           "|---|---:|---|---|---|---|---|"]
    out += [f"| {uid} | " + " | ".join(return_cells(units[uid], now[uid])) + " |" for uid in ran]
    out += ["", f"### Differences before the return from the {links} records", "",
            f"{len(kept)} of the {len(changes)} units with an earlier result keep every verdict "
            f"before the return; {len(flipped)} change at least one.", "",
            "**Units that change a verdict**", ""]
    out += (["| Unit | Proposed target | Earlier | This record |", "|---|---|---|---|"]
            + [f"| {uid} | {label} | {a} | {b} |" for uid in flipped
               for label, a, b in changes[uid]]) if flipped else ["None."]
    out += ["", "**Largest movements in each unit** (measurements beyond "
            f"{TOLERANCE['V'] * 1e6:g} µV, {TOLERANCE['s'] * 1e9:g} ns and "
            f"{TOLERANCE['A'] * 1e9:g} nA; the return's own measurements are left out)", "",
            "| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage "
            "movement | Largest time movement | Moved | Measurements one deck lacks |",
            "|---|---|---|---|---|---|---:|---|"]
    for uid in ran:
        before = baseline.get(uid)
        if not before:
            continue
        rows = moved(before, now[uid])
        shared = len([key for key in before.keys() & now[uid].keys() if not RETURN_KEYS.match(key)])
        count = sum(len(rows.get(k, [])) for k in TOLERANCE)
        # The trips have their own columns; the largest movement is among the rest.
        other = [row for row in rows.get("V", []) if not row[1].startswith(("rising ", "falling "))]
        out.append(f"| {uid} | {'yes' if uid in kept else 'no'} "
                   f"| {' | '.join(trip_cells(before, now[uid]))} "
                   f"| {other[0][1] if other else 'none'} "
                   f"| {rows['s'][0][1] if rows.get('s') else 'none'} | {count} of {shared} "
                   f"| {'; '.join(appeared(before, now[uid])) or 'none'} |")
    return out


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("record_id")
    parser.add_argument("earlier", nargs="*", metavar="EARLIER_ID",
                        help="comparison records in commit order (defaults to the three fleet baselines)")
    parser.add_argument("--prior-coverage", nargs="+", metavar="RECORD_ID", default=(),
                        help="additional prior records in commit order for coverage only")
    args = parser.parse_args(argv)
    print("\n".join(section(args.record_id, tuple(args.earlier) or EARLIER,
                            prior_coverage=tuple(args.prior_coverage))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
