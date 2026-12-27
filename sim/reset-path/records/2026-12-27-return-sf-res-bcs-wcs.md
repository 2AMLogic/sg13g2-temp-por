# Record 2026-12-27-return-sf-res-bcs-wcs: por_reset reset-path characterization

> **PARTIAL RECORD: 22 of 165 units have results.**

Twenty-two `full` units on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53), in three fleet jobs, each submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id: the `sf` corner at −40 °C and 1.20 and 1.32 V and at 27 °C and 125 °C at every supply (`full/03`); the `res_bcs` corner at 27 °C and 125 °C at every supply and at −40 °C and 1.32 V (`full/05`); and in `full/08` the `wcs` corner at 27 °C and 125 °C at 1.08 and 1.32 V and at −40 °C and 1.32 V, with `hbt_bcs` at −40 °C and 1.08 and 1.20 V. With the [HBT record](2026-12-26-return-hbt-bcs-wcs.md), 45 of the 99 `full` units carry the 10 ns return. The other 54 are not in this record: five slices were refused `batch_no_capacity` (diagnostics below) and two more, `full/00` (`tt` at every temperature and 1.08 and 1.32 V, `ss` at −40 °C and 1.08 V) and `full/02` (`ff` at every temperature and 1.08 and 1.32 V, `sf` at −40 °C and 1.08 V), were running when it was written. Over the return window the largest step is 9.901 ns in every unit and each crossing has its own 10.7 µV bracket; the pin leaves valid low 1.62 to 4.24 µs after the crossing (the span of the per-unit brackets) and reaches half-rail at or above 0.952 V: within both 4d limits in all 22. Measurements before the return do not all equal the earlier records: `full_wcs_27_132` changes one verdict (the 3 µs fault at trip − 50 mV goes from within to unscored: its falling decision moved 110 µV and the recorded fault bottom now sits 0.4 nV above the overdrive threshold the grader recomputes from it), and the other 21 keep every verdict (see Campaign coverage).

- `full/01` submission (8 units: `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-sf-res-bcs-wcs/full-01-stderr.log.gz`.
- `full/04` submission (8 units: `full_fs_m40_108`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-sf-res-bcs-wcs/full-04-stderr.log.gz`.
- `full/06` submission (8 units: `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-sf-res-bcs-wcs/full-06-stderr.log.gz`.
- `full/07` submission (8 units: `full_res_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_132`, `full_wcs_m40_108`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-sf-res-bcs-wcs/full-07-stderr.log.gz`.
- `full/10` submission (8 units: `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`): batch_no_capacity (6 launch attempts). Diagnostic in `2026-12-27-return-sf-res-bcs-wcs/full-10-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/03`: klt-sim-840246743191, c7i.4xlarge, pool of 8, 1637 s.
- Job `full/05`: klt-sim-2cdc0671e885, c7i.4xlarge, pool of 8, 1653 s.
- Job `full/08`: klt-sim-364695ed96bb, c7i.4xlarge, pool of 8, 1641 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 45 of the 99 `full` units: 22 in this record and 23 in earlier records. The other 54 still need the 10 ns return. Their archived row 4d results are 6 outside, 48 unscored. The units already outside row 4d are `full_ff_125_108`, `full_ff_125_132`, `full_fs_125_108`, `full_fs_125_132`, `full_bcs_125_108`, `full_bcs_125_132`. The controls: `nocap` 1 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_hbt_bcs_m40_108 | 9.901 | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | within |
| full_hbt_bcs_m40_120 | 9.901 | 0.9844681 to 0.9844788 | 2.936 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | within |
| full_res_bcs_125_108 | 9.901 | 0.9521042 to 0.9521149 | 2.086 to 2.996 | 2.211 to 3.121 | 0.952 to 0.952 | within |
| full_res_bcs_125_120 | 9.901 | 0.9521042 to 0.9521149 | 2.086 to 2.996 | 2.211 to 3.121 | 0.952 to 0.952 | within |
| full_res_bcs_125_132 | 9.901 | 0.9521042 to 0.9521149 | 2.086 to 2.996 | 2.211 to 3.121 | 0.952 to 0.952 | within |
| full_res_bcs_27_108 | 9.901 | 0.9793198 to 0.9793304 | 1.620 to 2.530 | 1.641 to 2.551 | 0.979 to 0.979 | within |
| full_res_bcs_27_120 | 9.901 | 0.9793198 to 0.9793304 | 1.620 to 2.530 | 1.641 to 2.551 | 0.979 to 0.979 | within |
| full_res_bcs_27_132 | 9.901 | 0.9793198 to 0.9793304 | 1.620 to 2.530 | 1.641 to 2.551 | 0.979 to 0.979 | within |
| full_res_bcs_m40_132 | 9.901 | 0.9846283 to 0.9846390 | 2.334 to 3.244 | 2.348 to 3.258 | 0.985 to 0.985 | within |
| full_sf_125_108 | 9.901 | 0.9712555 to 0.9712662 | 1.960 to 2.870 | 2.015 to 2.925 | 0.971 to 0.971 | within |
| full_sf_125_120 | 9.901 | 0.9712555 to 0.9712662 | 1.960 to 2.870 | 2.015 to 2.925 | 0.971 to 0.971 | within |
| full_sf_125_132 | 9.901 | 0.9712555 to 0.9712662 | 1.960 to 2.870 | 2.015 to 2.924 | 0.971 to 0.971 | within |
| full_sf_27_108 | 9.901 | 0.9821823 to 0.9821930 | 2.176 to 3.086 | 2.192 to 3.102 | 0.982 to 0.982 | within |
| full_sf_27_120 | 9.901 | 0.9821823 to 0.9821930 | 2.177 to 3.087 | 2.192 to 3.102 | 0.982 to 0.982 | within |
| full_sf_27_132 | 9.901 | 0.9821823 to 0.9821930 | 2.177 to 3.087 | 2.192 to 3.102 | 0.982 to 0.982 | within |
| full_sf_m40_120 | 9.901 | 0.9847672 to 0.9847778 | 2.607 to 3.517 | 2.622 to 3.532 | 0.985 to 0.985 | within |
| full_sf_m40_132 | 9.901 | 0.9847672 to 0.9847778 | 2.607 to 3.517 | 2.622 to 3.532 | 0.985 to 0.985 | within |
| full_wcs_125_108 | 9.901 | 0.9686172 to 0.9686279 | 3.327 to 4.237 | 3.390 to 4.300 | 0.969 to 0.969 | within |
| full_wcs_125_132 | 9.901 | 0.9686172 to 0.9686279 | 3.327 to 4.237 | 3.390 to 4.300 | 0.969 to 0.969 | within |
| full_wcs_27_108 | 9.901 | 0.9839340 to 0.9839447 | 3.228 to 4.138 | 3.247 to 4.157 | 0.984 to 0.984 | within |
| full_wcs_27_132 | 9.901 | 0.9839340 to 0.9839447 | 3.228 to 4.138 | 3.247 to 4.157 | 0.984 to 0.984 | within |
| full_wcs_m40_132 | 9.901 | 0.9867325 to 0.9867432 | 3.003 to 3.913 | 3.022 to 3.932 | 0.987 to 0.987 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

21 of the 22 units with an earlier result keep every verdict before the return; 1 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_wcs_27_132 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_hbt_bcs_m40_108 | yes | unchanged | 0.894283 V → 0.894246 V | trip − 50 mV fault bottom 0.844283 V → 0.844246 V (-37.0 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82042.843 µs (+428.3 ns) | 9 of 91 | none |
| full_hbt_bcs_m40_120 | yes | unchanged | unchanged | 1 µs dip minimum pin 0.209658 V → 0.209522 V (-135.6 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82041.078 µs (-1336.6 ns) | 6 of 91 | none |
| full_res_bcs_125_108 | yes | unchanged | 0.891674 V → 0.891763 V | VDD at pin assertion 0.891662 V → 0.891754 V (+91.4 µV) | none | 6 of 87 | none |
| full_res_bcs_125_120 | yes | unchanged | 0.891687 V → 0.891711 V | pin at the step deadline 0.212029 V → 0.212395 V (+365.6 µV) | none | 7 of 87 | none |
| full_res_bcs_125_132 | yes | unchanged | 0.891673 V → 0.891695 V | maximum pin in the first 80 ms 0.959230 V → 0.959271 V (+41.5 µV) | 12 V/s startup reaching half-rail 79345.127 µs → 79345.128 µs (+1.5 ns) | 8 of 87 | none |
| full_res_bcs_27_108 | yes | unchanged | 0.881815 V → 0.881692 V | trip − 50 mV fault bottom 0.831814 V → 0.831692 V (-122.0 µV) | none | 5 of 87 | none |
| full_res_bcs_27_120 | yes | unchanged | 0.881685 V → 0.881714 V | 1 µs dip minimum filter node 0.468275 V → 0.468333 V (+58.1 µV) | none | 4 of 87 | none |
| full_res_bcs_27_132 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.519780 V → 0.519826 V (+46.1 µV) | none | 2 of 87 | none |
| full_res_bcs_m40_132 | yes | unchanged | 0.894780 V → 0.894778 V | comparator rising crossing on the sweep 0.984638 V → 0.984650 V (+11.5 µV) | 12 V/s startup reaching half-rail 82054.196 µs → 82055.146 µs (+950.0 ns) | 6 of 87 | none |
| full_sf_125_108 | yes | unchanged | 0.896683 V → 0.896620 V | trip − 50 mV fault bottom 0.846683 V → 0.846620 V (-63.0 µV) | none | 7 of 87 | none |
| full_sf_125_120 | yes | unchanged | 0.896606 V → 0.896651 V | trip − 50 mV fault bottom 0.846605 V → 0.846651 V (+46.0 µV) | none | 4 of 87 | none |
| full_sf_125_132 | yes | unchanged | 0.896699 V → 0.896683 V | VDD at pin assertion 0.896685 V → 0.896657 V (-28.6 µV) | 12 V/s startup reaching half-rail 80940.882 µs → 80940.881 µs (-1.4 ns) | 6 of 87 | none |
| full_sf_27_108 | yes | unchanged | 0.893710 V → 0.893817 V | trip − 50 mV fault bottom 0.843709 V → 0.843817 V (+108.0 µV) | 12 V/s startup leaving valid low 81851.574 µs → 81849.173 µs (-2400.7 ns) | 8 of 87 | none |
| full_sf_27_120 | yes | unchanged | 0.893706 V → 0.893771 V | 1 µs dip minimum filter node 0.544316 V → 0.544383 V (+67.2 µV) | 12 V/s startup reaching half-rail 81851.568 µs → 81851.589 µs (+21.0 ns) | 6 of 87 | none |
| full_sf_27_132 | yes | unchanged | 0.893708 V → 0.893817 V | trip − 50 mV fault bottom 0.843707 V → 0.843817 V (+110.0 µV) | 12 V/s startup reaching half-rail 81851.597 µs → 81851.588 µs (-8.5 ns) | 9 of 87 | none |
| full_sf_m40_120 | yes | unchanged | 0.897401 V → 0.897316 V | VDD at pin assertion 0.897391 V → 0.897303 V (-87.7 µV) | none | 5 of 91 | none |
| full_sf_m40_132 | yes | unchanged | 0.897337 V → 0.897403 V | 1 µs dip minimum filter node 0.599972 V → 0.599800 V (-172.0 µV) | 12 V/s startup leaving valid low 82059.266 µs → 82059.631 µs (+364.9 ns) | 8 of 87 | none |
| full_wcs_125_108 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.551810 V → 0.551805 V (-5.1 µV) | none | 2 of 91 | none |
| full_wcs_125_132 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.688285 V → 0.688398 V (+113.5 µV) | 12 V/s startup reaching half-rail 80722.404 µs → 80722.401 µs (-2.7 ns) | 4 of 92 | none |
| full_wcs_27_108 | yes | unchanged | 0.893098 V → 0.892982 V | VDD at pin assertion 0.893080 V → 0.892965 V (-115.3 µV) | 12 V/s startup leaving valid low 81998.606 µs → 81996.134 µs (-2471.4 ns) | 11 of 92 | none |
| full_wcs_27_132 | no | unchanged | 0.893098 V → 0.892988 V | VDD at pin assertion 0.893081 V → 0.892970 V (-111.1 µV) | 12 V/s startup reaching half-rail 81996.034 µs → 81996.502 µs (+467.6 ns) | 8 of 92 | none |
| full_wcs_m40_132 | yes | unchanged | 0.899067 V → 0.899083 V | 1 µs dip minimum comparator output 0.002016 V → 0.002086 V (+70.0 µV) | 12 V/s startup reaching half-rail 82229.583 µs → 82226.213 µs (-3370.1 ns) | 8 of 92 | none |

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
| Bisected rising trip, 0.92 to 1.06 V | 22 | 0 | 0 | 77 |
| Rising trip, 100 µs paused startup | 22 | 0 | 0 | 77 |
| Rising trip, 10 µs paused startup | 22 | 0 | 0 | 77 |
| Row 3, one release and one assertion on the quasi-static sweep | 22 | 0 | 0 | 77 |
| Paired hysteresis, 50 to 150 mV | 22 | 0 | 0 | 77 |
| 4a, high through the 1 µs dip and 10 µs recovery | 5 | 17 | 0 | 77 |
| 4b, 3 µs fault at 0.60 V | 18 | 4 | 0 | 77 |
| 4b, 3 µs fault at falling trip − 50 mV | 21 | 0 | 1 | 77 |
| 4c, step to 0.4 V | 1 | 21 | 0 | 77 |
| 4c, cold 100 µs ramp | 22 | 0 | 0 | 77 |
| 4c, cold 10 µs ramp | 21 | 1 | 0 | 77 |
| Released high without pull-up | 22 | 0 | 0 | 77 |
| 4d, 12 V/s startup | 0 | 0 | 22 | 77 |
| 4d, return from 0.60 V | 7 | 3 | 12 | 77 |
| 4d, return from trip − 50 mV | 6 | 6 | 10 | 77 |
| 4d, 12 V/s recovery from 0.4 V | 22 | 0 | 0 | 77 |
| 4d, 100 µs paused startup | 4 | 0 | 18 | 77 |
| 4d, 10 µs paused startup | 22 | 0 | 0 | 77 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_sf_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89732 | 86.86 | n/a | 0.897 | 6.215 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89740 | 86.78 | n/a | 0.897 | 7.084 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_108 | 0.98008 to 0.98281 | 0.98145 | 0.89382 | 87.63 | n/a | 0.894 | 5.417 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98008 to 0.98281 | 0.98145 | 0.89377 | 87.67 | n/a | 0.894 | 6.225 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_132 | 0.98008 to 0.98281 | 0.98145 | 0.89382 | 87.63 | n/a | 0.894 | 7.050 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_108 | 0.96914 to 0.97188 | 0.97051 | 0.89662 | 73.89 | n/a | 0.897 | 6.087 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_120 | 0.96914 to 0.97188 | 0.97051 | 0.89665 | 73.86 | n/a | 0.897 | 6.873 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_132 | 0.96914 to 0.97188 | 0.97051 | 0.89668 | 73.82 | n/a | 0.897 | 7.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89478 | 89.40 | n/a | 0.895 | 7.895 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88169 | 97.02 | n/a | 0.882 | 6.080 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88171 | 97.00 | n/a | 0.882 | 6.967 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88182 | 96.90 | n/a | 0.882 | 7.873 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_108 | 0.95000 to 0.95273 | 0.95137 | 0.89176 | 59.60 | n/a | 0.892 | 7.429 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_120 | 0.95000 to 0.95273 | 0.95137 | 0.89171 | 59.66 | n/a | 0.892 | 8.331 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_132 | 0.95000 to 0.95273 | 0.95137 | 0.89169 | 59.67 | n/a | 0.892 | 9.251 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89425 | 89.93 | n/a | 0.894 | 5.469 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89908 | 87.83 | n/a | 0.899 | 6.406 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89298 | 91.20 | n/a | 0.893 | 4.870 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89299 | 91.19 | n/a | 0.893 | 6.370 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_108 | 0.96641 to 0.96914 | 0.96777 | 0.87964 | 88.13 | n/a | 0.880 | 5.207 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_132 | 0.96641 to 0.96914 | 0.96777 | 0.87964 | 88.13 | n/a | 0.880 | 6.624 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_sf_m40_120 | 0.00007 | 0.00222 | -0.600 | no |
| full_sf_m40_132 | 0.00008 | 0.00214 | -0.660 | no |
| full_sf_27_108 | 0.00008 | 0.00298 | -0.540 | no |
| full_sf_27_120 | 0.00009 | 0.00304 | -0.600 | no |
| full_sf_27_132 | 0.00022 | 0.00313 | -0.660 | no |
| full_sf_125_108 | 0.00012 | 0.00457 | -0.540 | no |
| full_sf_125_120 | 0.00020 | 0.00475 | -0.600 | no |
| full_sf_125_132 | 0.00076 | 0.00508 | -0.659 | no |
| full_res_bcs_m40_132 | 0.00006 | 0.00203 | -0.660 | no |
| full_res_bcs_27_108 | 0.00008 | 0.00277 | -0.540 | no |
| full_res_bcs_27_120 | 0.00008 | 0.00268 | -0.600 | no |
| full_res_bcs_27_132 | 0.00008 | 0.00289 | -0.660 | no |
| full_res_bcs_125_108 | 0.00010 | 0.00433 | -0.540 | no |
| full_res_bcs_125_120 | 0.00010 | 0.00463 | -0.600 | no |
| full_res_bcs_125_132 | 0.00010 | 0.00495 | -0.660 | no |
| full_hbt_bcs_m40_108 | 0.00016 | 0.00215 | -0.540 | no |
| full_hbt_bcs_m40_120 | 0.20952 | 0.00210 | -0.390 | no |
| full_wcs_m40_132 | 0.60000 | 0.00209 | 0.285 | yes |
| full_wcs_27_108 | 0.60000 | 0.00316 | 0.290 | yes |
| full_wcs_27_132 | 0.60000 | 0.00305 | 0.285 | yes |
| full_wcs_125_108 | 0.59972 | 0.00479 | 0.290 | yes |
| full_wcs_125_132 | 0.59972 | 0.00517 | 0.285 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_sf_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00016 | 2.739 | 2.666 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.84732 | 0.00008 | 1.849 | 1.724 | no | yes |
| full_sf_m40_132 | 0.60 V | 0.60000 | 0.00016 | 2.895 | 2.813 | no | yes |
| full_sf_m40_132 | trip − 50 mV | 0.84740 | 0.00008 | 2.005 | 1.880 | no | yes |
| full_sf_27_108 | 0.60 V | 0.60000 | 0.00015 | 2.395 | 2.334 | no | yes |
| full_sf_27_108 | trip − 50 mV | 0.84382 | 0.00008 | 1.703 | 1.578 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00015 | 2.573 | 2.499 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.84377 | 0.00008 | 1.881 | 1.756 | no | yes |
| full_sf_27_132 | 0.60 V | 0.60000 | 0.00015 | 2.730 | 2.648 | no | yes |
| full_sf_27_132 | trip − 50 mV | 0.84382 | 0.00008 | 2.039 | 1.914 | no | yes |
| full_sf_125_108 | 0.60 V | 0.60000 | 0.00015 | 2.331 | 2.270 | no | yes |
| full_sf_125_108 | trip − 50 mV | 0.84662 | 0.00010 | 1.734 | 1.609 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 2.510 | 2.437 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.84665 | 0.00010 | 1.916 | 1.791 | no | yes |
| full_sf_125_132 | 0.60 V | 0.60000 | 0.00015 | 2.672 | 2.589 | no | yes |
| full_sf_125_132 | trip − 50 mV | 0.84668 | 0.00010 | 2.076 | 1.951 | no | yes |
| full_res_bcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.546 | 2.464 | no | yes |
| full_res_bcs_m40_132 | trip − 50 mV | 0.84478 | 0.00007 | 1.763 | 1.638 | no | yes |
| full_res_bcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.128 | 2.063 | no | yes |
| full_res_bcs_27_108 | trip − 50 mV | 0.83169 | 0.00008 | 1.546 | 1.421 | no | yes |
| full_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.272 | 2.195 | no | yes |
| full_res_bcs_27_120 | trip − 50 mV | 0.83171 | 0.00008 | 1.692 | 1.567 | no | yes |
| full_res_bcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.400 | 2.315 | no | yes |
| full_res_bcs_27_132 | trip − 50 mV | 0.83181 | 0.00008 | 1.821 | 1.696 | no | yes |
| full_res_bcs_125_108 | 0.60 V | 0.60000 | 0.00013 | 2.076 | 2.014 | no | yes |
| full_res_bcs_125_108 | trip − 50 mV | 0.84176 | 0.00010 | 1.604 | 1.479 | no | yes |
| full_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.223 | 2.148 | no | yes |
| full_res_bcs_125_120 | trip − 50 mV | 0.84171 | 0.00010 | 1.748 | 1.623 | no | yes |
| full_res_bcs_125_132 | 0.60 V | 0.60000 | 0.00013 | 2.354 | 2.271 | no | yes |
| full_res_bcs_125_132 | trip − 50 mV | 0.84169 | 0.00010 | 1.875 | 1.750 | no | yes |
| full_hbt_bcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.716 | 2.655 | no | yes |
| full_hbt_bcs_m40_108 | trip − 50 mV | 0.84425 | 0.00007 | 1.784 | 1.659 | no | yes |
| full_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.892 | 2.818 | no | yes |
| full_hbt_bcs_m40_120 | trip − 50 mV | 0.84430 | 0.00007 | 1.960 | 1.835 | no | yes |
| full_wcs_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_132 | trip − 50 mV | 0.84908 | 0.00008 | 2.533 | 2.408 | no | yes |
| full_wcs_27_108 | 0.60 V | 0.60000 | 0.56375 | n/a | n/a | n/a | no |
| full_wcs_27_108 | trip − 50 mV | 0.84298 | 0.00009 | 2.156 | 2.031 | no | yes |
| full_wcs_27_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_27_132 | trip − 50 mV | 0.84299 | 0.00009 | 2.559 | n/a | no | n/a |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.00023 | 3.004 | 2.939 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.82964 | 0.00011 | 2.245 | 2.120 | no | yes |
| full_wcs_125_132 | 0.60 V | 0.60000 | 0.59904 | n/a | n/a | n/a | no |
| full_wcs_125_132 | trip − 50 mV | 0.82964 | 0.00011 | 2.653 | 2.528 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_sf_m40_120 | 0.00155 | 0.00160 | 0.40053 | 5.584 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_132 | 0.00155 | 0.00160 | 0.40053 | 5.826 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_108 | 0.00070 | 0.00071 | 0.40000 | 3.925 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.00070 | 0.00071 | 0.40000 | 4.115 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_132 | 0.00070 | 0.00071 | 0.40000 | 4.289 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_125_108 | 0.00036 | 0.00036 | 0.39231 | 3.230 | 1.07973 / 0.00000 / 1.07973 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.00036 | 0.00036 | 0.39763 | 3.403 | 1.19974 / 0.00000 / 1.19974 | 4.36 / 3.25 / 9.90 |
| full_sf_125_132 | 0.00036 | 0.00036 | 0.39844 | 3.561 | 1.31975 / 0.00000 / 1.31975 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_132 | 0.00086 | 0.00090 | 0.40034 | 4.879 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_108 | 0.00047 | 0.00047 | 0.39916 | 3.481 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_120 | 0.00047 | 0.00047 | 0.39970 | 3.629 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_132 | 0.00047 | 0.00047 | 0.39982 | 3.759 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_108 | 0.00028 | 0.00028 | 0.00095 | 2.868 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_120 | 0.00028 | 0.00028 | 0.21239 | 3.006 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_132 | 0.00028 | 0.00028 | 0.36180 | 3.132 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_108 | 0.00086 | 0.00090 | 0.40029 | 5.352 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.553 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_132 | 0.00334 | 0.27757 | 0.40047 | 11.231 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_108 | 0.00114 | 0.00120 | 0.40006 | 6.183 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_132 | 0.00114 | 0.00120 | 0.40006 | 6.714 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.00048 | 0.00048 | 0.39899 | 4.397 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_132 | 0.00048 | 0.00048 | 0.39902 | 4.808 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_sf_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -80.125 to 167.740 | -79.862 to 168.003 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 1.014 to 1.158 | 1.026 to 1.170 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 0.975 to 1.119 | 0.987 to 1.131 | 1.200 to 1.200 | yes | n/a |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9847672 to 0.9847778 | 2.607 to 3.517 | 2.622 to 3.532 | 0.985 to 0.985 | yes | yes |
| full_sf_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.666 to 1.894 | 0.681 to 1.909 | 0.994 to 1.006 | yes | n/a |
| full_sf_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.454 to 1.577 | 1.467 to 1.590 | 1.162 to 1.174 | yes | yes |
| full_sf_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -79.275 to 168.590 | -79.206 to 168.658 | 0.985 to 0.985 | yes | n/a |
| full_sf_m40_132 | return from 0.60 V | n/a | 0.984 to 1.129 | 0.995 to 1.140 | 1.320 to 1.320 | yes | n/a |
| full_sf_m40_132 | return from trip − 50 mV | n/a | 0.945 to 1.090 | 0.956 to 1.101 | 1.320 to 1.320 | yes | n/a |
| full_sf_m40_132 | 12 V/s recovery from 0.4 V | 0.9847672 to 0.9847778 | 2.607 to 3.517 | 2.622 to 3.532 | 0.985 to 0.985 | yes | yes |
| full_sf_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.666 to 1.894 | 0.681 to 1.909 | 0.994 to 1.006 | yes | n/a |
| full_sf_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.454 to 1.577 | 1.467 to 1.590 | 1.162 to 1.174 | yes | yes |
| full_sf_27_108 | 12 V/s startup | 0.98008 to 0.98281 | -61.868 to 185.996 | -61.853 to 186.012 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_108 | return from 0.60 V | n/a | 1.062 to 1.207 | 1.076 to 1.221 | 1.080 to 1.080 | yes | yes |
| full_sf_27_108 | return from trip − 50 mV | n/a | 1.023 to 1.168 | 1.037 to 1.182 | 1.080 to 1.080 | yes | yes |
| full_sf_27_108 | 12 V/s recovery from 0.4 V | 0.9821823 to 0.9821930 | 2.176 to 3.086 | 2.192 to 3.102 | 0.982 to 0.982 | yes | yes |
| full_sf_27_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.576 to 1.804 | 0.591 to 1.819 | 0.990 to 1.002 | yes | n/a |
| full_sf_27_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.375 to 1.498 | 1.389 to 1.512 | 1.080 to 1.080 | yes | yes |
| full_sf_27_120 | 12 V/s startup | 0.98008 to 0.98281 | -59.468 to 188.397 | -59.452 to 188.412 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 1.019 to 1.163 | 1.031 to 1.176 | 1.200 to 1.200 | yes | yes |
| full_sf_27_120 | return from trip − 50 mV | n/a | 0.978 to 1.123 | 0.991 to 1.135 | 1.200 to 1.200 | yes | n/a |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9821823 to 0.9821930 | 2.177 to 3.087 | 2.192 to 3.102 | 0.982 to 0.982 | yes | yes |
| full_sf_27_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.576 to 1.804 | 0.591 to 1.819 | 0.990 to 1.002 | yes | n/a |
| full_sf_27_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.464 to 1.587 | 1.479 to 1.602 | 1.160 to 1.172 | yes | yes |
| full_sf_27_132 | 12 V/s startup | 0.98008 to 0.98281 | -59.469 to 188.396 | -59.453 to 188.411 | 0.982 to 0.982 | yes | n/a |
| full_sf_27_132 | return from 0.60 V | n/a | 0.993 to 1.138 | 1.005 to 1.150 | 1.320 to 1.320 | yes | n/a |
| full_sf_27_132 | return from trip − 50 mV | n/a | 0.953 to 1.098 | 0.965 to 1.110 | 1.320 to 1.320 | yes | n/a |
| full_sf_27_132 | 12 V/s recovery from 0.4 V | 0.9821823 to 0.9821930 | 2.177 to 3.087 | 2.192 to 3.102 | 0.982 to 0.982 | yes | yes |
| full_sf_27_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.576 to 1.804 | 0.591 to 1.819 | 0.990 to 1.002 | yes | n/a |
| full_sf_27_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.464 to 1.587 | 1.479 to 1.602 | 1.160 to 1.172 | yes | yes |
| full_sf_125_108 | 12 V/s startup | 0.96914 to 0.97188 | -58.753 to 189.111 | -58.698 to 189.166 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_108 | return from 0.60 V | n/a | 1.103 to 1.248 | 1.119 to 1.264 | 1.080 to 1.080 | yes | yes |
| full_sf_125_108 | return from trip − 50 mV | n/a | 1.055 to 1.200 | 1.072 to 1.217 | 1.080 to 1.080 | yes | yes |
| full_sf_125_108 | 12 V/s recovery from 0.4 V | 0.9712555 to 0.9712662 | 1.960 to 2.870 | 2.015 to 2.925 | 0.971 to 0.971 | yes | yes |
| full_sf_125_108 | 100 µs paused startup | 0.96914 to 0.97188 | 0.952 to 2.180 | 0.969 to 2.197 | 0.984 to 0.996 | yes | n/a |
| full_sf_125_108 | 10 µs paused startup | 0.96914 to 0.97188 | 1.441 to 1.564 | 1.458 to 1.581 | 1.080 to 1.080 | yes | yes |
| full_sf_125_120 | 12 V/s startup | 0.96914 to 0.97188 | -58.753 to 189.111 | -58.698 to 189.166 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 1.070 to 1.215 | 1.087 to 1.232 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | return from trip − 50 mV | n/a | 1.021 to 1.165 | 1.037 to 1.182 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9712555 to 0.9712662 | 1.960 to 2.870 | 2.015 to 2.925 | 0.971 to 0.971 | yes | yes |
| full_sf_125_120 | 100 µs paused startup | 0.96914 to 0.97188 | 0.952 to 2.180 | 0.969 to 2.197 | 0.984 to 0.996 | yes | n/a |
| full_sf_125_120 | 10 µs paused startup | 0.96914 to 0.97188 | 1.543 to 1.666 | 1.563 to 1.686 | 1.159 to 1.171 | yes | yes |
| full_sf_125_132 | 12 V/s startup | 0.96914 to 0.97188 | -58.757 to 189.107 | -58.702 to 189.162 | 0.971 to 0.971 | yes | n/a |
| full_sf_125_132 | return from 0.60 V | n/a | 1.052 to 1.197 | 1.070 to 1.215 | 1.320 to 1.320 | yes | yes |
| full_sf_125_132 | return from trip − 50 mV | n/a | 1.004 to 1.148 | 1.022 to 1.166 | 1.320 to 1.320 | yes | yes |
| full_sf_125_132 | 12 V/s recovery from 0.4 V | 0.9712555 to 0.9712662 | 1.960 to 2.870 | 2.015 to 2.924 | 0.971 to 0.971 | yes | yes |
| full_sf_125_132 | 100 µs paused startup | 0.96914 to 0.97188 | 0.952 to 2.180 | 0.969 to 2.197 | 0.984 to 0.996 | yes | n/a |
| full_sf_125_132 | 10 µs paused startup | 0.96914 to 0.97188 | 1.543 to 1.666 | 1.563 to 1.686 | 1.159 to 1.171 | yes | yes |
| full_res_bcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -83.774 to 164.090 | -83.761 to 164.104 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_m40_132 | return from 0.60 V | n/a | 0.816 to 0.961 | 0.826 to 0.971 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | return from trip − 50 mV | n/a | 0.783 to 0.927 | 0.792 to 0.937 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9846283 to 0.9846390 | 2.334 to 3.244 | 2.348 to 3.258 | 0.985 to 0.985 | yes | yes |
| full_res_bcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.351 to 1.579 | 0.365 to 1.593 | 0.990 to 1.002 | yes | n/a |
| full_res_bcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.089 to 1.212 | 1.102 to 1.225 | 1.118 to 1.130 | yes | yes |
| full_res_bcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -70.680 to 177.185 | -70.657 to 177.207 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_108 | return from 0.60 V | n/a | 0.873 to 1.018 | 0.885 to 1.030 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_27_108 | return from trip − 50 mV | n/a | 0.841 to 0.986 | 0.853 to 0.998 | 1.080 to 1.080 | yes | no |
| full_res_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9793198 to 0.9793304 | 1.620 to 2.530 | 1.641 to 2.551 | 0.979 to 0.979 | yes | yes |
| full_res_bcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.219 to 1.447 | 0.233 to 1.461 | 0.983 to 0.995 | yes | n/a |
| full_res_bcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.057 to 1.180 | 1.070 to 1.193 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -70.680 to 177.185 | -70.657 to 177.207 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_120 | return from 0.60 V | n/a | 0.841 to 0.986 | 0.853 to 0.998 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | return from trip − 50 mV | n/a | 0.807 to 0.952 | 0.819 to 0.964 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9793198 to 0.9793304 | 1.620 to 2.530 | 1.641 to 2.551 | 0.979 to 0.979 | yes | yes |
| full_res_bcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.219 to 1.447 | 0.233 to 1.461 | 0.983 to 0.995 | yes | n/a |
| full_res_bcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.091 to 1.214 | 1.104 to 1.227 | 1.113 to 1.125 | yes | yes |
| full_res_bcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -70.677 to 177.188 | -70.656 to 177.209 | 0.979 to 0.979 | yes | n/a |
| full_res_bcs_27_132 | return from 0.60 V | n/a | 0.824 to 0.968 | 0.835 to 0.979 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | return from trip − 50 mV | n/a | 0.790 to 0.935 | 0.801 to 0.946 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9793198 to 0.9793304 | 1.620 to 2.530 | 1.641 to 2.551 | 0.979 to 0.979 | yes | yes |
| full_res_bcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.219 to 1.447 | 0.233 to 1.461 | 0.983 to 0.995 | yes | n/a |
| full_res_bcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.091 to 1.214 | 1.104 to 1.227 | 1.113 to 1.125 | yes | yes |
| full_res_bcs_125_108 | 12 V/s startup | 0.95000 to 0.95273 | -59.584 to 188.281 | -59.382 to 188.483 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_108 | return from 0.60 V | n/a | 0.904 to 1.049 | 0.919 to 1.064 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_125_108 | return from trip − 50 mV | n/a | 0.858 to 1.003 | 0.873 to 1.018 | 1.080 to 1.080 | yes | n/a |
| full_res_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9521042 to 0.9521149 | 2.086 to 2.996 | 2.211 to 3.121 | 0.952 to 0.952 | yes | yes |
| full_res_bcs_125_108 | 100 µs paused startup | 0.95000 to 0.95273 | 0.607 to 1.835 | 0.623 to 1.851 | 0.960 to 0.972 | yes | n/a |
| full_res_bcs_125_108 | 10 µs paused startup | 0.95000 to 0.95273 | 1.137 to 1.260 | 1.152 to 1.275 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_125_120 | 12 V/s startup | 0.95000 to 0.95273 | -59.584 to 188.281 | -59.382 to 188.483 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_120 | return from 0.60 V | n/a | 0.882 to 1.027 | 0.898 to 1.043 | 1.200 to 1.200 | yes | n/a |
| full_res_bcs_125_120 | return from trip − 50 mV | n/a | 0.836 to 0.980 | 0.852 to 0.996 | 1.200 to 1.200 | yes | no |
| full_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9521042 to 0.9521149 | 2.086 to 2.996 | 2.211 to 3.121 | 0.952 to 0.952 | yes | yes |
| full_res_bcs_125_120 | 100 µs paused startup | 0.95000 to 0.95273 | 0.607 to 1.835 | 0.623 to 1.851 | 0.960 to 0.972 | yes | n/a |
| full_res_bcs_125_120 | 10 µs paused startup | 0.95000 to 0.95273 | 1.154 to 1.276 | 1.171 to 1.294 | 1.093 to 1.105 | yes | yes |
| full_res_bcs_125_132 | 12 V/s startup | 0.95000 to 0.95273 | -59.530 to 188.335 | -59.403 to 188.462 | 0.952 to 0.952 | yes | n/a |
| full_res_bcs_125_132 | return from 0.60 V | n/a | 0.871 to 1.016 | 0.888 to 1.033 | 1.320 to 1.320 | yes | n/a |
| full_res_bcs_125_132 | return from trip − 50 mV | n/a | 0.827 to 0.972 | 0.844 to 0.989 | 1.320 to 1.320 | yes | no |
| full_res_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9521042 to 0.9521149 | 2.086 to 2.996 | 2.211 to 3.121 | 0.952 to 0.952 | yes | yes |
| full_res_bcs_125_132 | 100 µs paused startup | 0.95000 to 0.95273 | 0.607 to 1.835 | 0.623 to 1.851 | 0.960 to 0.972 | yes | n/a |
| full_res_bcs_125_132 | 10 µs paused startup | 0.95000 to 0.95273 | 1.154 to 1.276 | 1.171 to 1.294 | 1.093 to 1.105 | yes | yes |
| full_hbt_bcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -96.079 to 151.786 | -96.064 to 151.801 | 0.984 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_108 | return from 0.60 V | n/a | 0.971 to 1.116 | 0.985 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_m40_108 | return from trip − 50 mV | n/a | 0.934 to 1.078 | 0.947 to 1.092 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.935 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_hbt_bcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.268 to 1.390 | 1.281 to 1.404 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -97.843 to 150.021 | -97.829 to 150.036 | 0.984 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.930 to 1.075 | 0.942 to 1.087 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9844681 to 0.9844788 | 2.936 to 3.845 | 2.950 to 3.860 | 0.985 to 0.985 | yes | yes |
| full_hbt_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -140.873 to 106.991 | -140.558 to 107.307 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_132 | return from 0.60 V | n/a | 0.991 to 1.136 | 1.004 to 1.149 | 1.320 to 1.320 | yes | n/a |
| full_wcs_m40_132 | return from trip − 50 mV | n/a | 0.946 to 1.091 | 0.959 to 1.104 | 1.320 to 1.320 | yes | n/a |
| full_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9867325 to 0.9867432 | 3.003 to 3.913 | 3.022 to 3.932 | 0.987 to 0.987 | yes | yes |
| full_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 0.806 to 2.034 | 0.825 to 2.053 | 0.998 to 1.010 | yes | n/a |
| full_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 1.671 to 1.793 | 1.687 to 1.810 | 1.191 to 1.203 | yes | yes |
| full_wcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -142.772 to 105.093 | -142.752 to 105.112 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_108 | return from 0.60 V | n/a | 1.058 to 1.203 | 1.075 to 1.220 | 1.080 to 1.080 | yes | n/a |
| full_wcs_27_108 | return from trip − 50 mV | n/a | 1.012 to 1.157 | 1.030 to 1.174 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9839340 to 0.9839447 | 3.228 to 4.138 | 3.247 to 4.157 | 0.984 to 0.984 | yes | yes |
| full_wcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 1.058 to 2.286 | 1.077 to 2.305 | 0.998 to 1.010 | yes | yes |
| full_wcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.544 to 1.667 | 1.562 to 1.684 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -142.424 to 105.441 | -142.405 to 105.460 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_132 | return from 0.60 V | n/a | 0.990 to 1.134 | 1.004 to 1.148 | 1.320 to 1.320 | yes | n/a |
| full_wcs_27_132 | return from trip − 50 mV | n/a | 0.943 to 1.087 | 0.957 to 1.101 | 1.320 to 1.320 | yes | n/a |
| full_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9839340 to 0.9839447 | 3.228 to 4.138 | 3.247 to 4.157 | 0.984 to 0.984 | yes | yes |
| full_wcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 1.058 to 2.286 | 1.077 to 2.305 | 0.998 to 1.010 | yes | yes |
| full_wcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.671 to 1.794 | 1.688 to 1.811 | 1.188 to 1.200 | yes | yes |
| full_wcs_125_108 | 12 V/s startup | 0.96641 to 0.96914 | -49.378 to 198.486 | -49.312 to 198.553 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 1.076 to 1.221 | 1.094 to 1.239 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 1.019 to 1.163 | 1.037 to 1.182 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9686172 to 0.9686279 | 3.327 to 4.237 | 3.390 to 4.300 | 0.969 to 0.969 | yes | yes |
| full_wcs_125_108 | 100 µs paused startup | 0.96641 to 0.96914 | 1.132 to 2.360 | 1.152 to 2.380 | 0.983 to 0.995 | yes | yes |
| full_wcs_125_108 | 10 µs paused startup | 0.96641 to 0.96914 | 1.614 to 1.737 | 1.633 to 1.755 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_132 | 12 V/s startup | 0.96641 to 0.96914 | -49.380 to 198.484 | -49.318 to 198.547 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_132 | return from 0.60 V | n/a | 1.031 to 1.176 | 1.049 to 1.194 | 1.320 to 1.320 | yes | n/a |
| full_wcs_125_132 | return from trip − 50 mV | n/a | 0.973 to 1.118 | 0.991 to 1.136 | 1.320 to 1.320 | yes | n/a |
| full_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9686172 to 0.9686279 | 3.327 to 4.237 | 3.390 to 4.300 | 0.969 to 0.969 | yes | yes |
| full_wcs_125_132 | 100 µs paused startup | 0.96641 to 0.96914 | 1.132 to 2.360 | 1.152 to 2.380 | 0.983 to 0.995 | yes | yes |
| full_wcs_125_132 | 10 µs paused startup | 0.96641 to 0.96914 | 1.756 to 1.879 | 1.777 to 1.899 | 1.182 to 1.194 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_hbt_bcs_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569096, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_hbt_bcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569196, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_sf_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.082056, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_wcs_27_108`: 9 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0568612, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 9 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-27-return-sf-res-bcs-wcs/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-27-return-sf-res-bcs-wcs/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
