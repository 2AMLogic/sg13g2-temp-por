"""Command-line entry point wiring the generic core together.

GENERIC CORE. Two subcommands, each a thin driver over the modules next to
this file:

    list      discover(sim/) and print every experiment with a testbench
    smoke     run the ideal-deck smoke scenarios (sim/smoke-*/: slow ramp,
              PTAT transfer sweep) once each at one point and grade their
              saved waveforms with harness.graders against sim/limits.json
              (harness/smoke.py).
              Skips with exit 0 and an explicit reason when the PDK or
              ngspice is not installed; writes no record.

PVT campaigns have their own runners and recorders under ``sim/<slug>/``.

EXTENSION POINT: a block wanting additional CLI flags should add them to the
subparser here and call into this module's functions rather than duplicating
them.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import HARNESS_VERSION, smoke
from . import toolchain as toolchain_mod
from .graders import LimitError, load_limits
from .pdk import Pdk, PdkConfigError, find_pdk
from .runner import NgspiceMissing, ngspice_version
from .testbench import discover

SIM_DIR = Path(__file__).resolve().parent.parent


def cmd_list(args: argparse.Namespace) -> int:
    experiments = discover(SIM_DIR)
    if not experiments:
        print("no experiments with a testbench/tb.json under sim/ yet")
        return 0
    for path in experiments:
        print(path.name)
    return 0


def _toolchain_preflight(pdk: Pdk, allow_drift: bool) -> int:
    """Check the toolchain pins; 0 when simulation may proceed.

    Otherwise returns the exit code (diagnostic already printed). Malformed
    pins are never bypassable; drift is refused unless ``allow_drift``.
    Absent pin files keep the unpinned semantics.
    """
    try:
        ngspice = ngspice_version()
    except NgspiceMissing as exc:
        print(str(exc), file=sys.stderr)
        return 1

    try:  # a malformed pin file must not read as a satisfied toolchain
        pins = toolchain_mod.load_pins(SIM_DIR)
    except toolchain_mod.PinsError as exc:
        print(f"error: invalid toolchain pins: {exc}\n"
              "Fix sim/toolchain.json (or remove the bad key); nothing was simulated.",
              file=sys.stderr)
        return 1
    drifts = toolchain_mod.check(pdk.version, ngspice, sys.version.split()[0], pins)
    if drifts and not allow_drift:
        print(toolchain_mod.format_drifts(drifts), file=sys.stderr)
        return 3
    return 0


def cmd_smoke(args: argparse.Namespace) -> int:
    """Run the ideal-deck smoke scenarios and grade them (harness/smoke.py).

    Skips with exit 0 when the PDK or ngspice is not installed; a broken
    limits file, a malformed ``sim/pdk.json`` and toolchain drift exit
    nonzero like any other error.
    """
    try:
        lim = load_limits(args.limits or None)
    except LimitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    reason = smoke.missing_tools()
    if reason is not None:
        print(f"SKIP: smoke needs the PDK and ngspice: {reason}")
        return 0
    try:
        pdk = find_pdk(SIM_DIR)
    except PdkConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    rc = _toolchain_preflight(pdk, args.allow_toolchain_drift)
    if rc:
        return rc
    report = smoke.run_scenarios(pdk, lim, workdir_root=args.workdir or None)
    for line in report.lines():
        print(line)
    return 0 if report.ok else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="sim-harness", description=__doc__)
    parser.add_argument("--version", action="version", version=f"sim-harness-core {HARNESS_VERSION}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="list experiments with a testbench")
    p_list.set_defaults(func=cmd_list)

    p_smoke = sub.add_parser(
        "smoke",
        help="run the ideal-deck smoke scenarios (sim/smoke-*/) through ngspice and "
             "grade their waveforms; skips with exit 0 when the PDK or ngspice is missing",
    )
    p_smoke.add_argument("--limits", default="",
                         help="grader limits file (default sim/limits.json)")
    p_smoke.add_argument("--workdir", default="",
                         help="parent for the scenarios' scratch workspaces "
                              "(default: sim/<slug>/_build/)")
    p_smoke.add_argument("--allow-toolchain-drift", action="store_true",
                         help="proceed despite toolchain drift (malformed pins still fail)")
    p_smoke.set_defaults(func=cmd_smoke)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
