# Record 2026-12-28-fault-floor: por_reset reset-path characterization

> **PARTIAL RECORD: 7 of 165 units have results.**

The seven units whose trip − 50 mV fault bottom the old floor misrounded (six above the overdrive level, unscored) or rounded the other way (full_ff_125_132, a check), re-run on the corrected floor of run.fault_bottom_lines; the other 92 units' recorded bottoms are reproduced by the new rule and stay in the switched-coupling records.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b`.
<!-- reset-path-verified-units: ["full_bcs_125_108", "full_bcs_m40_108", "full_ff_125_132", "full_fs_m40_108", "full_res_bcs_m40_120", "full_wcs_125_108", "full_wcs_125_120"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full`: klt-sim-9c043bf2c4cf, c7i.4xlarge, pool of 8, 1755 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 7 in this record and 92 in earlier records. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_108 | 9.901 | 0.9903320 to 0.9903427 | 0.537 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_m40_108 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_ff_125_132 | 9.901 | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | unscored |
| full_fs_m40_108 | 9.901 | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | within |
| full_wcs_125_108 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_125_120 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 7 units with an earlier result keep every verdict before the return; 7 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_bcs_125_108 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_108 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_108 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_108 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_bcs_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_ff_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_132 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_132 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_132 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_132 | 4c, step to 0.4 V | unscored | outside |
| full_ff_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_ff_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_125_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_wcs_125_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_120 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_120 | 4d, 10 µs paused startup | within | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_108 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | 0.916616 V → 0.925780 V | maximum pin in the first 80 ms 0.957688 V → 0.051591 V (-906097.9 µV) | 12 V/s startup leaving valid low 76438.064 µs → 82527.980 µs (+6089916.0 ns) | 65 of 91 | now falling decision, offset from 0.9 V |
| full_bcs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881833 V → 0.901078 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.979 µs → 82510.571 µs (+757591.3 ns) | 39 of 91 | now falling decision, offset from 0.9 V |
| full_ff_125_132 | no | 0.90898 to 0.91172 V → 0.98828 to 0.99102 V | n/a → 0.927395 V | pin held to the step deadline 0.000092 V → 0.988798 V (+988705.9 µV) | 12 V/s startup leaving valid low 75856.787 µs → 82529.256 µs (+6672469.8 ns) | 62 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision, offset from 0.9 V; now pin at the step deadline |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.873468 V → 0.902177 V | pin held to the step deadline 0.000062 V → 0.991015 V (+990952.3 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82500.950 µs (+720399.6 ns) | 40 of 91 | now falling decision, offset from 0.9 V |
| full_res_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894778 V → 0.900926 V | 1 µs dip margin -0.599938 V → 0.290445 V (+890382.7 µV) | 12 V/s startup leaving valid low 82054.350 µs → 82507.204 µs (+452854.1 ns) | 40 of 91 | now falling decision, offset from 0.9 V |
| full_wcs_125_108 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906641 V | maximum pin in the first 80 ms 0.059097 V → 0.239167 V (+180070.1 µV) | 12 V/s startup leaving valid low 80722.341 µs → 82527.305 µs (+1804964.0 ns) | 49 of 91 | now falling decision, offset from 0.9 V |
| full_wcs_125_120 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906642 V | 0.60 V fault minimum pin 0.561790 V → 0.000174 V (-561616.1 µV) | 12 V/s startup leaving valid low 80722.341 µs → 82527.305 µs (+1804964.0 ns) | 48 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision, offset from 0.9 V |

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, the whole dip window of section 3. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s to the search level, through 16 halvings (10.7 µV, 0.89 µs at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes every deglitch capacitor and the switch that couples one of them to the supply: CF, C2 and PS in this export. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 7 | 0 | 0 | 92 |
| Rising trip, 100 µs paused startup | 7 | 0 | 0 | 92 |
| Rising trip, 10 µs paused startup | 7 | 0 | 0 | 92 |
| Row 3, one release and one assertion on the quasi-static sweep | 7 | 0 | 0 | 92 |
| Paired hysteresis, 50 to 150 mV | 7 | 0 | 0 | 92 |
| 4a, high through the 1 µs dip and 10 µs recovery | 7 | 0 | 0 | 92 |
| 4b, 3 µs fault at 0.60 V | 7 | 0 | 0 | 92 |
| 4b, 3 µs fault at falling trip − 50 mV | 7 | 0 | 0 | 92 |
| 4c, step to 0.4 V | 2 | 5 | 0 | 92 |
| 4c, cold 100 µs ramp | 7 | 0 | 0 | 92 |
| 4c, cold 10 µs ramp | 7 | 0 | 0 | 92 |
| Released high without pull-up | 7 | 0 | 0 | 92 |
| 4d, 12 V/s startup | 0 | 0 | 7 | 92 |
| 4d, return from 0.60 V | 0 | 7 | 0 | 92 |
| 4d, return from trip − 50 mV | 0 | 7 | 0 | 92 |
| 4d, 12 V/s recovery from 0.4 V | 5 | 0 | 2 | 92 |
| 4d, 100 µs paused startup | 0 | 0 | 7 | 92 |
| 4d, 10 µs paused startup | 0 | 7 | 0 | 92 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_ff_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.92740 | 62.25 | n/a | 0.927 | 12.494 | 0.000 / 1.298 | 2 / 2 | yes |
| full_fs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90218 | 87.47 | n/a | 0.902 | 5.576 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90093 | 88.72 | n/a | 0.901 | 6.950 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90108 | 88.57 | n/a | 0.901 | 6.245 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.92578 | 63.87 | n/a | 0.926 | 10.901 | 0.000 / 1.298 | 2 / 2 | yes |
| full_wcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 5.218 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 5.921 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_ff_125_132 | 0.59644 | 0.00550 | 0.287 | yes |
| full_fs_m40_108 | 0.60000 | 0.00260 | 0.291 | yes |
| full_res_bcs_m40_120 | 0.60000 | 0.00264 | 0.290 | yes |
| full_bcs_m40_108 | 0.60000 | 0.00239 | 0.294 | yes |
| full_bcs_125_108 | 0.59631 | 0.00485 | 0.290 | yes |
| full_wcs_125_108 | 0.59972 | 0.00584 | 0.290 | yes |
| full_wcs_125_120 | 0.59972 | 0.00589 | 0.288 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_ff_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00012 | 2.471 | 2.395 | no | yes |
| full_ff_125_132 | trip − 50 mV | 0.87739 | 0.00009 | 2.090 | 1.965 | no | yes |
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00012 | 1.942 | 1.883 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.85218 | 0.00007 | 1.594 | 1.469 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 1.643 | 1.571 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.85093 | 0.00007 | 1.383 | 1.258 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00010 | 1.546 | 1.487 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.85108 | 0.00007 | 1.352 | 1.227 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00011 | 1.869 | 1.816 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.87578 | 0.00009 | 1.579 | 1.454 | no | yes |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.00017 | 2.498 | 2.440 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.85664 | 0.00011 | 2.088 | 1.963 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.00017 | 2.638 | 2.566 | no | yes |
| full_wcs_125_120 | trip − 50 mV | 0.85664 | 0.00011 | 2.221 | 2.096 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_ff_125_132 | 0.00019 | 0.00020 | 0.36172 | 3.116 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_108 | 0.00054 | 0.00054 | 0.39998 | 28.783 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00088 | 0.37412 | 3.089 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00036 | 0.00036 | 0.00036 | 2.231 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00019 | 0.00020 | 0.00021 | 2.406 | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.00048 | 0.00049 | 0.39859 | 3.470 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.00048 | 0.00049 | 0.39883 | 3.616 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_ff_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -65.379 to 182.485 | -65.313 to 182.552 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_132 | return from 0.60 V | n/a | 0.325 to 0.470 | 0.331 to 0.475 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | return from trip − 50 mV | n/a | 0.297 to 0.442 | 0.304 to 0.449 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.073 to 1.301 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_ff_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.474 to 0.597 | 1.048 to 1.060 | yes | no |
| full_fs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.433 to 0.578 | 0.439 to 0.584 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.406 to 0.551 | 0.415 to 0.560 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.015 to 1.243 | 0.024 to 1.252 | 0.991 to 1.003 | yes | n/a |
| full_fs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.463 to 0.586 | 0.471 to 0.594 | 1.048 to 1.060 | yes | no |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -87.431 to 160.433 | -87.426 to 160.439 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.358 to 0.503 | 0.362 to 0.507 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.333 to 0.478 | 0.340 to 0.485 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.017 to 1.211 | -0.009 to 1.219 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.419 to 0.542 | 0.428 to 0.551 | 1.042 to 1.054 | yes | no |
| full_bcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -84.065 to 163.800 | -84.052 to 163.813 | 0.990 to 0.990 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 0.381 to 0.526 | 0.386 to 0.531 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 0.359 to 0.503 | 0.365 to 0.510 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | yes | yes |
| full_bcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.077 to 1.151 | -0.068 to 1.160 | 0.990 to 1.002 | yes | n/a |
| full_bcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.376 to 0.499 | 0.385 to 0.508 | 1.037 to 1.049 | yes | no |
| full_bcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -66.655 to 181.209 | -66.596 to 181.268 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_108 | return from 0.60 V | n/a | 0.352 to 0.497 | 0.359 to 0.503 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 0.325 to 0.470 | 0.335 to 0.479 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 0.537 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.002 to 1.230 | 0.008 to 1.236 | 0.991 to 1.003 | yes | n/a |
| full_bcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.399 to 0.522 | 0.405 to 0.528 | 1.040 to 1.052 | yes | no |
| full_wcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -67.331 to 180.534 | -67.299 to 180.566 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 0.481 to 0.626 | 0.490 to 0.635 | 1.080 to 1.080 | yes | no |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 0.446 to 0.591 | 0.458 to 0.602 | 1.080 to 1.080 | yes | no |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.060 to 1.288 | 0.068 to 1.296 | 0.992 to 1.004 | yes | n/a |
| full_wcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.579 to 0.702 | 0.588 to 0.711 | 1.062 to 1.074 | yes | no |
| full_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -67.331 to 180.534 | -67.299 to 180.566 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 0.429 to 0.574 | 0.437 to 0.581 | 1.200 to 1.200 | yes | no |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 0.397 to 0.542 | 0.407 to 0.552 | 1.200 to 1.200 | yes | no |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.060 to 1.288 | 0.068 to 1.296 | 0.992 to 1.004 | yes | n/a |
| full_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.579 to 0.702 | 0.588 to 0.711 | 1.062 to 1.074 | yes | no |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_fs_m40_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573599, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_res_bcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824995, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-28-fault-floor/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-28-fault-floor/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
