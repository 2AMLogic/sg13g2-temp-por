# Record 2026-12-27-return-tt-ss-ff: por_reset reset-path characterization

> **PARTIAL RECORD: 14 of 165 units have results.**

Fourteen `full` units on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53), in two fleet jobs submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id: `full/00` carries `tt` at −40, 27 and 125 °C at 1.08 and 1.32 V and `ss` at −40 °C and 1.08 V (a `c7i.4xlarge`, 1654 s); `full/02` carries `ff` at every temperature at 1.08 and 1.32 V and `sf` at −40 °C and 1.08 V (an `m6i.4xlarge`, 2150 s). With the [HBT](2026-12-26-return-hbt-bcs-wcs.md) and [sf, res_bcs and wcs](2026-12-27-return-sf-res-bcs-wcs.md) records, 59 of the 99 `full` units carry the 10 ns return. The other 40 are not in this record: three slices, 24 units, were refused `batch_no_capacity` (diagnostics below), and two more, `full/10` (the other eight `hbt_wcs` units) and `full/04` (`fs` at every temperature at 1.08 and 1.32 V, `res_bcs` at −40 °C and 1.08 and 1.20 V), were running when it was written. Over the return window the largest step is 9.901 ns in every unit and each crossing has its own 10.7 µV bracket; the per-unit brackets for leaving valid low span 1.27 to 3.85 µs after the crossing. The return is within both 4d limits in 12 units. In `ff` at 125 °C, at 1.08 V as at 1.32 V, it leaves valid low on time and stays released but reaches half-rail with VDD at 0.910 V, below the 0.92 V floor: outside, as `full_ff_125_120` is in the [ff, fs and tt record](2026-12-26-fine-return-ff-fs-tt.md). The 12 `tt` and `ff` returns and the −40 °C `sf` return match their 1.20 V counterparts to 1 µV in the crossing bracket and 1 ns in leaving-low time. The −40 °C `ss` point at 1.20 V still needs a 10 ns run. Measurements before the return differ from the earlier records without changing a verdict: all 14 units keep every verdict (see Campaign coverage).

- `full/01` submission (8 units: `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-tt-ss-ff/full-01-stderr.log.gz`.
- `full/06` submission (8 units: `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-tt-ss-ff/full-06-stderr.log.gz`.
- `full/07` submission (8 units: `full_res_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_132`, `full_wcs_m40_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-tt-ss-ff/full-07-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/00`: klt-sim-af2906c255ec, c7i.4xlarge, pool of 8, 1654 s.
- Job `full/02`: klt-sim-63bc27eac727, m6i.4xlarge, pool of 8, 2150 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 59 of the 99 `full` units: 14 in this record and 45 in earlier records. The other 40 still need the 10 ns return. Their archived row 4d results are 4 outside, 36 unscored. The units already outside row 4d are `full_fs_125_108`, `full_fs_125_132`, `full_bcs_125_108`, `full_bcs_125_132`. The controls: `nocap` 1 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_ff_125_108 | 9.901 | 0.9102554 to 0.9102661 | 1.270 to 2.180 | 1.717 to 2.627 | 0.910 to 0.910 | outside |
| full_ff_125_132 | 9.901 | 0.9102554 to 0.9102661 | 1.270 to 2.180 | 1.717 to 2.627 | 0.910 to 0.910 | outside |
| full_ff_27_108 | 9.901 | 0.9661285 to 0.9661392 | 2.001 to 2.911 | 2.066 to 2.975 | 0.966 to 0.966 | within |
| full_ff_27_132 | 9.901 | 0.9661285 to 0.9661392 | 2.001 to 2.911 | 2.066 to 2.975 | 0.966 to 0.966 | within |
| full_ff_m40_108 | 9.901 | 0.9807190 to 0.9807297 | 1.368 to 2.278 | 1.386 to 2.296 | 0.981 to 0.981 | within |
| full_ff_m40_132 | 9.901 | 0.9807190 to 0.9807297 | 1.368 to 2.278 | 1.386 to 2.296 | 0.981 to 0.981 | within |
| full_sf_m40_108 | 9.901 | 0.9847672 to 0.9847778 | 2.607 to 3.517 | 2.623 to 3.533 | 0.985 to 0.985 | within |
| full_ss_m40_108 | 9.901 | 0.9868713 to 0.9868820 | 2.590 to 3.500 | 2.608 to 3.518 | 0.987 to 0.987 | within |
| full_tt_125_108 | 9.901 | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.274 to 3.184 | 0.949 to 0.949 | within |
| full_tt_125_132 | 9.901 | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.184 | 0.949 to 0.949 | within |
| full_tt_27_108 | 9.901 | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | within |
| full_tt_27_132 | 9.901 | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | within |
| full_tt_m40_108 | 9.901 | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | within |
| full_tt_m40_132 | 9.901 | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

14 of the 14 units with an earlier result keep every verdict before the return; 0 change at least one.

**Units that change a verdict**

None.

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_ff_125_108 | yes | unchanged | n/a | 1 µs dip margin -0.002883 V → -0.003730 V (-847.4 µV) | none | 3 of 80 | none |
| full_ff_125_132 | yes | unchanged | n/a | 1 µs dip margin 0.054374 V → 0.053832 V (-542.1 µV) | 12 V/s startup leaving valid low 75856.787 µs → 75856.790 µs (+3.1 ns) | 4 of 80 | none |
| full_ff_27_108 | yes | unchanged | 0.862363 V → 0.862372 V | 1 µs dip minimum filter node 0.489122 V → 0.489069 V (-52.6 µV) | none | 5 of 91 | none |
| full_ff_27_132 | yes | unchanged | 0.862363 V → 0.862372 V | VDD at pin assertion 0.862337 V → 0.862358 V (+20.9 µV) | 12 V/s startup reaching half-rail 80513.680 µs → 80513.728 µs (+47.7 ns) | 6 of 91 | none |
| full_ff_m40_108 | yes | unchanged | 0.880397 V → 0.880451 V | 1 µs dip margin -0.533914 V → -0.533788 V (+125.7 µV) | none | 7 of 91 | none |
| full_ff_m40_132 | yes | unchanged | 0.880407 V → 0.880494 V | trip − 50 mV fault bottom 0.830407 V → 0.830494 V (+87.0 µV) | none | 5 of 91 | none |
| full_sf_m40_108 | yes | unchanged | 0.897401 V → 0.897318 V | 1 µs dip minimum filter node 0.476783 V → 0.476601 V (-182.1 µV) | 12 V/s startup leaving valid low 82067.111 µs → 82058.782 µs (-8329.8 ns) | 11 of 91 | none |
| full_ss_m40_108 | yes | unchanged | 0.899257 V → 0.899323 V | 0.60 V fault minimum pin 0.030218 V → 0.029661 V (-556.4 µV) | none | 9 of 91 | none |
| full_tt_125_108 | yes | unchanged | 0.891763 V → 0.891660 V | 1 µs dip margin 0.097085 V → 0.097590 V (+505.0 µV) | none | 7 of 91 | none |
| full_tt_125_132 | yes | unchanged | 0.891763 V → 0.891679 V | maximum pin in the first 80 ms 0.959293 V → 0.959175 V (-118.6 µV) | 12 V/s startup reaching half-rail 79103.088 µs → 79103.085 µs (-3.3 ns) | 6 of 91 | none |
| full_tt_27_108 | yes | unchanged | 0.880128 V → 0.880123 V | 1 µs dip margin -0.458040 V → -0.458713 V (-673.0 µV) | none | 7 of 91 | none |
| full_tt_27_132 | yes | unchanged | 0.880129 V → 0.880120 V | 1 µs dip minimum comparator output 0.002996 V → 0.002964 V (-32.3 µV) | 12 V/s startup leaving valid low 81566.447 µs → 81566.446 µs (-1.2 ns) | 6 of 91 | none |
| full_tt_m40_108 | yes | unchanged | 0.894283 V → 0.894246 V | trip − 50 mV fault bottom 0.844283 V → 0.844246 V (-37.0 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82042.843 µs (+428.3 ns) | 9 of 91 | none |
| full_tt_m40_132 | yes | unchanged | 0.894298 V → 0.894300 V | comparator rising crossing on the sweep 0.984484 V → 0.984494 V (+10.6 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82042.410 µs (+869.6 ns) | 9 of 91 | none |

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
| Bisected rising trip, 0.92 to 1.06 V | 12 | 2 | 0 | 85 |
| Rising trip, 100 µs paused startup | 12 | 2 | 0 | 85 |
| Rising trip, 10 µs paused startup | 12 | 2 | 0 | 85 |
| Row 3, one release and one assertion on the quasi-static sweep | 12 | 2 | 0 | 85 |
| Paired hysteresis, 50 to 150 mV | 12 | 0 | 2 | 85 |
| 4a, high through the 1 µs dip and 10 µs recovery | 8 | 6 | 0 | 85 |
| 4b, 3 µs fault at 0.60 V | 11 | 1 | 2 | 85 |
| 4b, 3 µs fault at falling trip − 50 mV | 12 | 0 | 2 | 85 |
| 4c, step to 0.4 V | 0 | 12 | 2 | 85 |
| 4c, cold 100 µs ramp | 14 | 0 | 0 | 85 |
| 4c, cold 10 µs ramp | 13 | 1 | 0 | 85 |
| Released high without pull-up | 14 | 0 | 0 | 85 |
| 4d, 12 V/s startup | 0 | 2 | 12 | 85 |
| 4d, return from 0.60 V | 2 | 0 | 12 | 85 |
| 4d, return from trip − 50 mV | 1 | 2 | 11 | 85 |
| 4d, 12 V/s recovery from 0.4 V | 12 | 2 | 0 | 85 |
| 4d, 100 µs paused startup | 0 | 0 | 14 | 85 |
| 4d, 10 µs paused startup | 14 | 0 | 0 | 85 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89425 | 89.93 | n/a | 0.894 | 5.469 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 7.192 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 5.543 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 7.180 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_108 | 0.94727 to 0.95000 | 0.94863 | 0.89166 | 56.97 | n/a | 0.892 | 6.891 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_132 | 0.94727 to 0.95000 | 0.94863 | 0.89168 | 56.95 | n/a | 0.892 | 8.567 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ss_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89932 | 87.59 | n/a | 0.899 | 5.247 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_108 | 0.98008 to 0.98281 | 0.98145 | 0.88045 | 100.99 | n/a | 0.880 | 5.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_132 | 0.98008 to 0.98281 | 0.98145 | 0.88049 | 100.95 | n/a | 0.880 | 7.404 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_108 | 0.96367 to 0.96641 | 0.96504 | 0.86237 | 102.67 | n/a | 0.862 | 5.868 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_132 | 0.96367 to 0.96641 | 0.96504 | 0.86237 | 102.67 | n/a | 0.862 | 7.525 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_108 | 0.90898 to 0.91172 | 0.91035 | n/a | n/a | n/a | 0.910 | 10.283 | 0.000 / 1.298 | 6 / 2 | no |
| full_ff_125_132 | 0.90898 to 0.91172 | 0.91035 | n/a | n/a | n/a | 0.910 | 12.373 | 0.000 / 1.298 | 6 / 2 | no |
| full_sf_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89732 | 86.86 | n/a | 0.897 | 5.361 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_108 | 0.00016 | 0.00215 | -0.540 | no |
| full_tt_m40_132 | 0.60000 | 0.00188 | 0.289 | yes |
| full_tt_27_108 | 0.08129 | 0.00291 | -0.459 | no |
| full_tt_27_132 | 0.59997 | 0.00296 | 0.288 | yes |
| full_tt_125_108 | 0.59876 | 0.00452 | 0.098 | yes |
| full_tt_125_132 | 0.59876 | 0.00508 | 0.287 | yes |
| full_ss_m40_108 | 0.00012 | 0.00230 | -0.540 | no |
| full_ff_m40_108 | 0.00621 | 0.00207 | -0.534 | no |
| full_ff_m40_132 | 0.60000 | 0.00199 | 0.291 | yes |
| full_ff_27_108 | 0.59989 | 0.00284 | 0.294 | yes |
| full_ff_27_132 | 0.59989 | 0.00319 | 0.290 | yes |
| full_ff_125_108 | 0.53627 | 0.00450 | -0.004 | no |
| full_ff_125_132 | 0.59645 | 0.00511 | 0.054 | yes |
| full_sf_m40_108 | 0.00007 | 0.00221 | -0.540 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_tt_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_125_108 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| full_ff_125_132 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| full_sf_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.716 | 2.655 | no | yes |
| full_tt_m40_108 | trip − 50 mV | 0.84425 | 0.00007 | 1.784 | 1.659 | no | yes |
| full_tt_m40_132 | 0.60 V | 0.60000 | 0.00038 | 3.048 | 2.965 | no | yes |
| full_tt_m40_132 | trip − 50 mV | 0.84430 | 0.00007 | 2.116 | 1.991 | no | yes |
| full_tt_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.550 | 2.485 | no | yes |
| full_tt_27_108 | trip − 50 mV | 0.83012 | 0.00008 | 1.857 | 1.732 | no | yes |
| full_tt_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.882 | 2.796 | no | yes |
| full_tt_27_132 | trip − 50 mV | 0.83012 | 0.00008 | 2.192 | 2.067 | no | yes |
| full_tt_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.499 | 2.437 | no | yes |
| full_tt_125_108 | trip − 50 mV | 0.84166 | 0.00010 | 1.921 | 1.796 | no | yes |
| full_tt_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.838 | 2.755 | no | yes |
| full_tt_125_132 | trip − 50 mV | 0.84168 | 0.00010 | 2.252 | 2.127 | no | yes |
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.02966 | 3.089 | 3.029 | no | no |
| full_ss_m40_108 | trip − 50 mV | 0.84932 | 0.00008 | 1.814 | 1.689 | no | yes |
| full_ff_m40_108 | 0.60 V | 0.60000 | 0.00010 | 2.487 | 2.422 | no | yes |
| full_ff_m40_108 | trip − 50 mV | 0.83045 | 0.00007 | 1.813 | 1.688 | no | yes |
| full_ff_m40_132 | 0.60 V | 0.60000 | 0.00010 | 2.812 | 2.727 | no | yes |
| full_ff_m40_132 | trip − 50 mV | 0.83049 | 0.00007 | 2.145 | 2.020 | no | yes |
| full_ff_27_108 | 0.60 V | 0.60000 | 0.00010 | 2.468 | 2.398 | no | yes |
| full_ff_27_108 | trip − 50 mV | 0.81237 | 0.00008 | 1.940 | 1.815 | no | yes |
| full_ff_27_132 | 0.60 V | 0.60000 | 0.00010 | 2.798 | 2.710 | no | yes |
| full_ff_27_132 | trip − 50 mV | 0.81237 | 0.00008 | 2.268 | 2.143 | no | yes |
| full_ff_125_108 | 0.60 V | 0.60000 | 0.00012 | 2.463 | n/a | no | n/a |
| full_ff_125_108 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00012 | 2.798 | n/a | no | n/a |
| full_ff_125_132 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_sf_m40_108 | 0.60 V | 0.60000 | 0.00016 | 2.561 | 2.501 | no | yes |
| full_sf_m40_108 | trip − 50 mV | 0.84732 | 0.00008 | 1.672 | 1.547 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_108 | 0.00086 | 0.00090 | 0.40029 | 5.352 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_132 | 0.00086 | 0.00090 | 0.40029 | 5.737 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.137 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_tt_27_132 | 0.00047 | 0.00047 | 0.39986 | 4.470 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_tt_125_108 | 0.00028 | 0.00028 | 0.39390 | 3.445 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_tt_125_132 | 0.00028 | 0.00028 | 0.39621 | 3.771 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_108 | 0.00334 | 0.27760 | 0.40051 | 9.235 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_108 | 0.00036 | 0.00036 | 0.40004 | 4.168 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_132 | 0.00036 | 0.00036 | 0.40004 | 4.485 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_108 | 0.00025 | 0.00025 | 0.39943 | 3.564 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_ff_27_132 | 0.00025 | 0.00025 | 0.39961 | 3.880 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_ff_125_108 | 0.00019 | 0.00019 | n/a | n/a | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_ff_125_132 | 0.00019 | 0.00019 | n/a | n/a | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_108 | 0.00155 | 0.00160 | 0.40053 | 5.323 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -96.079 to 151.786 | -96.064 to 151.801 | 0.984 to 0.985 | yes | n/a |
| full_tt_m40_108 | return from 0.60 V | n/a | 0.971 to 1.116 | 0.985 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_tt_m40_108 | return from trip − 50 mV | n/a | 0.934 to 1.078 | 0.947 to 1.092 | 1.080 to 1.080 | yes | n/a |
| full_tt_m40_108 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_tt_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.268 to 1.390 | 1.281 to 1.404 | 1.080 to 1.080 | yes | yes |
| full_tt_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -96.512 to 151.353 | -96.497 to 151.368 | 0.984 to 0.985 | yes | n/a |
| full_tt_m40_132 | return from 0.60 V | n/a | 0.907 to 1.052 | 0.918 to 1.062 | 1.320 to 1.320 | yes | n/a |
| full_tt_m40_132 | return from trip − 50 mV | n/a | 0.866 to 1.011 | 0.877 to 1.022 | 1.320 to 1.320 | yes | n/a |
| full_tt_m40_132 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_tt_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_tt_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_108 | return from 0.60 V | n/a | 0.965 to 1.110 | 0.979 to 1.124 | 1.080 to 1.080 | yes | n/a |
| full_tt_27_108 | return from trip − 50 mV | n/a | 0.926 to 1.071 | 0.940 to 1.085 | 1.080 to 1.080 | yes | n/a |
| full_tt_27_108 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | yes | yes |
| full_tt_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_tt_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.268 to 1.391 | 1.282 to 1.405 | 1.080 to 1.080 | yes | yes |
| full_tt_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -116.731 to 131.134 | -116.706 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_132 | return from 0.60 V | n/a | 0.913 to 1.058 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_tt_27_132 | return from trip − 50 mV | n/a | 0.872 to 1.016 | 0.884 to 1.029 | 1.320 to 1.320 | yes | n/a |
| full_tt_27_132 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | yes | yes |
| full_tt_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_tt_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_tt_125_108 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_108 | return from 0.60 V | n/a | 0.996 to 1.141 | 1.013 to 1.158 | 1.080 to 1.080 | yes | n/a |
| full_tt_125_108 | return from trip − 50 mV | n/a | 0.935 to 1.080 | 0.952 to 1.097 | 1.080 to 1.080 | yes | n/a |
| full_tt_125_108 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.274 to 3.184 | 0.949 to 0.949 | yes | yes |
| full_tt_125_108 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_tt_125_108 | 10 µs paused startup | 0.94727 to 0.95000 | 1.365 to 1.488 | 1.382 to 1.505 | 1.080 to 1.080 | yes | yes |
| full_tt_125_132 | 12 V/s startup | 0.94727 to 0.95000 | -73.715 to 174.150 | -73.582 to 174.283 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_132 | return from 0.60 V | n/a | 0.963 to 1.108 | 0.983 to 1.128 | 1.320 to 1.320 | yes | n/a |
| full_tt_125_132 | return from trip − 50 mV | n/a | 0.905 to 1.050 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_tt_125_132 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.184 | 0.949 to 0.949 | yes | yes |
| full_tt_125_132 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_tt_125_132 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_ss_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -126.660 to 121.204 | -126.399 to 121.465 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 1.009 to 1.154 | 1.025 to 1.170 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 0.973 to 1.118 | 0.989 to 1.134 | 1.080 to 1.080 | yes | n/a |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | 0.9868713 to 0.9868820 | 2.590 to 3.500 | 2.608 to 3.518 | 0.987 to 0.987 | yes | yes |
| full_ss_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 1.309 to 1.431 | 1.324 to 1.447 | 1.080 to 1.080 | yes | yes |
| full_ff_m40_108 | 12 V/s startup | 0.98008 to 0.98281 | -182.191 to 65.673 | -182.170 to 65.695 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_108 | return from 0.60 V | n/a | 0.940 to 1.085 | 0.952 to 1.096 | 1.080 to 1.080 | yes | n/a |
| full_ff_m40_108 | return from trip − 50 mV | n/a | 0.903 to 1.047 | 0.914 to 1.059 | 1.080 to 1.080 | yes | n/a |
| full_ff_m40_108 | 12 V/s recovery from 0.4 V | 0.9807190 to 0.9807297 | 1.368 to 2.278 | 1.386 to 2.296 | 0.981 to 0.981 | yes | yes |
| full_ff_m40_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.445 to 1.673 | 0.457 to 1.685 | 0.988 to 1.000 | yes | n/a |
| full_ff_m40_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.223 to 1.346 | 1.235 to 1.357 | 1.080 to 1.080 | yes | yes |
| full_ff_m40_132 | 12 V/s startup | 0.98008 to 0.98281 | -182.187 to 65.677 | -182.170 to 65.695 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_132 | return from 0.60 V | n/a | 0.883 to 1.028 | 0.894 to 1.039 | 1.320 to 1.320 | yes | n/a |
| full_ff_m40_132 | return from trip − 50 mV | n/a | 0.843 to 0.987 | 0.853 to 0.998 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | 12 V/s recovery from 0.4 V | 0.9807190 to 0.9807297 | 1.368 to 2.278 | 1.386 to 2.296 | 0.981 to 0.981 | yes | yes |
| full_ff_m40_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.445 to 1.673 | 0.457 to 1.685 | 0.988 to 1.000 | yes | n/a |
| full_ff_m40_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.288 to 1.411 | 1.300 to 1.423 | 1.139 to 1.151 | yes | yes |
| full_ff_27_108 | 12 V/s startup | 0.96367 to 0.96641 | -30.238 to 217.627 | -30.173 to 217.691 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_108 | return from 0.60 V | n/a | 0.939 to 1.083 | 0.951 to 1.096 | 1.080 to 1.080 | yes | n/a |
| full_ff_27_108 | return from trip − 50 mV | n/a | 0.894 to 1.039 | 0.907 to 1.052 | 1.080 to 1.080 | yes | n/a |
| full_ff_27_108 | 12 V/s recovery from 0.4 V | 0.9661285 to 0.9661392 | 2.001 to 2.911 | 2.066 to 2.975 | 0.966 to 0.966 | yes | yes |
| full_ff_27_108 | 100 µs paused startup | 0.96367 to 0.96641 | 0.771 to 1.999 | 0.785 to 2.012 | 0.976 to 0.988 | yes | n/a |
| full_ff_27_108 | 10 µs paused startup | 0.96367 to 0.96641 | 1.262 to 1.385 | 1.275 to 1.398 | 1.080 to 1.080 | yes | yes |
| full_ff_27_132 | 12 V/s startup | 0.96367 to 0.96641 | -30.228 to 217.637 | -30.126 to 217.738 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_132 | return from 0.60 V | n/a | 0.894 to 1.039 | 0.908 to 1.052 | 1.320 to 1.320 | yes | n/a |
| full_ff_27_132 | return from trip − 50 mV | n/a | 0.849 to 0.994 | 0.862 to 1.007 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | 12 V/s recovery from 0.4 V | 0.9661285 to 0.9661392 | 2.001 to 2.911 | 2.066 to 2.975 | 0.966 to 0.966 | yes | yes |
| full_ff_27_132 | 100 µs paused startup | 0.96367 to 0.96641 | 0.771 to 1.999 | 0.785 to 2.012 | 0.976 to 0.988 | yes | n/a |
| full_ff_27_132 | 10 µs paused startup | 0.96367 to 0.96641 | 1.321 to 1.443 | 1.335 to 1.458 | 1.127 to 1.139 | yes | yes |
| full_ff_125_108 | 12 V/s startup | 0.90898 to 0.91172 | -129.774 to 118.091 | -129.324 to 118.540 | 0.910 to 0.910 | yes | no |
| full_ff_125_108 | return from 0.60 V | n/a | 0.988 to 1.133 | 1.011 to 1.155 | 1.080 to 1.080 | yes | n/a |
| full_ff_125_108 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_108 | 12 V/s recovery from 0.4 V | 0.9102554 to 0.9102661 | 1.270 to 2.180 | 1.717 to 2.627 | 0.910 to 0.910 | yes | no |
| full_ff_125_108 | 100 µs paused startup | 0.90898 to 0.91172 | 0.835 to 2.063 | 0.855 to 2.083 | 0.922 to 0.934 | yes | n/a |
| full_ff_125_108 | 10 µs paused startup | 0.90898 to 0.91172 | 1.429 to 1.552 | 1.452 to 1.575 | 1.080 to 1.080 | yes | yes |
| full_ff_125_132 | 12 V/s startup | 0.90898 to 0.91172 | -129.773 to 118.092 | -129.324 to 118.541 | 0.910 to 0.910 | yes | no |
| full_ff_125_132 | return from 0.60 V | n/a | 0.969 to 1.114 | 0.999 to 1.144 | 1.320 to 1.320 | yes | n/a |
| full_ff_125_132 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | 0.9102554 to 0.9102661 | 1.270 to 2.180 | 1.717 to 2.627 | 0.910 to 0.910 | yes | no |
| full_ff_125_132 | 100 µs paused startup | 0.90898 to 0.91172 | 0.835 to 2.063 | 0.855 to 2.083 | 0.922 to 0.934 | yes | n/a |
| full_ff_125_132 | 10 µs paused startup | 0.90898 to 0.91172 | 1.442 to 1.565 | 1.469 to 1.592 | 1.088 to 1.100 | yes | yes |
| full_sf_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -80.125 to 167.740 | -79.862 to 168.003 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_108 | return from 0.60 V | n/a | 1.064 to 1.209 | 1.078 to 1.223 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_108 | return from trip − 50 mV | n/a | 1.027 to 1.172 | 1.041 to 1.186 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_108 | 12 V/s recovery from 0.4 V | 0.9847672 to 0.9847778 | 2.607 to 3.517 | 2.623 to 3.533 | 0.985 to 0.985 | yes | yes |
| full_sf_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.666 to 1.894 | 0.681 to 1.909 | 0.994 to 1.006 | yes | n/a |
| full_sf_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.369 to 1.492 | 1.383 to 1.506 | 1.080 to 1.080 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_sf_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.082056, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_m40_108`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0822345, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_tt_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569096, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_tt_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569296, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-27-return-tt-ss-ff/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-27-return-tt-ss-ff/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
