# The 100 ms ramp at tt with a longer run budget, 2026-12-29-tt-slow-ramp-long-budget

> **NOT COMPLETED at tt: killed at the 9000 s budget: the transcript's last progress line is at 68.779 ms of 101.1 ms (VDD 0.825 V); no waveform was written. All 99 `slow100ms` grid points stay not run.**

How this run was launched: the three units were run with `run.run_local`
(the call `slowramp.py long` makes) by a throwaway driver written before that
subcommand existed, with the same 9000 s budget for the slow unit. The progress
sampler was attached 2220 s into the run, so the table starts there.

Schematic level, from a discharged rail (`uic`; no external clock, reset, `.ic`, `.nodeset` or forced bias), with the core's switch-gate load, `tt`, 27 C, 1.20 V. **Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded. The circuit is unchanged.

## What is new in this attempt

The deck is `tight_slow100ms_max`: the `tight` solver setting of `2026-12-29-tt-slow-ramp-solver-variants`, which was still integrating when the fleet's 3300 s per-deck timeout killed it at 53.29 ms. This attempt has a budget of 9000 s of wall time, one ngspice process with one thread, run as a single corner on a shared worker (`slowramp.py long`), not on the fleet.

As saved with the attempt: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 reltol=1e-4 vntol=1e-7 abstol=1e-11`, maximum step 100.00 ns, stop 101.1 ms.

## Inputs

- Generator `design/clock_gen.spice` SHA-256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`.
- Core netlist `design/ptat_ctat_core.spice` SHA-256 (load sizes) `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba`.
- Switch-gate load SHA-256 `6b2adaa51346d2d81ab4e6bdf3fe9ef88d34e4ab50c76d4a759eedebf7b98fde`.
- ngspice `47`, IHP-Open-PDK `0.3.0`.

## Outcome

`tight_slow100ms_max`: killed at the 9000 s budget: the transcript's last progress line is at 68.779 ms of 101.1 ms (VDD 0.825 V); no waveform was written.

## Progress against wall time

Sampled from the transcript's progress lines during the run.

| wall (s) | transient time (ms) | VDD (V) | ms per 1000 s since the previous row |
|---|---|---|---|
| 2220 | 50.43 | 0.605 | - |
| 2520 | 51.78 | 0.621 | 4.5 |
| 2820 | 53.11 | 0.637 | 4.4 |
| 3120 | 54.31 | 0.652 | 4.0 |
| 3420 | 55.49 | 0.666 | 3.9 |
| 3720 | 56.58 | 0.679 | 3.6 |
| 4020 | 57.43 | 0.689 | 2.8 |
| 4320 | 58.29 | 0.699 | 2.9 |
| 4620 | 59.03 | 0.708 | 2.5 |
| 4920 | 59.63 | 0.716 | 2.0 |
| 5220 | 60.31 | 0.724 | 2.2 |
| 5520 | 60.95 | 0.731 | 2.1 |
| 5820 | 61.58 | 0.739 | 2.1 |
| 6120 | 62.25 | 0.747 | 2.2 |
| 6420 | 62.84 | 0.754 | 2.0 |
| 6721 | 63.58 | 0.763 | 2.5 |
| 7021 | 64.29 | 0.771 | 2.4 |
| 7321 | 65.10 | 0.781 | 2.7 |
| 7621 | 65.88 | 0.791 | 2.6 |
| 7921 | 66.56 | 0.799 | 2.3 |
| 8223 | 67.21 | 0.807 | 2.2 |
| 8523 | 67.86 | 0.814 | 2.2 |
| 8823 | 68.42 | 0.821 | 1.9 |
| 8990 | 68.76 | 0.825 | 2.0 |

At the last sampled rate the remaining 32.3 ms would take another 16051 s. That is an extrapolation, not a measurement.

Why it stopped: the run budget, not the solver; no `Timestep too small` had been reported. The ramp is slow to simulate because the clocks run for most of it, at a rising frequency, and every cycle's edges are resolved.

## `fast10us` control on the same inputs

A changed setting counts only if f_osc stays within 1%, I_gen within 2%, and overlap and dead time within 0.2 ns of the baseline (`run.py`, `slowramp.moves()`). Both decks were rerun here on the netlists above.

As saved with each control: `baseline_fast10us_max_tt_27_120`: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9`, maximum step 20.00 ns; `tight_fast10us_max_tt_27_120`: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 reltol=1e-4 vntol=1e-7 abstol=1e-11`, maximum step 20.00 ns.

| deck | counting | f_osc (kHz) | I_gen (uA) | overlap (ns) | dead (ns) | df/f | dI/I | d overlap (ns) | d dead (ns) | within the tolerances |
|---|---|---|---|---|---|---|---|---|---|---|
| `baseline_fast10us_max_tt_27_120` | pass | 380.78 | 1.106 | 0.00 | 3.98 | 0.00% | 0.00% | 0.00 | 0.00 | yes |
| `tight_fast10us_max_tt_27_120` | pass | 377.42 | 1.085 | 0.00 | 3.98 | -0.88% | -1.88% | 0.00 | 0.01 | yes |

Both controls pass, and `tight` stays within the tolerances. The current in both is over the 1.0 uA budget: the recorded miss stands.

## The 99 `slow100ms` grid points

All 99 are **not run**. The `tt` attempt did not complete within 9000 s, and a fleet deck is killed at 3300 s (job ceiling 3600 s), so the grid is deferred on the strength of this one `tt`, 27 C, 1.20 V unit. The run time at the other grid points is unmeasured. An unsubmitted unit is not a pass.

## Reproducing

```sh
export PDK_ROOT=...   # an IHP-Open-PDK install
python3 sim/clock-gen/slowramp.py long sim/clock-gen/_build/long baseline_fast10us_max_tt_27_120 1800
python3 sim/clock-gen/slowramp.py long sim/clock-gen/_build/long tight_fast10us_max_tt_27_120 1800
python3 sim/clock-gen/slowramp.py long sim/clock-gen/_build/long tight_slow100ms_max 9000
python3 sim/clock-gen/slowramp.py long-record sim/clock-gen/_build/long 2026-12-29-tt-slow-ramp-long-budget
```

Decks, logs, graded results and progress samples are in [`2026-12-29-tt-slow-ramp-long-budget/`](2026-12-29-tt-slow-ramp-long-budget/).
