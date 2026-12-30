#!/usr/bin/env python3
"""The 40 ms boundary of this record, from a chain directory.

    python3 boundary.py REPO CHAIN_OUT     # CHAIN_OUT/baseline_slow100ms_max/seg{0,1}
"""
import gzip
import importlib.util
import json
import re
import sys
import tempfile
from bisect import bisect_left
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2]) / "baseline_slow100ms_max"
spec = importlib.util.spec_from_file_location("r", repo / "sim/clock-gen/run.py")
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
UID = "baseline_slow100ms_max"


def load(path):
    names, v, n = r.read_raw(path)
    return v[0::n], {k: v[names.index(s)::n] for k, s in zip(r.KEYS, r.SIGNALS)}


def periods(t, y, lo, hi, offset):
    # run.py's thresholds are quoted at 1.20 V: scale by the supply, sample by sample
    z = {k: type(y[k])("d", [a * 1.2 / b for a, b in zip(y[k], y["vdd"])]) for k in r.KEYS}
    clocks = r.clock_transitions(t, z)
    graded = r.period_grades(t, z, clocks, lo, hi)
    def freq(name):
        a = [x for x in clocks[name][1] if lo <= x <= hi]
        return (len(a) - 1) / (a[-1] - a[0])
    return {"window_ms": [round((lo + offset) * 1e3, 4), round((hi + offset) * 1e3, 4)],
            "f_osc_hz": freq("osc"), "f_chop_hz": freq("chop"), "periods": len(graded),
            "bad": [p["problems"] for p in graded if not p["ok"]],
            "order_problems": sum(1 for p in graded if p["order_problem"]),
            "first_phases": [p["phase"] for p in graded[:6]]}


ic = dict(re.findall(r"^\.ic v\((.+)\) = (\S+)$", (out / "seg0" / f"{UID}.ic").read_text(), re.M))
t, y = load(out / "seg1" / f"{UID}.raw")
skip = bisect_left(t, 10e-9)     # chain.RESTART_SETTLE_S
kept_t, kept = t[skip:], {k: v[skip:] for k, v in y.items()}
tail = repo / "sim/clock-gen/records/2026-12-29-tt-slow-ramp-solver-variants/probe_slow100ms_max.tail.raw.gz"
with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / "probe.raw").write_bytes(gzip.decompress(tail.read_bytes()))
    pt, py = load(Path(tmp) / "probe.raw")
print(json.dumps({
    "checkpoint_v": {k: float(ic[s[2:-1]]) for k, s in zip(r.KEYS, r.SIGNALS)},
    "resumed_v_at_s": {f"{T:g}": {k: round(y[k][min(bisect_left(t, T), len(t) - 1)], 4) for k in r.KEYS}
                       for T in (0, 1e-8, 2e-8, 1e-6)},
    "resumed_40_44_raw": periods(t, y, 0, t[-1], 0.04),
    "resumed_40_44_joined": periods(kept_t, kept, 0, t[-1], 0.04),
    "resumed_42": periods(kept_t, kept, 0.002, 0.0024934, 0.04),
    "unsplit_baseline_42": periods(pt, py, pt[0], pt[-1], 0),
}, indent=1))
