# Record 2026-12-26-resolved-holds-tt: por_reset reset-path characterization

> **PARTIAL RECORD: 3 of 165 units have results.**

This TT, 27 °C, 1.20 V run covers the full circuit and both controls with the host's installed ihp-sg13g2 PDK (0.3.0) and ngspice 47. It supersedes the bracket-scored TT record: the 0.4 V holds are sampled at the 10 ns step and the step taken is recorded, the no-pull-up pin is read at the release deadline after startup and after recovery, and a release below the 0.92 V floor counts outside. The remaining corners, temperatures and supplies are outstanding under #25.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (local-parallel), nocap (local-parallel), nohys (local-parallel)

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only if the largest time step in it is at most 10 ns.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. Dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 1 | 0 | 0 | 98 |
| Rising trip, 100 µs paused startup | 1 | 0 | 0 | 98 |
| Rising trip, 10 µs paused startup | 1 | 0 | 0 | 98 |
| Paired hysteresis, 50 to 150 mV | 1 | 0 | 0 | 98 |
| 4a, high through the 1 µs dip and 10 µs recovery | 1 | 0 | 0 | 98 |
| 4b, 3 µs fault at 0.60 V | 1 | 0 | 0 | 98 |
| 4b, 3 µs fault at falling trip − 50 mV | 1 | 0 | 0 | 98 |
| 4c, step to 0.4 V | 0 | 1 | 0 | 98 |
| 4c, cold 100 µs ramp | 1 | 0 | 0 | 98 |
| 4c, cold 10 µs ramp | 1 | 0 | 0 | 98 |
| Released high without pull-up | 1 | 0 | 0 | 98 |
| 4d, 12 V/s startup | 0 | 0 | 1 | 98 |
| 4d, return from 0.60 V | 0 | 0 | 1 | 98 |
| 4d, return from trip − 50 mV | 0 | 0 | 1 | 98 |
| 4d, 12 V/s recovery from 0.4 V | 0 | 0 | 1 | 98 |
| 4d, 100 µs paused startup | 0 | 0 | 1 | 98 |
| 4d, 10 µs paused startup | 1 | 0 | 0 | 98 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) |
|---|---|---:|---:|---:|---|---:|---:|---|
| full_tt_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88014 | 98.57 | n/a | 0.880 | 6.353 | 0.000 / 1.300 |
| nohys_tt_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.97899 | -0.28 | yes | 0.979 | 6.726 | 0.000 / 1.300 |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_27_120 | 0.59997 | 0.00298 | 0.272 | yes |
| nocap_tt_27_120 | 0.00007 | -0.00023 | -0.600 | no |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Max pin after assertion (V) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.720 | 2.643 | 0.20000 | yes |
| full_tt_27_120 | trip − 50 mV | 0.83014 | 0.00008 | 2.030 | 1.905 | 0.20000 | yes |
| nocap_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.365 | n/a | 0.20000 | n/a |
| nocap_tt_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.307 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 3.14 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---|---|---|---|---|---|
| full_tt_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -117.301 to 130.564 | -116.455 to 131.410 | 0.979 to 0.979 | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.930 to 1.075 | 0.943 to 1.088 | 1.200 to 1.200 | n/a |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.889 to 1.034 | 0.902 to 1.047 | 1.200 to 1.200 | n/a |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | n/a | -18435.713 to 48234.954 | -18435.118 to 48235.549 | 0.979 to 0.979 | n/a |
| full_tt_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.725 to 1.953 | 0.807 to 2.035 | 0.990 to 1.002 | n/a |
| full_tt_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.306 to 1.429 | 1.341 to 1.464 | 1.141 to 1.153 | yes |

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-resolved-holds-tt/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-resolved-holds-tt/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
