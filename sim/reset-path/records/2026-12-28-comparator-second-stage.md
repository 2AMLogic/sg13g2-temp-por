# Record 2026-12-28-comparator-second-stage: por_reset reset-path characterization

> **PARTIAL RECORD: 73 of 165 units have results.**

Issue #82, the CSN/CSP comparator: the 33 full points and the 33 nohys controls at 1.20 V, and the five 125 °C points with the smallest margin to rows 2 and 3 (ff, bcs, fs, res_wcs, tt) at 1.08 and 1.32 V. Five slices carrying eight of those ten units were refused batch_no_capacity through 600 s capacity waits and are listed below; the nocap control and the other supplies were not run. Earlier records stay unchanged.

- `full/05` submission (6 units: `full_tt_125_108`, `full_tt_125_132`, `full_ss_125_108`, `full_ss_125_132`, `full_ff_27_108`, `full_ff_27_132`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-comparator-second-stage/full-05-stderr.log.gz`.
- `full/06` submission (7 units: `full_ff_125_108`, `full_ff_125_132`, `full_sf_125_108`, `full_sf_125_132`, `full_fs_125_108`, `full_fs_125_132`, `full_res_bcs_125_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-28-comparator-second-stage/full-06-stderr.log.gz`.
- `full/08` submission (4 units: `full_tt_125_108`, `full_tt_125_132`, `full_ff_125_108`, `full_ff_125_132`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-comparator-second-stage/full-08-stderr.log.gz`.
- `full/09` submission (4 units: `full_fs_125_108`, `full_fs_125_132`, `full_res_wcs_125_108`, `full_res_wcs_125_132`): batch_no_capacity (5 launch attempts). Diagnostic in `2026-12-28-comparator-second-stage/full-09-stderr.log.gz`.
- `full/10` submission (4 units: `full_tt_125_108`, `full_tt_125_132`, `full_ff_125_108`, `full_ff_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-28-comparator-second-stage/full-10-stderr.log.gz`.
- `full/11` submission (4 units: `full_fs_125_108`, `full_fs_125_132`, `full_res_wcs_125_108`, `full_res_wcs_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-28-comparator-second-stage/full-11-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `be87c9457540d48b04e428d10af503d24d511d6ecafbac2f33275e51fd99333f`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch), nohys (batch)
- Job `full/00`: klt-sim-61558b7c18da, m6i.4xlarge, pool of 8, 1863 s.
- Job `full/01`: klt-sim-0204cf3fbbcc, m6i.4xlarge, pool of 8, 1868 s.
- Job `full/02`: klt-sim-5d99e3b6ebab, m6i.4xlarge, pool of 8, 1897 s.
- Job `full/03`: klt-sim-686efa393cd1, m6i.4xlarge, pool of 8, 1852 s.
- Job `full/04`: klt-sim-8f13f50fcc49, m6i.4xlarge, pool of 8, 1876 s.
- Job `full/07`: klt-sim-5ea7683330be, m6i.4xlarge, pool of 8, 2131 s.
- Job `nohys/00`: klt-sim-ffcd8bb02b1a, m6i.4xlarge, pool of 8, 38 s.
- Job `nohys/01`: klt-sim-819dce615bdf, m6i.4xlarge, pool of 8, 22 s.
- Job `nohys/02`: klt-sim-ef220aaf588a, m6i.4xlarge, pool of 8, 18 s.
- Job `nohys/03`: klt-sim-b7eaee9aeba9, m6i.4xlarge, pool of 8, 17 s.
- Job `nohys/04`: klt-sim-270b731bb59e, m6i.4xlarge, pool of 8, 19 s.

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
| Bisected rising trip, 0.92 to 1.06 V | 40 | 0 | 0 | 59 |
| Rising trip, 100 µs paused startup | 40 | 0 | 0 | 59 |
| Rising trip, 10 µs paused startup | 40 | 0 | 0 | 59 |
| Row 3, one release and one assertion on the quasi-static sweep | 40 | 0 | 0 | 59 |
| Paired hysteresis, 50 to 150 mV | 40 | 0 | 0 | 59 |
| 4a, high through the 1 µs dip and 10 µs recovery | 11 | 29 | 0 | 59 |
| 4b, 3 µs fault at 0.60 V | 31 | 9 | 0 | 59 |
| 4b, 3 µs fault at falling trip − 50 mV | 39 | 0 | 1 | 59 |
| 4c, step to 0.4 V | 3 | 37 | 0 | 59 |
| 4c, cold 100 µs ramp | 40 | 0 | 0 | 59 |
| 4c, cold 10 µs ramp | 38 | 2 | 0 | 59 |
| Released high without pull-up | 40 | 0 | 0 | 59 |
| 4d, 12 V/s startup | 0 | 0 | 40 | 59 |
| 4d, return from 0.60 V | 10 | 1 | 29 | 59 |
| 4d, return from trip − 50 mV | 9 | 5 | 26 | 59 |
| 4d, 12 V/s recovery from 0.4 V | 39 | 0 | 1 | 59 |
| 4d, 100 µs paused startup | 8 | 0 | 32 | 59 |
| 4d, 10 µs paused startup | 40 | 0 | 0 | 59 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91313 | 76.51 | n/a | 0.913 | 7.720 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ss_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90083 | 88.82 | n/a | 0.901 | 6.100 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90162 | 88.03 | n/a | 0.902 | 6.102 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90666 | 82.99 | n/a | 0.907 | 6.394 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90112 | 88.53 | n/a | 0.901 | 6.533 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90349 | 86.16 | n/a | 0.903 | 6.687 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.92735 | 62.30 | n/a | 0.927 | 11.316 | 0.000 / 1.298 | 2 / 2 | yes |
| full_sf_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90088 | 88.77 | n/a | 0.901 | 6.215 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90148 | 88.17 | n/a | 0.901 | 6.225 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90806 | 81.59 | n/a | 0.908 | 6.871 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90217 | 87.48 | n/a | 0.902 | 6.423 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90534 | 84.31 | n/a | 0.905 | 6.491 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.92143 | 68.21 | n/a | 0.921 | 8.988 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90093 | 88.72 | n/a | 0.901 | 6.942 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.44 | n/a | 0.902 | 6.967 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91258 | 77.07 | n/a | 0.913 | 8.329 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.91259 | 77.05 | n/a | 0.913 | 9.249 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90090 | 88.75 | n/a | 0.901 | 5.811 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 5.844 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91350 | 76.15 | n/a | 0.913 | 7.214 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91313 | 76.51 | n/a | 0.913 | 7.720 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91313 | 76.51 | n/a | 0.913 | 7.720 | 0.000 / 1.299 | 2 / 2 | yes |
| full_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90108 | 88.57 | n/a | 0.901 | 7.174 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90345 | 86.20 | n/a | 0.903 | 6.425 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90349 | 86.16 | n/a | 0.903 | 7.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90354 | 86.11 | n/a | 0.904 | 8.239 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.92584 | 63.81 | n/a | 0.926 | 10.837 | 0.000 / 1.298 | 2 / 2 | yes |
| full_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.92584 | 63.81 | n/a | 0.926 | 11.947 | 0.000 / 1.298 | 2 / 2 | yes |
| full_bcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.92584 | 63.81 | n/a | 0.926 | 13.072 | 0.000 / 1.298 | 2 / 2 | yes |
| full_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90081 | 88.84 | n/a | 0.901 | 5.607 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90160 | 88.05 | n/a | 0.902 | 5.612 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.90676 | 82.89 | n/a | 0.907 | 5.206 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 5.907 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.90678 | 82.87 | n/a | 0.907 | 6.624 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.60 | yes | 0.990 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 6.725 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99047 | -0.82 | yes | 0.990 | 8.092 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_ss_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99025 | -0.60 | yes | 0.990 | 6.454 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ss_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 6.474 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ss_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99048 | -0.83 | yes | 0.990 | 6.780 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.59 | yes | 0.990 | 6.890 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99033 | -0.68 | yes | 0.990 | 7.059 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99046 | -0.81 | yes | 0.990 | 11.646 | 0.000 / 1.298 | 2 / 2 | yes |
| nohys_sf_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.59 | yes | 0.990 | 6.570 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_sf_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99032 | -0.67 | yes | 0.990 | 6.597 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_sf_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99040 | -0.75 | yes | 0.990 | 7.252 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99025 | -0.60 | yes | 0.990 | 6.780 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 6.864 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99051 | -0.86 | yes | 0.990 | 9.346 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_res_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99025 | -0.60 | yes | 0.990 | 7.343 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 7.387 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99047 | -0.82 | yes | 0.990 | 8.749 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_res_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.60 | yes | 0.990 | 6.130 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99035 | -0.71 | yes | 0.990 | 6.179 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99047 | -0.82 | yes | 0.990 | 7.548 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_hbt_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.60 | yes | 0.990 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 6.725 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99047 | -0.82 | yes | 0.990 | 8.092 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_hbt_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.60 | yes | 0.990 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 6.725 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99047 | -0.82 | yes | 0.990 | 8.092 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99024 | -0.59 | yes | 0.990 | 7.577 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99034 | -0.69 | yes | 0.990 | 7.742 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99045 | -0.80 | yes | 0.990 | 12.324 | 0.000 / 1.298 | 2 / 2 | yes |
| nohys_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.99025 | -0.60 | yes | 0.990 | 5.925 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.99036 | -0.71 | yes | 0.990 | 5.946 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.99048 | -0.83 | yes | 0.990 | 6.254 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_120 | 0.00015 | 0.00216 | -0.600 | no |
| full_tt_27_120 | 0.00208 | 0.00289 | -0.598 | no |
| full_tt_125_120 | 0.00076 | 0.00426 | -0.599 | no |
| full_ss_m40_120 | 0.00011 | 0.00230 | -0.600 | no |
| full_ss_27_120 | 0.00117 | 0.00308 | -0.599 | no |
| full_ss_125_120 | 0.00094 | 0.00455 | -0.599 | no |
| full_ff_m40_120 | 0.00056 | 0.00209 | -0.599 | no |
| full_ff_27_120 | 0.00238 | 0.00278 | -0.598 | no |
| full_ff_125_120 | 0.00047 | 0.00407 | -0.600 | no |
| full_sf_m40_120 | 0.00007 | 0.00221 | -0.600 | no |
| full_sf_27_120 | 0.00008 | 0.00296 | -0.600 | no |
| full_sf_125_120 | 0.00011 | 0.00438 | -0.600 | no |
| full_fs_m40_120 | 0.60000 | 0.00214 | 0.289 | yes |
| full_fs_27_120 | 0.59993 | 0.00285 | 0.289 | yes |
| full_fs_125_120 | 0.59738 | 0.00417 | 0.286 | yes |
| full_res_bcs_m40_120 | 0.00006 | 0.00206 | -0.600 | no |
| full_res_bcs_27_120 | 0.00007 | 0.00276 | -0.600 | no |
| full_res_bcs_125_120 | 0.00010 | 0.00408 | -0.600 | no |
| full_res_bcs_125_132 | 0.00010 | 0.00412 | -0.660 | no |
| full_res_wcs_m40_120 | 0.60000 | 0.00220 | 0.290 | yes |
| full_res_wcs_27_120 | 0.59997 | 0.00294 | 0.290 | yes |
| full_res_wcs_125_120 | 0.59876 | 0.00433 | 0.289 | yes |
| full_hbt_bcs_m40_120 | 0.00015 | 0.00216 | -0.600 | no |
| full_hbt_bcs_27_120 | 0.00208 | 0.00289 | -0.598 | no |
| full_hbt_bcs_125_120 | 0.00076 | 0.00426 | -0.599 | no |
| full_hbt_wcs_m40_120 | 0.00015 | 0.00216 | -0.600 | no |
| full_hbt_wcs_27_120 | 0.00208 | 0.00289 | -0.598 | no |
| full_hbt_wcs_125_120 | 0.00076 | 0.00426 | -0.599 | no |
| full_bcs_m40_120 | 0.00006 | 0.00199 | -0.600 | no |
| full_bcs_27_108 | 0.00008 | 0.00261 | -0.540 | no |
| full_bcs_27_120 | 0.00008 | 0.00265 | -0.600 | no |
| full_bcs_27_132 | 0.00008 | 0.00263 | -0.660 | no |
| full_bcs_125_108 | 0.00010 | 0.00383 | -0.540 | no |
| full_bcs_125_120 | 0.00010 | 0.00389 | -0.600 | no |
| full_bcs_125_132 | 0.00010 | 0.00396 | -0.660 | no |
| full_wcs_m40_120 | 0.60000 | 0.00234 | 0.287 | yes |
| full_wcs_27_120 | 0.60000 | 0.00314 | 0.287 | yes |
| full_wcs_125_108 | 0.59972 | 0.00472 | 0.290 | yes |
| full_wcs_125_120 | 0.59972 | 0.00462 | 0.287 | yes |
| full_wcs_125_132 | 0.59972 | 0.00463 | 0.285 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_tt_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.916 | 2.843 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.85091 | 0.00007 | 1.950 | 1.825 | no | yes |
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.741 | 2.669 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.85218 | 0.00008 | 1.975 | 1.850 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.660 | 2.590 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.86313 | 0.00010 | 1.966 | 1.841 | no | yes |
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_ss_m40_120 | trip − 50 mV | 0.85083 | 0.00008 | 1.996 | 1.871 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00018 | 2.960 | 2.888 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.85162 | 0.00009 | 1.997 | 1.872 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.00017 | 2.731 | 2.659 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.85666 | 0.00011 | 1.997 | 1.872 | no | yes |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00010 | 2.670 | 2.597 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.85112 | 0.00007 | 1.932 | 1.807 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.632 | 2.560 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.85349 | 0.00007 | 1.959 | 1.834 | no | yes |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00012 | 2.600 | 2.532 | no | yes |
| full_ff_125_120 | trip − 50 mV | 0.87735 | 0.00009 | 1.906 | 1.781 | no | yes |
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00016 | 2.752 | 2.680 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.85088 | 0.00008 | 1.848 | 1.723 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00015 | 2.584 | 2.512 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.85148 | 0.00008 | 1.870 | 1.745 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 2.504 | 2.433 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.85806 | 0.00010 | 1.868 | 1.743 | no | yes |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.02369 | 3.088 | 3.016 | no | no |
| full_fs_m40_120 | trip − 50 mV | 0.85217 | 0.00007 | 2.051 | 1.926 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 2.907 | 2.835 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.85534 | 0.00008 | 2.076 | 1.951 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.823 | 2.755 | no | yes |
| full_fs_125_120 | trip − 50 mV | 0.87143 | 0.00010 | 2.055 | 1.930 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.440 | 2.368 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.85093 | 0.00007 | 1.630 | 1.505 | no | yes |
| full_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.287 | 2.215 | no | yes |
| full_res_bcs_27_120 | trip − 50 mV | 0.85220 | 0.00008 | 1.649 | 1.524 | no | yes |
| full_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.211 | 2.140 | no | yes |
| full_res_bcs_125_120 | trip − 50 mV | 0.86258 | 0.00010 | 1.643 | 1.518 | no | yes |
| full_res_bcs_125_132 | 0.60 V | 0.60000 | 0.00013 | 2.343 | 2.263 | no | yes |
| full_res_bcs_125_132 | trip − 50 mV | 0.86259 | 0.00010 | 1.775 | 1.650 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_res_wcs_m40_120 | trip − 50 mV | 0.85090 | 0.00007 | 2.302 | 2.177 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.59167 | n/a | n/a | n/a | no |
| full_res_wcs_27_120 | trip − 50 mV | 0.85219 | 0.00008 | 2.332 | 2.207 | no | yes |
| full_res_wcs_125_120 | 0.60 V | 0.60000 | 0.38571 | n/a | n/a | n/a | no |
| full_res_wcs_125_120 | trip − 50 mV | 0.86350 | 0.00010 | 2.320 | 2.195 | no | yes |
| full_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.916 | 2.843 | no | yes |
| full_hbt_bcs_m40_120 | trip − 50 mV | 0.85091 | 0.00007 | 1.950 | 1.825 | no | yes |
| full_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.741 | 2.669 | no | yes |
| full_hbt_bcs_27_120 | trip − 50 mV | 0.85218 | 0.00008 | 1.975 | 1.850 | no | yes |
| full_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.660 | 2.590 | no | yes |
| full_hbt_bcs_125_120 | trip − 50 mV | 0.86313 | 0.00010 | 1.966 | 1.841 | no | yes |
| full_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.916 | 2.843 | no | yes |
| full_hbt_wcs_m40_120 | trip − 50 mV | 0.85091 | 0.00007 | 1.950 | 1.825 | no | yes |
| full_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.741 | 2.669 | no | yes |
| full_hbt_wcs_27_120 | trip − 50 mV | 0.85218 | 0.00008 | 1.975 | 1.850 | no | yes |
| full_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.660 | 2.590 | no | yes |
| full_hbt_wcs_125_120 | trip − 50 mV | 0.86313 | 0.00010 | 1.966 | 1.841 | no | yes |
| full_bcs_m40_120 | 0.60 V | 0.60000 | 0.00010 | 2.223 | 2.151 | no | yes |
| full_bcs_m40_120 | trip − 50 mV | 0.85108 | 0.00007 | 1.612 | 1.487 | no | yes |
| full_bcs_27_108 | 0.60 V | 0.60000 | 0.00010 | 2.040 | 1.981 | no | yes |
| full_bcs_27_108 | trip − 50 mV | 0.85345 | 0.00007 | 1.488 | 1.363 | no | yes |
| full_bcs_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.186 | 2.114 | no | yes |
| full_bcs_27_120 | trip − 50 mV | 0.85349 | 0.00007 | 1.634 | 1.509 | no | yes |
| full_bcs_27_132 | 0.60 V | 0.60000 | 0.00010 | 2.315 | 2.234 | no | yes |
| full_bcs_27_132 | trip − 50 mV | 0.85354 | 0.00007 | 1.763 | 1.638 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00011 | 2.002 | 1.949 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.87584 | 0.00009 | 1.445 | 1.320 | no | yes |
| full_bcs_125_120 | 0.60 V | 0.60000 | 0.00011 | 2.155 | 2.088 | no | yes |
| full_bcs_125_120 | trip − 50 mV | 0.87584 | 0.00009 | 1.595 | 1.470 | no | yes |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00011 | 2.288 | 2.211 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.87584 | 0.00009 | 1.726 | 1.601 | no | yes |
| full_wcs_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_120 | trip − 50 mV | 0.85081 | 0.00008 | 2.349 | 2.224 | no | yes |
| full_wcs_27_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_27_120 | trip − 50 mV | 0.85160 | 0.00009 | 2.354 | n/a | no | n/a |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.00025 | 3.011 | 2.953 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.85676 | 0.00011 | 2.137 | 2.012 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.57277 | n/a | n/a | n/a | no |
| full_wcs_125_120 | trip − 50 mV | 0.85664 | 0.00011 | 2.355 | 2.230 | no | yes |
| full_wcs_125_132 | 0.60 V | 0.60000 | 0.59911 | n/a | n/a | n/a | no |
| full_wcs_125_132 | trip − 50 mV | 0.85678 | 0.00011 | 2.549 | 2.424 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.925 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.422 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.00028 | 0.00028 | 0.39581 | 3.653 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_120 | 0.00337 | 0.27810 | 0.40018 | 44.697 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.00115 | 0.00120 | 0.40007 | 6.547 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.00048 | 0.00048 | 0.39893 | 4.025 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00036 | 0.00036 | 0.40004 | 4.402 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00025 | 0.00025 | 0.39959 | 3.777 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00019 | 0.00019 | 0.38802 | 3.458 | 1.19794 / 0.00000 / 1.19794 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_120 | 0.00155 | 0.00160 | 0.40052 | 5.834 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.00070 | 0.00071 | 0.40000 | 4.203 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.00036 | 0.00036 | 0.39786 | 3.432 | 1.19974 / 0.00000 / 1.19974 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00054 | 0.00631 | 0.39998 | 38.362 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00033 | 0.00034 | 0.39952 | 4.796 | 1.19997 / 0.00000 / 1.19997 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.00022 | 0.00023 | 0.39096 | 3.901 | 1.19878 / 0.00000 / 1.19878 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00090 | 0.40033 | 5.111 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_120 | 0.00047 | 0.00047 | 0.39980 | 3.741 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_120 | 0.00028 | 0.00028 | 0.27809 | 3.042 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_132 | 0.00028 | 0.00028 | 0.37467 | 3.169 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00086 | 0.00090 | 0.40025 | 6.806 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 5.161 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_120 | 0.00028 | 0.00028 | 0.39660 | 4.320 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.925 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.422 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_120 | 0.00028 | 0.00028 | 0.39581 | 3.653 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.925 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.422 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_120 | 0.00028 | 0.00028 | 0.39581 | 3.653 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_120 | 0.00036 | 0.00036 | 0.40006 | 3.700 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_108 | 0.00025 | 0.00025 | 0.24756 | 3.023 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_120 | 0.00025 | 0.00025 | 0.38262 | 3.155 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_132 | 0.00025 | 0.00025 | 0.39731 | 3.276 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00019 | 0.00019 | 0.00021 | 2.723 | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_120 | 0.00019 | 0.00019 | 0.00042 | 2.863 | 1.19794 / 0.00000 / 1.19794 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00019 | 0.00019 | 0.16695 | 2.987 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_120 | 0.00337 | 0.27800 | 0.40018 | 52.718 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_120 | 0.00115 | 0.00120 | 0.40005 | 7.367 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.00048 | 0.00048 | 0.39900 | 4.495 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.00048 | 0.00048 | 0.39902 | 4.712 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_132 | 0.00048 | 0.00048 | 0.39902 | 4.913 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -86.253 to 161.612 | -86.238 to 161.627 | 0.990 to 0.990 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 0.975 to 1.120 | 0.987 to 1.131 | 1.200 to 1.200 | yes | n/a |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 0.936 to 1.081 | 0.947 to 1.092 | 1.200 to 1.200 | yes | n/a |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.988 to 3.898 | 3.003 to 3.913 | 0.990 to 0.990 | yes | yes |
| full_tt_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.893 to 2.121 | 0.908 to 2.136 | 1.002 to 1.014 | yes | n/a |
| full_tt_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.396 to 1.518 | 1.409 to 1.532 | 1.160 to 1.172 | yes | yes |
| full_tt_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -80.309 to 167.555 | -80.294 to 167.570 | 0.990 to 0.990 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.979 to 1.124 | 0.992 to 1.137 | 1.200 to 1.200 | yes | n/a |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.938 to 1.082 | 0.950 to 1.095 | 1.200 to 1.200 | yes | n/a |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 2.706 to 3.616 | 2.721 to 3.631 | 0.990 to 0.990 | yes | yes |
| full_tt_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.913 to 2.141 | 0.928 to 2.156 | 1.002 to 1.014 | yes | n/a |
| full_tt_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.411 to 1.533 | 1.425 to 1.548 | 1.162 to 1.174 | yes | yes |
| full_tt_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.999 to 183.865 | -63.977 to 183.888 | 0.990 to 0.990 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 1.032 to 1.177 | 1.050 to 1.195 | 1.200 to 1.200 | yes | yes |
| full_tt_125_120 | return from trip − 50 mV | n/a | 0.984 to 1.129 | 1.002 to 1.147 | 1.200 to 1.200 | yes | n/a |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 2.062 to 2.972 | 2.084 to 2.994 | 0.990 to 0.990 | yes | yes |
| full_tt_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.992 to 2.219 | 1.009 to 2.237 | 1.003 to 1.015 | yes | n/a |
| full_tt_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.498 to 1.621 | 1.519 to 1.642 | 1.173 to 1.185 | yes | yes |
| full_ss_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -89.757 to 158.107 | -89.739 to 158.125 | 0.990 to 0.990 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 1.003 to 1.148 | 1.017 to 1.162 | 1.200 to 1.200 | yes | n/a |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 0.967 to 1.112 | 0.981 to 1.125 | 1.200 to 1.200 | yes | n/a |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9900223 to 0.9900330 | 3.670 to 4.580 | 3.687 to 4.597 | 0.990 to 0.990 | yes | yes |
| full_ss_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.942 to 2.170 | 0.959 to 2.187 | 1.003 to 1.015 | yes | n/a |
| full_ss_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.434 to 1.557 | 1.450 to 1.573 | 1.165 to 1.177 | yes | yes |
| full_ss_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -83.699 to 164.166 | -83.681 to 164.184 | 0.990 to 0.990 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 1.002 to 1.147 | 1.016 to 1.161 | 1.200 to 1.200 | yes | yes |
| full_ss_27_120 | return from trip − 50 mV | n/a | 0.963 to 1.108 | 0.978 to 1.122 | 1.200 to 1.200 | yes | n/a |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 3.110 to 4.020 | 3.128 to 4.038 | 0.990 to 0.990 | yes | yes |
| full_ss_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.676 to 1.904 | 0.694 to 1.922 | 0.999 to 1.011 | yes | n/a |
| full_ss_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.443 to 1.566 | 1.459 to 1.582 | 1.166 to 1.178 | yes | yes |
| full_ss_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -67.986 to 179.878 | -67.969 to 179.896 | 0.990 to 0.990 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 1.042 to 1.187 | 1.058 to 1.203 | 1.200 to 1.200 | yes | yes |
| full_ss_125_120 | return from trip − 50 mV | n/a | 0.998 to 1.143 | 1.014 to 1.159 | 1.200 to 1.200 | yes | n/a |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9902786 to 0.9902893 | 2.550 to 3.460 | 2.569 to 3.478 | 0.990 to 0.990 | yes | yes |
| full_ss_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.799 to 2.026 | 0.817 to 2.044 | 1.001 to 1.013 | yes | n/a |
| full_ss_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.514 to 1.637 | 1.532 to 1.655 | 1.175 to 1.187 | yes | yes |
| full_ff_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -82.560 to 165.304 | -82.548 to 165.317 | 0.990 to 0.990 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 0.953 to 1.098 | 0.964 to 1.108 | 1.200 to 1.200 | yes | n/a |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 0.911 to 1.056 | 0.922 to 1.067 | 1.200 to 1.200 | yes | n/a |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 3.090 to 4.000 | 3.103 to 4.012 | 0.990 to 0.990 | yes | yes |
| full_ff_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.858 to 2.086 | 0.870 to 2.098 | 1.001 to 1.013 | yes | n/a |
| full_ff_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.366 to 1.489 | 1.378 to 1.501 | 1.156 to 1.168 | yes | yes |
| full_ff_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -75.498 to 172.367 | -75.483 to 172.381 | 0.990 to 0.990 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 0.965 to 1.109 | 0.977 to 1.122 | 1.200 to 1.200 | yes | n/a |
| full_ff_27_120 | return from trip − 50 mV | n/a | 0.921 to 1.066 | 0.934 to 1.079 | 1.200 to 1.200 | yes | n/a |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9901932 to 0.9902039 | 2.135 to 3.045 | 2.150 to 3.060 | 0.990 to 0.990 | yes | yes |
| full_ff_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.885 to 2.113 | 0.898 to 2.126 | 1.002 to 1.014 | yes | n/a |
| full_ff_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.391 to 1.513 | 1.405 to 1.527 | 1.160 to 1.172 | yes | yes |
| full_ff_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -62.311 to 185.554 | -62.276 to 185.588 | 0.990 to 0.991 | yes | n/a |
| full_ff_125_120 | return from 0.60 V | n/a | 1.039 to 1.184 | 1.065 to 1.209 | 1.200 to 1.200 | yes | yes |
| full_ff_125_120 | return from trip − 50 mV | n/a | 0.985 to 1.130 | 1.011 to 1.156 | 1.200 to 1.200 | yes | n/a |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9903534 to 0.9903641 | 1.970 to 2.880 | 2.004 to 2.914 | 0.990 to 0.990 | yes | yes |
| full_ff_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.981 to 2.209 | 1.003 to 2.231 | 1.003 to 1.015 | yes | n/a |
| full_ff_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.505 to 1.627 | 1.535 to 1.658 | 1.175 to 1.187 | yes | yes |
| full_sf_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -87.021 to 160.844 | -87.006 to 160.859 | 0.990 to 0.990 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 1.060 to 1.205 | 1.072 to 1.217 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 1.021 to 1.166 | 1.033 to 1.178 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 3.046 to 3.956 | 3.061 to 3.971 | 0.990 to 0.990 | yes | yes |
| full_sf_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.993 to 2.221 | 1.008 to 2.236 | 1.003 to 1.015 | yes | n/a |
| full_sf_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.505 to 1.628 | 1.518 to 1.641 | 1.173 to 1.185 | yes | yes |
| full_sf_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -80.184 to 167.681 | -80.168 to 167.696 | 0.990 to 0.990 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 1.067 to 1.212 | 1.080 to 1.224 | 1.200 to 1.200 | yes | yes |
| full_sf_27_120 | return from trip − 50 mV | n/a | 1.026 to 1.171 | 1.039 to 1.184 | 1.200 to 1.200 | yes | yes |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9901184 to 0.9901291 | 3.692 to 4.601 | 3.707 to 4.617 | 0.990 to 0.990 | yes | yes |
| full_sf_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.745 to 1.972 | 0.760 to 1.987 | 1.000 to 1.012 | yes | n/a |
| full_sf_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.525 to 1.648 | 1.539 to 1.662 | 1.176 to 1.188 | yes | yes |
| full_sf_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -66.770 to 181.095 | -66.748 to 181.116 | 0.990 to 0.990 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 1.126 to 1.270 | 1.142 to 1.287 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | return from trip − 50 mV | n/a | 1.080 to 1.225 | 1.097 to 1.242 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.959 to 2.869 | 1.980 to 2.890 | 0.990 to 0.990 | yes | yes |
| full_sf_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.951 to 2.178 | 0.967 to 2.195 | 1.003 to 1.015 | yes | n/a |
| full_sf_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.622 to 1.745 | 1.642 to 1.765 | 1.188 to 1.200 | yes | yes |
| full_fs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -92.072 to 155.792 | -91.756 to 156.108 | 0.990 to 0.990 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 0.896 to 1.041 | 0.908 to 1.053 | 1.200 to 1.200 | yes | n/a |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 0.857 to 1.002 | 0.869 to 1.014 | 1.200 to 1.200 | yes | n/a |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 3.095 to 4.005 | 3.109 to 4.019 | 0.990 to 0.990 | yes | yes |
| full_fs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.335 to 1.563 | 0.349 to 1.577 | 0.995 to 1.007 | yes | n/a |
| full_fs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.293 to 1.416 | 1.306 to 1.429 | 1.148 to 1.160 | yes | yes |
| full_fs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -76.069 to 171.796 | -76.054 to 171.810 | 0.990 to 0.990 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 0.899 to 1.044 | 0.911 to 1.056 | 1.200 to 1.200 | yes | n/a |
| full_fs_27_120 | return from trip − 50 mV | n/a | 0.856 to 1.001 | 0.869 to 1.014 | 1.200 to 1.200 | yes | n/a |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 2.465 to 3.375 | 2.480 to 3.390 | 0.990 to 0.990 | yes | yes |
| full_fs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.818 to 2.046 | 0.832 to 2.060 | 1.001 to 1.013 | yes | n/a |
| full_fs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.305 to 1.428 | 1.319 to 1.442 | 1.149 to 1.161 | yes | yes |
| full_fs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -57.594 to 190.271 | -57.568 to 190.296 | 0.990 to 0.991 | yes | n/a |
| full_fs_125_120 | return from 0.60 V | n/a | 0.948 to 1.093 | 0.968 to 1.112 | 1.200 to 1.200 | yes | n/a |
| full_fs_125_120 | return from trip − 50 mV | n/a | 0.896 to 1.041 | 0.916 to 1.061 | 1.200 to 1.200 | yes | n/a |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9904068 to 0.9904175 | 2.240 to 3.150 | 2.265 to 3.175 | 0.990 to 0.990 | yes | yes |
| full_fs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.894 to 2.122 | 0.913 to 2.140 | 1.002 to 1.014 | yes | n/a |
| full_fs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.385 to 1.507 | 1.407 to 1.530 | 1.160 to 1.172 | yes | yes |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.339 | -93.687 to 154.178 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.878 to 1.022 | 0.888 to 1.033 | 1.200 to 1.200 | yes | n/a |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.843 to 0.988 | 0.854 to 0.999 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.854 to 3.764 | 2.868 to 3.778 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.387 to 1.615 | 0.401 to 1.629 | 0.996 to 1.008 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.142 to 1.264 | 1.154 to 1.277 | 1.129 to 1.141 | yes | yes |
| full_res_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -79.892 to 167.973 | -79.878 to 167.987 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_27_120 | return from 0.60 V | n/a | 0.884 to 1.028 | 0.895 to 1.040 | 1.200 to 1.200 | yes | n/a |
| full_res_bcs_27_120 | return from trip − 50 mV | n/a | 0.848 to 0.993 | 0.859 to 1.004 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901291 to 0.9901398 | 3.091 to 4.001 | 3.105 to 4.015 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.414 to 1.642 | 0.428 to 1.656 | 0.996 to 1.008 | yes | n/a |
| full_res_bcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.154 to 1.277 | 1.167 to 1.290 | 1.131 to 1.143 | yes | yes |
| full_res_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -65.807 to 182.057 | -65.787 to 182.078 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_120 | return from 0.60 V | n/a | 0.931 to 1.076 | 0.947 to 1.092 | 1.200 to 1.200 | yes | n/a |
| full_res_bcs_125_120 | return from trip − 50 mV | n/a | 0.892 to 1.037 | 0.908 to 1.052 | 1.200 to 1.200 | yes | n/a |
| full_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903107 to 0.9903214 | 2.038 to 2.948 | 2.058 to 2.968 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.754 to 1.982 | 0.770 to 1.997 | 1.000 to 1.012 | yes | n/a |
| full_res_bcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.223 to 1.346 | 1.241 to 1.364 | 1.140 to 1.152 | yes | yes |
| full_res_bcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -65.805 to 182.060 | -65.784 to 182.080 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_132 | return from 0.60 V | n/a | 0.917 to 1.062 | 0.934 to 1.079 | 1.320 to 1.320 | yes | n/a |
| full_res_bcs_125_132 | return from trip − 50 mV | n/a | 0.876 to 1.021 | 0.893 to 1.038 | 1.320 to 1.320 | yes | n/a |
| full_res_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903107 to 0.9903214 | 2.038 to 2.948 | 2.058 to 2.968 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.754 to 1.982 | 0.770 to 1.997 | 1.000 to 1.012 | yes | n/a |
| full_res_bcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 1.223 to 1.346 | 1.241 to 1.364 | 1.140 to 1.152 | yes | yes |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -92.071 to 155.793 | -91.755 to 156.110 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 1.036 to 1.181 | 1.049 to 1.193 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 0.990 to 1.134 | 1.002 to 1.147 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 3.060 to 3.970 | 3.076 to 3.986 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 1.142 to 2.370 | 1.158 to 2.386 | 1.005 to 1.017 | yes | yes |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.681 to 1.804 | 1.696 to 1.818 | 1.194 to 1.200 | yes | yes |
| full_res_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -77.211 to 170.653 | -77.195 to 170.669 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 1.037 to 1.182 | 1.051 to 1.196 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 0.988 to 1.133 | 1.002 to 1.147 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901611 to 0.9901718 | 3.104 to 4.014 | 3.120 to 4.030 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 1.163 to 2.390 | 1.179 to 2.407 | 1.005 to 1.017 | yes | yes |
| full_res_wcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.700 to 1.823 | 1.715 to 1.838 | 1.197 to 1.200 | yes | yes |
| full_res_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -62.351 to 185.513 | -62.326 to 185.538 | 0.990 to 0.991 | yes | n/a |
| full_res_wcs_125_120 | return from 0.60 V | n/a | 1.095 to 1.239 | 1.115 to 1.260 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_125_120 | return from trip − 50 mV | n/a | 1.036 to 1.180 | 1.056 to 1.201 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 2.820 to 3.729 | 2.844 to 3.754 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 1.256 to 2.483 | 1.275 to 2.503 | 1.006 to 1.018 | yes | yes |
| full_res_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.792 to 1.914 | 1.812 to 1.935 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -86.253 to 161.612 | -86.238 to 161.627 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.975 to 1.120 | 0.987 to 1.131 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | 0.936 to 1.081 | 0.947 to 1.092 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.988 to 3.898 | 3.003 to 3.913 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.893 to 2.121 | 0.908 to 2.136 | 1.002 to 1.014 | yes | n/a |
| full_hbt_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.396 to 1.518 | 1.409 to 1.532 | 1.160 to 1.172 | yes | yes |
| full_hbt_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -80.309 to 167.555 | -80.294 to 167.570 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.979 to 1.124 | 0.992 to 1.137 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_27_120 | return from trip − 50 mV | n/a | 0.938 to 1.082 | 0.950 to 1.095 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 2.706 to 3.616 | 2.721 to 3.631 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.913 to 2.141 | 0.928 to 2.156 | 1.002 to 1.014 | yes | n/a |
| full_hbt_bcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.411 to 1.533 | 1.425 to 1.548 | 1.162 to 1.174 | yes | yes |
| full_hbt_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.999 to 183.865 | -63.977 to 183.888 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_125_120 | return from 0.60 V | n/a | 1.032 to 1.177 | 1.050 to 1.195 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_125_120 | return from trip − 50 mV | n/a | 0.984 to 1.129 | 1.002 to 1.147 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 2.062 to 2.972 | 2.084 to 2.994 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.992 to 2.219 | 1.009 to 2.237 | 1.003 to 1.015 | yes | n/a |
| full_hbt_bcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.498 to 1.621 | 1.519 to 1.642 | 1.173 to 1.185 | yes | yes |
| full_hbt_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -86.253 to 161.612 | -86.238 to 161.627 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.975 to 1.120 | 0.987 to 1.131 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | 0.936 to 1.081 | 0.947 to 1.092 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.988 to 3.898 | 3.003 to 3.913 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.893 to 2.121 | 0.908 to 2.136 | 1.002 to 1.014 | yes | n/a |
| full_hbt_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.396 to 1.518 | 1.409 to 1.532 | 1.160 to 1.172 | yes | yes |
| full_hbt_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -80.309 to 167.555 | -80.294 to 167.570 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.979 to 1.124 | 0.992 to 1.137 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_27_120 | return from trip − 50 mV | n/a | 0.938 to 1.082 | 0.950 to 1.095 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 2.706 to 3.616 | 2.721 to 3.631 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.913 to 2.141 | 0.928 to 2.156 | 1.002 to 1.014 | yes | n/a |
| full_hbt_wcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.411 to 1.533 | 1.425 to 1.548 | 1.162 to 1.174 | yes | yes |
| full_hbt_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.999 to 183.865 | -63.977 to 183.888 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_125_120 | return from 0.60 V | n/a | 1.032 to 1.177 | 1.050 to 1.195 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_125_120 | return from trip − 50 mV | n/a | 0.984 to 1.129 | 1.002 to 1.147 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 2.062 to 2.972 | 2.084 to 2.994 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.992 to 2.219 | 1.009 to 2.237 | 1.003 to 1.015 | yes | n/a |
| full_hbt_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.498 to 1.621 | 1.519 to 1.642 | 1.173 to 1.185 | yes | yes |
| full_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -83.337 to 164.527 | -83.326 to 164.538 | 0.990 to 0.990 | yes | n/a |
| full_bcs_m40_120 | return from 0.60 V | n/a | 0.858 to 1.003 | 0.868 to 1.013 | 1.200 to 1.200 | yes | n/a |
| full_bcs_m40_120 | return from trip − 50 mV | n/a | 0.823 to 0.967 | 0.832 to 0.977 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.313 to 3.223 | 2.324 to 3.234 | 0.990 to 0.990 | yes | yes |
| full_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.634 to 1.862 | 0.645 to 1.873 | 0.999 to 1.011 | yes | n/a |
| full_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.116 to 1.239 | 1.127 to 1.250 | 1.126 to 1.138 | yes | yes |
| full_bcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -76.518 to 171.346 | -76.505 to 171.360 | 0.990 to 0.990 | yes | n/a |
| full_bcs_27_108 | return from 0.60 V | n/a | 0.906 to 1.051 | 0.918 to 1.063 | 1.080 to 1.080 | yes | n/a |
| full_bcs_27_108 | return from trip − 50 mV | n/a | 0.872 to 1.017 | 0.883 to 1.028 | 1.080 to 1.080 | yes | n/a |
| full_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 2.005 to 2.915 | 2.019 to 2.929 | 0.990 to 0.990 | yes | yes |
| full_bcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.415 to 1.642 | 0.426 to 1.654 | 0.996 to 1.008 | yes | n/a |
| full_bcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 1.090 to 1.213 | 1.101 to 1.224 | 1.080 to 1.080 | yes | yes |
| full_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -76.518 to 171.346 | -76.505 to 171.360 | 0.990 to 0.990 | yes | n/a |
| full_bcs_27_120 | return from 0.60 V | n/a | 0.871 to 1.015 | 0.882 to 1.027 | 1.200 to 1.200 | yes | n/a |
| full_bcs_27_120 | return from trip − 50 mV | n/a | 0.834 to 0.978 | 0.845 to 0.990 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 2.005 to 2.915 | 2.019 to 2.929 | 0.990 to 0.990 | yes | yes |
| full_bcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.415 to 1.642 | 0.426 to 1.654 | 0.996 to 1.008 | yes | n/a |
| full_bcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.136 to 1.259 | 1.149 to 1.271 | 1.129 to 1.141 | yes | yes |
| full_bcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -76.516 to 171.348 | -76.503 to 171.362 | 0.990 to 0.990 | yes | n/a |
| full_bcs_27_132 | return from 0.60 V | n/a | 0.852 to 0.997 | 0.863 to 1.008 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | return from trip − 50 mV | n/a | 0.814 to 0.959 | 0.825 to 0.970 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 2.005 to 2.915 | 2.019 to 2.929 | 0.990 to 0.990 | yes | yes |
| full_bcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.415 to 1.642 | 0.426 to 1.654 | 0.996 to 1.008 | yes | n/a |
| full_bcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 1.136 to 1.259 | 1.149 to 1.271 | 1.129 to 1.141 | yes | yes |
| full_bcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -63.740 to 184.124 | -63.709 to 184.156 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_108 | return from 0.60 V | n/a | 0.966 to 1.111 | 0.985 to 1.130 | 1.080 to 1.080 | yes | n/a |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 0.923 to 1.068 | 0.942 to 1.087 | 1.080 to 1.080 | yes | n/a |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 1.436 to 2.346 | 1.468 to 2.378 | 0.990 to 0.990 | yes | yes |
| full_bcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.744 to 1.972 | 0.763 to 1.991 | 1.000 to 1.012 | yes | n/a |
| full_bcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 1.162 to 1.285 | 1.182 to 1.305 | 1.080 to 1.080 | yes | yes |
| full_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.740 to 184.124 | -63.709 to 184.156 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_120 | return from 0.60 V | n/a | 0.935 to 1.080 | 0.957 to 1.102 | 1.200 to 1.200 | yes | n/a |
| full_bcs_125_120 | return from trip − 50 mV | n/a | 0.891 to 1.036 | 0.913 to 1.058 | 1.200 to 1.200 | yes | n/a |
| full_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 1.436 to 2.346 | 1.468 to 2.378 | 0.990 to 0.990 | yes | yes |
| full_bcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.744 to 1.972 | 0.763 to 1.991 | 1.000 to 1.012 | yes | n/a |
| full_bcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.225 to 1.348 | 1.249 to 1.372 | 1.141 to 1.153 | yes | yes |
| full_bcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -63.740 to 184.125 | -63.708 to 184.157 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_132 | return from 0.60 V | n/a | 0.925 to 1.070 | 0.951 to 1.096 | 1.320 to 1.320 | yes | n/a |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 0.880 to 1.024 | 0.905 to 1.050 | 1.320 to 1.320 | yes | n/a |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 1.436 to 2.346 | 1.468 to 2.378 | 0.990 to 0.990 | yes | yes |
| full_bcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.744 to 1.972 | 0.763 to 1.991 | 1.000 to 1.012 | yes | n/a |
| full_bcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 1.225 to 1.348 | 1.249 to 1.372 | 1.141 to 1.153 | yes | yes |
| full_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -92.071 to 155.793 | -91.754 to 156.110 | 0.990 to 0.990 | yes | n/a |
| full_wcs_m40_120 | return from 0.60 V | n/a | 1.068 to 1.212 | 1.082 to 1.227 | 1.200 to 1.200 | yes | n/a |
| full_wcs_m40_120 | return from trip − 50 mV | n/a | 1.026 to 1.171 | 1.040 to 1.185 | 1.200 to 1.200 | yes | yes |
| full_wcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17492.473 to 49174.214 | -17492.453 to 49174.233 | 0.990 to 0.990 | yes | n/a |
| full_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 1.196 to 2.424 | 1.215 to 2.443 | 1.006 to 1.018 | yes | yes |
| full_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.725 to 1.848 | 1.740 to 1.863 | 1.200 to 1.200 | yes | yes |
| full_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -81.551 to 166.313 | -81.532 to 166.333 | 0.990 to 0.990 | yes | n/a |
| full_wcs_27_120 | return from 0.60 V | n/a | 1.063 to 1.208 | 1.078 to 1.223 | 1.200 to 1.200 | yes | n/a |
| full_wcs_27_120 | return from trip − 50 mV | n/a | 1.017 to 1.162 | 1.033 to 1.177 | 1.200 to 1.200 | yes | yes |
| full_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901077 to 0.9901184 | 3.693 to 4.603 | 3.712 to 4.622 | 0.990 to 0.990 | yes | yes |
| full_wcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 1.208 to 2.436 | 1.227 to 2.455 | 1.006 to 1.018 | yes | yes |
| full_wcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.734 to 1.857 | 1.750 to 1.872 | 1.200 to 1.200 | yes | yes |
| full_wcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -65.878 to 181.987 | -65.858 to 182.006 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 1.148 to 1.293 | 1.167 to 1.311 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 1.095 to 1.240 | 1.114 to 1.258 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 2.886 to 3.796 | 2.906 to 3.816 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 1.113 to 2.340 | 1.132 to 2.360 | 1.005 to 1.017 | yes | yes |
| full_wcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 1.665 to 1.788 | 1.684 to 1.807 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -65.878 to 181.987 | -65.858 to 182.006 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 1.104 to 1.249 | 1.122 to 1.267 | 1.200 to 1.200 | yes | n/a |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 1.051 to 1.196 | 1.069 to 1.214 | 1.200 to 1.200 | yes | yes |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 2.887 to 3.796 | 2.906 to 3.816 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 1.113 to 2.340 | 1.132 to 2.360 | 1.005 to 1.017 | yes | yes |
| full_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 1.806 to 1.929 | 1.824 to 1.947 | 1.200 to 1.200 | yes | yes |
| full_wcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -65.872 to 181.992 | -65.853 to 182.012 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_132 | return from 0.60 V | n/a | 1.087 to 1.231 | 1.104 to 1.249 | 1.320 to 1.320 | yes | n/a |
| full_wcs_125_132 | return from trip − 50 mV | n/a | 1.032 to 1.176 | 1.049 to 1.194 | 1.320 to 1.320 | yes | yes |
| full_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 2.887 to 3.796 | 2.906 to 3.816 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 1.113 to 2.340 | 1.132 to 2.360 | 1.005 to 1.017 | yes | yes |
| full_wcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 1.827 to 1.949 | 1.848 to 1.970 | 1.213 to 1.225 | yes | yes |
| nohys_tt_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_tt_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.067 to 174.798 | -70.074 to 177.791 | 0.990 to 0.990 | yes | n/a |
| nohys_tt_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.284 to 194.581 | -50.610 to 197.255 | 0.990 to 0.991 | yes | n/a |
| nohys_ss_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_ss_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.073 to 184.792 | -60.089 to 187.776 | 0.990 to 0.991 | yes | n/a |
| nohys_ss_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.073 to 194.792 | -50.087 to 197.777 | 0.990 to 0.991 | yes | n/a |
| nohys_ff_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.791 | -70.090 to 177.774 | 0.990 to 0.990 | yes | n/a |
| nohys_ff_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.089 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_ff_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.051 to 184.813 | -60.035 to 187.829 | 0.990 to 0.991 | yes | n/a |
| nohys_sf_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_sf_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.089 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_sf_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.072 to 184.793 | -60.085 to 187.779 | 0.990 to 0.991 | yes | n/a |
| nohys_fs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_fs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.073 to 184.792 | -60.089 to 187.776 | 0.990 to 0.991 | yes | n/a |
| nohys_fs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.069 to 194.796 | -50.079 to 197.786 | 0.990 to 0.991 | yes | n/a |
| nohys_res_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_res_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.071 to 174.793 | -70.086 to 177.779 | 0.990 to 0.990 | yes | n/a |
| nohys_res_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.059 to 184.805 | -60.055 to 187.810 | 0.990 to 0.991 | yes | n/a |
| nohys_res_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_res_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.383 to 184.481 | -60.857 to 187.008 | 0.990 to 0.991 | yes | n/a |
| nohys_res_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.072 to 194.793 | -50.085 to 197.780 | 0.990 to 0.991 | yes | n/a |
| nohys_hbt_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_hbt_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.067 to 174.798 | -70.074 to 177.791 | 0.990 to 0.990 | yes | n/a |
| nohys_hbt_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.284 to 194.581 | -50.610 to 197.255 | 0.990 to 0.991 | yes | n/a |
| nohys_hbt_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_hbt_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.067 to 174.798 | -70.074 to 177.791 | 0.990 to 0.990 | yes | n/a |
| nohys_hbt_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.284 to 194.581 | -50.610 to 197.255 | 0.990 to 0.991 | yes | n/a |
| nohys_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.791 | -70.090 to 177.774 | 0.990 to 0.990 | yes | n/a |
| nohys_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.089 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.061 to 184.804 | -60.059 to 187.805 | 0.990 to 0.991 | yes | n/a |
| nohys_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -73.073 to 174.792 | -70.090 to 177.775 | 0.990 to 0.990 | yes | n/a |
| nohys_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -63.073 to 184.792 | -60.089 to 187.776 | 0.990 to 0.991 | yes | n/a |
| nohys_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -53.073 to 194.792 | -50.087 to 197.777 | 0.990 to 0.991 | yes | n/a |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_ff_m40_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824915, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_res_bcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573717, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_wcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573729, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_sf_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573688, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `full_ss_m40_120`: 7 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573769, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 7 at `reltol=1.2e-3`
- `full_wcs_125_132`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0574123, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_wcs_27_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573734, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_wcs_m40_120`: 10 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0825031, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-28-comparator-second-stage/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-28-comparator-second-stage/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
