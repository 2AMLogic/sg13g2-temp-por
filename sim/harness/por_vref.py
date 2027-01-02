"""What both por_vref campaigns share: netlist edits and failure reporting.

BLOCK-SPECIFIC. ``sim/por-vref-startup/run.py`` and
``sim/por-vref-brownout/run.py`` render every deck from
``design/por_vref.spice`` as exported, and every DUT variant of the reference
is the same edits to that export. They are made here, once, so a change to the
startup circuit reaches both campaigns and their ``nostartup`` controls.
:data:`STARTUP` is also the list both recorders name in theirs.

:func:`export_lines` keeps the device lines and drops the export's ``**``
comment and ``*.`` directive lines; with ``cold_q3`` Q3 is simulated without
self-heating (``selft=0``), the diagnostic attempt for units that abort where
a fast startup event begins. :func:`split_startup` checks the startup circuit
against :data:`STARTUP` and splits its devices out in their original order. It
refuses a netlist that lacks one of them: a device renamed in the export would
otherwise stay active in the control while the check accepted the old name.

Each runner keeps its own variant entry point around these two edits: the
start-up bench's ``disabled`` gate clamp, and the brown-out bench's ``mm_ok=0``
control and timed ``nostartup`` decks, which put the removed devices back
under ``.if (dc_calibration)`` for the DC calibration before the transient.

Both recorders also pick the engine line that explains a failed attempt with
:func:`abort_line` and group unfinished units by :func:`status_label`. The
wording around them (model, timeout, interruption, fallback) is each
recorder's own.
"""

from __future__ import annotations

import io
import re

#: Instances that make up the startup circuit (removed in the negative control).
STARTUP = ("XQ3", "XMSP1", "XMSP2", "XMSPD1", "XMSPD2", "XMSPD3", "XMSPD4",
           "XMSPD5", "XMSPD6", "XMSIP", "XMSIN", "XMSUSW")

#: What an ngspice line that says why an analysis stopped contains.
ABORT_RE = re.compile(r"timestep too small|singular matrix|could not converge|no convergence",
                      re.IGNORECASE)


def netlist_text(raw: bytes) -> str:
    """The exported netlist's ``raw`` bytes as the decks carry them, decoded and
    newline-normalized exactly as ``NETLIST.read_text()`` returns the file."""
    return io.TextIOWrapper(io.BytesIO(raw), encoding=io.text_encoding(None)).read()


def export_lines(text: str, cold_q3: bool = False) -> list[str]:
    """The lines of the exported netlist ``text`` without its ``**`` comment
    and ``*.`` directive lines; with ``cold_q3``, every Q3 line carries
    ``selft=0``. The other lines are returned as they are."""
    lines = [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]
    if cold_q3:
        lines = [f"{ln} selft=0" if ln.split()[:1] == ["XQ3"] else ln for ln in lines]
    return lines


def split_startup(lines: list[str]) -> tuple[list[str], list[str]]:
    """``(rest, startup)``: ``lines`` without the startup devices, and those
    devices in their original order. Refuses (``SystemExit``) a netlist in
    which a device of :data:`STARTUP` is missing, naming them in list order."""
    names = [ln.split()[0] for ln in lines if ln.strip()]
    missing = [n for n in STARTUP if n not in names]
    if missing:
        raise SystemExit(f"startup instance(s) not in netlist: {missing}")
    startup = [ln for ln in lines if ln.strip() and ln.split()[0] in STARTUP]
    return [ln for ln in lines if not (ln.strip() and ln.split()[0] in STARTUP)], startup


def abort_line(text: str) -> str | None:
    """The engine line that says why a unit's analysis stopped: the first one
    that matches :data:`ABORT_RE`, with runs of whitespace collapsed and the
    ``doAnalyses: TRAN:`` prefix removed; ``None`` when no line does."""
    for line in text.splitlines():
        if ABORT_RE.search(line):
            return " ".join(line.split()).removeprefix("doAnalyses: TRAN: ")
    return None


def status_label(entry: dict) -> str:
    """One report entry's status, diagnostic codes in their own order and,
    when the report has one (zero included), the exit code."""
    codes = ", ".join(d.get("code", "?") for d in entry.get("diagnostics", []))
    label = f"{entry.get('status')} ({codes or 'no diagnostic'})"
    if entry.get("exit_code") is not None:
        label += f", exit {entry['exit_code']}"
    return label
