# Record 2026-12-30-split-c2-campaign: por_reset reset-path characterization

> **PARTIAL RECORD: 48 of 165 units have results.**

Candidate campaign, not the export's. The DUT is `sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38.spice` (the earlier rf550/C2 100 µm probe candidate with `C2` split into two 70.71 µm MIM devices, to meet the 5625 µm² per-device rule MIM.g). Its bytes were `design/por_reset.spice` in the worktree when the decks were submitted, so the DUT line below names that path; the committed export is unchanged. 48 of 165 units ran. The other 51 `full` units and all 33 `nocap` and 33 `nohys` controls have no result: their submissions were refused at the shared fleet's capacity or instance limits, or their launch timed out after 900 s, and were cancelled before the job deadline of the session that ran this.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `d0525c2d22e4d7b93027541fe7fc7015d01819b49c8a28d9f9cc790a53541d88`.
<!-- reset-path-verified-units: ["full_ff_125_108", "full_ff_125_120", "full_ff_125_132", "full_ff_27_108", "full_ff_27_120", "full_ff_27_132", "full_ff_m40_108", "full_ff_m40_120", "full_ff_m40_132", "full_fs_125_108", "full_fs_125_120", "full_fs_125_132", "full_fs_27_108", "full_fs_27_120", "full_fs_27_132", "full_fs_m40_108", "full_fs_m40_120", "full_fs_m40_132", "full_res_bcs_m40_108", "full_res_bcs_m40_120", "full_res_bcs_m40_132", "full_sf_125_108", "full_sf_125_120", "full_sf_125_132", "full_sf_27_108", "full_sf_27_120", "full_sf_27_132", "full_sf_m40_108", "full_sf_m40_120", "full_sf_m40_132", "full_ss_125_108", "full_ss_125_120", "full_ss_125_132", "full_ss_27_108", "full_ss_27_120", "full_ss_27_132", "full_ss_m40_108", "full_ss_m40_120", "full_ss_m40_132", "full_tt_125_108", "full_tt_125_120", "full_tt_125_132", "full_tt_27_108", "full_tt_27_120", "full_tt_27_132", "full_tt_m40_108", "full_tt_m40_120", "full_tt_m40_132"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/13`: klt-sim-cbbc67b47ade, c6i.4xlarge, pool of 8, 2575 s.
- Job `full/14`: klt-sim-34c055c3d0b5, c6i.4xlarge, pool of 8, 2602 s.
- Job `full/15`: klt-sim-89b8e80d47f9, c6i.4xlarge, pool of 8, 2584 s.
- Job `full/16`: klt-sim-5688b8ba6873, c6i.4xlarge, pool of 8, 2563 s.
- Job `full/17`: klt-sim-5889e1ab34fc, c7i.4xlarge, pool of 8, 2033 s.
- Job `full/18`: klt-sim-45f6a4a858d6, m6i.4xlarge, pool of 8, 2655 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 48 of the 99 `full` units: 48 in this record and 0 in earlier records. The other 51 still need the 10 ns return. 51 have no verified run on this DUT. The controls: `nocap` 0 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_ff_125_108 | 9.901 | 0.9724411 to 0.9724518 | -4.886 to -3.977 | -4.880 to -3.970 | 0.972 to 0.972 | outside |
| full_ff_125_120 | 9.901 | 0.9724411 to 0.9724518 | -4.886 to -3.977 | -4.880 to -3.970 | 0.972 to 0.972 | outside |
| full_ff_125_132 | 9.901 | 0.9724411 to 0.9724518 | -4.886 to -3.977 | -4.880 to -3.970 | 0.972 to 0.972 | outside |
| full_ff_27_108 | 9.901 | 0.9787750 to 0.9787857 | 2.329 to 3.239 | 2.334 to 3.244 | 0.979 to 0.979 | within |
| full_ff_27_120 | 9.901 | 0.9787750 to 0.9787857 | 2.329 to 3.239 | 2.334 to 3.244 | 0.979 to 0.979 | within |
| full_ff_27_132 | 9.901 | 0.9787750 to 0.9787857 | 2.329 to 3.239 | 2.334 to 3.244 | 0.979 to 0.979 | within |
| full_ff_m40_108 | 9.901 | 0.9832932 to 0.9833038 | 2.122 to 3.032 | 2.127 to 3.037 | 0.983 to 0.983 | within |
| full_ff_m40_120 | 9.901 | 0.9832932 to 0.9833038 | 2.122 to 3.032 | 2.127 to 3.037 | 0.983 to 0.983 | within |
| full_ff_m40_132 | 9.901 | 0.9832825 to 0.9832932 | 3.012 to 3.922 | 3.017 to 3.927 | 0.983 to 0.983 | within |
| full_fs_125_108 | 9.901 | 0.9583420 to 0.9583527 | -5.095 to -4.185 | -5.087 to -4.177 | 0.958 to 0.958 | outside |
| full_fs_125_120 | 9.901 | 0.9583420 to 0.9583527 | -5.095 to -4.186 | -5.087 to -4.177 | 0.958 to 0.958 | outside |
| full_fs_125_132 | 9.901 | 0.9583420 to 0.9583527 | -5.095 to -4.185 | -5.087 to -4.177 | 0.958 to 0.958 | outside |
| full_fs_27_108 | 9.901 | 0.9751541 to 0.9751648 | 2.428 to 3.338 | 2.435 to 3.345 | 0.975 to 0.975 | within |
| full_fs_27_120 | 9.901 | 0.9751541 to 0.9751648 | 2.428 to 3.338 | 2.435 to 3.345 | 0.975 to 0.975 | within |
| full_fs_27_132 | 9.901 | 0.9751541 to 0.9751648 | 2.428 to 3.338 | 2.435 to 3.345 | 0.975 to 0.975 | within |
| full_fs_m40_108 | 9.901 | 0.9840088 to 0.9840195 | 2.285 to 3.195 | 2.291 to 3.201 | 0.984 to 0.984 | within |
| full_fs_m40_120 | 9.901 | 0.9840088 to 0.9840195 | 2.285 to 3.195 | 2.291 to 3.201 | 0.984 to 0.984 | within |
| full_fs_m40_132 | 9.901 | 0.9840088 to 0.9840195 | 2.285 to 3.195 | 2.291 to 3.201 | 0.984 to 0.984 | within |
| full_res_bcs_m40_108 | 9.901 | 0.9854828 to 0.9854935 | 2.138 to 3.048 | 2.144 to 3.054 | 0.986 to 0.986 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9854721 to 0.9854828 | 3.028 to 3.938 | 3.034 to 3.944 | 0.986 to 0.986 | within |
| full_res_bcs_m40_132 | 9.901 | 0.9854828 to 0.9854935 | 2.138 to 3.048 | 2.144 to 3.054 | 0.986 to 0.986 | within |
| full_sf_125_108 | 9.901 | 0.9792130 to 0.9792236 | 3.411 to 4.321 | 3.418 to 4.328 | 0.979 to 0.979 | within |
| full_sf_125_120 | 9.901 | 0.9792130 to 0.9792236 | 3.411 to 4.321 | 3.418 to 4.328 | 0.979 to 0.979 | within |
| full_sf_125_132 | 9.901 | 0.9792130 to 0.9792236 | 3.411 to 4.321 | 3.418 to 4.328 | 0.979 to 0.979 | within |
| full_sf_27_108 | 9.901 | 0.9837204 to 0.9837311 | 3.310 to 4.219 | 3.315 to 4.225 | 0.984 to 0.984 | within |
| full_sf_27_120 | 9.901 | 0.9837204 to 0.9837311 | 3.310 to 4.219 | 3.315 to 4.225 | 0.984 to 0.984 | within |
| full_sf_27_132 | 9.901 | 0.9837204 to 0.9837311 | 3.309 to 4.219 | 3.315 to 4.225 | 0.984 to 0.984 | within |
| full_sf_m40_108 | 9.901 | 0.9854401 to 0.9854507 | 3.146 to 4.056 | 3.151 to 4.061 | 0.985 to 0.985 | within |
| full_sf_m40_120 | 9.901 | 0.9854401 to 0.9854507 | 3.146 to 4.056 | 3.151 to 4.061 | 0.985 to 0.985 | within |
| full_sf_m40_132 | 9.901 | 0.9854401 to 0.9854507 | 3.146 to 4.056 | 3.151 to 4.061 | 0.985 to 0.985 | within |
| full_ss_125_108 | 9.901 | 0.9787643 to 0.9787750 | 3.382 to 4.292 | 3.391 to 4.300 | 0.979 to 0.979 | within |
| full_ss_125_120 | 9.901 | 0.9787643 to 0.9787750 | 3.382 to 4.292 | 3.391 to 4.301 | 0.979 to 0.979 | within |
| full_ss_125_132 | 9.901 | 0.9787643 to 0.9787750 | 3.382 to 4.292 | 3.391 to 4.300 | 0.979 to 0.979 | within |
| full_ss_27_108 | 9.901 | 0.9853226 to 0.9853333 | 3.295 to 4.205 | 3.302 to 4.212 | 0.985 to 0.985 | within |
| full_ss_27_120 | 9.901 | 0.9853226 to 0.9853333 | 3.295 to 4.205 | 3.302 to 4.212 | 0.985 to 0.985 | within |
| full_ss_27_132 | 9.901 | 0.9853226 to 0.9853333 | 3.295 to 4.205 | 3.302 to 4.212 | 0.985 to 0.985 | within |
| full_ss_m40_108 | 9.901 | 0.9871277 to 0.9871384 | 2.823 to 3.733 | 2.830 to 3.739 | 0.987 to 0.987 | within |
| full_ss_m40_120 | 9.901 | 0.9871277 to 0.9871384 | 2.824 to 3.733 | 2.830 to 3.740 | 0.987 to 0.987 | within |
| full_ss_m40_132 | 9.901 | 0.9871277 to 0.9871384 | 2.824 to 3.733 | 2.830 to 3.740 | 0.987 to 0.987 | within |
| full_tt_125_108 | 9.901 | 0.9733063 to 0.9733170 | 3.540 to 4.450 | 3.547 to 4.457 | 0.973 to 0.973 | within |
| full_tt_125_120 | 9.901 | 0.9733063 to 0.9733170 | 3.539 to 4.449 | 3.547 to 4.457 | 0.973 to 0.973 | within |
| full_tt_125_132 | 9.901 | 0.9733063 to 0.9733170 | 3.539 to 4.449 | 3.547 to 4.457 | 0.973 to 0.973 | within |
| full_tt_27_108 | 9.901 | 0.9826416 to 0.9826523 | 3.056 to 3.966 | 3.062 to 3.972 | 0.983 to 0.983 | within |
| full_tt_27_120 | 9.901 | 0.9826416 to 0.9826523 | 3.056 to 3.965 | 3.062 to 3.972 | 0.983 to 0.983 | within |
| full_tt_27_132 | 9.901 | 0.9826523 to 0.9826630 | 2.165 to 3.075 | 2.172 to 3.082 | 0.983 to 0.983 | within |
| full_tt_m40_108 | 9.901 | 0.9853226 to 0.9853333 | 2.564 to 3.474 | 2.569 to 3.479 | 0.985 to 0.985 | within |
| full_tt_m40_120 | 9.901 | 0.9853226 to 0.9853333 | 2.564 to 3.474 | 2.569 to 3.479 | 0.985 to 0.985 | within |
| full_tt_m40_132 | 9.901 | 0.9853226 to 0.9853333 | 2.564 to 3.474 | 2.569 to 3.479 | 0.985 to 0.985 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 48 units with an earlier result keep every verdict before the return; 48 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_ff_125_108 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_108 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_108 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_108 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_108 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ff_125_108 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_108 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_108 | 4c, step to 0.4 V | unscored | within |
| full_ff_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_ff_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_125_108 | 4d, 100 µs paused startup | unscored | outside |
| full_ff_125_108 | 4d, 10 µs paused startup | within | outside |
| full_ff_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_120 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_120 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_120 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_120 | 4c, step to 0.4 V | unscored | within |
| full_ff_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_ff_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_125_120 | 4d, 10 µs paused startup | within | outside |
| full_ff_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_ff_125_132 | 4d, 100 µs paused startup | unscored | outside |
| full_ff_125_132 | 4d, 10 µs paused startup | within | outside |
| full_ff_27_108 | 4c, step to 0.4 V | outside | within |
| full_ff_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_ff_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_27_108 | 4d, 10 µs paused startup | within | outside |
| full_ff_27_120 | 4c, step to 0.4 V | outside | within |
| full_ff_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_ff_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_27_120 | 4d, 10 µs paused startup | within | outside |
| full_ff_27_132 | 4c, step to 0.4 V | outside | within |
| full_ff_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_ff_27_132 | 4d, 10 µs paused startup | within | outside |
| full_ff_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ff_m40_108 | 4c, step to 0.4 V | outside | within |
| full_ff_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_ff_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_ff_m40_120 | 4c, step to 0.4 V | outside | within |
| full_ff_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_ff_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_ff_m40_132 | 4c, step to 0.4 V | outside | within |
| full_ff_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_ff_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_108 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_108 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_108 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_108 | 4c, step to 0.4 V | outside | within |
| full_fs_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_108 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_120 | Row 3, one release and one assertion on the quasi-static sweep | within | outside |
| full_fs_125_120 | Paired hysteresis, 50 to 150 mV | outside | unscored |
| full_fs_125_120 | 4b, 3 µs fault at 0.60 V | within | unscored |
| full_fs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_fs_125_120 | 4c, step to 0.4 V | outside | unscored |
| full_fs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_120 | 4d, return from trip − 50 mV | outside | unscored |
| full_fs_125_120 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_132 | Row 3, one release and one assertion on the quasi-static sweep | within | outside |
| full_fs_125_132 | Paired hysteresis, 50 to 150 mV | outside | unscored |
| full_fs_125_132 | 4b, 3 µs fault at 0.60 V | within | unscored |
| full_fs_125_132 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_fs_125_132 | 4c, step to 0.4 V | outside | unscored |
| full_fs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_132 | 4d, return from trip − 50 mV | outside | unscored |
| full_fs_125_132 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_27_108 | 4c, step to 0.4 V | outside | within |
| full_fs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_fs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_27_120 | 4c, step to 0.4 V | outside | within |
| full_fs_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_fs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_27_132 | 4c, step to 0.4 V | outside | within |
| full_fs_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_fs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_fs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_sf_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_108 | 4c, step to 0.4 V | outside | within |
| full_sf_125_108 | 4d, return from 0.60 V | within | outside |
| full_sf_125_108 | 4d, return from trip − 50 mV | within | outside |
| full_sf_125_108 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_125_108 | 4d, 10 µs paused startup | within | outside |
| full_sf_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_120 | 4c, step to 0.4 V | outside | within |
| full_sf_125_120 | 4d, return from 0.60 V | within | outside |
| full_sf_125_120 | 4d, return from trip − 50 mV | within | outside |
| full_sf_125_120 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_125_120 | 4d, 10 µs paused startup | within | outside |
| full_sf_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_132 | 4c, step to 0.4 V | outside | within |
| full_sf_125_132 | 4d, return from 0.60 V | within | outside |
| full_sf_125_132 | 4d, return from trip − 50 mV | within | outside |
| full_sf_125_132 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_125_132 | 4d, 10 µs paused startup | within | outside |
| full_sf_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_108 | 4c, step to 0.4 V | outside | within |
| full_sf_27_108 | 4d, return from 0.60 V | within | outside |
| full_sf_27_108 | 4d, return from trip − 50 mV | within | outside |
| full_sf_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_27_108 | 4d, 10 µs paused startup | within | outside |
| full_sf_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_120 | 4c, step to 0.4 V | outside | within |
| full_sf_27_120 | 4d, return from 0.60 V | within | outside |
| full_sf_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_27_120 | 4d, 10 µs paused startup | within | outside |
| full_sf_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_132 | 4c, step to 0.4 V | outside | within |
| full_sf_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_sf_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_27_132 | 4d, 10 µs paused startup | within | outside |
| full_sf_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_108 | 4c, step to 0.4 V | outside | within |
| full_sf_m40_108 | 4d, return from 0.60 V | within | outside |
| full_sf_m40_108 | 4d, return from trip − 50 mV | within | outside |
| full_sf_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_sf_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_120 | 4c, step to 0.4 V | outside | within |
| full_sf_m40_120 | 4d, return from 0.60 V | within | outside |
| full_sf_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_sf_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_132 | 4c, step to 0.4 V | outside | within |
| full_sf_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_sf_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_ss_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_125_108 | 4c, step to 0.4 V | outside | within |
| full_ss_125_108 | 4d, return from 0.60 V | within | outside |
| full_ss_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_125_108 | 4d, 10 µs paused startup | within | outside |
| full_ss_125_120 | 4c, step to 0.4 V | outside | within |
| full_ss_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_ss_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_125_120 | 4d, 100 µs paused startup | unscored | outside |
| full_ss_125_120 | 4d, 10 µs paused startup | within | outside |
| full_ss_125_132 | 4c, step to 0.4 V | outside | within |
| full_ss_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_ss_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_125_132 | 4d, 100 µs paused startup | unscored | outside |
| full_ss_125_132 | 4d, 10 µs paused startup | within | outside |
| full_ss_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_27_108 | 4c, step to 0.4 V | outside | within |
| full_ss_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_ss_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_ss_27_108 | 4d, 10 µs paused startup | within | outside |
| full_ss_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_27_120 | 4c, step to 0.4 V | outside | within |
| full_ss_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_ss_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_ss_27_120 | 4d, 10 µs paused startup | within | outside |
| full_ss_27_132 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ss_27_132 | 4c, step to 0.4 V | outside | within |
| full_ss_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_ss_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_ss_27_132 | 4d, 10 µs paused startup | within | outside |
| full_ss_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_108 | 4c, step to 0.4 V | outside | within |
| full_ss_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_108 | 4d, return from 0.60 V | within | outside |
| full_ss_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_ss_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_120 | 4c, step to 0.4 V | outside | within |
| full_ss_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_ss_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_ss_m40_132 | Bisected rising trip, 0.92 to 1.06 V | unscored | within |
| full_ss_m40_132 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ss_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_132 | 4c, step to 0.4 V | outside | within |
| full_ss_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_ss_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_tt_125_108 | 4c, step to 0.4 V | outside | within |
| full_tt_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_tt_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_125_108 | 4d, 10 µs paused startup | within | outside |
| full_tt_125_120 | 4c, step to 0.4 V | outside | within |
| full_tt_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_tt_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_125_120 | 4d, 10 µs paused startup | within | outside |
| full_tt_125_132 | 4c, step to 0.4 V | outside | within |
| full_tt_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_tt_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_125_132 | 4d, 10 µs paused startup | within | outside |
| full_tt_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_27_108 | 4c, step to 0.4 V | outside | within |
| full_tt_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_tt_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_tt_27_108 | 4d, 10 µs paused startup | within | outside |
| full_tt_27_120 | 4c, step to 0.4 V | outside | within |
| full_tt_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_tt_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_tt_27_120 | 4d, 10 µs paused startup | within | outside |
| full_tt_27_132 | 4c, step to 0.4 V | outside | within |
| full_tt_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_tt_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_27_132 | 4d, 10 µs paused startup | within | outside |
| full_tt_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_m40_108 | 4c, step to 0.4 V | outside | within |
| full_tt_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_tt_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_tt_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_tt_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_m40_120 | 4c, step to 0.4 V | outside | within |
| full_tt_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_tt_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_tt_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_tt_m40_132 | 4c, step to 0.4 V | outside | within |
| full_tt_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_tt_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_tt_m40_132 | 4d, 10 µs paused startup | within | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_ff_125_108 | no | 0.90898 to 0.91172 V → 0.97188 to 0.97461 V | n/a → 0.921549 V | pin held to the step deadline 0.000092 V → 0.970131 V (+970038.9 µV) | 12 V/s startup reaching half-rail 75857.238 µs → 81028.916 µs (+5171677.2 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_125_120 | no | 0.90898 to 0.91172 V → 0.97188 to 0.97461 V | n/a → 0.921549 V | pin held to the step deadline 0.000092 V → 0.970131 V (+970038.9 µV) | 12 V/s startup reaching half-rail 75857.238 µs → 81028.916 µs (+5171677.3 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_125_132 | no | 0.90898 to 0.91172 V → 0.97188 to 0.97461 V | n/a | pin held to the step deadline 0.000092 V → 0.970131 V (+970038.9 µV) | 12 V/s startup reaching half-rail 75857.239 µs → 81024.293 µs (+5167053.9 ns) | 67 of 80 | now 12 V/s startup second half-rail crossing; now 12 V/s startup leaving valid low again |
| full_ff_27_108 | no | 0.96367 to 0.96641 V → 0.97734 to 0.98008 V | 0.862363 V → 0.892066 V | pin held to the step deadline 0.000072 V → 0.979952 V (+979880.5 µV) | 12 V/s startup leaving valid low 80513.616 µs → 81567.776 µs (+1054160.1 ns) | 72 of 91 | now falling decision residual |
| full_ff_27_120 | no | 0.96367 to 0.96641 V → 0.97734 to 0.98008 V | 0.862286 V → 0.892123 V | pin held to the step deadline 0.000072 V → 0.979952 V (+979880.5 µV) | 12 V/s startup reaching half-rail 80513.681 µs → 81560.948 µs (+1047267.0 ns) | 71 of 91 | now falling decision residual |
| full_ff_27_132 | no | 0.96367 to 0.96641 V → 0.97734 to 0.98008 V | 0.862363 V → 0.892037 V | pin held to the step deadline 0.000072 V → 0.979952 V (+979880.5 µV) | 12 V/s startup leaving valid low 80513.616 µs → 81566.073 µs (+1052456.7 ns) | 71 of 91 | now falling decision residual |
| full_ff_m40_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880397 V → 0.889904 V | pin held to the step deadline 0.000062 V → 0.985543 V (+985481.2 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 81939.502 µs (+210629.6 ns) | 71 of 91 | now falling decision residual |
| full_ff_m40_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880399 V → 0.889963 V | pin held to the step deadline 0.000062 V → 0.985543 V (+985481.2 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 81939.502 µs (+210629.6 ns) | 71 of 91 | now falling decision residual |
| full_ff_m40_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880407 V → 0.889974 V | pin held to the step deadline 0.000062 V → 0.985543 V (+985481.2 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 81934.283 µs (+205411.1 ns) | 72 of 91 | now falling decision residual |
| full_fs_125_108 | no | 0.87344 to 0.87617 V → 0.95820 to 0.96094 V | 0.866970 V → 0.913723 V | pin held to the step deadline 0.874642 V → 0.000058 V (-874583.5 µV) | 12 V/s startup leaving valid low 72799.211 µs → 79857.144 µs (+7057932.3 ns) | 74 of 91 | now falling decision residual |
| full_fs_125_120 | no | 0.87344 to 0.87617 V → 0.95820 to 0.96094 V | 0.866946 V → n/a | pin held to the step deadline 0.874642 V → 0.000058 V (-874583.5 µV) | 12 V/s startup reaching half-rail 72799.609 µs → 79850.957 µs (+7051347.9 ns) | 65 of 80 | no longer trip − 50 mV fault minimum pin; no longer trip − 50 mV fault pin at the start; no longer trip − 50 mV fault assertion time; no longer trip − 50 mV fault bottom; no longer 0.4 V step maximum pin; now 12 V/s startup second half-rail crossing; now 12 V/s startup leaving valid low again; no longer trip − 50 mV return margin at the end; no longer trip − 50 mV return reaching half-rail; no longer trip − 50 mV return pin at the start; no longer trip − 50 mV return leaving valid low; no longer falling decision; no longer pin at the step deadline |
| full_fs_125_132 | no | 0.87344 to 0.87617 V → 0.95820 to 0.96094 V | 0.866987 V → n/a | pin held to the step deadline 0.874642 V → 0.000058 V (-874583.5 µV) | 12 V/s startup reaching half-rail 72799.609 µs → 79852.842 µs (+7053233.3 ns) | 65 of 80 | no longer trip − 50 mV fault minimum pin; no longer trip − 50 mV fault pin at the start; no longer trip − 50 mV fault assertion time; no longer trip − 50 mV fault bottom; no longer 0.4 V step maximum pin; now 12 V/s startup second half-rail crossing; now 12 V/s startup leaving valid low again; no longer trip − 50 mV return margin at the end; no longer trip − 50 mV return reaching half-rail; no longer trip − 50 mV return pin at the start; no longer trip − 50 mV return leaving valid low; no longer falling decision; no longer pin at the step deadline |
| full_fs_27_108 | no | 0.95820 to 0.96094 V → 0.97461 to 0.97734 V | 0.831309 V → 0.863691 V | pin at the step deadline 0.399503 V → 0.000166 V (-399336.8 µV) | 12 V/s startup reaching half-rail 80029.764 µs → 81262.636 µs (+1232872.1 ns) | 71 of 91 | now falling decision residual |
| full_fs_27_120 | no | 0.95820 to 0.96094 V → 0.97461 to 0.97734 V | 0.831310 V → 0.863691 V | 0.4 V step maximum pin 0.399517 V → 0.000166 V (-399351.3 µV) | 12 V/s startup leaving valid low 80029.665 µs → 81266.132 µs (+1236466.5 ns) | 71 of 91 | now falling decision residual |
| full_fs_27_132 | no | 0.95820 to 0.96094 V → 0.97461 to 0.97734 V | 0.831403 V → 0.863692 V | 0.4 V step maximum pin 0.399522 V → 0.000166 V (-399355.9 µV) | 12 V/s startup reaching half-rail 80029.403 µs → 81262.457 µs (+1233054.1 ns) | 71 of 91 | now falling decision residual |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.873468 V → 0.878923 V | pin held to the step deadline 0.000062 V → 0.985545 V (+985482.8 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82003.004 µs (+222454.1 ns) | 50 of 91 | now falling decision residual |
| full_fs_m40_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.873491 V → 0.878869 V | pin held to the step deadline 0.000062 V → 0.985545 V (+985482.8 µV) | 12 V/s startup leaving valid low 81780.536 µs → 82003.715 µs (+223179.7 ns) | 51 of 91 | now falling decision residual |
| full_fs_m40_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.873537 V → 0.878935 V | pin held to the step deadline 0.000062 V → 0.985545 V (+985482.8 µV) | 12 V/s startup leaving valid low 81780.719 µs → 82003.798 µs (+223079.0 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_bcs_m40_108 | no | unchanged | 0.894733 V → 0.895762 V | 1 µs dip margin -0.539937 V → 0.292302 V (+832239.6 µV) | 12 V/s startup reaching half-rail 82055.217 µs → 82120.950 µs (+65733.2 ns) | 43 of 87 | now falling decision residual |
| full_res_bcs_m40_120 | no | unchanged | 0.894778 V → 0.895753 V | 1 µs dip margin -0.599938 V → 0.290354 V (+890291.7 µV) | 12 V/s startup reaching half-rail 82054.363 µs → 82120.950 µs (+66586.3 ns) | 45 of 91 | now falling decision residual |
| full_res_bcs_m40_132 | no | unchanged | 0.894780 V → 0.895860 V | 1 µs dip margin -0.659937 V → 0.288638 V (+948574.8 µV) | 12 V/s startup reaching half-rail 82054.196 µs → 82125.647 µs (+71451.0 ns) | 43 of 87 | now falling decision residual |
| full_sf_125_108 | no | 0.96914 to 0.97188 V → 0.97734 to 0.98008 V | 0.896683 V → 0.903043 V | pin held to the step deadline 0.000096 V → 0.979504 V (+979407.1 µV) | 12 V/s startup reaching half-rail 80940.885 µs → 81597.665 µs (+656780.3 ns) | 74 of 87 | now falling decision residual |
| full_sf_125_120 | no | 0.96914 to 0.97188 V → 0.97734 to 0.98008 V | 0.896606 V → 0.903043 V | pin held to the step deadline 0.000096 V → 0.979504 V (+979407.1 µV) | 12 V/s startup reaching half-rail 80940.885 µs → 81597.665 µs (+656780.3 ns) | 74 of 87 | now falling decision residual |
| full_sf_125_132 | no | 0.96914 to 0.97188 V → 0.97734 to 0.98008 V | 0.896699 V → 0.903043 V | pin held to the step deadline 0.000096 V → 0.979504 V (+979407.1 µV) | 12 V/s startup reaching half-rail 80940.882 µs → 81598.542 µs (+657659.3 ns) | 74 of 87 | now falling decision residual |
| full_sf_27_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.893710 V → 0.896310 V | pin held to the step deadline 0.000075 V → 0.985539 V (+985463.8 µV) | 12 V/s startup reaching half-rail 81851.589 µs → 81975.619 µs (+124029.9 ns) | 71 of 87 | now falling decision residual |
| full_sf_27_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.893706 V → 0.896320 V | pin held to the step deadline 0.000075 V → 0.985539 V (+985463.8 µV) | 12 V/s startup reaching half-rail 81851.568 µs → 81975.619 µs (+124050.9 ns) | 71 of 87 | now falling decision residual |
| full_sf_27_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.893708 V → 0.896340 V | pin held to the step deadline 0.000075 V → 0.985539 V (+985463.8 µV) | 12 V/s startup reaching half-rail 81851.597 µs → 81974.284 µs (+122686.7 ns) | 71 of 87 | now falling decision residual |
| full_sf_m40_108 | no | unchanged | 0.897401 V → 0.897570 V | 1 µs dip margin -0.539932 V → 0.293225 V (+833156.8 µV) | 12 V/s startup reaching half-rail 82067.128 µs → 82120.950 µs (+53822.1 ns) | 41 of 91 | now falling decision residual |
| full_sf_m40_120 | no | unchanged | 0.897401 V → 0.897526 V | 1 µs dip margin -0.599930 V → 0.291603 V (+891533.0 µV) | 12 V/s startup reaching half-rail 82059.044 µs → 82120.950 µs (+61905.2 ns) | 41 of 91 | now falling decision residual |
| full_sf_m40_132 | no | unchanged | 0.897337 V → 0.897660 V | 1 µs dip margin -0.659922 V → 0.289929 V (+949850.9 µV) | 12 V/s startup reaching half-rail 82059.581 µs → 82121.384 µs (+61803.5 ns) | 40 of 87 | now falling decision residual |
| full_ss_125_108 | no | 0.96914 to 0.97188 V → 0.97734 to 0.98008 V | 0.881058 V → 0.896631 V | pin held to the step deadline 0.000100 V → 0.979806 V (+979706.0 µV) | 12 V/s startup reaching half-rail 80826.685 µs → 81560.953 µs (+734267.7 ns) | 72 of 87 | now falling decision residual |
| full_ss_125_120 | no | 0.96914 to 0.97188 V → 0.97734 to 0.98008 V | 0.881061 V → 0.896608 V | pin held to the step deadline 0.000100 V → 0.979806 V (+979706.0 µV) | 12 V/s startup reaching half-rail 80826.685 µs → 81560.953 µs (+734267.7 ns) | 72 of 87 | now falling decision residual |
| full_ss_125_132 | no | 0.96914 to 0.97188 V → 0.97734 to 0.98008 V | 0.881073 V → 0.896615 V | pin held to the step deadline 0.000100 V → 0.979806 V (+979706.0 µV) | 12 V/s startup reaching half-rail 80826.668 µs → 81562.695 µs (+736026.9 ns) | 72 of 87 | now falling decision residual |
| full_ss_27_108 | no | unchanged | 0.893683 V → 0.894873 V | 1 µs dip margin -0.538626 V → 0.289463 V (+828089.7 µV) | 12 V/s startup reaching half-rail 82018.669 µs → 82110.951 µs (+92281.7 ns) | 59 of 87 | now falling decision residual |
| full_ss_27_120 | no | unchanged | 0.893683 V → 0.894872 V | 0.4 V step maximum pin 0.400083 V → 0.000567 V (-399515.1 µV) | 12 V/s startup reaching half-rail 82018.669 µs → 82110.951 µs (+92281.7 ns) | 59 of 87 | now falling decision residual |
| full_ss_27_132 | no | unchanged | 0.893683 V → 0.894896 V | 0.4 V step maximum pin 0.400083 V → 0.000568 V (-399515.1 µV) | 12 V/s startup reaching half-rail 82018.639 µs → 82104.284 µs (+85644.9 ns) | 41 of 87 | now falling decision residual |
| full_ss_m40_108 | no | unchanged | 0.899257 V → 0.898963 V | 1 µs dip margin -0.539881 V → 0.289737 V (+829618.1 µV) | 12 V/s startup leaving valid low 82240.111 µs → 82262.418 µs (+22306.9 ns) | 43 of 91 | now falling decision residual |
| full_ss_m40_120 | no | unchanged | 0.899323 V → 0.898963 V | 1 µs dip margin -0.593192 V → 0.287452 V (+880643.4 µV) | 12 V/s startup leaving valid low 82240.111 µs → 82262.489 µs (+22377.9 ns) | 41 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_ss_m40_132 | no | n/a → 0.98555 to 0.98828 V | 0.899323 V → 0.898963 V | 0.60 V return pin at the start 0.600306 V → 0.000093 V (-600212.5 µV) | 12 V/s startup reaching half-rail 82241.598 µs → 82262.539 µs (+20940.8 ns) | 40 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual; now rising midpoint; now rising bracket, high end; now pin at the high search hold; now rising bracket, low end |
| full_tt_125_108 | no | 0.94727 to 0.95000 V → 0.97188 to 0.97461 V | 0.891763 V → 0.907723 V | pin held to the step deadline 0.000094 V → 0.973205 V (+973110.9 µV) | 12 V/s startup reaching half-rail 79103.023 µs → 81107.989 µs (+2004965.9 ns) | 74 of 91 | now falling decision residual |
| full_tt_125_120 | no | 0.94727 to 0.95000 V → 0.97188 to 0.97461 V | 0.891731 V → 0.907660 V | pin held to the step deadline 0.000094 V → 0.973205 V (+973110.9 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81110.770 µs (+2008022.5 ns) | 74 of 91 | now falling decision residual |
| full_tt_125_132 | no | 0.94727 to 0.95000 V → 0.97188 to 0.97461 V | 0.891763 V → 0.907660 V | pin held to the step deadline 0.000094 V → 0.973205 V (+973110.9 µV) | 12 V/s startup reaching half-rail 79103.088 µs → 81104.287 µs (+2001198.9 ns) | 74 of 91 | now falling decision residual |
| full_tt_27_108 | no | 0.97734 to 0.98008 V → 0.98008 to 0.98281 V | 0.880128 V → 0.890335 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.5 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 81885.639 µs (+319169.3 ns) | 71 of 91 | now falling decision residual |
| full_tt_27_120 | no | 0.97734 to 0.98008 V → 0.98008 to 0.98281 V | 0.880123 V → 0.890336 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.5 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 81886.541 µs (+320070.5 ns) | 71 of 91 | now falling decision residual |
| full_tt_27_132 | no | 0.97734 to 0.98008 V → 0.98008 to 0.98281 V | 0.880129 V → 0.890335 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.5 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 81884.284 µs (+317812.3 ns) | 71 of 91 | now falling decision residual |
| full_tt_m40_108 | no | unchanged | 0.894283 V → 0.895380 V | 1 µs dip margin -0.539839 V → 0.292124 V (+831962.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82111.360 µs (+68945.7 ns) | 44 of 91 | now falling decision residual |
| full_tt_m40_120 | no | unchanged | 0.894298 V → 0.895372 V | 1 µs dip margin -0.390342 V → 0.290431 V (+680773.4 µV) | 12 V/s startup leaving valid low 82042.399 µs → 82109.549 µs (+67149.4 ns) | 44 of 91 | now falling decision residual |
| full_tt_m40_132 | no | unchanged | 0.894298 V → 0.895363 V | 0.4 V step maximum pin 0.400291 V → 0.000428 V (-399862.5 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82112.551 µs (+71011.4 ns) | 42 of 91 | now falling decision residual |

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
| Bisected rising trip, 0.92 to 1.06 V | 48 | 0 | 0 | 51 |
| Rising trip, 100 µs paused startup | 48 | 0 | 0 | 51 |
| Rising trip, 10 µs paused startup | 48 | 0 | 0 | 51 |
| Row 3, one release and one assertion on the quasi-static sweep | 45 | 3 | 0 | 51 |
| Paired hysteresis, 50 to 150 mV | 44 | 1 | 3 | 51 |
| 4a, high through the 1 µs dip and 10 µs recovery | 48 | 0 | 0 | 51 |
| 4b, 3 µs fault at 0.60 V | 45 | 0 | 3 | 51 |
| 4b, 3 µs fault at falling trip − 50 mV | 45 | 0 | 3 | 51 |
| 4c, step to 0.4 V | 45 | 0 | 3 | 51 |
| 4c, cold 100 µs ramp | 48 | 0 | 0 | 51 |
| 4c, cold 10 µs ramp | 48 | 0 | 0 | 51 |
| Released high without pull-up | 48 | 0 | 0 | 51 |
| 4d, 12 V/s startup | 0 | 3 | 45 | 51 |
| 4d, return from 0.60 V | 0 | 48 | 0 | 51 |
| 4d, return from trip − 50 mV | 0 | 45 | 3 | 51 |
| 4d, 12 V/s recovery from 0.4 V | 42 | 6 | 0 | 51 |
| 4d, 100 µs paused startup | 0 | 21 | 27 | 51 |
| 4d, 10 µs paused startup | 0 | 48 | 0 | 51 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89538 | 88.80 | n/a | 0.895 | 5.497 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89537 | 88.81 | n/a | 0.895 | 6.361 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89536 | 88.82 | n/a | 0.895 | 7.246 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_108 | 0.98008 to 0.98281 | 0.98145 | 0.89034 | 91.11 | n/a | 0.890 | 5.625 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_120 | 0.98008 to 0.98281 | 0.98145 | 0.89034 | 91.11 | n/a | 0.890 | 6.455 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_132 | 0.98008 to 0.98281 | 0.98145 | 0.89034 | 91.11 | n/a | 0.890 | 7.309 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_108 | 0.97188 to 0.97461 | 0.97324 | 0.90772 | 65.52 | n/a | 0.908 | 9.096 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_120 | 0.97188 to 0.97461 | 0.97324 | 0.90766 | 65.58 | n/a | 0.908 | 10.106 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_132 | 0.97188 to 0.97461 | 0.97324 | 0.90766 | 65.58 | n/a | 0.908 | 11.161 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ss_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89896 | 87.95 | n/a | 0.899 | 5.267 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89896 | 87.95 | n/a | 0.899 | 6.123 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89896 | 87.95 | n/a | 0.899 | 6.997 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89487 | 89.31 | n/a | 0.895 | 5.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89487 | 89.31 | n/a | 0.895 | 6.136 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89490 | 89.28 | n/a | 0.895 | 6.968 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_108 | 0.97734 to 0.98008 | 0.97871 | 0.89663 | 82.08 | n/a | 0.897 | 6.168 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.97734 to 0.98008 | 0.97871 | 0.89661 | 82.10 | n/a | 0.897 | 6.971 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_132 | 0.97734 to 0.98008 | 0.97871 | 0.89661 | 82.10 | n/a | 0.897 | 7.797 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.88990 | 94.28 | n/a | 0.890 | 5.740 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.88996 | 94.22 | n/a | 0.890 | 6.627 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.88997 | 94.21 | n/a | 0.890 | 7.545 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.89207 | 86.65 | n/a | 0.892 | 6.181 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.89212 | 86.59 | n/a | 0.892 | 7.070 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.89204 | 86.67 | n/a | 0.892 | 8.004 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_108 | 0.97188 to 0.97461 | 0.97324 | 0.92155 | 51.69 | n/a | 0.922 | 17.563 | 0.000 / 1.296 | 2 / 2 | yes |
| full_ff_125_120 | 0.97188 to 0.97461 | 0.97324 | 0.92155 | 51.69 | n/a | 0.922 | 19.381 | 0.000 / 1.296 | 2 / 2 | yes |
| full_ff_125_132 | 0.97188 to 0.97461 | 0.97324 | n/a | n/a | n/a | 0.922 | 21.572 | 0.000 / 1.296 | 2 / 4 | no |
| full_sf_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89757 | 86.61 | n/a | 0.898 | 5.384 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89753 | 86.65 | n/a | 0.898 | 6.243 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89766 | 86.52 | n/a | 0.898 | 7.122 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89631 | 87.87 | n/a | 0.896 | 5.463 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89632 | 87.86 | n/a | 0.896 | 6.282 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89634 | 87.84 | n/a | 0.896 | 7.124 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_108 | 0.97734 to 0.98008 | 0.97871 | 0.90304 | 75.67 | n/a | 0.903 | 7.339 | 0.000 / 1.299 | 2 / 2 | yes |
| full_sf_125_120 | 0.97734 to 0.98008 | 0.97871 | 0.90304 | 75.67 | n/a | 0.903 | 8.239 | 0.000 / 1.299 | 2 / 2 | yes |
| full_sf_125_132 | 0.97734 to 0.98008 | 0.97871 | 0.90304 | 75.67 | n/a | 0.903 | 9.181 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.87892 | 105.26 | n/a | 0.879 | 5.608 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.87887 | 105.31 | n/a | 0.879 | 6.480 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.87893 | 105.24 | n/a | 0.879 | 7.377 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_108 | 0.97461 to 0.97734 | 0.97598 | 0.86369 | 112.29 | n/a | 0.864 | 5.831 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.97461 to 0.97734 | 0.97598 | 0.86369 | 112.29 | n/a | 0.864 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_132 | 0.97461 to 0.97734 | 0.97598 | 0.86369 | 112.28 | n/a | 0.864 | 7.559 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_108 | 0.95820 to 0.96094 | 0.95957 | 0.91372 | 45.85 | n/a | 0.914 | 11.868 | 0.000 / 1.298 | 2 / 2 | yes |
| full_fs_125_120 | 0.95820 to 0.96094 | 0.95957 | n/a | n/a | n/a | 0.914 | 13.062 | 0.000 / 1.298 | 2 / 4 | no |
| full_fs_125_132 | 0.95820 to 0.96094 | 0.95957 | n/a | n/a | n/a | 0.914 | 14.310 | 0.000 / 1.298 | 2 / 4 | no |
| full_res_bcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89576 | 88.42 | n/a | 0.896 | 6.036 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89575 | 88.43 | n/a | 0.896 | 6.982 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89586 | 88.32 | n/a | 0.896 | 7.951 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_108 | 0.60000 | 0.00031 | 0.292 | yes |
| full_tt_m40_120 | 0.60000 | 0.00033 | 0.290 | yes |
| full_tt_m40_132 | 0.60000 | -0.00001 | 0.289 | yes |
| full_tt_27_108 | 0.59995 | 0.00043 | 0.292 | yes |
| full_tt_27_120 | 0.59995 | 0.00045 | 0.290 | yes |
| full_tt_27_132 | 0.59995 | 0.00019 | 0.288 | yes |
| full_tt_125_108 | 0.59751 | 0.00067 | 0.289 | yes |
| full_tt_125_120 | 0.59751 | 0.00069 | 0.287 | yes |
| full_tt_125_132 | 0.59751 | 0.00053 | 0.286 | yes |
| full_ss_m40_108 | 0.60000 | 0.00030 | 0.290 | yes |
| full_ss_m40_120 | 0.60000 | 0.00032 | 0.287 | yes |
| full_ss_m40_132 | 0.60000 | -0.00002 | 0.285 | yes |
| full_ss_27_108 | 0.59999 | 0.00043 | 0.289 | yes |
| full_ss_27_120 | 0.59999 | 0.00046 | 0.287 | yes |
| full_ss_27_132 | 0.59999 | 0.00023 | 0.285 | yes |
| full_ss_125_108 | 0.59944 | 0.00069 | 0.289 | yes |
| full_ss_125_120 | 0.59945 | 0.00072 | 0.287 | yes |
| full_ss_125_132 | 0.59945 | 0.00065 | 0.285 | yes |
| full_ff_m40_108 | 0.59999 | 0.00031 | 0.294 | yes |
| full_ff_m40_120 | 0.59999 | 0.00032 | 0.292 | yes |
| full_ff_m40_132 | 0.59999 | 0.00004 | 0.291 | yes |
| full_ff_27_108 | 0.59978 | 0.00043 | 0.293 | yes |
| full_ff_27_120 | 0.59978 | 0.00044 | 0.292 | yes |
| full_ff_27_132 | 0.59978 | 0.00021 | 0.290 | yes |
| full_ff_125_108 | 0.59278 | 0.00064 | 0.286 | yes |
| full_ff_125_120 | 0.59279 | 0.00065 | 0.285 | yes |
| full_ff_125_132 | 0.59280 | 0.00059 | 0.283 | yes |
| full_sf_m40_108 | 0.60000 | 0.00034 | 0.293 | yes |
| full_sf_m40_120 | 0.60000 | 0.00036 | 0.292 | yes |
| full_sf_m40_132 | 0.60000 | 0.00001 | 0.290 | yes |
| full_sf_27_108 | 0.59999 | 0.00047 | 0.293 | yes |
| full_sf_27_120 | 0.59999 | 0.00048 | 0.291 | yes |
| full_sf_27_132 | 0.59999 | 0.00030 | 0.289 | yes |
| full_sf_125_108 | 0.59903 | 0.00071 | 0.292 | yes |
| full_sf_125_120 | 0.59904 | 0.00073 | 0.290 | yes |
| full_sf_125_132 | 0.59904 | 0.00070 | 0.288 | yes |
| full_fs_m40_108 | 0.60000 | 0.00028 | 0.291 | yes |
| full_fs_m40_120 | 0.60000 | 0.00030 | 0.289 | yes |
| full_fs_m40_132 | 0.60000 | -0.00002 | 0.287 | yes |
| full_fs_27_108 | 0.59986 | 0.00040 | 0.291 | yes |
| full_fs_27_120 | 0.59986 | 0.00042 | 0.289 | yes |
| full_fs_27_132 | 0.59986 | 0.00014 | 0.286 | yes |
| full_fs_125_108 | 0.59472 | 0.00063 | 0.286 | yes |
| full_fs_125_120 | 0.59472 | 0.00065 | 0.284 | yes |
| full_fs_125_132 | 0.59473 | 0.00051 | 0.282 | yes |
| full_res_bcs_m40_108 | 0.60000 | 0.00029 | 0.292 | yes |
| full_res_bcs_m40_120 | 0.60000 | 0.00031 | 0.290 | yes |
| full_res_bcs_m40_132 | 0.60000 | 0.00003 | 0.289 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_tt_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_tt_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ff_125_132 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| full_sf_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_sf_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| full_fs_125_132 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| full_res_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.627 | 1.565 | no | yes |
| full_tt_m40_108 | trip − 50 mV | 0.84538 | 0.00004 | 1.918 | 1.793 | no | yes |
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.703 | 1.629 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.84537 | 0.00004 | 1.986 | 1.861 | no | yes |
| full_tt_m40_132 | 0.60 V | 0.60000 | 0.00007 | 1.769 | 1.687 | no | yes |
| full_tt_m40_132 | trip − 50 mV | 0.84536 | 0.00004 | 2.046 | 1.921 | no | yes |
| full_tt_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.826 | 1.763 | no | yes |
| full_tt_27_108 | trip − 50 mV | 0.84034 | 0.00004 | 2.074 | 1.949 | no | yes |
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.898 | 1.823 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.84034 | 0.00004 | 2.141 | 2.016 | no | yes |
| full_tt_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.960 | 1.877 | no | yes |
| full_tt_27_132 | trip − 50 mV | 0.84034 | 0.00004 | 2.198 | 2.073 | no | yes |
| full_tt_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.204 | 2.147 | no | yes |
| full_tt_125_108 | trip − 50 mV | 0.85772 | 0.00005 | 2.357 | 2.232 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.272 | 2.201 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.85766 | 0.00005 | 2.420 | 2.295 | no | yes |
| full_tt_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.328 | 2.248 | no | yes |
| full_tt_125_132 | trip − 50 mV | 0.85766 | 0.00005 | 2.472 | 2.347 | no | yes |
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.00009 | 1.492 | 1.432 | no | yes |
| full_ss_m40_108 | trip − 50 mV | 0.84896 | 0.00004 | 1.755 | 1.630 | no | yes |
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.00009 | 1.572 | 1.499 | no | yes |
| full_ss_m40_120 | trip − 50 mV | 0.84896 | 0.00004 | 1.823 | 1.698 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.00009 | 1.644 | 1.563 | no | yes |
| full_ss_m40_132 | trip − 50 mV | 0.84896 | 0.00004 | 1.887 | 1.762 | no | yes |
| full_ss_27_108 | 0.60 V | 0.60000 | 0.00008 | 1.628 | 1.567 | no | yes |
| full_ss_27_108 | trip − 50 mV | 0.84487 | 0.00004 | 1.903 | 1.778 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00008 | 1.707 | 1.633 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.84487 | 0.00004 | 1.972 | 1.847 | no | yes |
| full_ss_27_132 | 0.60 V | 0.60000 | 0.00008 | 1.778 | 1.695 | no | yes |
| full_ss_27_132 | trip − 50 mV | 0.84490 | 0.00004 | 2.035 | 1.910 | no | yes |
| full_ss_125_108 | 0.60 V | 0.60000 | 0.00008 | 1.995 | 1.934 | no | yes |
| full_ss_125_108 | trip − 50 mV | 0.84663 | 0.00005 | 2.188 | 2.063 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.00008 | 2.071 | 1.997 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.84661 | 0.00005 | 2.259 | 2.134 | no | yes |
| full_ss_125_132 | 0.60 V | 0.60000 | 0.00008 | 2.140 | 2.058 | no | yes |
| full_ss_125_132 | trip − 50 mV | 0.84661 | 0.00005 | 2.322 | 2.197 | no | yes |
| full_ff_m40_108 | 0.60 V | 0.60000 | 0.00005 | 1.820 | 1.757 | no | yes |
| full_ff_m40_108 | trip − 50 mV | 0.83990 | 0.00003 | 2.085 | 1.960 | no | yes |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00005 | 1.884 | 1.809 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.83996 | 0.00003 | 2.146 | 2.021 | no | yes |
| full_ff_m40_132 | 0.60 V | 0.60000 | 0.00005 | 1.935 | 1.852 | no | yes |
| full_ff_m40_132 | trip − 50 mV | 0.83997 | 0.00003 | 2.196 | 2.071 | no | yes |
| full_ff_27_108 | 0.60 V | 0.60000 | 0.00005 | 2.044 | 1.982 | no | yes |
| full_ff_27_108 | trip − 50 mV | 0.84206 | 0.00004 | 2.261 | 2.136 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00005 | 2.100 | 2.025 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.84212 | 0.00004 | 2.317 | 2.192 | no | yes |
| full_ff_27_132 | 0.60 V | 0.60000 | 0.00005 | 2.140 | 2.057 | no | yes |
| full_ff_27_132 | trip − 50 mV | 0.84204 | 0.00004 | 2.358 | 2.233 | no | yes |
| full_ff_125_108 | 0.60 V | 0.60000 | 0.00006 | 2.350 | 2.295 | no | yes |
| full_ff_125_108 | trip − 50 mV | 0.87155 | 0.00005 | 2.436 | 2.311 | no | yes |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00006 | 2.390 | 2.322 | no | yes |
| full_ff_125_120 | trip − 50 mV | 0.87155 | 0.00005 | 2.480 | 2.355 | no | yes |
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00006 | 2.407 | n/a | no | n/a |
| full_ff_125_132 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_sf_m40_108 | 0.60 V | 0.60000 | 0.00008 | 1.631 | 1.570 | no | yes |
| full_sf_m40_108 | trip − 50 mV | 0.84757 | 0.00004 | 1.922 | 1.797 | no | yes |
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00008 | 1.708 | 1.635 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.84753 | 0.00004 | 1.991 | 1.866 | no | yes |
| full_sf_m40_132 | 0.60 V | 0.60000 | 0.00008 | 1.778 | 1.696 | no | yes |
| full_sf_m40_132 | trip − 50 mV | 0.84766 | 0.00004 | 2.052 | 1.927 | no | yes |
| full_sf_27_108 | 0.60 V | 0.60000 | 0.00007 | 1.819 | 1.758 | no | yes |
| full_sf_27_108 | trip − 50 mV | 0.84631 | 0.00004 | 2.063 | 1.938 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00007 | 1.895 | 1.821 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.84632 | 0.00004 | 2.131 | 2.006 | no | yes |
| full_sf_27_132 | 0.60 V | 0.60000 | 0.00007 | 1.963 | 1.880 | no | yes |
| full_sf_27_132 | trip − 50 mV | 0.84634 | 0.00004 | 2.192 | 2.067 | no | yes |
| full_sf_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.168 | 2.109 | no | yes |
| full_sf_125_108 | trip − 50 mV | 0.85304 | 0.00005 | 2.297 | 2.172 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.242 | 2.169 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.85304 | 0.00005 | 2.364 | 2.239 | no | yes |
| full_sf_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.306 | 2.225 | no | yes |
| full_sf_125_132 | trip − 50 mV | 0.85304 | 0.00005 | 2.423 | 2.298 | no | yes |
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00006 | 1.622 | 1.557 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.82892 | 0.00003 | 1.904 | 1.779 | no | yes |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.00006 | 1.695 | 1.617 | no | yes |
| full_fs_m40_120 | trip − 50 mV | 0.82887 | 0.00003 | 1.971 | 1.846 | no | yes |
| full_fs_m40_132 | 0.60 V | 0.60000 | 0.00006 | 1.757 | 1.672 | no | yes |
| full_fs_m40_132 | trip − 50 mV | 0.82893 | 0.00003 | 2.029 | 1.904 | no | yes |
| full_fs_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.829 | 1.760 | no | yes |
| full_fs_27_108 | trip − 50 mV | 0.81369 | 0.00004 | 2.104 | 1.979 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.894 | 1.813 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.81369 | 0.00004 | 2.170 | 2.045 | no | yes |
| full_fs_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.947 | 1.859 | no | yes |
| full_fs_27_132 | trip − 50 mV | 0.81369 | 0.00004 | 2.223 | 2.098 | no | yes |
| full_fs_125_108 | 0.60 V | 0.60000 | 0.00006 | 2.219 | 2.162 | no | yes |
| full_fs_125_108 | trip − 50 mV | 0.86372 | 0.00005 | 2.416 | 2.291 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00006 | 2.276 | n/a | no | n/a |
| full_fs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_fs_125_132 | 0.60 V | 0.60000 | 0.00006 | 2.317 | n/a | no | n/a |
| full_fs_125_132 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_res_bcs_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.367 | 1.306 | no | yes |
| full_res_bcs_m40_108 | trip − 50 mV | 0.84576 | 0.00004 | 1.605 | 1.480 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.435 | 1.361 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.84575 | 0.00004 | 1.664 | 1.539 | no | yes |
| full_res_bcs_m40_132 | 0.60 V | 0.60000 | 0.00007 | 1.493 | 1.411 | no | yes |
| full_res_bcs_m40_132 | trip − 50 mV | 0.84586 | 0.00004 | 1.716 | 1.591 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.695 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_120 | 0.00043 | 0.00043 | 0.00043 | 1.792 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_132 | 0.00043 | 0.00043 | 0.00043 | 1.879 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_108 | 0.00023 | 0.00024 | 0.00023 | 1.714 | 1.07998 / 0.00000 / 1.07998 | 4.36 / 3.25 / 9.90 |
| full_tt_27_120 | 0.00023 | 0.00024 | 0.00023 | 1.802 | 1.19998 / 0.00000 / 1.19998 | 4.36 / 3.25 / 9.90 |
| full_tt_27_132 | 0.00023 | 0.00024 | 0.00023 | 1.880 | 1.31998 / 0.00000 / 1.31998 | 4.36 / 3.25 / 9.90 |
| full_tt_125_108 | 0.00014 | 0.00014 | 0.00014 | 2.171 | 1.07868 / 0.00000 / 1.07868 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.00014 | 0.00014 | 0.00014 | 2.244 | 1.19875 / 0.00000 / 1.19875 | 4.36 / 3.25 / 9.90 |
| full_tt_125_132 | 0.00014 | 0.00014 | 0.00014 | 2.303 | 1.31879 / 0.00000 / 1.31879 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_108 | 0.00160 | 0.00234 | 0.00160 | 2.046 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 4.28 / 9.90 |
| full_ss_m40_120 | 0.00160 | 0.00234 | 0.00160 | 2.177 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 4.28 / 9.90 |
| full_ss_m40_132 | 0.00160 | 0.00234 | 0.00160 | 2.284 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 4.28 / 9.90 |
| full_ss_27_108 | 0.00057 | 0.00057 | 0.00057 | 1.625 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.00057 | 0.00057 | 0.00057 | 1.733 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_132 | 0.00057 | 0.00057 | 0.00057 | 1.827 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_108 | 0.00024 | 0.00024 | 0.00024 | 1.928 | 1.07975 / 0.00000 / 1.07975 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.00024 | 0.00024 | 0.00024 | 2.020 | 1.19976 / 0.00000 / 1.19976 | 4.36 / 3.25 / 9.90 |
| full_ss_125_132 | 0.00024 | 0.00024 | 0.00024 | 2.103 | 1.31977 / 0.00000 / 1.31977 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_108 | 0.00018 | 0.00018 | 0.00018 | 1.688 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00018 | 0.00018 | 0.00018 | 1.762 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_132 | 0.00018 | 0.00018 | 0.00018 | 1.825 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_108 | 0.00012 | 0.00012 | 0.00012 | 1.893 | 1.07988 / 0.00000 / 1.07988 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00012 | 0.00012 | 0.00012 | 1.950 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_ff_27_132 | 0.00012 | 0.00012 | 0.00012 | 1.990 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |
| full_ff_125_108 | 0.00010 | 0.00010 | 0.00010 | 2.352 | 1.07573 / 0.00000 / 1.07573 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00010 | 0.00010 | 0.00010 | 2.385 | 1.19590 / 0.00000 / 1.19590 | 4.36 / 3.25 / 9.90 |
| full_ff_125_132 | 0.00010 | 0.00010 | n/a | n/a | 1.31601 / 0.00000 / 1.31601 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_108 | 0.00077 | 0.00078 | 0.00076 | 1.644 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_120 | 0.00077 | 0.00078 | 0.00076 | 1.738 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_132 | 0.00077 | 0.00078 | 0.00076 | 1.824 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_108 | 0.00035 | 0.00035 | 0.00035 | 1.672 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.00035 | 0.00035 | 0.00035 | 1.763 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_sf_27_132 | 0.00035 | 0.00035 | 0.00035 | 1.844 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_sf_125_108 | 0.00018 | 0.00018 | 0.00018 | 2.106 | 1.07945 / 0.00000 / 1.07945 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.00018 | 0.00018 | 0.00018 | 2.184 | 1.19948 / 0.00000 / 1.19948 | 4.36 / 3.25 / 9.90 |
| full_sf_125_132 | 0.00018 | 0.00018 | 0.00018 | 2.246 | 1.31949 / 0.00000 / 1.31949 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_108 | 0.00027 | 0.00027 | 0.00026 | 1.770 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00027 | 0.00027 | 0.00026 | 1.876 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_132 | 0.00027 | 0.00027 | 0.00026 | 1.963 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_108 | 0.00017 | 0.00017 | 0.00017 | 1.776 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00017 | 0.00017 | 0.00017 | 1.861 | 1.19995 / 0.00000 / 1.19995 | 4.36 / 3.25 / 9.90 |
| full_fs_27_132 | 0.00017 | 0.00017 | 0.00017 | 1.928 | 1.31995 / 0.00000 / 1.31995 | 4.36 / 3.25 / 9.90 |
| full_fs_125_108 | 0.00012 | 0.00012 | 0.00012 | 2.240 | 1.07741 / 0.00000 / 1.07741 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.00012 | 0.00012 | n/a | n/a | 1.19757 / 0.00000 / 1.19757 | 4.36 / 3.25 / 9.90 |
| full_fs_125_132 | 0.00012 | 0.00012 | n/a | n/a | 1.31767 / 0.00000 / 1.31767 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.454 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00043 | 0.00043 | 0.00043 | 1.541 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_132 | 0.00043 | 0.00043 | 0.00043 | 1.616 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -27.616 to 220.249 | -27.546 to 220.318 | 0.985 to 0.985 | yes | n/a |
| full_tt_m40_108 | return from 0.60 V | n/a | 0.280 to 0.425 | 0.285 to 0.430 | 1.080 to 1.080 | yes | no |
| full_tt_m40_108 | return from trip − 50 mV | n/a | 0.276 to 0.421 | 0.284 to 0.429 | 1.080 to 1.080 | yes | no |
| full_tt_m40_108 | 12 V/s recovery from 0.4 V | 0.9853226 to 0.9853333 | 2.564 to 3.474 | 2.569 to 3.479 | 0.985 to 0.985 | yes | yes |
| full_tt_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.330 to 0.897 | -0.325 to 0.903 | 0.982 to 0.994 | yes | no |
| full_tt_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.327 to 0.450 | 0.332 to 0.455 | 1.025 to 1.037 | yes | no |
| full_tt_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -29.357 to 218.507 | -29.347 to 218.518 | 0.985 to 0.985 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.233 to 0.378 | 1.200 to 1.200 | yes | no |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 0.225 to 0.370 | 0.231 to 0.375 | 1.200 to 1.200 | yes | no |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9853226 to 0.9853333 | 2.564 to 3.474 | 2.569 to 3.479 | 0.985 to 0.985 | yes | yes |
| full_tt_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.330 to 0.897 | -0.325 to 0.903 | 0.982 to 0.994 | yes | no |
| full_tt_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.327 to 0.450 | 0.332 to 0.455 | 1.025 to 1.037 | yes | no |
| full_tt_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -26.438 to 221.426 | -26.355 to 221.510 | 0.985 to 0.985 | yes | n/a |
| full_tt_m40_132 | return from 0.60 V | n/a | 0.197 to 0.341 | 0.201 to 0.345 | 1.320 to 1.320 | yes | no |
| full_tt_m40_132 | return from trip − 50 mV | n/a | 0.192 to 0.337 | 0.196 to 0.341 | 1.320 to 1.320 | yes | no |
| full_tt_m40_132 | 12 V/s recovery from 0.4 V | 0.9853226 to 0.9853333 | 2.564 to 3.474 | 2.569 to 3.479 | 0.985 to 0.985 | yes | yes |
| full_tt_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.330 to 0.897 | -0.325 to 0.903 | 0.982 to 0.994 | yes | no |
| full_tt_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.366 to 0.489 | 0.371 to 0.494 | 1.030 to 1.042 | yes | no |
| full_tt_27_108 | 12 V/s startup | 0.98008 to 0.98281 | -25.604 to 222.261 | -25.402 to 222.462 | 0.983 to 0.983 | yes | n/a |
| full_tt_27_108 | return from 0.60 V | n/a | 0.274 to 0.418 | 0.280 to 0.424 | 1.080 to 1.080 | yes | no |
| full_tt_27_108 | return from trip − 50 mV | n/a | 0.267 to 0.412 | 0.275 to 0.420 | 1.080 to 1.080 | yes | no |
| full_tt_27_108 | 12 V/s recovery from 0.4 V | 0.9826416 to 0.9826523 | 3.056 to 3.966 | 3.062 to 3.972 | 0.983 to 0.983 | yes | yes |
| full_tt_27_108 | 100 µs paused startup | 0.98008 to 0.98281 | -0.479 to 0.748 | -0.473 to 0.755 | 0.977 to 0.989 | yes | no |
| full_tt_27_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.355 to 0.478 | 0.361 to 0.484 | 1.026 to 1.038 | yes | no |
| full_tt_27_120 | 12 V/s startup | 0.98008 to 0.98281 | -24.725 to 223.140 | -24.501 to 223.363 | 0.983 to 0.983 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.224 to 0.369 | 0.229 to 0.374 | 1.200 to 1.200 | yes | no |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.217 to 0.362 | 0.223 to 0.368 | 1.200 to 1.200 | yes | no |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9826416 to 0.9826523 | 3.056 to 3.965 | 3.062 to 3.972 | 0.983 to 0.983 | yes | yes |
| full_tt_27_120 | 100 µs paused startup | 0.98008 to 0.98281 | -0.479 to 0.748 | -0.473 to 0.755 | 0.977 to 0.989 | yes | no |
| full_tt_27_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.355 to 0.478 | 0.361 to 0.484 | 1.026 to 1.038 | yes | no |
| full_tt_27_132 | 12 V/s startup | 0.98008 to 0.98281 | -27.593 to 220.271 | -26.758 to 221.107 | 0.982 to 0.983 | yes | n/a |
| full_tt_27_132 | return from 0.60 V | n/a | 0.193 to 0.338 | 0.198 to 0.343 | 1.320 to 1.320 | yes | no |
| full_tt_27_132 | return from trip − 50 mV | n/a | 0.185 to 0.330 | 0.191 to 0.335 | 1.320 to 1.320 | yes | no |
| full_tt_27_132 | 12 V/s recovery from 0.4 V | 0.9826523 to 0.9826630 | 2.165 to 3.075 | 2.172 to 3.082 | 0.983 to 0.983 | yes | yes |
| full_tt_27_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.044 to 1.272 | 0.050 to 1.278 | 0.983 to 0.995 | yes | n/a |
| full_tt_27_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.355 to 0.478 | 0.361 to 0.484 | 1.026 to 1.038 | yes | no |
| full_tt_125_108 | 12 V/s startup | 0.97188 to 0.97461 | -120.141 to 127.724 | -119.459 to 128.406 | 0.973 to 0.973 | yes | n/a |
| full_tt_125_108 | return from 0.60 V | n/a | 0.269 to 0.414 | 0.276 to 0.421 | 1.080 to 1.080 | yes | no |
| full_tt_125_108 | return from trip − 50 mV | n/a | 0.252 to 0.397 | 0.262 to 0.407 | 1.080 to 1.080 | yes | no |
| full_tt_125_108 | 12 V/s recovery from 0.4 V | 0.9733063 to 0.9733170 | 3.540 to 4.450 | 3.547 to 4.457 | 0.973 to 0.973 | yes | yes |
| full_tt_125_108 | 100 µs paused startup | 0.97188 to 0.97461 | -0.005 to 1.223 | 0.002 to 1.230 | 0.975 to 0.987 | yes | n/a |
| full_tt_125_108 | 10 µs paused startup | 0.97188 to 0.97461 | 0.357 to 0.480 | 0.364 to 0.486 | 1.018 to 1.030 | yes | no |
| full_tt_125_120 | 12 V/s startup | 0.97188 to 0.97461 | -116.678 to 131.186 | -116.543 to 131.322 | 0.973 to 0.973 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 0.222 to 0.366 | 0.228 to 0.373 | 1.200 to 1.200 | yes | no |
| full_tt_125_120 | return from trip − 50 mV | n/a | 0.204 to 0.349 | 0.212 to 0.357 | 1.200 to 1.200 | yes | no |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9733063 to 0.9733170 | 3.539 to 4.449 | 3.547 to 4.457 | 0.973 to 0.973 | yes | yes |
| full_tt_125_120 | 100 µs paused startup | 0.97188 to 0.97461 | -0.005 to 1.223 | 0.002 to 1.230 | 0.975 to 0.987 | yes | n/a |
| full_tt_125_120 | 10 µs paused startup | 0.97188 to 0.97461 | 0.357 to 0.480 | 0.364 to 0.486 | 1.018 to 1.030 | yes | no |
| full_tt_125_132 | 12 V/s startup | 0.97188 to 0.97461 | -123.993 to 123.872 | -123.161 to 124.704 | 0.973 to 0.973 | yes | n/a |
| full_tt_125_132 | return from 0.60 V | n/a | 0.192 to 0.337 | 0.198 to 0.343 | 1.320 to 1.320 | yes | no |
| full_tt_125_132 | return from trip − 50 mV | n/a | 0.173 to 0.318 | 0.180 to 0.325 | 1.320 to 1.320 | yes | no |
| full_tt_125_132 | 12 V/s recovery from 0.4 V | 0.9733063 to 0.9733170 | 3.539 to 4.449 | 3.547 to 4.457 | 0.973 to 0.973 | yes | yes |
| full_tt_125_132 | 100 µs paused startup | 0.97188 to 0.97461 | -0.005 to 1.223 | 0.002 to 1.230 | 0.975 to 0.987 | yes | n/a |
| full_tt_125_132 | 10 µs paused startup | 0.97188 to 0.97461 | 0.357 to 0.480 | 0.364 to 0.486 | 1.018 to 1.030 | yes | no |
| full_ss_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -104.353 to 143.511 | -104.222 to 143.643 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 0.296 to 0.440 | 0.301 to 0.446 | 1.080 to 1.080 | yes | no |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 0.293 to 0.438 | 0.301 to 0.446 | 1.080 to 1.080 | yes | no |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | 0.9871277 to 0.9871384 | 2.823 to 3.733 | 2.830 to 3.739 | 0.987 to 0.987 | yes | yes |
| full_ss_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.000 to 1.227 | 0.006 to 1.234 | 0.988 to 1.000 | yes | n/a |
| full_ss_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.380 to 0.503 | 0.386 to 0.509 | 1.035 to 1.047 | yes | no |
| full_ss_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -104.282 to 143.582 | -104.180 to 143.684 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 0.242 to 0.387 | 0.247 to 0.392 | 1.200 to 1.200 | yes | no |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 0.239 to 0.384 | 0.246 to 0.391 | 1.200 to 1.200 | yes | no |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9871277 to 0.9871384 | 2.824 to 3.733 | 2.830 to 3.740 | 0.987 to 0.987 | yes | yes |
| full_ss_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.000 to 1.227 | 0.006 to 1.234 | 0.988 to 1.000 | yes | n/a |
| full_ss_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.380 to 0.503 | 0.386 to 0.509 | 1.035 to 1.047 | yes | no |
| full_ss_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -104.374 to 143.490 | -104.232 to 143.633 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 0.210 to 0.355 | 0.214 to 0.359 | 1.320 to 1.320 | yes | no |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 0.207 to 0.351 | 0.212 to 0.356 | 1.320 to 1.320 | yes | no |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | 0.9871277 to 0.9871384 | 2.824 to 3.733 | 2.830 to 3.740 | 0.987 to 0.987 | yes | yes |
| full_ss_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.000 to 1.228 | 0.006 to 1.234 | 0.988 to 1.000 | yes | n/a |
| full_ss_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.380 to 0.503 | 0.386 to 0.509 | 1.035 to 1.047 | yes | no |
| full_ss_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -28.793 to 219.072 | -27.955 to 219.909 | 0.985 to 0.985 | yes | n/a |
| full_ss_27_108 | return from 0.60 V | n/a | 0.289 to 0.434 | 0.296 to 0.441 | 1.080 to 1.080 | yes | no |
| full_ss_27_108 | return from trip − 50 mV | n/a | 0.284 to 0.429 | 0.293 to 0.438 | 1.080 to 1.080 | yes | no |
| full_ss_27_108 | 12 V/s recovery from 0.4 V | 0.9853226 to 0.9853333 | 3.295 to 4.205 | 3.302 to 4.212 | 0.985 to 0.985 | yes | yes |
| full_ss_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.263 to 0.964 | -0.256 to 0.972 | 0.982 to 0.994 | yes | no |
| full_ss_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.377 to 0.499 | 0.383 to 0.506 | 1.032 to 1.044 | yes | no |
| full_ss_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -28.793 to 219.072 | -27.955 to 219.909 | 0.985 to 0.985 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 0.238 to 0.383 | 0.243 to 0.388 | 1.200 to 1.200 | yes | no |
| full_ss_27_120 | return from trip − 50 mV | n/a | 0.233 to 0.377 | 0.240 to 0.385 | 1.200 to 1.200 | yes | no |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9853226 to 0.9853333 | 3.295 to 4.205 | 3.302 to 4.212 | 0.985 to 0.985 | yes | yes |
| full_ss_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.263 to 0.964 | -0.256 to 0.972 | 0.982 to 0.994 | yes | no |
| full_ss_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.377 to 0.499 | 0.383 to 0.506 | 1.032 to 1.044 | yes | no |
| full_ss_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -35.459 to 212.405 | -34.622 to 213.243 | 0.985 to 0.985 | yes | n/a |
| full_ss_27_132 | return from 0.60 V | n/a | 0.207 to 0.351 | 0.212 to 0.356 | 1.320 to 1.320 | yes | no |
| full_ss_27_132 | return from trip − 50 mV | n/a | 0.201 to 0.346 | 0.207 to 0.351 | 1.320 to 1.320 | yes | no |
| full_ss_27_132 | 12 V/s recovery from 0.4 V | 0.9853226 to 0.9853333 | 3.295 to 4.205 | 3.302 to 4.212 | 0.985 to 0.985 | yes | yes |
| full_ss_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.263 to 0.964 | -0.256 to 0.972 | 0.982 to 0.994 | yes | no |
| full_ss_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.377 to 0.499 | 0.383 to 0.506 | 1.032 to 1.044 | yes | no |
| full_ss_125_108 | 12 V/s startup | 0.97734 to 0.98008 | -123.059 to 124.806 | -122.225 to 125.640 | 0.979 to 0.979 | yes | n/a |
| full_ss_125_108 | return from 0.60 V | n/a | 0.285 to 0.430 | 0.293 to 0.438 | 1.080 to 1.080 | yes | no |
| full_ss_125_108 | return from trip − 50 mV | n/a | 0.273 to 0.418 | 0.283 to 0.428 | 1.080 to 1.080 | yes | no |
| full_ss_125_108 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 3.382 to 4.292 | 3.391 to 4.300 | 0.979 to 0.979 | yes | yes |
| full_ss_125_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.008 to 1.236 | 0.016 to 1.244 | 0.980 to 0.992 | yes | n/a |
| full_ss_125_108 | 10 µs paused startup | 0.97734 to 0.98008 | 0.367 to 0.490 | 0.375 to 0.498 | 1.025 to 1.037 | yes | no |
| full_ss_125_120 | 12 V/s startup | 0.97734 to 0.98008 | -123.059 to 124.806 | -122.225 to 125.640 | 0.979 to 0.979 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 0.236 to 0.381 | 0.243 to 0.388 | 1.200 to 1.200 | yes | no |
| full_ss_125_120 | return from trip − 50 mV | n/a | 0.224 to 0.369 | 0.232 to 0.377 | 1.200 to 1.200 | yes | no |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 3.382 to 4.292 | 3.391 to 4.301 | 0.979 to 0.979 | yes | yes |
| full_ss_125_120 | 100 µs paused startup | 0.97734 to 0.98008 | -0.681 to 0.546 | -0.641 to 0.586 | 0.972 to 0.984 | yes | no |
| full_ss_125_120 | 10 µs paused startup | 0.97734 to 0.98008 | 0.367 to 0.490 | 0.375 to 0.498 | 1.025 to 1.037 | yes | no |
| full_ss_125_132 | 12 V/s startup | 0.97734 to 0.98008 | -121.230 to 126.635 | -120.482 to 127.382 | 0.979 to 0.979 | yes | n/a |
| full_ss_125_132 | return from 0.60 V | n/a | 0.206 to 0.351 | 0.213 to 0.357 | 1.320 to 1.320 | yes | no |
| full_ss_125_132 | return from trip − 50 mV | n/a | 0.193 to 0.338 | 0.200 to 0.345 | 1.320 to 1.320 | yes | no |
| full_ss_125_132 | 12 V/s recovery from 0.4 V | 0.9787643 to 0.9787750 | 3.382 to 4.292 | 3.391 to 4.300 | 0.979 to 0.979 | yes | yes |
| full_ss_125_132 | 100 µs paused startup | 0.97734 to 0.98008 | -0.680 to 0.548 | -0.637 to 0.591 | 0.972 to 0.984 | yes | no |
| full_ss_125_132 | 10 µs paused startup | 0.97734 to 0.98008 | 0.367 to 0.490 | 0.375 to 0.498 | 1.025 to 1.037 | yes | no |
| full_ff_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -200.161 to 47.704 | -199.405 to 48.460 | 0.983 to 0.983 | yes | n/a |
| full_ff_m40_108 | return from 0.60 V | n/a | 0.265 to 0.410 | 0.270 to 0.415 | 1.080 to 1.080 | yes | no |
| full_ff_m40_108 | return from trip − 50 mV | n/a | 0.260 to 0.405 | 0.267 to 0.412 | 1.080 to 1.080 | yes | no |
| full_ff_m40_108 | 12 V/s recovery from 0.4 V | 0.9832932 to 0.9833038 | 2.122 to 3.032 | 2.127 to 3.037 | 0.983 to 0.983 | yes | yes |
| full_ff_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.157 to 1.070 | -0.153 to 1.075 | 0.984 to 0.996 | yes | n/a |
| full_ff_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.291 to 0.414 | 0.296 to 0.419 | 1.021 to 1.033 | yes | no |
| full_ff_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -200.161 to 47.704 | -199.405 to 48.460 | 0.983 to 0.983 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 0.216 to 0.360 | 0.220 to 0.364 | 1.200 to 1.200 | yes | no |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 0.210 to 0.354 | 0.215 to 0.360 | 1.200 to 1.200 | yes | no |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9832932 to 0.9833038 | 2.122 to 3.032 | 2.127 to 3.037 | 0.983 to 0.983 | yes | yes |
| full_ff_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.157 to 1.071 | -0.153 to 1.075 | 0.984 to 0.996 | yes | n/a |
| full_ff_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.291 to 0.414 | 0.296 to 0.419 | 1.021 to 1.033 | yes | no |
| full_ff_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -205.459 to 42.406 | -204.623 to 43.241 | 0.983 to 0.983 | yes | n/a |
| full_ff_m40_132 | return from 0.60 V | n/a | 0.184 to 0.328 | 0.187 to 0.332 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | return from trip − 50 mV | n/a | 0.177 to 0.321 | 0.181 to 0.326 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | 12 V/s recovery from 0.4 V | 0.9832825 to 0.9832932 | 3.012 to 3.922 | 3.017 to 3.927 | 0.983 to 0.983 | yes | yes |
| full_ff_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.191 to 1.037 | -0.186 to 1.042 | 0.983 to 0.995 | yes | n/a |
| full_ff_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.291 to 0.414 | 0.296 to 0.419 | 1.021 to 1.033 | yes | no |
| full_ff_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -115.401 to 132.464 | -115.395 to 132.469 | 0.979 to 0.979 | yes | n/a |
| full_ff_27_108 | return from 0.60 V | n/a | 0.258 to 0.403 | 0.264 to 0.409 | 1.080 to 1.080 | yes | no |
| full_ff_27_108 | return from trip − 50 mV | n/a | 0.248 to 0.393 | 0.255 to 0.400 | 1.080 to 1.080 | yes | no |
| full_ff_27_108 | 12 V/s recovery from 0.4 V | 0.9787750 to 0.9787857 | 2.329 to 3.239 | 2.334 to 3.244 | 0.979 to 0.979 | yes | yes |
| full_ff_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | -0.072 to 1.156 | -0.067 to 1.161 | 0.979 to 0.991 | yes | n/a |
| full_ff_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 0.276 to 0.399 | 0.283 to 0.405 | 1.014 to 1.026 | yes | no |
| full_ff_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -123.061 to 124.804 | -122.229 to 125.635 | 0.979 to 0.979 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 0.211 to 0.355 | 0.215 to 0.360 | 1.200 to 1.200 | yes | no |
| full_ff_27_120 | return from trip − 50 mV | n/a | 0.199 to 0.344 | 0.205 to 0.350 | 1.200 to 1.200 | yes | no |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9787750 to 0.9787857 | 2.329 to 3.239 | 2.334 to 3.244 | 0.979 to 0.979 | yes | yes |
| full_ff_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | -0.072 to 1.156 | -0.067 to 1.161 | 0.979 to 0.991 | yes | n/a |
| full_ff_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 0.330 to 0.453 | 0.335 to 0.458 | 1.020 to 1.032 | yes | no |
| full_ff_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -117.104 to 130.760 | -117.059 to 130.806 | 0.979 to 0.979 | yes | n/a |
| full_ff_27_132 | return from 0.60 V | n/a | 0.180 to 0.325 | 0.185 to 0.330 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | return from trip − 50 mV | n/a | 0.168 to 0.313 | 0.173 to 0.318 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | 12 V/s recovery from 0.4 V | 0.9787750 to 0.9787857 | 2.329 to 3.239 | 2.334 to 3.244 | 0.979 to 0.979 | yes | yes |
| full_ff_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | -0.072 to 1.156 | -0.067 to 1.161 | 0.979 to 0.991 | yes | n/a |
| full_ff_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 0.330 to 0.453 | 0.335 to 0.458 | 1.020 to 1.032 | yes | no |
| full_ff_125_108 | 12 V/s startup | 0.97188 to 0.97461 | -199.253 to 48.611 | -198.532 to 49.332 | 0.972 to 0.972 | yes | n/a |
| full_ff_125_108 | return from 0.60 V | n/a | 0.256 to 0.401 | 0.263 to 0.408 | 1.080 to 1.080 | yes | no |
| full_ff_125_108 | return from trip − 50 mV | n/a | 0.238 to 0.383 | 0.247 to 0.392 | 1.080 to 1.080 | yes | no |
| full_ff_125_108 | 12 V/s recovery from 0.4 V | 0.9724411 to 0.9724518 | -4.886 to -3.977 | -4.880 to -3.970 | 0.972 to 0.972 | yes | no |
| full_ff_125_108 | 100 µs paused startup | 0.97188 to 0.97461 | -0.264 to 0.964 | -0.255 to 0.973 | 0.972 to 0.984 | yes | no |
| full_ff_125_108 | 10 µs paused startup | 0.97188 to 0.97461 | 0.312 to 0.435 | 0.318 to 0.441 | 1.013 to 1.025 | yes | no |
| full_ff_125_120 | 12 V/s startup | 0.97188 to 0.97461 | -199.253 to 48.611 | -198.532 to 49.332 | 0.972 to 0.972 | yes | n/a |
| full_ff_125_120 | return from 0.60 V | n/a | 0.210 to 0.355 | 0.216 to 0.361 | 1.200 to 1.200 | yes | no |
| full_ff_125_120 | return from trip − 50 mV | n/a | 0.191 to 0.335 | 0.198 to 0.343 | 1.200 to 1.200 | yes | no |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9724411 to 0.9724518 | -4.886 to -3.977 | -4.880 to -3.970 | 0.972 to 0.972 | yes | no |
| full_ff_125_120 | 100 µs paused startup | 0.97188 to 0.97461 | -0.207 to 1.021 | -0.200 to 1.027 | 0.972 to 0.984 | yes | n/a |
| full_ff_125_120 | 10 µs paused startup | 0.97188 to 0.97461 | 0.312 to 0.435 | 0.318 to 0.441 | 1.013 to 1.025 | yes | no |
| full_ff_125_132 | 12 V/s startup | 0.97188 to 0.97461 | -203.990 to 43.875 | -203.155 to 44.710 | 0.972 to 0.972 | yes | no |
| full_ff_125_132 | return from 0.60 V | n/a | 0.182 to 0.327 | 0.188 to 0.332 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | 0.9724411 to 0.9724518 | -4.886 to -3.977 | -4.880 to -3.970 | 0.972 to 0.972 | yes | no |
| full_ff_125_132 | 100 µs paused startup | 0.97188 to 0.97461 | -0.264 to 0.964 | -0.255 to 0.973 | 0.972 to 0.984 | yes | no |
| full_ff_125_132 | 10 µs paused startup | 0.97188 to 0.97461 | 0.312 to 0.435 | 0.318 to 0.441 | 1.013 to 1.025 | yes | no |
| full_sf_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -18.793 to 229.071 | -17.957 to 229.908 | 0.985 to 0.986 | yes | n/a |
| full_sf_m40_108 | return from 0.60 V | n/a | 0.305 to 0.450 | 0.310 to 0.455 | 1.080 to 1.080 | yes | no |
| full_sf_m40_108 | return from trip − 50 mV | n/a | 0.300 to 0.445 | 0.308 to 0.453 | 1.080 to 1.080 | yes | no |
| full_sf_m40_108 | 12 V/s recovery from 0.4 V | 0.9854401 to 0.9854507 | 3.146 to 4.056 | 3.151 to 4.061 | 0.985 to 0.985 | yes | yes |
| full_sf_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.099 to 1.327 | 0.104 to 1.332 | 0.987 to 0.999 | yes | n/a |
| full_sf_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.360 to 0.482 | 0.366 to 0.489 | 1.029 to 1.041 | yes | no |
| full_sf_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -18.793 to 229.071 | -17.957 to 229.908 | 0.985 to 0.986 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 0.250 to 0.395 | 0.254 to 0.399 | 1.200 to 1.200 | yes | no |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 0.245 to 0.390 | 0.251 to 0.396 | 1.200 to 1.200 | yes | no |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9854401 to 0.9854507 | 3.146 to 4.056 | 3.151 to 4.061 | 0.985 to 0.985 | yes | yes |
| full_sf_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.099 to 1.327 | 0.104 to 1.332 | 0.987 to 0.999 | yes | n/a |
| full_sf_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.360 to 0.482 | 0.366 to 0.489 | 1.029 to 1.041 | yes | no |
| full_sf_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -17.847 to 230.017 | -17.522 to 230.342 | 0.985 to 0.986 | yes | n/a |
| full_sf_m40_132 | return from 0.60 V | n/a | 0.215 to 0.360 | 0.219 to 0.364 | 1.320 to 1.320 | yes | no |
| full_sf_m40_132 | return from trip − 50 mV | n/a | 0.210 to 0.355 | 0.215 to 0.360 | 1.320 to 1.320 | yes | no |
| full_sf_m40_132 | 12 V/s recovery from 0.4 V | 0.9854401 to 0.9854507 | 3.146 to 4.056 | 3.151 to 4.061 | 0.985 to 0.985 | yes | yes |
| full_sf_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.099 to 1.327 | 0.104 to 1.332 | 0.987 to 0.999 | yes | n/a |
| full_sf_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.402 to 0.525 | 0.407 to 0.530 | 1.034 to 1.046 | yes | no |
| full_sf_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -163.488 to 84.376 | -163.287 to 84.578 | 0.984 to 0.984 | yes | n/a |
| full_sf_27_108 | return from 0.60 V | n/a | 0.299 to 0.444 | 0.305 to 0.450 | 1.080 to 1.080 | yes | no |
| full_sf_27_108 | return from trip − 50 mV | n/a | 0.292 to 0.437 | 0.300 to 0.445 | 1.080 to 1.080 | yes | no |
| full_sf_27_108 | 12 V/s recovery from 0.4 V | 0.9837204 to 0.9837311 | 3.310 to 4.219 | 3.315 to 4.225 | 0.984 to 0.984 | yes | yes |
| full_sf_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.744 to 0.484 | -0.709 to 0.519 | 0.977 to 0.989 | yes | no |
| full_sf_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.378 to 0.501 | 0.384 to 0.507 | 1.032 to 1.044 | yes | no |
| full_sf_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -163.488 to 84.376 | -163.287 to 84.578 | 0.984 to 0.984 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 0.245 to 0.390 | 0.250 to 0.395 | 1.200 to 1.200 | yes | no |
| full_sf_27_120 | return from trip − 50 mV | n/a | 0.238 to 0.383 | 0.244 to 0.389 | 1.200 to 1.200 | yes | no |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9837204 to 0.9837311 | 3.310 to 4.219 | 3.315 to 4.225 | 0.984 to 0.984 | yes | yes |
| full_sf_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.746 to 0.482 | -0.712 to 0.516 | 0.977 to 0.989 | yes | no |
| full_sf_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.378 to 0.501 | 0.384 to 0.507 | 1.032 to 1.044 | yes | no |
| full_sf_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -165.459 to 82.406 | -164.623 to 83.242 | 0.984 to 0.984 | yes | n/a |
| full_sf_27_132 | return from 0.60 V | n/a | 0.212 to 0.357 | 0.217 to 0.361 | 1.320 to 1.320 | yes | no |
| full_sf_27_132 | return from trip − 50 mV | n/a | 0.204 to 0.349 | 0.209 to 0.354 | 1.320 to 1.320 | yes | no |
| full_sf_27_132 | 12 V/s recovery from 0.4 V | 0.9837204 to 0.9837311 | 3.309 to 4.219 | 3.315 to 4.225 | 0.984 to 0.984 | yes | yes |
| full_sf_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.744 to 0.484 | -0.709 to 0.519 | 0.977 to 0.989 | yes | no |
| full_sf_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.378 to 0.501 | 0.384 to 0.507 | 1.032 to 1.044 | yes | no |
| full_sf_125_108 | 12 V/s startup | 0.97734 to 0.98008 | -86.161 to 161.703 | -85.512 to 162.353 | 0.979 to 0.979 | yes | n/a |
| full_sf_125_108 | return from 0.60 V | n/a | 0.296 to 0.441 | 0.303 to 0.447 | 1.080 to 1.080 | yes | no |
| full_sf_125_108 | return from trip − 50 mV | n/a | 0.283 to 0.428 | 0.292 to 0.436 | 1.080 to 1.080 | yes | no |
| full_sf_125_108 | 12 V/s recovery from 0.4 V | 0.9792130 to 0.9792236 | 3.411 to 4.321 | 3.418 to 4.328 | 0.979 to 0.979 | yes | yes |
| full_sf_125_108 | 100 µs paused startup | 0.97734 to 0.98008 | -0.598 to 0.630 | -0.553 to 0.675 | 0.973 to 0.985 | yes | no |
| full_sf_125_108 | 10 µs paused startup | 0.97734 to 0.98008 | 0.384 to 0.506 | 0.390 to 0.513 | 1.027 to 1.039 | yes | no |
| full_sf_125_120 | 12 V/s startup | 0.97734 to 0.98008 | -86.161 to 161.703 | -85.512 to 162.353 | 0.979 to 0.979 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 0.243 to 0.388 | 0.249 to 0.394 | 1.200 to 1.200 | yes | no |
| full_sf_125_120 | return from trip − 50 mV | n/a | 0.230 to 0.375 | 0.237 to 0.382 | 1.200 to 1.200 | yes | no |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9792130 to 0.9792236 | 3.411 to 4.321 | 3.418 to 4.328 | 0.979 to 0.979 | yes | yes |
| full_sf_125_120 | 100 µs paused startup | 0.97734 to 0.98008 | -0.598 to 0.630 | -0.553 to 0.675 | 0.973 to 0.985 | yes | no |
| full_sf_125_120 | 10 µs paused startup | 0.97734 to 0.98008 | 0.384 to 0.506 | 0.390 to 0.513 | 1.027 to 1.039 | yes | no |
| full_sf_125_132 | 12 V/s startup | 0.97734 to 0.98008 | -84.823 to 163.041 | -84.635 to 163.229 | 0.979 to 0.979 | yes | n/a |
| full_sf_125_132 | return from 0.60 V | n/a | 0.211 to 0.356 | 0.217 to 0.362 | 1.320 to 1.320 | yes | no |
| full_sf_125_132 | return from trip − 50 mV | n/a | 0.196 to 0.341 | 0.203 to 0.347 | 1.320 to 1.320 | yes | no |
| full_sf_125_132 | 12 V/s recovery from 0.4 V | 0.9792130 to 0.9792236 | 3.411 to 4.321 | 3.418 to 4.328 | 0.979 to 0.979 | yes | yes |
| full_sf_125_132 | 100 µs paused startup | 0.97734 to 0.98008 | -0.598 to 0.630 | -0.553 to 0.675 | 0.973 to 0.985 | yes | no |
| full_sf_125_132 | 10 µs paused startup | 0.97734 to 0.98008 | 0.384 to 0.506 | 0.390 to 0.513 | 1.027 to 1.039 | yes | no |
| full_fs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -135.934 to 111.931 | -135.902 to 111.963 | 0.984 to 0.984 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.257 to 0.402 | 0.262 to 0.407 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.255 to 0.400 | 0.263 to 0.407 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9840088 to 0.9840195 | 2.285 to 3.195 | 2.291 to 3.201 | 0.984 to 0.984 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.109 to 1.119 | -0.103 to 1.125 | 0.984 to 0.996 | yes | n/a |
| full_fs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.321 to 0.444 | 0.326 to 0.449 | 1.025 to 1.037 | yes | no |
| full_fs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -135.191 to 112.674 | -135.185 to 112.680 | 0.984 to 0.984 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 0.210 to 0.354 | 0.214 to 0.359 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 0.207 to 0.352 | 0.213 to 0.358 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9840088 to 0.9840195 | 2.285 to 3.195 | 2.291 to 3.201 | 0.984 to 0.984 | yes | yes |
| full_fs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.109 to 1.119 | -0.103 to 1.125 | 0.984 to 0.996 | yes | n/a |
| full_fs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.321 to 0.444 | 0.326 to 0.449 | 1.025 to 1.037 | yes | no |
| full_fs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -135.108 to 112.756 | -135.102 to 112.762 | 0.984 to 0.984 | yes | n/a |
| full_fs_m40_132 | return from 0.60 V | n/a | 0.180 to 0.324 | 0.184 to 0.329 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | return from trip − 50 mV | n/a | 0.176 to 0.321 | 0.181 to 0.325 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | 12 V/s recovery from 0.4 V | 0.9840088 to 0.9840195 | 2.285 to 3.195 | 2.291 to 3.201 | 0.984 to 0.984 | yes | yes |
| full_fs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.109 to 1.119 | -0.103 to 1.125 | 0.984 to 0.996 | yes | n/a |
| full_fs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.321 to 0.444 | 0.326 to 0.449 | 1.025 to 1.037 | yes | no |
| full_fs_27_108 | 12 V/s startup | 0.97461 to 0.97734 | -192.781 to 55.084 | -192.676 to 55.189 | 0.975 to 0.975 | yes | n/a |
| full_fs_27_108 | return from 0.60 V | n/a | 0.249 to 0.394 | 0.256 to 0.401 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | return from trip − 50 mV | n/a | 0.245 to 0.389 | 0.253 to 0.397 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | 12 V/s recovery from 0.4 V | 0.9751541 to 0.9751648 | 2.428 to 3.338 | 2.435 to 3.345 | 0.975 to 0.975 | yes | yes |
| full_fs_27_108 | 100 µs paused startup | 0.97461 to 0.97734 | -0.882 to 0.346 | -0.839 to 0.388 | 0.967 to 0.979 | yes | no |
| full_fs_27_108 | 10 µs paused startup | 0.97461 to 0.97734 | 0.323 to 0.446 | 0.330 to 0.452 | 1.017 to 1.029 | yes | no |
| full_fs_27_120 | 12 V/s startup | 0.97461 to 0.97734 | -189.181 to 58.684 | -189.174 to 58.691 | 0.975 to 0.975 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 0.205 to 0.350 | 0.210 to 0.355 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | return from trip − 50 mV | n/a | 0.198 to 0.343 | 0.205 to 0.350 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9751541 to 0.9751648 | 2.428 to 3.338 | 2.435 to 3.345 | 0.975 to 0.975 | yes | yes |
| full_fs_27_120 | 100 µs paused startup | 0.97461 to 0.97734 | -0.882 to 0.346 | -0.839 to 0.388 | 0.967 to 0.979 | yes | no |
| full_fs_27_120 | 10 µs paused startup | 0.97461 to 0.97734 | 0.323 to 0.446 | 0.330 to 0.452 | 1.017 to 1.029 | yes | no |
| full_fs_27_132 | 12 V/s startup | 0.97461 to 0.97734 | -193.590 to 54.275 | -192.855 to 55.009 | 0.975 to 0.975 | yes | n/a |
| full_fs_27_132 | return from 0.60 V | n/a | 0.176 to 0.321 | 0.181 to 0.326 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | return from trip − 50 mV | n/a | 0.169 to 0.314 | 0.174 to 0.319 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | 12 V/s recovery from 0.4 V | 0.9751541 to 0.9751648 | 2.428 to 3.338 | 2.435 to 3.345 | 0.975 to 0.975 | yes | yes |
| full_fs_27_132 | 100 µs paused startup | 0.97461 to 0.97734 | -0.882 to 0.346 | -0.839 to 0.388 | 0.967 to 0.979 | yes | no |
| full_fs_27_132 | 10 µs paused startup | 0.97461 to 0.97734 | 0.323 to 0.446 | 0.330 to 0.452 | 1.017 to 1.029 | yes | no |
| full_fs_125_108 | 12 V/s startup | 0.95820 to 0.96094 | -230.981 to 16.883 | -230.933 to 16.932 | 0.958 to 0.958 | yes | n/a |
| full_fs_125_108 | return from 0.60 V | n/a | 0.244 to 0.389 | 0.252 to 0.397 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | return from trip − 50 mV | n/a | 0.222 to 0.367 | 0.232 to 0.377 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | 12 V/s recovery from 0.4 V | 0.9583420 to 0.9583527 | -5.095 to -4.185 | -5.087 to -4.177 | 0.958 to 0.958 | yes | no |
| full_fs_125_108 | 100 µs paused startup | 0.95820 to 0.96094 | -0.210 to 1.017 | -0.203 to 1.025 | 0.959 to 0.971 | yes | n/a |
| full_fs_125_108 | 10 µs paused startup | 0.95820 to 0.96094 | 0.319 to 0.441 | 0.326 to 0.449 | 1.000 to 1.012 | yes | no |
| full_fs_125_120 | 12 V/s startup | 0.95820 to 0.96094 | -237.993 to 9.872 | -237.168 to 10.696 | 0.958 to 0.958 | yes | no |
| full_fs_125_120 | return from 0.60 V | n/a | 0.202 to 0.347 | 0.209 to 0.354 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9583420 to 0.9583527 | -5.095 to -4.186 | -5.087 to -4.177 | 0.958 to 0.958 | yes | no |
| full_fs_125_120 | 100 µs paused startup | 0.95820 to 0.96094 | -0.210 to 1.017 | -0.203 to 1.025 | 0.959 to 0.971 | yes | n/a |
| full_fs_125_120 | 10 µs paused startup | 0.95820 to 0.96094 | 0.319 to 0.441 | 0.326 to 0.449 | 1.000 to 1.012 | yes | no |
| full_fs_125_132 | 12 V/s startup | 0.95820 to 0.96094 | -236.028 to 11.837 | -235.283 to 12.582 | 0.958 to 0.958 | yes | no |
| full_fs_125_132 | return from 0.60 V | n/a | 0.176 to 0.320 | 0.182 to 0.327 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_fs_125_132 | 12 V/s recovery from 0.4 V | 0.9583420 to 0.9583527 | -5.095 to -4.185 | -5.087 to -4.177 | 0.958 to 0.958 | yes | no |
| full_fs_125_132 | 100 µs paused startup | 0.95820 to 0.96094 | -0.210 to 1.017 | -0.203 to 1.025 | 0.959 to 0.971 | yes | n/a |
| full_fs_125_132 | 10 µs paused startup | 0.95820 to 0.96094 | 0.319 to 0.441 | 0.326 to 0.449 | 1.000 to 1.012 | yes | no |
| full_res_bcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -18.793 to 229.072 | -17.956 to 229.908 | 0.985 to 0.986 | yes | n/a |
| full_res_bcs_m40_108 | return from 0.60 V | n/a | 0.242 to 0.387 | 0.247 to 0.392 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | return from trip − 50 mV | n/a | 0.242 to 0.387 | 0.249 to 0.394 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9854828 to 0.9854935 | 2.138 to 3.048 | 2.144 to 3.054 | 0.986 to 0.986 | yes | yes |
| full_res_bcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.011 to 1.239 | 0.016 to 1.244 | 0.986 to 0.998 | yes | n/a |
| full_res_bcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.323 to 0.446 | 0.328 to 0.451 | 1.025 to 1.037 | yes | no |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -18.793 to 229.072 | -17.956 to 229.908 | 0.985 to 0.986 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.194 to 0.339 | 0.199 to 0.344 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.194 to 0.339 | 0.200 to 0.344 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9854721 to 0.9854828 | 3.028 to 3.938 | 3.034 to 3.944 | 0.986 to 0.986 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.011 to 1.239 | 0.016 to 1.244 | 0.986 to 0.998 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.323 to 0.446 | 0.328 to 0.451 | 1.025 to 1.037 | yes | no |
| full_res_bcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -13.315 to 234.549 | -13.260 to 234.605 | 0.985 to 0.986 | yes | n/a |
| full_res_bcs_m40_132 | return from 0.60 V | n/a | 0.165 to 0.309 | 0.169 to 0.313 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | return from trip − 50 mV | n/a | 0.164 to 0.309 | 0.168 to 0.313 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9854828 to 0.9854935 | 2.138 to 3.048 | 2.144 to 3.054 | 0.986 to 0.986 | yes | yes |
| full_res_bcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.011 to 1.239 | 0.016 to 1.244 | 0.986 to 0.998 | yes | n/a |
| full_res_bcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.323 to 0.446 | 0.329 to 0.451 | 1.025 to 1.037 | yes | no |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_ff_27_108`: 3 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.056422, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 3 at `reltol=1.2e-3`
- `full_ff_m40_132`: 9 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0568079, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 9 at `reltol=1.2e-3`
- `full_fs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0568727, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_bcs_m40_108`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569801, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 2 at `reltol=1.2e-3`
- `full_res_bcs_m40_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569901, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_ss_27_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.000183015, timestep = 6.25e-19: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_tt_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0821095, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_tt_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0821095, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `full_tt_m40_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569959, timestep = 2.5e-17: trouble with node "xdut.cmp_b"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-30-split-c2-campaign/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-30-split-c2-campaign/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
