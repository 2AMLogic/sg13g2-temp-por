#!/usr/bin/env python3
"""The temperature core on the real clock generator against ideal clocks
(issue #90), at tt, 27 C, 1.20 V, 10 us ramp from a discharged rail.

    python3 sim/temp-core/realclock.py submit OUT      # one klt sim job
    python3 sim/temp-core/realclock.py check OUT       # print the comparison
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
- Tolerance: |real - matched| <= 1 mV on PTAT and on CTAT. `nominal` is
  reported, not graded.
- Each case also runs with `selft=0` on the reference's npn13G2 junctions
  (sim/temp-core/run.py SOLVERS); those runs are used only for a comparison
  whose default-model runs do not both finish.
"""

from __future__ import annotations

import gzip
import importlib.util
import json
import subprocess
import sys
from bisect import bisect_left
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


def deck(uid: str) -> str:
    case, _, model = uid.partition("_")
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    corner = clock.resolve_corners(["tt"])[0]
    sections = dict(zip(clock.FAMILIES, corner.sections))
    ref = core.plain(core.REF_NETLIST.read_text())
    if model:
        ref = [ln + " selft=0" if ln.split()[:1] in (["XQ1"], ["XQ2"], ["XQ3"]) else ln for ln in ref]
    lines = [f"* realclock {uid}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in core.FAMILY_LIBS.items()],
             ".temp 27", f".options {clock.SOLVER}",
             f"Vdd vdd 0 PWL(0 0 {RAMP_S:g} 1.2)",
             "Clp ptat 0 10p", "Rlp ptat 0 10meg", "Clc ctat 0 10p", "Rlc ctat 0 10meg",
             "Xref vdd 0 vref nbias por_vref", *ref,
             "Xdut vdd 0 ptat ctat chop p1 p2 p3 nbias ptat_ctat_core",
             *core.plain(core.NETLIST.read_text())]
    if CASES[case] is None:
        lines += ["Xclk vdd 0 chop p1 p2 p3 clock_gen", *clock.dut_netlist(clock.NETLIST.read_text())]
    else:
        lines += core.clock_sources(True, 0.0, CASES[case])
    lines += [".control", "set num_threads=1", "set filetype=binary",
              *[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in clock.OSDI],
              "save " + " ".join(SAVED),
              f"tran {TMAX_S:g} {STOP_S:.9g} 0 {TMAX_S:g} uic",
              f"write {uid}.raw " + " ".join(SAVED), "quit", ".endc", ".end", ""]
    return "\n".join(lines)


UIDS = tuple(case + model for model in MODELS for case in CASES)


def submit(out: Path) -> int:
    (out / "decks").mkdir(parents=True)
    entries = []
    for uid in UIDS:
        (out / "decks" / f"{uid}.spice").write_text(deck(uid))
        entries.append({"id": uid, "deck": f"decks/{uid}.spice", "outputs": [f"{uid}.raw"],
                        "timeout_s": TIMEOUT_S})
    clock.write_json(out / "request.json", {"backend": "batch", "models": {"pdk": "ihp-sg13g2"},
                                            "decks": entries, "options": {"max_workers": 8}})
    with (out / "stdout.json").open("w") as so, (out / "stderr.log").open("w") as se:
        return subprocess.call(["klt", "sim", str(out / "request.json"), "--backend", "batch",
                                "--wait-for-capacity", "600", "-o", str(out / "artifacts"),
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


def reduce(raw: Path) -> dict:
    """Averages over the last SEQS whole sequences, and the SEQS before them."""
    names, values, nvar = clock.read_raw(raw)
    t = values[0::nvar]
    y = {n: values[names.index(n)::nvar] for n in SAVED}
    if t[-1] < STOP_S - 1e-9:
        return {"problem": f"stopped at {t[-1]:.6g} of {STOP_S:.6g} s"}
    starts = clock.crossings(t, y["v(p1)"], 0.6)[0]
    if len(starts) < 2 * SEQS + 1:
        return {"problem": f"only {len(starts)} p1 rising edges"}
    out = {}
    for tag, a, b in (("", -1 - SEQS, -1), ("_before", -1 - 2 * SEQS, -1 - SEQS)):
        lo, hi = starts[a], starts[b]
        out["window_s" + tag] = [lo, hi]
        out["chop_period_s" + tag] = (hi - lo) / (3 * SEQS)
        out["ptat_v" + tag] = mean(t, y["v(ptat)"], lo, hi)
        out["ctat_v" + tag] = mean(t, y["v(ctat)"], lo, hi)
        out["idd_a" + tag] = -mean(t, y["i(vdd)"], lo, hi)
    return out


def results(out: Path) -> dict[str, dict]:
    report = json.loads((out / "report.json").read_text())
    found = {}
    for entry in report.get("units", []):
        uid = entry["id"]
        art = out / "artifacts" / uid
        raw = art / f"{uid}.raw"
        r = reduce(raw) if raw.is_file() else {"problem": "no raw file"}
        if entry.get("exit_code") or entry.get("timed_out"):
            r["problem"] = f"exit {entry.get('exit_code')}, timed out {entry.get('timed_out')}"
        if "problem" in r and (art / "stderr.bin").is_file():
            r["solver_message"] = clock.solver_message((art / "stderr.bin").read_text(errors="replace"))
        if entry.get("deck_sha256") != clock.sha256_of(out / "decks" / f"{uid}.spice"):
            r["problem"] = "the fleet report's deck digest is not the submitted deck's"
        r["wall_s"] = entry.get("duration_s")
        found[uid] = r
    return found


def compare(found: dict) -> dict:
    """real against matched (graded) and nominal (reported), on the default
    model where both runs finished, else both with selft=0."""
    out = {}
    for other in ("matched", "nominal"):
        for model in MODELS:
            a, b = found.get("real" + model, {}), found.get(other + model, {})
            if "ptat_v" in a and "ptat_v" in b:
                d = {k: a[f"{k}_v"] - b[f"{k}_v"] for k in ("ptat", "ctat")}
                out[other] = {"model": model.strip("_") or "default", **d,
                              "within": all(abs(v) <= TOL_V for v in d.values())}
                break
        else:
            out[other] = None
    return out


def markdown(found: dict, record_id: str, report: dict) -> str:
    c = compare(found)
    m = c["matched"]
    verdict = ("NOT MEASURED" if m is None else
               "WITHIN TOLERANCE" if m["within"] else "MISS")
    remote = (report.get("environment") or {}).get("remote") or {}
    lines = [f"# Temperature core on the real clock generator, {record_id}", "",
             f"> **{verdict}: core on `design/clock_gen.spice` against frequency-matched ideal clocks, "
             f"tolerance +/-{TOL_V * 1e3:g} mV on PTAT and CTAT.**", "",
             "`tt`, 27 C, 1.20 V, schematic level, one point. **Mismatch was not sampled**; no layout "
             "parasitics. No spec row or bound is graded.", "",
             "## Inputs", "",
             f"- Core `design/ptat_ctat_core.spice` sha256 `{clock.sha256_of(core.NETLIST)}`.",
             f"- Reference `design/por_vref.spice` sha256 `{clock.sha256_of(core.REF_NETLIST)}`.",
             f"- Generator `design/clock_gen.spice` sha256 `{clock.sha256_of(clock.NETLIST)}`.",
             f"- Fleet job `{remote.get('job_id')}` on `{remote.get('instance_type')}`.", "",
             "## Conditions, written down before the run (`sim/temp-core/realclock.py`)", "",
             f"VDD 0 to 1.2 V in 10 us, `uic`, stop {STOP_S * 1e3:g} ms, maximum step {TMAX_S * 1e9:g} ns, "
             f"`.options {clock.SOLVER}` on every run. Averages over the last {SEQS} whole cancellation "
             f"sequences (p1 rise to p1 rise). Ideal chop periods: matched {CHOP_MATCHED_S * 1e6:.4f} us "
             f"(190.60 kHz), nominal {core.CHOP_S * 1e6:g} us. The matched comparison is graded.", "",
             "## Runs", "",
             "| unit | chop period (us) | PTAT (V) | CTAT (V) | PTAT change from the previous window (mV) "
             "| CTAT change (mV) | I_VDD (uA) | wall (s) | problem |", "|---|---|---|---|---|---|---|---|---|"]
    for uid in UIDS:
        r = found.get(uid)
        if r is None:
            lines.append(f"| `{uid}` | - | - | - | - | - | - | - | not returned |")
        elif "ptat_v" not in r or "problem" in r:
            lines.append(f"| `{uid}` | - | - | - | - | - | - | {r.get('wall_s') or '-'} | "
                         f"{r.get('problem')}. {r.get('solver_message', '')} |")
        else:
            lines.append(f"| `{uid}` | {r['chop_period_s'] * 1e6:.4f} | {r['ptat_v']:.6f} | {r['ctat_v']:.6f} | "
                         f"{(r['ptat_v'] - r['ptat_v_before']) * 1e3:+.3f} | "
                         f"{(r['ctat_v'] - r['ctat_v_before']) * 1e3:+.3f} | {r['idd_a'] * 1e6:.3f} | "
                         f"{r['wall_s']:.0f} | - |")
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
    lines += ["", "## Reproducing", "", "```sh",
              "python3 sim/temp-core/realclock.py submit sim/temp-core/_build/realclock",
              "python3 sim/temp-core/realclock.py check sim/temp-core/_build/realclock", "```", "",
              f"The decks, logs and fleet report are in [`{record_id}/`]({record_id}/).", ""]
    return "\n".join(lines)


def write_record(out: Path, record_id: str) -> None:
    target = HERE / "records" / record_id
    document = HERE / "records" / f"{record_id}.md"
    if target.exists() or document.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    found = results(out)
    report = json.loads((out / "report.json").read_text())
    text = markdown(found, record_id, report)
    target.mkdir(parents=True)
    files = {"report.json": out / "report.json", "results.json": None}
    for uid in UIDS:
        files[f"{uid}.spice"] = out / "decks" / f"{uid}.spice"
        for stream in ("stdout", "stderr"):
            files[f"{uid}.{stream}.txt"] = out / "artifacts" / uid / f"{stream}.bin"
    for name, path in files.items():
        data = json.dumps(found, indent=1).encode() if path is None else (
            path.read_bytes() if path.is_file() else None)
        if data is not None:
            (target / f"{name}.gz").write_bytes(gzip.compress(data, mtime=0))
    document.write_text(text)


def main(argv: list[str]) -> int:
    if argv[:1] == ["submit"] and len(argv) == 2:
        return submit(Path(argv[1]).resolve())
    if argv[:1] == ["check"] and len(argv) == 2:
        found = results(Path(argv[1]).resolve())
        print(json.dumps({"runs": found, "compare": compare(found)}, indent=1))
        return 0
    if argv[:1] == ["record"] and len(argv) == 3:
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
