#!/usr/bin/env python3
"""The `full` grid of one DUT across every record that measured it (issue #83).

    python3 sim/reset-path/grid.py [--dut SHA]

Merges the latest verified result of each `full` unit from the records
whose DUT SHA-256 is the committed export's (or `--dut`), so a campaign
finished in a later record reads as one grid. Prints the counts against
the proposed rows, the released-current range and 10 µA screen, the per-corner grids of margins
(4a pin margin, both 3 µs faults, the 0.4 V step and its hold, the cold
pauses and the fast returns), the limiting points with the smallest signed
margins, and every miss, unscored result and missing run. Scoring is
record.py's; nothing here grades against a ratified bound.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
import record  # noqa: E402
import run  # noqa: E402
from differences import load  # noqa: E402

LABEL = {True: "within", False: "outside", None: "unscored"}
TEMPS, SUPPLIES = run.TEMPS, run.SUPPLIES
CURRENT_SCREEN_A = 10e-6
FAST_RETURNS = (("rel2", "from 0.60 V"), ("rel3", "from trip − 50 mV"))


#: Commit order of records that share a date; names alone do not give it.
#: A later record of a listed date that is not listed here sorts after these.
COMMIT_ORDER = (
    "2026-12-26-resolved-holds-tt", "2026-12-26-corrected-tt", "2026-12-26-bracket-scored-tt",
    "2026-12-26-latch-and-startup-tt", "2026-12-26-bounded-return-tt", "2026-12-26-shared-crossing-tt",
    "2026-12-26-first-fleet-slices", "2026-12-26-retry-ladder-rerun-and-res-wcs",
    "2026-12-26-fine-return-tt", "2026-12-26-remaining-corners-and-nohys",
    "2026-12-26-fine-return-bcs-wcs", "2026-12-26-fine-return-ff-fs-tt",
    "2026-12-26-return-hbt-bcs-wcs",
    "2026-12-27-return-sf-res-bcs-wcs", "2026-12-27-return-tt-ss-ff", "2026-12-27-return-hbt-wcs",
    "2026-12-27-return-fs-res-bcs", "2026-12-27-return-ss-res-wcs-bcs-wcs", "2026-12-27-return-nocap",
    "2026-12-28-switched-coupling", "2026-12-28-switched-coupling-grid", "2026-12-28-fault-floor")


def chronology(name: str) -> tuple[str, int, str]:
    order = COMMIT_ORDER.index(name) if name in COMMIT_ORDER else len(COMMIT_ORDER)
    return name[:10], order, name


def records_on(dut: str) -> list[str]:
    """Records whose DUT is this export, oldest first."""
    found = []
    for path in sorted((HERE / "records").glob("*.md")):
        if record.dut_sha(path) == dut and (path.parent / path.stem).is_dir():
            found.append(path.stem)
    return sorted(found, key=chronology)


def merged(dut: str) -> tuple[dict[str, dict], dict[str, str]]:
    """Unit -> its latest measurements, and the record that supplied it."""
    latest, source = {}, {}
    for name in records_on(dut):
        for uid, values in load(name).items():
            if values:
                latest[uid], source[uid] = values, name
    return latest, source


def full_units() -> list[tuple[run.Unit, dict]]:
    units = getattr(run, "units")()
    return [(u, u.uid) for u in units if u.variant == "full"]


def after_edge(v: dict, vc: float, tag: str) -> float | None:
    """Time from the start of the recovery edge to the pin leaving valid low."""
    edge, left = record.release_edge(v, vc, tag), v.get(f"m_{tag}_t")
    return None if edge is None or left is None else left - edge[0]


def cell(values: list) -> str:
    return " / ".join(v if isinstance(v, str) else fmt(v) for v in values)


def fmt(value, scale=1.0, digits=3, unit=""):
    """record.fmt, with a unit suffix; a missing measurement prints as a dash."""
    return "—" if value is None else f"{value * scale:.{digits}f}{unit}"


def values(cell_values: list | dict | None) -> list:
    """A grid cell's entries by supply, in the header's order; dashes when unmeasured."""
    if cell_values is None:
        return ["—"] * len(SUPPLIES)
    if isinstance(cell_values, dict):
        return [cell_values.get(v, "—") for v in SUPPLIES]
    return cell_values


def grid(rows: dict[tuple[str, int], list[str]], title: str, head: str = "Corner") -> list[str]:
    out = [f"| {head} | " + " | ".join(f"{t:g} °C" for t in TEMPS) + " |", "|---|" + "---|" * len(TEMPS)]
    for corner in run.corners():
        cells = [cell(values(rows.get((corner, t)))) for t in TEMPS]
        out.append(f"| `{corner}` | " + " | ".join(cells) + " |")
    return [title, "", *out]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="grid.py", allow_abbrev=False)
    parser.add_argument("--dut", default=hashlib.sha256(run.NETLIST.read_bytes()).hexdigest())
    a = parser.parse_args(argv)
    latest, source = merged(a.dut)
    units = [(u, latest[u.uid]) for u, _ in full_units() if u.uid in latest]
    missing = [u.uid for u, _ in full_units() if u.uid not in latest]
    names = records_on(a.dut)
    print(f"DUT `{a.dut}` measured by {', '.join(f'`{n}`' for n in names)}; "
          f"{len(units)} of 99 `full` units have a verified result."
          + (f" Missing: {', '.join(f'`{m}`' for m in missing)}." if missing else ""))
    print()
    return report(units, missing, source)


def report(units, missing, source) -> int:
    print("## Counts against the proposed targets\n")
    print("| Proposed target | Within | Outside | Unscored | No verified run |")
    print("|---|---:|---:|---:|---:|")
    for label, check in record.checks():
        scores = [check(v, u.vdd) for u, v in units]
        print(f"| {label} | {scores.count(True)} | {scores.count(False)} | "
              f"{scores.count(None)} | {99 - len(scores)} |")

    currents = [(v["m_idd"], u) for u, v in units if "m_idd" in v]
    above_screen = [u.uid for current, u in currents if current > CURRENT_SCREEN_A]
    print("\n## Released reset-path current\n")
    print(f"Measured `m_idd` at {len(currents)} of 99 units. "
          f"Readings above the 10 µA reset-path screen numbered {len(above_screen)}.")
    if currents:
        lowest = min(current for current, _ in currents)
        highest, worst = max(currents, key=lambda point: point[0])
        print(f"Range {lowest * 1e6:.3f} to {highest * 1e6:.3f} µA. "
              f"The maximum occurs at `{worst.uid}`.")
    if above_screen:
        print("Units above the screen are " + ", ".join(f"`{uid}`" for uid in above_screen) + ".")

    def by(unit_list, pick):
        out = {}
        for u, v in unit_list:
            out.setdefault((u.corner, u.temp), {})[u.vdd] = pick(u, v)
        return out

    # 4a: the pin margin above half-rail; a bold miss.
    rows4a = by(units, lambda u, v: v.get("m_4a_margin"))
    print()
    for line in grid({k: {s: f"**{x * 1e3:.0f}**" if x is not None and x < 0 else fmt(x, 1e3, 0, " mV")
                          for s, x in vs.items()} for k, vs in rows4a.items()},
                     "## 4a: minimum loaded pin margin above half-rail through the 1 µs dip and recovery",
                     "Corner (1.08 / 1.20 / 1.32 V)"):
        print(line)
    for tag, name in (("4b60", "0.60 V"), ("4bod", "trip − 50 mV")):
        rows = by(units, lambda u, v, tag=tag: fmt(
            None if record.entry_time(v, u.vdd, tag) is None or v.get(f"m_{tag}_t") is None
            else v[f"m_{tag}_t"] - record.entry_time(v, u.vdd, tag), 1e6))
        print()
        verdicts = {(u.corner, u.temp, u.vdd): record.fault_score(v, u.vdd, tag) for u, v in units}
        for line in grid({k: {s: f"**{x}**" if verdicts[(*k, s)] is False else
                              (f"{x} (unscored)" if verdicts[(*k, s)] is None else x)
                              for s, x in vs.items()} for k, vs in rows.items()},
                         f"## 4b: {name} fault, assertion from overdrive entry (µs); bold misses the 3 µs deadline",
                         "Corner (1.08 / 1.20 / 1.32 V)"):
            print(line)
    rows4c = by(units, lambda u, v: fmt(
        None if record.entry_time(v, u.vdd, "4c") is None or v.get("m_4c_t") is None
        else v["m_4c_t"] - record.entry_time(v, u.vdd, "4c"), 1e6))
    step = {(u.corner, u.temp, u.vdd): record.step_score(v) for u, v in units}
    print()
    for line in grid({k: {s: f"**{x}**" if step[(*k, s)] is True else x
                          for s, x in vs.items()} for k, vs in rows4c.items()},
                     "## 4c: released-to-0.4 V step, `RST_N` at 0.20 V from overdrive entry (µs); bold within 3 µs and held",
                     "Corner (1.08 / 1.20 / 1.32 V)"):
        print(line)
    print()
    for i, name in ((1, "100 µs ramp"), (2, "10 µs ramp")):
        rows = by(units, lambda u, v, i=i: fmt(v.get(f"m_cold{i}_max"), 1e3, 2, " mV"))
        for line in grid(rows, f"## 4c: cold start on the {name}, highest loaded pin in the 0.4 V pause",
                         "Corner (1.08 / 1.20 / 1.32 V)"):
            print(line)
        print()
    for tag, name in FAST_RETURNS:
        rows = by(units, lambda u, v, tag=tag: fmt(after_edge(v, u.vdd, tag), 1e6))
        print()
        for line in grid(rows, f"## 4d: fast return {name}, leaving of 0.20 V after the recovery edge starts (µs)",
                         "Corner (1.08 / 1.20 / 1.32 V)"):
            print(line)
    print()

    # Headroom: the smallest signed margins and where they sit.
    def smallest(items):
        items = [(m, u.uid) for m, u in items if m is not None]
        return min(items) if items else (None, None)

    margins = {
        "4a pin margin above half-rail (V)": [(v.get("m_4a_margin"), u) for u, v in units],
        "4b at 0.60 V: 3 µs less assertion (µs)": [
            (None if record.entry_time(v, u.vdd, "4b60") is None or v.get("m_4b60_t") is None
             else 3.0 - (v["m_4b60_t"] - record.entry_time(v, u.vdd, "4b60")) * 1e6, u) for u, v in units],
        "4b at trip − 50 mV: 3 µs less assertion (µs)": [
            (None if record.entry_time(v, u.vdd, "4bod") is None or v.get("m_4bod_t") is None
             else 3.0 - (v["m_4bod_t"] - record.entry_time(v, u.vdd, "4bod")) * 1e6, u) for u, v in units],
        "4c step: 3 µs less assertion, signed (µs)": [
            (None if record.entry_time(v, u.vdd, "4c") is None or v.get("m_4c_t") is None
             else 3.0 - (v["m_4c_t"] - record.entry_time(v, u.vdd, "4c")) * 1e6, u) for u, v in units],
        "4c step: 0.20 V less the highest pin after the deadline, signed (mV)": [
            (None if v.get("m_4c_max") is None else (run.VALID_LOW_V - v["m_4c_max"]) * 1e3, u) for u, v in units],
        "cold 100 µs ramp: 0.20 V less the highest pin (mV)": [(None if v.get("m_cold1_max") is None else (run.VALID_LOW_V - v["m_cold1_max"]) * 1e3, u) for u, v in units],
        "cold 10 µs ramp: 0.20 V less the highest pin (mV)": [(None if v.get("m_cold2_max") is None else (run.VALID_LOW_V - v["m_cold2_max"]) * 1e3, u) for u, v in units],
    }
    for key, label in (("vrise", "12 V/s"), ("vrise_cold1", "100 µs paused"),
                       ("vrise_cold2", "10 µs paused")):
        margins[f"Row 2, {label} rising bracket inside 0.92–1.06 V (mV)"] = [
            (1e3 * min(v[f"{key}_lo"] - record.RISE_MIN, record.RISE_MAX - v[f"{key}_hi"]), u)
            for u, v in units if f"{key}_lo" in v and f"{key}_hi" in v]
    margins["Row 3, paired hysteresis interval inside 50–150 mV (mV)"] = [
        (1e3 * min(interval[0] - record.HYS_MIN, record.HYS_MAX - interval[1]), u)
        for u, v in units if (interval := record.hysteresis_interval(v)) is not None]
    margins["No pull-up, pin above half-rail at both release deadlines (mV)"] = [
        (1e3 * (min(v["m_npu"], v["m_npu_recovered"]) - u.vdd / 2), u)
        for u, v in units if "m_npu" in v and "m_npu_recovered" in v]
    margins["Reset-path current headroom below 10 µA (µA)"] = [
        ((CURRENT_SCREEN_A - current) * 1e6, u) for current, u in currents]

    for tag, name in (*FAST_RETURNS, ("rel4", "from 0.40 V at 12 V/s")):
        leaving_margins, high_margins = [], []
        for u, v in units:
            bounds = record.release_bounds(v, u.vdd, tag)
            if bounds is None:
                continue
            leaving, high, _ = bounds
            if leaving is not None:
                leaving_margins.append(((leaving[0] - run.T_REL_MIN_S) * 1e6, u))
            if high is not None:
                high_margins.append(((run.T_REL_MAX_S - high[1]) * 1e6, u))
        margins[f"4d return {name}, earliest leaving above the 1 µs floor (µs)"] = leaving_margins
        margins[f"4d return {name}, latest half-rail inside the 1 ms deadline (µs)"] = high_margins
    print("## Smallest signed margins (corner results; no mismatch sampled)\n")
    print("| Quantity | Smallest margin | Unit | Record |")
    print("|---|---:|---|---|")
    for name, items in margins.items():
        m, uid = smallest(items)
        unit = f"`{uid}`" if uid is not None else "—"
        origin = f"`{source[uid]}`" if uid in source else "—"
        print(f"| {name} | {fmt(m, digits=3)} | {unit} | {origin} |")
    print()
    print("## Every miss, unscored result and missing run\n")
    for label, check in record.checks():
        for score, word in ((False, "outside"), (None, "unscored")):
            hits = [u.uid for u, v in units if check(v, u.vdd) is score]
            if hits:
                print(f"- {label}, {word} ({len(hits)}): {', '.join(f'`{h}`' for h in hits)}")
    if missing:
        print(f"- No verified run ({len(missing)}): {', '.join(f'`{m}`' for m in missing)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
