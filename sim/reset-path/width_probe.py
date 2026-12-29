#!/usr/bin/env python3
"""DC drain current of the reset path's output PMOS against finger width (issue #83).

    python3 sim/reset-path/width_probe.py OUT [RECORD_ID]

One operating-point deck at the joint slow corner and −40 °C, run locally
(`klt sim --backend local`): `sg13_lv_pmos`, L = 0.5 µm, source and bulk on
the rail, gate on ground, drain at half the rail, at 0.4 V and 1.2 V. With
RECORD_ID the table is also written to `records/RECORD_ID.md`, with the deck
and transcript beside it. Characterization of the model only; nothing here is
graded against a bound.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import step_probe  # noqa: E402

#: (total width in µm, ng, m)
DEVICES = ((3, 1, 1), (6, 1, 1), (10, 1, 1), (12, 1, 1), (16, 1, 1), (20, 1, 1), (36, 1, 1),
           (20, 2, 1), (36, 6, 1), (12, 1, 3), (12, 1, 12))
RAILS = (0.4, 1.2)
CORNER = "wcs_m40_108"  # only its corner and temperature are used


def deck() -> str:
    full = step_probe.deck(CORNER, step_probe.run.NETLIST.read_text())
    lines = full.splitlines()
    models = [ln for ln in lines if ln.startswith((".lib", ".temp"))]
    osdi = [ln for ln in lines if ln.startswith("pre_osdi")]
    body = ["Vdd vdd 0 0.4"]
    for i, (w, ng, m) in enumerate(DEVICES):
        body += [f"Vd{i} d{i} 0 0.2",
                 f"XP{i} d{i} 0 vdd vdd sg13_lv_pmos w={w}u l=0.5u ng={ng} m={m}"]
    control = [".control", *osdi]
    for r, rail in enumerate(RAILS):
        control += [f"alter Vdd = {rail}", *[f"alter Vd{i} = {rail / 2}" for i in range(len(DEVICES))],
                    "op", *[f"let i{r}_{i} = i(Vd{i})" for i in range(len(DEVICES))],
                    *[f"print i{r}_{i}" for i in range(len(DEVICES))]]
    return "\n".join(["* por_reset output PMOS width probe", *models, *body, *control,
                      ".endc", ".end", ""])


def table(transcript: str) -> list[str]:
    out = ["| Total width (µm) | `ng` | `m` | " + " | ".join(f"Current at {v} V (A)" for v in RAILS) + " |",
           "|---:|---:|---:|" + "---:|" * len(RAILS)]
    for i, (w, ng, m) in enumerate(DEVICES):
        cells = []
        for r in range(len(RAILS)):
            hit = re.search(rf"^i{r}_{i} = (\S+)", transcript, re.M)
            if not hit:
                raise SystemExit(f"no current for i{r}_{i} in the transcript")
            cells.append(f"{float(hit[1]):.3e}")
        out.append(f"| {w * m} | {ng} | {m} | " + " | ".join(cells) + " |")
    return out


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2):
        print(__doc__, file=sys.stderr)
        return 2
    out = Path(argv[0]).resolve()
    out.mkdir(parents=True, exist_ok=False)
    (out / "width.spice").write_text(deck())
    (out / "request.json").write_text(json.dumps(
        {"models": {"pdk": "ihp-sg13g2"},
         "decks": [{"id": "width", "deck": "width.spice", "timeout_s": 300}]}) + "\n")
    subprocess.run(["klt", "sim", str(out / "request.json"), "--backend", "local",
                    "-o", str(out / "artifacts"), "--report-out", str(out / "report.json"),
                    "--format", "json"], check=True, stdout=subprocess.DEVNULL)
    transcript = (out / "artifacts" / "width" / "stdout.bin").read_text()
    rows = table(transcript)
    print("\n".join(rows))
    if len(argv) == 2:
        records = HERE / "records"
        md, bundle = records / f"{argv[1]}.md", records / argv[1]
        if md.exists() or bundle.exists():
            raise SystemExit(f"record {argv[1]} already exists; records are append-only")
        digest = hashlib.sha256(deck().encode()).hexdigest()
        bundle.mkdir(parents=True)
        (bundle / "width.spice").write_text(deck())
        (bundle / "stdout.txt").write_text(transcript)
        md.write_text("\n".join([
            f"# Record {argv[1]}: output PMOS current against finger width (issue #83)", "",
            f"`sim/reset-path/width_probe.py`, one local operating-point deck (SHA-256 `{digest}`), "
            "all families worst case, −40 °C. `sg13_lv_pmos`, L = 0.5 µm, gate at ground, source "
            "and bulk on the rail, drain at half the rail. Characterization of the model only.", "",
            *rows, ""]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
