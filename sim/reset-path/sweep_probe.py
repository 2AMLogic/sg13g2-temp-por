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
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
import record as campaign  # noqa: E402
import run  # noqa: E402
import step_probe  # noqa: E402

#: The 125 °C points where the split-C2 candidate's campaign differs from the
#: export's, with the typical point beside them.
POINTS = ("ff_125_108", "ff_125_120", "ff_125_132", "fs_125_108", "fs_125_120",
          "fs_125_132", "tt_125_120", "tt_125_132", "tt_27_120")
UNIT_TIMEOUT_S = 1800
#: A label names an archived netlist file and part of a unit key.
LABEL = re.compile(r"[A-Za-z0-9_.-]+")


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
    # The directive is a whole line, and the campaign's is the last: a netlist
    # comment may mention it, and cutting there would drop the saves and clocks.
    preamble = full[:full.rindex("\n.control\n")]
    lines = [f"* por_reset sweep probe {key}", *preamble.splitlines()[1:],
             ".control", *control(vc),
             *[f"let recoveries_{i} = const.rec{i}" for i in range(len(run.RECOVERY))],
             f"print {' '.join(f'recoveries_{i}' for i in range(len(run.RECOVERY)))}",
             ]
    # As in run.deck: klt reports can omit the stdout digest, so the completion
    # line binds the transcript to every input of the deck that printed it.
    fingerprint = hashlib.sha256("\n".join(lines).encode()).hexdigest()
    lines += [f"echo sweep_probe_complete {key} {fingerprint}", ".endc", ".end", ""]
    return "\n".join(lines)


def load(netlists: dict[str, Path]) -> dict[str, tuple[Path, bytes]]:
    """Label -> (path, bytes) of the export and each candidate. Each file is
    read once, so the bytes that generate the decks are the bytes archived."""
    return {label: (path, path.read_bytes()) for label, path in {"export": run.NETLIST, **netlists}.items()}


def decks(sources: dict[str, tuple[Path, bytes]], points) -> dict[str, tuple[str, str, str]]:
    """Unit key -> (netlist label, point, deck text)."""
    out = {}
    for label, (_, data) in sources.items():
        netlist = data.decode()
        for name in points:
            key = f"sweep_{name}_{label}"
            out[key] = (label, name, deck(name, netlist, key))
    return out


def submit(directory: Path, netlists: dict[str, Path], points) -> int:
    (directory / "decks").mkdir(parents=True, exist_ok=False)
    entries = []
    for key, (_, _, text) in decks(load(netlists), points).items():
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
    """One verified transcript through the campaign's own scorers: the pin
    cycle, paired hysteresis (the falling trip against the bisected loaded-pin
    rising trip) and supply currents (A). A score of None is inconclusive."""
    v = campaign.parse(text)
    interval = campaign.hysteresis_interval(v)
    peaks = [v[k] for k in ("m_idd_peak_rise", "m_idd_peak_fall") if k in v]
    return {"cycle": campaign.sweep_score(v),
            "hyst": campaign.hysteresis(v),
            "within": campaign.interval_within(interval, campaign.HYS_MIN, campaign.HYS_MAX),
            "idd": v.get("m_idd"), "peak": max(peaks) if len(peaks) == 2 else None}


def verify(directory: Path, key: str, text: str, entry: dict | None) -> tuple[bytes | None, str | None]:
    """One read of the unit's stdout, and why it is not evidence for deck
    `text` under its report entry (None if it is). `table` and `record` share
    this."""
    path = directory / "artifacts" / key / "stdout.bin"
    if not path.is_file():
        return None, "no transcript"
    data = path.read_bytes()
    lines = data.decode("utf-8", errors="replace").splitlines()
    marker = next(line[5:] for line in text.splitlines() if line.startswith("echo sweep_probe_complete "))
    if entry is None:
        return data, "not in the report"
    if entry.get("deck_sha256") != hashlib.sha256(text.encode()).hexdigest():
        return data, "submitted deck differs from the one these sources generate"
    # ngspice prints the title in lower case and echoes the marker as written.
    if (entry.get("status") != "pass" or marker not in lines
            or f"Circuit: * por_reset sweep probe {key.lower()}" not in lines):
        return data, (f"status {entry.get('status')}, or a transcript that is not "
                      "the completed output of this deck")
    digest = entry.get("stdout_sha256")
    if digest and hashlib.sha256(data).hexdigest() != digest:
        return data, "transcript differs from the report's stdout digest"
    return data, None


def collect(directory: Path, expected: dict, report: dict) -> tuple[dict[str, str], dict[str, str]]:
    """Verified transcripts, and the problem of every other unit. A unit the
    report lists more than once is ambiguous, whatever the entries say."""
    units = {u["id"]: u for u in report["units"]}
    counts = Counter(u["id"] for u in report["units"])
    streams, problems = {}, {}
    for key, (_, _, text) in expected.items():
        data, problem = verify(directory, key, text, units.get(key))
        if counts[key] > 1:
            problem = f"{counts[key]} report entries for this unit"
        if problem:
            problems[key] = problem
        else:
            streams[key] = data.decode("utf-8", errors="replace")
    return streams, problems


def table(streams: dict[str, str], labels, points, rejected=()) -> list[str]:
    """One row per netlist over the verified transcripts. A unit that failed
    verification is counted as rejected, one with no transcript as missing;
    neither enters another count or extreme."""
    out = ["| Netlist | Points | Missing | Rejected | Not one release and one assertion | Release and assertion unscored "
           "| Hysteresis outside 50-150 mV | Hysteresis inconclusive or unmeasured "
           "| Hysteresis midpoint min / max (mV) | Largest released current (µA) | Largest peak current (µA) |",
           "|---|---:|---:|---:|---|---|---|---|---:|---:|---:|"]
    for label in labels:
        done = {n: scores(streams[key]) for n in points
                if (key := f"sweep_{n}_{label}") in streams}
        refused = sum(f"sweep_{n}_{label}" in rejected for n in points)
        hyst = [r["hyst"] * 1e3 for r in done.values() if r["hyst"] is not None]
        idd = [r["idd"] * 1e6 for r in done.values() if r["idd"] is not None]
        peak = [r["peak"] * 1e6 for r in done.values() if r["peak"] is not None]

        def names(field: str, score: bool | None) -> str:
            ns = [n for n, r in done.items() if r[field] is score]
            return f"{len(ns)}" + (f" ({', '.join(ns)})" if 0 < len(ns) <= 6 else "")

        out.append(f"| `{label}` | {len(points)} | {len(points) - len(done) - refused} | {refused} | {names('cycle', False)} | "
                   f"{names('cycle', None)} | {names('within', False)} | {names('within', None)} | "
                   f"{f'{min(hyst):.2f} / {max(hyst):.2f}' if hyst else 'n/a'} | "
                   f"{f'{max(idd):.2f}' if idd else 'n/a'} | {f'{max(peak):.2f}' if peak else 'n/a'} |")
    return out


def record(directory: Path, netlists: dict[str, Path], points, note: str | None) -> int:
    """Append-only: the table, every transcript, the report and the netlists."""
    record_id = directory.name
    md, bundle = HERE / "records" / f"{record_id}.md", HERE / "records" / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    report_bytes = (directory / "report.json").read_bytes()
    report = json.loads(report_bytes)
    sources = load(netlists)
    expected = decks(sources, points)
    units = {u["id"]: u for u in report["units"]}
    if len(report["units"]) != len(units) or sorted(units) != sorted(expected):
        raise SystemExit("report units differ from the decks these netlists and points generate")
    streams, problems = collect(directory, expected, report)
    for key, problem in problems.items():
        raise SystemExit(f"{key}: {problem}")
    remote = report["environment"]["remote"]
    # One member per label: candidates from different directories can share a basename.
    members = {label: (f"{label}.spice", path, data) for label, (path, data) in sources.items()}
    lines = [f"# Record {record_id}: por_reset quasi-static sweep probe (issue #83)", "",
             f"Batch job `{remote['job_id']}`, {remote['instance_type']}, pool of "
             f"{report['environment']['max_workers']}, {report['passed']} of {len(units)} decks passed in "
             f"{remote.get('elapsed_seconds')} s. Each deck runs the paired 12 V/s ramp and sweep of "
             "campaign's `full` deck with only its `trips` bench (ideal 0.75 V reference, section 1 load). Characterization only: nothing here is graded against a ratified bound.", "",
             *([note, ""] if note else []), "## Netlists", "",
             *[f"- `{label}`: SHA-256 `{hashlib.sha256(data).hexdigest()}`, archived as "
               f"`{record_id}/{member}` (from `{path.relative_to(ROOT) if path.is_relative_to(ROOT) else path.name}`)"
               for label, (member, path, data) in members.items()],
             "", "## Netlists over the probed points", "", *table(streams, sources, points), "",
             "Points: " + ", ".join(f"`{n}`" for n in points) + ". Paired hysteresis and the pin cycle are "
             "scored as the campaign scores them; an inconclusive interval straddles a limit. Released current is the average "
             "0.5 to 1.5 ms before the downward sweep; peak current is the largest over ramp, hold, "
             "sweep and bottom hold. Per-unit values are in `stdout.json.gz`."]
    bundle.mkdir(parents=True)
    (bundle / "report.json.gz").write_bytes(gzip.compress(report_bytes, mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    for member, _, data in members.values():
        (bundle / member).write_bytes(data)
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
        if not LABEL.fullmatch(label) or not file or label == "export" or label in netlists:
            parser.error(f"--netlist expects a unique NAME=FILE: {item!r}")
        netlists[label] = Path(file).resolve()
    if a.command == "submit":
        return submit(a.directory.resolve(), netlists, points)
    if a.command == "table":
        report_path = a.directory / "report.json"
        if not report_path.is_file():
            parser.error(f"no batch report at {report_path}")
        streams, problems = collect(a.directory, decks(load(netlists), points),
                                    json.loads(report_path.read_bytes()))
        rejected = {key for key, problem in problems.items() if problem != "no transcript"}
        print("\n".join(table(streams, ["export", *netlists], points, rejected)))
        for key in sorted(rejected):
            print(f"rejected {key}: {problems[key]}", file=sys.stderr)
        return 0
    return record(a.directory.resolve(), netlists, points, a.note)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
