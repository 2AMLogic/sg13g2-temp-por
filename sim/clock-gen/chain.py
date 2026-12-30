#!/usr/bin/env python3
"""One clock_gen transient run as a chain of resumed segments (issue #144).

    python3 sim/clock-gen/chain.py next OUT UID T_END_S [--backend local|batch] [--variant NAME]
    python3 sim/clock-gen/chain.py grade OUT UID

`next` runs one segment, from the last checkpoint under OUT/UID (0 s on the
first call) to T_END_S, in its own ngspice process: here, or as one `klt sim`
job. It can be called again in a later session; the chain lives in the files.
`grade` checks the chain, joins the segment waveforms and grades them with
run.check_result, the grader of an unsplit run.

UID is a unit of run.KNOWN_UNITS. The circuit, load, step, ticks and limits are
run.py's. Its variant picks the `.options` line; `--variant` picks another of
run.SOLVER_VARIANTS for one segment (a stretch the unit's own setting aborts
in). Every segment records the setting it ran with.

What carries the state across a boundary: `wrnodev` writes every node voltage
(internal and device nodes too) at the segment's last time point, and the next
segment starts from those values (`.ic` with `uic`). SOLVER integrates with
gear order 1 (backward Euler), a one-step method: it keeps no history that a
restart loses, only its step size. The supply of a segment is the unit's own
PWL, cut at the boundaries and shifted to the segment's time zero. A segment
that does not reach its end leaves no checkpoint and is not extended. The first
RESTART_SETTLE_S of a resumed segment is not joined into the waveform.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
from array import array
from bisect import bisect_right
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = _load("clock_gen_run_chain", HERE / "run.py")

SAME_INPUTS = ("netlist_sha256", "core_netlist_sha256", "load_sha256")
# A resumed run's driven nodes start off their checkpoint values and return
# within nanoseconds; a threshold crossing in that stretch is not the circuit's.
# `join` leaves it out of the waveform and records the step it saw.
RESTART_SETTLE_S = 10e-9
IC_LINE = re.compile(r"^\.ic v\((.+)\) = (\S+)$")


def unit(uid: str):
    found = next((u for u in run.KNOWN_UNITS if u.uid == uid), None)
    if found is None:
        raise SystemExit(f"unknown unit {uid!r}")
    return found


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def segments(out: Path, uid: str) -> list[dict]:
    """The finished segments, in order."""
    found = sorted((out / uid).glob("seg*/segment.json"), key=lambda p: int(p.parent.name[3:]))
    return [{**json.loads(p.read_text()), "dir": p.parent} for p in found]


def segment_supply(u, start: float, end: float) -> list[tuple[float, float]]:
    """The unit's supply PWL between `start` and `end`, at the segment's time zero."""
    points = u.supply
    inner = [(t - start, v) for t, v in points if start < t < end]
    return [(0.0, run.supply_at(points, start)), *inner, (end - start, run.supply_at(points, end))]


def timing_spans(u) -> list[tuple[str, float, float]]:
    """(window, start, end) of every stretch a segment may not cut: the steady
    windows, whose supply current is measured by one segment."""
    return [(name, lo, hi) for name, (lo, hi) in u.windows.items()]


def segment_deck(u, start: float, end: float, checkpoint: str | None, variant: str | None = None) -> str:
    """run.deck() for [start, end], resumed from `checkpoint` (wrnodev's text)."""
    if not 0 <= start < end <= u.stop + run.TIME_EPS_S:
        raise ValueError(f"segment [{start:g}, {end:g}] is not inside [0, {u.stop:g}]")
    if (checkpoint is None) != (start == 0):
        raise ValueError("a checkpoint resumes every segment but the first")
    measured = []
    for name, lo, hi in timing_spans(u):
        if start <= lo and hi <= end + run.TIME_EPS_S:
            measured.append((name, lo, hi))
        elif start < hi and lo < end:
            raise ValueError(f"segment [{start:g}, {end:g}] cuts the {name} window [{lo:g}, {hi:g}]")
    ics = [ln for ln in (checkpoint or "").splitlines() if ln.startswith(".ic ")]
    if checkpoint is not None and not all(IC_LINE.match(ln) for ln in ics or [""]):
        raise ValueError("the checkpoint holds no readable .ic lines")
    pwl = " ".join(f"{t:.12g} {v:.12g}" for t, v in segment_supply(u, start, end))
    ticks = {name for name, _, _ in measured}
    lines = []
    solver = None if variant is None else run.SOLVER_VARIANTS[variant]
    for line in run.deck(u, f"{u.uid}.raw", solver=solver).splitlines():
        if line.startswith("Vdd vdd 0 PWL("):
            line = f"Vdd vdd 0 PWL({pwl})"
        elif line.startswith(("Vtick", "Rtick")):
            name = line.split()[0][len("Vtick"):]
            if name not in ticks:
                continue
            if line.startswith("V"):
                fields = line.split()
                delay = u.windows[name][1] - run.TIMING_S - start
                fields[5] = f"{delay:.12g}"   # PULSE's delay
                line = " ".join(fields)
        elif line == ".control":
            lines += ics
        elif line.startswith("tran "):
            line = f"tran {u.tmax:g} {end - start:.12g} 0 {u.tmax:g} uic"
        elif line.startswith("meas "):
            continue
        elif line.startswith("write "):
            # one segment holds one window; its means are m_idd, m_ild
            lines += [f"meas tran m_{kind} AVG i({source}) from={lo - start:.12g} to={hi - start:.12g}"
                      for _, lo, hi in measured[-1:] for kind, source in (("idd", "vdd"), ("ild", "vld"))]
            lines += [line, f"wrnodev {u.uid}.ic"]
            continue
        lines.append(line)
    return "\n".join(lines) + "\n"


def run_here(directory: Path, deck_name: str, timeout_s: float) -> dict:
    t0 = time.monotonic()
    with (directory / "stdout.txt").open("w") as so, (directory / "stderr.txt").open("w") as se:
        try:
            code = subprocess.call(["ngspice", "-b", deck_name], cwd=directory, stdout=so, stderr=se,
                                   timeout=timeout_s)
        except subprocess.TimeoutExpired:
            se.write(f"\nngspice was killed at the {timeout_s:g} s timeout\n")
            code = 124
    return {"backend": "local", "exit": code, "wall_s": time.monotonic() - t0,
            "ngspice_version": run.ngspice_version(), "pdk_version": run.pdk_version()}


def run_fleet(directory: Path, uid: str, deck_name: str) -> dict:
    """One klt sim job. A report already in `directory` is collected, not resubmitted."""
    run.write_json(directory / "request.json", {
        "backend": "batch", "models": {"pdk": "ihp-sg13g2"}, "options": {"max_workers": 1},
        "decks": [{"id": uid, "deck": deck_name, "outputs": [f"{uid}.raw", f"{uid}.ic"],
                   "timeout_s": run.UNIT_TIMEOUT_S}]})
    existing = directory / "report.json"
    found = json.loads(existing.read_text()).get("units") if existing.is_file() else None
    if not (found and found[0].get("deck_sha256") == sha(directory / deck_name)):
        # klt may die without writing a report; an older one must not stand in for it
        existing.unlink(missing_ok=True)
        command = ["klt", "sim", str(directory / "request.json"), "--backend", "batch",
                   "--wait-for-capacity", run.CAPACITY_WAIT_S, "-o", str(directory / "artifacts"),
                   "--report-out", str(directory / "report.json"), "--format", "json"]
        with (directory / "klt.stdout").open("w") as so, (directory / "klt.stderr").open("w") as se:
            subprocess.call(command, stdout=so, stderr=se)
    if not existing.is_file():
        raise SystemExit(f"klt sim wrote no report; see {directory}/klt.stderr (klt sim --attach can recover a job)")
    report = json.loads(existing.read_text())
    entry = next((e for e in report.get("units", []) if e.get("id") == uid), None)
    if entry is None:
        raise SystemExit(f"no unit returned: {(report.get('error') or {}).get('message')}")
    artifacts = directory / "artifacts" / uid
    digests = entry.get("output_sha256") or {}
    for reported, filename, name, digest in (
            *[(entry.get(k), f"{k}.bin", f"{k}.txt", entry.get(f"{k}_sha256")) for k in ("stdout", "stderr")],
            *[(o, Path(o).name, Path(o).name, digests.get(Path(o).name)) for o in entry.get("outputs") or []]):
        path = run.artifact_path(artifacts, reported, filename)
        if digest not in (None, sha(path)):
            raise SystemExit(f"{uid}/{filename} does not match the fleet report's digest")
        (directory / name).unlink(missing_ok=True)
        os.link(path, directory / name)     # one copy on disk
    remote = (report.get("environment") or {}).get("remote") or {}
    worker = remote.get("worker_environment") or {}
    return {"backend": "batch", "exit": 124 if entry.get("timed_out") else entry.get("exit_code"),
            "wall_s": entry.get("duration_s"), "job_id": remote.get("job_id"),
            "instance_type": remote.get("instance_type"), "ngspice_version": entry.get("engine_version"),
            "pdk_version": ((worker.get("pdk") or {}).get("install") or {}).get("version")}


def advance(out: Path, uid: str, end: float, backend: str, variant: str | None = None) -> int:
    u = unit(uid)
    done = segments(out, uid)
    start = done[-1]["end_s"] if done else 0.0
    checkpoint = (done[-1]["dir"] / f"{uid}.ic").read_text() if done else None
    text = segment_deck(u, start, end, checkpoint, variant)
    directory = out / uid / f"seg{len(done)}"
    deck_name = f"{uid}.spice"
    pending = (backend == "batch" and (directory / "report.json").is_file() and not (directory / "failed.json").is_file()
               and (directory / deck_name).is_file() and (directory / deck_name).read_text() == text)
    if directory.exists() and not pending:     # an attempt that left no checkpoint is kept beside the chain
        directory.rename(directory.with_name(f"failed-{directory.name}-{time.time_ns()}"))
    directory.mkdir(parents=True, exist_ok=True)
    (directory / deck_name).write_text(text)
    inputs = run.run_inputs(u, run.netlist_text(u))
    ran = (run_fleet(directory, uid, deck_name) if backend == "batch"
           else run_here(directory, deck_name, run.UNIT_TIMEOUT_S))
    stdout = (directory / "stdout.txt").read_text(errors="replace") if (directory / "stdout.txt").is_file() else ""
    stderr = (directory / "stderr.txt").read_text(errors="replace") if (directory / "stderr.txt").is_file() else ""
    raw, ic = directory / f"{uid}.raw", directory / f"{uid}.ic"
    tlast = run.printed(stdout, "tlast")
    record = {
        "uid": uid, "start_s": start, "end_s": end, **ran,
        **{k: inputs[k] for k in ("netlist_sha256", "core_netlist_sha256", "load_sha256")},
        "solver": run.solver_of(directory / deck_name), "deck_sha256": sha(directory / deck_name),
        "from_checkpoint_sha256": hashlib.sha256(checkpoint.encode()).hexdigest() if checkpoint else None,
        "points": run.printed(stdout, "n"), "tlast_s": tlast, **run.parse_measurements(stdout),
    }
    complete = (ran["exit"] == 0 and raw.is_file() and ic.is_file() and tlast is not None
                and tlast >= end - start - 1e-9 and "aborted" not in stderr.lower()
                and not run.identity_problems(uid, stdout, raw))
    if not complete:
        record["message"] = run.solver_message(stderr)
        progress = re.findall(r"Reference value :\s*(-?[0-9.e+-]+)", stdout + stderr)
        record["last_reported_s"] = start + float(progress[-2]) if len(progress) > 1 else None
        run.write_json(directory / "failed.json", record)
        print(f"segment did NOT complete: exit {ran['exit']}: {record['message']}")
        return 1
    record.update(raw_sha256=sha(raw), checkpoint_sha256=sha(ic))
    run.write_json(directory / "segment.json", record)
    print(f"segment [{start:g}, {end:g}] s done in {ran['wall_s']:.0f} s, {record['points']:.0f} points")
    return 0


def chain_problems(u, chain: list[dict]) -> list[str]:
    """Why these segments are not one transient of the unit."""
    if not chain:
        return ["no finished segment"]
    problems = []
    previous_end, previous_checkpoint = 0.0, None
    for n, s in enumerate(chain):
        if s["start_s"] != previous_end:
            problems.append(f"segment {n} starts at {s['start_s']:g} s, not at {previous_end:g} s")
        if s["from_checkpoint_sha256"] != previous_checkpoint:
            problems.append(f"segment {n} was not resumed from the checkpoint before it")
        for key in SAME_INPUTS:
            if s[key] != chain[0][key]:
                problems.append(f"segment {n} has another {key}")
        for name, key in ((f"{u.uid}.raw", "raw_sha256"), (f"{u.uid}.ic", "checkpoint_sha256"),
                          (f"{u.uid}.spice", "deck_sha256")):
            if not (s["dir"] / name).is_file() or sha(s["dir"] / name) != s[key]:
                problems.append(f"segment {n}: {name} is not the file that was run")
        previous_end, previous_checkpoint = s["end_s"], s["checkpoint_sha256"]
    if previous_end < u.stop - run.TIME_EPS_S:
        problems.append(f"did not reach the stop time {u.stop:.6g} s: chain ends at {previous_end:g} s")
    return problems


def join(chain: list[dict], uid: str, destination: Path) -> list[dict]:
    """Write the segments as one raw file, and return each boundary's carry."""
    names, total, boundaries = None, array("d"), []
    for s in chain:
        found, values, nvar = run.read_raw(s["dir"] / f"{uid}.raw", title=f"* clock_gen {uid}")
        if names is None:
            names = found
        elif found != names:
            raise ValueError(f"{s['dir']}: other saved vectors")
        for k in range(0, len(values), nvar):
            values[k] += s["start_s"]
        first = 0
        if total:
            times = values[0::nvar]
            raw_first = bisect_right(times, total[-nvar])
            first = bisect_right(times, max(total[-nvar], s["start_s"] + RESTART_SETTLE_S))
            # the first new sample against the last one before the boundary
            boundaries.append({"at_s": s["start_s"], "first_sample_after_s": times[first] - s["start_s"],
                               **{key: {n: values[k * nvar + i] - total[i - nvar]
                                        for i, n in enumerate(names) if n.startswith("v(")}
                                  for key, k in (("restart_step_v", raw_first), ("step_v", first))}})
        total.extend(values[first * nvar:])
    header = (f"Title: * clock_gen {uid}\nPlotname: Transient Analysis\nFlags: real\n"
              f"No. Variables: {len(names)}\nNo. Points: {len(total) // len(names)}\nVariables:\n"
              + "".join(f"\t{i}\t{n}\t{'time' if not i else 'voltage'}\n" for i, n in enumerate(names))
              + "Binary:\n")
    destination.write_bytes(header.encode() + total.tobytes())
    return boundaries


def grade(out: Path, uid: str) -> dict:
    u = unit(uid)
    chain = segments(out, uid)
    problems = chain_problems(u, chain)
    measured = {k: s[k] for s in chain for k in ("m_idd", "m_ild") if k in s}
    result = {
        "uid": uid, "wave": u.wave, "step": u.step, "variant": u.variant, "corner": u.corner,
        "temperature_c": u.temp, "vdd": u.vdd, "hold_s": u.hold_s, "timing_span_s": run.TIMING_S,
        "exit": 0, "completed": not problems, "problems": problems, **measured,
        "wall_s": sum(s["wall_s"] for s in chain), "tlast": chain[-1]["end_s"] if chain else None,
    }
    raw = out / uid / f"{uid}.joined.raw"
    boundaries = []
    if not problems:
        boundaries = join(chain, uid, raw)
        values = run.read_raw(raw)
        result.update(points=len(values[1]) // values[2], tlast=values[1][-values[2]])
    verdict = run.check_result(result, raw)
    graded = {**result, **verdict, "boundaries": boundaries,
              "segments": [{k: v for k, v in s.items() if k != "dir"} for s in chain]}
    run.write_json(out / uid / "graded.json", graded)
    return graded


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("next", "grade"))
    parser.add_argument("out", type=Path)
    parser.add_argument("uid")
    parser.add_argument("end", type=float, nargs="?")
    parser.add_argument("--backend", choices=("local", "batch"), default="batch")
    parser.add_argument("--variant", choices=tuple(run.SOLVER_VARIANTS))
    args = parser.parse_args(argv)
    out = args.out.resolve()
    if args.command == "next":
        if args.end is None:
            parser.error("next needs T_END_S")
        if args.backend == "local" and "PDK_ROOT" not in os.environ:
            parser.error("PDK_ROOT is not set")
        return advance(out, args.uid, args.end, args.backend, args.variant)
    graded = grade(out, args.uid)
    print(run.summary(graded))
    return 0 if graded["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
