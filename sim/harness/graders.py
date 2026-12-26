"""Waveform graders for the IHP SG13G2 temperature-sensor + POR canary.

BLOCK-SPECIFIC. The generic core (``runner.py``) simulates one PVT point and
parses scalar ``measure`` expressions; these graders read the *whole
transient* a testbench declares in its ``waveform`` block (``vdd``,
``por_raw``, ``tset``, ``ptat`` -- one ``wrdata`` column per signal) and
grade the behaviour the project's startup discipline names, the way the
sibling canaries do (``2AMLogic/gf180-temp-por`` ``sim/por-vth``,
``2AMLogic/sky130-temp-por`` ``sim/supply-ramp-top/ramp_checker.py``),
retargeted to the 1.2 V rail:

* :func:`grade_thresholds` -- ``V_POR,rise`` (the supply at which the
  comparator releases) and ``V_POR,fall`` (the supply at which it asserts)
  on the comparator decision node ``por_raw``, and their hysteresis.
* :func:`grade_temperature` -- the temperature error a 1-point trim leaves,
  across ``-40 .. +125 C``: the gain is trimmed at one reference
  temperature and the residual ``T_hat - T`` is bounded at every other.

The ``RST_N`` pin's behaviour on the spec section 3 waveforms (valid low,
release timing, dip response) is not graded here: those checks, P1-P4, are
:mod:`harness.por_checks`, with their own bounds in
``sim/por-supply/limits.json``. Only :mod:`harness.smoke` calls these two
graders, on the ideal deck.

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
                pass: the sample gap bracketing a reading exceeds the
                grader's resolution limit, or the stimulus does not contain
                what the grader needs (a transfer curve that does not span
                the required range).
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


# ---------------------------------------------------------------------------
# Limits (every bound comes from a config file -- none is hardcoded)
# ---------------------------------------------------------------------------


class LimitError(ValueError):
    """The limits file exists but cannot be used."""


@dataclass(frozen=True)
class Limits:
    """Grading limits, as loaded by :func:`load_limits`.

    ``*_frac`` levels are fractions of the waveform's final (peak) supply.
    The threshold group carries its own ``max_sample_gap_s``: the largest
    sample gap the grader tolerates over the window it judges, beyond which
    a point with no detected failure is ``UNRESOLVED`` rather than ``PASS``.
    """

    por_mid_frac: float
    vpor_rise_min_v: float
    vpor_rise_max_v: float
    vpor_fall_min_v: float
    vpor_fall_max_v: float
    v_hys_min_v: float
    thresholds_max_sample_gap_s: float
    temp_min_c: float
    temp_max_c: float
    temp_trim_c: float
    temp_trim_tolerance_c: float
    temp_max_abs_error_c: float
    temp_max_gap_c: float


#: ``(section, key, field)`` of every limit, where ``field`` is the
#: :class:`Limits` attribute. The limits file must carry all of them;
#: anything else is a typo.
_LIMIT_SCHEMA: tuple[tuple[str, str, str], ...] = (
    ("levels", "por_mid_frac", "por_mid_frac"),
    ("thresholds", "vpor_rise_min_v", "vpor_rise_min_v"),
    ("thresholds", "vpor_rise_max_v", "vpor_rise_max_v"),
    ("thresholds", "vpor_fall_min_v", "vpor_fall_min_v"),
    ("thresholds", "vpor_fall_max_v", "vpor_fall_max_v"),
    ("thresholds", "v_hys_min_v", "v_hys_min_v"),
    ("thresholds", "max_sample_gap_s", "thresholds_max_sample_gap_s"),
    ("temperature", "min_c", "temp_min_c"),
    ("temperature", "max_c", "temp_max_c"),
    ("temperature", "trim_c", "temp_trim_c"),
    ("temperature", "trim_tolerance_c", "temp_trim_tolerance_c"),
    ("temperature", "max_abs_error_c", "temp_max_abs_error_c"),
    ("temperature", "max_gap_c", "temp_max_gap_c"),
)
LIMIT_SECTIONS: tuple[str, ...] = tuple(dict.fromkeys(s for s, _, _ in _LIMIT_SCHEMA))


def _finite(value, where: str, source: str):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise LimitError(
            f"{source}: {where} must be a number, got {type(value).__name__} {value!r}"
        )
    number = float(value)
    if not math.isfinite(number):
        raise LimitError(f"{source}: {where} must be finite, got {value!r}")
    return number


def validate_limits(doc: object, source: str = "limits") -> Limits:
    """Validate a limits mapping (the parsed file, or one built in code) and
    return it as :class:`Limits`. Every key must be present and finite;
    the fraction must lie in ``(0, 1)``, bounds must be ordered and
    durations positive."""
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
    values: dict[str, float] = {}
    for section in LIMIT_SECTIONS:
        block = doc.get(section)
        if block is None:
            raise LimitError(f"{source}: missing section {section!r}")
        if not isinstance(block, dict):
            raise LimitError(
                f"{source}: section {section!r} must be an object, got {type(block).__name__}"
            )
        entries = [(key, field_) for sec, key, field_ in _LIMIT_SCHEMA if sec == section]
        unknown = sorted(set(block) - {key for key, _ in entries})
        if unknown:
            raise LimitError(
                f"{source}: section {section!r} has unknown key(s) {', '.join(map(repr, unknown))}; "
                f"known: {', '.join(key for key, _ in entries)}"
            )
        for key, field_ in entries:
            if key not in block:
                raise LimitError(f"{source}: section {section!r} is missing {key!r}")
            values[field_] = _finite(block[key], f"{section}.{key}", source)

    def v(name: str):
        return values[name]

    problems: list[str] = []
    if not 0 < v("por_mid_frac") < 1:
        problems.append(f"por_mid_frac must be a fraction in (0, 1), got {v('por_mid_frac')!r}")
    if v("vpor_rise_min_v") >= v("vpor_rise_max_v"):
        problems.append("thresholds: vpor_rise_min_v must be below vpor_rise_max_v")
    if v("vpor_fall_min_v") >= v("vpor_fall_max_v"):
        problems.append("thresholds: vpor_fall_min_v must be below vpor_fall_max_v")
    if v("vpor_fall_max_v") >= v("vpor_rise_min_v"):
        problems.append("thresholds: vpor_fall_max_v must be below vpor_rise_min_v (no overlap)")
    if v("v_hys_min_v") < 0:
        problems.append("thresholds: v_hys_min_v must not be negative")
    for name in ("thresholds_max_sample_gap_s", "temp_trim_tolerance_c"):
        if v(name) <= 0:
            problems.append(f"{name} must be > 0")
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


def grade_thresholds(w: Waveform, lim: Limits, *, expect_fall: bool = True) -> Grade:
    """``V_POR,rise`` / ``V_POR,fall`` / hysteresis from the comparator's
    decision node ``por_raw``.

    ``por_raw`` must rise through its mid level (``levels.por_mid_frac`` of
    the final supply) once the supply has risen far enough (release) and --
    when ``expect_fall`` -- fall through it again as the supply comes down
    (assert). Each threshold is the supply at that crossing, interpolated on
    the saved samples; the hysteresis is their difference. Any further
    crossing of ``por_raw`` is comparator chatter. The sample gap bracketing
    each crossing must be within ``thresholds.max_sample_gap_s`` for the
    reading to count.
    """
    g = Grade("thresholds", "ERROR")
    try:
        t = w.time
        vdd = w.signal("vdd")
        por = w.signal("por_raw")
    except WaveformError as exc:
        g.detail = str(exc)
        return g
    v_mid = lim.por_mid_frac * max(vdd)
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
