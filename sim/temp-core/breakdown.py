"""1.08 V error breakdown experiments on the first cut (`a72ccdf`).

The first cut's netlist is frozen in first-cut/ptat_ctat_core-a72ccdf.spice.
The variants probe how changes to the circuit affect the 1.08 V error:

- ``cascode``: an ideal supply 0.24 V above VDD lifts the PMOS mirror, its
  bias copy and startup, the cascodes and the core amplifier's PMOS side.
  It changes cascode headroom and the amplifier operating point together.
  The historical unit ID identifies this combined experiment.
- ``hr``: an ideal source between the drain of XMC3 (the cascode above
  ``pt``) and ``pt`` puts that drain 0.24 V below ``pt``. It adds headroom to
  that one cascode and changes nothing else.
- ``gain``: an ideal source in series between the amplifier output and ``vg``
  adds 10 V/V to its transfer. The compensation capacitor and startup stay on
  ``vg`` and load the amplifier through the source, so at zero boost the
  circuit is the unmodified one. This does not multiply the amplifier's gain,
  so a share is read from it only if the residual V(a) - V(b) is seen to shrink
  (record.py).
- ``buffer``: an ideal unity-gain source drives the PTAT pin from ``pt``;
  the real output stage is left on a dangling node.
- ``switch``: the 18 DEM rotation switches become 1 ohm ideal switches.
"""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent
NETLIST = HERE / "first-cut" / "ptat_ctat_core-a72ccdf.spice"
SHA256 = "0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c"

#: variant -> nodes of the first cut's netlist it simulates at (tt only)
DIAG_POINTS = ((125, 1.08), (125, 1.2))
#: first-cut variant -> (corners it runs at, points)
FIRST_CUT_CORNERS = ("ss", "ff")
VARIANTS = ("fc", "fc_cascode", "fc_hr", "fc_gain", "fc_buffer", "fc_switch")

LIFT_V = 1.32 - 1.08          # extra supply for the cascode variant
HEADROOM_V = 0.24             # added across the pt cascode alone
GAIN_BOOST = 10               # ideal gain added in series with the amplifier


def _edit(lines: list[str], name: str, old: str, new: str) -> None:
    hits = [i for i, ln in enumerate(lines) if ln.split()[:1] == [name]]
    if len(hits) != 1 or f" {old} " not in lines[hits[0]]:
        raise SystemExit(f"cannot edit {name}: {old!r} not found")
    lines[hits[0]] = lines[hits[0]].replace(f" {old} ", f" {new} ", 1)


def netlist(variant: str, text: str | None = None,
            boost: float = GAIN_BOOST) -> list[str]:
    """The frozen first cut with ``variant``'s idealisation."""
    lines = [ln for ln in (text or NETLIST.read_text()).splitlines()
             if not ln.startswith(("**", "*."))]
    end = lines.index(".ends")

    def add(*cards: str) -> None:
        lines[end:end] = list(cards)

    if variant == "fc":
        return lines
    if variant == "fc_cascode":
        # Sources and bulks of the mirror domain: M1-M3, MC1-MC3, MCB, RC, MSP
        # and the core amplifier's PMOS loads and selectors.
        for name in ("XM1", "XM2", "XM3", "XMSP", "XMPC", "XAMP1", "XAMP2"):
            _edit(lines, name, "vdd vdd", "vddm vddm")
        lifted = ("XMC1", "XMC2", "XMC3", "XMCB", "XMPAL1", "XMPAL2",
                  "XMPAO1", "XMPAO2", "XRC", *(f"XMSPD{k}" for k in range(1, 19)))
        for name in lifted:
            _edit(lines, name, "vdd", "vddm")
        add(f"Vlift vddm vdd {LIFT_V:g}")
        return lines
    if variant == "fc_hr":
        # XMC3's drain sits HEADROOM_V below pt; its current still enters pt.
        # Rail, cascode gate, bias, startup and amplifier are untouched.
        _edit(lines, "XMC3", "pt", "pt_hr")
        add(f"Vhr pt pt_hr {HEADROOM_V:g}")
        return lines
    if variant == "fc_gain":
        for name in ("XMNAO1", "XMPAO1", "XMNAO2", "XMPAO2"):
            _edit(lines, name, "vg", "vg_a")
        add(f"Eboost vg vg_a VALUE={{{boost:g}*(v(b)-v(a))}}")
        return lines
    if variant == "fc_buffer":
        for name in ("XBMPO", "XBMNO"):
            _edit(lines, name, "ptat", "ptat_x")
        add("Ebuf ptat 0 pt 0 1")
        return lines
    if variant == "fc_switch":
        gates = {11: "p1", 12: "p1", 13: "p1", 21: "p2", 22: "p2", 23: "p2",
                 31: "p3", 32: "p3", 33: "p3"}
        keep = []
        for ln in lines:
            word = ln.split()[0] if ln.split() else ""
            if word.startswith(("XMND", "XMPD")) and word[4:].isdigit() and int(word[4:]) in gates:
                continue
            keep.append(ln)
        lines[:] = keep
        end = lines.index(".ends")
        oneshot = (("11", "md1", "sa"), ("12", "md2", "sb"), ("13", "md3", "sp"),
                   ("21", "md1", "sb"), ("22", "md2", "sp"), ("23", "md3", "sa"),
                   ("31", "md1", "sp"), ("32", "md2", "sa"), ("33", "md3", "sb"))
        add(*[f"SSW{k} {d} {s} {gates[int(k)]} 0 ideal_sw" for k, d, s in oneshot])
        lines.append(".model ideal_sw SW(Ron=1 Roff=1e12 Vt=0.5 Vh=0)")
        return lines
    raise SystemExit(f"unknown first-cut variant {variant!r}")


def is_first_cut(variant: str) -> bool:
    return variant.startswith("fc")


def idealisation(variant: str) -> str:
    if variant == "fc_cascode":
        return "combined PMOS rail lift"
    if variant == "fc_hr":
        return "pt cascode headroom alone"
    return variant[3:] or "none"
