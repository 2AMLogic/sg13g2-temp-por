#!/usr/bin/env python3
"""Where the released-to-low-rail step stops asserting in time (issue #83).

    python3 sim/reset-path/step_probe.py submit OUT/ID
    python3 sim/reset-path/step_probe.py summary OUT/ID
    python3 sim/reset-path/step_probe.py record OUT/ID [RECORD_ID] [--netlist NAME=FILE ...]

`--wide` probes WIDE_POINTS instead, `--binding` BINDING_POINTS and `--all`
every point of the full campaign (every command). `table OUT/ID --netlist ...`
prints one row per netlist, and `record --compact` records that table.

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
import functools
import gzip
import hashlib
import json
import re
import subprocess
import sys
from collections.abc import Iterable
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

import grid  # noqa: E402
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
#: The --wide set, in place of POINTS: where a rail-referenced clamp on the
#: filter node is most likely to fail, the 1.32 V dip (largest coupled step)
#: and the 1.08 V step. The order is the recorded jobs' order. The captions
#: name the corner only: a record also holds candidates, so a measured claim
#: belongs in its tables.
WIDE_POINTS = {
    "bcs_m40_108": "all families best case, −40 °C, 1.08 V",
    "tt_27_120": "typical point, 27 °C, 1.20 V",
    "wcs_m40_120": "all families worst case, −40 °C, 1.20 V",
    "wcs_m40_132": "all families worst case, −40 °C, 1.32 V",
    "wcs_m40_108": "all families worst case, −40 °C, 1.08 V",
    "ss_m40_120": "slow MOS, −40 °C, 1.20 V",
    "ss_m40_132": "slow MOS, −40 °C, 1.32 V",
    "fs_m40_120": "fast NMOS, slow PMOS, −40 °C, 1.20 V",
    "fs_125_132": "fast NMOS, slow PMOS, 125 °C, 1.32 V",
    "ff_125_132": "fast MOS, 125 °C, 1.32 V",
    "bcs_125_132": "all families best case, 125 °C, 1.32 V",
    "res_bcs_125_132": "resistor and capacitor best case, 125 °C, 1.32 V",
    "res_bcs_m40_132": "resistor and capacitor best case, −40 °C, 1.32 V",
    "tt_27_132": "typical, 27 °C, 1.32 V",
    "res_wcs_125_132": "resistor and capacitor worst case, 125 °C, 1.32 V",
    "sf_125_132": "slow NMOS, fast PMOS, 125 °C, 1.32 V",
}
#: The --binding set: WIDE_POINTS and the three points where the first
#: netlist to pass all of them failed the dip on the 99-point run.
BINDING_POINTS = {
    **WIDE_POINTS,
    "res_bcs_m40_108": "resistor and capacitor best case, −40 °C, 1.08 V",
    "res_bcs_m40_120": "resistor and capacitor best case, −40 °C, 1.20 V",
    "res_bcs_27_108": "resistor and capacitor best case, 27 °C, 1.08 V",
}
#: The --all set: the points of the campaign's `full` units.
ALL_POINTS = {u.uid.removeprefix("full_"): "one of the full campaign's points"
              for u in run.units() if u.variant == "full"}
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
        # The dip's margin runs through its 10 µs recovery, as row 4a reads it,
        # so the fine clock and the step check must reach that far too.
        after = max(AFTER_S, run.AFTER_REJECT_S) if name == "dip" else AFTER_S
        windows[name] = (fall[0] - run.PAD_S, rise[1] + after)
        marks[name] = {"fall": fall[0], "fall_end": fall[1], "rise": rise[0], "rise_end": rise[1]}
        w.hold(SETTLE_S)
    return w, windows, marks


def control(vc: float, trip: float) -> list[str]:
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
        window = f"FROM={run._f(a)} TO={run._f(windows[name][1] if name == 'dip' else m['rise_end'])}"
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
        deadline = overdrive_entry(vc, level, trip, m) + run.DEADLINE_S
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


def overdrive_entry(vc: float, level: float, trip: float, m: dict[str, float]) -> float:
    """The campaign's deadline origin on this edge: the crossing of the
    sample's falling trip less 50 mV, interpolated on the generated fall."""
    vod = trip - run.OVERDRIVE_V
    return m["fall"] + (vc - vod) / (vc - level) * (m["fall_end"] - m["fall"])


@functools.lru_cache(maxsize=None)
def sample_trip(name: str) -> float:
    """The falling trip the committed export's campaign measured for this
    point. A candidate netlist has none of its own and is timed with it too."""
    latest, _ = grid.merged(hashlib.sha256(run.NETLIST.read_bytes()).hexdigest())
    trip = latest.get(f"full_{name}", {}).get("m_vfall")
    if trip is None:
        raise SystemExit(f"no measured falling trip for full_{name} on this export")
    return trip


def tag(delay: float) -> str:
    return str(delay).replace(".", "p")


def deck(name: str, netlist: str, key: str | None = None) -> str:
    key = key or uid(name)
    corner, temp, vc = parse_point(name)
    c = resolve_corners([corner])[0]
    sections = dict(zip(FAMILIES, c.sections))
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    w, windows, _ = wave(vc)
    vectors = ["v(vdd)", "v(rst_n)", "v(clock_en)", *[f"v(xdut.{n})" for n in NODES]]
    body = [run.pwl("pdip", w.points) if line.startswith("Vpdip ") else line
            for line in run.body("full", vc, netlist=netlist).splitlines()]
    lines = [f"* por_reset step probe {key}",
             *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in run.FAMILY_LIBS.items()],
             f".temp {temp}", *body, ".save " + " ".join(vectors), *run.breakpoint_clock(windows.values(), FINE_S, "v(windows)", "step_clock"),
             ".control", *control(vc, sample_trip(name)),
             *[f"print m_{n}_step" for n in windows],
             *[f"let recoveries_{i} = const.rec{i}" for i in range(len(run.RECOVERY))],
             f"print {' '.join(f'recoveries_{i}' for i in range(len(run.RECOVERY)))}",
             f"echo step_probe_complete {key}",
             ".endc", ".end", ""]
    return "\n".join(lines)


def unit_key(name: str, label: str) -> str:
    return uid(name) if label == "export" else f"{uid(name)}_{label}"


def submit(directory: Path, netlists: dict[str, Path] = (), points: dict[str, str] = POINTS) -> int:
    """One deck per point and netlist: the export alone by default, or each
    named candidate beside it (`--netlist NAME=FILE`, repeated)."""
    (directory / "decks").mkdir(parents=True, exist_ok=False)
    sources = {"export": run.NETLIST, **netlists} if netlists else {"export": run.NETLIST}
    entries = []
    for label, path in sources.items():
        netlist = path.read_text()
        for name in points:
            key = unit_key(name, label)
            (directory / "decks" / f"{key}.spice").write_text(deck(name, netlist, key))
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
    """The last reading of `key`. LF, CRLF and a bare CR all end a line, as
    they do when the transcript is read from disk in text mode."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    hits = re.findall(rf"^{re.escape(key)}\s*=\s*(-?\d+(?:\.\d+)?(?:e[-+]?\d+)?)", text, re.M)
    try:
        return float(hits[-1]) if hits else None
    except ValueError:
        return None


def fmt(x, scale=1.0, digits=3, unit=""):
    return "n/a" if x is None else f"{x * scale:.{digits}f}{unit}"


def summary(directory: Path, points: dict[str, str] = POINTS) -> int:
    streams = {path.parent.name: path.read_text() for path in directory.glob("artifacts/*/stdout.bin")}
    lines = summary_lines(streams, points)
    if lines:
        print("\n".join(lines), end="\n\n")
    return 0


def summary_lines(streams: dict[str, str], points: dict[str, str]) -> list[str]:
    """One block per unit from its stdout transcript."""
    lines = []
    for unit, text in sorted(streams.items()):
        stem = unit.removeprefix("step_")
        # A candidate deck is named after its point and its netlist's label.
        name = next(p for p in sorted(points, key=len, reverse=True) if stem == p or stem.startswith(p + "_"))
        label = stem[len(name):]
        label = f" (`{label.removeprefix('_')}`)" if label else ""
        vc = parse_point(name)[2]
        _, _, marks = wave(vc)
        if lines:
            lines.append("")
        lines.extend([f"### {name}{label}", "", f"{points.get(name, '')}.", ""])
        if "m_step40_low" not in text and "m_step40_at_deadline" not in text:
            lines.append("No transcript.")
            continue
        fall = {event: marks[event]["fall"] for event in marks}
        for event in ("dip", "fault"):
            crossings = [value(text, f"m_{event}_cmp_{edge}") for edge in ("fall", "rise")]
            crossings = [None if t is None or t < 0 else (t - fall[event]) * 1e6 for t in crossings]
            lines.append(f"- **{event}**: `flt` minimum {fmt(value(text, f'm_{event}_flt_min'), digits=3)} V; "
                         f"pin minimum {fmt(value(text, f'm_{event}_pin_min'), digits=3)} V, "
                         f"maximum {fmt(value(text, f'm_{event}_pin_max'), digits=3)} V; "
                         f"`cmp` crosses half-rail at {fmt(crossings[0])} µs and "
                         f"{fmt(crossings[1])} µs from the fall; "
                         f"smallest pin margin above half-rail {fmt(value(text, f'm_{event}_margin'), digits=3)} V; "
                         f"largest step {fmt(value(text, f'm_{event}_step'), 1e9, 2, ' ns')}.")
        lines.extend(["", "| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline "
                      "| Highest pin after it | Lowest pin | Largest step |",
                      "|---|---:|---:|---:|---:|---:|"])
        for level in STEPS:
            key = step_name(level)
            low = value(text, f"m_{key}_low")
            entry = overdrive_entry(vc, level, sample_trip(name), marks[key])
            lines.append(f"| {level:.2f} V | {fmt(None if low is None or low < 0 else low - entry, 1e6)} µs | "
                         f"{fmt(value(text, f'm_{key}_at_deadline'), digits=4)} V | "
                         f"{fmt(value(text, f'm_{key}_max_after'), digits=4)} V | "
                         f"{fmt(value(text, f'm_{key}_pin_min'), digits=4)} V | "
                         f"{fmt(value(text, f'm_{key}_step'), 1e9, 2, ' ns')} |")
        lines.extend(["", "| Delay after the 0.40 V fall | VDD | "
                      + " | ".join(f"`{n}`" for n in NODES) + " | pin |",
                      "|---|---|" + "---|" * (len(NODES) + 1)])
        for delay in DELAYS_US:
            cells = [fmt(value(text, f"m_at{tag(delay)}_{n}"), digits=4) for n in ("vdd", *NODES, "pin")]
            lines.append(f"| {delay:g} µs | " + " | ".join(cells) + " |")
    return lines


def scores(text: str, name: str) -> dict:
    """One unit's dip margin and 0.40 V step result, read as the records read
    them: the dip fails on a negative margin, the step misses unless the pin
    is at valid low by 3 µs from overdrive entry and stays there."""
    vc = parse_point(name)[2]
    _, _, marks = wave(vc)
    key = step40()
    entry = overdrive_entry(vc, STEPS[0], sample_trip(name), marks[key])
    low, held = value(text, f"m_{key}_low"), value(text, f"m_{key}_max_after")
    delay = None if low is None or low < 0 else low - entry
    margin, fault = value(text, "m_dip_margin"), value(text, "m_fault_pin_min")
    return {"margin": margin, "delay": delay, "held": held,
            "dip_ok": margin is not None and margin >= 0,
            "step_ok": (delay is not None and delay <= run.DEADLINE_S
                        and held is not None and held <= run.VALID_LOW_V),
            "fault_ok": fault is not None and fault <= run.VALID_LOW_V}


def table(directory: Path, netlists: dict[str, Path], points: dict[str, str]) -> list[str]:
    sources = {"export": run.NETLIST, **netlists}
    streams = {}
    for label in sources:
        for name in points:
            key = unit_key(name, label)
            path = directory / "artifacts" / key / "stdout.bin"
            if path.is_file():
                streams[key] = path.read_text()
    return table_lines(streams, sources, points)


def table_lines(streams: dict[str, str], labels: Iterable[str], points: dict[str, str]) -> list[str]:
    """One row per netlist over every point. A unit without a transcript counts
    against its netlist in each column rather than dropping out."""
    out = ["| Netlist | Dip failures | 0.40 V step misses | 3 µs fault misses | Slowest 0.40 V step (µs) "
           "| Smallest dip margin (V) | Highest pin from the deadline, 0.40 V (V) |",
           "|---|---:|---:|---:|---:|---:|---:|"]
    for label in labels:
        rows = [scores(streams.get(unit_key(name, label), ""), name) for name in points]
        late = any(r["delay"] is None for r in rows)
        margins = [r["margin"] for r in rows if r["margin"] is not None]
        held = [r["held"] for r in rows if r["held"] is not None]
        fails = [sum(not r[k] for r in rows) for k in ("dip_ok", "step_ok", "fault_ok")]
        slowest = "n/a" if late else fmt(max(r["delay"] for r in rows), 1e6)
        out.append(f"| `{label}` | " + " | ".join(f"{n} of {len(rows)}" for n in fails)
                   + f" | {slowest} | {fmt(min(margins, default=None))} | {fmt(max(held, default=None), digits=4)} |")
    return out


def verify(directory: Path, report: dict, sources: dict[str, Path],
           points: dict[str, str] = POINTS) -> dict[str, str]:
    """Unit -> transcript, only if the report holds exactly the decks these
    netlists generate, each passed, with its own complete transcript."""
    expected = {unit_key(name, label): (name, path) for label, path in sources.items() for name in points}
    ids = [u["id"] for u in report.get("units", [])]
    if sorted(ids) != sorted(expected):
        raise SystemExit(f"report units differ from the expected decks: missing "
                         f"{sorted(set(expected) - set(ids))}, unexpected {sorted(set(ids) - set(expected))} "
                         "(name every probed candidate with --netlist)")
    streams = {}
    for entry in report["units"]:
        key = entry["id"]
        name, path = expected[key]
        stdout = directory / "artifacts" / key / "stdout.bin"
        if entry.get("status") != "pass":
            raise SystemExit(f"{key}: report status is {entry.get('status')}")
        digest = hashlib.sha256(deck(name, path.read_text(), key).encode()).hexdigest()
        if entry.get("deck") != f"{key}.spice" or entry.get("deck_sha256") != digest:
            raise SystemExit(f"{key}: submitted deck differs from the one these sources generate")
        if not stdout.is_file():
            raise SystemExit(f"{key}: no transcript")
        data = stdout.read_bytes()
        # Strict: the record archives this string, so it must encode back to the hashed bytes.
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as err:
            raise SystemExit(f"{key}: transcript is not UTF-8 (byte {err.start})")
        lines = text.splitlines()
        if (entry.get("stdout") != f"{key}/stdout.bin"
                or entry.get("stdout_sha256") not in (None, hashlib.sha256(data).hexdigest())
                or f"Circuit: * por_reset step probe {key}" not in lines
                or f"step_probe_complete {key}" not in lines):
            raise SystemExit(f"{key}: incomplete or wrong transcript")
        streams[key] = text
    return streams


def record(directory: Path, record_id: str | None = None, netlists: dict[str, Path] = {},
           note: str | None = None, points: dict[str, str] = POINTS, compact: bool = False) -> int:
    """Append-only record of a finished probe: the summary tables, every deck's
    transcript, the klt report and each probed netlist's SHA-256."""
    record_id = record_id or directory.name
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    report = json.loads((directory / "report.json").read_text())
    units = {u["id"]: u for u in report["units"]}
    sources = {"export": run.NETLIST, **netlists}
    streams = verify(directory, report, sources, points)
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
             *([note, ""] if note else []),
             "## Netlists", ""]
    for label, path in sources.items():
        lines.append(f"- `{label}`: SHA-256 `{hashlib.sha256(path.read_bytes()).hexdigest()}`"
                     + (f" (`{path.name}`)" if label != "export" else " (`design/por_reset.spice`)"))
    lines += ["", "## Method", "",
              "- Each step's time runs from overdrive entry, the crossing of the sample's measured "
              "falling trip less 50 mV, interpolated on the generated falling edge, to "
              "`RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next "
              "column the highest pin from there to the recovery. The trips are the committed export's "
              "campaign values (" + ", ".join(f"`{n}` {sample_trip(n):.4f} V" for n in points) + "); "
              "a candidate has no trip of its own and is timed with the export's.",
              "- The node table reads the supply, the divider, the comparator's internal nodes, the "
              "filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.",
              "- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the "
              "reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs "
              "recovery, holds a largest step of 10 ns.", ""]
    lines += (["## Netlists over the probed points", "", *table_lines(streams, sources, points), "",
               "Points: " + ", ".join(f"`{n}`" for n in points) + ". Per-unit values are in "
               "the transcripts in `stdout.json.gz`."]
              if compact else summary_lines(streams, points))
    text = "\n".join(lines) + "\n"
    bundle.mkdir(parents=True)
    files = {"report.json.gz": gzip.compress((directory / "report.json").read_bytes(), mtime=0),
             "stdout.json.gz": gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0)}
    for label, path in netlists.items():
        files[path.name] = path.read_bytes()
    for name, data in files.items():
        (bundle / name).write_bytes(data)
    md.write_text(text)
    print(f"wrote records/{record_id}.md and records/{record_id}/ ({len(files)} files)")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="step_probe.py", allow_abbrev=False)
    parser.add_argument("command", choices=("submit", "summary", "table", "record"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("record_id", nargs="?", help="the record `record` writes; the directory name by default")
    parser.add_argument("--netlist", action="append", default=[], metavar="NAME=FILE",
                        help="a candidate subcircuit to probe beside the export, at every point")
    parser.add_argument("--note", help="what the record supersedes, printed in its head")
    parser.add_argument("--compact", action="store_true",
                        help="`record` writes one row per netlist in place of a block per unit")
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--all", action="store_true", dest="everywhere",
                       help="probe ALL_POINTS instead; pass it to all three commands")
    which.add_argument("--binding", action="store_true",
                       help="probe BINDING_POINTS instead; pass it to every command")
    which.add_argument("--wide", action="store_true",
                        help="probe WIDE_POINTS instead of POINTS; pass it to submit, summary and record alike")
    a = parser.parse_args(argv)
    points = (ALL_POINTS if a.everywhere else BINDING_POINTS if a.binding
              else WIDE_POINTS if a.wide else POINTS)
    if a.command in ("record", "table"):
        candidates = {}
        for item in a.netlist:
            label, _, file = item.partition("=")
            candidates[label] = Path(file)
        if a.command == "table":
            print("\n".join(table(a.directory, candidates, points)))
            return 0
        return record(a.directory.resolve(), a.record_id, candidates, a.note, points, a.compact)
    if a.command == "submit":
        candidates = {}
        for item in a.netlist:
            label, _, file = item.partition("=")
            if not label or not file or label == "export" or not re.fullmatch(r"\w+", label):
                parser.error(f"--netlist expects NAME=FILE with a plain NAME: {item!r}")
            candidates[label] = Path(file)
        return submit(a.directory.resolve(), candidates, points)
    return summary(a.directory, points)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
