# Record 2026-12-26-fine-return-ff-fs-tt: por_reset reset-path characterization

> **PARTIAL RECORD: 8 of 165 units have results.**

Eight `full` units at 1.20 V, `ff` and `fs` at −40, 27 and 125 °C and `tt` at −40 and 125 °C, on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53): one fleet job, `klt-sim-f7c9dab55d50` on `m6i.4xlarge` (pool of 8), submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id. With the [TT](2026-12-26-fine-return-tt.md) and [`bcs` / `wcs`](2026-12-26-fine-return-bcs-wcs.md) records, 15 of the 99 `full` units carry the 10 ns return; the other 84 ran the earlier decks, whose return was traced at 198 ns and counts no `rel4` pass ([remaining corners record](2026-12-26-remaining-corners-and-nohys.md)). Measurements taken before the return do not all equal the earlier ones: `full_tt_125_120` changes one verdict, and the other seven units move slightly without changing any (see Campaign coverage).

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/00`: klt-sim-f7c9dab55d50, m6i.4xlarge, pool of 8, 1876 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is now measured in 15 of the 99
`full` units: TT, 27 °C and 1.20 V in the [fine-return record](2026-12-26-fine-return-tt.md),
`bcs` and `wcs` at 1.20 V in the [next one](2026-12-26-fine-return-bcs-wcs.md),
and the eight here. The other 84 `full` units still carry the 198 ns return
and no `rel4` verdict.

### Differences before the return from the remaining-corners record

This record supersedes the
[remaining-corners record](2026-12-26-remaining-corners-and-nohys.md) for these
eight units. The trips script did not change between the two, but the deck
around it did (issue #53 added the return's bracket-search sources and changed
the dip clock). The differences are attributed to the solver taking a
different path on the changed deck; no controlled rerun isolates that.

**`full_tt_125_120` changes one verdict.** The 3 µs fault at trip − 50 mV goes
from within to unscored: the falling decision moves from 0.891731 to
0.891679 V, and the recorded fault bottom (0.841679 V) now sits 22 nV above
the overdrive threshold the grader recomputes from that decision. Its 1 µs
dip margin moves by 1 mV (0.285 to 0.286 V); the verdict stays within.

**The other seven units keep every earlier verdict.** Rising brackets are
identical. Falling decisions move by at most 0.10 mV (`full_ff_27_120`,
0.862286 to 0.862372 V; `full_fs_27_120`, 0.831310 to 0.831412 V) and the pin
assertion voltage by as much; assertion and release times move by a few
nanoseconds. `full_ff_125_120` still has no falling decision: the comparator
crossed half-rail 18 times on the sweep, against 10 before.
`full_tt_m40_120` aborted one analysis, which completed at `reltol=1.2e-3`.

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
| Bisected rising trip, 0.92 to 1.06 V | 6 | 2 | 0 | 91 |
| Rising trip, 100 µs paused startup | 6 | 2 | 0 | 91 |
| Rising trip, 10 µs paused startup | 6 | 2 | 0 | 91 |
| Row 3, one release and one assertion on the quasi-static sweep | 7 | 1 | 0 | 91 |
| Paired hysteresis, 50 to 150 mV | 6 | 1 | 1 | 91 |
| 4a, high through the 1 µs dip and 10 µs recovery | 7 | 1 | 0 | 91 |
| 4b, 3 µs fault at 0.60 V | 7 | 0 | 1 | 91 |
| 4b, 3 µs fault at falling trip − 50 mV | 6 | 0 | 2 | 91 |
| 4c, step to 0.4 V | 0 | 7 | 1 | 91 |
| 4c, cold 100 µs ramp | 8 | 0 | 0 | 91 |
| 4c, cold 10 µs ramp | 8 | 0 | 0 | 91 |
| Released high without pull-up | 8 | 0 | 0 | 91 |
| 4d, 12 V/s startup | 0 | 2 | 6 | 91 |
| 4d, return from 0.60 V | 0 | 2 | 6 | 91 |
| 4d, return from trip − 50 mV | 0 | 3 | 5 | 91 |
| 4d, 12 V/s recovery from 0.4 V | 6 | 2 | 0 | 91 |
| 4d, 100 µs paused startup | 0 | 1 | 7 | 91 |
| 4d, 10 µs paused startup | 8 | 0 | 0 | 91 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.89168 | 56.95 | n/a | 0.892 | 7.721 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.88040 | 101.05 | n/a | 0.880 | 6.533 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.96367 to 0.96641 | 0.96504 | 0.86237 | 102.67 | n/a | 0.862 | 6.688 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_120 | 0.90898 to 0.91172 | 0.91035 | n/a | n/a | n/a | 0.910 | 11.321 | 0.000 / 1.298 | 18 / 2 | no |
| full_fs_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.87354 | 107.91 | n/a | 0.874 | 6.423 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.95820 to 0.96094 | 0.95957 | 0.83141 | 128.16 | n/a | 0.831 | 6.491 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_120 | 0.87344 to 0.87617 | 0.87480 | 0.86696 | 7.84 | n/a | 0.867 | 8.989 | 0.000 / 1.299 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_120 | 0.20952 | 0.00210 | -0.390 | no |
| full_tt_125_120 | 0.59876 | 0.00476 | 0.286 | yes |
| full_ff_m40_120 | 0.60000 | 0.00201 | 0.293 | yes |
| full_ff_27_120 | 0.59989 | 0.00296 | 0.292 | yes |
| full_ff_125_120 | 0.59645 | 0.00480 | 0.071 | yes |
| full_fs_m40_120 | 0.60000 | 0.00193 | 0.289 | yes |
| full_fs_27_120 | 0.59993 | 0.00288 | 0.289 | yes |
| full_fs_125_120 | 0.59738 | 0.00488 | 0.286 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_tt_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| full_fs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.892 | 2.818 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.84430 | 0.00007 | 1.960 | 1.835 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.678 | 2.603 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.84168 | 0.00010 | 2.097 | n/a | no | n/a |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00010 | 2.658 | 2.581 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.83040 | 0.00007 | 1.989 | 1.864 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.642 | 2.561 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.81237 | 0.00008 | 2.115 | 1.990 | no | yes |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00012 | 2.640 | n/a | no | n/a |
| full_ff_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.00062 | 3.053 | 2.974 | no | yes |
| full_fs_m40_120 | trip − 50 mV | 0.82354 | 0.00007 | 2.136 | 2.011 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 2.885 | 2.798 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.78141 | 0.00008 | 2.309 | 2.184 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.860 | 2.780 | no | yes |
| full_fs_125_120 | trip − 50 mV | 0.81696 | 0.00010 | 2.393 | 2.268 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.553 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.00028 | 0.00028 | 0.39563 | 3.615 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00036 | 0.00036 | 0.40004 | 4.335 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00025 | 0.00025 | 0.39957 | 3.729 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00019 | 0.00019 | n/a | n/a | 1.19794 / 0.00000 / 1.19794 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00053 | 0.00271 | 0.40010 | 6.014 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00033 | 0.00034 | 0.39952 | 4.589 | 1.19997 / 0.00000 / 1.19997 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.00022 | 0.00023 | 0.39076 | 3.849 | 1.19878 / 0.00000 / 1.19878 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -97.843 to 150.021 | -97.829 to 150.036 | 0.984 to 0.985 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 0.930 to 1.075 | 0.942 to 1.087 | 1.200 to 1.200 | yes | n/a |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.936 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_tt_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_tt_125_120 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 0.974 to 1.118 | 0.992 to 1.136 | 1.200 to 1.200 | yes | n/a |
| full_tt_125_120 | return from trip − 50 mV | n/a | 0.913 to 1.057 | 0.931 to 1.075 | 1.200 to 1.200 | yes | n/a |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.185 | 0.949 to 0.949 | yes | yes |
| full_tt_125_120 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_tt_125_120 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_ff_m40_120 | 12 V/s startup | 0.98008 to 0.98281 | -182.191 to 65.673 | -182.170 to 65.695 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 0.905 to 1.049 | 0.915 to 1.060 | 1.200 to 1.200 | yes | n/a |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 0.864 to 1.009 | 0.875 to 1.019 | 1.200 to 1.200 | yes | n/a |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9807190 to 0.9807297 | 1.368 to 2.278 | 1.386 to 2.296 | 0.981 to 0.981 | yes | yes |
| full_ff_m40_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.445 to 1.673 | 0.457 to 1.685 | 0.988 to 1.000 | yes | n/a |
| full_ff_m40_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.288 to 1.411 | 1.300 to 1.423 | 1.139 to 1.151 | yes | yes |
| full_ff_27_120 | 12 V/s startup | 0.96367 to 0.96641 | -30.238 to 217.627 | -30.173 to 217.691 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 0.910 to 1.055 | 0.923 to 1.068 | 1.200 to 1.200 | yes | n/a |
| full_ff_27_120 | return from trip − 50 mV | n/a | 0.863 to 1.008 | 0.876 to 1.021 | 1.200 to 1.200 | yes | n/a |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9661285 to 0.9661392 | 2.001 to 2.911 | 2.066 to 2.976 | 0.966 to 0.966 | yes | yes |
| full_ff_27_120 | 100 µs paused startup | 0.96367 to 0.96641 | 0.771 to 1.999 | 0.785 to 2.012 | 0.976 to 0.988 | yes | n/a |
| full_ff_27_120 | 10 µs paused startup | 0.96367 to 0.96641 | 1.321 to 1.443 | 1.335 to 1.458 | 1.127 to 1.139 | yes | yes |
| full_ff_125_120 | 12 V/s startup | 0.90898 to 0.91172 | -129.773 to 118.092 | -129.324 to 118.540 | 0.910 to 0.910 | yes | no |
| full_ff_125_120 | return from 0.60 V | n/a | 0.974 to 1.118 | 0.999 to 1.144 | 1.200 to 1.200 | yes | n/a |
| full_ff_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9102554 to 0.9102661 | 1.270 to 2.180 | 1.717 to 2.627 | 0.910 to 0.910 | yes | no |
| full_ff_125_120 | 100 µs paused startup | 0.90898 to 0.91172 | 0.835 to 2.063 | 0.855 to 2.083 | 0.922 to 0.934 | yes | n/a |
| full_ff_125_120 | 10 µs paused startup | 0.90898 to 0.91172 | 1.442 to 1.565 | 1.469 to 1.592 | 1.088 to 1.100 | yes | yes |
| full_fs_m40_120 | 12 V/s startup | 0.98008 to 0.98281 | -130.506 to 117.359 | -130.492 to 117.373 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 0.854 to 0.998 | 0.865 to 1.010 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 0.813 to 0.958 | 0.825 to 0.970 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9813385 to 0.9813492 | 1.657 to 2.567 | 1.672 to 2.582 | 0.981 to 0.981 | yes | yes |
| full_fs_m40_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.323 to 1.551 | 0.337 to 1.565 | 0.987 to 0.999 | yes | n/a |
| full_fs_m40_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.230 to 1.353 | 1.244 to 1.366 | 1.132 to 1.144 | yes | yes |
| full_fs_27_120 | 12 V/s startup | 0.95820 to 0.96094 | -58.460 to 189.405 | -58.361 to 189.504 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 0.852 to 0.997 | 0.864 to 1.009 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | return from trip − 50 mV | n/a | 0.812 to 0.957 | 0.825 to 0.970 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9603180 to 0.9603287 | 2.285 to 3.195 | 2.360 to 3.270 | 0.960 to 0.960 | yes | yes |
| full_fs_27_120 | 100 µs paused startup | 0.95820 to 0.96094 | 0.690 to 1.918 | 0.705 to 1.933 | 0.969 to 0.981 | yes | n/a |
| full_fs_27_120 | 10 µs paused startup | 0.95820 to 0.96094 | 1.247 to 1.370 | 1.262 to 1.385 | 1.112 to 1.124 | yes | yes |
| full_fs_125_120 | 12 V/s startup | 0.87344 to 0.87617 | -225.110 to 22.755 | -224.714 to 23.150 | 0.873 to 0.874 | yes | no |
| full_fs_125_120 | return from 0.60 V | n/a | 0.884 to 1.029 | 0.904 to 1.049 | 1.200 to 1.200 | yes | n/a |
| full_fs_125_120 | return from trip − 50 mV | n/a | 0.802 to 0.946 | 0.821 to 0.966 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | 0.8735550 to 0.8735657 | 2.066 to 2.976 | 2.458 to 3.367 | 0.874 to 0.874 | yes | no |
| full_fs_125_120 | 100 µs paused startup | 0.87344 to 0.87617 | 0.706 to 1.934 | 0.725 to 1.953 | 0.885 to 0.897 | yes | no |
| full_fs_125_120 | 10 µs paused startup | 0.87344 to 0.87617 | 1.350 to 1.473 | 1.371 to 1.494 | 1.041 to 1.053 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_tt_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569196, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-fine-return-ff-fs-tt/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-fine-return-ff-fs-tt/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
