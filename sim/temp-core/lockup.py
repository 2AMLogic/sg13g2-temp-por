#!/usr/bin/env python3
"""The slow-ramp lock-up of the temperature core (issue #136).

    python3 sim/temp-core/lockup.py dc OUT           # batch: vg sweeps, both netlists
    python3 sim/temp-core/lockup.py dc-local OUT     # here: -40 C / 1.08 V, tt ss ff
    python3 sim/temp-core/lockup.py submit OUT [N [RE]]  # batch: transients, solver N
    python3 sim/temp-core/lockup.py record OUT ID    # append records/ID*

`dc` forces the mirror gate `vg` and sweeps it: the current the forcing source
takes is the net current the circuit drives into `vg`, so every sign change is
an operating point of the loop (stable where the current goes from positive to
negative). Clocks are static. It is a diagnostic of the mechanism, not start-up
evidence; that is the transients, from a discharged rail. `submit` runs the
units that have no schematic-model result under OUT yet.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
sys.path.insert(0, str(HERE))
import record  # noqa: E402
import remaining  # noqa: E402
import run  # noqa: E402

PRE_NETLIST = HERE / "lockup" / "ptat_ctat_core-e084f25.spice"
NETLISTS = {"pre": PRE_NETLIST, "fix": run.NETLIST}
CORNERS = ("tt", "ss", "ff")
STEP_V = 0.005
LOCAL_DC = [(c, -40, 1.08) for c in CORNERS]
DC_SOLVER = 1              # selft=0 on the reference junctions: diagnostic


def units() -> list[run.Unit]:
    """The 81 slow-ramp units, `fast10us` at the 27 tt/ss/ff points (start-up
    and the error table's points) and brown-out at -40 C / 1.08 V."""
    out = [u._replace(group="all") for u in run.units() if u.group == "slow100ms"]
    out += [run.unit("all", "full", "fast10us", c, t, v)
            for c in CORNERS for t in run.TEMPS for v in run.SUPPLIES]
    out += [run.unit("all", "full", "brownout", c, -40, 1.08) for c in CORNERS]
    return out


def dc_points() -> list[tuple[str, int, float]]:
    return sorted({(u.corner, u.temp, u.vdd) for u in units()})


def dc_id(net: str, corner: str, temp: int, vdd: float) -> str:
    return f"{net}_{corner}_{str(temp).replace('-', 'm')}_{round(vdd * 100)}"


def dc_deck(net: str, corner: str, temp: int, vdd: float) -> str:
    deck = run.deck(run.unit("dc", "full", "fast10us", corner, temp, vdd), DC_SOLVER)
    # The transient title hashes a different body, even for the fixed netlist.
    deck = deck.partition("\n")[2]
    if net == "pre":
        new = "\n".join(run.plain(run.NETLIST.read_text()))
        assert new in deck
        deck = deck.replace(new, "\n".join(run.plain(PRE_NETLIST.read_text())))
    head, control = deck.split(".control\n")
    head, n = re.subn(r"^Vdd vdd 0 PWL.*$", f"Vdd vdd 0 {vdd:g}", head, flags=re.M)
    assert n == 1 and head.count("XM1 md1 vg") == 1
    head = head.replace("XM1 md1 vg", "Vforce vg 0 0\nXM1 md1 vg")
    setup = "".join(ln + "\n" for ln in control.splitlines()
                    if ln.startswith(("set ", "pre_osdi")))
    body = (head + ".control\n" + setup + "set width=200\nset height=100000\n"
            f"dc v.xdut.vforce 0 {vdd:g} {STEP_V:g}\n"
            "print i(v.xdut.vforce) v(xdut.a) v(xdut.b) v(xdut.alg) v(xdut.atail)\n"
            ".endc\n.end\n")
    return f"{run.title(dc_id(net, corner, temp, vdd), body)}\n{body}"


def parse_dc(text: str) -> list[list[float]]:
    """Rows [vg, i, a, b, alg, atail] of one sweep's printed table."""
    rows = []
    for ln in text.splitlines():
        parts = ln.split()
        if len(parts) == 7 and parts[0].isdigit():
            rows.append([float(x) for x in parts[1:]])
    return rows


def crossings(rows: list[list[float]]) -> list[dict]:
    """The loop's operating points: sign changes of the current into vg."""
    out = []
    for p, q in zip(rows, rows[1:]):
        if (p[1] > 0) != (q[1] > 0):
            out.append({"vg": q[0], "stable": p[1] > 0, "ab": q[2] - q[3]})
    return out


def dc(out: Path, local: bool = False) -> int:
    """The sweeps at every campaign point on the fleet, or (``local``) only the
    six at -40 C / 1.08 V (tt, ss, ff), one at a time here."""
    directory = out / ("dc-local" if local else "dc")
    (directory / "decks").mkdir(parents=True, exist_ok=True)
    entries = []
    for net in NETLISTS:
        for point in LOCAL_DC if local else dc_points():
            uid = dc_id(net, *point)
            (directory / "decks" / f"{uid}.spice").write_text(dc_deck(net, *point))
            entries.append({"id": uid, "deck": f"decks/{uid}.spice", "timeout_s": 1800})
    request = directory / "request.json"
    request.write_text(json.dumps({"models": {"pdk": "ihp-sg13g2"}, "decks": entries,
                                   "options": {"ngspice_init": run.NGSPICE_INIT}}, indent=1) + "\n")
    where = (["--backend", "local"] if local else
             ["--backend", "batch", "--wait-for-capacity",
              os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")])
    return subprocess.run(
        ["klt", "sim", str(request), *where, "-o", str(directory / "artifacts"),
         "--report-out", str(directory / "report.json"), "--format", "json"],
        stdout=subprocess.DEVNULL).returncode


def submit(out: Path, attempt: int, pattern: str = "") -> int:
    """One batch job at solver ``attempt`` for the units matching ``pattern``
    that have no schematic-model result yet. One job, not one per group: the
    shared fleet refused most of a set of small ones."""
    values, _ = record.collect(out, units(), remaining.verify)
    wanted = [u._replace(group="all") for u, v in values.items()
              if "ab" not in v or v["diagnostic"]]
    directory = record.fresh_dir(out, attempt)
    return run.submit(directory, pattern, "batch", attempt, None, wanted)


def active(v: dict) -> bool:
    return abs(v["iq1"]) >= run.ACTIVE_A and abs(v["ab"]) <= record.LOOP_CLOSED_V


def state_row(out: Path, u, v: dict, streams: dict, refused: str) -> str:
    head = f"| `{u.uid}` | "
    if "ab" not in v:
        return head + f"did not finish | n/a | n/a | n/a | n/a | {why(out, u, v, streams, refused)} |"
    word = "active" if active(v) else "**inactive**"
    note = "" if v["evidence"].get("stdout_hash_reported", True) else "deck hash and circuit title, no stdout hash"
    return (head + f"{word} | {record.model(v)} | {abs(v['iq1']) * 1e6:.3f} | "
            f"{v['ab'] * 1e3:+.2f} | {v['pt']:.3f} | {note} |")


def why(out: Path, u, v: dict, streams: dict, refused: str) -> str:
    """Why one unit has no result; a unit no simulator ran gets the submission
    error."""
    text = record.disposition(out, u, v, streams)
    return f"not run: {refused}" if text == "not run" and refused else text


def submission_errors(out: Path) -> str:
    """The distinct error codes of the refused batch submissions under OUT."""
    codes = set()
    for path in out.rglob("report.json"):
        try:
            code = json.loads(path.read_text()).get("error", {}).get("code")
        except ValueError:
            continue
        if code:
            codes.add(code)
    return f"batch submission refused (`{'`, `'.join(sorted(codes))}`)" if codes else ""


def dc_table(out: Path) -> tuple[list[str], dict]:
    text = ["| point | before: vg (V), a-b (mV) of each operating point | after |", "|---|---|---|"]
    streams, missing = {}, 0
    for point in dc_points():
        cells = []
        for net in NETLISTS:
            uid = dc_id(net, *point)
            found = [p for p in (out / d / "artifacts" / uid / "stdout.bin"
                                 for d in ("dc", "dc-local")) if p.is_file()]
            data = found[0].read_text(errors="replace") if found else ""
            rows = parse_dc(data)
            if len(rows) < round(point[2] / STEP_V):
                cells.append(None)
                continue
            streams[uid] = data
            cells.append("; ".join(
                f"{c['vg']:.3f}{'' if c['stable'] else ' (unstable)'}, {c['ab'] * 1e3:+.1f}"
                for c in crossings(rows)) or "none")
        if cells == [None, None]:
            missing += 1
            continue
        text.append(f"| {point[0]} {point[1]} C {point[2]:.2f} V | "
                    + " | ".join(c or "no result" for c in cells) + " |")
    if missing:
        refused = submission_errors(out)
        text += ["", f"{missing} of {len(dc_points())} points have no sweep on either netlist"
                 + (f": {refused}." if refused else ".")]
    return text, streams


def write_record(out: Path, record_id: str) -> None:
    """Append records/ID.md from records/ID-findings.md (hand-written: problem,
    mechanism, fix) and the measured tables; archive what they were read from."""
    target = HERE / "records" / record_id
    md = HERE / "records" / f"{record_id}.md"
    if target.exists() or md.exists():
        raise SystemExit(f"{record_id} already exists: records are append-only")
    values, streams = record.collect(out, units(), remaining.verify)
    text = [(HERE / "records" / f"{record_id}-findings.md").read_text().rstrip(), ""]
    text += ["## Netlists", "", "| netlist | sha256 |", "|---|---|"]
    for path in (PRE_NETLIST, run.NETLIST, run.REF_NETLIST):
        text.append(f"| `{path.relative_to(ROOT)}` | `{hashlib.sha256(path.read_bytes()).hexdigest()}` |")
    done = [v for v in values.values() if "ab" in v]
    text += ["", "## Transients", "",
             f"{len(done)} of {len(values)} units have results ({sum(map(active, done))} active). "
             "S is the schematic model, D diagnostic (`selft=0` on the reference junctions). "
             "Active: |I_E(Q1)| >= 0.2 uA and |V(a) - V(b)| <= 5 mV in the final window.", ""]
    for title, pick in (("`slow100ms`, 81 units", lambda u: u.wave == "slow100ms"),
                        ("`fast10us` and brown-out", lambda u: u.wave != "slow100ms")):
        text += [f"### {title}", "",
                 "| unit | result | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | pt (V) | note |",
                 "|---|---|---|---|---|---|---|"]
        text += [state_row(out, u, v, streams, submission_errors(out)) for u, v in values.items() if pick(u)]
        text.append("")
    by = {(u.wave, u.corner, u.temp, u.vdd): v for u, v in values.items()}
    text += ["## Error after trim (K), `fast10us`, fixed netlist", "",
             "One ideal gain trim per corner at its 27 C / 1.20 V point.", "",
             "| corner | T (C) | VDD | fixed netlist |", "|---|---|---|---|"]
    for c in CORNERS:
        trim = by["fast10us", c, 27, 1.2]
        for t in run.TEMPS:
            for vdd in run.SUPPLIES:
                v = by["fast10us", c, t, vdd]
                e = record.error_k(v.get("ptat"), trim.get("ptat"), t)
                cell = "n/a" if e is None else f"{e:+.2f} {'D' if v['diagnostic'] or trim['diagnostic'] else 'S'}"
                text.append(f"| {c} | {t} | {vdd:.2f} | {cell} |")
    idd = [(t, by["fast10us", "tt", t, 1.2]) for t in (27, 125)]
    text += ["", "Supply current, `tt`, 1.20 V (reference + core + buffers): " + ", ".join(
        f"{t} C {v['idd'] * 1e6:.2f} uA" if "idd" in v else f"{t} C n/a" for t, v in idd) + "."]
    table, dc_streams = dc_table(out)
    text += ["", "## Operating points of the loop (`vg` swept, DC, diagnostic)", "",
             "Each entry is one sign change of the current driven into `vg`.", ""] + table
    target.mkdir()
    pack = lambda obj: gzip.compress(json.dumps(obj, sort_keys=True).encode(), mtime=0)
    (target / "stdout.json.gz").write_bytes(pack({u.uid: streams[u.uid] for u in values if u.uid in streams}))
    (target / "dc-stdout.json.gz").write_bytes(pack(dc_streams))
    (target / "selected.json.gz").write_bytes(pack(
        {u.uid: {"attempt": v["attempt"], "diagnostic": v["diagnostic"], **v["evidence"]}
         for u, v in values.items() if "ab" in v}))
    for path in sorted(out.rglob("report.json")):
        name = "-".join(path.parent.relative_to(out).parts)
        (target / f"{name}.report.json.gz").write_bytes(gzip.compress(path.read_bytes(), mtime=0))
    md.write_text("\n".join(text) + "\n")


def main(argv: list[str]) -> int:
    if argv[:1] == ["dc"] and len(argv) == 2:
        return dc(Path(argv[1]).resolve())
    if argv[:1] == ["dc-local"] and len(argv) == 2:
        return dc(Path(argv[1]).resolve(), local=True)
    if argv[:1] == ["submit"] and 2 <= len(argv) <= 4:
        return submit(Path(argv[1]).resolve(), int(argv[2]) if len(argv) > 2 else 0,
                      *argv[3:])
    if argv[:1] == ["record"] and len(argv) == 3:
        write_record(Path(argv[1]).resolve(), argv[2])
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
