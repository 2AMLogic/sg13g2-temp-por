# Record 2026-12-26-fine-return-tt: por_reset reset-path characterization

> **PARTIAL RECORD: 2 of 165 units have results.**

Two TT, 27 °C, 1.20 V units run locally, `full` and the `nocap` control; the other 163 units remain under issue #25. Supersedes the reading of 2026-12-26-shared-crossing-tt for the 12 V/s return from 0.4 V (issue #53): the dip transient now traces that return at the 10 ns section 3 limit from its start to 100 ns after it ends, and the return has its own rising bracket, `vrise_rel4`, found by replaying the dips through the 0.4 V hold and then rising at 12 V/s to the search level through sixteen halvings. The `full` unit ran for 2570 s and its dip transient kept 6,755,150 points, so the deck timeout is now 3300 s. At this point the cold 12 V/s ramp and the paused 100 µs startup land on the same bracket levels, as does this search at a 10 µs or 40 µs time step. Earlier records are kept unchanged.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (local-parallel), nocap (local-parallel)

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, the whole dip window of section 3. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s to the search level, through 16 halvings (10.7 µV, 0.89 µs at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 1 | 0 | 0 | 98 |
| Rising trip, 100 µs paused startup | 1 | 0 | 0 | 98 |
| Rising trip, 10 µs paused startup | 1 | 0 | 0 | 98 |
| Row 3, one release and one assertion on the quasi-static sweep | 1 | 0 | 0 | 98 |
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
| 4d, 12 V/s recovery from 0.4 V | 1 | 0 | 0 | 98 |
| 4d, 100 µs paused startup | 0 | 0 | 1 | 98 |
| 4d, 10 µs paused startup | 1 | 0 | 0 | 98 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_27_120 | 0.59997 | 0.00293 | 0.290 | yes |
| nocap_tt_27_120 | 0.00007 | -0.00029 | -0.600 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_tt_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| nocap_tt_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.725 | 2.648 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.83013 | 0.00008 | 2.034 | 1.909 | no | yes |
| nocap_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.366 | n/a | no | n/a |
| nocap_tt_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.312 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.931 to 1.076 | 0.944 to 1.089 | 1.200 to 1.200 | yes | n/a |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | yes | yes |
| full_tt_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_tt_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| nocap_tt_27_120 | return from 0.60 V | n/a | 0.101 to 0.246 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_tt_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | -0.019 to 0.890 | 0.004 to 0.914 | 0.979 to 0.979 | yes | no |

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-fine-return-tt/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-fine-return-tt/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
