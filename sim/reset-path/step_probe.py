#!/usr/bin/env python3
"""Where the released-to-low-rail step stops asserting in time (issue #83).

    python3 sim/reset-path/step_probe.py submit OUT/ID
    python3 sim/reset-path/step_probe.py summary OUT/ID
    python3 sim/reset-path/step_probe.py record OUT/ID [--netlist NAME=FILE ...]

At each point of POINTS one deck starts from the released state and runs
the 1 µs dip with its recovery, the 3 µs fault at 0.60 V, and then four
released-to-step holds of 100 µs, to 0.40, 0.45, 0.50 and 0.55 V, each
followed by a fast recovery and a settling hold. It reports, per step, the
time from the start of the fall to `RST_N <= 0.20 V`, the loaded pin at the
3 µs deadline and the highest pin after it, and, through the 0.40 V step,
the comparator, filter and output nodes at fixed delays. The deck uses
run.py's ideal reference, section 1 load and retry ladder, and reads the
committed export. The full campaign scores rows 4a to 4c; this probe
locates the lowest tested step that still supports valid low.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

import run  # noqa: E402

#: point name -> what it bounds on the committed export's records.
POINTS = {
    "bcs_m40_108": "fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point",
    "tt_27_120": "typical point",
    "tt_m40_120": "the step takes 3.5 µs",
    "ss_m40_120": "the step never asserts within 12 µs",
    "fs_m40_120": "the step takes 29 µs on the fleet",
    "wcs_m40_120": "joint slow corner: the step never asserts",
    "ss_27_120": "the step takes 3.9 to 4.4 µs",
    "res_wcs_27_120": "the step takes 3.3 to 3.5 µs at typical MOS",
}
STEPS = (0.40, 0.45, 0.50, 0.55)
NODES = ("vsense", "oa", "na", "tail", "nb", "cmp_b", "cmp", "flt", "rst_i")
DELAYS_US = (0.125, 0.5, 1.0, 2.0, 3.125, 5.0, 10.0, 30.0, 80.0)
SETTLE_S = 200e-6            # released hold before each event
HOLD_S = 100e-6              # each step's hold at its level
AFTER_S = 6e-6               # traced past the end of each recovery edge
FINE_S = 10e-9               # largest step inside every traced window
UNIT_TIMEOUT_S = 3300


def parse_point(name: str) -> tuple[str, int, float]:
    corner, temp, supply = name.rsplit("_", 2)
    return corner, int(temp.replace("m", "-")), int(supply) / 100


def uid(name: str) -> str:
    return f"step_{name}"


def step_name(level: float) -> str:
    return f"step{round(level * 100)}"


def events() -> list[tuple[str, float, float]]:
    """(name, bottom, bottom hold) in order: dip, fault, then the steps."""
    return [("dip", run.IMMUNITY_V, run.REJECT_S), ("fault", run.IMMUNITY_V, run.FAULT_S),
            *[(step_name(level), level, HOLD_S) for level in STEPS]]


def wave(vc: float) -> tuple[run.Wave, dict[str, tuple[float, float]], dict[str, dict[str, float]]]:
    """Ramp, released hold, then each event; the traced windows and their edge times."""
    w = run.Wave()
    w.to(vc, rate=run.RATE_100US, name="ramp")
    w.hold(SETTLE_S)
    windows, marks = {}, {}
    for name, level, hold in events():
        w.to(level, edge=run.EDGE_S, name=f"fall_{name}")
        w.hold(hold)
        w.to(vc, edge=run.EDGE_S, name=f"rise_{name}")
        fall, rise = w.marks[f"fall_{name}"], w.marks[f"rise_{name}"]
        windows[name] = (fall[0] - run.PAD_S, rise[1] + AFTER_S)
        marks[name] = {"fall": fall[0], "fall_end": fall[1], "rise": rise[0], "rise_end": rise[1]}
        w.hold(SETTLE_S)
    return w, windows, marks


def clock(windows: dict[str, tuple[float, float]]) -> list[str]:
    points = [(0.0, 0.0)]
    for start, stop in windows.values():
        points += [(start - 2 * FINE_S, 0.0), (start - FINE_S, 1.0),
                   (stop + FINE_S, 1.0), (stop + 2 * FINE_S, 0.0)]
    return [run.pwl("windows", points), "Bclock_en clock_en 0 V = v(windows)",
            "Aclock clock_en tick step_clock", "Rtick tick 0 1k",
            f".model step_clock triangle(cntl_array=[0 1] freq_array=[1 {run._f(1.01 / FINE_S)}])"]


def control(vc: float) -> list[str]:
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    w, windows, marks = wave(vc)
    lines = [*[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in run.OSDI],
             "set num_threads=1", "set numdgt=12", "set measureprec=12",
             *[f"let const.rec{i} = 0" for i in range(len(run.RECOVERY))],
             "alter vl = 0", "alter vb = 0", "alter vd = 1",
             *run.transient(run._f(run.DIP_MAX_STEP_S), w.t)]
    for name, (start, stop) in windows.items():
        lines += run.max_step(f"m_{name}_step", start, stop)
    for name, m in marks.items():
        a, resume = m["fall"], m["rise"]
        # The dip's margin runs through its 10 µs recovery, as row 4a reads it.
        window = f"FROM={run._f(a)} TO={run._f(m['rise_end'] + (run.AFTER_REJECT_S if name == 'dip' else 0))}"
        pin_window = f"FROM={run._f(a)} TO={run._f(resume)}"
        lines += [f"meas tran m_{name}_flt_min MIN v(xdut.flt) {window}",
                  f"meas tran m_{name}_pin_min MIN v(rst_n) {pin_window}",
                  f"meas tran m_{name}_pin_max MAX v(rst_n) {pin_window}",
                  f"let m_{name}_cmp_fall = -1", f"let m_{name}_cmp_rise = -1",
                  f"let margin_{name} = v(xdut.cmp) - 0.5 * v(vdd)",
                  f"meas tran m_{name}_cmp_fall WHEN margin_{name}=0 FALL=1 {window}",
                  f"meas tran m_{name}_cmp_rise WHEN margin_{name}=0 RISE=1 {window}",
                  "let pin_margin = v(rst_n) - 0.5 * v(vdd)",
                  f"meas tran m_{name}_margin MIN pin_margin {window}"]
        if not name.startswith("step"):
            continue
        level = int(name[4:]) / 100
        deadline = overdrive_entry(vc, level, a) + run.DEADLINE_S
        lines += [f"let m_{name}_low = -1",
                  f"meas tran m_{name}_low WHEN v(rst_n)={run.VALID_LOW_V} FALL=1 {pin_window}",
                  f"let since_{name} = time - {run._f(deadline)}",
                  f"meas tran m_{name}_at_deadline FIND v(rst_n) WHEN since_{name}=0 RISE=1",
                  f"let hold_{name} = (time lt {run._f(deadline)}) * m_{name}_at_deadline "
                  f"+ (time ge {run._f(deadline)}) * v(rst_n)",
                  f"meas tran m_{name}_max_after MAX hold_{name} {pin_window}"]
        if name == step40():
            for delay in DELAYS_US:
                at = run._f(a + delay * 1e-6)
                lines.append(f"meas tran m_at{tag(delay)}_vdd FIND v(vdd) AT={at}")
                lines += [f"meas tran m_at{tag(delay)}_{n} FIND v(xdut.{n}) AT={at}" for n in NODES]
                lines.append(f"meas tran m_at{tag(delay)}_pin FIND v(rst_n) AT={at}")
    return lines


def step40() -> str:
    return step_name(STEPS[0])


def overdrive_entry(vc: float, level: float, fall: float) -> float:
    """The campaign's deadline origin on this edge: the crossing of 0.85 V, the
    nominal falling trip less 50 mV (the measured trips move it by under 5 ns)."""
    edge = (vc - level) / 0.8 * run.EDGE_S
    return fall + (vc - 0.85) / (vc - level) * edge


def tag(delay: float) -> str:
    return str(delay).replace(".", "p")


def deck(name: str, netlist: str) -> str:
    corner, temp, vc = parse_point(name)
    c = resolve_corners([corner])[0]
    sections = dict(zip(FAMILIES, c.sections))
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    w, windows, _ = wave(vc)
    vectors = ["v(vdd)", "v(rst_n)", "v(clock_en)", *[f"v(xdut.{n})" for n in NODES]]
    body = [run.pwl("pdip", w.points) if line.startswith("Vpdip ") else line
            for line in run.body("full", vc, netlist=netlist).splitlines()]
    lines = [f"* por_reset step probe {uid(name)}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in run.FAMILY_LIBS.items()],
             f".temp {temp}", *body, ".save " + " ".join(vectors), *clock(windows),
             ".control", *control(vc),
             *[f"print m_{n}_step" for n in windows],
             *[f"let recoveries_{i} = const.rec{i}" for i in range(len(run.RECOVERY))],
             f"print {' '.join(f'recoveries_{i}' for i in range(len(run.RECOVERY)))}",
             ".endc", ".end", ""]
    return "\n".join(lines)


def submit(directory: Path, netlists: dict[str, Path] = ()) -> int:
    """One deck per point and netlist: the export alone by default, or each
    named candidate beside it (`--netlist NAME=FILE`, repeated)."""
    (directory / "decks").mkdir(parents=True, exist_ok=False)
    sources = {"export": run.NETLIST, **netlists} if netlists else {"export": run.NETLIST}
    entries = []
    for label, path in sources.items():
        netlist = path.read_text()
        for name in POINTS:
            key = uid(name) if label == "export" else f"{uid(name)}_{label}"
            (directory / "decks" / f"{key}.spice").write_text(deck(name, netlist).replace(
                f"* por_reset step probe {uid(name)}", f"* por_reset step probe {key}"))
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


def value(text: str, key: str) -> float | None:
    hits = re.findall(rf"^{re.escape(key)}\s*=\s*(-?\d+(?:\.\d+)?(?:e[-+]?\d+)?)", text, re.M)
    try:
        return float(hits[-1]) if hits else None
    except ValueError:
        return None


def fmt(x, scale=1.0, digits=3, unit=""):
    return "n/a" if x is None else f"{x * scale:.{digits}f}{unit}"


def summary(directory: Path) -> int:
    """One block per unit from its stdout transcript."""
    for path in sorted(directory.glob("artifacts/*/stdout.bin")):
        text = path.read_text()
        stem = path.parent.name.removeprefix("step_")
        # A candidate deck is named after its point and its netlist's label.
        name = next(p for p in sorted(POINTS, key=len, reverse=True) if stem == p or stem.startswith(p + "_"))
        label = stem[len(name):]
        label = f" (`{label.removeprefix('_')}`)" if label else ""
        vc = parse_point(name)[2]
        _, _, marks = wave(vc)
        print(f"### {name}{label}\n\n{POINTS.get(name, '')}.\n")
        if "m_step40_low" not in text and "m_step40_at_deadline" not in text:
            print("No transcript.\n")
            continue
        fall = {event: marks[event]["fall"] for event in marks}
        for event in ("dip", "fault"):
            crossings = [value(text, f"m_{event}_cmp_{edge}") for edge in ("fall", "rise")]
            crossings = [None if t is None or t < 0 else (t - fall[event]) * 1e6 for t in crossings]
            print(f"- **{event}**: `flt` minimum {fmt(value(text, f'm_{event}_flt_min'), digits=3)} V; "
                  f"pin minimum {fmt(value(text, f'm_{event}_pin_min'), digits=3)} V, "
                  f"maximum {fmt(value(text, f'm_{event}_pin_max'), digits=3)} V; "
                  f"`cmp` crosses half-rail at {fmt(crossings[0])} µs and "
                  f"{fmt(crossings[1])} µs from the fall; "
                  f"smallest pin margin above half-rail {fmt(value(text, f'm_{event}_margin'), digits=3)} V; "
                  f"largest step {fmt(value(text, f'm_{event}_step'), 1e9, 2, ' ns')}.")
        print("\n| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |")
        print("|---|---:|---:|---:|---:|---:|")
        for level in STEPS:
            key = step_name(level)
            low = value(text, f"m_{key}_low")
            entry = overdrive_entry(vc, level, marks[key]["fall"])
            print(f"| {level:.2f} V | {fmt(None if low is None or low < 0 else low - entry, 1e6)} µs | "
                  f"{fmt(value(text, f'm_{key}_at_deadline'), digits=4)} V | "
                  f"{fmt(value(text, f'm_{key}_max_after'), digits=4)} V | "
                  f"{fmt(value(text, f'm_{key}_pin_min'), digits=4)} V | "
                  f"{fmt(value(text, f'm_{key}_step'), 1e9, 2, ' ns')} |")
        print("\n| Delay after the 0.40 V fall | VDD | " + " | ".join(f"`{n}`" for n in NODES) + " | pin |")
        print("|---|---|" + "---|" * (len(NODES) + 1))
        for delay in DELAYS_US:
            cells = [fmt(value(text, f"m_at{tag(delay)}_{n}"), digits=4) for n in ("vdd", *NODES, "pin")]
            print(f"| {delay:g} µs | " + " | ".join(cells) + " |")
        print()
    return 0


def record(directory: Path, record_id: str, netlists: dict[str, Path] = {}) -> int:
    """Append-only record of a finished probe: the summary tables, every deck's
    transcript, the klt report and each probed netlist's SHA-256."""
    import gzip
    import hashlib
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    report = json.loads((directory / "report.json").read_text())
    units = {u["id"]: u for u in report["units"]}
    sources = {"export": run.NETLIST, **netlists}
    lines = [f"# Record {record_id}: por_reset released-to-step probe (issue #83)", "",
             f"Probe of `design/por_reset.spice` and {len(netlists)} candidate(s) on the batch "
             f"fleet: job `{report['environment']['remote']['job_id']}`, "
             f"{report['environment']['remote']['instance_type']}, pool of {report['environment']['max_workers']}, "
             f"{report['passed']} of {len(units)} decks passed in "
             f"{report['environment']['remote'].get('elapsed_seconds')} s. Each deck starts released "
             "and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of "
             "100 µs, with the committed export or a candidate subcircuit. Characterization only: "
             "nothing here is graded against a ratified bound, and the full campaign (`run.py`) "
             "scores rows 4a to 4c with its own deadlines.", "",
             "## Netlists", ""]
    for label, path in sources.items():
        lines.append(f"- `{label}`: SHA-256 `{hashlib.sha256(path.read_bytes()).hexdigest()}`"
                     + (f" (`{path.name}`)" if label != "export" else " (`design/por_reset.spice`)"))
    lines += ["", "## Method", "",
              "- Each step's time runs from overdrive entry, the crossing of 0.85 V (the nominal "
              "falling trip less 50 mV) on the falling edge, to `RST_N <= 0.20 V`; the deadline column "
              "reads the pin 3 µs after that entry, and the next column the highest pin from there to "
              "the recovery. The campaign scores the same way with each unit's own measured trip.",
              "- The node table reads the supply, the divider, the comparator's internal nodes, the "
              "filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.",
              "- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the "
              "reference is ideal at 0.75 V. Every traced window holds a largest step of 10 ns.", ""]
    lines += summary_lines(directory)
    text = "\n".join(lines) + "\n"
    bundle.mkdir(parents=True)
    files = {"report.json.gz": gzip.compress((directory / "report.json").read_bytes(), mtime=0),
             "stdout.json.gz": gzip.compress(json.dumps(
                 {p.parent.name: p.read_text() for p in sorted(directory.glob("artifacts/*/stdout.bin"))},
                 sort_keys=True).encode(), mtime=0)}
    for label, path in netlists.items():
        files[path.name] = path.read_bytes()
    for name, data in files.items():
        (bundle / name).write_bytes(data)
    md.write_text(text)
    print(f"wrote records/{record_id}.md and records/{record_id}/ ({len(files)} files)")
    return 0


def summary_lines(directory: Path) -> list[str]:
    out = io.StringIO()
    stdout, sys.stdout = sys.stdout, out
    try:
        summary(directory)
    finally:
        sys.stdout = stdout
    return out.getvalue().rstrip("\n").splitlines()


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="step_probe.py", allow_abbrev=False)
    parser.add_argument("command", choices=("submit", "summary", "record"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("record_id", nargs="?", help="the record `record` writes")
    parser.add_argument("--netlist", action="append", default=[], metavar="NAME=FILE",
                        help="a candidate subcircuit to probe beside the export, at every point")
    a = parser.parse_args(argv)
    if a.command == "record":
        candidates = {}
        for item in a.netlist:
            label, _, file = item.partition("=")
            candidates[label] = Path(file)
        return record(a.directory.resolve(), a.record_id, candidates)
    if a.command == "submit":
        candidates = {}
        for item in a.netlist:
            label, _, file = item.partition("=")
            if not label or not file or label == "export" or not re.fullmatch(r"\w+", label):
                parser.error(f"--netlist expects NAME=FILE with a plain NAME: {item!r}")
            candidates[label] = Path(file)
        return submit(a.directory.resolve(), candidates)
    return summary(a.directory)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
