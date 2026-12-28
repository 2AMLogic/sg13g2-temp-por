# Record 2026-12-28-switched-coupling-grid: por_reset reset-path characterization

> **PARTIAL RECORD: 34 of 165 units have results.**

The 31 `full` units the switched-coupling record left outstanding, with the three whose trip − 50 mV fault it could not score, on the same export; the `nocap` controls are complete in that record.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b`.
<!-- reset-path-verified-units: ["full_bcs_125_108", "full_bcs_125_120", "full_bcs_125_132", "full_bcs_27_108", "full_bcs_27_120", "full_bcs_27_132", "full_bcs_m40_108", "full_bcs_m40_132", "full_fs_m40_108", "full_hbt_bcs_125_108", "full_hbt_bcs_125_120", "full_hbt_bcs_125_132", "full_hbt_bcs_27_108", "full_hbt_bcs_27_120", "full_hbt_bcs_27_132", "full_hbt_bcs_m40_108", "full_hbt_bcs_m40_120", "full_hbt_bcs_m40_132", "full_hbt_wcs_m40_108", "full_hbt_wcs_m40_120", "full_hbt_wcs_m40_132", "full_res_bcs_m40_120", "full_res_wcs_125_108", "full_res_wcs_125_120", "full_res_wcs_125_132", "full_wcs_125_108", "full_wcs_125_120", "full_wcs_125_132", "full_wcs_27_108", "full_wcs_27_120", "full_wcs_27_132", "full_wcs_m40_108", "full_wcs_m40_120", "full_wcs_m40_132"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/00`: klt-sim-1cedae9d98ab, c6i.4xlarge, pool of 8, 2228 s.
- Job `full/01`: klt-sim-b96bb02649d1, c7i.4xlarge, pool of 8, 1740 s.
- Job `full/02`: klt-sim-61410a50e456, m6i.4xlarge, pool of 8, 2218 s.
- Job `full/03`: klt-sim-9af8ce111047, c7i.4xlarge, pool of 8, 1742 s.
- Job `full/04`: klt-sim-ebf2c0e88527, c6i.4xlarge, pool of 8, 2220 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 34 in this record and 65 in earlier records. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_108 | 9.901 | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_125_120 | 9.901 | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_125_132 | 9.901 | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_27_108 | 9.901 | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | within |
| full_bcs_27_120 | 9.901 | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | within |
| full_bcs_27_132 | 9.901 | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | within |
| full_bcs_m40_108 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_bcs_m40_132 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_fs_m40_108 | 9.901 | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | within |
| full_hbt_bcs_125_108 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_bcs_125_120 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_bcs_125_132 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_bcs_27_108 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_bcs_27_120 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_bcs_27_132 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_bcs_m40_108 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_bcs_m40_120 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_bcs_m40_132 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_wcs_m40_108 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_wcs_m40_120 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_wcs_m40_132 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | within |
| full_res_wcs_125_108 | 9.901 | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | within |
| full_res_wcs_125_120 | 9.901 | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | within |
| full_res_wcs_125_132 | 9.901 | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | within |
| full_wcs_125_108 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_125_120 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_125_132 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_27_108 | 9.901 | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | within |
| full_wcs_27_120 | 9.901 | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | within |
| full_wcs_27_132 | 9.901 | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | within |
| full_wcs_m40_108 | 9.901 | 0.9900330 to 0.9900436 | 2.967 to 3.877 | 2.973 to 3.883 | 0.990 to 0.990 | within |
| full_wcs_m40_120 | 9.901 | 0.9900330 to 0.9900436 | 2.967 to 3.877 | 2.973 to 3.883 | 0.990 to 0.990 | within |
| full_wcs_m40_132 | 9.901 | 0.9900330 to 0.9900436 | 2.966 to 3.876 | 2.973 to 3.883 | 0.990 to 0.990 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 34 units with an earlier result keep every verdict before the return; 34 change at least one.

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
| full_bcs_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_120 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_bcs_125_120 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_bcs_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_120 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_bcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_bcs_125_120 | 4c, step to 0.4 V | unscored | within |
| full_bcs_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_bcs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_132 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_120 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_132 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_wcs_125_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_120 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_132 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_27_108 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_27_120 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_27_132 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_108 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | 0.916616 V → 0.925780 V | maximum pin in the first 80 ms 0.957688 V → 0.051591 V (-906097.9 µV) | 12 V/s startup leaving valid low 76438.064 µs → 82527.980 µs (+6089916.0 ns) | 65 of 91 | none |
| full_bcs_125_120 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | n/a → 0.925836 V | maximum pin in the first 80 ms 0.957676 V → 0.051591 V (-906085.7 µV) | 12 V/s startup leaving valid low 76438.062 µs → 82527.980 µs (+6089918.8 ns) | 60 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now pin at the step deadline |
| full_bcs_125_132 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | 0.916612 V → 0.925793 V | 1 µs dip margin -0.659887 V → 0.286666 V (+946553.2 µV) | 12 V/s startup leaving valid low 76438.064 µs → 82528.180 µs (+6090115.4 ns) | 67 of 91 | none |
| full_bcs_27_108 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.865243 V → 0.903537 V | 1 µs dip margin -0.539924 V → 0.293490 V (+833413.4 µV) | 12 V/s startup leaving valid low 80632.753 µs → 82517.032 µs (+1884278.2 ns) | 38 of 91 | none |
| full_bcs_27_120 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.865126 V → 0.903540 V | 1 µs dip margin -0.599922 V → 0.291963 V (+891885.2 µV) | 12 V/s startup leaving valid low 80632.753 µs → 82517.032 µs (+1884278.2 ns) | 38 of 91 | none |
| full_bcs_27_132 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.865243 V → 0.903537 V | 1 µs dip margin -0.659920 V → 0.290359 V (+950279.1 µV) | 12 V/s startup leaving valid low 80632.686 µs → 82517.068 µs (+1884381.8 ns) | 38 of 91 | none |
| full_bcs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881833 V → 0.901078 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.979 µs → 82510.571 µs (+757591.3 ns) | 40 of 91 | none |
| full_bcs_m40_132 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881844 V → 0.901083 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.970 µs → 82510.566 µs (+757595.9 ns) | 39 of 91 | none |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.873468 V → 0.902177 V | pin held to the step deadline 0.000062 V → 0.991015 V (+990952.3 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82500.950 µs (+720399.6 ns) | 39 of 91 | none |
| full_hbt_bcs_125_108 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913135 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 51 of 91 | none |
| full_hbt_bcs_125_120 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891731 V → 0.913026 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 54 of 91 | none |
| full_hbt_bcs_125_132 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913123 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.952 µs → 82528.616 µs (+3425664.0 ns) | 52 of 91 | none |
| full_hbt_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880128 V → 0.902188 V | 1 µs dip margin -0.458040 V → 0.291892 V (+749932.1 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.398 µs (+948953.1 ns) | 39 of 91 | none |
| full_hbt_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880123 V → 0.902203 V | pin at the step deadline 0.399863 V → 0.000674 V (-399189.3 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.399 µs (+948953.7 ns) | 38 of 91 | none |
| full_hbt_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880129 V → 0.902192 V | maximum pin in the first 80 ms 0.099879 V → 0.293030 V (+193151.2 µV) | 12 V/s startup leaving valid low 81566.447 µs → 82515.398 µs (+948951.0 ns) | 40 of 91 | none |
| full_hbt_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894283 V → 0.900911 V | 1 µs dip margin -0.539839 V → 0.292321 V (+832159.7 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.901020 V | 1 µs dip margin -0.390342 V → 0.290458 V (+680800.5 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.900912 V | 1 µs dip minimum filter node 0.599406 V → 0.469573 V (-129833.1 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82501.272 µs (+459732.2 ns) | 40 of 91 | none |
| full_hbt_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894283 V → 0.900911 V | 1 µs dip margin -0.539839 V → 0.292321 V (+832159.7 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.901020 V | 1 µs dip margin -0.390342 V → 0.290458 V (+680800.5 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.900912 V | 1 µs dip minimum filter node 0.599406 V → 0.469573 V (-129833.1 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82501.272 µs (+459732.2 ns) | 40 of 91 | none |
| full_res_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894778 V → 0.900926 V | 1 µs dip margin -0.599938 V → 0.290445 V (+890382.7 µV) | 12 V/s startup leaving valid low 82054.350 µs → 82507.204 µs (+452854.1 ns) | 40 of 91 | none |
| full_res_wcs_125_108 | no | 0.94453 to 0.94727 V → 0.98828 to 0.99102 V | 0.891752 V → 0.913617 V | maximum pin in the first 80 ms 0.959295 V → 0.155668 V (-803627.3 µV) | 12 V/s startup leaving valid low 78863.631 µs → 82529.947 µs (+3666316.7 ns) | 52 of 91 | none |
| full_res_wcs_125_120 | no | 0.94453 to 0.94727 V → 0.98828 to 0.99102 V | 0.891752 V → 0.913617 V | maximum pin in the first 80 ms 0.959287 V → 0.155668 V (-803618.4 µV) | 12 V/s startup leaving valid low 78863.631 µs → 82529.947 µs (+3666316.7 ns) | 51 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_125_132 | no | 0.94453 to 0.94727 V → 0.98828 to 0.99102 V | 0.891745 V → 0.913617 V | maximum pin in the first 80 ms 0.959236 V → 0.155668 V (-803567.7 µV) | 12 V/s startup leaving valid low 78863.726 µs → 82529.947 µs (+3666221.5 ns) | 51 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_125_108 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906641 V | maximum pin in the first 80 ms 0.059097 V → 0.239167 V (+180070.1 µV) | 12 V/s startup leaving valid low 80722.341 µs → 82527.305 µs (+1804964.0 ns) | 49 of 91 | none |
| full_wcs_125_120 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906642 V | 0.60 V fault minimum pin 0.561790 V → 0.000174 V (-561616.1 µV) | 12 V/s startup leaving valid low 80722.341 µs → 82527.305 µs (+1804964.0 ns) | 48 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_125_132 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906641 V | 0.60 V return pin at the start 0.599044 V → 0.000180 V (-598864.2 µV) | 12 V/s startup leaving valid low 80722.340 µs → 82527.309 µs (+1804968.6 ns) | 48 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_27_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893098 V → 0.901583 V | 0.60 V fault minimum pin 0.563812 V → 0.000168 V (-563643.5 µV) | 12 V/s startup leaving valid low 81998.606 µs → 82512.124 µs (+513517.8 ns) | 45 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_27_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.892973 V → 0.901586 V | 0.60 V return pin at the start 0.600104 V → 0.000168 V (-599935.7 µV) | 12 V/s startup leaving valid low 81997.949 µs → 82512.123 µs (+514174.3 ns) | 45 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_27_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893098 V → 0.901603 V | 0.60 V return pin at the start 0.600031 V → 0.000169 V (-599862.7 µV) | 12 V/s startup leaving valid low 81996.015 µs → 82512.183 µs (+516167.8 ns) | 44 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_m40_108 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899064 V → 0.900834 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82222.879 µs → 82500.950 µs (+278071.1 ns) | 40 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_m40_120 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899074 V → 0.900852 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82223.298 µs → 82500.950 µs (+277651.9 ns) | 39 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_m40_132 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899067 V → 0.900834 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup leaving valid low 82229.267 µs → 82501.770 µs (+272503.0 ns) | 40 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive, read within the deck's 1 µV bottom quantization. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, the whole dip window of section 3. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s to the search level, through 16 halvings (10.7 µV, 0.89 µs at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes every deglitch capacitor and the switch that couples one of them to the supply: CF, C2 and PS in this export. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 34 | 0 | 0 | 65 |
| Rising trip, 100 µs paused startup | 34 | 0 | 0 | 65 |
| Rising trip, 10 µs paused startup | 34 | 0 | 0 | 65 |
| Row 3, one release and one assertion on the quasi-static sweep | 34 | 0 | 0 | 65 |
| Paired hysteresis, 50 to 150 mV | 34 | 0 | 0 | 65 |
| 4a, high through the 1 µs dip and 10 µs recovery | 34 | 0 | 0 | 65 |
| 4b, 3 µs fault at 0.60 V | 34 | 0 | 0 | 65 |
| 4b, 3 µs fault at falling trip − 50 mV | 34 | 0 | 0 | 65 |
| 4c, step to 0.4 V | 11 | 23 | 0 | 65 |
| 4c, cold 100 µs ramp | 34 | 0 | 0 | 65 |
| 4c, cold 10 µs ramp | 34 | 0 | 0 | 65 |
| Released high without pull-up | 34 | 0 | 0 | 65 |
| 4d, 12 V/s startup | 0 | 0 | 34 | 65 |
| 4d, return from 0.60 V | 0 | 34 | 0 | 65 |
| 4d, return from trip − 50 mV | 0 | 34 | 0 | 65 |
| 4d, 12 V/s recovery from 0.4 V | 31 | 0 | 3 | 65 |
| 4d, 100 µs paused startup | 0 | 0 | 34 | 65 |
| 4d, 10 µs paused startup | 0 | 34 | 0 | 65 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_fs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90218 | 87.47 | n/a | 0.902 | 5.576 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90093 | 88.72 | n/a | 0.901 | 6.950 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.91362 | 76.03 | n/a | 0.914 | 6.468 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91362 | 76.03 | n/a | 0.914 | 7.245 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.91362 | 76.03 | n/a | 0.914 | 8.040 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 5.475 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90102 | 88.63 | n/a | 0.901 | 6.330 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 7.201 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 5.550 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.45 | n/a | 0.902 | 6.362 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 7.191 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.91313 | 76.51 | n/a | 0.913 | 6.914 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91303 | 76.62 | n/a | 0.913 | 7.751 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.91312 | 76.53 | n/a | 0.913 | 8.606 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 5.475 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90102 | 88.63 | n/a | 0.901 | 6.330 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 7.201 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90108 | 88.57 | n/a | 0.901 | 6.245 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90108 | 88.57 | n/a | 0.901 | 8.145 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90354 | 86.11 | n/a | 0.904 | 6.438 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90354 | 86.11 | n/a | 0.904 | 7.342 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90354 | 86.11 | n/a | 0.904 | 8.266 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.92578 | 63.87 | n/a | 0.926 | 10.901 | 0.000 / 1.298 | 2 / 2 | yes |
| full_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.92584 | 63.81 | n/a | 0.926 | 12.035 | 0.000 / 1.298 | 2 / 2 | yes |
| full_bcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.92579 | 63.85 | n/a | 0.926 | 13.197 | 0.000 / 1.298 | 2 / 2 | yes |
| full_wcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90083 | 88.81 | n/a | 0.901 | 4.827 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90085 | 88.80 | n/a | 0.901 | 5.612 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90083 | 88.81 | n/a | 0.901 | 6.413 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90158 | 88.06 | n/a | 0.902 | 4.875 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90159 | 88.06 | n/a | 0.902 | 5.618 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90160 | 88.05 | n/a | 0.902 | 6.377 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 5.218 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 5.921 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 6.641 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_fs_m40_108 | 0.60000 | 0.00260 | 0.291 | yes |
| full_res_bcs_m40_120 | 0.60000 | 0.00264 | 0.290 | yes |
| full_res_wcs_125_108 | 0.59876 | 0.00543 | 0.291 | yes |
| full_res_wcs_125_120 | 0.59876 | 0.00554 | 0.289 | yes |
| full_res_wcs_125_132 | 0.59876 | 0.00569 | 0.287 | yes |
| full_hbt_bcs_m40_108 | 0.60000 | 0.00268 | 0.292 | yes |
| full_hbt_bcs_m40_120 | 0.60000 | 0.00280 | 0.290 | yes |
| full_hbt_bcs_m40_132 | 0.60000 | 0.00290 | 0.289 | yes |
| full_hbt_bcs_27_108 | 0.59997 | 0.00360 | 0.292 | yes |
| full_hbt_bcs_27_120 | 0.59997 | 0.00374 | 0.290 | yes |
| full_hbt_bcs_27_132 | 0.59997 | 0.00389 | 0.288 | yes |
| full_hbt_bcs_125_108 | 0.59876 | 0.00535 | 0.291 | yes |
| full_hbt_bcs_125_120 | 0.59876 | 0.00551 | 0.289 | yes |
| full_hbt_bcs_125_132 | 0.59876 | 0.00570 | 0.287 | yes |
| full_hbt_wcs_m40_108 | 0.60000 | 0.00268 | 0.292 | yes |
| full_hbt_wcs_m40_120 | 0.60000 | 0.00280 | 0.290 | yes |
| full_hbt_wcs_m40_132 | 0.60000 | 0.00290 | 0.289 | yes |
| full_bcs_m40_108 | 0.60000 | 0.00239 | 0.294 | yes |
| full_bcs_m40_132 | 0.60000 | 0.00274 | 0.291 | yes |
| full_bcs_27_108 | 0.59989 | 0.00324 | 0.293 | yes |
| full_bcs_27_120 | 0.59989 | 0.00350 | 0.292 | yes |
| full_bcs_27_132 | 0.59989 | 0.00365 | 0.290 | yes |
| full_bcs_125_108 | 0.59631 | 0.00485 | 0.290 | yes |
| full_bcs_125_120 | 0.59638 | 0.00514 | 0.288 | yes |
| full_bcs_125_132 | 0.59642 | 0.00541 | 0.287 | yes |
| full_wcs_m40_108 | 0.60000 | 0.00296 | 0.290 | yes |
| full_wcs_m40_120 | 0.60000 | 0.00300 | 0.287 | yes |
| full_wcs_m40_132 | 0.60000 | 0.00307 | 0.285 | yes |
| full_wcs_27_108 | 0.60000 | 0.00396 | 0.290 | yes |
| full_wcs_27_120 | 0.60000 | 0.00400 | 0.287 | yes |
| full_wcs_27_132 | 0.60000 | 0.00409 | 0.285 | yes |
| full_wcs_125_108 | 0.59972 | 0.00584 | 0.290 | yes |
| full_wcs_125_120 | 0.59972 | 0.00589 | 0.288 | yes |
| full_wcs_125_132 | 0.59972 | 0.00600 | 0.285 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_fs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00012 | 1.942 | 1.883 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.85218 | 0.00007 | 1.594 | 1.469 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 1.643 | 1.571 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.85093 | 0.00007 | 1.382 | 1.257 | no | yes |
| full_res_wcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.586 | 2.529 | no | yes |
| full_res_wcs_125_108 | trip − 50 mV | 0.86362 | 0.00010 | 2.167 | 2.042 | no | yes |
| full_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00015 | 2.725 | 2.655 | no | yes |
| full_res_wcs_125_120 | trip − 50 mV | 0.86362 | 0.00010 | 2.299 | 2.174 | no | yes |
| full_res_wcs_125_132 | 0.60 V | 0.60000 | 0.00016 | 2.850 | 2.770 | no | yes |
| full_res_wcs_125_132 | trip − 50 mV | 0.86362 | 0.00010 | 2.416 | 2.291 | no | yes |
| full_hbt_bcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 1.847 | 1.788 | no | yes |
| full_hbt_bcs_m40_108 | trip − 50 mV | 0.85091 | 0.00007 | 1.541 | 1.416 | no | yes |
| full_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 1.961 | 1.888 | no | yes |
| full_hbt_bcs_m40_120 | trip − 50 mV | 0.85102 | 0.00007 | 1.650 | 1.525 | no | yes |
| full_hbt_bcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.062 | 1.981 | no | yes |
| full_hbt_bcs_m40_132 | trip − 50 mV | 0.85091 | 0.00007 | 1.746 | 1.621 | no | yes |
| full_hbt_bcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 1.945 | 1.885 | no | yes |
| full_hbt_bcs_27_108 | trip − 50 mV | 0.85219 | 0.00008 | 1.660 | 1.535 | no | yes |
| full_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.059 | 1.987 | no | yes |
| full_hbt_bcs_27_120 | trip − 50 mV | 0.85220 | 0.00008 | 1.769 | 1.644 | no | yes |
| full_hbt_bcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.162 | 2.081 | no | yes |
| full_hbt_bcs_27_132 | trip − 50 mV | 0.85219 | 0.00008 | 1.866 | 1.741 | no | yes |
| full_hbt_bcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.184 | 2.127 | no | yes |
| full_hbt_bcs_125_108 | trip − 50 mV | 0.86313 | 0.00010 | 1.838 | 1.713 | no | yes |
| full_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.302 | 2.232 | no | yes |
| full_hbt_bcs_125_120 | trip − 50 mV | 0.86303 | 0.00010 | 1.949 | 1.824 | no | yes |
| full_hbt_bcs_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.407 | 2.328 | no | yes |
| full_hbt_bcs_125_132 | trip − 50 mV | 0.86312 | 0.00010 | 2.048 | 1.923 | no | yes |
| full_hbt_wcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 1.847 | 1.788 | no | yes |
| full_hbt_wcs_m40_108 | trip − 50 mV | 0.85091 | 0.00007 | 1.541 | 1.416 | no | yes |
| full_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 1.961 | 1.888 | no | yes |
| full_hbt_wcs_m40_120 | trip − 50 mV | 0.85102 | 0.00007 | 1.650 | 1.525 | no | yes |
| full_hbt_wcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.062 | 1.981 | no | yes |
| full_hbt_wcs_m40_132 | trip − 50 mV | 0.85091 | 0.00007 | 1.746 | 1.621 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00010 | 1.546 | 1.487 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.85108 | 0.00007 | 1.352 | 1.227 | no | yes |
| full_bcs_m40_132 | 0.60 V | 0.60000 | 0.00010 | 1.725 | 1.644 | no | yes |
| full_bcs_m40_132 | trip − 50 mV | 0.85108 | 0.00007 | 1.520 | 1.395 | no | yes |
| full_bcs_27_108 | 0.60 V | 0.60000 | 0.00010 | 1.664 | 1.605 | no | yes |
| full_bcs_27_108 | trip − 50 mV | 0.85354 | 0.00007 | 1.449 | 1.324 | no | yes |
| full_bcs_27_120 | 0.60 V | 0.60000 | 0.00010 | 1.760 | 1.688 | no | yes |
| full_bcs_27_120 | trip − 50 mV | 0.85354 | 0.00007 | 1.539 | 1.414 | no | yes |
| full_bcs_27_132 | 0.60 V | 0.60000 | 0.00010 | 1.845 | 1.764 | no | yes |
| full_bcs_27_132 | trip − 50 mV | 0.85354 | 0.00007 | 1.618 | 1.493 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00011 | 1.869 | 1.816 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.87578 | 0.00009 | 1.579 | 1.454 | no | yes |
| full_bcs_125_120 | 0.60 V | 0.60000 | 0.00011 | 1.971 | 1.903 | no | yes |
| full_bcs_125_120 | trip − 50 mV | 0.87584 | 0.00009 | 1.670 | 1.545 | no | yes |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00011 | 2.055 | 1.978 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.87579 | 0.00009 | 1.749 | 1.624 | no | yes |
| full_wcs_m40_108 | 0.60 V | 0.60000 | 0.00019 | 2.265 | 2.205 | no | yes |
| full_wcs_m40_108 | trip − 50 mV | 0.85083 | 0.00008 | 1.733 | 1.608 | no | yes |
| full_wcs_m40_120 | 0.60 V | 0.60000 | 0.00019 | 2.398 | 2.326 | no | yes |
| full_wcs_m40_120 | trip − 50 mV | 0.85085 | 0.00008 | 1.861 | 1.736 | no | yes |
| full_wcs_m40_132 | 0.60 V | 0.60000 | 0.00019 | 2.520 | 2.439 | no | yes |
| full_wcs_m40_132 | trip − 50 mV | 0.85083 | 0.00008 | 1.976 | 1.851 | no | yes |
| full_wcs_27_108 | 0.60 V | 0.60000 | 0.00017 | 2.266 | 2.207 | no | yes |
| full_wcs_27_108 | trip − 50 mV | 0.85158 | 0.00009 | 1.869 | 1.744 | no | yes |
| full_wcs_27_120 | 0.60 V | 0.60000 | 0.00017 | 2.402 | 2.329 | no | yes |
| full_wcs_27_120 | trip − 50 mV | 0.85159 | 0.00009 | 1.999 | 1.874 | no | yes |
| full_wcs_27_132 | 0.60 V | 0.60000 | 0.00017 | 2.526 | 2.445 | no | yes |
| full_wcs_27_132 | trip − 50 mV | 0.85160 | 0.00009 | 2.114 | 1.989 | no | yes |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.00017 | 2.498 | 2.440 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.85664 | 0.00011 | 2.088 | 1.963 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.00017 | 2.638 | 2.566 | no | yes |
| full_wcs_125_120 | trip − 50 mV | 0.85664 | 0.00011 | 2.221 | 2.096 | no | yes |
| full_wcs_125_132 | 0.60 V | 0.60000 | 0.00018 | 2.764 | 2.684 | no | yes |
| full_wcs_125_132 | trip − 50 mV | 0.85664 | 0.00011 | 2.340 | 2.215 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_fs_m40_108 | 0.00054 | 0.00054 | 0.39998 | 28.783 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00088 | 0.37438 | 3.090 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_108 | 0.00029 | 0.00029 | 0.39470 | 3.416 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_120 | 0.00029 | 0.00029 | 0.39569 | 3.555 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_132 | 0.00029 | 0.00029 | 0.39613 | 3.679 | 1.31940 / 0.00000 / 1.31940 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_108 | 0.00086 | 0.00088 | 0.40053 | 3.392 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_120 | 0.00086 | 0.00088 | 0.40053 | 3.540 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_132 | 0.00086 | 0.00088 | 0.40053 | 3.682 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_108 | 0.00047 | 0.00047 | 0.00049 | 2.800 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_120 | 0.00047 | 0.00047 | 0.00067 | 2.916 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_132 | 0.00047 | 0.00047 | 0.29098 | 3.026 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_108 | 0.00029 | 0.00029 | 0.00050 | 2.888 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_120 | 0.00029 | 0.00029 | 0.21750 | 3.004 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_132 | 0.00029 | 0.00029 | 0.37753 | 3.108 | 1.31940 / 0.00000 / 1.31940 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_108 | 0.00086 | 0.00088 | 0.40053 | 3.392 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_120 | 0.00086 | 0.00088 | 0.40053 | 3.540 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_132 | 0.00086 | 0.00088 | 0.40053 | 3.682 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00036 | 0.00036 | 0.00036 | 2.231 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_132 | 0.00036 | 0.00036 | 0.00036 | 2.400 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_108 | 0.00025 | 0.00025 | 0.00025 | 2.184 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_120 | 0.00025 | 0.00025 | 0.00025 | 2.273 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_132 | 0.00025 | 0.00025 | 0.00025 | 2.355 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00019 | 0.00020 | 0.00021 | 2.407 | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_120 | 0.00019 | 0.00020 | 0.00022 | 2.502 | 1.19795 / 0.00000 / 1.19795 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00019 | 0.00020 | 0.00023 | 2.583 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_108 | 0.00332 | 0.10711 | 0.40020 | 35.668 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_120 | 0.00332 | 0.10711 | 0.40020 | 36.141 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_132 | 0.00332 | 0.10711 | 0.40020 | 36.519 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_108 | 0.00114 | 0.00117 | 0.40027 | 4.401 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_120 | 0.00114 | 0.00117 | 0.40027 | 4.635 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_132 | 0.00114 | 0.00117 | 0.40027 | 4.856 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.00048 | 0.00049 | 0.39859 | 3.470 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.00048 | 0.00049 | 0.39883 | 3.617 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_132 | 0.00048 | 0.00049 | 0.39893 | 3.750 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_fs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.433 to 0.578 | 0.439 to 0.584 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.407 to 0.551 | 0.415 to 0.560 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.015 to 1.243 | 0.024 to 1.252 | 0.991 to 1.003 | yes | n/a |
| full_fs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.463 to 0.586 | 0.471 to 0.594 | 1.048 to 1.060 | yes | no |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -87.431 to 160.433 | -87.426 to 160.439 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.358 to 0.503 | 0.362 to 0.507 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.333 to 0.478 | 0.340 to 0.485 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.017 to 1.211 | -0.009 to 1.219 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.419 to 0.542 | 0.428 to 0.551 | 1.042 to 1.054 | yes | no |
| full_res_wcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -64.688 to 183.177 | -64.632 to 183.232 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_125_108 | return from 0.60 V | n/a | 0.448 to 0.592 | 0.455 to 0.600 | 1.080 to 1.080 | yes | no |
| full_res_wcs_125_108 | return from trip − 50 mV | n/a | 0.412 to 0.557 | 0.423 to 0.568 | 1.080 to 1.080 | yes | no |
| full_res_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.190 to 1.418 | 0.197 to 1.425 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.532 to 0.655 | 0.542 to 0.665 | 1.056 to 1.068 | yes | no |
| full_res_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -64.688 to 183.177 | -64.632 to 183.232 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_125_120 | return from 0.60 V | n/a | 0.397 to 0.542 | 0.404 to 0.549 | 1.200 to 1.200 | yes | no |
| full_res_wcs_125_120 | return from trip − 50 mV | n/a | 0.365 to 0.510 | 0.374 to 0.519 | 1.200 to 1.200 | yes | no |
| full_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.190 to 1.418 | 0.197 to 1.425 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.532 to 0.655 | 0.542 to 0.665 | 1.056 to 1.068 | yes | no |
| full_res_wcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -64.688 to 183.176 | -64.633 to 183.232 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_125_132 | return from 0.60 V | n/a | 0.367 to 0.512 | 0.373 to 0.518 | 1.320 to 1.320 | yes | no |
| full_res_wcs_125_132 | return from trip − 50 mV | n/a | 0.336 to 0.481 | 0.343 to 0.488 | 1.320 to 1.320 | yes | no |
| full_res_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.190 to 1.418 | 0.197 to 1.425 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.532 to 0.655 | 0.542 to 0.665 | 1.056 to 1.068 | yes | no |
| full_hbt_bcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_m40_108 | return from 0.60 V | n/a | 0.468 to 0.613 | 0.474 to 0.618 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_m40_108 | return from trip − 50 mV | n/a | 0.441 to 0.586 | 0.450 to 0.595 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.117 to 1.345 | 0.122 to 1.350 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_hbt_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.416 to 0.561 | 0.421 to 0.565 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | 0.389 to 0.534 | 0.396 to 0.541 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.035 to 1.263 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_hbt_bcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -93.852 to 154.013 | -93.363 to 154.501 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_m40_132 | return from 0.60 V | n/a | 0.382 to 0.527 | 0.386 to 0.531 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_m40_132 | return from trip − 50 mV | n/a | 0.355 to 0.500 | 0.361 to 0.505 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.035 to 1.263 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_hbt_bcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -79.237 to 168.628 | -79.230 to 168.634 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_27_108 | return from 0.60 V | n/a | 0.444 to 0.589 | 0.451 to 0.595 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_27_108 | return from trip − 50 mV | n/a | 0.416 to 0.561 | 0.425 to 0.570 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.256 | 0.039 to 1.267 | 0.991 to 1.003 | yes | n/a |
| full_hbt_bcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_hbt_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -79.236 to 168.628 | -79.230 to 168.635 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.396 to 0.541 | 0.401 to 0.546 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_27_120 | return from trip − 50 mV | n/a | 0.369 to 0.513 | 0.376 to 0.521 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.029 to 1.257 | 0.040 to 1.268 | 0.991 to 1.003 | yes | n/a |
| full_hbt_bcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_hbt_bcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -79.237 to 168.627 | -79.230 to 168.634 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_27_132 | return from 0.60 V | n/a | 0.366 to 0.510 | 0.370 to 0.515 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_27_132 | return from trip − 50 mV | n/a | 0.339 to 0.484 | 0.345 to 0.489 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.256 | 0.039 to 1.267 | 0.991 to 1.003 | yes | n/a |
| full_hbt_bcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_hbt_bcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -66.005 to 181.860 | -65.956 to 181.909 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_125_108 | return from 0.60 V | n/a | 0.418 to 0.562 | 0.425 to 0.570 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_125_108 | return from trip − 50 mV | n/a | 0.388 to 0.533 | 0.398 to 0.543 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_hbt_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -66.005 to 181.860 | -65.956 to 181.909 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.373 to 0.518 | 0.379 to 0.524 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_125_120 | return from trip − 50 mV | n/a | 0.345 to 0.490 | 0.353 to 0.498 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_hbt_bcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -66.019 to 181.845 | -65.970 to 181.895 | 0.990 to 0.990 | yes | n/a |
| full_hbt_bcs_125_132 | return from 0.60 V | n/a | 0.346 to 0.491 | 0.352 to 0.497 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_125_132 | return from trip − 50 mV | n/a | 0.319 to 0.464 | 0.326 to 0.471 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_hbt_bcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_hbt_wcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_m40_108 | return from 0.60 V | n/a | 0.468 to 0.613 | 0.474 to 0.618 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_m40_108 | return from trip − 50 mV | n/a | 0.441 to 0.586 | 0.450 to 0.595 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.117 to 1.345 | 0.122 to 1.350 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_hbt_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.416 to 0.561 | 0.421 to 0.565 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | 0.389 to 0.534 | 0.396 to 0.541 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.035 to 1.263 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_hbt_wcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -93.852 to 154.013 | -93.363 to 154.501 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_m40_132 | return from 0.60 V | n/a | 0.382 to 0.527 | 0.386 to 0.531 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_m40_132 | return from trip − 50 mV | n/a | 0.355 to 0.500 | 0.361 to 0.505 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.035 to 1.263 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_bcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -84.065 to 163.800 | -84.052 to 163.813 | 0.990 to 0.990 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 0.381 to 0.526 | 0.386 to 0.531 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 0.358 to 0.503 | 0.365 to 0.510 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | yes | yes |
| full_bcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.077 to 1.151 | -0.068 to 1.160 | 0.990 to 1.002 | yes | n/a |
| full_bcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.376 to 0.499 | 0.385 to 0.508 | 1.037 to 1.049 | yes | no |
| full_bcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -84.069 to 163.795 | -84.056 to 163.809 | 0.990 to 0.990 | yes | n/a |
| full_bcs_m40_132 | return from 0.60 V | n/a | 0.307 to 0.451 | 0.310 to 0.455 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | return from trip − 50 mV | n/a | 0.284 to 0.428 | 0.288 to 0.433 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | yes | yes |
| full_bcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.052 to 1.176 | -0.042 to 1.186 | 0.991 to 1.003 | yes | n/a |
| full_bcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.376 to 0.499 | 0.385 to 0.508 | 1.037 to 1.049 | yes | no |
| full_bcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -77.604 to 170.261 | -77.577 to 170.287 | 0.990 to 0.990 | yes | n/a |
| full_bcs_27_108 | return from 0.60 V | n/a | 0.366 to 0.511 | 0.371 to 0.516 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | return from trip − 50 mV | n/a | 0.343 to 0.488 | 0.350 to 0.495 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | yes | yes |
| full_bcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.029 to 1.199 | -0.020 to 1.208 | 0.991 to 1.003 | yes | n/a |
| full_bcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.409 to 0.532 | 0.414 to 0.537 | 1.041 to 1.053 | yes | no |
| full_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -77.604 to 170.261 | -77.577 to 170.287 | 0.990 to 0.990 | yes | n/a |
| full_bcs_27_120 | return from 0.60 V | n/a | 0.324 to 0.469 | 0.329 to 0.474 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | return from trip − 50 mV | n/a | 0.300 to 0.444 | 0.306 to 0.451 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | yes | yes |
| full_bcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.029 to 1.199 | -0.020 to 1.208 | 0.991 to 1.003 | yes | n/a |
| full_bcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.409 to 0.532 | 0.414 to 0.537 | 1.041 to 1.053 | yes | no |
| full_bcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -77.567 to 170.297 | -77.545 to 170.320 | 0.990 to 0.990 | yes | n/a |
| full_bcs_27_132 | return from 0.60 V | n/a | 0.297 to 0.442 | 0.302 to 0.446 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | return from trip − 50 mV | n/a | 0.274 to 0.419 | 0.279 to 0.424 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | yes | yes |
| full_bcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.029 to 1.199 | -0.020 to 1.208 | 0.991 to 1.003 | yes | n/a |
| full_bcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.409 to 0.532 | 0.414 to 0.537 | 1.041 to 1.053 | yes | no |
| full_bcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -66.655 to 181.209 | -66.596 to 181.268 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_108 | return from 0.60 V | n/a | 0.352 to 0.497 | 0.359 to 0.503 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 0.325 to 0.470 | 0.335 to 0.479 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.002 to 1.230 | 0.008 to 1.236 | 0.991 to 1.003 | yes | n/a |
| full_bcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.399 to 0.522 | 0.405 to 0.528 | 1.040 to 1.052 | yes | no |
| full_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -66.655 to 181.209 | -66.596 to 181.268 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_120 | return from 0.60 V | n/a | 0.312 to 0.457 | 0.318 to 0.463 | 1.200 to 1.200 | yes | no |
| full_bcs_125_120 | return from trip − 50 mV | n/a | 0.286 to 0.431 | 0.293 to 0.438 | 1.200 to 1.200 | yes | no |
| full_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.002 to 1.230 | 0.008 to 1.236 | 0.991 to 1.003 | yes | n/a |
| full_bcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.399 to 0.522 | 0.405 to 0.528 | 1.040 to 1.052 | yes | no |
| full_bcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -66.456 to 181.409 | -66.398 to 181.467 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_132 | return from 0.60 V | n/a | 0.289 to 0.434 | 0.295 to 0.440 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 0.263 to 0.408 | 0.270 to 0.414 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | yes | n/a |
| full_bcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.002 to 1.230 | 0.008 to 1.236 | 0.991 to 1.003 | yes | n/a |
| full_bcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.399 to 0.522 | 0.405 to 0.528 | 1.040 to 1.052 | yes | no |
| full_wcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.685 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_wcs_m40_108 | return from 0.60 V | n/a | 0.560 to 0.705 | 0.566 to 0.711 | 1.080 to 1.080 | yes | no |
| full_wcs_m40_108 | return from trip − 50 mV | n/a | 0.528 to 0.673 | 0.538 to 0.683 | 1.080 to 1.080 | yes | no |
| full_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900330 to 0.9900436 | 2.967 to 3.877 | 2.973 to 3.883 | 0.990 to 0.990 | yes | yes |
| full_wcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.163 to 1.391 | 0.177 to 1.405 | 0.993 to 1.005 | yes | n/a |
| full_wcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.640 to 0.763 | 0.647 to 0.770 | 1.069 to 1.080 | yes | no |
| full_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.685 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_wcs_m40_120 | return from 0.60 V | n/a | 0.498 to 0.643 | 0.503 to 0.648 | 1.200 to 1.200 | yes | no |
| full_wcs_m40_120 | return from trip − 50 mV | n/a | 0.467 to 0.611 | 0.475 to 0.620 | 1.200 to 1.200 | yes | no |
| full_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900330 to 0.9900436 | 2.967 to 3.877 | 2.973 to 3.883 | 0.990 to 0.990 | yes | yes |
| full_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.163 to 1.391 | 0.177 to 1.405 | 0.993 to 1.005 | yes | n/a |
| full_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.614 to 0.737 | 0.624 to 0.747 | 1.066 to 1.078 | yes | no |
| full_wcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -92.865 to 155.000 | -92.632 to 155.233 | 0.990 to 0.990 | yes | n/a |
| full_wcs_m40_132 | return from 0.60 V | n/a | 0.457 to 0.602 | 0.462 to 0.607 | 1.320 to 1.320 | yes | no |
| full_wcs_m40_132 | return from trip − 50 mV | n/a | 0.426 to 0.571 | 0.433 to 0.578 | 1.320 to 1.320 | yes | no |
| full_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900330 to 0.9900436 | 2.966 to 3.876 | 2.973 to 3.883 | 0.990 to 0.990 | yes | yes |
| full_wcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.155 to 1.383 | 0.168 to 1.396 | 0.993 to 1.005 | yes | n/a |
| full_wcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.614 to 0.737 | 0.624 to 0.747 | 1.066 to 1.078 | yes | no |
| full_wcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -82.512 to 165.353 | -82.504 to 165.360 | 0.990 to 0.990 | yes | n/a |
| full_wcs_27_108 | return from 0.60 V | n/a | 0.526 to 0.670 | 0.533 to 0.677 | 1.080 to 1.080 | yes | no |
| full_wcs_27_108 | return from trip − 50 mV | n/a | 0.492 to 0.637 | 0.503 to 0.647 | 1.080 to 1.080 | yes | no |
| full_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | yes | yes |
| full_wcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.238 to 1.466 | 0.246 to 1.473 | 0.994 to 1.006 | yes | n/a |
| full_wcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.601 to 0.723 | 0.610 to 0.733 | 1.064 to 1.076 | yes | no |
| full_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -82.512 to 165.352 | -82.505 to 165.360 | 0.990 to 0.990 | yes | n/a |
| full_wcs_27_120 | return from 0.60 V | n/a | 0.469 to 0.613 | 0.475 to 0.619 | 1.200 to 1.200 | yes | no |
| full_wcs_27_120 | return from trip − 50 mV | n/a | 0.436 to 0.581 | 0.445 to 0.590 | 1.200 to 1.200 | yes | no |
| full_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | yes | yes |
| full_wcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.151 to 1.379 | 0.166 to 1.394 | 0.993 to 1.005 | yes | n/a |
| full_wcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.601 to 0.723 | 0.610 to 0.733 | 1.064 to 1.076 | yes | no |
| full_wcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -82.453 to 165.412 | -82.445 to 165.419 | 0.990 to 0.990 | yes | n/a |
| full_wcs_27_132 | return from 0.60 V | n/a | 0.432 to 0.577 | 0.437 to 0.582 | 1.320 to 1.320 | yes | no |
| full_wcs_27_132 | return from trip − 50 mV | n/a | 0.401 to 0.545 | 0.407 to 0.552 | 1.320 to 1.320 | yes | no |
| full_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | yes | yes |
| full_wcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.238 to 1.466 | 0.246 to 1.473 | 0.994 to 1.006 | yes | n/a |
| full_wcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.601 to 0.723 | 0.610 to 0.733 | 1.064 to 1.076 | yes | no |
| full_wcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -67.331 to 180.534 | -67.299 to 180.566 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 0.481 to 0.626 | 0.490 to 0.635 | 1.080 to 1.080 | yes | no |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 0.446 to 0.591 | 0.458 to 0.603 | 1.080 to 1.080 | yes | no |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.060 to 1.288 | 0.068 to 1.296 | 0.992 to 1.004 | yes | n/a |
| full_wcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.579 to 0.702 | 0.588 to 0.711 | 1.062 to 1.074 | yes | no |
| full_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -67.331 to 180.534 | -67.299 to 180.566 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 0.429 to 0.574 | 0.437 to 0.581 | 1.200 to 1.200 | yes | no |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 0.397 to 0.542 | 0.407 to 0.552 | 1.200 to 1.200 | yes | no |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.060 to 1.288 | 0.068 to 1.296 | 0.992 to 1.004 | yes | n/a |
| full_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.579 to 0.702 | 0.588 to 0.711 | 1.062 to 1.074 | yes | no |
| full_wcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -67.327 to 180.538 | -67.296 to 180.569 | 0.990 to 0.990 | yes | n/a |
| full_wcs_125_132 | return from 0.60 V | n/a | 0.398 to 0.543 | 0.405 to 0.550 | 1.320 to 1.320 | yes | no |
| full_wcs_125_132 | return from trip − 50 mV | n/a | 0.367 to 0.512 | 0.375 to 0.520 | 1.320 to 1.320 | yes | no |
| full_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | yes | yes |
| full_wcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.060 to 1.288 | 0.068 to 1.296 | 0.992 to 1.004 | yes | n/a |
| full_wcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.579 to 0.702 | 0.588 to 0.711 | 1.062 to 1.074 | yes | no |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_bcs_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573582, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_hbt_bcs_125_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 8.15985e-05, timestep = 2.5e-18: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_hbt_bcs_m40_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573664, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_hbt_bcs_m40_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0825014, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_hbt_bcs_m40_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573864, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_hbt_wcs_m40_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573664, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_hbt_wcs_m40_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0825014, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_hbt_wcs_m40_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573864, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_res_bcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824995, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_wcs_27_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573779, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_wcs_m40_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824901, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_wcs_m40_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0825031, timestep = 2.5e-17: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_wcs_m40_132`: 9 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573875, timestep = 2.5e-17: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 7 at `reltol=1.2e-3`, 1 at `reltol=1.5e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-28-switched-coupling-grid/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-28-switched-coupling-grid/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
