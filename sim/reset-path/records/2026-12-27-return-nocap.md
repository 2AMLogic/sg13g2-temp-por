# Record 2026-12-27-return-nocap: por_reset reset-path characterization

> **PARTIAL RECORD: 32 of 165 units have results.**

The other 32 `nocap` control units, all at 1.20 V, on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53), in four fleet jobs on `m6i.4xlarge` (pool of 8, 1762 to 1780 s), each submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id: `nocap/00` (`klt-sim-5934566affec`), `bcs`, `ff`, `fs` at 27 and 125 °C and `ff` at −40 °C; `nocap/01` (`klt-sim-7c17949dcbc8`), `fs` at −40 °C and `hbt_bcs`, `hbt_wcs` and `res_bcs` at 125 °C; `nocap/02` (`klt-sim-4fb78b02e896`), `res_bcs` at −40 and 27 °C, `res_wcs` and `sf`; `nocap/03` (`klt-sim-a112035c995e`), `ss`, `tt` at −40 and 125 °C and `wcs`. The fleet admitted the first slice on its first launch wave and the other three over four waves of 600 s capacity waits (`batch_no_capacity` in between), so no refused slice is listed below. With `nocap_tt_27_120` in the [TT record](2026-12-26-fine-return-tt.md), the 10 ns return is now measured in 33 of the 33 `nocap` units; with the [ss, res_wcs, bcs and wcs record](2026-12-27-return-ss-res-wcs-bcs-wcs.md) it is measured in 99 of the 99 `full` units. Over the return window the largest step is 9.901 ns in every unit and each crossing has its own 10.7 µV bracket. Every `nocap` crossing bracket equals the `full` bracket at the same corner and supply to below 1 µV: the rising crossing is the comparator's, and the deglitch capacitor delays the release without moving the trip. Without the capacitor the pin follows the comparator: the per-unit brackets for leaving valid low span −0.90 to 3.26 µs after the crossing, and the return is outside row 4d in 13 units (the pin leaves valid low less than 1 µs after the crossing), within in 11 and unscored in 8, where the bracket straddles the 1 µs floor. The 1 µs dip asserts in every unit from the released state (4a margin −599.94 to −599.91 mV), as the [first nocap record](2026-12-26-partial-nocap-on-fleet.md) showed on the earlier netlist. Three units took the retry ladder at `xdut.vsense`: `sf` at −40 °C completed six analyses only on `method=gear` after the three `reltol` rungs, `ss` at −40 °C six on `reltol=1.2e-3` and `ss` at 27 °C one on `reltol=1.2e-3`. `nohys` runs no dip bench and measures no return. The counts table covers `full` units and is empty here; the per-unit tables below carry the control's measurements.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: nocap (batch)
- Job `nocap/00`: klt-sim-5934566affec, m6i.4xlarge, pool of 8, 1778 s.
- Job `nocap/01`: klt-sim-7c17949dcbc8, m6i.4xlarge, pool of 8, 1762 s.
- Job `nocap/02`: klt-sim-4fb78b02e896, m6i.4xlarge, pool of 8, 1779 s.
- Job `nocap/03`: klt-sim-a112035c995e, m6i.4xlarge, pool of 8, 1780 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 0 in this record and 99 in earlier records. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 0 units with an earlier result keep every verdict before the return; 0 change at least one.

**Units that change a verdict**

None.

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|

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
| Bisected rising trip, 0.92 to 1.06 V | 0 | 0 | 0 | 99 |
| Rising trip, 100 µs paused startup | 0 | 0 | 0 | 99 |
| Rising trip, 10 µs paused startup | 0 | 0 | 0 | 99 |
| Row 3, one release and one assertion on the quasi-static sweep | 0 | 0 | 0 | 99 |
| Paired hysteresis, 50 to 150 mV | 0 | 0 | 0 | 99 |
| 4a, high through the 1 µs dip and 10 µs recovery | 0 | 0 | 0 | 99 |
| 4b, 3 µs fault at 0.60 V | 0 | 0 | 0 | 99 |
| 4b, 3 µs fault at falling trip − 50 mV | 0 | 0 | 0 | 99 |
| 4c, step to 0.4 V | 0 | 0 | 0 | 99 |
| 4c, cold 100 µs ramp | 0 | 0 | 0 | 99 |
| 4c, cold 10 µs ramp | 0 | 0 | 0 | 99 |
| Released high without pull-up | 0 | 0 | 0 | 99 |
| 4d, 12 V/s startup | 0 | 0 | 0 | 99 |
| 4d, return from 0.60 V | 0 | 0 | 0 | 99 |
| 4d, return from trip − 50 mV | 0 | 0 | 0 | 99 |
| 4d, 12 V/s recovery from 0.4 V | 0 | 0 | 0 | 99 |
| 4d, 100 µs paused startup | 0 | 0 | 0 | 99 |
| 4d, 10 µs paused startup | 0 | 0 | 0 | 99 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| nocap_tt_m40_120 | 0.00006 | -0.00019 | -0.600 | no |
| nocap_tt_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_ss_m40_120 | 0.00006 | -0.00000 | -0.600 | no |
| nocap_ss_27_120 | 0.00007 | -0.00001 | -0.600 | no |
| nocap_ss_125_120 | 0.00009 | -0.00003 | -0.600 | no |
| nocap_ff_m40_120 | 0.00006 | -0.00032 | -0.600 | no |
| nocap_ff_27_120 | 0.00007 | -0.00024 | -0.600 | no |
| nocap_ff_125_120 | 0.00009 | 0.00006 | -0.600 | no |
| nocap_sf_m40_120 | 0.00006 | -0.00000 | -0.600 | no |
| nocap_sf_27_120 | 0.00007 | 0.00000 | -0.600 | no |
| nocap_sf_125_120 | 0.00009 | 0.00003 | -0.600 | no |
| nocap_fs_m40_120 | 0.00006 | -0.00091 | -0.600 | no |
| nocap_fs_27_120 | 0.00007 | -0.00069 | -0.600 | no |
| nocap_fs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_res_bcs_m40_120 | 0.00006 | -0.00078 | -0.600 | no |
| nocap_res_bcs_27_120 | 0.00007 | -0.00063 | -0.600 | no |
| nocap_res_bcs_125_120 | 0.00009 | 0.00001 | -0.600 | no |
| nocap_res_wcs_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_res_wcs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_res_wcs_125_120 | 0.00009 | 0.00003 | -0.600 | no |
| nocap_hbt_bcs_m40_120 | 0.00006 | -0.00019 | -0.600 | no |
| nocap_hbt_bcs_27_120 | 0.00007 | -0.00029 | -0.600 | no |
| nocap_hbt_bcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_hbt_wcs_m40_120 | 0.00006 | -0.00019 | -0.600 | no |
| nocap_hbt_wcs_27_120 | 0.00007 | -0.00029 | -0.600 | no |
| nocap_hbt_wcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_bcs_m40_120 | 0.00006 | -0.00075 | -0.600 | no |
| nocap_bcs_27_120 | 0.00007 | -0.00019 | -0.600 | no |
| nocap_bcs_125_120 | 0.00009 | 0.00005 | -0.600 | no |
| nocap_wcs_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_wcs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_wcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| nocap_tt_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_tt_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ss_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ss_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ss_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ff_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ff_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_ff_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_sf_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_sf_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_sf_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_fs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_fs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_fs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_wcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_wcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_res_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_hbt_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_hbt_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_hbt_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_hbt_wcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_hbt_wcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_hbt_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_wcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_wcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| nocap_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.385 | n/a | no | n/a |
| nocap_tt_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.374 | n/a | no | n/a |
| nocap_tt_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 0.60 V | 0.60000 | 0.00019 | 0.433 | n/a | no | n/a |
| nocap_ss_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 0.60 V | 0.60000 | 0.00017 | 0.398 | n/a | no | n/a |
| nocap_ss_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.367 | n/a | no | n/a |
| nocap_ss_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 0.60 V | 0.60000 | 0.00010 | 0.357 | n/a | no | n/a |
| nocap_ff_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 0.60 V | 0.60000 | 0.00010 | 0.367 | n/a | no | n/a |
| nocap_ff_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 0.60 V | 0.60000 | 0.00011 | 0.382 | n/a | no | n/a |
| nocap_ff_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 0.60 V | 0.60000 | 0.00016 | 0.371 | n/a | no | n/a |
| nocap_sf_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 0.60 V | 0.60000 | 0.00015 | 0.351 | n/a | no | n/a |
| nocap_sf_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 0.345 | n/a | no | n/a |
| nocap_sf_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 0.60 V | 0.60000 | 0.00012 | 0.399 | n/a | no | n/a |
| nocap_fs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 0.380 | n/a | no | n/a |
| nocap_fs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 0.60 V | 0.60000 | 0.00012 | 0.414 | n/a | no | n/a |
| nocap_fs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.359 | n/a | no | n/a |
| nocap_res_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.342 | n/a | no | n/a |
| nocap_res_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.345 | n/a | no | n/a |
| nocap_res_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.411 | n/a | no | n/a |
| nocap_res_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.390 | n/a | no | n/a |
| nocap_res_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.404 | n/a | no | n/a |
| nocap_res_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.385 | n/a | no | n/a |
| nocap_hbt_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.366 | n/a | no | n/a |
| nocap_hbt_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.374 | n/a | no | n/a |
| nocap_hbt_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.385 | n/a | no | n/a |
| nocap_hbt_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.366 | n/a | no | n/a |
| nocap_hbt_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.374 | n/a | no | n/a |
| nocap_hbt_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 0.60 V | 0.60000 | 0.00010 | 0.333 | n/a | no | n/a |
| nocap_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 0.60 V | 0.60000 | 0.00010 | 0.338 | n/a | no | n/a |
| nocap_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 0.60 V | 0.60000 | 0.00011 | 0.352 | n/a | no | n/a |
| nocap_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 0.60 V | 0.60000 | 0.00019 | 0.462 | n/a | no | n/a |
| nocap_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 0.60 V | 0.60000 | 0.00017 | 0.424 | n/a | no | n/a |
| nocap_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.392 | n/a | no | n/a |
| nocap_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| nocap_tt_m40_120 | return from 0.60 V | n/a | 0.099 to 0.244 | 0.104 to 0.249 | 1.200 to 1.200 | yes | no |
| nocap_tt_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 1.873 to 2.783 | 1.880 to 2.789 | 0.985 to 0.985 | yes | yes |
| nocap_tt_125_120 | return from 0.60 V | n/a | 0.108 to 0.253 | 0.115 to 0.260 | 1.200 to 1.200 | yes | no |
| nocap_tt_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | -0.164 to 0.746 | -0.033 to 0.877 | 0.949 to 0.949 | yes | no |
| nocap_ss_m40_120 | return from 0.60 V | n/a | 0.106 to 0.251 | 0.111 to 0.256 | 1.200 to 1.200 | yes | no |
| nocap_ss_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9868607 to 0.9868713 | 2.348 to 3.258 | 2.355 to 3.265 | 0.987 to 0.987 | yes | yes |
| nocap_ss_27_120 | return from 0.60 V | n/a | 0.108 to 0.253 | 0.114 to 0.259 | 1.200 to 1.200 | yes | no |
| nocap_ss_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9841904 to 0.9842010 | 1.409 to 2.319 | 1.417 to 2.327 | 0.984 to 0.984 | yes | yes |
| nocap_ss_125_120 | return from 0.60 V | n/a | 0.114 to 0.259 | 0.121 to 0.266 | 1.200 to 1.200 | yes | no |
| nocap_ss_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9698776 to 0.9698883 | 0.155 to 1.065 | 0.212 to 1.122 | 0.970 to 0.970 | yes | n/a |
| nocap_ff_m40_120 | return from 0.60 V | n/a | 0.094 to 0.239 | 0.099 to 0.243 | 1.200 to 1.200 | yes | no |
| nocap_ff_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9807190 to 0.9807297 | -0.224 to 0.686 | -0.208 to 0.702 | 0.981 to 0.981 | yes | no |
| nocap_ff_27_120 | return from 0.60 V | n/a | 0.096 to 0.241 | 0.102 to 0.247 | 1.200 to 1.200 | yes | no |
| nocap_ff_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9661285 to 0.9661392 | -0.059 to 0.851 | 0.003 to 0.913 | 0.966 to 0.966 | yes | no |
| nocap_ff_125_120 | return from 0.60 V | n/a | 0.104 to 0.249 | 0.111 to 0.256 | 1.200 to 1.200 | yes | no |
| nocap_ff_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9102554 to 0.9102661 | -0.899 to 0.011 | -0.453 to 0.457 | 0.910 to 0.910 | yes | no |
| nocap_sf_m40_120 | return from 0.60 V | n/a | 0.108 to 0.252 | 0.113 to 0.257 | 1.200 to 1.200 | yes | no |
| nocap_sf_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9847672 to 0.9847778 | 1.448 to 2.358 | 1.454 to 2.364 | 0.985 to 0.985 | yes | yes |
| nocap_sf_27_120 | return from 0.60 V | n/a | 0.111 to 0.255 | 0.116 to 0.261 | 1.200 to 1.200 | yes | no |
| nocap_sf_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9821823 to 0.9821930 | 1.078 to 1.988 | 1.086 to 1.996 | 0.982 to 0.982 | yes | yes |
| nocap_sf_125_120 | return from 0.60 V | n/a | 0.118 to 0.263 | 0.125 to 0.270 | 1.200 to 1.200 | yes | no |
| nocap_sf_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9712555 to 0.9712662 | -0.237 to 0.673 | -0.185 to 0.725 | 0.971 to 0.971 | yes | no |
| nocap_fs_m40_120 | return from 0.60 V | n/a | 0.091 to 0.236 | 0.097 to 0.241 | 1.200 to 1.200 | yes | no |
| nocap_fs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9813385 to 0.9813492 | 0.717 to 1.627 | 0.727 to 1.637 | 0.981 to 0.981 | yes | n/a |
| nocap_fs_27_120 | return from 0.60 V | n/a | 0.093 to 0.238 | 0.099 to 0.244 | 1.200 to 1.200 | yes | no |
| nocap_fs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9603180 to 0.9603287 | -0.015 to 0.895 | 0.058 to 0.968 | 0.960 to 0.960 | yes | no |
| nocap_fs_125_120 | return from 0.60 V | n/a | 0.098 to 0.243 | 0.106 to 0.250 | 1.200 to 1.200 | yes | no |
| nocap_fs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 12 V/s recovery from 0.4 V | 0.8735550 to 0.8735657 | -0.404 to 0.506 | -0.013 to 0.897 | 0.874 to 0.874 | yes | no |
| nocap_res_bcs_m40_120 | return from 0.60 V | n/a | 0.086 to 0.231 | 0.091 to 0.236 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9846283 to 0.9846390 | 1.467 to 2.377 | 1.473 to 2.383 | 0.985 to 0.985 | yes | yes |
| nocap_res_bcs_27_120 | return from 0.60 V | n/a | 0.088 to 0.233 | 0.094 to 0.239 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9793198 to 0.9793304 | 0.107 to 1.017 | 0.127 to 1.037 | 0.979 to 0.979 | yes | n/a |
| nocap_res_bcs_125_120 | return from 0.60 V | n/a | 0.095 to 0.239 | 0.102 to 0.246 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9521042 to 0.9521149 | 0.156 to 1.066 | 0.278 to 1.188 | 0.952 to 0.952 | yes | n/a |
| nocap_res_wcs_m40_120 | return from 0.60 V | n/a | 0.112 to 0.257 | 0.117 to 0.262 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 1.194 to 2.104 | 1.201 to 2.111 | 0.984 to 0.984 | yes | yes |
| nocap_res_wcs_27_120 | return from 0.60 V | n/a | 0.115 to 0.259 | 0.121 to 0.265 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 0.227 to 1.137 | 0.253 to 1.163 | 0.978 to 0.978 | yes | n/a |
| nocap_res_wcs_125_120 | return from 0.60 V | n/a | 0.122 to 0.267 | 0.129 to 0.274 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9463257 to 0.9463364 | -0.361 to 0.549 | -0.222 to 0.687 | 0.946 to 0.946 | yes | no |
| nocap_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.099 to 0.244 | 0.104 to 0.249 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 1.873 to 2.783 | 1.880 to 2.789 | 0.985 to 0.985 | yes | yes |
| nocap_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.101 to 0.246 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | -0.019 to 0.890 | 0.004 to 0.914 | 0.979 to 0.979 | yes | no |
| nocap_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.108 to 0.253 | 0.115 to 0.260 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | -0.164 to 0.746 | -0.033 to 0.877 | 0.949 to 0.949 | yes | no |
| nocap_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.099 to 0.244 | 0.104 to 0.249 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 1.873 to 2.783 | 1.880 to 2.789 | 0.985 to 0.985 | yes | yes |
| nocap_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.101 to 0.246 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | -0.019 to 0.890 | 0.004 to 0.914 | 0.979 to 0.979 | yes | no |
| nocap_hbt_wcs_125_120 | return from 0.60 V | n/a | 0.108 to 0.253 | 0.115 to 0.260 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9491989 to 0.9492096 | -0.164 to 0.746 | -0.033 to 0.877 | 0.949 to 0.949 | yes | no |
| nocap_bcs_m40_120 | return from 0.60 V | n/a | 0.081 to 0.226 | 0.086 to 0.231 | 1.200 to 1.200 | yes | no |
| nocap_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9810074 to 0.9810181 | 0.181 to 1.091 | 0.195 to 1.105 | 0.981 to 0.981 | yes | n/a |
| nocap_bcs_27_120 | return from 0.60 V | n/a | 0.084 to 0.228 | 0.089 to 0.234 | 1.200 to 1.200 | yes | no |
| nocap_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9675598 to 0.9675705 | 0.148 to 1.058 | 0.207 to 1.116 | 0.968 to 0.968 | yes | n/a |
| nocap_bcs_125_120 | return from 0.60 V | n/a | 0.091 to 0.235 | 0.097 to 0.242 | 1.200 to 1.200 | yes | no |
| nocap_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9172302 to 0.9172409 | -0.492 to 0.418 | -0.088 to 0.821 | 0.917 to 0.917 | yes | no |
| nocap_wcs_m40_120 | return from 0.60 V | n/a | 0.119 to 0.264 | 0.125 to 0.269 | 1.200 to 1.200 | yes | no |
| nocap_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9867325 to 0.9867432 | 1.643 to 2.553 | 1.650 to 2.560 | 0.987 to 0.987 | yes | yes |
| nocap_wcs_27_120 | return from 0.60 V | n/a | 0.121 to 0.266 | 0.128 to 0.272 | 1.200 to 1.200 | yes | no |
| nocap_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9839340 to 0.9839447 | 1.928 to 2.838 | 1.936 to 2.846 | 0.984 to 0.984 | yes | yes |
| nocap_wcs_125_120 | return from 0.60 V | n/a | 0.128 to 0.273 | 0.135 to 0.280 | 1.200 to 1.200 | yes | no |
| nocap_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9686172 to 0.9686279 | 0.494 to 1.404 | 0.555 to 1.464 | 0.969 to 0.969 | yes | n/a |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `nocap_sf_m40_120`: 24 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569379, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `method=gear`
- `nocap_ss_27_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0568779, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `nocap_ss_m40_120`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0571051, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-27-return-nocap/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-27-return-nocap/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
