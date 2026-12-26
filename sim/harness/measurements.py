"""Read the numbers ngspice prints for a deck's ``meas`` and ``print`` commands.

GENERIC CORE: :func:`read_measurements` turns one deck's stdout into a
``{name: value}`` dictionary. A line that starts with ``<name> = <number>`` is
one measurement, with or without the time fields ``meas`` prints after the
number (``at=``, ``from= ... to=``). A recorder binds its naming policy with
:class:`functools.partial` rather than editing this function: ``names`` keeps
only the results the deck asks for, and ``prefix`` is removed from a printed
name before it becomes a key.

This is looser than :func:`runner.parse_measurements` on purpose. That reader
wants a whole ``m_<name> = <number>`` line and drops a line with a trailing
field; the two are not interchangeable.
"""

from __future__ import annotations

import re

#: A name at the start of the line, a signed decimal with an optional
#: exponent, then whitespace or the end of the line.
MEAS_RE = re.compile(r"^(\w+)\s*=\s*([-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?)(?:\s|$)")


def read_measurements(text: str, names: set[str] | None = None, *, prefix: str = "") -> dict:
    """Measurement name -> value from one unit's ngspice stdout.

    ``names`` selects on the printed name. ``prefix`` is removed from the
    printed name to form the key, so with ``"m_"`` the lines ``m_x = 1`` and
    ``x = 2`` are one key and the later line wins; without a prefix they are
    two keys. The last line printed for a key is its value either way.
    """
    found = {}
    for line in text.splitlines():
        match = MEAS_RE.match(line)
        if match and (names is None or match[1] in names):
            found[match[1].removeprefix(prefix)] = float(match[2])
    return found
