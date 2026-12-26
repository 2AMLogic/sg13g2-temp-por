# Record 2026-12-26-return-hbt-bcs-wcs: por_reset reset-path characterization

> **PARTIAL RECORD: 8 of 165 units have results.**

Eight `full` units of the HBT corners on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53): `hbt_bcs` at 27 °C and 125 °C at 1.08, 1.20 and 1.32 V and at −40 °C and 1.32 V, and `hbt_wcs` at −40 °C and 1.08 V. One fleet job, `klt-sim-ec9a42ace870` on `c7i.4xlarge` (pool of 8), submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id. It is the one of eleven slices that the fleet admitted; the other ten, the remaining 76 `full` units, were refused `batch_no_capacity` after their 600 s capacity waits (diagnostics below) and are still unmeasured on these decks. The netlist has no bipolar device, so these units reproduce TT: at 1.20 V each return equals the TT return at the same temperature, and `full_hbt_bcs_125_120` changes the same verdict that `full_tt_125_120` changed in the [ff, fs and tt record](2026-12-26-fine-return-ff-fs-tt.md); the other seven keep every verdict (see Campaign coverage). Over the return window the largest step is 9.901 ns in every unit and each crossing has its own 10.7 µV bracket; the pin leaves valid low 1.85 to 3.85 µs after the crossing (the span of the per-unit brackets) and reaches half-rail at or above 0.949 V: within both 4d limits in all eight.

- `full/00` submission (7 units: `full_tt_m40_108`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_132`, `full_ss_m40_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-00-stderr.log.gz`.
- `full/01` submission (8 units: `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-01-stderr.log.gz`.
- `full/02` submission (7 units: `full_ff_m40_108`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_132`, `full_sf_m40_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-02-stderr.log.gz`.
- `full/03` submission (8 units: `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-03-stderr.log.gz`.
- `full/04` submission (8 units: `full_fs_m40_108`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-04-stderr.log.gz`.
- `full/05` submission (7 units: `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_27_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-05-stderr.log.gz`.
- `full/06` submission (8 units: `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-06-stderr.log.gz`.
- `full/07` submission (8 units: `full_res_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_132`, `full_wcs_m40_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-07-stderr.log.gz`.
- `full/08` submission (7 units: `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-08-stderr.log.gz`.
- `full/10` submission (8 units: `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-return-hbt-bcs-wcs/full-10-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/09`: klt-sim-ec9a42ace870, c7i.4xlarge, pool of 8, 1644 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 23 of the 99 `full` units: 8 in this record and 15 in earlier records. The other 76 still carry the 198 ns return and no `rel4` verdict. The controls: `nocap` 1 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_hbt_bcs_125_108 | 9.901 | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.274 to 3.184 | 0.949 to 0.949 | within |
| full_hbt_bcs_125_120 | 9.901 | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.185 | 0.949 to 0.949 | within |
| full_hbt_bcs_125_132 | 9.901 | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.184 | 0.949 to 0.949 | within |
| full_hbt_bcs_27_108 | 9.901 | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | within |
| full_hbt_bcs_27_120 | 9.901 | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | within |
| full_hbt_bcs_27_132 | 9.901 | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | within |
| full_hbt_bcs_m40_132 | 9.901 | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | within |
| full_hbt_wcs_m40_108 | 9.901 | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

7 of the 8 units with an earlier result keep every verdict before the return; 1 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_hbt_bcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_hbt_bcs_125_108 | yes | unchanged | 0.891763 V → 0.891660 V | 1 µs dip margin 0.097085 V → 0.097590 V (+505.0 µV) | none | 7 of 91 | none |
| full_hbt_bcs_125_120 | no | unchanged | 0.891731 V → 0.891679 V | 1 µs dip margin 0.284530 V → 0.285504 V (+974.2 µV) | none | 5 of 91 | none |
| full_hbt_bcs_125_132 | yes | unchanged | 0.891763 V → 0.891679 V | maximum pin in the first 80 ms 0.959293 V → 0.959175 V (-118.6 µV) | 12 V/s startup reaching half-rail 79103.088 µs → 79103.085 µs (-3.3 ns) | 6 of 91 | none |
| full_hbt_bcs_27_108 | yes | unchanged | 0.880128 V → 0.880123 V | 1 µs dip margin -0.458040 V → -0.458713 V (-673.0 µV) | none | 7 of 91 | none |
| full_hbt_bcs_27_120 | yes | unchanged | 0.880123 V → 0.880128 V | VDD at pin assertion 0.880097 V → 0.880113 V (+16.2 µV) | none | 3 of 91 | none |
| full_hbt_bcs_27_132 | yes | unchanged | 0.880129 V → 0.880120 V | 1 µs dip minimum comparator output 0.002996 V → 0.002964 V (-32.3 µV) | 12 V/s startup leaving valid low 81566.447 µs → 81566.446 µs (-1.2 ns) | 6 of 91 | none |
| full_hbt_bcs_m40_132 | yes | unchanged | 0.894298 V → 0.894300 V | comparator rising crossing on the sweep 0.984484 V → 0.984494 V (+10.6 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82042.410 µs (+869.6 ns) | 9 of 91 | none |
| full_hbt_wcs_m40_108 | yes | unchanged | 0.894283 V → 0.894246 V | trip − 50 mV fault bottom 0.844283 V → 0.844246 V (-37.0 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82042.843 µs (+428.3 ns) | 9 of 91 | none |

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
| Bisected rising trip, 0.92 to 1.06 V | 8 | 0 | 0 | 91 |
| Rising trip, 100 µs paused startup | 8 | 0 | 0 | 91 |
| Rising trip, 10 µs paused startup | 8 | 0 | 0 | 91 |
| Row 3, one release and one assertion on the quasi-static sweep | 8 | 0 | 0 | 91 |
| Paired hysteresis, 50 to 150 mV | 8 | 0 | 0 | 91 |
| 4a, high through the 1 µs dip and 10 µs recovery | 6 | 2 | 0 | 91 |
| 4b, 3 µs fault at 0.60 V | 8 | 0 | 0 | 91 |
| 4b, 3 µs fault at falling trip − 50 mV | 7 | 0 | 1 | 91 |
| 4c, step to 0.4 V | 0 | 8 | 0 | 91 |
| 4c, cold 100 µs ramp | 8 | 0 | 0 | 91 |
| 4c, cold 10 µs ramp | 8 | 0 | 0 | 91 |
| Released high without pull-up | 8 | 0 | 0 | 91 |
| 4d, 12 V/s startup | 0 | 0 | 8 | 91 |
| 4d, return from 0.60 V | 0 | 0 | 8 | 91 |
| 4d, return from trip − 50 mV | 0 | 0 | 8 | 91 |
| 4d, 12 V/s recovery from 0.4 V | 8 | 0 | 0 | 91 |
| 4d, 100 µs paused startup | 0 | 0 | 8 | 91 |
| 4d, 10 µs paused startup | 8 | 0 | 0 | 91 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_hbt_bcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 7.192 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 5.543 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 7.180 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_108 | 0.94727 to 0.95000 | 0.94863 | 0.89166 | 56.97 | n/a | 0.892 | 6.891 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.89168 | 56.95 | n/a | 0.892 | 7.721 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_132 | 0.94727 to 0.95000 | 0.94863 | 0.89168 | 56.95 | n/a | 0.892 | 8.567 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89425 | 89.93 | n/a | 0.894 | 5.469 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_hbt_bcs_m40_132 | 0.60000 | 0.00188 | 0.289 | yes |
| full_hbt_bcs_27_108 | 0.08129 | 0.00291 | -0.459 | no |
| full_hbt_bcs_27_120 | 0.59997 | 0.00293 | 0.290 | yes |
| full_hbt_bcs_27_132 | 0.59997 | 0.00296 | 0.288 | yes |
| full_hbt_bcs_125_108 | 0.59876 | 0.00452 | 0.098 | yes |
| full_hbt_bcs_125_120 | 0.59876 | 0.00476 | 0.286 | yes |
| full_hbt_bcs_125_132 | 0.59876 | 0.00508 | 0.287 | yes |
| full_hbt_wcs_m40_108 | 0.00016 | 0.00215 | -0.540 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_hbt_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_hbt_bcs_m40_132 | 0.60 V | 0.60000 | 0.00038 | 3.048 | 2.965 | no | yes |
| full_hbt_bcs_m40_132 | trip − 50 mV | 0.84430 | 0.00007 | 2.116 | 1.991 | no | yes |
| full_hbt_bcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.550 | 2.485 | no | yes |
| full_hbt_bcs_27_108 | trip − 50 mV | 0.83012 | 0.00008 | 1.857 | 1.732 | no | yes |
| full_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.725 | 2.648 | no | yes |
| full_hbt_bcs_27_120 | trip − 50 mV | 0.83013 | 0.00008 | 2.034 | 1.909 | no | yes |
| full_hbt_bcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.882 | 2.796 | no | yes |
| full_hbt_bcs_27_132 | trip − 50 mV | 0.83012 | 0.00008 | 2.192 | 2.067 | no | yes |
| full_hbt_bcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.499 | 2.437 | no | yes |
| full_hbt_bcs_125_108 | trip − 50 mV | 0.84166 | 0.00010 | 1.921 | 1.796 | no | yes |
| full_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.678 | 2.603 | no | yes |
| full_hbt_bcs_125_120 | trip − 50 mV | 0.84168 | 0.00010 | 2.097 | n/a | no | n/a |
| full_hbt_bcs_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.838 | 2.755 | no | yes |
| full_hbt_bcs_125_132 | trip − 50 mV | 0.84168 | 0.00010 | 2.252 | 2.127 | no | yes |
| full_hbt_wcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.716 | 2.655 | no | yes |
| full_hbt_wcs_m40_108 | trip − 50 mV | 0.84425 | 0.00007 | 1.784 | 1.659 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_hbt_bcs_m40_132 | 0.00086 | 0.00090 | 0.40029 | 5.737 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.137 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.312 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_132 | 0.00047 | 0.00047 | 0.39986 | 4.470 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_108 | 0.00028 | 0.00028 | 0.39390 | 3.445 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_120 | 0.00028 | 0.00028 | 0.39563 | 3.615 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_132 | 0.00028 | 0.00028 | 0.39621 | 3.771 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_108 | 0.00086 | 0.00090 | 0.40029 | 5.352 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_hbt_bcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -96.512 to 151.353 | -96.497 to 151.368 | 0.984 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_132 | return from 0.60 V | n/a | 0.907 to 1.052 | 0.918 to 1.062 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_m40_132 | return from trip − 50 mV | n/a | 0.866 to 1.011 | 0.877 to 1.022 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_hbt_bcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_hbt_bcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_108 | return from 0.60 V | n/a | 0.965 to 1.110 | 0.979 to 1.124 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_27_108 | return from trip − 50 mV | n/a | 0.926 to 1.071 | 0.940 to 1.085 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | yes | yes |
| full_hbt_bcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_bcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.268 to 1.391 | 1.282 to 1.405 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.931 to 1.076 | 0.944 to 1.089 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_27_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | yes | yes |
| full_hbt_bcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_bcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_hbt_bcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -116.731 to 131.134 | -116.706 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_132 | return from 0.60 V | n/a | 0.913 to 1.058 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_27_132 | return from trip − 50 mV | n/a | 0.872 to 1.016 | 0.884 to 1.029 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 1.850 to 2.760 | 1.874 to 2.784 | 0.979 to 0.979 | yes | yes |
| full_hbt_bcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_bcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_hbt_bcs_125_108 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_108 | return from 0.60 V | n/a | 0.996 to 1.141 | 1.013 to 1.158 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_125_108 | return from trip − 50 mV | n/a | 0.935 to 1.080 | 0.952 to 1.097 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.274 to 3.184 | 0.949 to 0.949 | yes | yes |
| full_hbt_bcs_125_108 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_bcs_125_108 | 10 µs paused startup | 0.94727 to 0.95000 | 1.365 to 1.488 | 1.382 to 1.505 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_125_120 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.974 to 1.118 | 0.992 to 1.136 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_125_120 | return from trip − 50 mV | n/a | 0.913 to 1.057 | 0.931 to 1.075 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.185 | 0.949 to 0.949 | yes | yes |
| full_hbt_bcs_125_120 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_bcs_125_120 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_hbt_bcs_125_132 | 12 V/s startup | 0.94727 to 0.95000 | -73.715 to 174.150 | -73.582 to 174.283 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_132 | return from 0.60 V | n/a | 0.963 to 1.108 | 0.983 to 1.128 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_125_132 | return from trip − 50 mV | n/a | 0.905 to 1.050 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | 2.141 to 3.051 | 2.275 to 3.184 | 0.949 to 0.949 | yes | yes |
| full_hbt_bcs_125_132 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_bcs_125_132 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_hbt_wcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -96.079 to 151.786 | -96.064 to 151.801 | 0.984 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_108 | return from 0.60 V | n/a | 0.971 to 1.116 | 0.985 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_m40_108 | return from trip − 50 mV | n/a | 0.934 to 1.078 | 0.947 to 1.092 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_hbt_wcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.268 to 1.390 | 1.281 to 1.404 | 1.080 to 1.080 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_hbt_bcs_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569296, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_hbt_wcs_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569096, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-return-hbt-bcs-wcs/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-return-hbt-bcs-wcs/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
