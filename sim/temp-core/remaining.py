"""Record for the units issue #85 still needed (``run.remaining_units``).

    python3 sim/temp-core/run.py remaining OUT [N]     # batch, solver attempt N
    python3 sim/temp-core/remaining.py OUT RECORD_ID   # append records/ID*

Selection of results is record.py's: a schematic-model result (S) replaces a
diagnostic one (D, `selft=0` on the reference junctions). Hashing differs in one
case, ``verify``: the batch runner reports no stdout hash for a deck unit, so
such an output is accepted on its deck hash alone and marked as such. A stdout
hash that is reported and differs is still rejected.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
sys.path.insert(0, str(HERE))
import breakdown  # noqa: E402
import record  # noqa: E402
import run  # noqa: E402

TRIM_V = 1.2
BOUND_K = 3.0             # proposed row 5
FIRST_SUPPLY_K = 1.65     # first cut's supply-induced error, tt, 125 C
NAMES = {"full": "resized buffer", "sc": "second cut as merged", "fc": "first cut"}


class Data:
    def __init__(self, out: Path, values: dict, streams: dict):
        self.out, self.values, self.streams = out, values, streams
        self.by = {(u.variant, u.wave, u.corner, u.temp, u.vdd): (u, v)
                   for u, v in values.items()}
        self.why: dict[str, str] = {}      # reason -> short label (note number)

    def get(self, variant, temp, vdd, corner="tt", wave="fast10us"):
        return self.by[variant, wave, corner, temp, vdd]

    def missing(self, u, v) -> str:
        """`n/a` with a numbered note holding the solver or submission message."""
        msg = record.disposition(self.out, u, v, self.streams)
        label = self.why.setdefault(msg, str(len(self.why) + 1))
        return f"n/a ({label})"

    def error(self, variant, temp, vdd, corner="tt", wave="fast10us"):
        """(E in K or None, the rows used): trimmed at 27 C / 1.20 V of the
        same netlist, corner and wave."""
        _, v = self.get(variant, temp, vdd, corner, wave)
        _, trim = self.get(variant, 27, TRIM_V, corner, wave)
        return record.error_k(v.get("ptat"), trim.get("ptat"), temp), (v, trim)

    def cell(self, variant, temp, vdd, corner="tt", wave="fast10us") -> str:
        e, rows = self.error(variant, temp, vdd, corner, wave)
        if e is not None:
            return f"{e:+.2f} {'D' if any(r.get('diagnostic') for r in rows) else 'S'}"
        u, v = self.get(variant, temp, vdd, corner, wave)
        if v.get("ptat") is None:
            return self.missing(u, v)
        return "trim " + self.missing(*self.get(variant, 27, TRIM_V, corner, wave))

    def num(self, variant, temp, vdd, fn, corner="tt", wave="fast10us", digits=2) -> str:
        u, v = self.get(variant, temp, vdd, corner, wave)
        x = fn(v) if v.get("ptat") is not None else None
        if x is None:
            return self.missing(u, v) if v.get("ptat") is None else "n/a (not measured)"
        return f"{x:.{digits}f} {record.model(v)}"


def verify(deck: str, data: bytes, rows: list[dict]) -> tuple[dict, str | None]:
    evidence, reason = record.verify_output(deck, data, rows)
    mine = [e for e in rows if e.get("deck_sha256") == evidence["deck_sha256"]]
    if reason and mine and not any(e.get("stdout_sha256") for e in mine):
        return {**evidence, "stdout_hash_reported": False}, None
    return evidence, reason


def buffer_error_mv(v: dict):
    return None if v.get("pt") is None else (v["ptat"] - v["pt"]) * 1e3


def buffer_table(d: Data) -> list[str]:
    out = ["", "## PTAT buffer error and error after trim (`tt`, 125 C)", "",
           "Buffer error is the window mean of `ptat` minus that of `pt`.", "",
           "| netlist | VDD | pin - pt (mV) | E after trim (K) | within +/-3 K (proposed) | PTAT ripple p-p (mV) |",
           "|---|---|---|---|---|---|"]
    for variant in ("sc", "full"):
        for vdd in (1.08, 1.2):
            e, _ = d.error(variant, 125, vdd)
            inside = "n/a" if e is None else ("yes" if abs(e) <= BOUND_K else "**no**")
            out.append(f"| {NAMES[variant]} | {vdd:.2f} | {d.num(variant, 125, vdd, buffer_error_mv)} "
                       f"| {d.cell(variant, 125, vdd)} | {inside} "
                       f"| {d.num(variant, 125, vdd, lambda v: v['ptat_pp'] * 1e3)} |")
    out.append("")
    for variant in ("sc", "full"):
        e1, e2 = d.error(variant, 125, 1.08)[0], d.error(variant, 125, 1.2)[0]
        if None in (e1, e2):
            out.append(f"- {NAMES[variant]}: supply-induced error n/a.")
        else:
            s = e1 - e2
            rel = "smaller" if abs(s) < FIRST_SUPPLY_K else "**not smaller**"
            out.append(f"- {NAMES[variant]}: supply-induced error E(1.08) - E(1.20) = {s:+.2f} K, "
                       f"{rel} than the first cut's {FIRST_SUPPLY_K} K in magnitude.")
    out += ["", "Buffer error (mV) at the other temperatures, `tt`:", "",
            "| netlist | T (C) | 1.08 V | 1.20 V | 1.32 V |", "|---|---|---|---|---|"]
    for variant in ("sc", "full"):
        for t in run.TEMPS:
            out.append(f"| {NAMES[variant]} | {t} | " + " | ".join(
                d.num(variant, t, v, buffer_error_mv) for v in run.SUPPLIES) + " |")
    return out


def error_table(d: Data) -> list[str]:
    out = ["", "## The 27 points: error after trim (K)", "",
           "S is a schematic-model result, D a diagnostic one. Each netlist and corner "
           "has one ideal gain trim at its own 27 C / 1.20 V point. The first-cut decks "
           "hold no reference, so they are all schematic-model.", "",
           "| corner | T (C) | VDD | first cut | second cut as merged | resized buffer |",
           "|---|---|---|---|---|---|"]
    for c in ("tt", "ss", "ff"):
        for t in run.TEMPS:
            for v in run.SUPPLIES:
                out.append(f"| {c} | {t} | {v:.2f} | " + " | ".join(
                    d.cell(x, t, v, c) for x in ("fc", "sc", "full")) + " |")
    for x in ("fc", "sc", "full"):
        got = [e for c in ("tt", "ss", "ff") for t in run.TEMPS for v in run.SUPPLIES
               if (e := d.error(x, t, v, c)[0]) is not None]
        if x == "fc":
            out.append("")
        if got:
            out.append(f"- {NAMES[x]}: {len(got)} of 27 points, {min(got):+.2f} to {max(got):+.2f} K, "
                       f"{sum(abs(e) > BOUND_K for e in got)} outside +/-3 K.")
    return out


def current_table(d: Data) -> list[str]:
    out = ["", "## Supply current, reference + core + buffers (`tt`, 1.20 V)", "",
           "| T (C) | second cut as merged (uA) | resized buffer (uA) | earlier record (uA) | proposed row 6, whole macro (uA) |",
           "|---|---|---|---|---|"]
    for t, before in ((25, "n/a"), (27, "11.0"), (125, "12.0")):
        out.append(f"| {t} | " + " | ".join(
            d.num(x, t, 1.2, lambda v: v["idd"] * 1e6) for x in ("sc", "full"))
            + f" | {before} | {record.IQ_BUDGET_A * 1e6:g} |")
    idd = d.get("full", 25, 1.2)[1].get("idd")
    if idd is not None:
        others = sum(i for _, i in record.IQ_OTHER_A)
        verdict = ("**The subtotal alone exceeds the budget: a miss.**"
                   if idd > record.IQ_BUDGET_A else "The subtotal is within the budget.")
        out += ["", f"{verdict} With the reset path (6.35 uA) and the oscillator budget "
                f"(1.0 uA) the estimate at 25 C is {(idd + others) * 1e6:.2f} uA, not a measurement."]
    return out


def offset_table(d: Data) -> list[str]:
    out = ["", "## 5 mV offset control (`tt`, 1.20 V, resized buffer)", "",
           "Predicted value and tolerance are in `2026-12-29-buffer-resize-predictions.md`, "
           "committed before the runs. Induced = error with the offset (own 27 C trim) "
           "minus error without it, same clock state.", "",
           "| T (C) | predicted (K) | tolerance (K) | chop off: no offset E | chop off: offset E | chop off: induced (K) | within | chop on: remaining (K) |",
           "|---|---|---|---|---|---|---|---|"]
    for t in (-40, 125):
        def pair(a, wa, b, wb):
            (ea, ra), (eb, rb) = d.error(a, t, 1.2, wave=wa), d.error(b, t, 1.2, wave=wb)
            if None in (ea, eb):
                return None, "n/a"
            mark = "D" if any(r.get("diagnostic") for r in ra + rb) else "S"
            return eb - ea, f"{eb - ea:+.2f} {mark}"
        want = run.hand_error(run.VOS5_V, t)
        got, text = pair("off", "ctrl", "off_vos5", "ctrl")
        _, on = pair("full", "fast10us", "on_vos5", "ctrl")
        ok = "n/a" if got is None else ("yes" if abs(got - want) <= run.AGREE5_K else "**no**")
        out.append(f"| {t} | {want:+.2f} | +/-{run.AGREE5_K} | {d.cell('off', t, 1.2, wave='ctrl')} "
                   f"| {d.cell('off_vos5', t, 1.2, wave='ctrl')} | {text} | {ok} | {on} |")
    return out


def start_table(d: Data) -> list[str]:
    out = ["", "## Start-up at -40 C / 1.08 V (`tt`, reference in the deck, resized buffer)", "",
           f"Active: |I_E(Q1)| >= {run.ACTIVE_A * 1e6:g} uA and |V(a) - V(b)| <= "
           f"{record.LOOP_CLOSED_V * 1e3:g} mV in the final window.", "",
           "| waveform | result | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | solver attempt |",
           "|---|---|---|---|---|---|"]
    for wave in ("fast10us", "slow100ms", "brownout"):
        u, v = d.get("full", -40, 1.08, wave=wave)
        if v.get("ptat") is None:
            out.append(f"| {wave} | **did not finish** {d.missing(u, v)} | - | - | - | - |")
            continue
        out.append(f"| {wave} | {'active' if record.active(v) else '**inactive**'} | {record.model(v)} "
                   f"| {v['iq1'] * 1e6:.3f} | {v['ab'] * 1e3:+.2f} | {v['attempt']} |")
        if wave == "brownout":
            out += ["", f"Brown-out: I_E(Q1) before the dip {record.fmt(v.get('iq1_before'), 1e6)} uA, "
                    f"at the 0.30 V bottom {record.fmt(v.get('iq1_dip'), 1e6)} uA.", ""]
    return out


def slow_table(out: Path, values: dict) -> list[str]:
    """The slow ramp on every solver setting that finished it: the selection
    above keeps one result per unit, and a lock-up has to be told apart from a
    time-step artefact. The second-cut unit is the control."""
    out_md = ["", "## Slow ramp at -40 C / 1.08 V on each solver setting that finished", "",
              "| netlist | solver attempt | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | pt (V) |",
              "|---|---|---|---|---|---|"]
    for u in values:
        if u.wave != "slow100ms":
            continue
        for attempt, directory in record.runs(out):
            data = record.find_stdout(directory, u)
            if not data or verify(run.deck(u, attempt), data, record.entries(directory, u))[1]:
                continue
            text = data.decode("utf-8", errors="surrogateescape")
            if record.completed(text, u):
                v = record.parse(text)
                out_md.append(f"| {NAMES[u.variant]} | {attempt} | "
                              f"{'D' if run.diagnostic_reference(u, attempt) else 'S'} "
                              f"| {v['iq1'] * 1e6:.3f} | {v['ab'] * 1e3:+.2f} | {v['pt']:.3f} |")
    return out_md


def gain_residuals(d: Data) -> list[str]:
    """The measured residuals behind the loop-gain condition."""
    cells = []
    for vdd in (1.08, 1.2):
        a = d.get("fc", 125, vdd)[1].get("ab")
        b = d.get("fc_gain", 125, vdd)[1].get("ab")
        if None not in (a, b):
            cells.append(f"{vdd:.2f} V: {a * 1e6:+.0f} uV unmodified, {b * 1e6:+.0f} uV boosted")
    return ["", "Residual V(a) - V(b), `fc` against `fc_gain`: " + "; ".join(cells) + "."] if cells else []


def run_here(out: Path) -> list[str]:
    """Units submitted to the local backend (`resume*` directories hold them)."""
    found = []
    for path in sorted(out.glob("**/resume*/*/report.json")):
        for e in json.loads(path.read_text()).get("units", []):
            attempt = next((p[5:] for p in path.relative_to(out).parts if p.startswith("retry")), "0")
            found.append(f"`{e['id']}` (attempt {attempt})")
    return found


def markdown(out: Path, values: dict, streams: dict, record_id: str) -> str:
    d = Data(out, values, streams)
    done = [v for v in values.values() if v.get("ptat") is not None]
    sha = {p: hashlib.sha256(p.read_bytes()).hexdigest()
           for p in (run.NETLIST, run.SECOND_NETLIST, breakdown.NETLIST, run.REF_NETLIST)}
    head = [f"# Record {record_id}: PTAT buffer resize and remaining evidence (issue #85)", "",
            f"**{len(done)} of {len(values)} units have results** "
            f"({sum(not v.get('diagnostic') for v in done)} S, "
            f"{sum(bool(v.get('diagnostic')) for v in done)} D). Units ran on the Spot batch "
            "fleet, except these, run on the dispatch worker one single unit at a time: "
            + (", ".join(run_here(out)) or "none") + ". "
            "No unit is graded against a ratified bound. Schematic level: no mismatch "
            "sampling, no junction mismatch model, no parasitics, ideal clocks, ideal gain trim.", "",
            "This adds to `2026-12-28-second-cut-model-evidence`. For the current core it "
            "supersedes that record's numbers. The real-clock comparisons of issue #90 "
            "(`2026-12-29-tt-real-clock*`) used netlist `7f1d04b8` and apply to it only.", "",
            "| netlist | role | sha256 |", "|---|---|---|",
            f"| `design/ptat_ctat_core.spice` | resized buffer | `{sha[run.NETLIST]}` |",
            f"| `second-cut/ptat_ctat_core-7f1d04b.spice` | second cut as merged | `{sha[run.SECOND_NETLIST]}` |",
            f"| `first-cut/ptat_ctat_core-a72ccdf.spice` | first cut, simulated without the reference | `{sha[breakdown.NETLIST]}` |",
            f"| `design/por_vref.spice` | bias | `{sha[run.REF_NETLIST]}` |", "",
            "Solver attempt N is `run.SOLVERS[N]`; attempt 1 sets `selft=0` on the three "
            "reference junctions (D). An output whose stdout hash the batch runner did not "
            "report (klayout-tools#11902) was accepted on its deck hash; `selected.json.gz` "
            "marks it `stdout_hash_reported: false` and gives the hash taken at collection, "
            "which is not evidence from the runner. Change to the buffer: `BMP1/2` 5u to 2.5u, `BMN1/2` "
            "16u to 4u, `BMPO` 10u to 20u; ports unchanged."]
    g = record.Grid(values)
    body = (buffer_table(d) + record.breakdown_table(g, record.first_cut_tt()) + gain_residuals(d)
            + ["", "Shares come from separate single interventions and need not add. "
               "`fc_hr` puts the drain of the `pt` cascode 0.24 V below `pt` and changes "
               "nothing else. Breakdown unit results:", "",
               "| unit | result |", "|---|---|"]
            + [f"| `{u.uid}` | " + (f"finished, {record.model(v)}, attempt {v['attempt']}"
                                     if v.get("ptat") is not None else d.missing(u, v)) + " |"
               for u, v in values.items()
               if breakdown.is_first_cut(u.variant) and u.corner == "tt" and u.temp == 125]
            + error_table(d) + current_table(d) + offset_table(d) + start_table(d)
            + slow_table(out, values))
    notes = ["", "## Notes on missing values", ""]
    notes += [f"{label}. {msg}" for msg, label in d.why.items()] or ["None."]
    tail = [ln.replace("only if its recorded deck and stdout hashes match.",
                       "as described under the netlist table.")
            for ln in record.unfinished(out, values, streams)]
    tail += ["", "The grid was submitted at solver attempts 0 and 1. A resubmission of the "
             "unfinished units at attempts 2 and 4 was refused `batch_no_capacity`; only "
             "the single units named at the top were then run. Earlier submissions of this campaign that the fleet "
             "refused or did not launch are archived as "
             f"`{record_id}/submissions-*.report.json.gz`."]
    return "\n".join(head + body + notes + tail + [
        "", f"Raw ngspice output is in `{record_id}/stdout.json.gz`; the decks behind "
        f"accepted results are in `{record_id}/selected.json.gz`.", ""])


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    out = Path(argv[0]).resolve()
    values, streams = record.collect(out, run.remaining_units(), verify)
    record.append(out, argv[1], markdown(out, values, streams, argv[1]), values, streams)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
