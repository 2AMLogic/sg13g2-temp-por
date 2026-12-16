"""Waveform graders for the IHP SG13G2 temperature-sensor + POR canary.

BLOCK-SPECIFIC. The generic core (``runner.py``) simulates one PVT point and
parses scalar ``measure`` expressions; these graders read the *whole
transient* a testbench declares in its ``waveform`` block (``vdd``,
``por_raw``, ``rst_n`` ... -- one ``wrdata`` column per signal) and grade the
behaviour the project's startup discipline names, the way the sibling
canaries do (``2AMLogic/gf180-temp-por`` ``sim/por-vth`` / ``por-brownout`` /
``por-output-chain-floor``, ``2AMLogic/sky130-temp-por``
``sim/supply-ramp-top/ramp_checker.py`` / ``brownout-top/brownout_checker.py``),
retargeted to the 1.2 V rail:

* :func:`grade_thresholds` -- ``V_POR,rise`` (the supply at which the
  comparator releases) and ``V_POR,fall`` (the supply at which it asserts)
  on the comparator decision node ``por_raw``, and their hysteresis.
* :func:`grade_chatter` -- false-chatter count on ``RST_N``: assertions that
  begin while the supply is still above the highest legitimate assert
  threshold, and runt (partial) releases.
* :func:`grade_reset_floor` -- ``RST_N`` is a valid low
  (``V(RST_N) <= min(ratio * VDD, V_abs)``) at every asserted sample with
  ``VDD >= floor``, i.e. the minimum supply the reset is guaranteed valid
  down to.
* :func:`grade_brownout` -- each supply dip is classified (must assert / must
  be rejected / either) from its own depth and dwell, then ``RST_N`` is held
  to that verdict: assert in time and valid-low for a qualifying dip, no
  assertion for a rejectable one, and a full regenerated reset pulse and
  exactly one re-release after every assertion.
* :func:`grade_temperature` -- the temperature error a 1-point trim leaves,
  across ``-40 .. +125 C``: the gain is trimmed at one reference
  temperature and the residual ``T_hat - T`` is bounded at every other.

No limit is hardcoded here. Every threshold comes from a :class:`Limits`
loaded from a config file (:func:`load_limits`, ``sim/limits.json``), so the
ratified bounds drop in without touching a grader.

Verdicts, in precedence order (a higher one always wins, in one grade and
when grades are aggregated with :func:`worst`):

``ERROR``       the waveform cannot be graded at all -- a required signal is
                missing, the data is non-finite, too short, or time is not
                strictly increasing (:class:`WaveformError`).
``FAIL``        a resolved failure; ``codes`` name it.
``UNRESOLVED``  no failure was detected but the evidence cannot support a
                pass: the sample gap across the grading window exceeds the
                grader's resolution limit, or the stimulus does not contain
                what the grader needs (no dip, no released baseline).
``PASS``        none of the above.

A detected failure stays ``FAIL`` even when the resolution check also
trips; the resolution check exists to stop a false ``PASS``, never to
excuse a failure.
"""

from __future__ import annotations

import json
import math
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from .pdk import SIM_DIR
from .strict_json import no_duplicate_keys

#: Default limits file: ``sim/limits.json`` beside ``sim/pdk.json``.
LIMITS_FILENAME = "limits.json"
LIMITS_PATH = SIM_DIR / LIMITS_FILENAME

VERDICTS = ("PASS", "FAIL", "UNRESOLVED", "ERROR")

#: Verdict precedence, lowest first.
_VERDICT_RANK = {"PASS": 0, "UNRESOLVED": 1, "FAIL": 2, "ERROR": 3}

#: Kelvin offset of the Celsius scale.
CELSIUS_OFFSET_K = 273.15


# ---------------------------------------------------------------------------
# Waveform
# ---------------------------------------------------------------------------


class WaveformError(ValueError):
    """A waveform no grader can read: malformed, non-finite or too short."""


@dataclass(frozen=True)
class Waveform:
    """One simulation's saved vectors: a strictly increasing time axis and
    named signals, each with one sample per time point."""

    time: tuple[float, ...]
    signals: Mapping[str, tuple[float, ...]]

    def __post_init__(self) -> None:
        t = self.time
        if len(t) < 2:
            raise WaveformError(f"waveform has {len(t)} sample(s); at least 2 are needed")
        if any(not math.isfinite(x) for x in t):
            raise WaveformError("time axis has a non-finite sample")
        if any(t[i + 1] <= t[i] for i in range(len(t) - 1)):
            raise WaveformError("time axis is not strictly increasing")
        for name, y in self.signals.items():
            if len(y) != len(t):
                raise WaveformError(
                    f"signal {name!r} has {len(y)} sample(s) for {len(t)} time point(s)"
                )
            if any(not math.isfinite(x) for x in y):
                raise WaveformError(f"signal {name!r} has a non-finite sample")

    @property
    def n(self) -> int:
        return len(self.time)

    def signal(self, name: str) -> tuple[float, ...]:
        """Signal ``name``, or :class:`WaveformError` when it was not saved."""
        try:
            return tuple(self.signals[name])
        except KeyError:
            raise WaveformError(
                f"waveform lacks the {name!r} signal (saved: {', '.join(sorted(self.signals)) or 'none'})"
            ) from None

    def max_sample_gap(self, t_from: float | None = None, t_to: float | None = None) -> float:
        """Largest gap between adjacent samples overlapping ``[t_from, t_to]``
        (open ends when ``None``) -- a gap straddling a window edge counts,
        since the edge is resolved no better than that gap allows;
        ``0.0`` when no gap overlaps."""
        t = self.time
        gaps = [
            t[i + 1] - t[i]
            for i in range(len(t) - 1)
            if (t_from is None or t[i + 1] >= t_from) and (t_to is None or t[i] <= t_to)
        ]
        return max(gaps) if gaps else 0.0

    def sample_gap_at(self, when: float) -> float:
        """Gap of the sample interval ``(t[k-1], t[k]]`` containing ``when``
        (clamped to the first/last interval) -- the interval a crossing at
        ``when`` was interpolated on. A crossing exactly on a sample belongs
        to the interval that ends there, as :func:`crossings` reports it."""
        t = self.time
        if when <= t[0]:
            return t[1] - t[0]
        if when >= t[-1]:
            return t[-1] - t[-2]
        lo, hi = 0, len(t) - 1
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if t[mid] < when:
                lo = mid
            else:
                hi = mid
        return t[hi] - t[lo]


def load_wrdata(path: Path | str, names: Sequence[str]) -> Waveform:
    """Read an ngspice ``wrdata`` file written with ``set wr_singlescale``
    and ``set wr_vecnames`` (the form :func:`runner.compose_deck` emits):
    a header naming the scale and one column per vector, then one row per
    sample. ``names`` are the canonical signal names of the columns in
    order; the column count must match or the file is refused -- a grader
    must never read a column by the wrong name.
    """
    path = Path(path)
    try:
        text = path.read_text()
    except OSError as exc:
        raise WaveformError(f"cannot read waveform {path}: {exc}") from exc
    lines = text.splitlines()
    header: list[str] | None = None
    rows: list[list[float]] = []
    for lineno, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped:
            continue
        if header is None:
            header = stripped.split()
            expected = len(names) + 1
            if len(header) != expected:
                raise WaveformError(
                    f"{path}: header names {len(header)} column(s) ({' '.join(header)}); "
                    f"expected the scale plus {len(names)} signal(s): {', '.join(names)}"
                )
            continue
        tokens = stripped.split()
        if len(tokens) != len(names) + 1:
            raise WaveformError(
                f"{path}: line {lineno} has {len(tokens)} value(s), expected {len(names) + 1}"
            )
        try:
            rows.append([float(tok) for tok in tokens])
        except ValueError as exc:
            raise WaveformError(f"{path}: line {lineno} has a non-numeric value: {exc}") from exc
    if header is None:
        raise WaveformError(f"{path}: empty waveform file")
    columns = list(zip(*rows)) if rows else []
    if not columns:
        raise WaveformError(f"{path}: waveform has a header but no samples")
    return Waveform(
        time=tuple(columns[0]),
        signals={name: tuple(col) for name, col in zip(names, columns[1:])},
    )


def waveform(time: Sequence[float], **signals: Sequence[float]) -> Waveform:
    """Build a :class:`Waveform` from sequences (tests and synthetic data)."""
    return Waveform(time=tuple(float(x) for x in time),
                    signals={k: tuple(float(x) for x in v) for k, v in signals.items()})


# ---------------------------------------------------------------------------
# Primitives (linear interpolation on the saved samples)
# ---------------------------------------------------------------------------


def interp_cross(t0: float, y0: float, t1: float, y1: float, level: float) -> float:
    """Time ``level`` is crossed on the segment ``(t0, y0)-(t1, y1)``; ``t1``
    for a flat segment."""
    if y1 == y0:
        return t1
    return t0 + (level - y0) * (t1 - t0) / (y1 - y0)


def crossings(
    t: Sequence[float], y: Sequence[float], level: float, direction: str, t_from: float = 0.0
) -> list[float]:
    """Interpolated times ``y`` crosses ``level`` (``"rise"`` or ``"fall"``)
    strictly after ``t_from``."""
    out: list[float] = []
    for i in range(1, len(t)):
        if t[i] <= t_from:
            continue
        a, b = y[i - 1], y[i]
        if direction == "rise" and a < level <= b:
            out.append(interp_cross(t[i - 1], a, t[i], b, level))
        elif direction == "fall" and a > level >= b:
            out.append(interp_cross(t[i - 1], a, t[i], b, level))
    return out


def interp_at(t: Sequence[float], y: Sequence[float], when: float) -> float:
    """Piecewise-linear value of ``y`` at ``when`` (clamped to the end samples)."""
    if when <= t[0]:
        return y[0]
    if when >= t[-1]:
        return y[-1]
    lo, hi = 0, len(t) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if t[mid] <= when:
            lo = mid
        else:
            hi = mid
    return y[lo] + (when - t[lo]) * (y[hi] - y[lo]) / (t[hi] - t[lo]) if t[hi] != t[lo] else y[hi]


def schmitt(
    t: Sequence[float],
    y: Sequence[float],
    lo: float,
    hi: float,
    init_high: bool = False,
    t_from: float = 0.0,
) -> tuple[list[float], list[float]]:
    """``(rise_times, fall_times)`` of a two-threshold detector on ``y``:
    a rise is a crossing up through ``hi`` while low, a fall a crossing down
    through ``lo`` while high. Starting state ``init_high``."""
    state = init_high
    rises: list[float] = []
    falls: list[float] = []
    for i in range(1, len(t)):
        if t[i] <= t_from:
            continue
        a, b = y[i - 1], y[i]
        if not state and b >= hi:
            rises.append(interp_cross(t[i - 1], a, t[i], b, hi) if a < hi else t[i])
            state = True
        elif state and b <= lo:
            falls.append(interp_cross(t[i - 1], a, t[i], b, lo) if a > lo else t[i])
            state = False
    return rises, falls


def episodes_below(
    t: Sequence[float], y: Sequence[float], level: float, t_from: float = 0.0
) -> list[dict]:
    """Contiguous intervals where ``y < level`` after ``t_from``, each as
    ``{"t_start", "t_end", "min", "duration"}`` with interpolated bounds.
    ``t_end`` is ``None`` for an interval still open at the last sample."""
    episodes: list[dict] = []
    start: float | None = None
    low = math.inf
    for i in range(1, len(t)):
        a, b = y[i - 1], y[i]
        if t[i] <= t_from:
            continue
        if start is None:
            if b < level:
                start = interp_cross(t[i - 1], a, t[i], b, level) if a >= level else t[i - 1]
                low = b
        else:
            low = min(low, b)
            if b >= level:
                episodes.append({
                    "t_start": start,
                    "t_end": interp_cross(t[i - 1], a, t[i], b, level),
                    "min": low,
                })
                start = None
    if start is not None:
        episodes.append({"t_start": start, "t_end": None, "min": low})
    for ep in episodes:
        ep["duration"] = None if ep["t_end"] is None else ep["t_end"] - ep["t_start"]
    return episodes


def runt_episodes(t: Sequence[float], y: Sequence[float], v_runt: float, v_ih: float) -> int:
    """Episodes where ``y`` rises above ``v_runt`` while asserted and returns
    to or below ``v_runt`` without ever reaching ``v_ih`` -- a partial
    release."""
    count = 0
    inside = False
    peak = 0.0
    for value in y[1:]:
        if not inside and value > v_runt:
            inside, peak = True, value
        elif inside:
            peak = max(peak, value)
            if value <= v_runt:
                if peak < v_ih:
                    count += 1
                inside = False
    return count


# ---------------------------------------------------------------------------
# Limits (every bound comes from a config file -- none is hardcoded)
# ---------------------------------------------------------------------------


class LimitError(ValueError):
    """The limits file exists but cannot be used."""


@dataclass(frozen=True)
class Limits:
    """Grading limits, as loaded by :func:`load_limits`.

    ``*_frac`` levels are fractions of the waveform's final (peak) supply.
    The threshold, chatter, floor and brown-out groups carry their own
    ``max_sample_gap_s``: the largest sample gap the grader tolerates over
    the window it judges, beyond which a point with no detected failure is
    ``UNRESOLVED`` rather than ``PASS``.
    """

    rst_n_vih_frac: float
    rst_n_vil_frac: float
    rst_n_runt_frac: float
    por_mid_frac: float
    vpor_rise_min_v: float
    vpor_rise_max_v: float
    vpor_fall_min_v: float
    vpor_fall_max_v: float
    v_hys_min_v: float
    thresholds_max_sample_gap_s: float
    max_false_chatter: int
    chatter_max_sample_gap_s: float
    reset_floor_min_v: float
    reset_low_ratio_max: float
    reset_low_abs_max_v: float
    reset_floor_settle_s: float
    reset_floor_max_sample_gap_s: float
    brownout_recover_frac: float
    brownout_dip_min_s: float
    brownout_reject_max_s: float
    brownout_assert_max_s: float
    brownout_pulse_min_s: float
    brownout_max_sample_gap_s: float
    temp_min_c: float
    temp_max_c: float
    temp_trim_c: float
    temp_trim_tolerance_c: float
    temp_max_abs_error_c: float
    temp_max_gap_c: float

    def rst_n_levels(self, final_supply_v: float) -> tuple[float, float, float]:
        """``(V_IH, V_IL, V_RUNT)`` of ``RST_N`` at a supply of ``final_supply_v``."""
        return (self.rst_n_vih_frac * final_supply_v,
                self.rst_n_vil_frac * final_supply_v,
                self.rst_n_runt_frac * final_supply_v)

    def valid_low_max_v(self, vdd_v: float) -> float:
        """Highest ``RST_N`` that still counts as a valid low at supply ``vdd_v``."""
        return min(self.reset_low_ratio_max * vdd_v, self.reset_low_abs_max_v)


#: ``(section, key, field, kind)`` of every limit, where ``field`` is the
#: :class:`Limits` attribute and ``kind`` is ``"number"`` or ``"int"``. The
#: limits file must carry all of them; anything else is a typo.
_LIMIT_SCHEMA: tuple[tuple[str, str, str, str], ...] = (
    ("levels", "rst_n_vih_frac", "rst_n_vih_frac", "number"),
    ("levels", "rst_n_vil_frac", "rst_n_vil_frac", "number"),
    ("levels", "rst_n_runt_frac", "rst_n_runt_frac", "number"),
    ("levels", "por_mid_frac", "por_mid_frac", "number"),
    ("thresholds", "vpor_rise_min_v", "vpor_rise_min_v", "number"),
    ("thresholds", "vpor_rise_max_v", "vpor_rise_max_v", "number"),
    ("thresholds", "vpor_fall_min_v", "vpor_fall_min_v", "number"),
    ("thresholds", "vpor_fall_max_v", "vpor_fall_max_v", "number"),
    ("thresholds", "v_hys_min_v", "v_hys_min_v", "number"),
    ("thresholds", "max_sample_gap_s", "thresholds_max_sample_gap_s", "number"),
    ("chatter", "max_false_chatter", "max_false_chatter", "int"),
    ("chatter", "max_sample_gap_s", "chatter_max_sample_gap_s", "number"),
    ("reset_floor", "vdd_min_v", "reset_floor_min_v", "number"),
    ("reset_floor", "low_ratio_max", "reset_low_ratio_max", "number"),
    ("reset_floor", "low_abs_max_v", "reset_low_abs_max_v", "number"),
    ("reset_floor", "settle_s", "reset_floor_settle_s", "number"),
    ("reset_floor", "max_sample_gap_s", "reset_floor_max_sample_gap_s", "number"),
    ("brownout", "recover_frac", "brownout_recover_frac", "number"),
    ("brownout", "dip_min_s", "brownout_dip_min_s", "number"),
    ("brownout", "reject_max_s", "brownout_reject_max_s", "number"),
    ("brownout", "assert_max_s", "brownout_assert_max_s", "number"),
    ("brownout", "pulse_min_s", "brownout_pulse_min_s", "number"),
    ("brownout", "max_sample_gap_s", "brownout_max_sample_gap_s", "number"),
    ("temperature", "min_c", "temp_min_c", "number"),
    ("temperature", "max_c", "temp_max_c", "number"),
    ("temperature", "trim_c", "temp_trim_c", "number"),
    ("temperature", "trim_tolerance_c", "temp_trim_tolerance_c", "number"),
    ("temperature", "max_abs_error_c", "temp_max_abs_error_c", "number"),
    ("temperature", "max_gap_c", "temp_max_gap_c", "number"),
)
LIMIT_SECTIONS: tuple[str, ...] = tuple(dict.fromkeys(s for s, _, _, _ in _LIMIT_SCHEMA))


def _finite(value, where: str, source: str, *, integer: bool = False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise LimitError(
            f"{source}: {where} must be a {'whole ' if integer else ''}number, "
            f"got {type(value).__name__} {value!r}"
        )
    number = float(value)
    if not math.isfinite(number):
        raise LimitError(f"{source}: {where} must be finite, got {value!r}")
    if integer and number != int(number):
        raise LimitError(f"{source}: {where} must be a whole number, got {value!r}")
    return int(number) if integer else number


def validate_limits(doc: object, source: str = "limits") -> Limits:
    """Validate a limits mapping (the parsed file, or one built in code) and
    return it as :class:`Limits`. Every key must be present and finite;
    fractions must lie in ``(0, 1)``, bounds must be ordered, durations
    positive, and the ``RST_N`` thresholds must not overlap."""
    if not isinstance(doc, dict):
        raise LimitError(f"{source} must contain a JSON object")
    unknown_sections = sorted(
        str(k) for k in doc if not str(k).startswith("_") and k not in LIMIT_SECTIONS
    )
    if unknown_sections:
        raise LimitError(
            f"{source}: unknown section(s) {', '.join(map(repr, unknown_sections))}; "
            f"known: {', '.join(LIMIT_SECTIONS)} (prefix commentary keys with '_')"
        )
    values: dict[str, float | int] = {}
    for section in LIMIT_SECTIONS:
        block = doc.get(section)
        if block is None:
            raise LimitError(f"{source}: missing section {section!r}")
        if not isinstance(block, dict):
            raise LimitError(
                f"{source}: section {section!r} must be an object, got {type(block).__name__}"
            )
        entries = [(key, field_, kind) for sec, key, field_, kind in _LIMIT_SCHEMA if sec == section]
        unknown = sorted(set(block) - {key for key, _, _ in entries})
        if unknown:
            raise LimitError(
                f"{source}: section {section!r} has unknown key(s) {', '.join(map(repr, unknown))}; "
                f"known: {', '.join(key for key, _, _ in entries)}"
            )
        for key, field_, kind in entries:
            if key not in block:
                raise LimitError(f"{source}: section {section!r} is missing {key!r}")
            values[field_] = _finite(block[key], f"{section}.{key}", source, integer=(kind == "int"))

    def v(name: str):
        return values[name]

    problems: list[str] = []
    for name in ("rst_n_vih_frac", "rst_n_vil_frac", "rst_n_runt_frac", "por_mid_frac",
                 "brownout_recover_frac", "reset_low_ratio_max"):
        if not 0 < v(name) < 1:
            problems.append(f"{name} must be a fraction in (0, 1), got {v(name)!r}")
    if not v("rst_n_runt_frac") < v("rst_n_vil_frac") < v("rst_n_vih_frac"):
        problems.append("levels: rst_n_runt_frac < rst_n_vil_frac < rst_n_vih_frac must hold")
    if v("vpor_rise_min_v") >= v("vpor_rise_max_v"):
        problems.append("thresholds: vpor_rise_min_v must be below vpor_rise_max_v")
    if v("vpor_fall_min_v") >= v("vpor_fall_max_v"):
        problems.append("thresholds: vpor_fall_min_v must be below vpor_fall_max_v")
    if v("vpor_fall_max_v") >= v("vpor_rise_min_v"):
        problems.append("thresholds: vpor_fall_max_v must be below vpor_rise_min_v (no overlap)")
    if v("v_hys_min_v") < 0:
        problems.append("thresholds: v_hys_min_v must not be negative")
    if v("max_false_chatter") < 0:
        problems.append("chatter: max_false_chatter must not be negative")
    if v("reset_floor_min_v") <= 0 or v("reset_low_abs_max_v") < 0:
        problems.append("reset_floor: vdd_min_v must be > 0 and low_abs_max_v >= 0")
    for name in ("thresholds_max_sample_gap_s", "chatter_max_sample_gap_s",
                 "reset_floor_settle_s", "reset_floor_max_sample_gap_s", "brownout_max_sample_gap_s",
                 "brownout_dip_min_s", "brownout_reject_max_s", "brownout_assert_max_s",
                 "brownout_pulse_min_s", "temp_trim_tolerance_c"):
        if v(name) <= 0:
            problems.append(f"{name} must be > 0")
    if v("brownout_reject_max_s") >= v("brownout_dip_min_s"):
        problems.append("brownout: reject_max_s must be below dip_min_s (a dip cannot both "
                        "have to be rejected and have to assert)")
    if v("temp_min_c") >= v("temp_max_c"):
        problems.append("temperature: min_c must be below max_c")
    if not v("temp_min_c") <= v("temp_trim_c") <= v("temp_max_c"):
        problems.append("temperature: trim_c must lie within [min_c, max_c]")
    if v("temp_max_abs_error_c") <= 0 or v("temp_max_gap_c") <= 0:
        problems.append("temperature: max_abs_error_c and max_gap_c must be > 0")
    if problems:
        raise LimitError(f"{source}: invalid limit(s):\n  - " + "\n  - ".join(problems))
    return Limits(**values)


def load_limits(path: Path | str | None = None) -> Limits:
    """Read, validate and return the graders' limits from ``path``
    (default ``sim/limits.json``). A file that declares the same key twice
    -- commentary keys included -- is refused (see :mod:`strict_json`)."""
    path = LIMITS_PATH if path is None else Path(path)
    try:
        text = path.read_text()
    except OSError as exc:
        raise LimitError(f"{path} cannot be read: {exc}") from exc
    try:
        doc = json.loads(text, object_pairs_hook=no_duplicate_keys)
    except ValueError as exc:
        raise LimitError(f"{path} is not valid JSON: {exc}") from exc
    return validate_limits(doc, str(path))


# ---------------------------------------------------------------------------
# Results
# ---------------------------------------------------------------------------


@dataclass
class Grade:
    """One grader's verdict on one waveform (or transfer curve).

    ``codes`` lists failure codes first, then unresolved reasons, in
    detection order; ``measurements`` carries every quantity the verdict was
    read from (``None`` where a crossing the stimulus never produced leaves
    one undefined).
    """

    grader: str
    verdict: str
    codes: list[str] = field(default_factory=list)
    measurements: dict[str, object] = field(default_factory=dict)
    detail: str = ""

    @property
    def passed(self) -> bool:
        return self.verdict == "PASS"

    def as_dict(self) -> dict:
        return {"grader": self.grader, "verdict": self.verdict, "codes": list(self.codes),
                "measurements": dict(self.measurements), "detail": self.detail}


def _verdict(codes: Sequence[str], issues: Sequence[str]) -> str:
    if codes:
        return "FAIL"
    if issues:
        return "UNRESOLVED"
    return "PASS"


def _format_measurements(measurements: Mapping[str, object]) -> str:
    def one(key: str, value) -> str:
        if isinstance(value, float):
            if value == 0 or abs(value) >= 1e4 or abs(value) < 1e-3:
                return f"{key}={value:.4g}"
            return f"{key}={value:.6g}"
        return f"{key}={value!r}"
    return " ".join(one(k, v) for k, v in measurements.items() if not isinstance(v, (list, dict)))


def describe(grade: Grade) -> str:
    """One line per grade, for a terminal or a record."""
    line = f"{grade.grader}: {grade.verdict}"
    if grade.codes:
        line += " (" + ", ".join(grade.codes) + ")"
    text = _format_measurements(grade.measurements)
    return line + (" -- " + text if text else "")


def worst(verdicts: Iterable[str]) -> str:
    """The highest-precedence verdict among ``verdicts``."""
    return max(verdicts, key=_VERDICT_RANK.__getitem__)


# ---------------------------------------------------------------------------
# Graders
# ---------------------------------------------------------------------------


def _signals(w: Waveform, lim: Limits, *names: str) -> tuple[tuple, tuple, dict, dict]:
    """``(time, vdd, levels, signals)`` for a POR waveform: the time axis, the
    supply, the ``RST_N`` levels ``{"ih", "il", "runt"}`` and the comparator
    mid level ``{"por_mid"}`` taken at the waveform's final (peak) supply,
    and the requested signals. Any missing signal is a :class:`WaveformError`
    naming it (the caller reports ``ERROR``)."""
    t = w.time
    vdd = w.signal("vdd")
    final = max(vdd)
    v_ih, v_il, v_runt = lim.rst_n_levels(final)
    levels = {"ih": v_ih, "il": v_il, "runt": v_runt, "por_mid": lim.por_mid_frac * final}
    return t, vdd, levels, {name: w.signal(name) for name in names}


def grade_thresholds(w: Waveform, lim: Limits, *, expect_fall: bool = True) -> Grade:
    """``V_POR,rise`` / ``V_POR,fall`` / hysteresis from the comparator's
    decision node ``por_raw``.

    ``por_raw`` must rise through its mid level once the supply has risen
    far enough (release) and -- when ``expect_fall`` -- fall through it again
    as the supply comes down (assert). Each threshold is the supply at that
    crossing, interpolated on the saved samples; the hysteresis is their
    difference. Any further crossing of ``por_raw`` is comparator chatter.
    The sample gap bracketing each crossing must be within
    ``thresholds.max_sample_gap_s`` for the reading to count.
    """
    g = Grade("thresholds", "ERROR")
    try:
        t, vdd, lv, sig = _signals(w, lim, "por_raw")
    except WaveformError as exc:
        g.detail = str(exc)
        return g
    por = sig["por_raw"]
    v_mid = lv["por_mid"]
    rises = crossings(t, por, v_mid, "rise")
    falls = crossings(t, por, v_mid, "fall")
    t_rise = rises[0] if rises else None
    t_fall = next((tf for tf in falls if t_rise is None or tf > t_rise), None)
    v_rise = interp_at(t, vdd, t_rise) if t_rise is not None else None
    v_fall = interp_at(t, vdd, t_fall) if t_fall is not None else None
    hys = v_rise - v_fall if v_rise is not None and v_fall is not None else None

    codes: list[str] = []
    if t_rise is None:
        codes.append("no_release")
    if expect_fall and t_fall is None:
        codes.append("no_assert")
    if v_rise is not None:
        if v_rise < lim.vpor_rise_min_v:
            codes.append("vpor_rise_below_min")
        if v_rise > lim.vpor_rise_max_v:
            codes.append("vpor_rise_above_max")
    if v_fall is not None:
        if v_fall < lim.vpor_fall_min_v:
            codes.append("vpor_fall_below_min")
        if v_fall > lim.vpor_fall_max_v:
            codes.append("vpor_fall_above_max")
    if hys is not None and hys < lim.v_hys_min_v:
        codes.append("hysteresis_below_min")
    extra = max(len(rises) - 1, 0) + max(len(falls) - (1 if t_fall is not None else 0), 0)
    if extra:
        codes.append("comparator_chatter")

    issues: list[str] = []
    for label, when in (("rise", t_rise), ("fall", t_fall)):
        if when is not None and w.sample_gap_at(when) > lim.thresholds_max_sample_gap_s:
            issues.append(
                f"{label} crossing bracketed by a {w.sample_gap_at(when):.3g} s sample gap "
                f"(limit {lim.thresholds_max_sample_gap_s:.3g} s)"
            )
    g.verdict = _verdict(codes, issues)
    g.codes = codes + issues
    g.measurements = {
        "vpor_rise_v": v_rise, "vpor_fall_v": v_fall, "v_hys_v": hys,
        "n_rise": len(rises), "n_fall": len(falls), "por_mid_v": v_mid,
        "final_supply_v": max(vdd),
    }
    return g


def grade_chatter(w: Waveform, lim: Limits) -> Grade:
    """False-chatter count on ``RST_N``.

    ``RST_N`` is released once its Schmitt state goes high (a rising
    ``V_IH`` crossing) and asserted again on a falling ``V_IL`` crossing.
    An assertion that begins while ``VDD`` is still at or above
    ``vpor_fall_max_v`` -- the highest supply any legitimate assert may
    occur at -- is false chatter; so is a runt (a partial release that
    returns without reaching ``V_IH``) and a release below
    ``vpor_rise_min_v``. The released window must be resolved finer than
    ``chatter.max_sample_gap_s`` for a clean count to be a ``PASS``.
    """
    g = Grade("chatter", "ERROR")
    try:
        t, vdd, lv, sig = _signals(w, lim, "rst_n")
    except WaveformError as exc:
        g.detail = str(exc)
        return g
    rst = sig["rst_n"]
    rises, falls = schmitt(t, rst, lv["il"], lv["ih"], init_high=False)
    false_asserts = [tf for tf in falls if interp_at(t, vdd, tf) >= lim.vpor_fall_max_v]
    early_releases = [tr for tr in rises if interp_at(t, vdd, tr) < lim.vpor_rise_min_v]
    runts = runt_episodes(t, rst, lv["runt"], lv["ih"])
    chatter = len(false_asserts) + len(early_releases) + runts

    codes: list[str] = []
    if not rises:
        codes.append("no_release")
    if false_asserts:
        codes.append("false_assertion")
    if early_releases:
        codes.append("early_release")
    if runts:
        codes.append("runt_release")
    if chatter > lim.max_false_chatter:
        codes.append("false_chatter_exceeds_limit")
    issues: list[str] = []
    if rises:
        gap = w.max_sample_gap(t_from=rises[0])
        if gap > lim.chatter_max_sample_gap_s:
            issues.append(
                f"max sample gap {gap:.3g} s after the first release exceeds "
                f"{lim.chatter_max_sample_gap_s:.3g} s"
            )
    g.verdict = _verdict(codes, issues)
    g.codes = codes + issues
    g.measurements = {
        "false_chatter": chatter,
        "false_assertions": len(false_asserts),
        "early_releases": len(early_releases),
        "runt_releases": runts,
        "n_release": len(rises),
        "n_assert": len(falls),
        "max_false_chatter": lim.max_false_chatter,
    }
    return g


def _asserted_intervals(
    t: Sequence[float], rises: Sequence[float], falls: Sequence[float], init_high: bool = False
) -> list[tuple[float, float]]:
    """``[start, end]`` spans over which ``RST_N`` is asserted: from the
    first sample (unless it starts released, ``init_high``) to the first
    release, between each assert and the next release, and from the last
    assert to the end when it is never released."""
    events = sorted([(r, "rise") for r in rises] + [(f, "fall") for f in falls])
    spans: list[tuple[float, float]] = []
    start: float | None = None if init_high else t[0]
    for when, kind in events:
        if kind == "rise":
            if start is not None:
                spans.append((start, when))
            start = None
        else:
            start = when
    if start is not None:
        spans.append((start, t[-1]))
    return [(a, b) for a, b in spans if b > a]


def _settled_samples(t: Sequence[float], edges: Sequence[float], settle_s: float) -> set[int]:
    """Indices of the samples at least ``settle_s`` away from every edge in
    ``edges``. The samples within ``settle_s`` of a release or assert edge
    hold a mid-transition value, not a logic level: a level check must
    neither read them as a violation nor lean on them as evidence."""
    out: set[int] = set()
    for i, ti in enumerate(t):
        if all(abs(ti - edge) >= settle_s for edge in edges):
            out.add(i)
    return out


def _invalid_low_samples(t, vdd, rst, edges, settle_s, t_from, t_to, lim) -> tuple[int, int]:
    """``(violations, covered)``: settled samples in ``[t_from, t_to]`` with
    ``VDD >= reset_floor.vdd_min_v`` whose ``RST_N`` is not a valid low."""
    settled = _settled_samples(t, edges, settle_s)
    violations = covered = 0
    for i, (ti, vi, ri) in enumerate(zip(t, vdd, rst)):
        if i not in settled or not (t_from <= ti <= t_to) or vi < lim.reset_floor_min_v:
            continue
        covered += 1
        if ri > lim.valid_low_max_v(vi):
            violations += 1
    return violations, covered


def grade_reset_floor(w: Waveform, lim: Limits) -> Grade:
    """``RST_N`` valid low down to ``reset_floor.vdd_min_v``.

    While ``RST_N`` is asserted (from the start until its first release, and
    again after every assert) every sample with ``VDD >= vdd_min_v`` must
    have ``V(RST_N) <= min(low_ratio_max * VDD, low_abs_max_v)``; samples
    within ``reset_floor.settle_s`` of a release or assert edge are
    mid-transition and are not read. Passing requires a settled sample at the
    floor or adjacent settled samples bracketing it in one asserted span.
    For a bracket the reset level is interpolated at the floor. All asserted
    spans must meet ``reset_floor.max_sample_gap_s``.
    """
    g = Grade("reset_floor", "ERROR")
    try:
        t, vdd, lv, sig = _signals(w, lim, "rst_n")
    except WaveformError as exc:
        g.detail = str(exc)
        return g
    rst = sig["rst_n"]
    # A waveform that starts with RST_N already high has no asserted start.
    rises, falls = schmitt(t, rst, lv["il"], lv["ih"], init_high=rst[0] >= lv["ih"])
    spans = _asserted_intervals(t, rises, falls, init_high=rst[0] >= lv["ih"])
    settled = _settled_samples(t, rises + falls, lim.reset_floor_settle_s)

    max_ratio = 0.0
    max_low = 0.0
    worst_vdd: float | None = None
    min_checked_vdd: float | None = None
    floor = lim.reset_floor_min_v
    floor_exercised = False
    invalid_at_floor = False
    violations = 0
    covered = 0
    for (a, b) in spans:
        for i, (ti, vi, ri) in enumerate(zip(t, vdd, rst)):
            # A sample within settle_s of a release or assert edge holds a
            # mid-transition value, not a level: neither a violation nor evidence.
            if i not in settled or not (a <= ti <= b):
                continue
            if vi == floor:
                floor_exercised = True
            elif (i > 0 and i - 1 in settled and t[i - 1] >= a
                  and ti - t[i - 1] <= lim.reset_floor_max_sample_gap_s):
                previous_vdd = vdd[i - 1]
                if min(previous_vdd, vi) < floor < max(previous_vdd, vi):
                    fraction = (floor - previous_vdd) / (vi - previous_vdd)
                    level = rst[i - 1] + fraction * (ri - rst[i - 1])
                    invalid_at_floor |= level > lim.valid_low_max_v(floor)
                    floor_exercised = True
            if vi < floor:
                continue
            covered += 1
            min_checked_vdd = vi if min_checked_vdd is None else min(min_checked_vdd, vi)
            ratio = ri / vi
            if ri > lim.valid_low_max_v(vi):
                violations += 1
            if worst_vdd is None or ratio > max_ratio:
                max_ratio, max_low, worst_vdd = ratio, ri, vi
    codes: list[str] = []
    if violations:
        codes.append("invalid_low_above_floor")
    if invalid_at_floor:
        codes.append("invalid_low_at_floor")
    issues: list[str] = []
    if not covered:
        issues.append(f"no asserted sample with VDD >= {floor:g} V")
    else:
        if not floor_exercised:
            issues.append(f"settled asserted samples do not reach or bracket the {floor:g} V floor")
        gaps = [w.max_sample_gap(t_from=a, t_to=b) for a, b in spans]
        gap = max(gaps)
        if gap > lim.reset_floor_max_sample_gap_s:
            issues.append(
                f"max sample gap {gap:.3g} s in the asserted spans exceeds "
                f"{lim.reset_floor_max_sample_gap_s:.3g} s"
            )
    g.verdict = _verdict(codes, issues)
    g.codes = codes + issues
    g.measurements = {
        "floor_vdd_v": floor,
        "min_checked_vdd_v": min_checked_vdd,
        "floor_exercised": floor_exercised,
        "max_low_ratio": max_ratio,
        "max_rst_n_v": max_low,
        "max_rst_n_at_vdd_v": worst_vdd,
        "n_violations": violations,
        "n_samples_covered": covered,
    }
    return g


def grade_brownout(w: Waveform, lim: Limits) -> Grade:
    """Brown-out pulse rejection and assertion on a dip-and-recover waveform.

    After a released baseline, every episode of ``VDD`` below
    ``brownout.recover_frac`` of the final supply is one dip, with its
    depth, width and the dwell it spends below ``vpor_fall_max_v``
    (interpolated). A dip is *qualifying* when that dwell is at least
    ``dip_min_s`` and ``RST_N`` must assert within ``assert_max_s`` of its
    start; *rejectable* when its whole width is under ``reject_max_s`` and
    ``RST_N`` must not assert; anything in between may do either. Every
    assertion requires settled valid-low evidence at or above the reset
    floor and must end in exactly one re-release at least ``pulse_min_s``
    later and before the next dip. Each dip must show supply recovery and
    meet ``brownout.max_sample_gap_s``.
    """
    g = Grade("brownout", "ERROR")
    try:
        t, vdd, lv, sig = _signals(w, lim, "rst_n")
    except WaveformError as exc:
        g.detail = str(exc)
        return g
    rst = sig["rst_n"]
    rst_starts_released = rst[0] >= lv["ih"]
    rises, falls = schmitt(t, rst, lv["il"], lv["ih"], init_high=rst_starts_released)
    v_recover = lim.brownout_recover_frac * max(vdd)
    if vdd[0] >= v_recover:
        baseline_t = t[0]  # already recovered: the first dip is a dip, not the ramp
    else:
        baseline = crossings(t, vdd, v_recover, "rise")
        baseline_t = baseline[0] if baseline else 0.0
    dips = episodes_below(t, vdd, v_recover, t_from=baseline_t)

    codes: list[str] = []
    issues: list[str] = []
    if not dips:
        issues.append(f"no supply dip below {v_recover:.4g} V after the baseline")
    first_release = t[0] if rst_starts_released else (rises[0] if rises else None)
    if first_release is None:
        issues.append("RST_N never releases (no viable baseline)")
        dips = []
    elif dips and first_release >= dips[0]["t_start"] and not rst_starts_released:
        issues.append("RST_N was not released before the first dip (no viable baseline)")
        dips = []
    rows: list[dict] = []
    below_assert_level = episodes_below(t, vdd, lim.vpor_fall_max_v, t_from=t[0])
    for index, dip in enumerate(dips):
        t_start = dip["t_start"]
        t_end = dip["t_end"]
        observed_end = t_end if t_end is not None else t[-1]
        next_dip = dips[index + 1]["t_start"] if index + 1 < len(dips) else math.inf
        window_end = min(next_dip, t[-1])
        dwell = 0.0
        for episode in below_assert_level:
            end = episode["t_end"] if episode["t_end"] is not None else t[-1]
            dwell += max(0.0, min(end, observed_end) - max(episode["t_start"], t_start))
        width = dip["duration"]
        qualifying = dwell >= lim.brownout_dip_min_s
        rejectable = width is not None and width < lim.brownout_reject_max_s and not qualifying
        asserts = [tf for tf in falls if t_start <= tf < next_dip]
        releases = [tr for tr in rises if t_start <= tr < next_dip]
        tag = f"dip{index + 1}"
        row: dict = {
            "dip": index + 1, "t_start_s": t_start, "depth_v": dip["min"],
            "t_end_s": t_end,
            "width_s": width, "dwell_below_assert_v_s": dwell,
            "qualifying": qualifying, "rejectable": rejectable,
            "asserted": False, "n_assert": len(asserts), "n_release": len(releases),
            "t_reassert_s": (asserts[0] - t_start) if asserts else None,
            "pulse_s": (releases[0] - asserts[0]) if asserts and releases else None,
        }
        if t_end is None:
            issues.append(f"{tag}:supply_recovery_not_observed")
        if qualifying:
            if not asserts and (t_end is not None or observed_end - t_start >= lim.brownout_assert_max_s):
                codes.append(f"{tag}:missed_assertion")
            elif asserts and asserts[0] - t_start > lim.brownout_assert_max_s:
                codes.append(f"{tag}:late_assertion")
        if rejectable and asserts:
            codes.append(f"{tag}:spurious_assertion")
        if len(asserts) > 1:
            codes.append(f"{tag}:reassert_chatter")
        if asserts:
            invalid, covered = _invalid_low_samples(
                t, vdd, rst, rises + falls, lim.reset_floor_settle_s, asserts[0],
                releases[0] if releases else window_end, lim,
            )
            row["n_invalid_low"] = invalid
            row["n_low_samples_checked"] = covered
            row["asserted"] = covered > invalid
            if not covered:
                issues.append(f"{tag}:no_valid_low_samples")
            if invalid:
                codes.append(f"{tag}:invalid_low_in_dip")
            if not releases and t_end is not None:
                codes.append(f"{tag}:no_recovery")
            if releases and releases[0] - asserts[0] < lim.brownout_pulse_min_s:
                codes.append(f"{tag}:pulse_too_short")
        gap = w.max_sample_gap(
            t_from=t_start,
            t_to=min(window_end, observed_end + lim.brownout_assert_max_s + lim.brownout_pulse_min_s),
        )
        row["max_sample_gap_s"] = gap
        if gap > lim.brownout_max_sample_gap_s:
            issues.append(
                f"{tag}: max sample gap {gap:.3g} s exceeds {lim.brownout_max_sample_gap_s:.3g} s"
            )
        rows.append(row)
    if rows and rows[-1]["t_end_s"] is not None and rst[-1] < lv["ih"]:
        codes.append("not_released_at_end")
    g.verdict = _verdict(codes, issues)
    g.codes = codes + issues
    summary = {
        "n_dips": len(rows),
        "n_qualifying": sum(1 for r in rows if r["qualifying"]),
        "n_rejectable": sum(1 for r in rows if r["rejectable"]),
        "n_asserted": sum(1 for r in rows if r["asserted"]),
    }
    g.measurements = {**summary, "dips": rows}
    return g


def grade_temperature(points: Iterable[tuple[float, float]], lim: Limits) -> Grade:
    """1-point-trimmed temperature error from a transfer curve.

    ``points`` are ``(T_C, V)`` samples of the sensor output. The gain is
    trimmed at the sample nearest ``temp_trim_c`` (``K = V / (T + 273.15)``);
    at every other sample the trimmed read ``T_hat = V / K - 273.15`` leaves
    ``err = T_hat - T``, and the largest ``|err|`` within
    ``[min_c, max_c]`` must not exceed ``max_abs_error_c``. The samples must
    reach both ends of the range with no adjacent gap over ``max_gap_c``,
    and include a point within ``trim_tolerance_c`` of the trim
    temperature, or the grade is ``UNRESOLVED`` rather than ``PASS``.
    """
    g = Grade("temperature", "ERROR")
    try:
        samples = sorted((float(tc), float(v)) for tc, v in points)
    except (TypeError, ValueError) as exc:
        g.detail = f"transfer points are not (T, V) numbers: {exc}"
        return g
    if len(samples) < 2:
        g.detail = f"transfer curve has {len(samples)} point(s); at least 2 are needed"
        return g
    if any(not math.isfinite(x) for pair in samples for x in pair):
        g.detail = "transfer curve has a non-finite point"
        return g
    temps = [tc for tc, _ in samples]
    if len(set(temps)) != len(temps):
        g.detail = "transfer curve repeats a temperature"
        return g

    codes: list[str] = []
    issues: list[str] = []
    if temps[0] > lim.temp_min_c or temps[-1] < lim.temp_max_c:
        issues.append(
            f"samples span {temps[0]:g}..{temps[-1]:g} C, not the required "
            f"{lim.temp_min_c:g}..{lim.temp_max_c:g} C"
        )
    gaps = [temps[i + 1] - temps[i] for i in range(len(temps) - 1)]
    max_gap = max(gaps)
    if max_gap > lim.temp_max_gap_c:
        issues.append(f"largest adjacent gap {max_gap:.4g} C exceeds {lim.temp_max_gap_c:.4g} C")
    trim_i = min(range(len(samples)), key=lambda i: abs(temps[i] - lim.temp_trim_c))
    trim_t, trim_v = samples[trim_i]
    if abs(trim_t - lim.temp_trim_c) > lim.temp_trim_tolerance_c:
        issues.append(
            f"nearest sample to the {lim.temp_trim_c:g} C trim point is {trim_t:g} C "
            f"(more than {lim.temp_trim_tolerance_c:g} C away)"
        )
    gain = trim_v / (trim_t + CELSIUS_OFFSET_K) if trim_v else 0.0
    if gain <= 0:
        codes.append("nonpositive_gain")
    errors = [
        (v / gain - CELSIUS_OFFSET_K) - tc
        for i, (tc, v) in enumerate(samples)
        if i != trim_i and gain > 0 and lim.temp_min_c <= tc <= lim.temp_max_c
    ]
    worst = max((abs(e) for e in errors), default=None)
    if worst is not None and worst > lim.temp_max_abs_error_c:
        codes.append("error_exceeds_limit")
    if not errors:
        issues.append("no sample other than the trim point inside the range")
    g.verdict = _verdict(codes, issues)
    g.codes = codes + issues
    g.measurements = {
        "trim_t_c": trim_t, "trim_v": trim_v, "gain_v_per_k": gain,
        "max_abs_error_c": worst,
        "max_abs_error_limit_c": lim.temp_max_abs_error_c,
        "n_points": len(samples),
        "max_gap_c": max_gap,
    }
    return g
