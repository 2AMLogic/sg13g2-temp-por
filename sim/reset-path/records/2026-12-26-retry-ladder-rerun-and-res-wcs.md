# Record 2026-12-26-retry-ladder-rerun-and-res-wcs: por_reset reset-path characterization

> **PARTIAL RECORD: 14 of 165 units have results.**

Two fleet jobs used decks with the retry ladder (`run.RECOVERY`). Both were
collected again by job ID after the original worktree was removed with the
merge of PR #54. Job `full/00` supersedes five units from the
[first fleet record](2026-12-26-first-fleet-slices.md) that stopped with
"Timestep too small" (`ss`, `sf` and `res_bcs` at −40 °C). Four recovered
every aborted analysis and now have a bisected rising trip. In
`full_ss_m40_132` no rung completed the 1.30 V search endpoint. Job
`full/04` records the nine units at the `res_wcs` corner.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/00`: klt-sim-a97380fb791d, m6i.4xlarge, pool of 8, 203 s.
- Job `full/04`: klt-sim-f5eafa65cb2f, m6i.4xlarge, pool of 8, 365 s.

## Campaign coverage

The fleet columns count distinct units across the first fleet record and this
record. The [local TT record](2026-12-26-shared-crossing-tt.md) adds verified
results for `full_tt_27_120` and `nohys_tt_27_120`. Its `nocap_tt_27_120`
also has a fleet result.

| Variant | Verified fleet results | Without a fleet result | Verified results across all three records | Without a verified result |
|---|---:|---:|---:|---:|
| `full` | 36 | 63 | 37 | 62 |
| `nocap` | 33 | 0 | 33 | 0 |
| `nohys` | 0 | 33 | 1 | 32 |
| Total | 69 | 96 | 71 | 94 |

The 62 outstanding `full` units are the other eight `tt` points and all nine
points at each of the `ff`, `fs`, `hbt_bcs`, `hbt_wcs`, `bcs` and `wcs`
corners. The fleet refused the remaining launches with `batch_no_capacity`
while launch reservations up to 40 h old held the shared vCPU budget.

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to the end of the hold. Its smooth 12 V/s return is traced at 200 ns, coarser than the section 3 limit of 10 ns. Section 3 coverage of the slow return is outstanding under issue #25: its 4d result is never counted within. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. Dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 13 | 0 | 1 | 85 |
| Rising trip, 100 µs paused startup | 14 | 0 | 0 | 85 |
| Rising trip, 10 µs paused startup | 14 | 0 | 0 | 85 |
| Row 3, one release and one assertion on the quasi-static sweep | 14 | 0 | 0 | 85 |
| Paired hysteresis, 50 to 150 mV | 13 | 0 | 1 | 85 |
| 4a, high through the 1 µs dip and 10 µs recovery | 10 | 4 | 0 | 85 |
| 4b, 3 µs fault at 0.60 V | 5 | 9 | 0 | 85 |
| 4b, 3 µs fault at falling trip − 50 mV | 10 | 0 | 4 | 85 |
| 4c, step to 0.4 V | 0 | 14 | 0 | 85 |
| 4c, cold 100 µs ramp | 14 | 0 | 0 | 85 |
| 4c, cold 10 µs ramp | 12 | 2 | 0 | 85 |
| Released high without pull-up | 14 | 0 | 0 | 85 |
| 4d, 12 V/s startup | 0 | 0 | 14 | 85 |
| 4d, return from 0.60 V | 5 | 1 | 8 | 85 |
| 4d, return from trip − 50 mV | 1 | 1 | 12 | 85 |
| 4d, 12 V/s recovery from 0.4 V | 0 | 0 | 14 | 85 |
| 4d, 100 µs paused startup | 3 | 0 | 11 | 85 |
| 4d, 10 µs paused startup | 14 | 0 | 0 | 85 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_ss_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89926 | 87.66 | n/a | 0.899 | 5.247 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | n/a | n/a | 0.89932 | n/a | n/a | 0.899 | 6.968 | 0.000 / n/a | 2 / 2 | yes |
| full_sf_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89740 | 86.78 | n/a | 0.897 | 5.361 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89740 | 86.78 | n/a | 0.897 | 6.215 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89478 | 89.40 | n/a | 0.895 | 6.942 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89380 | 90.38 | n/a | 0.894 | 5.025 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89382 | 90.36 | n/a | 0.894 | 5.811 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89383 | 90.35 | n/a | 0.894 | 6.611 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 5.099 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 5.845 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 6.605 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_108 | 0.94453 to 0.94727 | 0.94590 | 0.89175 | 54.15 | n/a | 0.892 | 6.445 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_120 | 0.94453 to 0.94727 | 0.94590 | 0.89175 | 54.15 | n/a | 0.892 | 7.216 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_132 | 0.94453 to 0.94727 | 0.94590 | 0.89174 | 54.15 | n/a | 0.892 | 8.001 | 0.000 / 1.299 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_ss_m40_108 | 0.00012 | 0.00230 | -0.540 | no |
| full_ss_m40_132 | 0.60000 | 0.00211 | 0.096 | yes |
| full_sf_m40_108 | 0.00007 | 0.00221 | -0.540 | no |
| full_sf_m40_120 | 0.00007 | 0.00222 | -0.600 | no |
| full_res_bcs_m40_120 | 0.00006 | 0.00172 | -0.600 | no |
| full_res_wcs_m40_108 | 0.60000 | 0.00219 | 0.292 | yes |
| full_res_wcs_m40_120 | 0.60000 | 0.00221 | 0.290 | yes |
| full_res_wcs_m40_132 | 0.60000 | 0.00189 | 0.289 | yes |
| full_res_wcs_27_108 | 0.59997 | 0.00297 | 0.292 | yes |
| full_res_wcs_27_120 | 0.59997 | 0.00303 | 0.290 | yes |
| full_res_wcs_27_132 | 0.59997 | 0.00305 | 0.288 | yes |
| full_res_wcs_125_108 | 0.59876 | 0.00459 | 0.291 | yes |
| full_res_wcs_125_120 | 0.59876 | 0.00477 | 0.289 | yes |
| full_res_wcs_125_132 | 0.59876 | 0.00507 | 0.287 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_ss_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.03022 | 3.089 | 3.029 | no | no |
| full_ss_m40_108 | trip − 50 mV | 0.84926 | 0.00008 | 1.814 | 1.689 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_ss_m40_132 | trip − 50 mV | 0.84932 | 0.00008 | 2.147 | 2.022 | no | yes |
| full_sf_m40_108 | 0.60 V | 0.60000 | 0.00016 | 2.561 | 2.501 | no | yes |
| full_sf_m40_108 | trip − 50 mV | 0.84740 | 0.00008 | 1.672 | 1.547 | no | yes |
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00016 | 2.739 | 2.666 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.84740 | 0.00008 | 1.848 | 1.723 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.417 | 2.343 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.84478 | 0.00007 | 1.635 | n/a | no | n/a |
| full_res_wcs_m40_108 | 0.60 V | 0.60000 | 0.51660 | n/a | n/a | n/a | no |
| full_res_wcs_m40_108 | trip − 50 mV | 0.84380 | 0.00007 | 2.105 | 1.980 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_res_wcs_m40_120 | trip − 50 mV | 0.84382 | 0.00007 | 2.316 | 2.191 | no | yes |
| full_res_wcs_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_res_wcs_m40_132 | trip − 50 mV | 0.84383 | 0.00007 | 2.504 | n/a | no | n/a |
| full_res_wcs_27_108 | 0.60 V | 0.60000 | 0.00018 | 3.012 | 2.947 | no | yes |
| full_res_wcs_27_108 | trip − 50 mV | 0.82855 | 0.00008 | 2.197 | 2.072 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.58058 | n/a | n/a | n/a | no |
| full_res_wcs_27_120 | trip − 50 mV | 0.82855 | 0.00008 | 2.411 | 2.286 | no | yes |
| full_res_wcs_27_132 | 0.60 V | 0.60000 | 0.59996 | n/a | n/a | n/a | no |
| full_res_wcs_27_132 | trip − 50 mV | 0.82855 | 0.00008 | 2.599 | 2.474 | no | yes |
| full_res_wcs_125_108 | 0.60 V | 0.60000 | 0.00016 | 2.962 | 2.900 | no | yes |
| full_res_wcs_125_108 | trip − 50 mV | 0.84175 | 0.00010 | 2.267 | n/a | no | n/a |
| full_res_wcs_125_120 | 0.60 V | 0.60000 | 0.48228 | n/a | n/a | n/a | no |
| full_res_wcs_125_120 | trip − 50 mV | 0.84175 | 0.00010 | 2.477 | n/a | no | n/a |
| full_res_wcs_125_132 | 0.60 V | 0.60000 | 0.59518 | n/a | n/a | n/a | no |
| full_res_wcs_125_132 | trip − 50 mV | 0.84174 | 0.00011 | 2.664 | 2.539 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_ss_m40_108 | 0.00334 | 0.27760 | 0.40051 | 9.235 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_132 | 0.00334 | 0.27760 | 0.40051 | 9.944 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_108 | 0.00155 | 0.00160 | 0.40053 | 5.323 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_120 | 0.00155 | 0.00160 | 0.40053 | 5.584 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00090 | 0.40034 | 4.721 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_108 | 0.00086 | 0.00090 | 0.40025 | 6.223 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00086 | 0.00090 | 0.40025 | 6.452 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_132 | 0.00086 | 0.00090 | 0.40025 | 6.664 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.844 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 5.052 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_132 | 0.00047 | 0.00047 | 0.39986 | 5.240 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_108 | 0.00028 | 0.00028 | 0.39646 | 4.077 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_120 | 0.00028 | 0.00028 | 0.39659 | 4.282 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_132 | 0.00028 | 0.00028 | 0.39664 | 4.470 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_ss_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -126.660 to 121.204 | -126.399 to 121.465 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 1.009 to 1.154 | 1.025 to 1.170 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 0.973 to 1.118 | 0.989 to 1.134 | 1.080 to 1.080 | yes | n/a |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7757.441 to 48909.622 | -7757.422 to 48909.641 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 1.309 to 1.431 | 1.324 to 1.447 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_132 | 12 V/s startup | n/a | -27768.419 to 82251.581 | -27768.402 to 82251.598 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 0.934 to 1.079 | 0.946 to 1.091 | 1.320 to 1.320 | yes | n/a |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 0.896 to 1.041 | 0.908 to 1.053 | 1.320 to 1.320 | yes | n/a |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27757.438 to 48909.624 | -27757.420 to 48909.643 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 1.383 to 1.506 | 1.398 to 1.521 | 1.156 to 1.168 | yes | yes |
| full_sf_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -71.795 to 176.070 | -71.779 to 176.086 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_108 | return from 0.60 V | n/a | 1.064 to 1.209 | 1.078 to 1.222 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_108 | return from trip − 50 mV | n/a | 1.027 to 1.172 | 1.041 to 1.186 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7932.759 to 48734.304 | -7932.744 to 48734.319 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.666 to 1.894 | 0.681 to 1.909 | 0.994 to 1.006 | yes | n/a |
| full_sf_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.369 to 1.492 | 1.383 to 1.506 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -80.125 to 167.740 | -79.862 to 168.003 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 1.014 to 1.159 | 1.026 to 1.171 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 0.975 to 1.120 | 0.987 to 1.132 | 1.200 to 1.200 | yes | n/a |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17932.759 to 48734.304 | -17932.744 to 48734.319 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.666 to 1.894 | 0.681 to 1.909 | 0.994 to 1.006 | yes | n/a |
| full_sf_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.454 to 1.577 | 1.467 to 1.590 | 1.162 to 1.174 | yes | yes |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -84.556 to 163.308 | -84.543 to 163.322 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.838 to 0.983 | 0.849 to 0.994 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.804 to 0.949 | 0.815 to 0.959 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17944.607 to 48722.455 | -17944.594 to 48722.469 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.089 to 1.212 | 1.102 to 1.225 | 1.118 to 1.130 | yes | yes |
| full_res_wcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -107.688 to 140.177 | -107.672 to 140.193 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_108 | return from 0.60 V | n/a | 1.030 to 1.175 | 1.045 to 1.190 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_m40_108 | return from trip − 50 mV | n/a | 0.984 to 1.129 | 0.999 to 1.144 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7968.498 to 48698.564 | -7968.482 to 48698.581 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.764 to 1.992 | 0.780 to 2.008 | 0.995 to 1.007 | yes | n/a |
| full_res_wcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.503 to 1.626 | 1.517 to 1.640 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -108.518 to 139.347 | -108.501 to 139.363 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 0.985 to 1.130 | 0.998 to 1.143 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 0.937 to 1.082 | 0.950 to 1.095 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17968.499 to 48698.564 | -17968.482 to 48698.580 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.764 to 1.992 | 0.780 to 2.008 | 0.995 to 1.007 | yes | n/a |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.620 to 1.743 | 1.634 to 1.757 | 1.182 to 1.194 | yes | yes |
| full_res_wcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -108.825 to 139.040 | -108.809 to 139.056 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_132 | return from 0.60 V | n/a | 0.960 to 1.105 | 0.972 to 1.117 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_m40_132 | return from trip − 50 mV | n/a | 0.911 to 1.056 | 0.923 to 1.068 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27968.499 to 48698.564 | -27968.482 to 48698.580 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.764 to 1.992 | 0.780 to 2.008 | 0.995 to 1.007 | yes | n/a |
| full_res_wcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.620 to 1.743 | 1.634 to 1.757 | 1.182 to 1.194 | yes | yes |
| full_res_wcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -160.625 to 87.240 | -160.597 to 87.267 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_108 | return from 0.60 V | n/a | 1.019 to 1.164 | 1.034 to 1.179 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_108 | return from trip − 50 mV | n/a | 0.970 to 1.115 | 0.985 to 1.130 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_27_108 | 12 V/s recovery from 0.4 V | n/a | -8477.670 to 48189.392 | -8477.643 to 48189.420 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.937 to 2.165 | 0.954 to 2.181 | 0.992 to 1.004 | yes | n/a |
| full_res_wcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.501 to 1.624 | 1.516 to 1.639 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -160.625 to 87.240 | -160.597 to 87.267 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 0.983 to 1.128 | 0.997 to 1.142 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 0.931 to 1.076 | 0.945 to 1.090 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | n/a | -18477.671 to 48189.392 | -18477.643 to 48189.420 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.937 to 2.165 | 0.954 to 2.182 | 0.992 to 1.004 | yes | n/a |
| full_res_wcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.621 to 1.744 | 1.637 to 1.760 | 1.177 to 1.189 | yes | yes |
| full_res_wcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -160.626 to 87.239 | -160.596 to 87.269 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_132 | return from 0.60 V | n/a | 0.964 to 1.108 | 0.977 to 1.122 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_27_132 | return from trip − 50 mV | n/a | 0.911 to 1.056 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_27_132 | 12 V/s recovery from 0.4 V | n/a | -28477.671 to 48189.392 | -28477.643 to 48189.420 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.937 to 2.165 | 0.954 to 2.182 | 0.992 to 1.004 | yes | n/a |
| full_res_wcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.621 to 1.744 | 1.637 to 1.760 | 1.177 to 1.189 | yes | yes |
| full_res_wcs_125_108 | 12 V/s startup | 0.94453 to 0.94727 | -85.171 to 162.693 | -84.970 to 162.895 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_108 | return from 0.60 V | n/a | 1.047 to 1.192 | 1.066 to 1.211 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_108 | return from trip − 50 mV | n/a | 0.966 to 1.111 | 0.985 to 1.130 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_125_108 | 12 V/s recovery from 0.4 V | n/a | -11136.476 to 45530.587 | -11136.333 to 45530.730 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_108 | 100 µs paused startup | 0.94453 to 0.94727 | 1.068 to 2.296 | 1.087 to 2.315 | 0.960 to 0.972 | yes | yes |
| full_res_wcs_125_108 | 10 µs paused startup | 0.94453 to 0.94727 | 1.615 to 1.738 | 1.635 to 1.758 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_120 | 12 V/s startup | 0.94453 to 0.94727 | -85.171 to 162.693 | -84.970 to 162.895 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_120 | return from 0.60 V | n/a | 1.025 to 1.170 | 1.045 to 1.190 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_125_120 | return from trip − 50 mV | n/a | 0.944 to 1.088 | 0.964 to 1.109 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_125_120 | 12 V/s recovery from 0.4 V | n/a | -21136.476 to 45530.587 | -21136.333 to 45530.730 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_120 | 100 µs paused startup | 0.94453 to 0.94727 | 1.068 to 2.296 | 1.087 to 2.315 | 0.960 to 0.972 | yes | yes |
| full_res_wcs_125_120 | 10 µs paused startup | 0.94453 to 0.94727 | 1.737 to 1.859 | 1.761 to 1.884 | 1.159 to 1.171 | yes | yes |
| full_res_wcs_125_132 | 12 V/s startup | 0.94453 to 0.94727 | -85.076 to 162.788 | -84.934 to 162.930 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_132 | return from 0.60 V | n/a | 1.015 to 1.160 | 1.037 to 1.182 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_125_132 | return from trip − 50 mV | n/a | 0.938 to 1.083 | 0.960 to 1.105 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_125_132 | 12 V/s recovery from 0.4 V | n/a | -31136.476 to 45530.587 | -31136.333 to 45530.730 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_132 | 100 µs paused startup | 0.94453 to 0.94727 | 1.068 to 2.296 | 1.087 to 2.315 | 0.960 to 0.972 | yes | yes |
| full_res_wcs_125_132 | 10 µs paused startup | 0.94453 to 0.94727 | 1.737 to 1.859 | 1.761 to 1.884 | 1.159 to 1.171 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_res_bcs_m40_120`: 24 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0820445, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `method=gear`
- `full_sf_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.082056, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_sf_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.082056, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_m40_108`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0822345, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_ss_m40_132`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0822346, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; no rung completed it

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-retry-ladder-rerun-and-res-wcs/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-retry-ladder-rerun-and-res-wcs/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
