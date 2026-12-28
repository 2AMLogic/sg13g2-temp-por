"""Spec section 3 supply waveforms: generator, deck renderer and trace measurement.

BLOCK-SPECIFIC. :func:`catalogue` builds every ramp and brown-out waveform of
``spec/target-spec.md`` section 3 for one corner supply and one sample's
falling trip. :func:`render_deck` turns one into a self-contained ngspice deck
and :func:`measure_stimulus` measures the *simulated* supply trace against what
the waveform declares. Checks P1-P4 live in :mod:`harness.por_checks`.

Edge times are 10-90 %, so a linear edge lasts ``edge / 0.8``. Ramp rates are
quoted for the 1.2 V rail and kept at the other corner supplies.

**Time step.** One ``tran`` line has one maximum step, and section 3 wants a
fine one only inside the dip window. The deck therefore carries an otherwise
unconnected ``PULSE`` source whose corners are spaced one step apart and which
exists only inside the window: ngspice places a time point on every source
corner, and outside the window its normal step control applies.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from dataclasses import dataclass

#: Ramp ID -> time to climb the 1.2 V nominal rail (section 3).
RAMPS = {"W-slow": 100e-3, "W-10ms": 10e-3, "W-1ms": 1e-3, "W-100us": 100e-6, "W-fast": 10e-6}
NOMINAL_V = 1.2
SUPPLIES = (1.08, 1.2, 1.32)

HOLD_S = 2e-3            # hold after a ramp or a recovery
PAUSE_S = 100e-6         # 4c pause / hold at 0.4 V
EDGE_S = 100e-9          # brown-out edge, 10-90 %
RATE_SLOW = 12.0         # V/s: quasi-static sweep and slow return
RATE_FAST = 0.12e6       # V/s: fast ramp return (0.12 V/us)
IMMUNITY_V = 0.60
RESTART_V = 0.30
VALID_V = 0.40
OVERDRIVE_V = 0.05
WINDOW_PAD_S = 100e-9
STARTUP = "W-100us"      # ramp that brings a dip waveform to its released state


@dataclass(frozen=True)
class Segment:
    """One uninterrupted linear piece of the stimulus that changes level."""

    name: str
    t0: float
    t1: float
    v0: float
    v1: float

    @property
    def rate(self) -> float:
        return abs(self.v1 - self.v0) / (self.t1 - self.t0)


@dataclass(frozen=True)
class Stimulus:
    """One section 3 waveform: its PWL points and what it declares."""

    wid: str
    kind: str                       # ramp | sweep | rect | fault | recovery | valid-low
    vc: float                       # corner supply
    points: tuple[tuple[float, float], ...]
    segments: tuple[Segment, ...]
    max_step: float                 # normal-control tran step ceiling
    scored: bool = True
    bottom_v: float | None = None
    bottom_hold: float | None = None
    window: tuple[float, float, float] | None = None   # (start, end, max step)

    @property
    def tstop(self) -> float:
        return self.points[-1][0]


class _Trace:
    def __init__(self) -> None:
        self.points: list[tuple[float, float]] = [(0.0, 0.0)]
        self.segments: list[Segment] = []

    @property
    def t(self) -> float:
        return self.points[-1][0]

    def hold(self, duration: float) -> None:
        self.points.append((self.t + duration, self.points[-1][1]))

    def to(self, level: float, *, rate: float | None = None, edge: float | None = None,
           name: str) -> Segment:
        t0, v0 = self.points[-1]
        duration = edge / 0.8 if edge is not None else abs(level - v0) / rate
        segment = Segment(name, t0, t0 + duration, v0, level)
        self.points.append((segment.t1, level))
        self.segments.append(segment)
        return segment


def ramp_rate(ramp: str) -> float:
    return NOMINAL_V / RAMPS[ramp]


def _ramp_step(ramp: str) -> float:
    return min(1e-6, RAMPS[ramp] / 1000)


def ramp(ramp_id: str, vc: float) -> Stimulus:
    """0 V to the corner supply at the declared rate, then a 2 ms hold."""
    tr = _Trace()
    tr.to(vc, rate=ramp_rate(ramp_id), name="ramp")
    tr.hold(HOLD_S)
    return Stimulus(ramp_id, "ramp", vc, tuple(tr.points), tuple(tr.segments),
                    _ramp_step(ramp_id))


def quasi_static(vc: float) -> Stimulus:
    """Row 3: ``W-slow`` up, hold, 12 V/s down to 0.4 V, hold 2 ms."""
    tr = _Trace()
    tr.to(vc, rate=ramp_rate("W-slow"), name="ramp")
    tr.hold(HOLD_S)
    tr.to(VALID_V, rate=RATE_SLOW, name="return")
    tr.hold(HOLD_S)
    return Stimulus("qs-sweep", "sweep", vc, tuple(tr.points), tuple(tr.segments), 1e-6)


def dip(wid: str, kind: str, vc: float, bottom: float, hold: float, *,
        fall_edge: float = EDGE_S, return_edge: float | None = None,
        return_rate: float | None = None, scored: bool = True) -> Stimulus:
    """A released start, one dip to ``bottom`` for ``hold`` s, and recovery.

    The return is a ``return_edge`` (10-90 %) or a linear ``return_rate``.
    The fine step is one tenth of the falling edge time, from 100 ns before
    the fall starts to 100 ns after the return ends.
    """
    if not 0 < bottom < vc:
        raise ValueError(f"{wid}: dip bottom {bottom} V is not below the {vc} V supply")
    if (return_edge is None) == (return_rate is None):
        raise ValueError(f"{wid}: give exactly one of return_edge and return_rate")
    tr = _Trace()
    tr.to(vc, rate=ramp_rate(STARTUP), name="ramp")
    tr.hold(HOLD_S)
    fall = tr.to(bottom, edge=fall_edge, name="fall")
    tr.hold(hold)
    back = tr.to(vc, rate=return_rate, edge=return_edge, name="return")
    tr.hold(HOLD_S)
    window = (fall.t0 - WINDOW_PAD_S, back.t1 + WINDOW_PAD_S, fall_edge / 10)
    return Stimulus(wid, kind, vc, tuple(tr.points), tuple(tr.segments), 1e-6, scored,
                    bottom, hold, window)


def cold_pause(ramp_id: str, vc: float) -> Stimulus:
    """4c at cold start: pause at 0.4 V for 100 us, then resume the ramp."""
    tr = _Trace()
    tr.to(VALID_V, rate=ramp_rate(ramp_id), name="ramp")
    tr.hold(PAUSE_S)
    tr.to(vc, rate=ramp_rate(ramp_id), name="resume")
    tr.hold(HOLD_S)
    return Stimulus(f"4c-cold-{ramp_id}", "valid-low", vc, tuple(tr.points),
                    tuple(tr.segments), _ramp_step(ramp_id))


def valid_low_step(vc: float) -> Stimulus:
    """4c from released: 100 ns fall to 0.4 V, 100 us, recover at 12 V/s."""
    return dip("4c-step", "valid-low", vc, VALID_V, PAUSE_S, return_rate=RATE_SLOW)


def _us(seconds: float) -> str:
    return f"{seconds * 1e6:g}us"


def catalogue(vc: float, vfall: float) -> list[Stimulus]:
    """Every section 3 waveform at corner supply ``vc`` for one sample's trip."""
    overdrive = vfall - OVERDRIVE_V
    out = [ramp(r, vc) for r in RAMPS] + [quasi_static(vc)]
    for edge, scored in ((100e-9, True), (10e-9, True), (1e-9, False)):
        out.append(dip(f"4a-{edge * 1e9:g}ns", "rect", vc, IMMUNITY_V, 1e-6,
                       fall_edge=edge, return_edge=edge, scored=scored))
    for hold in (3e-6, 100e-6):
        for label, bottom in (("od", overdrive), ("0p60", IMMUNITY_V)):
            out.append(dip(f"4b-{label}-{_us(hold)}", "fault", vc, bottom, hold,
                           return_edge=EDGE_S))
    for label, bottom in (("0p60", IMMUNITY_V), ("od", overdrive), ("0p30", RESTART_V)):
        for hold in (1e-6, 3e-6, 100e-6):
            for rlabel, rate in (("12Vps", RATE_SLOW), ("0p12Vpus", RATE_FAST)):
                out.append(dip(f"rr-{label}-{_us(hold)}-{rlabel}", "recovery", vc, bottom,
                               hold, return_rate=rate))
    out += [cold_pause(r, vc) for r in RAMPS] + [valid_low_step(vc)]
    return out


def tick_source(window: tuple[float, float, float], name: str = "tick") -> list[str]:
    """The source whose corners cap the time step inside ``window``."""
    start, end, max_step = window
    g = 0.99 * max_step            # rise, width, fall and idle are each g
    periods = int((end - start) / (4 * g)) + 1
    return [f"V{name} {name} 0 pulse(0 1 {start:.12g} {g:.6g} {g:.6g} {g:.6g} {4 * g:.6g} {periods})",
            f"R{name} {name} 0 1k"]


def render_deck(stim: Stimulus, circuit: list[str], signals: dict[str, str],
                wave_name: str = "wave.txt") -> str:
    """A self-contained deck: ``circuit`` (models, DUT instance on ``vdd`` /
    ``rst_n``) under ``stim``, with the section 1 ``RST_N`` load, writing
    ``signals`` to ``<wave_name>.gz``."""
    pwl = [f"{t:.12g} {v:.9g}" for t, v in stim.points]
    lines = [f"* section 3 waveform {stim.wid} at {stim.vc:g} V -- generated, do not edit",
             *circuit,
             "Cload rst_n 0 10p",
             "Rload vdd rst_n 100k",
             "Vvdd vdd 0 pwl(", *[f"+ {p}" for p in pwl], "+ )"]
    if stim.window:
        lines += tick_source(stim.window)
    vectors = " ".join(signals.values())
    lines += [".control", "set numdgt=10", "set wr_singlescale", "set wr_vecnames",
              f"save {vectors}",
              f"tran {stim.max_step:g} {stim.tstop:.12g} 0 {stim.max_step:g}",
              f"wrdata {wave_name} {vectors}",
              f"shell gzip -1 -f {wave_name}",
              ".endc", ".end", ""]
    return "\n".join(lines)


def _cross(t, v, level: float, start: float, end: float, rising: bool) -> tuple[float, float] | None:
    """(time, sample gap) of the first crossing of ``level`` inside the span."""
    for i in range(max(1, bisect_left(t, start)), min(len(t), bisect_right(t, end) + 2)):
        a, b = v[i - 1], v[i]
        if (a < level <= b) if rising else (a > level >= b):
            return t[i - 1] + (level - a) * (t[i] - t[i - 1]) / (b - a), t[i] - t[i - 1]
    return None


def measure_stimulus(stim: Stimulus, t, vdd, vfall: float) -> dict:
    """Measure the simulated supply against ``stim``.

    Per segment: the 10-90 % slope and edge time (with the relative error the
    two crossing intervals allow). For a dip: the bottom hold, the time below
    ``vfall``, the longest continuous time at or below the 4b overdrive level
    and the largest step inside the dip window. ``matches`` is False when a
    segment or the bottom hold disagrees with the declaration.
    """
    out: dict = {"segments": [], "matches": True}
    for seg in stim.segments:
        swing = seg.v1 - seg.v0
        rising = swing > 0
        pad = (seg.t1 - seg.t0) * 1e-6 + 1e-12
        a = _cross(t, vdd, seg.v0 + 0.1 * swing, seg.t0 - pad, seg.t1 + pad, rising)
        b = _cross(t, vdd, seg.v0 + 0.9 * swing, seg.t0 - pad, seg.t1 + pad, rising)
        if a is None or b is None or b[0] <= a[0]:
            out["segments"].append({"name": seg.name, "slope_v_per_s": None})
            out["matches"] = False
            continue
        edge = b[0] - a[0]
        slope = 0.8 * abs(swing) / edge
        # A linear segment interpolates exactly; 0.1 % covers print round-off.
        out["segments"].append({
            "name": seg.name, "v_start": seg.v0, "v_end": seg.v1,
            "duration_s": seg.t1 - seg.t0, "edge_10_90_s": edge,
            "slope_v_per_s": slope, "declared_v_per_s": seg.rate,
            "resolution_s": max(a[1], b[1]),
        })
        if abs(slope / seg.rate - 1) > 1e-3:
            out["matches"] = False
    if stim.bottom_v is None:
        return out

    fall = next(s for s in stim.segments if s.name == "fall")
    back = next(s for s in stim.segments if s.name == "return")
    lo = bisect_left(t, fall.t0 - WINDOW_PAD_S)
    hi = min(len(t), bisect_right(t, back.t1 + WINDOW_PAD_S) + 1)

    def longest(level: float, strict: bool) -> float:
        best, start = 0.0, None
        for i in range(max(lo, 1), hi):
            inside = vdd[i] < level if strict else vdd[i] <= level
            if inside and start is None:
                a, b = vdd[i - 1], vdd[i]
                start = t[i] if a == b else t[i - 1] + (level - a) * (t[i] - t[i - 1]) / (b - a)
            elif not inside and start is not None:
                a, b = vdd[i - 1], vdd[i]
                best = max(best, t[i - 1] + (level - a) * (t[i] - t[i - 1]) / (b - a) - start)
                start = None
        if start is not None:
            best = max(best, t[hi - 1] - start)
        return best

    # "At the bottom" is within 10 nV: a 12 V/s return leaves that in under 1 ns.
    out["bottom_hold_s"] = longest(stim.bottom_v + 1e-8, False)
    out["below_vfall_s"] = longest(vfall - 1e-6, True)
    out["at_overdrive_s"] = longest(vfall - OVERDRIVE_V + 1e-6, False)
    if stim.window:
        a, b, limit = stim.window
        first, last = bisect_left(t, a), bisect_right(t, b)
        step = max((t[i] - t[i - 1] for i in range(first + 1, last)), default=None)
        out["window_max_step_s"] = step
        out["window_step_limit_s"] = limit
        if step is None or step > limit * (1 + 1e-6):
            out["matches"] = False
    if abs(out["bottom_hold_s"] - stim.bottom_hold) > 0.01 * stim.bottom_hold:
        out["matches"] = False
    return out
