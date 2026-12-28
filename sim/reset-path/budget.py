#!/usr/bin/env python3
"""Timing budget of the reset filter at every point of the grid (issue #83).

    python3 sim/reset-path/budget.py [--record ID ...]

For each `full` unit, the latest verified measurements in the records are read
against the first-cut filter: how long the comparator and the loaded output
take without the deglitch capacitor (the `nocap` control at the same corner and
temperature), how much time the 3 µs deadline leaves for the filter, and how
long the filter must take to reject the 1 µs dip, from the filter node's
minimum in that dip. The two response levels of that filter model are fixed
across supply, temperature and MOS corner, so the time constants and windows
are model estimates, not bounds. A window is empty when the rejection delay reaches the
latest allowable assertion delay; a point whose inputs are missing is listed
as insufficient. Standard library only.
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import differences  # noqa: E402
import record  # noqa: E402
import run  # noqa: E402

#: First-cut records in commit order; the latest that measured a unit is its source.
FIRST_CUT_RECORDS = (
    "2026-12-26-partial-nocap-on-fleet", "2026-12-26-corrected-tt", "2026-12-26-latch-and-startup-tt",
    "2026-12-26-bracket-scored-tt", "2026-12-26-resolved-holds-tt", "2026-12-26-bounded-return-tt",
    "2026-12-26-shared-crossing-tt", "2026-12-26-first-fleet-slices",
    "2026-12-26-retry-ladder-rerun-and-res-wcs", "2026-12-26-fine-return-tt",
    "2026-12-26-remaining-corners-and-nohys", "2026-12-26-fine-return-bcs-wcs",
    "2026-12-26-fine-return-ff-fs-tt", "2026-12-26-return-hbt-bcs-wcs",
    "2026-12-27-return-sf-res-bcs-wcs", "2026-12-27-return-tt-ss-ff", "2026-12-27-return-hbt-wcs",
    "2026-12-27-return-fs-res-bcs", "2026-12-27-return-ss-res-wcs-bcs-wcs", "2026-12-27-return-nocap",
)
FIRST_CUT_DUT_SHA = "42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a"
#: First-cut filter: the discharge and charge time constants at typical R and C.
RF_OHM, RPD_OHM, CF_F = 330e3, 3.3e6, 58 * 58 * 1.5e-15
TAU_DOWN_S = (RF_OHM * RPD_OHM / (RF_OHM + RPD_OHM)) * CF_F
TAU_UP_S = RF_OHM * CF_F
RELEASED = RPD_OHM / (RF_OHM + RPD_OHM)      # filter node, fraction of VDD
#: Filter-node levels at which the first cut's output responds, from the records and a
#: TT probe: at the recovered 1.20 V rail the pin asserts below 0.545 V (`full_ss_27_120`
#: asserted at a 0.5447 V minimum, `full_tt_27_120` held at 0.5450 V); at a 0.60 V rail the
#: loaded pin reaches 0.20 V once the node has fallen to about 0.24 V.
RESPOND_RECOVERED_V, RESPOND_FAULT_V = 0.545, 0.24
#: cornerRES.lib and cornerCAP.lib skews: rppd 234 / 260 / 286 Ω/□, MIM ×0.9 / 1.1.
RC_SKEW = {"res_bcs": 0.9 * 0.9, "bcs": 0.9 * 0.9, "res_wcs": 1.1 * 1.1, "wcs": 1.1 * 1.1}


def latest(records: tuple[str, ...]) -> dict[str, tuple[str, dict]]:
    """Unit -> (record, measurements) from the last record with a verified run of it.

    A failed or timed-out attempt's partial output never displaces an earlier result."""
    out: dict[str, tuple[str, dict]] = {}
    for record_id in records:
        if (record.HERE / "records" / record_id / "stdout.json.gz").is_file():
            for uid, values in differences.load(record_id).items():
                if values:
                    out[uid] = (record_id, values)
    return out


def entry(trip: float | None, vc: float, tag: str, bottom: float) -> float | None:
    """Overdrive entry on the actual linear edge, as record.entry_time computes it."""
    if trip is None:
        return None
    overdrive = trip - run.OVERDRIVE_V
    if overdrive < bottom - 1e-11 or overdrive >= vc:
        return None
    fall = {"4b60": "fall2", "4c": "fall4"}[tag]
    a, b = run.dips_wave(vc).marks[fall]
    return a + (vc - max(bottom, overdrive)) / (vc - bottom) * (b - a)


def delay(values: dict, start: float | None, tag: str) -> float | None:
    event = values.get(f"m_{tag}_t")
    return None if start is None or event is None else event - start


def row(results: dict[str, tuple[str, dict]], u: run.Unit) -> dict | None:
    """The budget inputs of one `full` unit; None when nothing was measured."""
    source, v = results.get(u.uid, (None, {}))
    if not v:
        return None
    control = results.get(f"nocap_{u.corner}_{str(u.temp).replace('-', 'm')}_120", (None, {}))[1]
    trip = v.get("m_vfall")
    skew = RC_SKEW.get(u.corner, 1.0)
    tau_down = TAU_DOWN_S * skew
    minimum = v.get("m_4a_flt")
    # The rectangular comparator pulse that leaves the filter node at its measured minimum.
    reject = (-tau_down * math.log(minimum / (RELEASED * u.vdd))) if minimum and minimum > 0 else None
    without = {tag: delay(control, entry(trip, 1.2, tag, bottom), tag)
               for tag, bottom in (("4b60", run.IMMUNITY_V), ("4c", run.VALID_V))}
    # The control ran at 1.20 V; its entry is the same on the unit's own supply.
    measured = {tag: delay(v, record.entry_time(v, u.vdd, tag), tag) for tag in ("4b60", "4bod", "4c")}
    released = RELEASED * u.vdd
    # A single-pole filter with typical-RC time constant `tau` rejects this dip when
    # tau * skew * ln(released / V_L) exceeds the pulse, and asserts in time when
    # tau * skew * ln(released / V_A) stays within the latest allowable delay.
    need = reject / (skew * math.log(released / RESPOND_RECOVERED_V)) if reject else None
    latest60 = run.DEADLINE_S - without["4b60"] if without["4b60"] is not None else None
    allow = latest60 / (skew * math.log(released / RESPOND_FAULT_V)) if latest60 is not None else None
    return {
        "unit": u, "source": source, "values": v, "tau_down": tau_down, "reject": reject,
        "without": without, "measured": measured, "need": need, "allow": allow,
        "latest": {tag: (run.DEADLINE_S - without[tag]) if without[tag] is not None else None
                   for tag in without},
    }


def verdict(values: dict, vc: float) -> dict:
    label = {True: "within", False: "outside", None: "unscored"}
    return {"4a": label[record.immunity_score(values)], "4b60": label[record.fault_score(values, vc, "4b60")],
            "4bod": label[record.fault_score(values, vc, "4bod")], "4c": label[record.step_score(values)]}


def window(budget: dict) -> str:
    """A single-pole filter's window at this point: its typical-RC time constant must
    lie between `need` and `allow`."""
    need, allow = budget["need"], budget["allow"]
    if need is None or allow is None:
        return "insufficient"
    return "empty" if need >= allow else "open"


def cells(budget: dict) -> list[str]:
    us = lambda x: "n/a" if x is None else f"{x * 1e6:.2f}"  # noqa: E731
    v, vc = budget["values"], budget["unit"].vdd
    scores = verdict(v, vc)
    return [f"`{budget['unit'].uid}`", f"{RC_SKEW.get(budget['unit'].corner, 1.0):.2f}", f"{budget['tau_down'] * 1e6:.2f}",
            us(budget["reject"]), us(budget["without"]["4b60"]), us(budget["latest"]["4b60"]),
            us(budget["latest"]["4b60"] - budget["reject"] if budget["reject"] is not None and budget["latest"]["4b60"] is not None else None),
            us(budget["need"]), us(budget["allow"]),
            record.fmt(v.get("m_4a_flt"), digits=3), record.fmt(v.get("m_4a_margin"), digits=3), scores["4a"],
            us(budget["measured"]["4b60"]), scores["4b60"], us(budget["measured"]["4bod"]), scores["4bod"],
            us(budget["without"]["4c"]), us(budget["latest"]["4c"]), us(budget["measured"]["4c"]), scores["4c"],
            window(budget)]


HEAD = ("| Unit | R·C skew | τ↓ (µs) | Comparator pulse to outlast (µs) | 0.60 V: comparator and loaded output "
        "without CF (µs) | 0.60 V: latest allowable filter delay (µs) | 0.60 V: window (µs) | τ typical to reject "
        "at least (µs) | τ typical to assert at most (µs) | Filter node minimum in the dip (V) | Min pin − VDD/2 (V) | 4a | "
        "0.60 V fault: assertion from overdrive entry (µs) | 4b | trip − 50 mV fault: assertion (µs) | 4b | "
        "0.4 V: comparator and loaded output without CF (µs) | 0.4 V: latest allowable filter delay (µs) | "
        "0.4 V step: assertion (µs) | 4c | Window |")
SEP = "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---|---:|---:|---:|---|---|"


def markdown(results: dict[str, tuple[str, dict]]) -> list[str]:
    units = [u for u in run.units() if u.variant == "full"]
    budgets = [(u, row(results, u)) for u in units]
    out = [HEAD, SEP]
    for u, budget in budgets:
        out.append("| " + " | ".join(cells(budget)) + " |" if budget else f"| `{u.uid}` | " + " | ".join(["n/a"] * 18) + " | no verified run |")
    empty = [u.uid for u, b in budgets if b and window(b) == "empty"]
    insufficient = [u.uid for u, b in budgets if b and window(b) == "insufficient"]
    need = max((b["need"] for _, b in budgets if b and b["need"]), default=None)
    allow = min((b["allow"] for _, b in budgets if b and b["allow"]), default=None)
    common = "insufficient" if need is None or allow is None else ("empty" if need >= allow else "open")
    return out, empty, insufficient, need, allow, common


def span(values: list) -> str:
    """`a to b` in µs over the values that exist."""
    kept = [v * 1e6 for v in values if v is not None]
    return f"{min(kept):.2f} to {max(kept):.2f}" if kept else "n/a"


def summary(budgets: list[dict]) -> list[str]:
    """The budget per corner and the single-pole conclusion over the grid."""
    by: dict[str, list[dict]] = {}
    for b in budgets:
        by.setdefault(b["unit"].corner, []).append(b)
    out = ["| Corner | Points | Comparator pulse to outlast (µs) | Comparator and loaded output at 0.60 V without "
           "CF (µs) | Latest allowable filter delay at 0.60 V (µs) | Narrowest window (µs) | Typical-RC τ to reject, "
           "at least (µs) | Typical-RC τ to assert, at most (µs) | Comparator and loaded output at 0.4 V without "
           "CF (µs) | Latest allowable filter delay at 0.4 V (µs) |",
           "|---|---:|---|---|---|---:|---:|---:|---|---|"]
    for corner in run.corners():
        bs = by[corner]
        windows = [b["latest"]["4b60"] - b["reject"] for b in bs
                   if b["reject"] is not None and b["latest"]["4b60"] is not None]
        out.append(f"| `{corner}` | {len(bs)} | {span([b['reject'] for b in bs])} | "
                   f"{span([b['without']['4b60'] for b in bs])} | {span([b['latest']['4b60'] for b in bs])} | "
                   f"{min(windows) * 1e6 if windows else float('nan'):.2f} | "
                   f"{max(b['need'] for b in bs if b['need'] is not None) * 1e6:.2f} | "
                   f"{min(b['allow'] for b in bs if b['allow'] is not None) * 1e6:.2f} | "
                   f"{span([b['without']['4c'] for b in bs])} | {span([b['latest']['4c'] for b in bs])} |")
    return out


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--record", action="append", default=[],
                        help="additional first-cut records to read, in commit order")
    parser.add_argument("--corner-summary", action="store_true", help="print the per-corner table instead")
    args = parser.parse_args(argv)
    for record_id in args.record:
        if record.dut_sha(HERE / "records" / f"{record_id}.md") != FIRST_CUT_DUT_SHA:
            parser.error(f"{record_id} does not pin the first-cut DUT")
    results = latest(FIRST_CUT_RECORDS + tuple(args.record))
    budgets = [row(results, u) for u in run.units() if u.variant == "full"]
    if args.corner_summary:
        print("\n".join(summary([b for b in budgets if b])))
        return 0
    out, empty, insufficient, need, allow, common = markdown(results)
    print("\n".join(out))
    print(f"\nEmpty windows: {len(empty)} ({', '.join(empty)}). Insufficient: {len(insufficient)} ({', '.join(insufficient)}). "
          f"Model estimate: a single-pole filter typical-RC time constant must be at least {need * 1e6 if need else float('nan'):.3f} µs "
          f"and at most {allow * 1e6 if allow else float('nan'):.3f} µs: {common}.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
