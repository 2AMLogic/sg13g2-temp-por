# Record 2026-12-26-fine-return-bcs-wcs: por_reset reset-path characterization

> **PARTIAL RECORD: 6 of 165 units have results.**

Six `full` units at 1.20 V, `bcs` and `wcs` at −40, 27 and 125 °C, on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53): one fleet job, `klt-sim-eeb736642aa8` on `m6i.4xlarge` (pool of 8), submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id. These are the first units beyond TT / 27 °C / 1.20 V on these decks ([fine-return record](2026-12-26-fine-return-tt.md)). The other 92 `full` units ran the earlier decks, whose return was traced at 198 ns and counts no `rel4` pass ([remaining corners record](2026-12-26-remaining-corners-and-nohys.md)); every other unit of the grid is in an earlier record. Measurements taken before the return do not all equal the earlier ones: `full_bcs_125_120` changes verdicts, and the other five units move slightly without changing any (see Campaign coverage).

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/00`: klt-sim-eeb736642aa8, m6i.4xlarge, pool of 8, 1843 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is now measured in seven of the 99
`full` units: TT, 27 °C and 1.20 V in the
[fine-return record](2026-12-26-fine-return-tt.md), and the six here. The other
92 `full` units still carry the 198 ns return and no `rel4` verdict.

### Differences before the return from the remaining-corners record

This record supersedes the
[remaining-corners record](2026-12-26-remaining-corners-and-nohys.md) for these
six units. The trips script did not change between the two, but the deck around
it did (issue #53 added the return's bracket-search sources and changed the dip
clock). The differences are attributed to the solver taking a different path on
the changed deck; no controlled rerun isolates that.

**`full_bcs_125_120` changes verdicts.** The comparator crosses half-rail twice
on the 12 V/s cycle, against 4 times before, so a falling decision now
qualifies. With a paired difference of 1.92 mV the unit has almost no
hysteresis, and the crossing count is evidently sensitive to the solver path.

| Measurement | Earlier record | This record |
|---|---|---|
| Falling decision / paired difference | n/a | 0.91663 V / 1.92 mV, outside 50 to 150 mV |
| Comparator / pin transitions, row 3 | 4 / 2, outside | 2 / 2, within |
| 4b at 0.60 V | unscored | within |
| 4b at trip − 50 mV | not run | pin asserted; unscored (the recorded bottom, 0.866634 V, is 17 nV above the trip − 50 mV the grader recomputes) |
| 4c step to 0.4 V | not run | within, 2.859 µs |
| 4d return from trip − 50 mV | not run | leaves valid low at 0.820 to 0.965 µs, outside |

**The other five units keep every earlier verdict.** Rising brackets are
identical. Falling decisions, paired differences and measured fault bottoms move
by at most 0.12 mV, the minimum pin voltage in the 0.60 V fault of
`full_wcs_125_120` by 0.3 mV, the largest pin voltage after the step deadline in
`full_bcs_27_120` from 0.36098 to 0.36047 V, and assertion and release delays by
a few nanoseconds, except the 12 V/s startup interval of `full_wcs_m40_120`,
which moves about 5 µs (−143.840 to 104.025 µs, now −138.772 to 109.093 µs).

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, the whole dip window of section 3. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s to the search level, through 16 halvings (10.7 µV, 0.89 µs at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 5 | 1 | 0 | 93 |
| Rising trip, 100 µs paused startup | 5 | 1 | 0 | 93 |
| Rising trip, 10 µs paused startup | 5 | 1 | 0 | 93 |
| Row 3, one release and one assertion on the quasi-static sweep | 6 | 0 | 0 | 93 |
| Paired hysteresis, 50 to 150 mV | 5 | 1 | 0 | 93 |
| 4a, high through the 1 µs dip and 10 µs recovery | 3 | 3 | 0 | 93 |
| 4b, 3 µs fault at 0.60 V | 3 | 3 | 0 | 93 |
| 4b, 3 µs fault at falling trip − 50 mV | 5 | 0 | 1 | 93 |
| 4c, step to 0.4 V | 1 | 5 | 0 | 93 |
| 4c, cold 100 µs ramp | 6 | 0 | 0 | 93 |
| 4c, cold 10 µs ramp | 5 | 1 | 0 | 93 |
| Released high without pull-up | 6 | 0 | 0 | 93 |
| 4d, 12 V/s startup | 0 | 1 | 5 | 93 |
| 4d, return from 0.60 V | 0 | 2 | 4 | 93 |
| 4d, return from trip − 50 mV | 0 | 3 | 3 | 93 |
| 4d, 12 V/s recovery from 0.4 V | 5 | 1 | 0 | 93 |
| 4d, 100 µs paused startup | 2 | 0 | 4 | 93 |
| 4d, 10 µs paused startup | 6 | 0 | 0 | 93 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_bcs_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.88193 | 99.51 | n/a | 0.882 | 7.174 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_120 | 0.96641 to 0.96914 | 0.96777 | 0.86524 | 102.53 | n/a | 0.865 | 7.324 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_120 | 0.91719 to 0.91992 | 0.91855 | 0.91663 | 1.92 | n/a | 0.917 | 11.952 | 0.000 / 1.298 | 2 / 2 | yes |
| full_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89907 | 87.85 | n/a | 0.899 | 5.607 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89297 | 91.21 | n/a | 0.893 | 5.612 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.96641 to 0.96914 | 0.96777 | 0.87964 | 88.13 | n/a | 0.880 | 5.907 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_bcs_m40_120 | 0.00006 | 0.00171 | -0.600 | no |
| full_bcs_27_120 | 0.00008 | 0.00280 | -0.600 | no |
| full_bcs_125_120 | 0.00011 | 0.00468 | -0.600 | no |
| full_wcs_m40_120 | 0.60000 | 0.00232 | 0.287 | yes |
| full_wcs_27_120 | 0.60000 | 0.00315 | 0.287 | yes |
| full_wcs_125_120 | 0.59972 | 0.00486 | 0.287 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_bcs_m40_120 | 0.60 V | 0.60000 | 0.00010 | 2.213 | 2.136 | no | yes |
| full_bcs_m40_120 | trip − 50 mV | 0.83193 | 0.00007 | 1.653 | 1.528 | no | yes |
| full_bcs_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.193 | 2.112 | no | yes |
| full_bcs_27_120 | trip − 50 mV | 0.81524 | 0.00008 | 1.753 | 1.628 | no | yes |
| full_bcs_125_120 | 0.60 V | 0.60000 | 0.00011 | 2.189 | 2.119 | no | yes |
| full_bcs_125_120 | trip − 50 mV | 0.86663 | 0.00009 | 1.701 | n/a | no | n/a |
| full_wcs_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_120 | trip − 50 mV | 0.84906 | 0.00008 | 2.345 | 2.220 | no | yes |
| full_wcs_27_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_27_120 | trip − 50 mV | 0.84297 | 0.00009 | 2.370 | 2.245 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.56208 | n/a | n/a | n/a | no |
| full_wcs_125_120 | trip − 50 mV | 0.82964 | 0.00011 | 2.462 | 2.337 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_bcs_m40_120 | 0.00036 | 0.00036 | 0.40006 | 3.634 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_120 | 0.00025 | 0.00025 | 0.36047 | 3.109 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_120 | 0.00019 | 0.00019 | 0.00039 | 2.859 | 1.19794 / 0.00000 / 1.19794 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_120 | 0.00334 | 0.27757 | 0.40047 | 10.842 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_120 | 0.00114 | 0.00120 | 0.40006 | 6.459 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.00048 | 0.00048 | 0.39901 | 4.612 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_bcs_m40_120 | 12 V/s startup | 0.98008 to 0.98281 | -158.152 to 89.713 | -158.102 to 89.763 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_120 | return from 0.60 V | n/a | 0.816 to 0.961 | 0.826 to 0.970 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | return from trip − 50 mV | n/a | 0.782 to 0.927 | 0.792 to 0.937 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9810074 to 0.9810181 | 1.463 to 2.373 | 1.478 to 2.388 | 0.981 to 0.981 | yes | yes |
| full_bcs_m40_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.234 to 1.461 | 0.245 to 1.473 | 0.986 to 0.998 | yes | n/a |
| full_bcs_m40_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.045 to 1.168 | 1.056 to 1.179 | 1.110 to 1.122 | yes | yes |
| full_bcs_27_120 | 12 V/s startup | 0.96641 to 0.96914 | -138.965 to 108.899 | -138.905 to 108.960 | 0.967 to 0.968 | yes | n/a |
| full_bcs_27_120 | return from 0.60 V | n/a | 0.824 to 0.969 | 0.835 to 0.980 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | return from trip − 50 mV | n/a | 0.788 to 0.933 | 0.799 to 0.944 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9675598 to 0.9675705 | 1.867 to 2.777 | 1.928 to 2.838 | 0.968 to 0.968 | yes | yes |
| full_bcs_27_120 | 100 µs paused startup | 0.96641 to 0.96914 | 0.446 to 1.673 | 0.458 to 1.685 | 0.975 to 0.987 | yes | n/a |
| full_bcs_27_120 | 10 µs paused startup | 0.96641 to 0.96914 | 1.058 to 1.181 | 1.070 to 1.193 | 1.098 to 1.110 | yes | yes |
| full_bcs_125_120 | 12 V/s startup | 0.91719 to 0.91992 | -232.091 to 15.773 | -231.686 to 16.179 | 0.917 to 0.917 | yes | no |
| full_bcs_125_120 | return from 0.60 V | n/a | 0.881 to 1.026 | 0.903 to 1.048 | 1.200 to 1.200 | yes | n/a |
| full_bcs_125_120 | return from trip − 50 mV | n/a | 0.820 to 0.965 | 0.843 to 0.987 | 1.200 to 1.200 | yes | no |
| full_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9172302 to 0.9172409 | 1.312 to 2.222 | 1.716 to 2.626 | 0.917 to 0.917 | yes | no |
| full_bcs_125_120 | 100 µs paused startup | 0.91719 to 0.91992 | 0.488 to 1.716 | 0.506 to 1.734 | 0.926 to 0.938 | yes | n/a |
| full_bcs_125_120 | 10 µs paused startup | 0.91719 to 0.91992 | 1.148 to 1.271 | 1.171 to 1.293 | 1.060 to 1.072 | yes | yes |
| full_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -138.772 to 109.093 | -138.752 to 109.113 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_120 | return from 0.60 V | n/a | 1.020 to 1.165 | 1.035 to 1.179 | 1.200 to 1.200 | yes | n/a |
| full_wcs_m40_120 | return from trip − 50 mV | n/a | 0.975 to 1.120 | 0.989 to 1.134 | 1.200 to 1.200 | yes | n/a |
| full_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9867325 to 0.9867432 | 3.003 to 3.912 | 3.022 to 3.932 | 0.987 to 0.987 | yes | yes |
| full_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 0.806 to 2.034 | 0.825 to 2.053 | 0.998 to 1.010 | yes | n/a |
| full_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 1.671 to 1.793 | 1.687 to 1.810 | 1.191 to 1.200 | yes | yes |
| full_wcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -140.957 to 106.907 | -140.938 to 106.927 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_120 | return from 0.60 V | n/a | 1.013 to 1.158 | 1.029 to 1.173 | 1.200 to 1.200 | yes | n/a |
| full_wcs_27_120 | return from trip − 50 mV | n/a | 0.966 to 1.110 | 0.981 to 1.126 | 1.200 to 1.200 | yes | n/a |
| full_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9839340 to 0.9839447 | 3.228 to 4.138 | 3.247 to 4.157 | 0.984 to 0.984 | yes | yes |
| full_wcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 1.058 to 2.286 | 1.077 to 2.305 | 0.998 to 1.010 | yes | yes |
| full_wcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.671 to 1.794 | 1.688 to 1.811 | 1.188 to 1.200 | yes | yes |
| full_wcs_125_120 | 12 V/s startup | 0.96641 to 0.96914 | -49.378 to 198.486 | -49.312 to 198.553 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 1.046 to 1.191 | 1.064 to 1.208 | 1.200 to 1.200 | yes | n/a |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 0.986 to 1.131 | 1.004 to 1.149 | 1.200 to 1.200 | yes | n/a |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9686172 to 0.9686279 | 3.327 to 4.237 | 3.390 to 4.300 | 0.969 to 0.969 | yes | yes |
| full_wcs_125_120 | 100 µs paused startup | 0.96641 to 0.96914 | 1.132 to 2.360 | 1.152 to 2.380 | 0.983 to 0.995 | yes | yes |
| full_wcs_125_120 | 10 µs paused startup | 0.96641 to 0.96914 | 1.756 to 1.879 | 1.777 to 1.899 | 1.182 to 1.194 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_wcs_m40_120`: 12 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0822245, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.5e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-fine-return-bcs-wcs/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-fine-return-bcs-wcs/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
