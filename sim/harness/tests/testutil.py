"""Shared helpers for the harness's hermetic tests: synthetic waveforms.

No simulator and no PDK are needed for anything built here; the graders
under test only ever see sequences of floats.
"""

from __future__ import annotations

import sys
from pathlib import Path

SIM_DIR = Path(__file__).resolve().parents[2]
if str(SIM_DIR) not in sys.path:
    sys.path.insert(0, str(SIM_DIR))

from harness.graders import waveform  # noqa: E402


def time_grid(t_end: float, dt: float) -> list[float]:
    """Uniform grid from 0 to ``t_end`` inclusive."""
    return [i * dt for i in range(int(round(t_end / dt)) + 1)]


def triangle_vdd(t: list[float], vf: float, rate: float, hold: float) -> list[float]:
    """0 -> ``vf`` at ``rate`` V/s, hold ``hold`` s, back to 0 at ``rate``."""
    ramp = vf / rate
    out = []
    for ti in t:
        if ti < ramp:
            out.append(rate * ti)
        elif ti < ramp + hold:
            out.append(vf)
        elif ti < 2 * ramp + hold:
            out.append(vf - rate * (ti - ramp - hold))
        else:
            out.append(0.0)
    return out


def dip_vdd(t: list[float], vf: float, ramp_s: float, dips: list[tuple[float, float, float]],
            edge_s: float = 1e-7) -> list[float]:
    """Power up to ``vf`` over ``ramp_s``, then for each ``(t_start, floor,
    width)`` dip: fall to ``floor`` over ``edge_s``, hold ``width``, recover
    over ``edge_s``."""
    out = []
    for ti in t:
        v = min(vf, vf * ti / ramp_s)
        for t_start, floor, width in dips:
            lo = t_start + edge_s
            hi = lo + width
            hi2 = hi + edge_s
            if t_start <= ti < lo:
                v = min(v, vf - (vf - floor) * (ti - t_start) / edge_s)
            elif lo <= ti < hi:
                v = min(v, floor)
            elif hi <= ti < hi2:
                v = min(v, floor + (vf - floor) * (ti - hi) / edge_s)
        out.append(v)
    return out


def por_response(t: list[float], vdd: list[float], *, vrise: float = 1.0, vfall: float = 0.9,
                 t_release: float = 7e-6, vlo: float = 0.02, glitch_s: float = 0.0,
                 por_scale: float = 1.0) -> tuple[list[float], list[float]]:
    """``(por_raw, rst_n)`` of an ideal Schmitt POR on ``vdd``.

    ``por_raw`` (scaled by ``por_scale``) releases at ``vrise`` and asserts
    at ``vfall``; an assert episode shorter than ``glitch_s`` is swallowed
    (a deglitch dwell). ``rst_n`` asserts with ``por_raw`` and releases
    ``t_release`` after ``por_raw`` has stayed high; its low level is
    ``vlo * vdd``.
    """
    high = []
    state = False
    for vi in vdd:
        if state and vi < vfall:
            state = False
        elif not state and vi >= vrise:
            state = True
        high.append(state)
    # deglitch: close low episodes shorter than glitch_s
    i = 0
    while i < len(high):
        if not high[i]:
            j = i
            while j < len(high) and not high[j]:
                j += 1
            if 0 < i and j < len(high) and (t[j] - t[i]) < glitch_s:
                for k in range(i, j):
                    high[k] = True
            i = j
        else:
            i += 1
    por = [por_scale if h else 0.0 for h in high]
    rst = []
    since_high = None
    for ti, h, vi in zip(t, high, vdd):
        if h:
            since_high = ti if since_high is None else since_high
            released = (ti - since_high) >= t_release
        else:
            since_high = None
            released = False
        rst.append(vdd_level(vi, vlo, released))
    return por, rst


def vdd_level(vdd: float, vlo: float, released: bool) -> float:
    return vdd * (vlo + (1.0 - vlo) * (1.0 if released else 0.0))


def por_waveform(t, vdd, por, rst):
    return waveform(t, vdd=vdd, por_raw=por, rst_n=rst)


def triangle_waveform(*, vf: float = 1.2, rate: float = 1200.0, hold: float = 2e-5,
                      dt: float = 1e-7, vrise: float = 1.0, vfall: float = 0.9,
                      t_release: float = 7e-6, vlo: float = 0.02, glitch_s: float = 0.0):
    t = time_grid(2 * vf / rate + hold + 2e-5, dt)
    vdd = triangle_vdd(t, vf, rate, hold)
    por, rst = por_response(t, vdd, vrise=vrise, vfall=vfall, t_release=t_release, vlo=vlo,
                            glitch_s=glitch_s)
    return por_waveform(t, vdd, por, rst)


def brownout_waveform(*, vf: float = 1.2, dt: float = 5e-9, ramp_s: float = 1e-4,
                      dips: list[tuple[float, float, float]] | None = None,
                      vrise: float = 1.0, vfall: float = 0.9, t_release: float = 7e-6,
                      vlo: float = 0.02, glitch_s: float = 1e-6, t_end: float = 3e-4):
    if dips is None:
        dips = [(150e-6, 0.6, 0.5e-6), (200e-6, 0.6, 50e-6)]
    t = time_grid(t_end, dt)
    vdd = dip_vdd(t, vf, ramp_s, dips)
    por, rst = por_response(t, vdd, vrise=vrise, vfall=vfall, t_release=t_release, vlo=vlo,
                            glitch_s=glitch_s)
    return por_waveform(t, vdd, por, rst)


def ptat_curve(k: float = 4.3e-3, curv: float = 1e-6, step: float = 5.0,
               t_min: float = -40.0, t_max: float = 125.0) -> list[tuple[float, float]]:
    n = int(round((t_max - t_min) / step))
    return [(tc, k * (tc + 273.15) + curv * (tc - 25.0) ** 2) for tc in
            (t_min + i * step for i in range(n + 1))]


def wrdata_text(names: list[str], rows: list[list[float]], scale_name: str = "time") -> str:
    """The ``wrdata`` text ``set wr_singlescale`` + ``set wr_vecnames`` produce."""
    lines = [" ".join([scale_name, *names])]
    lines += [" ".join(f"{x:.10e}" for x in row) for row in rows]
    return "\n".join(lines) + "\n"
