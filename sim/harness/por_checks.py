"""Per-waveform checks P1-P4 of ``spec/target-spec.md`` section 3.

BLOCK-SPECIFIC, on top of :mod:`harness.graders` (whose :class:`Grade`,
precedence and crossing helpers it reuses). Every bound is loaded from
``sim/por-supply/limits.json``; section 3 ratifies the procedure but the
limits are **proposed**, so every result is a result against a proposed target.

The checks read only the simulated supply and pin, the sample's own rising and
falling trips and the corner supply -- never the waveform's name. A dip is
classified from what the supply actually did:

``fault``        continuously at or below ``vfall - 50 mV`` for 3 us (4b), at or
                 above 0.4 V until that deadline.
``restart``      otherwise, below 0.4 V: startup rules 4c-4d apply on return.
``immune``       bottom >= 0.60 V, bottom hold <= 1 us, both edges <= 100 ns (4a).
``unspecified``  anything else: stay released, or assert once.

So a slow return from a 1 us bottom is a ``fault`` by its dwell, not a 4a pulse.

P1 valid low, P2 releases and chatter, P3 dip response, P4 bias startup.
Verdicts: the graders' ``ERROR`` > ``FAIL`` > ``UNRESOLVED`` > ``PASS``, plus
``NOT_APPLICABLE`` (P3 with no dip) and ``NOT_EVALUATED`` (P4 with no named
bias currents).
"""

from __future__ import annotations

import json
import math
from bisect import bisect_left, bisect_right
from dataclasses import dataclass, fields
from pathlib import Path
from collections.abc import Mapping, Sequence

from .graders import Grade, episodes_below, interp_at, worst
from .pdk import SIM_DIR
from .strict_json import no_duplicate_keys

LIMITS_PATH = SIM_DIR / "por-supply" / "limits.json"
LABEL = "against proposed target"
_EPS_V = 1e-6
_EPS_S = 1e-10
_EPS_WINDOW_S = 1e-12     # roundoff only: below the finest window step (0.1 ns)


@dataclass(frozen=True)
class PorLimits:
    """Bounds of P1-P4; every field must be present in the limits file."""

    valid_low_max_v: float
    valid_from_vdd_v: float
    release_high_frac: float
    release_vdd_floor_v: float
    release_min_s: float
    release_max_s: float
    overdrive_v: float
    assert_deadline_s: float
    immune_bottom_min_v: float
    immune_hold_max_s: float
    immune_edge_max_s: float
    post_dip_high_s: float
    max_sample_gap_s: float
    bias_tolerance_frac: float
    bias_settle_s: float
    headroom_v: float


def load_por_limits(path: Path | str = LIMITS_PATH) -> PorLimits:
    data = json.loads(Path(path).read_text(), object_pairs_hook=no_duplicate_keys)
    values = {k: v for k, v in data.items() if not k.startswith("_")}
    names = {f.name for f in fields(PorLimits)}
    if set(values) != names:
        raise ValueError(f"{path}: missing {sorted(names - set(values))}, "
                         f"unknown {sorted(set(values) - names)}")
    return PorLimits(**{k: float(v) for k, v in values.items()})


@dataclass
class _Dip:
    t_a: float
    t_b: float
    vmin: float
    kind: str
    t_od: float | None = None
    released_before: bool = False
    assertions: int = 0
    t_valid_low: float | None = None


def _gap(t: Sequence[float], when: float) -> float:
    i = min(max(bisect_left(t, when), 1), len(t) - 1)
    return t[i] - t[i - 1]


def _malformed(t: Sequence[float], *signals: Sequence[float]) -> str:
    """Why these columns cannot be graded, or ``""`` when they can."""
    if any(len(s) != len(t) for s in signals):
        return "signal lengths differ from the time axis"
    if not all(math.isfinite(x) for s in (t, *signals) for x in s):
        return "non-finite sample"
    if any(t[i] <= t[i - 1] for i in range(1, len(t))):
        return "time is not strictly increasing"
    return ""


def _edge_time(t, v, i_from: int, i_to: int, hi: float, lo: float, falling: bool) -> float | None:
    """10-90 % time of the edge nearest the bottom inside ``[i_from, i_to]``."""
    top, bot = lo + 0.9 * (hi - lo), lo + 0.1 * (hi - lo)
    first, second = (top, bot) if falling else (bot, top)

    def at(i, level):
        return t[i - 1] + (level - v[i - 1]) * (t[i] - t[i - 1]) / (v[i] - v[i - 1])

    start = None
    for i in range(max(i_from, 1), min(i_to + 1, len(t))):
        a, b = v[i - 1], v[i]
        if (a > first >= b) if falling else (a < first <= b):
            start = at(i, first)
        if start is not None and ((a > second >= b) if falling else (a < second <= b)):
            return at(i, second) - start
    return None


def classify_dips(t, vdd, vc: float, vfall: float, lim: PorLimits) -> list[_Dip]:
    """Every excursion below ``vfall`` after the supply first rose above it."""
    start = next((i for i, v in enumerate(vdd) if v >= vfall), None)
    if start is None:
        return []
    dips = []
    for ep in episodes_below(t, vdd, vfall - _EPS_V, t_from=t[start]):
        t_a = ep["t_start"]
        t_b = t[-1] if ep["t_end"] is None else ep["t_end"]
        i, j = bisect_left(t, t_a), bisect_right(t, t_b)
        vmin = min(vdd[i:j + 1])
        level = vfall - lim.overdrive_v + _EPS_V
        t_od, since = None, None
        for k in range(max(i, 1), min(j + 1, len(t))):
            if vdd[k] <= level and since is None:
                a, b = vdd[k - 1], vdd[k]
                since = t[k] if a <= level else t[k - 1] + (level - a) * (t[k] - t[k - 1]) / (b - a)
            elif vdd[k] > level and since is not None:
                a, b = vdd[k - 1], vdd[k]
                end = t[k - 1] + (level - a) * (t[k] - t[k - 1]) / (b - a)
                if end - since >= lim.assert_deadline_s - _EPS_S:
                    t_od = since
                    break
                since = None
        if t_od is None and since is not None and t[min(j, len(t) - 1)] - since >= lim.assert_deadline_s:
            t_od = since
        # The 4b deadline stands if the rail stays >= 0.4 V until it expires,
        # whatever it does afterwards: judged on the samples up to the deadline
        # and the interpolated rail at it, never on a later sample.
        due = None if t_od is None else t_od + lim.assert_deadline_s
        # No sample need lie before the deadline: one long interval can hold
        # both the overdrive entry and the deadline.
        if due is not None and min(
                min(vdd[i:bisect_right(t, due)], default=math.inf),
                interp_at(t, vdd, due)) >= lim.valid_from_vdd_v - _EPS_V:
            kind = "fault"
        elif vmin < lim.valid_from_vdd_v - _EPS_V:
            kind = "restart"
        else:
            kind = "unspecified"
            if vmin >= lim.immune_bottom_min_v - _EPS_V:
                at_bottom = [k for k in range(i, min(j + 1, len(t))) if vdd[k] <= vmin + 1e-8]
                hold = t[at_bottom[-1]] - t[at_bottom[0]]
                pad = 20 * lim.immune_edge_max_s
                fall = _edge_time(t, vdd, bisect_left(t, t_a - pad), at_bottom[0], vc, vmin, True)
                rise = _edge_time(t, vdd, at_bottom[-1], bisect_right(t, t_b + pad), vc, vmin, False)
                if (hold <= lim.immune_hold_max_s * 1.001 and fall is not None and rise is not None
                        and max(fall, rise) <= lim.immune_edge_max_s * 1.001):
                    kind = "immune"
        dips.append(_Dip(t_a, t_b, vmin, kind, t_od))
    return dips


def check_supply(t: Sequence[float], vdd: Sequence[float], rst: Sequence[float], *,
                 vc: float, vrise: float, vfall: float, lim: PorLimits,
                 window: tuple[float, float, float] | None = None) -> list[Grade]:
    """P1, P2 and P3 of one waveform, from discharged initial conditions.

    ``window`` is the stimulus's dip window ``(start, end, max step)``. A trace
    that does not reach both of its boundaries, a larger step inside it, or a
    gap over ``max_sample_gap_s`` anywhere, makes every check without a
    detected failure ``UNRESOLVED``. Mismatched or non-finite columns, or time
    that is not strictly increasing, make all three ``ERROR``.
    """
    n = len(t)
    why = "fewer than 2 samples" if n < 2 else _malformed(t, vdd, rst)
    if why:
        return [Grade(name, "ERROR", detail=f"malformed waveform: {why}") for name in ("P1", "P2", "P3")]
    codes: dict[str, list[str]] = {"P1": [], "P2": [], "P3": []}
    issues: dict[str, list[str]] = {"P1": [], "P2": [], "P3": []}

    def fail(check: str, code: str) -> None:
        if code not in codes[check]:
            codes[check].append(code)

    def unsure(code: str, *checks: str) -> None:
        for check in checks or ("P1", "P2", "P3"):
            if code not in issues[check]:
                issues[check].append(code)

    max_gap = max(t[i] - t[i - 1] for i in range(1, n))
    if max_gap > lim.max_sample_gap_s * (1 + 1e-6):
        unsure("sample_gap_too_large")
    if window is not None:
        start, end, step = window
        step *= 1 + 1e-6
        # The trace spans both boundaries, to floating-point roundoff only. The
        # window step bounds sampling density alone, counting only the part of a
        # straddling interval that is in the window.
        if t[0] > start + _EPS_WINDOW_S or t[-1] < end - _EPS_WINDOW_S:
            unsure("dip_window_not_covered")
        i, j = bisect_right(t, start), bisect_left(t, end)
        if any(min(t[k], end) - max(t[k - 1], start) > step
               for k in range(max(i, 1), min(j + 1, n))):
            unsure("dip_window_under_sampled")

    dips = classify_dips(t, vdd, vc, vfall, lim)
    deadline = lim.assert_deadline_s
    for d in dips:
        if d.kind != "restart":
            i, j = bisect_left(t, d.t_a), bisect_right(t, d.t_b + deadline)
            k = next((k for k in range(i, j) if rst[k] <= lim.valid_low_max_v), None)
            if k is not None:
                d.t_valid_low = t[k]
                if k and rst[k - 1] > lim.valid_low_max_v:
                    d.t_valid_low = t[k - 1] + (rst[k - 1] - lim.valid_low_max_v) * (
                        t[k] - t[k - 1]) / (rst[k - 1] - rst[k])

    releases: list[float] = []
    assertions: list[float] = []
    valid_from = lim.valid_from_vdd_v - _EPS_V
    high = False              # pin state by the half-rail crossing
    in_reset = True           # a low is owed until a release
    owed_since: float | None = t[0]
    since_rise: float | None = None     # start of the continuous >= vrise stretch
    assert_at: float | None = None
    next_dip = 0
    faults = [d for d in dips if d.kind == "fault"]
    next_fault = 0

    def missed_release(until: float) -> None:
        """A stretch at or above vrise ends (or the trace does) while owed."""
        if owed_since is None or since_rise is None:
            return
        due = max(since_rise, owed_since) if since_rise < owed_since else since_rise
        if until - due > lim.release_max_s + _gap(t, until):
            fail("P2", "missed_release")

    for i in range(n):
        ti, v, r = t[i], vdd[i], rst[i]
        if v >= vrise - _EPS_V:
            if since_rise is None:
                since_rise = ti
                if i and vdd[i - 1] < vrise:
                    since_rise = t[i - 1] + (vrise - vdd[i - 1]) * (ti - t[i - 1]) / (v - vdd[i - 1])
        else:
            if since_rise is not None and not high:
                missed_release(ti)
            since_rise = None

        while next_dip < len(dips) and dips[next_dip].t_a <= ti:
            dips[next_dip].released_before = high
            next_dip += 1
        while next_fault < len(faults) and ti >= faults[next_fault].t_od + deadline:
            d = faults[next_fault]
            next_fault += 1
            if not in_reset:          # latched or not, a low is now owed
                in_reset, owed_since = True, d.t_od + deadline

        if v < valid_from:
            # Unspecified below 0.4 V; startup rules apply on the way back.
            high, in_reset, assert_at = False, True, None
            owed_since = ti
            continue

        level = max(lim.release_high_frac * v, lim.valid_low_max_v)
        now_high = r >= level and r > lim.valid_low_max_v
        if now_high != high:
            when = ti
            if i:
                a = rst[i - 1] - max(lim.release_high_frac * vdd[i - 1], lim.valid_low_max_v)
                b = r - level
                if a != b and 0 <= a / (a - b) <= 1:
                    when = t[i - 1] + (ti - t[i - 1]) * a / (a - b)
            high = now_high
            if now_high:
                releases.append(when)
                if v < lim.release_vdd_floor_v - _EPS_V:
                    fail("P2", "release_below_floor")
                if since_rise is None:
                    fail("P2", "early_release")
                else:
                    delay = when - since_rise
                    res = _gap(t, when) + _gap(t, since_rise)
                    if delay + res < lim.release_min_s:
                        fail("P2", "early_release")
                    elif delay - res < lim.release_min_s:
                        unsure("release_min_not_resolved", "P2")
                    if delay - res > lim.release_max_s:
                        fail("P2", "late_release")
                    elif delay + res > lim.release_max_s:
                        unsure("release_max_not_resolved", "P2")
                owed_since, assert_at = None, None
            else:
                assertions.append(when)
                assert_at, owed_since = when, when
                dip = next((d for d in dips if d.t_a <= when <= d.t_b + deadline), None)
                if dip is None:
                    fail("P2", "assertion_outside_dip")
                else:
                    dip.assertions += 1

        # A reassertion latches: owed a valid low once it gets there, or 3 us on.
        if assert_at is not None and not in_reset and (
                r <= lim.valid_low_max_v or ti - assert_at >= deadline):
            in_reset = True
        permitted = since_rise is not None and ti - since_rise >= lim.release_min_s - _EPS_S
        if in_reset and permitted and high:
            in_reset = False      # the permitted release edge; an earlier one is still owed low
        # One sample interval of grace: P2 judges the release time itself.
        early = since_rise is None or ti - since_rise + (ti - t[i - 1] if i else 0.0) < lim.release_min_s
        if in_reset and r > lim.valid_low_max_v and early:
            fail("P1", "invalid_low")

    if not high:
        missed_release(t[-1])
        if since_rise is not None and "missed_release" not in codes["P2"]:
            unsure("release_window_not_covered", "P2")
    if not releases:
        if not any(v >= vrise for v in vdd):
            unsure("supply_never_reaches_vrise", "P2")

    for d in dips:
        if d.kind == "restart":
            if d.assertions > 1:
                fail("P2", "extra_transition")
            continue
        if not d.released_before:
            unsure("not_released_before_dip", "P3")
            continue
        if d.assertions > 1:
            fail("P2", "extra_transition")
            fail("P3", "double_assertion")
        if d.kind == "immune":
            if d.assertions:
                fail("P2", "extra_transition")
                fail("P3", "spurious_assertion")
            if t[-1] < d.t_b + lim.post_dip_high_s:
                unsure("recovery_not_covered", "P3")
        elif d.kind == "fault":
            due = d.t_od + deadline
            if d.t_valid_low is None:
                if t[-1] < due:
                    unsure("deadline_not_covered", "P1", "P3")
                else:
                    fail("P1", "missed_valid_low")
                    fail("P3", "missed_assertion")
            else:
                res = _gap(t, d.t_valid_low)
                if d.t_valid_low - res > due:
                    fail("P1", "late_valid_low")
                    fail("P3", "late_assertion")
                elif d.t_valid_low + res > due:
                    unsure("deadline_not_resolved", "P1", "P3")

    measurements = {
        "releases": len(releases), "assertions": len(assertions),
        "release_times_s": releases, "assertion_times_s": assertions,
        "max_sample_gap_s": max_gap,
        "dips": [{"kind": d.kind, "start_s": d.t_a, "end_s": d.t_b, "vmin_v": d.vmin,
                  "overdrive_entry_s": d.t_od, "valid_low_s": d.t_valid_low,
                  "assertions": d.assertions} for d in dips],
    }
    out = []
    for name in ("P1", "P2", "P3"):
        if codes[name]:
            verdict = "FAIL"
        elif issues[name]:
            verdict = "UNRESOLVED"
        elif name == "P3" and not dips:
            verdict = "NOT_APPLICABLE"
        else:
            verdict = "PASS"
        out.append(Grade(name, verdict, codes[name] + issues[name], measurements, LABEL))
    return out


def check_bias(t: Sequence[float], vdd: Sequence[float], *, vc: float, lim: PorLimits,
               bias: Mapping[str, tuple[Sequence[float], float]],
               pins: Mapping[str, Sequence[float]]) -> Grade:
    """P4: 1 ms after the supply reaches ``vc`` (startup and each recovery),
    every named bias current within tolerance of its intended value and
    ``ptat`` / ``ctat`` within headroom.

    ``bias`` maps a current's name to ``(samples, intended value)``, the
    intended value being that die's active operating point. With no bias
    currents, or without both analog pins, P4 is ``NOT_EVALUATED``. Mismatched
    or non-finite inputs, or time that is not strictly increasing, are ``ERROR``.
    """
    missing = [p for p in ("ptat", "ctat") if p not in pins]
    if not bias or missing:
        why = "no named bias currents" if not bias else f"no {', '.join(missing)} signal"
        return Grade("P4", "NOT_EVALUATED", detail=why)
    if any(intended == 0 for _, intended in bias.values()):
        return Grade("P4", "ERROR", detail="intended bias current is zero")
    if not all(math.isfinite(intended) for _, intended in bias.values()):
        return Grade("P4", "ERROR", detail="intended bias current is not finite")
    why = _malformed(t, vdd, pins["ptat"], pins["ctat"], *(s for s, _ in bias.values()))
    if why:
        return Grade("P4", "ERROR", detail=f"malformed waveform: {why}")

    reached, at_vc = [], False
    for ti, v in zip(t, vdd):
        if not at_vc and v >= vc - 1e-3:
            reached.append(ti)
        at_vc = v >= vc - 1e-3
    codes: list[str] = []
    issues: list[str] = [] if reached else ["supply_never_reaches_corner"]
    rows = []
    for start in reached:
        when = start + lim.bias_settle_s
        i, j = bisect_left(t, start), bisect_right(t, when)
        if t[-1] < when or any(v < vc - 1e-3 for v in vdd[i:j]):
            issues.append("settling_window_not_covered")
            continue
        if _gap(t, when) > lim.max_sample_gap_s * (1 + 1e-6):
            issues.append("sample_gap_too_large")
        row: dict[str, float] = {"time_s": when}
        for name, (samples, intended) in bias.items():
            row[name] = value = interp_at(t, samples, when)
            if abs(value - intended) > lim.bias_tolerance_frac * abs(intended):
                codes.append(f"bias_out_of_tolerance:{name}")
        for name in ("ptat", "ctat"):
            row[name] = value = interp_at(t, pins[name], when)
            if not lim.headroom_v <= value <= vc - lim.headroom_v:
                codes.append(f"headroom:{name}")
        rows.append(row)
    codes, issues = list(dict.fromkeys(codes)), list(dict.fromkeys(issues))
    verdict = "FAIL" if codes else "UNRESOLVED" if issues else "PASS"
    return Grade("P4", verdict, codes + issues, {"points": rows}, LABEL)


def overall(grades: Sequence[Grade]) -> str:
    """Worst verdict of the checks that judged something."""
    judged = [g.verdict for g in grades if not g.verdict.startswith("NOT_")]
    return worst(judged) if judged else "NOT_EVALUATED"
