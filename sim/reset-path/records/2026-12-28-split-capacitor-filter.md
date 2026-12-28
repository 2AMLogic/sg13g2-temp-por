# Record 2026-12-28-split-capacitor-filter: por_reset reset-path characterization

> **PARTIAL RECORD: 16 of 165 units have results.**

This record measures the split-capacitor filter and wide inverter with the first-cut comparator, using the netlist pinned below. Eight `full` units (fleet slice `full/14`) and eight `nocap` controls (`nocap/06`) ran. The other 91 `full` and 25 `nocap` units remain unmeasured after fleet refusals (`batch_no_capacity` and `batch_concurrency_cap`). The `nohys` controls were measured on earlier DUTs only. The refused slices and their units are listed below.

- `full/00` submission (7 units: `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`): batch_no_capacity (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-00-stderr.log.gz`.
- `full/01` submission (8 units: `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`): batch_concurrency_cap (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-01-stderr.log.gz`.
- `full/02` submission (7 units: `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`): batch_concurrency_cap (4 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-02-stderr.log.gz`.
- `full/03` submission (8 units: `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`): batch_concurrency_cap (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-03-stderr.log.gz`.
- `full/04` submission (8 units: `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`): batch_concurrency_cap (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-04-stderr.log.gz`.
- `full/05` submission (7 units: `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`): batch_concurrency_cap (4 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-05-stderr.log.gz`.
- `full/07` submission (7 units: `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`): batch_no_capacity (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-07-stderr.log.gz`.
- `full/09` submission (8 units: `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`): batch_concurrency_cap (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-09-stderr.log.gz`.
- `full/13` submission (8 units: `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-13-stderr.log.gz`.
- `full/15` submission (8 units: `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/full-15-stderr.log.gz`.
- `nocap/00` submission (6 units: `nocap_tt_m40_120`, `nocap_tt_27_120`, `nocap_tt_125_120`, `nocap_ss_m40_120`, `nocap_ss_27_120`, `nocap_ss_125_120`): batch_concurrency_cap (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/nocap-00-stderr.log.gz`.
- `nocap/02` submission (6 units: `nocap_fs_27_120`, `nocap_fs_125_120`, `nocap_res_bcs_m40_120`, `nocap_res_bcs_27_120`, `nocap_res_bcs_125_120`, `nocap_res_wcs_m40_120`): batch_no_capacity (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/nocap-02-stderr.log.gz`.
- `nocap/04` submission (7 units: `nocap_hbt_wcs_125_120`, `nocap_bcs_m40_120`, `nocap_bcs_27_120`, `nocap_bcs_125_120`, `nocap_wcs_m40_120`, `nocap_wcs_27_120`, `nocap_wcs_125_120`): batch_no_capacity (3 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/nocap-04-stderr.log.gz`.
- `nocap/05` submission (8 units: `nocap_bcs_m40_120`, `nocap_bcs_27_120`, `nocap_bcs_125_120`, `nocap_res_wcs_m40_120`, `nocap_res_wcs_27_120`, `nocap_res_wcs_125_120`, `nocap_wcs_m40_120`, `nocap_wcs_27_120`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/nocap-05-stderr.log.gz`.
- `nocap/07` submission (8 units: `nocap_tt_27_120`, `nocap_tt_125_120`, `nocap_sf_m40_120`, `nocap_sf_27_120`, `nocap_sf_125_120`, `nocap_fs_m40_120`, `nocap_fs_27_120`, `nocap_fs_125_120`): batch_concurrency_cap (5 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/nocap-07-stderr.log.gz`.
- `nocap/08` submission (8 units: `nocap_ff_m40_120`, `nocap_ff_27_120`, `nocap_ff_125_120`, `nocap_hbt_bcs_m40_120`, `nocap_hbt_bcs_27_120`, `nocap_hbt_bcs_125_120`, `nocap_hbt_wcs_m40_120`, `nocap_hbt_wcs_27_120`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-split-capacitor-filter/nocap-08-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `e951adb2ba33f022604c9e98d2a6c1a3d669d354b904bf733a2cef34e240d1a1`.
<!-- reset-path-verified-units: ["full_bcs_125_132", "full_res_wcs_125_108", "full_res_wcs_27_108", "full_res_wcs_27_120", "full_res_wcs_27_132", "full_res_wcs_m40_108", "full_res_wcs_m40_120", "full_res_wcs_m40_132", "nocap_res_bcs_125_120", "nocap_res_bcs_27_120", "nocap_res_bcs_m40_120", "nocap_ss_125_120", "nocap_ss_27_120", "nocap_ss_m40_120", "nocap_tt_m40_120", "nocap_wcs_125_120"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch), nocap (batch)
- Job `full/14`: klt-sim-b149aea88ed8, m6i.4xlarge, pool of 8, 2112 s.
- Job `nocap/06`: klt-sim-bc6e4bc0110e, m6i.4xlarge, pool of 8, 1781 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 8 of the 99 `full` units: 8 in this record and 0 in earlier records. The other 91 still need the 10 ns return. 91 have no verified run on this DUT. The controls: `nocap` 8 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_132 | 9.901 | 0.9171875 to 0.9171982 | 1.096 to 2.006 | 1.484 to 2.394 | 0.917 to 0.917 | outside |
| full_res_wcs_125_108 | 9.901 | 0.9463043 to 0.9463150 | 2.077 to 2.987 | 2.198 to 3.107 | 0.946 to 0.946 | within |
| full_res_wcs_27_108 | 9.901 | 0.9782303 to 0.9782410 | 2.023 to 2.933 | 2.047 to 2.957 | 0.978 to 0.978 | within |
| full_res_wcs_27_120 | 9.901 | 0.9782303 to 0.9782410 | 2.023 to 2.933 | 2.047 to 2.957 | 0.978 to 0.978 | within |
| full_res_wcs_27_132 | 9.901 | 0.9782303 to 0.9782410 | 2.023 to 2.933 | 2.047 to 2.957 | 0.978 to 0.978 | within |
| full_res_wcs_m40_108 | 9.901 | 0.9843399 to 0.9843506 | 2.163 to 3.073 | 2.176 to 3.086 | 0.984 to 0.984 | within |
| full_res_wcs_m40_120 | 9.901 | 0.9843399 to 0.9843506 | 2.163 to 3.073 | 2.176 to 3.086 | 0.984 to 0.984 | within |
| full_res_wcs_m40_132 | 9.901 | 0.9843399 to 0.9843506 | 2.163 to 3.073 | 2.176 to 3.086 | 0.984 to 0.984 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 8 units with an earlier result keep every verdict before the return; 8 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_27_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_108 | 4d, 10 µs paused startup | within | unscored |
| full_res_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_120 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_res_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_120 | 4d, 10 µs paused startup | within | unscored |
| full_res_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_132 | 4d, 10 µs paused startup | within | unscored |
| full_res_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_108 | 4c, cold 10 µs ramp | within | outside |
| full_res_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_120 | 4c, cold 10 µs ramp | within | outside |
| full_res_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_m40_132 | 4c, cold 10 µs ramp | within | outside |
| full_res_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_132 | no | unchanged | unchanged | 1 µs dip margin -0.659887 V → 0.286419 V (+946305.8 µV) | 12 V/s startup reaching half-rail 76438.470 µs → 76434.678 µs (-3792.5 ns) | 49 of 91 | none |
| full_res_wcs_125_108 | no | unchanged | 0.891752 V → 0.891732 V | 0.4 V step maximum pin 0.396462 V → 0.099795 V (-296666.5 µV) | 12 V/s startup reaching half-rail 78863.832 µs → 78861.792 µs (-2039.8 ns) | 32 of 91 | none |
| full_res_wcs_27_108 | no | unchanged | unchanged | 1 µs dip minimum filter node 0.542486 V → 0.447679 V (-94806.5 µV) | 0.4 V step assertion time 8102.640 µs → 8101.121 µs (-1519.1 ns) | 25 of 91 | none |
| full_res_wcs_27_120 | no | unchanged | 0.878554 V → 0.878566 V | 0.60 V fault minimum pin 0.580579 V → 0.000128 V (-580451.5 µV) | 0.4 V step assertion time 8112.860 µs → 8111.274 µs (-1585.6 ns) | 26 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_27_132 | no | unchanged | 0.878552 V → 0.878580 V | 0.60 V return pin at the start 0.599958 V → 0.000128 V (-599829.9 µV) | 0.4 V step assertion time 8123.057 µs → 8121.412 µs (-1645.0 ns) | 29 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_m40_108 | no | unchanged | 0.893799 V → 0.893816 V | 0.60 V fault minimum pin 0.516599 V → 0.000135 V (-516464.4 µV) | 0.4 V step assertion time 8104.017 µs → 8102.034 µs (-1982.8 ns) | 29 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_m40_120 | no | unchanged | 0.893816 V → 0.893808 V | 0.60 V return pin at the start 0.600139 V → 0.000135 V (-600004.0 µV) | 0.4 V step assertion time 8114.258 µs → 8112.202 µs (-2055.8 ns) | 28 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_m40_132 | no | unchanged | 0.893828 V → 0.893816 V | 0.60 V return pin at the start 0.600030 V → 0.000135 V (-599895.5 µV) | 0.4 V step assertion time 8124.478 µs → 8122.353 µs (-2125.3 ns) | 29 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, the whole dip window of section 3. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s to the search level, through 16 halvings (10.7 µV, 0.89 µs at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes both deglitch capacitors, CF and CF2. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 7 | 1 | 0 | 91 |
| Rising trip, 100 µs paused startup | 7 | 1 | 0 | 91 |
| Rising trip, 10 µs paused startup | 7 | 1 | 0 | 91 |
| Row 3, one release and one assertion on the quasi-static sweep | 8 | 0 | 0 | 91 |
| Paired hysteresis, 50 to 150 mV | 7 | 1 | 0 | 91 |
| 4a, high through the 1 µs dip and 10 µs recovery | 8 | 0 | 0 | 91 |
| 4b, 3 µs fault at 0.60 V | 8 | 0 | 0 | 91 |
| 4b, 3 µs fault at falling trip − 50 mV | 7 | 0 | 1 | 91 |
| 4c, step to 0.4 V | 2 | 6 | 0 | 91 |
| 4c, cold 100 µs ramp | 8 | 0 | 0 | 91 |
| 4c, cold 10 µs ramp | 5 | 3 | 0 | 91 |
| Released high without pull-up | 8 | 0 | 0 | 91 |
| 4d, 12 V/s startup | 0 | 1 | 7 | 91 |
| 4d, return from 0.60 V | 0 | 8 | 0 | 91 |
| 4d, return from trip − 50 mV | 0 | 8 | 0 | 91 |
| 4d, 12 V/s recovery from 0.4 V | 7 | 1 | 0 | 91 |
| 4d, 100 µs paused startup | 0 | 0 | 8 | 91 |
| 4d, 10 µs paused startup | 4 | 1 | 3 | 91 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_res_wcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89382 | 90.36 | n/a | 0.894 | 5.030 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89381 | 90.37 | n/a | 0.894 | 5.816 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89382 | 90.36 | n/a | 0.894 | 6.617 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 5.104 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.87857 | 100.14 | n/a | 0.879 | 5.850 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.87858 | 100.13 | n/a | 0.879 | 6.612 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_108 | 0.94453 to 0.94727 | 0.94590 | 0.89173 | 54.17 | n/a | 0.892 | 6.467 | 0.000 / 1.299 | 2 / 2 | yes |
| full_bcs_125_132 | 0.91719 to 0.91992 | 0.91855 | 0.91661 | 1.94 | n/a | 0.917 | 13.160 | 0.000 / 1.298 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_res_wcs_m40_108 | 0.60000 | 0.00285 | 0.292 | yes |
| full_res_wcs_m40_120 | 0.60000 | 0.00294 | 0.291 | yes |
| full_res_wcs_m40_132 | 0.60000 | 0.00286 | 0.289 | yes |
| full_res_wcs_27_108 | 0.59997 | 0.00386 | 0.292 | yes |
| full_res_wcs_27_120 | 0.59997 | 0.00400 | 0.290 | yes |
| full_res_wcs_27_132 | 0.59997 | 0.00419 | 0.288 | yes |
| full_res_wcs_125_108 | 0.59876 | 0.00594 | 0.291 | yes |
| full_bcs_125_132 | 0.59630 | 0.00637 | 0.286 | yes |
| nocap_tt_m40_120 | 0.00005 | 0.00000 | -0.600 | no |
| nocap_ss_m40_120 | 0.00005 | 0.00000 | -0.600 | no |
| nocap_ss_27_120 | 0.00006 | 0.00000 | -0.600 | no |
| nocap_ss_125_120 | 0.00009 | 0.00001 | -0.600 | no |
| nocap_res_bcs_m40_120 | 0.00004 | -0.00041 | -0.600 | no |
| nocap_res_bcs_27_120 | 0.00006 | -0.00003 | -0.600 | no |
| nocap_res_bcs_125_120 | 0.00009 | 0.00001 | -0.600 | no |
| nocap_wcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_res_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| nocap_tt_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ss_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ss_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ss_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_res_wcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.276 | 2.214 | no | yes |
| full_res_wcs_m40_108 | trip − 50 mV | 0.84382 | 0.00007 | 1.684 | 1.559 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.408 | 2.334 | no | yes |
| full_res_wcs_m40_120 | trip − 50 mV | 0.84381 | 0.00007 | 1.810 | 1.685 | no | yes |
| full_res_wcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.527 | 2.445 | no | yes |
| full_res_wcs_m40_132 | trip − 50 mV | 0.84382 | 0.00007 | 1.923 | 1.798 | no | yes |
| full_res_wcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.210 | 2.145 | no | yes |
| full_res_wcs_27_108 | trip − 50 mV | 0.82855 | 0.00008 | 1.767 | 1.642 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.341 | 2.263 | no | yes |
| full_res_wcs_27_120 | trip − 50 mV | 0.82857 | 0.00008 | 1.895 | n/a | no | n/a |
| full_res_wcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.460 | 2.375 | no | yes |
| full_res_wcs_27_132 | trip − 50 mV | 0.82858 | 0.00008 | 2.009 | 1.884 | no | yes |
| full_res_wcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.239 | 2.177 | no | yes |
| full_res_wcs_125_108 | trip − 50 mV | 0.84173 | 0.00010 | 1.872 | 1.747 | no | yes |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00011 | 1.738 | 1.659 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.86661 | 0.00009 | 1.473 | 1.348 | no | yes |
| nocap_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.324 | n/a | no | n/a |
| nocap_tt_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 0.60 V | 0.60000 | 0.00019 | 0.359 | n/a | no | n/a |
| nocap_ss_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 0.60 V | 0.60000 | 0.00017 | 0.330 | n/a | no | n/a |
| nocap_ss_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.316 | n/a | no | n/a |
| nocap_ss_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.303 | n/a | no | n/a |
| nocap_res_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.292 | n/a | no | n/a |
| nocap_res_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.309 | n/a | no | n/a |
| nocap_res_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.338 | n/a | no | n/a |
| nocap_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_res_wcs_m40_108 | 0.00086 | 0.28016 | 0.40037 | 4.240 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00086 | 0.28016 | 0.40037 | 4.396 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_132 | 0.00086 | 0.28016 | 0.40037 | 4.538 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_108 | 0.00047 | 0.00049 | 0.39900 | 3.324 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00047 | 0.00049 | 0.39974 | 3.466 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_132 | 0.00047 | 0.00049 | 0.39983 | 3.595 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_108 | 0.00028 | 0.00029 | 0.09980 | 2.972 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00019 | 0.00019 | 0.00019 | 2.180 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_res_wcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -108.882 to 138.982 | -108.870 to 138.995 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_108 | return from 0.60 V | n/a | 0.576 to 0.720 | 0.587 to 0.732 | 1.080 to 1.080 | yes | no |
| full_res_wcs_m40_108 | return from trip − 50 mV | n/a | 0.697 to 0.842 | 0.709 to 0.854 | 1.080 to 1.080 | yes | no |
| full_res_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 2.163 to 3.073 | 2.176 to 3.086 | 0.984 to 0.984 | yes | yes |
| full_res_wcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.418 to 1.646 | 0.431 to 1.659 | 0.991 to 1.003 | yes | n/a |
| full_res_wcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.003 to 1.125 | 1.014 to 1.137 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -107.954 to 139.911 | -107.941 to 139.924 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 0.486 to 0.631 | 0.497 to 0.641 | 1.200 to 1.200 | yes | no |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 0.595 to 0.740 | 0.605 to 0.750 | 1.200 to 1.200 | yes | no |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 2.163 to 3.073 | 2.176 to 3.086 | 0.984 to 0.984 | yes | yes |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.418 to 1.646 | 0.431 to 1.659 | 0.991 to 1.003 | yes | n/a |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.005 to 1.127 | 1.016 to 1.139 | 1.107 to 1.119 | yes | yes |
| full_res_wcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -108.906 to 138.959 | -108.893 to 138.972 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_132 | return from 0.60 V | n/a | 0.423 to 0.567 | 0.432 to 0.577 | 1.320 to 1.320 | yes | no |
| full_res_wcs_m40_132 | return from trip − 50 mV | n/a | 0.522 to 0.666 | 0.531 to 0.676 | 1.320 to 1.320 | yes | no |
| full_res_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 2.163 to 3.073 | 2.176 to 3.086 | 0.984 to 0.984 | yes | yes |
| full_res_wcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.418 to 1.646 | 0.431 to 1.659 | 0.991 to 1.003 | yes | n/a |
| full_res_wcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.005 to 1.127 | 1.016 to 1.139 | 1.107 to 1.119 | yes | yes |
| full_res_wcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -161.063 to 86.802 | -161.040 to 86.825 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_108 | return from 0.60 V | n/a | 0.564 to 0.709 | 0.576 to 0.721 | 1.080 to 1.080 | yes | no |
| full_res_wcs_27_108 | return from trip − 50 mV | n/a | 0.676 to 0.820 | 0.688 to 0.833 | 1.080 to 1.080 | yes | no |
| full_res_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 2.023 to 2.933 | 2.047 to 2.957 | 0.978 to 0.978 | yes | yes |
| full_res_wcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.591 to 1.819 | 0.604 to 1.832 | 0.987 to 0.999 | yes | n/a |
| full_res_wcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 0.990 to 1.113 | 1.003 to 1.126 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -161.063 to 86.802 | -161.040 to 86.825 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 0.482 to 0.627 | 0.494 to 0.638 | 1.200 to 1.200 | yes | no |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 0.580 to 0.725 | 0.592 to 0.737 | 1.200 to 1.200 | yes | no |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 2.023 to 2.933 | 2.047 to 2.957 | 0.978 to 0.978 | yes | yes |
| full_res_wcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.591 to 1.819 | 0.604 to 1.832 | 0.987 to 0.999 | yes | n/a |
| full_res_wcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 0.994 to 1.116 | 1.006 to 1.129 | 1.101 to 1.113 | yes | n/a |
| full_res_wcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -161.061 to 86.804 | -161.037 to 86.828 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_132 | return from 0.60 V | n/a | 0.424 to 0.569 | 0.435 to 0.580 | 1.320 to 1.320 | yes | no |
| full_res_wcs_27_132 | return from trip − 50 mV | n/a | 0.513 to 0.658 | 0.524 to 0.669 | 1.320 to 1.320 | yes | no |
| full_res_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 2.023 to 2.933 | 2.047 to 2.957 | 0.978 to 0.978 | yes | yes |
| full_res_wcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.591 to 1.819 | 0.604 to 1.832 | 0.987 to 0.999 | yes | n/a |
| full_res_wcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 0.994 to 1.116 | 1.006 to 1.129 | 1.101 to 1.113 | yes | n/a |
| full_res_wcs_125_108 | 12 V/s startup | 0.94453 to 0.94727 | -87.131 to 160.733 | -87.010 to 160.855 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_108 | return from 0.60 V | n/a | 0.582 to 0.727 | 0.599 to 0.743 | 1.080 to 1.080 | yes | no |
| full_res_wcs_125_108 | return from trip − 50 mV | n/a | 0.679 to 0.824 | 0.696 to 0.841 | 1.080 to 1.080 | yes | no |
| full_res_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9463043 to 0.9463150 | 2.077 to 2.987 | 2.198 to 3.107 | 0.946 to 0.946 | yes | yes |
| full_res_wcs_125_108 | 100 µs paused startup | 0.94453 to 0.94727 | 0.710 to 1.938 | 0.727 to 1.955 | 0.956 to 0.968 | yes | n/a |
| full_res_wcs_125_108 | 10 µs paused startup | 0.94453 to 0.94727 | 1.054 to 1.177 | 1.071 to 1.194 | 1.076 to 1.080 | yes | yes |
| full_bcs_125_132 | 12 V/s startup | 0.91719 to 0.91992 | -235.870 to 11.995 | -235.478 to 12.386 | 0.917 to 0.917 | yes | no |
| full_bcs_125_132 | return from 0.60 V | n/a | 0.450 to 0.595 | 0.471 to 0.616 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 0.506 to 0.651 | 0.527 to 0.672 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9171875 to 0.9171982 | 1.096 to 2.006 | 1.484 to 2.394 | 0.917 to 0.917 | yes | no |
| full_bcs_125_132 | 100 µs paused startup | 0.91719 to 0.91992 | 0.253 to 1.481 | 0.270 to 1.498 | 0.923 to 0.935 | yes | n/a |
| full_bcs_125_132 | 10 µs paused startup | 0.91719 to 0.91992 | 0.758 to 0.881 | 0.775 to 0.898 | 1.013 to 1.025 | yes | no |
| nocap_tt_m40_120 | return from 0.60 V | n/a | 0.078 to 0.223 | 0.083 to 0.228 | 1.200 to 1.200 | yes | no |
| nocap_tt_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 1.853 to 2.762 | 1.859 to 2.769 | 0.985 to 0.985 | yes | yes |
| nocap_ss_m40_120 | return from 0.60 V | n/a | 0.082 to 0.226 | 0.087 to 0.232 | 1.200 to 1.200 | yes | no |
| nocap_ss_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9868713 to 0.9868820 | 1.430 to 2.340 | 1.437 to 2.347 | 0.987 to 0.987 | yes | yes |
| nocap_ss_27_120 | return from 0.60 V | n/a | 0.083 to 0.228 | 0.090 to 0.234 | 1.200 to 1.200 | yes | no |
| nocap_ss_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9841904 to 0.9842010 | 1.384 to 2.294 | 1.392 to 2.302 | 0.984 to 0.984 | yes | yes |
| nocap_ss_125_120 | return from 0.60 V | n/a | 0.088 to 0.233 | 0.096 to 0.241 | 1.200 to 1.200 | yes | no |
| nocap_ss_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9698669 to 0.9698776 | 0.468 to 1.378 | 0.513 to 1.423 | 0.970 to 0.970 | yes | n/a |
| nocap_res_bcs_m40_120 | return from 0.60 V | n/a | 0.067 to 0.211 | 0.071 to 0.216 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9846283 to 0.9846390 | 1.448 to 2.358 | 1.454 to 2.364 | 0.985 to 0.985 | yes | yes |
| nocap_res_bcs_27_120 | return from 0.60 V | n/a | 0.068 to 0.213 | 0.074 to 0.219 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9793198 to 0.9793304 | -0.027 to 0.883 | -0.008 to 0.902 | 0.979 to 0.979 | yes | no |
| nocap_res_bcs_125_120 | return from 0.60 V | n/a | 0.073 to 0.218 | 0.080 to 0.225 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9520935 to 0.9521042 | -0.420 to 0.490 | -0.322 to 0.588 | 0.952 to 0.952 | yes | no |
| nocap_wcs_125_120 | return from 0.60 V | n/a | 0.101 to 0.245 | 0.108 to 0.253 | 1.200 to 1.200 | yes | no |
| nocap_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9686172 to 0.9686279 | -0.142 to 0.768 | -0.095 to 0.815 | 0.969 to 0.969 | yes | no |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_res_wcs_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0568801, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_wcs_m40_132`: 12 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0820166, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.5e-3`
- `nocap_res_bcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569179, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-28-split-capacitor-filter/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-28-split-capacitor-filter/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
