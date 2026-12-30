#!/usr/bin/env python3
"""The quasi-static sweep and supply current of candidate netlists (issue #83).

    python3 sim/reset-path/sweep_probe.py submit OUT/ID --netlist NAME=FILE ...
    python3 sim/reset-path/sweep_probe.py table OUT/ID --netlist NAME=FILE ...
    python3 sim/reset-path/sweep_probe.py record OUT/ID --netlist NAME=FILE ... [--note TEXT]

The step probe (`step_probe.py`) does not grade row 3, hysteresis or supply
current. Each deck here is the campaign's `full` deck with only its `trips`
bench. The pin chatter is marginal: at `fs_125_132` the split-C2 candidate
showed it only with the campaign's saved vectors and breakpoint clocks. `--binding` probes step_probe.py's
BINDING_POINTS and `--all` every point of the full campaign; the default is
POINTS. The export is always probed beside the candidates.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
import run  # noqa: E402
import step_probe  # noqa: E402

#: The 125 °C points where the split-C2 candidate's campaign differs from the
#: export's, with the typical point beside them.
POINTS = ("ff_125_108", "ff_125_120", "ff_125_132", "fs_125_108", "fs_125_120",
          "fs_125_132", "tt_125_120", "tt_125_132", "tt_27_120")
UNIT_TIMEOUT_S = 1800


def control(vc: float) -> list[str]:
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    w = run.trips_wave(vc)
    a, _ = w.marks["sweep"]
    return [*[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in run.OSDI],
            "set num_threads=1", "set numdgt=12", "set measureprec=12", "let fault_bottom = -1",
            *[f"let const.rec{i} = 0" for i in range(len(run.RECOVERY))],
            *run.trips_script(vc),
            f"meas tran m_idd_peak_rise MAX idd FROM=0 TO={run._f(a)}",
            f"meas tran m_idd_peak_fall MAX idd FROM={run._f(a)} TO={run._f(w.t)}",
            "print m_idd_peak_rise m_idd_peak_fall"]


def deck(name: str, netlist: str, key: str) -> str:
    """The campaign's own `full` deck for this point with its control block
    cut to the `trips` bench, so that the saved vectors and breakpoint clocks,
    which move the solver's time steps, are the campaign's."""
    corner, temp, vc = step_probe.parse_point(name)
    full = run.deck(run.unit("full", corner, temp, vc), netlist=netlist)
    lines = [f"* por_reset sweep probe {key}", *full[:full.index(".control")].splitlines()[1:],
             ".control", *control(vc),
             *[f"let recoveries_{i} = const.rec{i}" for i in range(len(run.RECOVERY))],
             f"print {' '.join(f'recoveries_{i}' for i in range(len(run.RECOVERY)))}",
             f"echo sweep_probe_complete {key}", ".endc", ".end", ""]
    return "\n".join(lines)


def decks(netlists: dict[str, Path], points) -> dict[str, tuple[str, str, str]]:
    """Unit key -> (netlist label, point, deck text)."""
    out = {}
    for label, path in {"export": run.NETLIST, **netlists}.items():
        netlist = path.read_text()
        for name in points:
            key = f"sweep_{name}_{label}"
            out[key] = (label, name, deck(name, netlist, key))
    return out


def submit(directory: Path, netlists: dict[str, Path], points) -> int:
    (directory / "decks").mkdir(parents=True, exist_ok=False)
    entries = []
    for key, (_, _, text) in decks(netlists, points).items():
        (directory / "decks" / f"{key}.spice").write_text(text)
        entries.append({"id": key, "deck": f"decks/{key}.spice", "timeout_s": UNIT_TIMEOUT_S})
    request = directory / "request.json"
    request.write_text(json.dumps(
        {"models": {"pdk": "ihp-sg13g2"}, "decks": entries, "options": {"max_workers": run.WORKERS}},
        indent=1) + "\n")
    cmd = ["klt", "sim", str(request), "--backend", "batch", "--wait-for-capacity", "600",
           "-o", str(directory / "artifacts"), "--report-out", str(directory / "report.json"),
           "--format", "json"]
    with open(directory / "stdout.json", "w") as out_fh, open(directory / "stderr.log", "w") as err_fh:
        code = subprocess.run(cmd, stdout=out_fh, stderr=err_fh).returncode
    print(f"{directory.name}: klt exit {code}", flush=True)
    return code


def scores(text: str) -> dict:
    """Row 3 counts, paired hysteresis (V) and supply currents (A) of one
    transcript; None where the deck printed no value."""
    v = {k: step_probe.value(text, k) for k in (
        "m_cmp_edges", "m_pin_edges", "m_cmp_cycle", "m_pin_cycle", "m_vfall", "m_vrise_sweep",
        "m_idd", "m_idd_peak_rise", "m_idd_peak_fall")}
    cycle = v["m_cmp_cycle"] == 1 and v["m_pin_cycle"] == 1
    paired = cycle and v["m_vfall"] is not None and v["m_vrise_sweep"] is not None
    peaks = [v[k] for k in ("m_idd_peak_rise", "m_idd_peak_fall") if v[k] is not None]
    return {"complete": "sweep_probe_complete" in text, "cycle": cycle,
            "edges": (v["m_cmp_edges"], v["m_pin_edges"]),
            "hyst": v["m_vrise_sweep"] - v["m_vfall"] if paired else None,
            "vfall": v["m_vfall"] if paired else None,
            "idd": v["m_idd"], "peak": max(peaks) if len(peaks) == 2 else None}


def transcript(directory: Path, key: str) -> str:
    path = directory / "artifacts" / key / "stdout.bin"
    return path.read_text(errors="replace") if path.is_file() else ""


def table(directory: Path, netlists: dict[str, Path], points) -> list[str]:
    """One row per netlist. A unit without a complete transcript is counted
    as missing and enters no extreme."""
    out = ["| Netlist | Points | Missing | Not one release and one assertion | Hysteresis outside 50-150 mV "
           "| Hysteresis min / max (mV) | Largest released current (µA) | Largest peak current (µA) |",
           "|---|---:|---:|---|---|---:|---:|---:|"]
    for label in ["export", *netlists]:
        rows = {n: scores(transcript(directory, f"sweep_{n}_{label}")) for n in points}
        done = {n: r for n, r in rows.items() if r["complete"]}
        chatter = [n for n, r in done.items() if not r["cycle"]]
        hyst = {n: r["hyst"] * 1e3 for n, r in done.items() if r["hyst"] is not None}
        bad = [n for n, h in hyst.items() if not 50 <= h <= 150]
        idd = [r["idd"] * 1e6 for r in done.values() if r["idd"] is not None]
        peak = [r["peak"] * 1e6 for r in done.values() if r["peak"] is not None]
        names = lambda ns: f"{len(ns)}" + (f" ({', '.join(ns)})" if 0 < len(ns) <= 6 else "")
        out.append(f"| `{label}` | {len(rows)} | {len(rows) - len(done)} | {names(chatter)} | {names(bad)} | "
                   f"{f'{min(hyst.values()):.2f} / {max(hyst.values()):.2f}' if hyst else 'n/a'} | "
                   f"{f'{max(idd):.2f}' if idd else 'n/a'} | {f'{max(peak):.2f}' if peak else 'n/a'} |")
    return out


def record(directory: Path, netlists: dict[str, Path], points, note: str | None) -> int:
    """Append-only: the table, every transcript, the report and the netlists."""
    record_id = directory.name
    md, bundle = HERE / "records" / f"{record_id}.md", HERE / "records" / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    report = json.loads((directory / "report.json").read_text())
    expected = decks(netlists, points)
    units = {u["id"]: u for u in report["units"]}
    if sorted(units) != sorted(expected):
        raise SystemExit("report units differ from the decks these netlists and points generate")
    streams = {}
    for key, (_, _, text) in expected.items():
        entry = units[key]
        if entry.get("deck_sha256") != hashlib.sha256(text.encode()).hexdigest():
            raise SystemExit(f"{key}: submitted deck differs from the one these sources generate")
        out = transcript(directory, key)
        if entry.get("status") != "pass" or f"sweep_probe_complete {key}" not in out.splitlines():
            raise SystemExit(f"{key}: status {entry.get('status')}, or an incomplete transcript")
        streams[key] = out
    remote = report["environment"]["remote"]
    sources = {"export": run.NETLIST, **netlists}
    lines = [f"# Record {record_id}: por_reset quasi-static sweep probe (issue #83)", "",
             f"Batch job `{remote['job_id']}`, {remote['instance_type']}, pool of "
             f"{report['environment']['max_workers']}, {report['passed']} of {len(units)} decks passed in "
             f"{remote.get('elapsed_seconds')} s. Each deck runs the paired 12 V/s ramp and sweep of "
             "campaign's `full` deck with only its `trips` bench (ideal 0.75 V reference, section 1 load). Characterization only: nothing here is graded against a ratified bound.", "",
             *([note, ""] if note else []), "## Netlists", "",
             *[f"- `{label}`: SHA-256 `{hashlib.sha256(path.read_bytes()).hexdigest()}` "
               f"(`{path.relative_to(ROOT) if path.is_relative_to(ROOT) else path.name}`)"
               for label, path in sources.items()],
             "", "## Netlists over the probed points", "", *table(directory, netlists, points), "",
             "Points: " + ", ".join(f"`{n}`" for n in points) + ". Released current is the average "
             "0.5 to 1.5 ms before the downward sweep; peak current is the largest over ramp, hold, "
             "sweep and bottom hold. Per-unit values are in `stdout.json.gz`."]
    bundle.mkdir(parents=True)
    (bundle / "report.json.gz").write_bytes(gzip.compress((directory / "report.json").read_bytes(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    for path in netlists.values():
        (bundle / path.name).write_bytes(path.read_bytes())
    md.write_text("\n".join(lines) + "\n")
    print(f"wrote records/{record_id}.md")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="sweep_probe.py", allow_abbrev=False)
    parser.add_argument("command", choices=("submit", "table", "record"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--netlist", action="append", default=[], metavar="NAME=FILE")
    parser.add_argument("--note", help="printed in the record's head")
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--binding", action="store_true")
    which.add_argument("--all", action="store_true", dest="everywhere")
    a = parser.parse_args(argv)
    points = tuple(step_probe.ALL_POINTS if a.everywhere else
                   step_probe.BINDING_POINTS if a.binding else POINTS)
    netlists = {}
    for item in a.netlist:
        label, _, file = item.partition("=")
        if not label or not file or label == "export":
            parser.error(f"--netlist expects NAME=FILE: {item!r}")
        netlists[label] = Path(file).resolve()
    if a.command == "submit":
        return submit(a.directory.resolve(), netlists, points)
    if a.command == "table":
        print("\n".join(table(a.directory, netlists, points)))
        return 0
    return record(a.directory.resolve(), netlists, points, a.note)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
