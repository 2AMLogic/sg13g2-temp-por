"""Smoke verification: the ideal behavioral deck through ngspice and the graders.

BLOCK-SPECIFIC. ``python3 -m harness.cli smoke`` runs the four
``sim/smoke-*/`` testbenches -- the ideal stand-in of
``sim/decks/ideal_por_ptat.spice`` under the project's startup discipline
(a slow ``100 ms`` supply ramp, a fast ``10 us`` one, a brown-out
dip-and-recover, and a PTAT transfer sweep) -- once each, at one point
(``tt``, ``27 C``, ``1.2 V``), through the same deck composition and
ngspice invocation the real grid uses, then grades each saved waveform with
:mod:`harness.graders` against :func:`harness.graders.load_limits`.

It proves the harness -- PDK resolution, OSDI loading, corner sections,
waveform export and every grader -- works end to end on this host. It
proves nothing about the design: the deck is ideal and its answers are
known by construction.

When the PDK or ngspice is not installed the run *skips*: it writes
``SKIP: <reason>`` and exits 0, so a PDK-free unit-test CI stays green
while saying why. A broken limits file, a malformed ``sim/pdk.json`` or a
toolchain drift is never a skip; those exit nonzero.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .corners import CORNERS, PvtPoint
from .graders import (
    VERDICTS,
    Grade,
    Limits,
    Waveform,
    describe,
    grade_brownout,
    grade_chatter,
    grade_reset_floor,
    grade_temperature,
    grade_thresholds,
    load_wrdata,
    worst,
)
from .pdk import SIM_DIR, Pdk, PdkConfigError, PdkNotFound, find_pdk
from .runner import NgspiceMissing, PointResult, ngspice_version, run_point
from .testbench import freeze, load

#: The ideal behavioral model every smoke testbench instantiates; injected
#: ahead of the testbench include through runner.compose_deck's
#: ``extra_subckts`` extension point (a fragment may not ``.include``).
IDEAL_DECK = SIM_DIR / "decks" / "ideal_por_ptat.spice"

#: The one PVT point every smoke scenario runs at.
SMOKE_POINT = PvtPoint(corner=CORNERS["tt"], temp_c=27.0, vdd=1.2)


@dataclass(frozen=True)
class Scenario:
    """One smoke testbench and the graders its waveform is handed to."""

    slug: str
    graders: tuple[str, ...] = ()
    temperature: bool = False

    @property
    def directory(self) -> Path:
        return SIM_DIR / self.slug


#: Scenarios in run order. The slow ramp is saved at 50 us steps, far too
#: coarse to resolve microsecond chatter, so it feeds the threshold and
#: reset-floor graders only; the fast-ramp and brown-out waveforms are saved
#: at 5 ns and carry the chatter grade.
SCENARIOS: tuple[Scenario, ...] = (
    Scenario("smoke-por-slow", ("thresholds", "reset_floor")),
    Scenario("smoke-por-fast", ("thresholds", "chatter", "reset_floor")),
    Scenario("smoke-por-brownout", ("brownout", "chatter", "reset_floor")),
    Scenario("smoke-temp-transfer", temperature=True),
)

_GRADERS = {
    "thresholds": grade_thresholds,
    "chatter": grade_chatter,
    "reset_floor": grade_reset_floor,
    "brownout": grade_brownout,
}


def ideal_deck_subckts(_pdk: Pdk) -> list[str]:
    """``extra_subckts`` callable: the ideal behavioral model's text."""
    return [IDEAL_DECK.read_text()]


def missing_tools() -> str | None:
    """Why the smoke cannot run on this host -- the PDK or ngspice missing
    -- or ``None`` when both are present. The text is the skip reason."""
    try:
        find_pdk(SIM_DIR)
    except PdkNotFound as exc:
        first = str(exc).strip().splitlines()[0]
        return f"{first} (set SG13G2_PDK_PATH or PDK_ROOT to an IHP-Open-PDK install)"
    except PdkConfigError:
        return None  # a malformed sim/pdk.json is an error, never a skip
    try:
        ngspice_version()
    except NgspiceMissing as exc:
        return str(exc).splitlines()[0]
    return None


@dataclass
class SmokeReport:
    """Outcome of :func:`run_scenarios`: one grade per (scenario, grader)."""

    point: PvtPoint
    limits: Limits
    grades: list[tuple[Scenario, Grade]] = field(default_factory=list)
    results: dict[str, PointResult] = field(default_factory=dict)
    waves: dict[str, Waveform] = field(default_factory=dict)

    @property
    def verdict(self) -> str:
        """Highest-precedence grade, or ``"PASS"`` with no grades."""
        return worst((grade.verdict for _, grade in self.grades)) if self.grades else "PASS"

    @property
    def ok(self) -> bool:
        return bool(self.grades) and self.verdict == "PASS"

    def lines(self) -> list[str]:
        out = [
            f"smoke: point {self.point.corner_id} against sim/decks/{IDEAL_DECK.name}",
        ]
        for scenario, grade in self.grades:
            out.append(f"  {scenario.slug}: {describe(grade)}")
            if grade.verdict == "ERROR" and grade.detail:
                out.append(f"    {grade.detail}")
            result = self.results.get(scenario.slug)
            if result is not None and result.message:
                out.append(f"    ngspice: {result.message}")
        out.append(f"smoke: {self.verdict}")
        return out

    def as_dict(self) -> dict:
        return {
            "point": self.point.as_dict(),
            "deck": IDEAL_DECK.name,
            "verdict": self.verdict,
            "grades": [
                {"scenario": scenario.slug, **grade.as_dict()} for scenario, grade in self.grades
            ],
        }


def grade_waveform(scenario: Scenario, wave: Waveform, lim: Limits) -> list[Grade]:
    """Every grade ``scenario`` asks of ``wave`` (temperature scenarios read
    the transfer curve instead of a POR waveform)."""
    if scenario.temperature:
        tset = wave.signal("tset")
        ptat = wave.signal("ptat")
        return [grade_temperature(list(zip(tset, ptat)), lim)]
    return [_GRADERS[name](wave, lim) for name in scenario.graders]


def run_scenarios(
    pdk: Pdk,
    lim: Limits,
    workdir_root: Path | str | None = None,
    scenarios: tuple[Scenario, ...] = SCENARIOS,
) -> SmokeReport:
    """Simulate and grade every scenario; never raises for a simulation or
    grading problem (those become ``ERROR`` grades).

    Each scenario gets its own scratch workspace under
    ``sim/<slug>/_build/`` (or ``workdir_root/<slug>/``), kept for
    diagnosis; nothing is recorded under ``corners/`` or ``records/``.
    """
    report = SmokeReport(point=SMOKE_POINT, limits=lim)
    for scenario in scenarios:
        try:
            tb = load(scenario.directory)
        except (FileNotFoundError, ValueError) as exc:
            report.grades.append((scenario, Grade(scenario.slug, "ERROR", detail=str(exc))))
            continue
        parent = Path(workdir_root) / scenario.slug if workdir_root else tb.experiment_dir / "_build"
        workspace = _allocate_workspace(parent)
        if workspace is None:
            report.grades.append((scenario, Grade(scenario.slug, "ERROR", detail="no scratch workspace")))
            continue
        try:
            freeze(tb, workspace / "frozen")
        except OSError as exc:
            report.grades.append((scenario, Grade(scenario.slug, "ERROR", detail=f"freeze failed: {exc}")))
            continue
        result = run_point(
            tb, pdk, SMOKE_POINT, workspace, num_threads=1, extra_subckts=ideal_deck_subckts
        )
        report.results[scenario.slug] = result
        if result.status != "ok" or not result.has_waveform:
            detail = result.message or f"ngspice status {result.status}"
            if result.status == "ok":
                detail = "no waveform file was written"
            report.grades.append((scenario, Grade(scenario.slug, "ERROR", detail=detail)))
            continue
        try:
            wave = load_wrdata(result.wave_path, list(tb.waveform))
        except ValueError as exc:
            report.grades.append((scenario, Grade(scenario.slug, "ERROR", detail=str(exc))))
            continue
        report.waves[scenario.slug] = wave
        report.grades.extend((scenario, grade) for grade in grade_waveform(scenario, wave, lim))
    return report


def _allocate_workspace(parent: Path) -> Path | None:
    """An exclusive scratch directory under ``parent`` (see cli's
    ``_allocate_workspace``); ``None`` when it cannot be created."""
    import tempfile

    try:
        parent.mkdir(parents=True, exist_ok=True)
        return Path(tempfile.mkdtemp(prefix="smoke-", dir=parent))
    except OSError:
        return None


__all__ = [
    "IDEAL_DECK",
    "SCENARIOS",
    "SMOKE_POINT",
    "VERDICTS",
    "Scenario",
    "SmokeReport",
    "grade_waveform",
    "ideal_deck_subckts",
    "missing_tools",
    "run_scenarios",
]
