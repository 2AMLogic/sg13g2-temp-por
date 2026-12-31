#!/usr/bin/env python3
"""The temperature core on the real clock generator against ideal clocks
(issue #90), at tt, 27 C, 1.20 V, 10 us ramp from a discharged rail.

    python3 sim/temp-core/realclock.py submit OUT      # one klt sim job
    python3 sim/temp-core/realclock.py local OUT       # same decks, two local workers
    python3 sim/temp-core/realclock.py check OUT       # campaign or archived record directory
    python3 sim/temp-core/realclock.py record OUT ID   # append records/ID*

Written down before the run:

- Both sides use the same circuit (core, reference, analog load), solver
  options and maximum step (those of sim/clock-gen/run.py), so a difference is
  due to the clocks. `real` drives the core from design/clock_gen.spice (no
  dummy gate load). `matched` uses ideal clocks at the generator's chop period
  from record 2026-12-28-tt-three-waveforms (`fast10us_max`, 190.60 kHz);
  `nominal` uses the 5 us period of the earlier core records.
- PTAT and CTAT are time averages over the last SEQS whole cancellation
  sequences, a sequence starting where p1 rises, each run's own edges.
  Verify each chop pulse advances the phase rotation, through both averaging
  windows and the final partial sequence.
- Tolerance: |real - matched| <= 1 mV on PTAT and on CTAT. `nominal` is
  reported, not graded.
- Each case also runs with `selft=0` on the reference's npn13G2 junctions
  (sim/temp-core/run.py SOLVERS); those runs are used only for a comparison
  without a valid default-model pair.
"""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from bisect import bisect_left, bisect_right
from itertools import pairwise
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


core = _load("temp_core_run_realclock", HERE / "run.py")
clock = _load("clock_gen_run_realclock", ROOT / "sim" / "clock-gen" / "run.py")

CHOP_MATCHED_S = 1 / 190.60e3
CASES = {"real": None, "matched": CHOP_MATCHED_S, "nominal": core.CHOP_S}
MODELS = ("", "_selft0")
RAMP_S = 10e-6
STOP_S = RAMP_S + 1.0e-3
TMAX_S = 20e-9
SEQS = 8
TOL_V = 1e-3
TIMEOUT_S = 3300
SAVED = ("v(ptat)", "v(ctat)", "v(chop)", "v(p1)", "v(p2)", "v(p3)", "v(vdd)", "i(vdd)")


NETLISTS = {"ptat_ctat_core": core.NETLIST, "por_vref": core.REF_NETLIST, "clock_gen": clock.NETLIST}


def netlist_sources() -> dict[str, str]:
    return {name: path.read_bytes().decode() for name, path in NETLISTS.items()}


def deck(uid: str, sources: dict[str, str] | None = None) -> str:
    if sources is None:
        sources = netlist_sources()
    case, _, model = uid.partition("_")
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = clock.resolve_corners(["tt"])[0]
    sections = dict(zip(clock.FAMILIES, corner.sections))
    ref = core.plain(sources["por_vref"])
    if model:
        ref = [ln + " selft=0" if ln.split()[:1] in (["XQ1"], ["XQ2"], ["XQ3"]) else ln for ln in ref]
    lines = [f"* realclock {uid}",
             *[f".lib $PDK_ROOT/ihp-sg13g2/{lib} {sections[fam]}" for fam, lib in core.FAMILY_LIBS.items()],
             ".temp 27", f".options {clock.SOLVER}",
             f"Vdd vdd 0 PWL(0 0 {RAMP_S:g} 1.2)",
             "Clp ptat 0 10p", "Rlp ptat 0 10meg", "Clc ctat 0 10p", "Rlc ctat 0 10meg",
             "Xref vdd 0 vref nbias por_vref", *ref,
             "Xdut vdd 0 ptat ctat chop p1 p2 p3 nbias ptat_ctat_core",
             *core.plain(sources["ptat_ctat_core"])]
    if CASES[case] is None:
        lines += ["Xclk vdd 0 chop p1 p2 p3 clock_gen", *clock.dut_netlist(sources["clock_gen"])]
    else:
        lines += core.clock_sources(True, 0.0, CASES[case])
    lines += [".control", "set num_threads=1", "set filetype=binary",
              *[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in clock.OSDI],
              "save " + " ".join(SAVED),
              f"tran {TMAX_S:g} {STOP_S:.9g} 0 {TMAX_S:g} uic",
              f"write {uid}.raw " + " ".join(SAVED), "quit", ".endc", ".end", ""]
    return "\n".join(lines)


UIDS = tuple(case + model for model in MODELS for case in CASES)


def submit(out: Path, *, local: bool = False) -> int:
    # Reserve a fresh campaign so a prior report cannot be reused by submit.
    (out / "decks").mkdir(parents=True)
    sources = netlist_sources()
    hashes = {name: hashlib.sha256(source.encode()).hexdigest() for name, source in sources.items()}
    entries, submitted = [], {}
    for uid in UIDS:
        path = out / "decks" / f"{uid}.spice"
        contents = deck(uid, sources).encode()
        path.write_bytes(contents)
        names = NETLISTS if uid.partition("_")[0] == "real" else ("ptat_ctat_core", "por_vref")
        submitted[uid] = {"deck_sha256": hashlib.sha256(contents).hexdigest(),
                          "netlists": {name: hashes[name] for name in names}}
        entries.append({"id": uid, "deck": f"decks/{uid}.spice", "outputs": [f"{uid}.raw"],
                        "timeout_s": TIMEOUT_S})
    clock.write_json(out / "sources.json", submitted)
    backend = "local-parallel" if local else "batch"
    clock.write_json(out / "request.json", {"backend": backend, "models": {"pdk": "ihp-sg13g2"},
                                            "decks": entries, "options": {"max_workers": 2 if local else 8}})
    extra = [] if local else ["--wait-for-capacity", "600"]
    with (out / "stdout.json").open("w") as so, (out / "stderr.log").open("w") as se:
        return subprocess.call(["klt", "sim", str(out / "request.json"), "--backend", backend,
                                *extra, "-o", str(out / "artifacts"),
                                "--report-out", str(out / "report.json"), "--format", "json"],
                               stdout=so, stderr=se)


def mean(t, y, lo: float, hi: float) -> float:
    """Time average of the piecewise-linear signal over [lo, hi]."""
    def at(x):
        k = max(1, min(bisect_left(t, x), len(t) - 1))
        return y[k - 1] + (y[k] - y[k - 1]) * (x - t[k - 1]) / (t[k] - t[k - 1])
    i, j = bisect_left(t, lo), bisect_left(t, hi)
    xs = [lo, *t[i:j], hi]
    ys = [at(lo), *y[i:j], at(hi)]
    return sum((ys[k] + ys[k - 1]) * (xs[k] - xs[k - 1]) for k in range(1, len(xs))) / 2 / (hi - lo)


def sequence_edges(t, y) -> tuple[list[float], list[float], int]:
    """Return matching p1 and chop rises and the number of chop rises checked."""
    chop, falls = clock.crossings(t, y["v(chop)"], clock.V_MID)
    phase_edges = {name: clock.crossings(t, y[f"v({name})"], clock.V_MID)
                   for name in clock.PHASES}
    starts = phase_edges["p1"][0][-(2 * SEQS + 1):]
    if len(starts) < 2 * SEQS + 1:
        raise ValueError(f"only {len(starts)} p1 rising edges")

    first = bisect_left(chop, starts[0] - clock.HANDOVER_S)
    if first == len(chop) or chop[first] > starts[0] + clock.GUARD_S:
        raise ValueError("first averaging edge has no matching chop rise")
    rises = chop[first:]
    if len(rises) < 3 * 2 * SEQS + 1:
        raise ValueError("too few chop rises for both averaging windows")

    end = t[-1]
    events = sorted((edge, name, direction)
                    for name, edges in phase_edges.items()
                    for direction, times in zip(("rise", "fall"), edges)
                    for edge in times if edge >= rises[0] - clock.GUARD_S)
    cursor = 0
    high_times = []
    for i, rise in enumerate(rises):
        last = i == len(rises) - 1
        next_rise = end if last else rises[i + 1]
        pulse_falls = falls[bisect_right(falls, rise):bisect_right(falls, next_rise)]
        if not last and (len(pulse_falls) != 1 or pulse_falls[0] >= next_rise):
            raise ValueError(f"chop period at {rise:.6g} s does not contain one falling edge")
        if not last:
            high_times.append(pulse_falls[0] - rise)
        elif not pulse_falls and end - rise > max(high_times) + clock.GUARD_S:
            raise ValueError(f"chop never fell in the final partial period at {rise:.6g} s")

        left, right = rise - clock.GUARD_S, rise + clock.HANDOVER_S
        if not last and right >= next_rise - clock.GUARD_S:
            raise ValueError(f"chop rises are too close at {rise:.6g} s to identify a phase handover")
        stop = bisect_right(events, right, lo=cursor, key=lambda event: event[0])
        edges = events[cursor:stop]
        cursor = stop
        incoming, outgoing = clock.PHASES[i % 3], clock.PHASES[(i - 1) % 3]
        expected = {(incoming, "rise"), (outgoing, "fall")}
        observed = {(name, direction) for _, name, direction in edges}
        if (any(edge < left for edge, _, _ in edges) or len(edges) != len(observed)
                or not observed <= expected or (right <= end and observed != expected)):
            raise ValueError(f"expected {outgoing} to hand over to {incoming} at chop rise {rise:.6g} s")
    if cursor != len(events):
        raise ValueError("phase edge after the last chop handover")
    if any(right - left > clock.CLOCK_IDLE_MAX_S["chop"] for left, right in pairwise(rises)):
        raise ValueError("chop stopped cycling in the averaging windows")
    if end - rises[-1] > max(b - a for a, b in pairwise(rises)) + clock.GUARD_S:
        raise ValueError("chop stopped cycling before the end of the waveform")

    chop_starts = rises[:3 * len(starts):3]
    if any(not (rise - clock.GUARD_S <= start <= rise + clock.HANDOVER_S)
           for start, rise in zip(starts, chop_starts)):
        raise ValueError("p1 averaging edges do not match the chop rotation")
    return starts, chop_starts, len(rises)


def reduce(raw: Path, uid: str, expected_sha256: str | None = None) -> dict:
    """Averages over the last SEQS whole sequences, and the SEQS before them."""
    names, values, nvar = clock.read_raw(raw, title=f"* realclock {uid}", expected_sha256=expected_sha256)
    t = values[0::nvar]
    y = {n: values[names.index(n)::nvar] for n in SAVED}
    if len(t) < 2 or any(not math.isfinite(v) for v in values) or any(b <= a for a, b in pairwise(t)):
        raise ValueError("waveform must have finite samples and strictly increasing times")
    if t[-1] < STOP_S - 1e-9:
        raise ValueError(f"stopped at {t[-1]:.6g} of {STOP_S:.6g} s")
    starts, chop, checked = sequence_edges(t, y)
    first = max(0, bisect_left(t, min(starts[0], chop[0]) - clock.GUARD_S) - 1)
    if any(b - a > TMAX_S + clock.TIME_EPS_S for a, b in pairwise(t[first:])):
        raise ValueError("sample gap exceeds the maximum step in the averaging span")
    if any(abs(v - clock.VDD) > clock.RAIL_V for v in y["v(vdd)"][first:]):
        raise ValueError("VDD is outside the steady rail tolerance in the averaging span")
    out = {"verified_through_s": t[-1], "verified_chop_rises": checked}
    for tag, a, b in (("", SEQS, 2 * SEQS), ("_before", 0, SEQS)):
        lo, hi = starts[a], starts[b]
        out["window_s" + tag] = [lo, hi]
        out["chop_period_s" + tag] = (chop[b] - chop[a]) / (3 * SEQS)
        out["ptat_v" + tag] = mean(t, y["v(ptat)"], lo, hi)
        out["ctat_v" + tag] = mean(t, y["v(ctat)"], lo, hi)
        out["idd_a" + tag] = -mean(t, y["i(vdd)"], lo, hi)
    return out


def deck_inputs(path: Path, entry: dict, submitted: dict | None) -> dict:
    """Validate a submitted deck and identify the circuit and solver it carries."""
    contents = path.read_bytes()
    digest = hashlib.sha256(contents).hexdigest()
    if entry.get("deck_sha256") != digest:
        raise ValueError("the fleet report's deck digest is not the submitted deck's")
    if submitted is not None and submitted.get("deck_sha256") != digest:
        raise ValueError("the submitted deck changed since submit")
    text = contents.decode()
    if not text.startswith(f"* realclock {entry['id']}\n"):
        raise ValueError("submitted deck title does not identify the requested unit")
    circuits = {name: hashlib.sha256(match[0].encode()).hexdigest()
                for name in NETLISTS
                if (match := re.search(rf"^\.subckt {name}\b.*?^\.ends[^\n]*", text, re.M | re.S))}
    solver = re.search(r"^\.options (.+)$", text, re.M)
    required = {"ptat_ctat_core", "por_vref"}
    if entry["id"].partition("_")[0] == "real":
        required.add("clock_gen")
    if circuits.keys() != required or not solver:
        raise ValueError("submitted deck is missing its expected circuit definitions or solver options")
    return {"deck_sha256": digest, "solver": solver[1], "embedded_netlists": circuits,
            "source_netlists": submitted.get("netlists", {}) if submitted is not None else {}}


def unit_json_digest(art: Path, entry: dict, name: str) -> str | None:
    """The raw's digest as the collecting runner recorded it (`unit.json`
    beside the raw), when the fleet report carries none. A `unit.json` that
    does not name this unit and the deck the report names contradicts the
    report, so it is a problem rather than a missing digest."""
    path = art / "unit.json"
    if not path.is_file():
        return None
    try:
        unit = json.loads(path.read_text())
        result = unit["result"]
        digest = unit["output_sha256"][name]
    except (ValueError, KeyError, TypeError) as exc:
        raise ValueError(f"unit.json beside the raw is unusable: {exc}") from None
    if result["id"] != entry["id"] or result.get("deck_sha256") != entry.get("deck_sha256"):
        raise ValueError(f"unit.json beside the raw names {result.get('id')} with deck "
                         f"{result.get('deck_sha256')}, not {entry['id']} with deck {entry.get('deck_sha256')}")
    return digest


def run_measurements(art: Path, entry: dict) -> dict:
    uid = entry["id"]
    name = f"{uid}.raw"
    if entry.get("status") != "pass" or entry.get("exit_code") != 0 or entry.get("timed_out"):
        raise ValueError(f"fleet status {entry.get('status')}, exit {entry.get('exit_code')}, "
                         f"timed out {entry.get('timed_out')}")
    outputs = entry.get("outputs")
    if entry.get("missing_outputs") or not isinstance(outputs, list) or len(outputs) != 1:
        raise ValueError(f"fleet report did not return exactly one raw output for {uid}")
    raw = clock.artifact_path(art, outputs[0], name)
    digest = (entry.get("output_sha256") or {}).get(name) or unit_json_digest(art, entry, name)
    out = reduce(raw, uid, digest)
    if digest is not None:
        out["raw_sha256"] = digest
    return out


def results(out: Path, report: dict | None = None) -> dict[str, dict]:
    """Grade the units of `report`, read from `out` unless the caller already has it."""
    if report is None:
        report = json.loads((out / "report.json").read_bytes())
    path = out / "sources.json"
    sources = json.loads(path.read_text()) if path.is_file() else None
    found = {}
    for entry in report.get("units", []):
        uid = entry["id"]
        if uid not in UIDS:
            continue
        if uid in found:
            found[uid] = {"problem": "duplicate unit in the fleet report"}
            continue
        art = out / "artifacts" / uid
        r = {"wall_s": entry.get("duration_s")}
        try:
            r["inputs"] = deck_inputs(out / "decks" / f"{uid}.spice", entry,
                                      sources.get(uid, {}) if sources is not None else None)
            r.update(run_measurements(art, entry))
        except (OSError, RuntimeError, ValueError, IndexError) as exc:
            r["problem"] = str(exc)
            if (art / "stderr.bin").is_file():
                r["solver_message"] = clock.solver_message((art / "stderr.bin").read_text(errors="replace"))
        found[uid] = r
    return found


def measurement_problem(run: dict) -> str | None:
    if "problem" in run:
        return run["problem"]
    if not (run.get("verified_chop_rises", 0) >= 3 * 2 * SEQS + 1
            and run.get("verified_through_s", 0) >= STOP_S - 1e-9):
        return "no verified phase rotation through both averaging windows and the final partial sequence"
    if not all(common_inputs(run)):
        return "missing solver or circuit identity"
    if not all(math.isfinite(run.get(k, math.nan)) for k in ("ptat_v", "ctat_v")):
        return "missing or nonfinite core voltage"
    return None


def common_inputs(run: dict) -> tuple:
    inputs = run.get("inputs", {})
    embedded = inputs.get("embedded_netlists", {})
    return inputs.get("solver"), embedded.get("ptat_ctat_core"), embedded.get("por_vref")


def compare(found: dict) -> dict:
    """real against matched (graded) and nominal (reported), on the default
    model with two valid runs, else both with selft=0."""
    out = {}
    for other in ("matched", "nominal"):
        for model in MODELS:
            a, b = found.get("real" + model, {}), found.get(other + model, {})
            if (measurement_problem(a) is None and measurement_problem(b) is None
                    and common_inputs(a) == common_inputs(b)):
                d = {k: a[f"{k}_v"] - b[f"{k}_v"] for k in ("ptat", "ctat")}
                out[other] = {"model": model.strip("_") or "default", **d,
                              "within": all(abs(v) <= TOL_V for v in d.values())}
                break
        else:
            out[other] = None
    return out


def values_by_unit(values: dict) -> str:
    groups = {}
    for uid, value in values.items():
        groups.setdefault(value, []).append(uid)
    if not groups:
        return "unavailable"
    if len(groups) == 1:
        value = next(iter(groups))
        return f"`{value}`" if value else "unavailable"
    return "mixed inputs (" + "; ".join(
        f"{', '.join(uids)}: " + (f"`{value}`" if value else "unavailable")
        for value, uids in groups.items()) + ")"


def input_lines(found: dict) -> list[str]:
    verified = {uid: r["inputs"] for uid, r in found.items() if "inputs" in r}
    lines = []
    for name in NETLISTS:
        embedded = {uid: info["embedded_netlists"][name] for uid, info in verified.items()
                    if name in info["embedded_netlists"]}
        source = {uid: verified[uid]["source_netlists"].get(name) for uid in embedded}
        lines.append(f"- `design/{name}.spice` source SHA-256 {values_by_unit(source)}. "
                     f"Embedded circuit SHA-256 {values_by_unit(embedded)}.")
    if any("_selft0" in uid for uid in verified):
        lines.append("- The embedded reference in the `selft0` units includes the `selft=0` edits.")
    lines.append("- Deck `.options` " + values_by_unit({uid: r["solver"] for uid, r in verified.items()}) + ".")
    return lines


def provenance(out: Path, found: dict, report: dict) -> dict:
    """What ties the waveforms under `out` to the fleet job that ran them."""
    receipt = out / "artifacts" / "batch-receipt.json"
    try:
        r = json.loads(receipt.read_text()) if receipt.is_file() else {}
    except ValueError:
        r = {}
    dates = {}
    for uid in UIDS:
        raw = out / "artifacts" / uid / f"{uid}.raw"
        if raw.is_file():
            with raw.open("rb") as stream:
                head = stream.read(4096).partition(b"\nBinary:\n")[0].decode(errors="replace")
            m = re.search(r"^Date:(.*)$", head, re.M)
            dates[uid] = m[1].strip() if m else None
    return {"job_id": r.get("job_id"), "launched_at": r.get("launched_at"),
            "completed_at": r.get("completed_at"), "deck_inputs": r.get("deck_inputs") or {},
            "runner_klt": ((report.get("environment") or {}).get("remote") or {}).get("runner_klt_version"),
            "raw_dates": dates, "raw_sha256": {uid: run.get("raw_sha256") for uid, run in found.items()},
            "report_digests": {unit["id"]: (unit.get("output_sha256") or {}).get(f"{unit['id']}.raw")
                               for unit in report.get("units", [])}}


def inside_window(dates: list[str], launched: str | None, completed: str | None) -> bool | None:
    """Whether every raw-header date falls within [launched, completed];
    None when either end is missing or unreadable."""
    try:
        from datetime import datetime
        ends = [datetime.fromisoformat(x).replace(tzinfo=None) for x in (launched, completed)]
        stamps = [datetime.strptime(d, "%a %b %d %H:%M:%S %Y") for d in dates]
    except (TypeError, ValueError):
        return None
    return all(ends[0] <= s <= ends[1] for s in stamps)


def provenance_lines(p: dict | None) -> list[str]:
    """The record's account of where its waveforms came from."""
    if not p:
        return []
    lines = []
    if p.get("job_id"):
        lines.append(f"- Job `{p['job_id']}` (`batch-receipt.json`): launched {p.get('launched_at')}, "
                     f"completed {p.get('completed_at')}.")
    dates = sorted(set(d for d in p["raw_dates"].values() if d))
    if dates:
        within = inside_window(dates, p.get("launched_at"), p.get("completed_at"))
        lines.append(f"- ngspice wrote the raw files at {', '.join(dates)} (each raw header's `Date`), "
                     + ("inside" if within is True else "not all inside" if within is False else "not compared with")
                     + " the job's launch-to-completion window.")
    verified = sorted(uid for uid, d in p["raw_sha256"].items() if d)
    from_report = sorted(uid for uid, d in p["report_digests"].items() if d)
    if not verified:
        return ["## Provenance", "", *lines, ""]
    if len(verified) == len(from_report):
        source = f"the fleet report gives one for {', '.join(from_report)}"
    else:
        source = (f"the fleet report (runner klt {p.get('runner_klt') or 'unknown'}) carries none; the "
                  f"collecting runner's `unit.json` beside each raw, which also names the deck, gives one "
                  f"for {', '.join(verified)}" + (f"; the report for {', '.join(from_report)}" if from_report else ""))
    lines.append(f"- Each waveform was reduced only after its bytes matched a recorded SHA-256 ({source}). "
                 "The report, `unit.json` files and `batch-receipt.json` are archived, and `check` verifies "
                 "every waveform and deck again.")
    return ["## Provenance", "", *lines, ""]


def markdown(found: dict, record_id: str, report: dict, origin: dict | None = None) -> str:
    c = compare(found)
    m = c["matched"]
    verdict = ("NOT MEASURED" if m is None else
               "WITHIN TOLERANCE" if m["within"] else "MISS")
    environment = report.get("environment") or {}
    remote = environment.get("remote") or {}
    lines = [f"# Temperature core on the real clock generator, {record_id}", "",
             f"> **{verdict}: core on `design/clock_gen.spice` against frequency-matched ideal clocks, "
             f"tolerance +/-{TOL_V * 1e3:g} mV on PTAT and CTAT.**", "",
             "`tt`, 27 C, 1.20 V, schematic level, one point. **Mismatch was not sampled**; no layout "
             "parasitics. No spec row or bound is graded.", "",
             "## Inputs", "",
             *input_lines(found),
             (f"- Fleet job `{remote['job_id']}` on `{remote.get('instance_type')}`."
              if remote.get("job_id") else f"- Simulator backend `{report.get('backend', 'unknown')}`, "
              f"ngspice `{environment.get('engine_version', 'unknown')}`."), "",
             *provenance_lines(origin),

             "## Conditions, written down before the run (`sim/temp-core/realclock.py`)", "",
             f"VDD 0 to 1.2 V in 10 us, `uic`, stop {STOP_S * 1e3:g} ms, maximum step {TMAX_S * 1e9:g} ns. "
             f"Averages over the last {SEQS} whole cancellation sequences (p1 rise to p1 rise). "
             "Chop pulses and phase rotation must be present in both windows and through the final partial sequence. "
             f"Ideal chop periods: matched {CHOP_MATCHED_S * 1e6:.4f} us "
             f"(190.60 kHz), nominal {core.CHOP_S * 1e6:g} us. The matched comparison is graded.", "",
             "## Runs", "",
             "| unit | verified chop rises | chop period (us) | PTAT (V) | CTAT (V) | PTAT change from the previous window (mV) "
             "| CTAT change (mV) | I_VDD (uA) | wall (s) | problem |", "|---|---|---|---|---|---|---|---|---|---|"]
    for uid in UIDS:
        r = found.get(uid)
        if r is None:
            lines.append(f"| `{uid}` | - | - | - | - | - | - | - | - | not returned |")
        elif (problem := measurement_problem(r)) is not None:
            detail = r.get("solver_message")
            message = problem + (f". {detail}" if detail else "")
            lines.append(f"| `{uid}` | - | - | - | - | - | - | - | {r.get('wall_s') or '-'} | {message} |")
        else:
            wall = r.get("wall_s")
            lines.append(f"| `{uid}` | {r['verified_chop_rises']} | {r['chop_period_s'] * 1e6:.4f} "
                         f"| {r['ptat_v']:.6f} | {r['ctat_v']:.6f} | "
                         f"{(r['ptat_v'] - r['ptat_v_before']) * 1e3:+.3f} | "
                         f"{(r['ctat_v'] - r['ctat_v_before']) * 1e3:+.3f} | {r['idd_a'] * 1e6:.3f} | "
                         f"{'-' if wall is None else f'{wall:.0f}'} | - |")
    lines += ["", "## Real minus ideal", "", "| reference | model | PTAT (mV) | CTAT (mV) | within 1 mV |",
              "|---|---|---|---|---|"]
    for name, d in c.items():
        lines.append(f"| {name} | - | not measured | not measured | - |" if d is None else
                     f"| {name} | {d['model']} | {d['ptat'] * 1e3:+.3f} | {d['ctat'] * 1e3:+.3f} | "
                     f"{'yes' if d['within'] else 'NO'}{'' if name == 'matched' else ' (not graded)'} |")
    if m is not None:
        d = (found["real" + ("" if m["model"] == "default" else "_selft0")]["idd_a"]
             - found["matched" + ("" if m["model"] == "default" else "_selft0")]["idd_a"])
        lines += ["", "## Supply current", "",
                  f"I_VDD with the real generator is {d * 1e6:.3f} uA more than with matched ideal clocks "
                  "(ideal sources cost VDD nothing), against the 1.0 uA oscillator-and-divider budget at "
                  f"1.20 V, 27 C: {'**over (miss)**' if d > clock.CURRENT_BUDGET_A else 'within'}. It includes "
                  "the charge of the core's switch gates."]
    backend = report.get("backend")
    command = "local" if backend in ("local", "local-parallel") else "submit"
    lines += ["", "## Reproducing", "",
              "Recompute the sequence checks and averages from the archived waveforms.", "", "```sh",
              f"python3 sim/temp-core/realclock.py check sim/temp-core/records/{record_id}", "```", "",
              "To run the decks again with the same backend, use a fresh output directory.", "", "```sh",
              f"python3 sim/temp-core/realclock.py {command} sim/temp-core/_build/realclock",
              "python3 sim/temp-core/realclock.py check sim/temp-core/_build/realclock", "```", "",
              f"The submitted inputs, returned waveforms, logs and simulator report are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def record_files(out: Path) -> dict[str, Path]:
    files = {name: out / name for name in ("report.json", "request.json", "sources.json")}
    files["batch-receipt.json"] = out / "artifacts" / "batch-receipt.json"
    for uid in UIDS:
        files[f"{uid}.spice"] = out / "decks" / f"{uid}.spice"
        unit = out / "artifacts" / uid
        files[f"{uid}.raw"] = unit / f"{uid}.raw"
        files[f"{uid}.unit.json"] = unit / "unit.json"
        for stream in ("stdout", "stderr"):
            files[f"{uid}.{stream}.txt"] = unit / f"{stream}.bin"
    return files


def check(directory: Path) -> dict:
    if not (directory / "report.json.gz").is_file():
        return results(directory)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp).resolve()
        for name, path in record_files(out).items():
            archive = directory / f"{name}.gz"
            if archive.is_file():
                path.parent.mkdir(parents=True, exist_ok=True)
                with gzip.open(archive, "rb") as src, path.open("wb") as dest:
                    shutil.copyfileobj(src, dest)
        return results(out)


def write_record(out: Path, record_id: str) -> None:
    target = HERE / "records" / record_id
    document = HERE / "records" / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    # One read: a collector may replace the report while this runs.
    report_bytes = (out / "report.json").read_bytes()
    report = json.loads(report_bytes)
    found = results(out, report)
    origin = provenance(out, found, report)
    text = markdown(found, record_id, report, origin)
    target.mkdir(parents=True)
    (target / "results.json.gz").write_bytes(gzip.compress(json.dumps(found, indent=1).encode(), mtime=0))
    (target / "provenance.json.gz").write_bytes(gzip.compress(json.dumps(origin, indent=1).encode(), mtime=0))
    for name, path in record_files(out).items():
        if name == "report.json":
            contents = report_bytes
        elif path.is_file():
            contents = path.read_bytes()
        else:
            continue
        (target / f"{name}.gz").write_bytes(gzip.compress(contents, mtime=0))
    document.write_text(text)


def main(argv: list[str]) -> int:
    if len(argv) == 2 and argv[0] in ("submit", "local"):
        return submit(Path(argv[1]).resolve(), local=argv[0] == "local")
    if argv[:1] == ["check"] and len(argv) == 2:
        found = check(Path(argv[1]).resolve())
        print(json.dumps({"runs": found, "compare": compare(found)}, indent=1))
        return 0
    if argv[:1] == ["record"] and len(argv) == 3:
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
