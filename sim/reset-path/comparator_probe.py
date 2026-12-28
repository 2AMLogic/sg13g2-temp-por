#!/usr/bin/env python3
"""Open-loop DC probe of the por_reset comparator (issue #82).

    python3 sim/reset-path/comparator_probe.py CORNER TEMP [VDD] [OUT]

Drives `vsense` from a source in place of the divider, at one corner and
temperature, and sweeps it across the reference. The deck keeps every other
device of `design/por_reset.spice` and adds 0 V sense sources in the pair's
branches, so the printed operating point at the decision comes from the
committed sizing, not from a copy of it. Standard library only; one corner,
one analysis: a local debug probe, never a grid.

`read_decision` turns the written vectors into the measurements the sizing
note quotes: the input level at which `cmp_b` crosses half its rail (the
decision), the input level at which the pair's branch currents are equal (its
balance), and the device operating points at the decision.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

import run  # noqa: E402

VREF_V = 0.75
SWEEP_V = (0.60, 0.80, 25e-6)
#: wrdata columns after the scale: node voltages, branch currents, device parameters.
VECTORS = ["vsense", "oa", "na", "tail", "nb", "cmp_b", "cmp", "flt", "rst_n",
           "i_tail", "i_nl", "i_nr", "i_p1", "i_p2", "i_bias", "i_vdd",
           "nl_gm", "nl_vdss", "nl_vds", "nl_vth", "nl_vgs",
           "nr_gm", "nr_vdss", "nr_vds", "nr_vth", "nr_vgs",
           "nt_vdss", "nt_vds", "nt_vgs", "nt_vth",
           "p1_gm", "p1_vdss", "p1_vds", "p1_vgs", "p1_vth",
           "p2_vdss", "p2_vds", "p2_vgs",
           "nb_vgs", "nb_vth", "csn_vth", "csp_vth"]
_QUERY = {"nl_gm": "gm", "nl_vdss": "vdss", "nl_vds": "vds", "nl_vth": "vth", "nl_vgs": "vgs",
          "nr_gm": "gm", "nr_vdss": "vdss", "nr_vds": "vds", "nr_vth": "vth", "nr_vgs": "vgs",
          "nt_vdss": "vdss", "nt_vds": "vds", "nt_vgs": "vgs", "nt_vth": "vth",
          "p1_gm": "gm", "p1_vdss": "vdss", "p1_vds": "vds", "p1_vgs": "vgs", "p1_vth": "vth",
          "p2_vdss": "vdss", "p2_vds": "vds", "p2_vgs": "vgs", "nb_vgs": "vgs", "nb_vth": "vth",
          "csn_vth": "vth", "csp_vth": "vth"}
_DEVICE = {"nl": "XNL", "nr": "XNR", "nt": "XNT", "p1": "XP1", "p2": "XP2", "nb": "XNB",
           "csn": "XCSN", "csp": "XCSP"}
NMOS = {"XNL", "XNR", "XNT", "XNB", "XCSN"}


def device(name: str, text: str) -> str:
    return next(ln for ln in text.splitlines() if ln.startswith(f"{name} "))


def circuit(text: str, vdd: float) -> list[str]:
    """The committed devices with the divider removed and vsense driven."""
    d = {n: device(n, text) for n in _DEVICE.values()}
    rest = [ln for ln in text.splitlines()
            if ln.startswith("X") and ln.split()[0] not in _DEVICE.values()
            and ln.split()[0] not in ("XRTP", "XRB", "XRB2", "XNSW", "XRBIAS")]
    return [f"Vvdd vdd 0 {vdd:g}", "Vsstie vss 0 0", f"Vvref vref 0 {VREF_V:g}",
            f"Vprobe vsense 0 {VREF_V:g}", "Cload rst_n 0 10p", "Rload rst_n vdd 100k",
            "Vsl na_x na 0", d["XNL"].replace("XNL na ", "XNL na_x "),
            "Vsr oa_x oa 0", d["XNR"].replace("XNR oa ", "XNR oa_x "),
            "Vst tail_x tail 0", d["XNT"].replace("XNT tail ", "XNT tail_x "),
            "Vsp1 vdd vdd1 0", d["XP1"].replace(" vdd vdd ", " vdd1 vdd1 "),
            "Vsp2 vdd vdd2 0", d["XP2"].replace(" vdd vdd ", " vdd2 vdd2 "),
            "Vsb vdd vdd3 0", device("XRBIAS", text).replace("XRBIAS vdd ", "XRBIAS vdd3 "),
            d["XNB"], d["XCSP"], d["XCSN"], *rest]


def deck(corner: str, temp: int, vdd: float, out: Path) -> str:
    c = resolve_corners([corner])[0]
    sections = dict(zip(FAMILIES, c.sections))
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    lo, hi, step = SWEEP_V
    query = [f"@n.{_DEVICE[name]}.nsg13_lv_{'nmos' if _DEVICE[name] in NMOS else 'pmos'}[{param}]"
             for name, param in ((key.split("_")[0], key.split("_")[1]) for key in _QUERY)]
    vectors = ["v(vsense)", "v(oa)", "v(na)", "v(tail)", "v(nb)", "v(cmp_b)", "v(cmp)",
               "v(flt)", "v(rst_n)", "i(vst)", "i(vsl)", "i(vsr)", "i(vsp1)", "i(vsp2)",
               "i(vsb)", "vvdd#branch", *query]
    return "\n".join([
        f"* por_reset comparator probe {corner} {temp} {vdd:g}",
        *[f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in run.FAMILY_LIBS.items()],
        f".temp {temp}", *circuit(run.NETLIST.read_text(), vdd),
        ".save " + " ".join(vectors), ".control",
        *[f"pre_osdi {pdk}/osdi/{n}.osdi" for n in run.OSDI],
        "set num_threads=1",
        f"dc Vprobe {lo:g} {hi:g} {step:g}",
        f"wrdata {out} " + " ".join(vectors),
        ".endc", ".end", ""])


def read_wrdata(text: str) -> dict[str, list[float]]:
    """Columns of a wrdata file: the scale precedes every vector."""
    rows = [[float(x) for x in ln.split()] for ln in text.splitlines() if ln.strip()]
    if not rows or len(rows[0]) != 2 * len(VECTORS):
        raise ValueError(f"expected {2 * len(VECTORS)} columns, got {len(rows[0]) if rows else 0}")
    return {name: [r[2 * i + 1] for r in rows] for i, name in enumerate(VECTORS)}


def crossings(x: list[float], y: list[float], level: float) -> list[float]:
    """Interpolated x where y crosses level."""
    out = []
    for i in range(len(y) - 1):
        if (y[i] > level) != (y[i + 1] > level):
            out.append(x[i] + (level - y[i]) * (x[i + 1] - x[i]) / (y[i + 1] - y[i]))
    return out


def read_decision(v: dict[str, list[float]], vdd: float) -> dict:
    """The decision, the pair's balance and the operating point at the decision."""
    x = v["vsense"]
    half = crossings(x, v["cmp_b"], vdd / 2)
    if len(half) != 1:
        raise ValueError(f"cmp_b crosses half rail {len(half)} times")
    decision = half[0]
    k = min(range(len(x)), key=lambda i: abs(x[i] - decision))
    balance = crossings(x, [a - b for a, b in zip(v["i_nl"], v["i_nr"])], 0.)
    slope = max(abs((v["oa"][i + 1] - v["oa"][i]) / (x[i + 1] - x[i]))
                for i in range(len(x) - 1) if x[i + 1] > x[i])
    at = lambda key: v[key][k]  # noqa: E731
    return {
        "decision_v": decision, "offset_v": decision - VREF_V, "balance_v": balance[0] if balance else None,
        "gain": slope, "oa_v": at("oa"), "na_v": at("na"), "tail_v": at("tail"),
        "i_tail_a": abs(at("i_tail")), "i_bias_a": abs(at("i_bias")), "i_vdd_a": abs(at("i_vdd")),
        "nl": {key[3:]: at(key) for key in v if key.startswith("nl_")},
        "nr": {key[3:]: at(key) for key in v if key.startswith("nr_")},
        "nt_vds": at("nt_vds"), "nt_vdss": at("nt_vdss"),
        "p1": {key[3:]: at(key) for key in v if key.startswith("p1_")},
        "p2_vds": at("p2_vds"), "p2_vdss": at("p2_vdss"), "nb_vgs": at("nb_vgs"),
    }


def probe(corner: str, temp: int, vdd: float, directory: Path) -> dict:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"comparator_{corner}_{temp}_{round(vdd * 1000)}.spice"
    out = path.with_suffix(".txt")
    path.write_text(deck(corner, temp, vdd, out))
    result = subprocess.run(["ngspice", "-b", str(path)], capture_output=True, text=True, timeout=600)
    if result.returncode or not out.is_file():
        raise RuntimeError(result.stdout[-2000:] + result.stderr[-2000:])
    return read_decision(read_wrdata(out.read_text()), vdd)


def main(argv: list[str]) -> int:
    if len(argv) < 2 or len(argv) > 4:
        print(__doc__, file=sys.stderr)
        return 2
    corner, temp = argv[0], int(argv[1])
    vdd = float(argv[2]) if len(argv) > 2 else 1.2
    out = Path(argv[3]) if len(argv) > 3 else HERE / "_build" / "probe"
    r = probe(corner, temp, vdd, out)
    balance = "n/a" if r["balance_v"] is None else f"{r['balance_v'] * 1e3:.2f} mV"
    print(f"{corner} {temp} °C, VDD {vdd:g} V: decision at vsense = {r['decision_v'] * 1e3:.2f} mV "
          f"({r['offset_v'] * 1e3:+.2f} mV against {VREF_V * 1e3:g} mV); pair balance {balance}")
    print(f"  at the decision: oa {r['oa_v']:.4f} V, na {r['na_v']:.4f} V, tail {r['tail_v']:.4f} V; "
          f"NR vds {r['nr']['vds']:.4f} V against vdss {r['nr']['vdss']:.4f} V; "
          f"NL vds {r['nl']['vds']:.4f} V against vdss {r['nl']['vdss']:.4f} V; "
          f"tail {r['i_tail_a'] * 1e6:.3f} µA, bias {r['i_bias_a'] * 1e6:.3f} µA; "
          f"largest |d oa / d vsense| {r['gain']:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
