# Record 2026-12-26-first-fleet-slices: por_reset reset-path characterization

> **PARTIAL RECORD: 58 of 165 units have results.**

First fleet slices of the grid, with the decks as generated before the solver change. The `ss`, `sf` and `res_bcs` corners (27 units) and the `nocap` control at every corner (33 units) ran; every other `full` unit is still open under issue #25. The `nohys` job was refused for fleet capacity, and three more `full` slices (`tt`, `ff`, `fs`) were withdrawn while still waiting for capacity, in both cases `batch_no_capacity`: the fleet's shared vCPU budget had no room. In five units ngspice stopped with "Timestep too small" at `xdut.vsense` on the rising crossing of the 12 V/s ramp: two lost their whole deck and three lost the 1.30 V search endpoint of the bisected rising trip. The record `2026-12-26-gear-fleet-grid` adds `.options method=gear maxord=2` to every deck and re-runs the grid.

- `nohys` submission: batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-26-first-fleet-slices/nohys-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch), nocap (batch)
- Job `full/01`: klt-sim-0719b72a58cd, m6i.4xlarge, pool of 8, 353 s.
- Job `full/03`: klt-sim-3403c08aca61, m6i.4xlarge, pool of 8, 217 s.
- Job `full/05`: klt-sim-7ef4f2c19c5c, m6i.4xlarge, pool of 8, 435 s.
- Job `nocap`: klt-sim-93b81ef2b43e, m6i.4xlarge, pool of 8, 461 s.

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to the end of the hold. Its smooth 12 V/s return is traced at 200 ns, coarser than the section 3 limit of 10 ns. Section 3 coverage of the slow return is outstanding under issue #25: its 4d result is never counted within. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. Dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 22 | 0 | 3 | 74 |
| Rising trip, 100 µs paused startup | 25 | 0 | 0 | 74 |
| Rising trip, 10 µs paused startup | 25 | 0 | 0 | 74 |
| Row 3, one release and one assertion on the quasi-static sweep | 25 | 0 | 0 | 74 |
| Paired hysteresis, 50 to 150 mV | 22 | 0 | 3 | 74 |
| 4a, high through the 1 µs dip and 10 µs recovery | 4 | 21 | 0 | 74 |
| 4b, 3 µs fault at 0.60 V | 21 | 3 | 1 | 74 |
| 4b, 3 µs fault at falling trip − 50 mV | 24 | 0 | 1 | 74 |
| 4c, step to 0.4 V | 1 | 24 | 0 | 74 |
| 4c, cold 100 µs ramp | 25 | 0 | 0 | 74 |
| 4c, cold 10 µs ramp | 22 | 3 | 0 | 74 |
| Released high without pull-up | 25 | 0 | 0 | 74 |
| 4d, 12 V/s startup | 0 | 0 | 25 | 74 |
| 4d, return from 0.60 V | 7 | 4 | 14 | 74 |
| 4d, return from trip − 50 mV | 4 | 8 | 13 | 74 |
| 4d, 12 V/s recovery from 0.4 V | 0 | 0 | 25 | 74 |
| 4d, 100 µs paused startup | 0 | 0 | 25 | 74 |
| 4d, 10 µs paused startup | 25 | 0 | 0 | 74 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_ss_m40_108 | n/a | n/a | 0.89926 | n/a | n/a | 0.899 | 5.247 | 0.000 / n/a | 2 / 2 | yes |
| full_ss_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89932 | 87.59 | n/a | 0.899 | 6.100 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | n/a | n/a | 0.89932 | n/a | n/a | 0.899 | 6.968 | 0.000 / n/a | 2 / 2 | yes |
| full_ss_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89368 | 90.50 | n/a | 0.894 | 5.296 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89368 | 90.50 | n/a | 0.894 | 6.102 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89368 | 90.50 | n/a | 0.894 | 6.925 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_108 | 0.96914 to 0.97188 | 0.97051 | 0.88106 | 89.45 | n/a | 0.881 | 5.635 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.96914 to 0.97188 | 0.97051 | 0.88106 | 89.45 | n/a | 0.881 | 6.395 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_132 | 0.96914 to 0.97188 | 0.97051 | 0.88107 | 89.43 | n/a | 0.881 | 7.172 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89734 | 86.84 | n/a | 0.897 | 7.084 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_108 | 0.98008 to 0.98281 | 0.98145 | 0.89371 | 87.74 | n/a | 0.894 | 5.417 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98008 to 0.98281 | 0.98145 | 0.89371 | 87.74 | n/a | 0.894 | 6.225 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_132 | 0.98008 to 0.98281 | 0.98145 | 0.89371 | 87.74 | n/a | 0.894 | 7.050 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_108 | 0.96914 to 0.97188 | 0.97051 | 0.89668 | 73.82 | n/a | 0.897 | 6.087 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_120 | 0.96914 to 0.97188 | 0.97051 | 0.89661 | 73.90 | n/a | 0.897 | 6.873 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_132 | 0.96914 to 0.97188 | 0.97051 | 0.89670 | 73.81 | n/a | 0.897 | 7.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89473 | 89.45 | n/a | 0.895 | 6.006 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | n/a | n/a | 0.89478 | n/a | n/a | 0.895 | 6.942 | 0.000 / n/a | 2 / 2 | yes |
| full_res_bcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89478 | 89.40 | n/a | 0.895 | 7.895 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88181 | 96.90 | n/a | 0.882 | 6.080 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88168 | 97.03 | n/a | 0.882 | 6.967 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88182 | 96.90 | n/a | 0.882 | 7.873 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_108 | 0.95000 to 0.95273 | 0.95137 | 0.89167 | 59.69 | n/a | 0.892 | 7.429 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_120 | 0.95000 to 0.95273 | 0.95137 | 0.89169 | 59.68 | n/a | 0.892 | 8.331 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_132 | 0.95000 to 0.95273 | 0.95137 | 0.89167 | 59.69 | n/a | 0.892 | 9.251 | 0.000 / 1.299 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_ss_m40_108 | 0.00012 | 0.00230 | -0.540 | no |
| full_ss_m40_120 | 0.00681 | 0.00228 | -0.593 | no |
| full_ss_m40_132 | 0.60000 | 0.00211 | 0.096 | yes |
| full_ss_27_108 | 0.00137 | 0.00309 | -0.539 | no |
| full_ss_27_120 | 0.56035 | 0.00312 | -0.040 | no |
| full_ss_27_132 | 0.60000 | 0.00315 | 0.285 | yes |
| full_ss_125_108 | 0.15070 | 0.00471 | -0.389 | no |
| full_ss_125_120 | 0.59972 | 0.00485 | 0.066 | yes |
| full_ss_125_132 | 0.59972 | 0.00518 | 0.285 | yes |
| full_sf_m40_132 | 0.00008 | 0.00215 | -0.660 | no |
| full_sf_27_108 | 0.00008 | 0.00299 | -0.540 | no |
| full_sf_27_120 | 0.00009 | 0.00304 | -0.600 | no |
| full_sf_27_132 | 0.00022 | 0.00306 | -0.660 | no |
| full_sf_125_108 | 0.00012 | 0.00458 | -0.540 | no |
| full_sf_125_120 | 0.00020 | 0.00475 | -0.600 | no |
| full_sf_125_132 | 0.00076 | 0.00508 | -0.659 | no |
| full_res_bcs_m40_108 | 0.00006 | 0.00203 | -0.540 | no |
| full_res_bcs_m40_120 | 0.00006 | 0.00172 | -0.600 | no |
| full_res_bcs_m40_132 | 0.00006 | 0.00203 | -0.660 | no |
| full_res_bcs_27_108 | 0.00008 | 0.00277 | -0.540 | no |
| full_res_bcs_27_120 | 0.00008 | 0.00268 | -0.600 | no |
| full_res_bcs_27_132 | 0.00008 | 0.00288 | -0.660 | no |
| full_res_bcs_125_108 | 0.00010 | 0.00434 | -0.540 | no |
| full_res_bcs_125_120 | 0.00010 | 0.00463 | -0.600 | no |
| full_res_bcs_125_132 | 0.00010 | 0.00495 | -0.660 | no |
| nocap_tt_m40_120 | 0.00006 | -0.00019 | -0.600 | no |
| nocap_tt_27_120 | 0.00007 | -0.00029 | -0.600 | no |
| nocap_tt_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_ss_m40_120 | 0.00006 | 0.00000 | -0.600 | no |
| nocap_ss_27_120 | 0.00007 | -0.00000 | -0.600 | no |
| nocap_ss_125_120 | 0.00009 | -0.00004 | -0.600 | no |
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
| nocap_res_bcs_27_120 | 0.00007 | -0.00051 | -0.600 | no |
| nocap_res_bcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_res_wcs_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_res_wcs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_res_wcs_125_120 | 0.00009 | 0.00003 | -0.600 | no |
| nocap_hbt_bcs_m40_120 | 0.00006 | -0.00019 | -0.600 | no |
| nocap_hbt_bcs_27_120 | 0.00007 | -0.00029 | -0.600 | no |
| nocap_hbt_bcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_hbt_wcs_m40_120 | 0.00006 | -0.00019 | -0.600 | no |
| nocap_hbt_wcs_27_120 | 0.00007 | -0.00029 | -0.600 | no |
| nocap_hbt_wcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_bcs_m40_120 | 0.00006 | -0.00071 | -0.600 | no |
| nocap_bcs_27_120 | 0.00007 | -0.00019 | -0.600 | no |
| nocap_bcs_125_120 | 0.00009 | 0.00005 | -0.600 | no |
| nocap_wcs_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_wcs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_wcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_ss_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ss_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_sf_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_res_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| nocap_tt_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_tt_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_tt_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_ss_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_ss_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_ss_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_ff_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_ff_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_ff_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_sf_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_sf_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_sf_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_fs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_fs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_fs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_res_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_res_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_res_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_res_wcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_res_wcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_res_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_hbt_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_hbt_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_hbt_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_hbt_wcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_hbt_wcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_hbt_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_bcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_bcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_wcs_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_wcs_27_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| nocap_wcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.03022 | 3.089 | 3.029 | no | no |
| full_ss_m40_108 | trip − 50 mV | 0.84926 | 0.00008 | 1.814 | 1.689 | no | yes |
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.59815 | n/a | n/a | n/a | no |
| full_ss_m40_120 | trip − 50 mV | 0.84932 | 0.00008 | 1.990 | 1.865 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_ss_m40_132 | trip − 50 mV | 0.84932 | 0.00008 | 2.147 | 2.022 | no | yes |
| full_ss_27_108 | 0.60 V | 0.60000 | 0.00017 | 2.753 | 2.692 | no | yes |
| full_ss_27_108 | trip − 50 mV | 0.84368 | 0.00009 | 1.829 | 1.704 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00017 | 2.933 | 2.859 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.84368 | 0.00009 | 2.007 | 1.882 | no | yes |
| full_ss_27_132 | 0.60 V | 0.60000 | 0.03634 | 3.091 | 3.009 | no | n/a |
| full_ss_27_132 | trip − 50 mV | 0.84368 | 0.00009 | 2.165 | 2.040 | no | yes |
| full_ss_125_108 | 0.60 V | 0.60000 | 0.00017 | 2.541 | 2.477 | no | yes |
| full_ss_125_108 | trip − 50 mV | 0.83106 | 0.00011 | 1.898 | 1.773 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.00017 | 2.721 | 2.644 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.83106 | 0.00011 | 2.079 | 1.954 | no | yes |
| full_ss_125_132 | 0.60 V | 0.60000 | 0.00017 | 2.882 | 2.797 | no | yes |
| full_ss_125_132 | trip − 50 mV | 0.83107 | 0.00011 | 2.238 | 2.113 | no | yes |
| full_sf_m40_132 | 0.60 V | 0.60000 | 0.00016 | 2.895 | 2.813 | no | yes |
| full_sf_m40_132 | trip − 50 mV | 0.84734 | 0.00008 | 2.005 | 1.880 | no | yes |
| full_sf_27_108 | 0.60 V | 0.60000 | 0.00015 | 2.395 | 2.334 | no | yes |
| full_sf_27_108 | trip − 50 mV | 0.84371 | 0.00008 | 1.703 | 1.578 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00015 | 2.573 | 2.499 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.84371 | 0.00008 | 1.881 | 1.756 | no | yes |
| full_sf_27_132 | 0.60 V | 0.60000 | 0.00015 | 2.730 | 2.648 | no | yes |
| full_sf_27_132 | trip − 50 mV | 0.84371 | 0.00008 | 2.038 | 1.913 | no | yes |
| full_sf_125_108 | 0.60 V | 0.60000 | 0.00015 | 2.331 | 2.270 | no | yes |
| full_sf_125_108 | trip − 50 mV | 0.84668 | 0.00010 | 1.734 | 1.609 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 2.510 | 2.437 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.84661 | 0.00010 | 1.916 | 1.791 | no | yes |
| full_sf_125_132 | 0.60 V | 0.60000 | 0.00015 | 2.672 | 2.590 | no | yes |
| full_sf_125_132 | trip − 50 mV | 0.84670 | 0.00010 | 2.075 | 1.950 | no | yes |
| full_res_bcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.271 | 2.209 | no | yes |
| full_res_bcs_m40_108 | trip − 50 mV | 0.84473 | 0.00007 | 1.492 | 1.367 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.417 | 2.343 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.84478 | 0.00007 | 1.635 | n/a | no | n/a |
| full_res_bcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.546 | 2.464 | no | yes |
| full_res_bcs_m40_132 | trip − 50 mV | 0.84478 | 0.00007 | 1.763 | 1.638 | no | yes |
| full_res_bcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.128 | 2.063 | no | yes |
| full_res_bcs_27_108 | trip − 50 mV | 0.83181 | 0.00008 | 1.547 | 1.422 | no | yes |
| full_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.272 | 2.195 | no | yes |
| full_res_bcs_27_120 | trip − 50 mV | 0.83168 | 0.00008 | 1.693 | 1.568 | no | yes |
| full_res_bcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.400 | 2.315 | no | yes |
| full_res_bcs_27_132 | trip − 50 mV | 0.83181 | 0.00008 | 1.821 | 1.696 | no | yes |
| full_res_bcs_125_108 | 0.60 V | 0.60000 | 0.00013 | 2.077 | 2.014 | no | yes |
| full_res_bcs_125_108 | trip − 50 mV | 0.84167 | 0.00010 | 1.604 | 1.479 | no | yes |
| full_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.223 | 2.148 | no | yes |
| full_res_bcs_125_120 | trip − 50 mV | 0.84169 | 0.00010 | 1.748 | 1.623 | no | yes |
| full_res_bcs_125_132 | 0.60 V | 0.60000 | 0.00013 | 2.354 | 2.271 | no | yes |
| full_res_bcs_125_132 | trip − 50 mV | 0.84167 | 0.00010 | 1.875 | 1.750 | no | yes |
| nocap_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.385 | n/a | no | n/a |
| nocap_tt_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.366 | n/a | no | n/a |
| nocap_tt_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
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
| nocap_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 0.344 | n/a | no | n/a |
| nocap_sf_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 0.60 V | 0.60000 | 0.00012 | 0.400 | n/a | no | n/a |
| nocap_fs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 0.381 | n/a | no | n/a |
| nocap_fs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 0.60 V | 0.60000 | 0.00012 | 0.414 | n/a | no | n/a |
| nocap_fs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.360 | n/a | no | n/a |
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
| nocap_wcs_27_120 | 0.60 V | 0.60000 | 0.00017 | 0.423 | n/a | no | n/a |
| nocap_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.392 | n/a | no | n/a |
| nocap_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_ss_m40_108 | 0.00334 | 0.27760 | 0.40051 | 9.235 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_120 | 0.00334 | 0.27760 | 0.40051 | 9.609 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_132 | 0.00334 | 0.27760 | 0.40051 | 9.944 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_108 | 0.00114 | 0.00120 | 0.40008 | 5.368 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.00114 | 0.00120 | 0.40008 | 5.614 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_132 | 0.00114 | 0.00120 | 0.40008 | 5.836 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_108 | 0.00048 | 0.00048 | 0.39861 | 3.743 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.00048 | 0.00048 | 0.39887 | 3.924 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_ss_125_132 | 0.00048 | 0.00048 | 0.39896 | 4.088 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_132 | 0.00155 | 0.00160 | 0.40053 | 5.826 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_108 | 0.00070 | 0.00071 | 0.40000 | 3.925 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.00070 | 0.00071 | 0.40000 | 4.115 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_132 | 0.00070 | 0.00071 | 0.40000 | 4.289 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_125_108 | 0.00036 | 0.00036 | 0.39228 | 3.230 | 1.07973 / 0.00000 / 1.07973 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.00036 | 0.00036 | 0.39763 | 3.403 | 1.19974 / 0.00000 / 1.19974 | 4.36 / 3.25 / 9.90 |
| full_sf_125_132 | 0.00036 | 0.00036 | 0.39844 | 3.561 | 1.31975 / 0.00000 / 1.31975 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_108 | 0.00086 | 0.00090 | 0.40034 | 4.541 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00090 | 0.40034 | 4.721 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_132 | 0.00086 | 0.00090 | 0.40034 | 4.878 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_108 | 0.00047 | 0.00047 | 0.39916 | 3.481 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_120 | 0.00047 | 0.00047 | 0.39970 | 3.629 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_132 | 0.00047 | 0.00047 | 0.39982 | 3.759 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_108 | 0.00028 | 0.00028 | 0.00095 | 2.868 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_120 | 0.00028 | 0.00028 | 0.21203 | 3.006 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_132 | 0.00028 | 0.00028 | 0.36183 | 3.132 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_ss_m40_108 | 12 V/s startup | n/a | -7769.889 to 82250.111 | -7769.628 to 82250.372 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 1.009 to 1.154 | 1.025 to 1.170 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 0.973 to 1.118 | 0.989 to 1.134 | 1.080 to 1.080 | yes | n/a |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7757.441 to 48909.622 | -7757.422 to 48909.641 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 1.309 to 1.431 | 1.324 to 1.447 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -126.660 to 121.204 | -126.399 to 121.466 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 0.961 to 1.106 | 0.974 to 1.119 | 1.200 to 1.200 | yes | n/a |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 0.923 to 1.068 | 0.936 to 1.081 | 1.200 to 1.200 | yes | n/a |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17757.439 to 48909.624 | -17757.420 to 48909.642 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 1.383 to 1.506 | 1.398 to 1.521 | 1.156 to 1.168 | yes | yes |
| full_ss_m40_132 | 12 V/s startup | n/a | -27768.419 to 82251.581 | -27768.402 to 82251.598 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 0.934 to 1.079 | 0.946 to 1.091 | 1.320 to 1.320 | yes | n/a |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 0.896 to 1.041 | 0.908 to 1.053 | 1.320 to 1.320 | yes | n/a |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27757.438 to 48909.624 | -27757.420 to 48909.643 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 1.383 to 1.506 | 1.398 to 1.521 | 1.156 to 1.168 | yes | yes |
| full_ss_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -120.255 to 127.610 | -120.237 to 127.628 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_108 | return from 0.60 V | n/a | 0.999 to 1.144 | 1.015 to 1.160 | 1.080 to 1.080 | yes | n/a |
| full_ss_27_108 | return from trip − 50 mV | n/a | 0.962 to 1.106 | 0.978 to 1.122 | 1.080 to 1.080 | yes | n/a |
| full_ss_27_108 | 12 V/s recovery from 0.4 V | n/a | -7980.945 to 48686.118 | -7980.927 to 48686.136 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.501 to 1.729 | 0.519 to 1.747 | 0.992 to 1.004 | yes | n/a |
| full_ss_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.305 to 1.428 | 1.321 to 1.444 | 1.080 to 1.080 | yes | yes |
| full_ss_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -120.255 to 127.610 | -120.237 to 127.628 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 0.958 to 1.103 | 0.972 to 1.117 | 1.200 to 1.200 | yes | n/a |
| full_ss_27_120 | return from trip − 50 mV | n/a | 0.918 to 1.063 | 0.932 to 1.077 | 1.200 to 1.200 | yes | n/a |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | n/a | -17980.946 to 48686.117 | -17980.927 to 48686.135 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.501 to 1.729 | 0.519 to 1.747 | 0.992 to 1.004 | yes | n/a |
| full_ss_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.382 to 1.504 | 1.398 to 1.521 | 1.153 to 1.165 | yes | yes |
| full_ss_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -120.285 to 127.580 | -120.267 to 127.598 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_132 | return from 0.60 V | n/a | 0.935 to 1.080 | 0.948 to 1.093 | 1.320 to 1.320 | yes | n/a |
| full_ss_27_132 | return from trip − 50 mV | n/a | 0.897 to 1.042 | 0.910 to 1.054 | 1.320 to 1.320 | yes | n/a |
| full_ss_27_132 | 12 V/s recovery from 0.4 V | n/a | -27980.945 to 48686.117 | -27980.927 to 48686.136 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.501 to 1.729 | 0.519 to 1.747 | 0.992 to 1.004 | yes | n/a |
| full_ss_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.382 to 1.504 | 1.398 to 1.521 | 1.153 to 1.165 | yes | yes |
| full_ss_125_108 | 12 V/s startup | 0.96914 to 0.97188 | -172.957 to 74.908 | -172.899 to 74.966 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_108 | return from 0.60 V | n/a | 1.020 to 1.165 | 1.037 to 1.182 | 1.080 to 1.080 | yes | yes |
| full_ss_125_108 | return from trip − 50 mV | n/a | 0.976 to 1.121 | 0.993 to 1.138 | 1.080 to 1.080 | yes | n/a |
| full_ss_125_108 | 12 V/s recovery from 0.4 V | n/a | -9173.589 to 47493.473 | -9173.530 to 47493.532 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_108 | 100 µs paused startup | 0.96914 to 0.97188 | 0.755 to 1.983 | 0.773 to 2.001 | 0.981 to 0.993 | yes | n/a |
| full_ss_125_108 | 10 µs paused startup | 0.96914 to 0.97188 | 1.351 to 1.474 | 1.368 to 1.491 | 1.080 to 1.080 | yes | yes |
| full_ss_125_120 | 12 V/s startup | 0.96914 to 0.97188 | -172.957 to 74.908 | -172.899 to 74.966 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 0.991 to 1.136 | 1.007 to 1.152 | 1.200 to 1.200 | yes | n/a |
| full_ss_125_120 | return from trip − 50 mV | n/a | 0.945 to 1.090 | 0.961 to 1.106 | 1.200 to 1.200 | yes | n/a |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | n/a | -19173.590 to 47493.472 | -19173.530 to 47493.532 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_120 | 100 µs paused startup | 0.96914 to 0.97188 | 0.755 to 1.983 | 0.773 to 2.001 | 0.981 to 0.993 | yes | n/a |
| full_ss_125_120 | 10 µs paused startup | 0.96914 to 0.97188 | 1.433 to 1.556 | 1.452 to 1.574 | 1.146 to 1.158 | yes | yes |
| full_ss_125_132 | 12 V/s startup | 0.96914 to 0.97188 | -173.057 to 74.807 | -172.915 to 74.949 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_132 | return from 0.60 V | n/a | 0.977 to 1.121 | 0.993 to 1.137 | 1.320 to 1.320 | yes | n/a |
| full_ss_125_132 | return from trip − 50 mV | n/a | 0.932 to 1.077 | 0.948 to 1.093 | 1.320 to 1.320 | yes | n/a |
| full_ss_125_132 | 12 V/s recovery from 0.4 V | n/a | -29173.590 to 47493.473 | -29173.530 to 47493.532 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_132 | 100 µs paused startup | 0.96914 to 0.97188 | 0.755 to 1.983 | 0.773 to 2.001 | 0.981 to 0.993 | yes | n/a |
| full_ss_125_132 | 10 µs paused startup | 0.96914 to 0.97188 | 1.433 to 1.556 | 1.452 to 1.574 | 1.146 to 1.158 | yes | yes |
| full_sf_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -79.640 to 168.225 | -79.326 to 168.539 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_132 | return from 0.60 V | n/a | 0.984 to 1.128 | 0.995 to 1.139 | 1.320 to 1.320 | yes | n/a |
| full_sf_m40_132 | return from trip − 50 mV | n/a | 0.945 to 1.090 | 0.956 to 1.101 | 1.320 to 1.320 | yes | n/a |
| full_sf_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27932.760 to 48734.303 | -27932.745 to 48734.318 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.666 to 1.894 | 0.681 to 1.909 | 0.994 to 1.006 | yes | n/a |
| full_sf_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.454 to 1.577 | 1.467 to 1.590 | 1.162 to 1.174 | yes | yes |
| full_sf_27_108 | 12 V/s startup | 0.98008 to 0.98281 | -59.468 to 188.397 | -59.452 to 188.412 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_108 | return from 0.60 V | n/a | 1.062 to 1.207 | 1.076 to 1.221 | 1.080 to 1.080 | yes | yes |
| full_sf_27_108 | return from trip − 50 mV | n/a | 1.024 to 1.168 | 1.038 to 1.182 | 1.080 to 1.080 | yes | yes |
| full_sf_27_108 | 12 V/s recovery from 0.4 V | n/a | -8148.592 to 48518.471 | -8148.576 to 48518.486 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.576 to 1.804 | 0.591 to 1.819 | 0.990 to 1.002 | yes | n/a |
| full_sf_27_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.375 to 1.498 | 1.389 to 1.512 | 1.080 to 1.080 | yes | yes |
| full_sf_27_120 | 12 V/s startup | 0.98008 to 0.98281 | -59.488 to 188.376 | -59.473 to 188.391 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 1.018 to 1.163 | 1.031 to 1.176 | 1.200 to 1.200 | yes | yes |
| full_sf_27_120 | return from trip − 50 mV | n/a | 0.978 to 1.123 | 0.991 to 1.135 | 1.200 to 1.200 | yes | n/a |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | n/a | -18148.591 to 48518.472 | -18148.576 to 48518.487 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.576 to 1.804 | 0.591 to 1.819 | 0.990 to 1.002 | yes | n/a |
| full_sf_27_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.464 to 1.587 | 1.479 to 1.602 | 1.160 to 1.172 | yes | yes |
| full_sf_27_132 | 12 V/s startup | 0.98008 to 0.98281 | -59.460 to 188.405 | -59.445 to 188.420 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_132 | return from 0.60 V | n/a | 0.993 to 1.138 | 1.006 to 1.150 | 1.320 to 1.320 | yes | n/a |
| full_sf_27_132 | return from trip − 50 mV | n/a | 0.953 to 1.098 | 0.965 to 1.110 | 1.320 to 1.320 | yes | n/a |
| full_sf_27_132 | 12 V/s recovery from 0.4 V | n/a | -28148.592 to 48518.471 | -28148.576 to 48518.487 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.576 to 1.804 | 0.591 to 1.819 | 0.990 to 1.002 | yes | n/a |
| full_sf_27_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.464 to 1.587 | 1.479 to 1.602 | 1.160 to 1.172 | yes | yes |
| full_sf_125_108 | 12 V/s startup | 0.96914 to 0.97188 | -58.753 to 189.111 | -58.698 to 189.166 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_108 | return from 0.60 V | n/a | 1.103 to 1.248 | 1.120 to 1.264 | 1.080 to 1.080 | yes | yes |
| full_sf_125_108 | return from trip − 50 mV | n/a | 1.056 to 1.200 | 1.072 to 1.217 | 1.080 to 1.080 | yes | yes |
| full_sf_125_108 | 12 V/s recovery from 0.4 V | n/a | -9059.388 to 47607.675 | -9059.333 to 47607.730 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_108 | 100 µs paused startup | 0.96914 to 0.97188 | 0.952 to 2.180 | 0.969 to 2.197 | 0.984 to 0.996 | yes | n/a |
| full_sf_125_108 | 10 µs paused startup | 0.96914 to 0.97188 | 1.441 to 1.564 | 1.458 to 1.581 | 1.080 to 1.080 | yes | yes |
| full_sf_125_120 | 12 V/s startup | 0.96914 to 0.97188 | -58.753 to 189.111 | -58.698 to 189.166 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 1.070 to 1.215 | 1.087 to 1.232 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | return from trip − 50 mV | n/a | 1.021 to 1.165 | 1.037 to 1.182 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | n/a | -19059.388 to 47607.675 | -19059.333 to 47607.730 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_120 | 100 µs paused startup | 0.96914 to 0.97188 | 0.952 to 2.180 | 0.969 to 2.197 | 0.984 to 0.996 | yes | n/a |
| full_sf_125_120 | 10 µs paused startup | 0.96914 to 0.97188 | 1.543 to 1.666 | 1.563 to 1.686 | 1.159 to 1.171 | yes | yes |
| full_sf_125_132 | 12 V/s startup | 0.96914 to 0.97188 | -58.757 to 189.108 | -58.701 to 189.164 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_132 | return from 0.60 V | n/a | 1.052 to 1.197 | 1.070 to 1.215 | 1.320 to 1.320 | yes | yes |
| full_sf_125_132 | return from trip − 50 mV | n/a | 1.004 to 1.149 | 1.022 to 1.167 | 1.320 to 1.320 | yes | yes |
| full_sf_125_132 | 12 V/s recovery from 0.4 V | n/a | -29059.388 to 47607.675 | -29059.333 to 47607.730 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_132 | 100 µs paused startup | 0.96914 to 0.97188 | 0.952 to 2.180 | 0.969 to 2.197 | 0.984 to 0.996 | yes | n/a |
| full_sf_125_132 | 10 µs paused startup | 0.96914 to 0.97188 | 1.543 to 1.666 | 1.563 to 1.686 | 1.159 to 1.171 | yes | yes |
| full_res_bcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -83.703 to 164.162 | -83.690 to 164.175 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_108 | return from 0.60 V | n/a | 0.875 to 1.020 | 0.888 to 1.032 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_m40_108 | return from trip − 50 mV | n/a | 0.844 to 0.989 | 0.856 to 1.001 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7944.606 to 48722.457 | -7944.592 to 48722.471 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.053 to 1.176 | 1.065 to 1.188 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_m40_120 | 12 V/s startup | n/a | -17955.650 to 82064.350 | -17955.637 to 82064.363 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.838 to 0.983 | 0.849 to 0.994 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.804 to 0.949 | 0.815 to 0.959 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17944.607 to 48722.455 | -17944.594 to 48722.469 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.089 to 1.212 | 1.102 to 1.225 | 1.118 to 1.130 | yes | yes |
| full_res_bcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -84.724 to 163.141 | -84.711 to 163.154 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_132 | return from 0.60 V | n/a | 0.816 to 0.961 | 0.826 to 0.970 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | return from trip − 50 mV | n/a | 0.782 to 0.927 | 0.792 to 0.937 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27944.607 to 48722.456 | -27944.594 to 48722.469 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.089 to 1.212 | 1.102 to 1.225 | 1.118 to 1.130 | yes | yes |
| full_res_bcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -70.680 to 177.185 | -70.657 to 177.207 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_108 | return from 0.60 V | n/a | 0.873 to 1.018 | 0.885 to 1.030 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_27_108 | return from trip − 50 mV | n/a | 0.841 to 0.986 | 0.854 to 0.999 | 1.080 to 1.080 | yes | no |
| full_res_bcs_27_108 | 12 V/s recovery from 0.4 V | n/a | -8387.702 to 48279.360 | -8387.681 to 48279.382 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.219 to 1.447 | 0.233 to 1.461 | 0.983 to 0.995 | yes | n/a |
| full_res_bcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.057 to 1.180 | 1.070 to 1.193 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -70.680 to 177.185 | -70.657 to 177.207 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_120 | return from 0.60 V | n/a | 0.842 to 0.986 | 0.853 to 0.998 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | return from trip − 50 mV | n/a | 0.807 to 0.952 | 0.819 to 0.964 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | 12 V/s recovery from 0.4 V | n/a | -18387.706 to 48279.356 | -18387.685 to 48279.378 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.219 to 1.447 | 0.233 to 1.461 | 0.983 to 0.995 | yes | n/a |
| full_res_bcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.091 to 1.214 | 1.104 to 1.227 | 1.113 to 1.125 | yes | yes |
| full_res_bcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -70.677 to 177.187 | -70.656 to 177.208 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_132 | return from 0.60 V | n/a | 0.824 to 0.968 | 0.835 to 0.979 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | return from trip − 50 mV | n/a | 0.790 to 0.935 | 0.801 to 0.946 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | 12 V/s recovery from 0.4 V | n/a | -28387.706 to 48279.357 | -28387.684 to 48279.379 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.219 to 1.447 | 0.233 to 1.461 | 0.983 to 0.995 | yes | n/a |
| full_res_bcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.091 to 1.214 | 1.104 to 1.227 | 1.113 to 1.125 | yes | yes |
| full_res_bcs_125_108 | 12 V/s startup | 0.95000 to 0.95273 | -59.584 to 188.281 | -59.382 to 188.483 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_108 | return from 0.60 V | n/a | 0.904 to 1.049 | 0.920 to 1.065 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_125_108 | return from trip − 50 mV | n/a | 0.858 to 1.003 | 0.874 to 1.018 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_125_108 | 12 V/s recovery from 0.4 V | n/a | -10655.197 to 46011.865 | -10655.072 to 46011.991 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_108 | 100 µs paused startup | 0.95000 to 0.95273 | 0.607 to 1.835 | 0.623 to 1.851 | 0.960 to 0.972 | yes | n/a |
| full_res_bcs_125_108 | 10 µs paused startup | 0.95000 to 0.95273 | 1.137 to 1.260 | 1.152 to 1.275 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_125_120 | 12 V/s startup | 0.95000 to 0.95273 | -59.584 to 188.281 | -59.382 to 188.483 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_120 | return from 0.60 V | n/a | 0.882 to 1.027 | 0.898 to 1.043 | 1.200 to 1.200 | yes | n/a |
| full_res_bcs_125_120 | return from trip − 50 mV | n/a | 0.836 to 0.981 | 0.852 to 0.996 | 1.200 to 1.200 | yes | no |
| full_res_bcs_125_120 | 12 V/s recovery from 0.4 V | n/a | -20655.197 to 46011.865 | -20655.072 to 46011.991 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_120 | 100 µs paused startup | 0.95000 to 0.95273 | 0.607 to 1.835 | 0.623 to 1.851 | 0.960 to 0.972 | yes | n/a |
| full_res_bcs_125_120 | 10 µs paused startup | 0.95000 to 0.95273 | 1.154 to 1.276 | 1.171 to 1.294 | 1.093 to 1.105 | yes | yes |
| full_res_bcs_125_132 | 12 V/s startup | 0.95000 to 0.95273 | -59.529 to 188.335 | -59.405 to 188.460 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_132 | return from 0.60 V | n/a | 0.871 to 1.016 | 0.888 to 1.033 | 1.320 to 1.320 | yes | n/a |
| full_res_bcs_125_132 | return from trip − 50 mV | n/a | 0.827 to 0.972 | 0.844 to 0.989 | 1.320 to 1.320 | yes | no |
| full_res_bcs_125_132 | 12 V/s recovery from 0.4 V | n/a | -30655.197 to 46011.865 | -30655.072 to 46011.991 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_132 | 100 µs paused startup | 0.95000 to 0.95273 | 0.607 to 1.835 | 0.623 to 1.851 | 0.960 to 0.972 | yes | n/a |
| full_res_bcs_125_132 | 10 µs paused startup | 0.95000 to 0.95273 | 1.154 to 1.276 | 1.171 to 1.294 | 1.093 to 1.105 | yes | yes |

## Aborted analyses inside completed units

These units finished their deck, but ngspice aborted an analysis in each. The measurements that analysis owed are `n/a` above and are never counted as within. The bisected rising trip needs its 1.30 V search endpoint; without it the sweep crossing `Vrise on the 12 V/s ramp` is the only rising trip measured.

- `full_res_bcs_m40_120`: doAnalyses: TRAN:  Timestep too small; time = 0.0820445, timestep = 2.5e-17: trouble with node "xdut.vsense" | tran simulation(s) aborted
- `full_ss_m40_108`: doAnalyses: TRAN:  Timestep too small; time = 0.0822345, timestep = 2.5e-17: trouble with node "xdut.vsense" | tran simulation(s) aborted
- `full_ss_m40_132`: doAnalyses: TRAN:  Timestep too small; time = 0.0822346, timestep = 2.5e-17: trouble with node "xdut.vsense" | tran simulation(s) aborted

## Ran without finishing

These units have a failed, incomplete or unverified report entry. Their output is kept in the bundle and is **not** read as a result in any table above.

- error (engine_exit, engine_output_tail): 2 unit(s): `full_sf_m40_108`, `full_sf_m40_120`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-first-fleet-slices/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-first-fleet-slices/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
