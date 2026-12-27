# Record 2026-12-27-return-fs-res-bcs: por_reset reset-path characterization

> **PARTIAL RECORD: 8 of 165 units have results.**

Eight `full` units on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53), in one fleet job, `klt-sim-1623aab35233` on `m6i.4xlarge` (pool of 8, 2105 s), submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id: `fs` at every temperature at 1.08 and 1.32 V and `res_bcs` at −40 °C and 1.08 and 1.20 V. With the [HBT `bcs`](2026-12-26-return-hbt-bcs-wcs.md), [sf, res_bcs and wcs](2026-12-27-return-sf-res-bcs-wcs.md), [tt, ff and sf](2026-12-27-return-tt-ss-ff.md) and [`hbt_wcs`](2026-12-27-return-hbt-wcs.md) records, 75 of the 99 `full` units carry the 10 ns return. The other 24, three slices the fleet refused through ten waves of 600 s capacity waits (`batch_no_capacity`, diagnostics below), are still unmeasured on these decks: `ss` (8 units) at 27 and 125 °C at every supply and at −40 °C and 1.20 and 1.32 V; `res_wcs` (9 units) at every temperature and supply; `bcs` (6 units) at −40, 27 and 125 °C at 1.08 and 1.32 V; and `wcs` (1 unit) at −40 °C and 1.08 V. Over the return window the largest step is 9.901 ns in every unit and each crossing has its own 10.7 µV bracket; the per-unit brackets for leaving valid low span 1.66 to 3.24 µs after the crossing. The return is within both 4d limits in six units. In `fs` at 125 °C, at 1.08 V as at 1.32 V, it leaves valid low on time and stays released but reaches half-rail with VDD at 0.874 V, below the 0.92 V floor: outside, as `full_fs_125_120` is in the [ff, fs and tt record](2026-12-26-fine-return-ff-fs-tt.md); each `fs` return here equals the same temperature's return at 1.20 V. Measurements before the return do not all equal the earlier records: `full_res_bcs_m40_120` changes one verdict (the 3 µs fault at trip − 50 mV goes from unscored to within: its falling decision moved 18 µV and the recorded fault bottom now sits 1 µV below the overdrive threshold the grader recomputes from it, so the fault is scored), and the other seven keep every verdict (see Campaign coverage).

- `full/01` submission (8 units: `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-fs-res-bcs/full-01-stderr.log.gz`.
- `full/06` submission (8 units: `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-fs-res-bcs/full-06-stderr.log.gz`.
- `full/07` submission (8 units: `full_res_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_132`, `full_wcs_m40_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-fs-res-bcs/full-07-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/04`: klt-sim-1623aab35233, m6i.4xlarge, pool of 8, 2105 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 75 of the 99 `full` units: 8 in this record and 67 in earlier records. The other 24 still need the 10 ns return. Their archived row 4d results are 2 outside, 22 unscored. The units already outside row 4d are `full_bcs_125_108`, `full_bcs_125_132`. The controls: `nocap` 1 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_fs_125_108 | 9.901 | 0.8735550 to 0.8735657 | 2.066 to 2.976 | 2.458 to 3.367 | 0.874 to 0.874 | outside |
| full_fs_125_132 | 9.901 | 0.8735550 to 0.8735657 | 2.066 to 2.976 | 2.458 to 3.367 | 0.874 to 0.874 | outside |
| full_fs_27_108 | 9.901 | 0.9603180 to 0.9603287 | 2.285 to 3.195 | 2.360 to 3.270 | 0.960 to 0.960 | within |
| full_fs_27_132 | 9.901 | 0.9603180 to 0.9603287 | 2.285 to 3.195 | 2.360 to 3.270 | 0.960 to 0.960 | within |
| full_fs_m40_108 | 9.901 | 0.9813385 to 0.9813492 | 1.657 to 2.567 | 1.672 to 2.582 | 0.981 to 0.981 | within |
| full_fs_m40_132 | 9.901 | 0.9813385 to 0.9813492 | 1.657 to 2.567 | 1.672 to 2.582 | 0.981 to 0.981 | within |
| full_res_bcs_m40_108 | 9.901 | 0.9846283 to 0.9846390 | 2.334 to 3.244 | 2.347 to 3.257 | 0.985 to 0.985 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9846283 to 0.9846390 | 2.333 to 3.243 | 2.347 to 3.257 | 0.985 to 0.985 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

7 of the 8 units with an earlier result keep every verdict before the return; 1 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_res_bcs_m40_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_fs_125_108 | yes | unchanged | 0.866970 V → 0.867007 V | 1 µs dip minimum filter node 0.506846 V → 0.506731 V (-115.3 µV) | none | 7 of 91 | none |
| full_fs_125_132 | yes | unchanged | 0.866987 V → 0.867038 V | maximum pin in the first 80 ms 0.958574 V → 0.958486 V (-87.7 µV) | trip − 50 mV fault assertion time 6117.040 µs → 6117.038 µs (-1.5 ns) | 7 of 91 | none |
| full_fs_27_108 | yes | unchanged | 0.831309 V → 0.831412 V | VDD at pin assertion 0.831293 V → 0.831395 V (+102.2 µV) | trip − 50 mV fault assertion time 6096.636 µs → 6096.635 µs (-1.4 ns) | 6 of 91 | none |
| full_fs_27_132 | yes | unchanged | 0.831403 V → 0.831314 V | trip − 50 mV fault bottom 0.781403 V → 0.781314 V (-89.0 µV) | 12 V/s startup leaving valid low 80029.096 µs → 80029.685 µs (+589.3 ns) | 9 of 91 | none |
| full_fs_m40_108 | yes | unchanged | 0.873468 V → 0.873537 V | VDD at pin assertion 0.873452 V → 0.873521 V (+68.8 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 81780.739 µs (+189.3 ns) | 7 of 91 | none |
| full_fs_m40_132 | yes | unchanged | 0.873537 V → 0.873521 V | 0.60 V return pin at the start 0.541867 V → 0.541737 V (-130.0 µV) | 12 V/s startup leaving valid low 81780.719 µs → 81780.726 µs (+7.1 ns) | 10 of 92 | none |
| full_res_bcs_m40_108 | yes | unchanged | 0.894733 V → 0.894730 V | 1 µs dip minimum filter node 0.406936 V → 0.406988 V (+51.5 µV) | 12 V/s startup reaching half-rail 82055.217 µs → 82055.218 µs (+1.4 ns) | 6 of 87 | none |
| full_res_bcs_m40_120 | no | unchanged | 0.894778 V → 0.894760 V | trip − 50 mV fault bottom 0.844778 V → 0.844759 V (-19.0 µV) | 12 V/s startup leaving valid low 82054.350 µs → 82055.203 µs (+853.3 ns) | 9 of 91 | none |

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
| Row 3, one release and one assertion on the quasi-static sweep | 8 | 0 | 0 | 91 |
| Paired hysteresis, 50 to 150 mV | 6 | 2 | 0 | 91 |
| 4a, high through the 1 µs dip and 10 µs recovery | 6 | 2 | 0 | 91 |
| 4b, 3 µs fault at 0.60 V | 7 | 1 | 0 | 91 |
| 4b, 3 µs fault at falling trip − 50 mV | 8 | 0 | 0 | 91 |
| 4c, step to 0.4 V | 0 | 8 | 0 | 91 |
| 4c, cold 100 µs ramp | 8 | 0 | 0 | 91 |
| 4c, cold 10 µs ramp | 8 | 0 | 0 | 91 |
| Released high without pull-up | 8 | 0 | 0 | 91 |
| 4d, 12 V/s startup | 0 | 2 | 6 | 91 |
| 4d, return from 0.60 V | 0 | 2 | 6 | 91 |
| 4d, return from trip − 50 mV | 0 | 8 | 0 | 91 |
| 4d, 12 V/s recovery from 0.4 V | 6 | 2 | 0 | 91 |
| 4d, 100 µs paused startup | 0 | 2 | 6 | 91 |
| 4d, 10 µs paused startup | 8 | 0 | 0 | 91 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_fs_m40_108 | 0.98008 to 0.98281 | 0.98145 | 0.87354 | 107.91 | n/a | 0.874 | 5.569 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_132 | 0.98008 to 0.98281 | 0.98145 | 0.87352 | 107.92 | n/a | 0.873 | 7.293 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_108 | 0.95820 to 0.96094 | 0.95957 | 0.83141 | 128.16 | n/a | 0.831 | 5.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_132 | 0.95820 to 0.96094 | 0.95957 | 0.83131 | 128.26 | n/a | 0.831 | 7.320 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_108 | 0.87344 to 0.87617 | 0.87480 | 0.86701 | 7.80 | n/a | 0.867 | 8.090 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_125_132 | 0.87344 to 0.87617 | 0.87480 | 0.86704 | 7.77 | n/a | 0.867 | 9.903 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89473 | 89.45 | n/a | 0.895 | 6.006 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89476 | 89.42 | n/a | 0.895 | 6.942 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_fs_m40_108 | 0.60000 | 0.00209 | 0.291 | yes |
| full_fs_m40_132 | 0.60000 | 0.00187 | 0.287 | yes |
| full_fs_27_108 | 0.59993 | 0.00287 | 0.291 | yes |
| full_fs_27_132 | 0.59993 | 0.00308 | 0.287 | yes |
| full_fs_125_108 | 0.59738 | 0.00461 | 0.288 | yes |
| full_fs_125_132 | 0.59738 | 0.00518 | 0.284 | yes |
| full_res_bcs_m40_108 | 0.00006 | 0.00203 | -0.540 | no |
| full_res_bcs_m40_120 | 0.00006 | 0.00173 | -0.600 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_fs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00012 | 2.877 | 2.810 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.82354 | 0.00007 | 1.960 | 1.835 | no | yes |
| full_fs_m40_132 | 0.60 V | 0.60000 | 0.54174 | n/a | n/a | n/a | no |
| full_fs_m40_132 | trip − 50 mV | 0.82352 | 0.00007 | 2.292 | 2.167 | no | yes |
| full_fs_27_108 | 0.60 V | 0.60000 | 0.00011 | 2.712 | 2.634 | no | yes |
| full_fs_27_108 | trip − 50 mV | 0.78141 | 0.00008 | 2.135 | 2.010 | no | yes |
| full_fs_27_132 | 0.60 V | 0.60000 | 0.00030 | 3.040 | 2.947 | no | yes |
| full_fs_27_132 | trip − 50 mV | 0.78131 | 0.00008 | 2.463 | 2.338 | no | yes |
| full_fs_125_108 | 0.60 V | 0.60000 | 0.00013 | 2.682 | 2.613 | no | yes |
| full_fs_125_108 | trip − 50 mV | 0.81701 | 0.00010 | 2.229 | 2.104 | no | yes |
| full_fs_125_132 | 0.60 V | 0.60000 | 0.00020 | 3.018 | 2.931 | no | yes |
| full_fs_125_132 | trip − 50 mV | 0.81704 | 0.00010 | 2.538 | 2.413 | no | yes |
| full_res_bcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.271 | 2.209 | no | yes |
| full_res_bcs_m40_108 | trip − 50 mV | 0.84473 | 0.00007 | 1.491 | 1.366 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.418 | 2.344 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.84476 | 0.00007 | 1.635 | 1.510 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_fs_m40_108 | 0.00053 | 0.00271 | 0.40010 | 5.830 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_132 | 0.00053 | 0.00271 | 0.40009 | 6.174 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_108 | 0.00033 | 0.00034 | 0.39950 | 4.416 | 1.07997 / 0.00000 / 1.07997 | 4.36 / 3.25 / 9.90 |
| full_fs_27_132 | 0.00033 | 0.00034 | 0.39952 | 4.744 | 1.31997 / 0.00000 / 1.31997 | 4.36 / 3.25 / 9.90 |
| full_fs_125_108 | 0.00022 | 0.00023 | 0.38958 | 3.680 | 1.07871 / 0.00000 / 1.07871 | 4.36 / 3.25 / 9.90 |
| full_fs_125_132 | 0.00022 | 0.00023 | 0.39128 | 4.004 | 1.31884 / 0.00000 / 1.31884 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_108 | 0.00086 | 0.00090 | 0.40034 | 4.541 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00090 | 0.40034 | 4.721 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_fs_m40_108 | 12 V/s startup | 0.98008 to 0.98281 | -130.317 to 117.548 | -130.302 to 117.562 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.886 to 1.031 | 0.899 to 1.044 | 1.080 to 1.080 | yes | n/a |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.849 to 0.994 | 0.862 to 1.007 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9813385 to 0.9813492 | 1.657 to 2.567 | 1.672 to 2.582 | 0.981 to 0.981 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.323 to 1.551 | 0.337 to 1.565 | 0.987 to 0.999 | yes | n/a |
| full_fs_m40_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.174 to 1.297 | 1.187 to 1.310 | 1.080 to 1.080 | yes | yes |
| full_fs_m40_132 | 12 V/s startup | 0.98008 to 0.98281 | -130.316 to 117.549 | -130.301 to 117.563 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_132 | return from 0.60 V | n/a | 0.836 to 0.981 | 0.847 to 0.991 | 1.320 to 1.320 | yes | n/a |
| full_fs_m40_132 | return from trip − 50 mV | n/a | 0.796 to 0.941 | 0.807 to 0.952 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | 12 V/s recovery from 0.4 V | 0.9813385 to 0.9813492 | 1.657 to 2.567 | 1.672 to 2.582 | 0.981 to 0.981 | yes | yes |
| full_fs_m40_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.323 to 1.551 | 0.337 to 1.565 | 0.987 to 0.999 | yes | n/a |
| full_fs_m40_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.230 to 1.353 | 1.244 to 1.366 | 1.132 to 1.144 | yes | yes |
| full_fs_27_108 | 12 V/s startup | 0.95820 to 0.96094 | -58.460 to 189.405 | -58.361 to 189.504 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_108 | return from 0.60 V | n/a | 0.876 to 1.021 | 0.889 to 1.034 | 1.080 to 1.080 | yes | n/a |
| full_fs_27_108 | return from trip − 50 mV | n/a | 0.839 to 0.983 | 0.852 to 0.997 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | 12 V/s recovery from 0.4 V | 0.9603180 to 0.9603287 | 2.285 to 3.195 | 2.360 to 3.270 | 0.960 to 0.960 | yes | yes |
| full_fs_27_108 | 100 µs paused startup | 0.95820 to 0.96094 | 0.690 to 1.918 | 0.705 to 1.933 | 0.969 to 0.981 | yes | n/a |
| full_fs_27_108 | 10 µs paused startup | 0.95820 to 0.96094 | 1.207 to 1.330 | 1.221 to 1.343 | 1.080 to 1.080 | yes | yes |
| full_fs_27_132 | 12 V/s startup | 0.95820 to 0.96094 | -58.440 to 189.424 | -58.364 to 189.501 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_132 | return from 0.60 V | n/a | 0.839 to 0.984 | 0.852 to 0.997 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | return from trip − 50 mV | n/a | 0.800 to 0.945 | 0.813 to 0.958 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | 12 V/s recovery from 0.4 V | 0.9603180 to 0.9603287 | 2.285 to 3.195 | 2.360 to 3.270 | 0.960 to 0.960 | yes | yes |
| full_fs_27_132 | 100 µs paused startup | 0.95820 to 0.96094 | 0.690 to 1.918 | 0.705 to 1.933 | 0.969 to 0.981 | yes | n/a |
| full_fs_27_132 | 10 µs paused startup | 0.95820 to 0.96094 | 1.247 to 1.370 | 1.262 to 1.385 | 1.112 to 1.124 | yes | yes |
| full_fs_125_108 | 12 V/s startup | 0.87344 to 0.87617 | -225.112 to 22.753 | -224.716 to 23.149 | 0.873 to 0.874 | yes | no |
| full_fs_125_108 | return from 0.60 V | n/a | 0.895 to 1.040 | 0.914 to 1.059 | 1.080 to 1.080 | yes | n/a |
| full_fs_125_108 | return from trip − 50 mV | n/a | 0.807 to 0.952 | 0.825 to 0.970 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | 12 V/s recovery from 0.4 V | 0.8735550 to 0.8735657 | 2.066 to 2.976 | 2.458 to 3.367 | 0.874 to 0.874 | yes | no |
| full_fs_125_108 | 100 µs paused startup | 0.87344 to 0.87617 | 0.706 to 1.934 | 0.725 to 1.953 | 0.885 to 0.897 | yes | no |
| full_fs_125_108 | 10 µs paused startup | 0.87344 to 0.87617 | 1.350 to 1.473 | 1.371 to 1.494 | 1.041 to 1.053 | yes | yes |
| full_fs_125_132 | 12 V/s startup | 0.87344 to 0.87617 | -225.110 to 22.755 | -224.714 to 23.150 | 0.873 to 0.874 | yes | no |
| full_fs_125_132 | return from 0.60 V | n/a | 0.881 to 1.026 | 0.903 to 1.048 | 1.320 to 1.320 | yes | n/a |
| full_fs_125_132 | return from trip − 50 mV | n/a | 0.805 to 0.950 | 0.827 to 0.972 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | 12 V/s recovery from 0.4 V | 0.8735550 to 0.8735657 | 2.066 to 2.976 | 2.458 to 3.367 | 0.874 to 0.874 | yes | no |
| full_fs_125_132 | 100 µs paused startup | 0.87344 to 0.87617 | 0.706 to 1.934 | 0.725 to 1.953 | 0.885 to 0.897 | yes | no |
| full_fs_125_132 | 10 µs paused startup | 0.87344 to 0.87617 | 1.350 to 1.473 | 1.371 to 1.494 | 1.041 to 1.053 | yes | yes |
| full_res_bcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -83.702 to 164.163 | -83.688 to 164.176 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_108 | return from 0.60 V | n/a | 0.876 to 1.021 | 0.888 to 1.033 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_m40_108 | return from trip − 50 mV | n/a | 0.844 to 0.989 | 0.856 to 1.001 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9846283 to 0.9846390 | 2.334 to 3.244 | 2.347 to 3.257 | 0.985 to 0.985 | yes | yes |
| full_res_bcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.053 to 1.176 | 1.065 to 1.188 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -83.703 to 164.161 | -83.690 to 164.175 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.838 to 0.983 | 0.849 to 0.994 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.804 to 0.949 | 0.815 to 0.959 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9846283 to 0.9846390 | 2.333 to 3.243 | 2.347 to 3.257 | 0.985 to 0.985 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.089 to 1.212 | 1.102 to 1.225 | 1.118 to 1.130 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_fs_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0817742, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_bcs_m40_120`: 25 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0820445, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`, 6 at `method=gear`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-27-return-fs-res-bcs/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-27-return-fs-res-bcs/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
