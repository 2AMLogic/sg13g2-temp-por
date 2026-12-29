# Record 2026-12-28-switched-coupling: por_reset reset-path characterization

> **PARTIAL RECORD: 101 of 165 units have results.**

Fleet capacity: the shared spot vCPU budget was over-subscribed for the first hour (every launch waited on --wait-for-capacity), one slice of seven units was interrupted by a spot reclaim after 1641 s, and three slices (24 units, the bcs points at 27 and 125 C, res_wcs at 125 C, hbt_bcs at -40 C and the wcs points at 27 and 125 C) were still running when this increment had to publish. Those 31 units stay outstanding.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b`.
<!-- reset-path-verified-units: ["full_bcs_m40_108", "full_bcs_m40_120", "full_ff_125_108", "full_ff_125_120", "full_ff_125_132", "full_ff_27_108", "full_ff_27_120", "full_ff_27_132", "full_ff_m40_108", "full_ff_m40_120", "full_ff_m40_132", "full_fs_125_108", "full_fs_125_120", "full_fs_125_132", "full_fs_27_108", "full_fs_27_120", "full_fs_27_132", "full_fs_m40_108", "full_fs_m40_120", "full_fs_m40_132", "full_hbt_wcs_125_108", "full_hbt_wcs_125_120", "full_hbt_wcs_125_132", "full_hbt_wcs_27_108", "full_hbt_wcs_27_120", "full_hbt_wcs_27_132", "full_res_bcs_125_108", "full_res_bcs_125_120", "full_res_bcs_125_132", "full_res_bcs_27_108", "full_res_bcs_27_120", "full_res_bcs_27_132", "full_res_bcs_m40_108", "full_res_bcs_m40_120", "full_res_bcs_m40_132", "full_res_wcs_27_108", "full_res_wcs_27_120", "full_res_wcs_27_132", "full_res_wcs_m40_108", "full_res_wcs_m40_120", "full_res_wcs_m40_132", "full_sf_125_108", "full_sf_125_120", "full_sf_125_132", "full_sf_27_108", "full_sf_27_120", "full_sf_27_132", "full_sf_m40_108", "full_sf_m40_120", "full_sf_m40_132", "full_ss_125_108", "full_ss_125_120", "full_ss_125_132", "full_ss_27_108", "full_ss_27_120", "full_ss_27_132", "full_ss_m40_108", "full_ss_m40_120", "full_ss_m40_132", "full_tt_125_108", "full_tt_125_120", "full_tt_125_132", "full_tt_27_108", "full_tt_27_120", "full_tt_27_132", "full_tt_m40_108", "full_tt_m40_120", "full_tt_m40_132", "nocap_bcs_125_120", "nocap_bcs_27_120", "nocap_bcs_m40_120", "nocap_ff_125_120", "nocap_ff_27_120", "nocap_ff_m40_120", "nocap_fs_125_120", "nocap_fs_27_120", "nocap_fs_m40_120", "nocap_hbt_bcs_125_120", "nocap_hbt_bcs_27_120", "nocap_hbt_bcs_m40_120", "nocap_hbt_wcs_125_120", "nocap_hbt_wcs_27_120", "nocap_hbt_wcs_m40_120", "nocap_res_bcs_125_120", "nocap_res_bcs_27_120", "nocap_res_bcs_m40_120", "nocap_res_wcs_125_120", "nocap_res_wcs_27_120", "nocap_res_wcs_m40_120", "nocap_sf_125_120", "nocap_sf_27_120", "nocap_sf_m40_120", "nocap_ss_125_120", "nocap_ss_27_120", "nocap_ss_m40_120", "nocap_tt_125_120", "nocap_tt_27_120", "nocap_tt_m40_120", "nocap_wcs_125_120", "nocap_wcs_27_120", "nocap_wcs_m40_120"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch), nocap (batch)
- Job `full/00`: klt-sim-c8bdbab48ebe, m6i.4xlarge, pool of 8, 2221 s.
- Job `full/01`: klt-sim-aefc9676c6ec, c6i.4xlarge, pool of 8, 2228 s.
- Job `full/02`: klt-sim-b19983bcbc48, m6i.4xlarge, pool of 8, 2240 s.
- Job `full/03`: klt-sim-60e3633eae7e, m6i.4xlarge, pool of 8, 2246 s.
- Job `full/04`: klt-sim-cb97c76219a7, m6i.4xlarge, pool of 8, 2272 s.
- Job `full/05`: klt-sim-b4b8252a7cbc, m6i.4xlarge, pool of 8, 2256 s.
- Job `full/06`: klt-sim-97364efcb644, c7i.4xlarge, pool of 8, 1723 s.
- Job `full/07`: klt-sim-5861b3d305c1, c6i.4xlarge, pool of 8, 2237 s.
- Job `full/08`: klt-sim-e754152b65ab, m6i.4xlarge, pool of 8, 2226 s.
- Job `nocap/00`: klt-sim-f6fcfd012d72, m6i.4xlarge, pool of 8, 1777 s.
- Job `nocap/01`: klt-sim-6e4b4c07a3e9, m6i.4xlarge, pool of 8, 1774 s.
- Job `nocap/02`: klt-sim-34c09817829c, m6i.4xlarge, pool of 8, 1754 s.
- Job `nocap/03`: klt-sim-e8ff5b68f2a6, m6i.4xlarge, pool of 8, 1757 s.
- Job `nocap/04`: klt-sim-2541a85f6309, m6i.4xlarge, pool of 8, 1752 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 68 of the 99 `full` units: 68 in this record and 0 in earlier records. The other 31 still need the 10 ns return. 31 have no verified run on this DUT. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_m40_108 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_bcs_m40_120 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_ff_125_108 | 9.901 | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | unscored |
| full_ff_125_120 | 9.901 | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | unscored |
| full_ff_125_132 | 9.901 | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | unscored |
| full_ff_27_108 | 9.901 | 0.9901932 to 0.9902039 | 1.163 to 2.073 | 1.168 to 2.078 | 0.990 to 0.990 | within |
| full_ff_27_120 | 9.901 | 0.9901932 to 0.9902039 | 1.163 to 2.073 | 1.168 to 2.078 | 0.990 to 0.990 | within |
| full_ff_27_132 | 9.901 | 0.9901932 to 0.9902039 | 1.163 to 2.073 | 1.168 to 2.078 | 0.990 to 0.990 | within |
| full_ff_m40_108 | 9.901 | 0.9900970 to 0.9901077 | 2.364 to 3.274 | 2.369 to 3.279 | 0.990 to 0.990 | within |
| full_ff_m40_120 | 9.901 | 0.9900970 to 0.9901077 | 2.364 to 3.274 | 2.369 to 3.279 | 0.990 to 0.990 | within |
| full_ff_m40_132 | 9.901 | 0.9900970 to 0.9901077 | 2.364 to 3.274 | 2.369 to 3.279 | 0.990 to 0.990 | within |
| full_fs_125_108 | 9.901 | 0.9904068 to 0.9904175 | 0.635 to 1.545 | 0.643 to 1.553 | 0.990 to 0.990 | unscored |
| full_fs_125_120 | 9.901 | 0.9904068 to 0.9904175 | 0.635 to 1.545 | 0.643 to 1.553 | 0.990 to 0.990 | unscored |
| full_fs_125_132 | 9.901 | 0.9904068 to 0.9904175 | 0.635 to 1.545 | 0.643 to 1.553 | 0.990 to 0.990 | unscored |
| full_fs_27_108 | 9.901 | 0.9901825 to 0.9901932 | 1.769 to 2.679 | 1.776 to 2.686 | 0.990 to 0.990 | within |
| full_fs_27_120 | 9.901 | 0.9901825 to 0.9901932 | 1.769 to 2.679 | 1.776 to 2.686 | 0.990 to 0.990 | within |
| full_fs_27_132 | 9.901 | 0.9901825 to 0.9901932 | 1.769 to 2.679 | 1.776 to 2.686 | 0.990 to 0.990 | within |
| full_fs_m40_108 | 9.901 | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | within |
| full_fs_m40_120 | 9.901 | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | within |
| full_fs_m40_132 | 9.901 | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | within |
| full_hbt_wcs_125_108 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_wcs_125_120 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_wcs_125_132 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_wcs_27_108 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_wcs_27_120 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_wcs_27_132 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_res_bcs_125_108 | 9.901 | 0.9903107 to 0.9903214 | 0.758 to 1.668 | 0.766 to 1.676 | 0.990 to 0.990 | unscored |
| full_res_bcs_125_120 | 9.901 | 0.9903107 to 0.9903214 | 0.758 to 1.668 | 0.766 to 1.676 | 0.990 to 0.990 | unscored |
| full_res_bcs_125_132 | 9.901 | 0.9903107 to 0.9903214 | 0.758 to 1.668 | 0.766 to 1.676 | 0.990 to 0.990 | unscored |
| full_res_bcs_27_108 | 9.901 | 0.9901291 to 0.9901398 | 2.478 to 3.388 | 2.485 to 3.395 | 0.990 to 0.990 | within |
| full_res_bcs_27_120 | 9.901 | 0.9901291 to 0.9901398 | 2.478 to 3.388 | 2.485 to 3.395 | 0.990 to 0.990 | within |
| full_res_bcs_27_132 | 9.901 | 0.9901291 to 0.9901398 | 2.478 to 3.388 | 2.485 to 3.395 | 0.990 to 0.990 | within |
| full_res_bcs_m40_108 | 9.901 | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | within |
| full_res_bcs_m40_132 | 9.901 | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_res_wcs_27_108 | 9.901 | 0.9901611 to 0.9901718 | 2.208 to 3.118 | 2.214 to 3.124 | 0.990 to 0.990 | within |
| full_res_wcs_27_120 | 9.901 | 0.9901611 to 0.9901718 | 2.208 to 3.118 | 2.214 to 3.124 | 0.990 to 0.990 | within |
| full_res_wcs_27_132 | 9.901 | 0.9901611 to 0.9901718 | 2.208 to 3.118 | 2.214 to 3.124 | 0.990 to 0.990 | within |
| full_res_wcs_m40_108 | 9.901 | 0.9900650 to 0.9900757 | 3.047 to 3.957 | 3.053 to 3.963 | 0.990 to 0.990 | within |
| full_res_wcs_m40_120 | 9.901 | 0.9900757 to 0.9900864 | 2.157 to 3.067 | 2.162 to 3.072 | 0.990 to 0.990 | within |
| full_res_wcs_m40_132 | 9.901 | 0.9900757 to 0.9900864 | 2.157 to 3.067 | 2.163 to 3.073 | 0.990 to 0.990 | within |
| full_sf_125_108 | 9.901 | 0.9902893 to 0.9903000 | 1.398 to 2.308 | 1.405 to 2.315 | 0.990 to 0.990 | within |
| full_sf_125_120 | 9.901 | 0.9902893 to 0.9903000 | 1.398 to 2.308 | 1.405 to 2.315 | 0.990 to 0.990 | within |
| full_sf_125_132 | 9.901 | 0.9902893 to 0.9903000 | 1.398 to 2.308 | 1.405 to 2.315 | 0.990 to 0.990 | within |
| full_sf_27_108 | 9.901 | 0.9901184 to 0.9901291 | 2.885 to 3.795 | 2.891 to 3.801 | 0.990 to 0.990 | within |
| full_sf_27_120 | 9.901 | 0.9901184 to 0.9901291 | 2.885 to 3.795 | 2.891 to 3.801 | 0.990 to 0.990 | within |
| full_sf_27_132 | 9.901 | 0.9901184 to 0.9901291 | 2.885 to 3.795 | 2.891 to 3.801 | 0.990 to 0.990 | within |
| full_sf_m40_108 | 9.901 | 0.9900543 to 0.9900650 | 2.232 to 3.142 | 2.237 to 3.147 | 0.990 to 0.990 | within |
| full_sf_m40_120 | 9.901 | 0.9900543 to 0.9900650 | 2.232 to 3.141 | 2.237 to 3.147 | 0.990 to 0.990 | within |
| full_sf_m40_132 | 9.901 | 0.9900543 to 0.9900650 | 2.232 to 3.142 | 2.237 to 3.147 | 0.990 to 0.990 | within |
| full_ss_125_108 | 9.901 | 0.9902679 to 0.9902786 | 2.491 to 3.401 | 2.499 to 3.409 | 0.990 to 0.990 | within |
| full_ss_125_120 | 9.901 | 0.9902679 to 0.9902786 | 2.491 to 3.401 | 2.499 to 3.409 | 0.990 to 0.990 | within |
| full_ss_125_132 | 9.901 | 0.9902679 to 0.9902786 | 2.491 to 3.401 | 2.499 to 3.409 | 0.990 to 0.990 | within |
| full_ss_27_108 | 9.901 | 0.9900970 to 0.9901077 | 2.325 to 3.235 | 2.332 to 3.242 | 0.990 to 0.990 | within |
| full_ss_27_120 | 9.901 | 0.9900970 to 0.9901077 | 2.325 to 3.235 | 2.332 to 3.242 | 0.990 to 0.990 | within |
| full_ss_27_132 | 9.901 | 0.9900970 to 0.9901077 | 2.325 to 3.235 | 2.332 to 3.242 | 0.990 to 0.990 | within |
| full_ss_m40_108 | 9.901 | 0.9900223 to 0.9900330 | 2.895 to 3.805 | 2.901 to 3.811 | 0.990 to 0.990 | within |
| full_ss_m40_120 | 9.901 | 0.9900223 to 0.9900330 | 2.895 to 3.805 | 2.901 to 3.811 | 0.990 to 0.990 | within |
| full_ss_m40_132 | 9.901 | 0.9900223 to 0.9900330 | 2.895 to 3.805 | 2.902 to 3.812 | 0.990 to 0.990 | within |
| full_tt_125_108 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_tt_125_120 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_tt_125_132 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_tt_27_108 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_tt_27_120 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_tt_27_132 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_tt_m40_108 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_tt_m40_120 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_tt_m40_132 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 68 units with an earlier result keep every verdict before the return; 68 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_108 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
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
| full_ff_125_108 | 4d, 10 µs paused startup | within | outside |
| full_ff_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_120 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_120 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_120 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_120 | 4c, step to 0.4 V | unscored | outside |
| full_ff_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_ff_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_125_120 | 4d, 10 µs paused startup | within | outside |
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
| full_fs_125_108 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_108 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_120 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_120 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_132 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_132 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_108 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_fs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_fs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_27_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_sf_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_108 | 4c, step to 0.4 V | outside | within |
| full_sf_125_108 | 4d, return from 0.60 V | within | outside |
| full_sf_125_108 | 4d, return from trip − 50 mV | within | outside |
| full_sf_125_108 | 4d, 10 µs paused startup | within | outside |
| full_sf_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_120 | 4c, step to 0.4 V | outside | within |
| full_sf_125_120 | 4d, return from 0.60 V | within | outside |
| full_sf_125_120 | 4d, return from trip − 50 mV | within | outside |
| full_sf_125_120 | 4d, 10 µs paused startup | within | outside |
| full_sf_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_132 | 4c, step to 0.4 V | outside | within |
| full_sf_125_132 | 4d, return from 0.60 V | within | outside |
| full_sf_125_132 | 4d, return from trip − 50 mV | within | outside |
| full_sf_125_132 | 4d, 10 µs paused startup | within | outside |
| full_sf_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_108 | 4c, step to 0.4 V | outside | within |
| full_sf_27_108 | 4d, return from 0.60 V | within | outside |
| full_sf_27_108 | 4d, return from trip − 50 mV | within | outside |
| full_sf_27_108 | 4d, 10 µs paused startup | within | outside |
| full_sf_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_120 | 4c, step to 0.4 V | outside | within |
| full_sf_27_120 | 4d, return from 0.60 V | within | outside |
| full_sf_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_27_120 | 4d, 10 µs paused startup | within | outside |
| full_sf_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_132 | 4c, step to 0.4 V | outside | within |
| full_sf_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_sf_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_27_132 | 4d, 10 µs paused startup | within | outside |
| full_sf_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_108 | 4d, return from 0.60 V | within | outside |
| full_sf_m40_108 | 4d, return from trip − 50 mV | within | outside |
| full_sf_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_sf_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_120 | 4d, return from 0.60 V | within | outside |
| full_sf_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_sf_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_sf_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_sf_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_ss_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_125_108 | 4c, step to 0.4 V | outside | within |
| full_ss_125_108 | 4d, return from 0.60 V | within | outside |
| full_ss_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_125_108 | 4d, 10 µs paused startup | within | outside |
| full_ss_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_ss_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_125_120 | 4d, 10 µs paused startup | within | outside |
| full_ss_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_ss_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_125_132 | 4d, 10 µs paused startup | within | outside |
| full_ss_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_ss_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_27_108 | 4d, 10 µs paused startup | within | outside |
| full_ss_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_ss_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_27_120 | 4d, 10 µs paused startup | within | outside |
| full_ss_27_132 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ss_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_ss_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_27_132 | 4d, 10 µs paused startup | within | outside |
| full_ss_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_108 | 4d, return from 0.60 V | within | outside |
| full_ss_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_ss_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_ss_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_ss_m40_132 | Bisected rising trip, 0.92 to 1.06 V | unscored | within |
| full_ss_m40_132 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ss_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_ss_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ss_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_tt_125_108 | 4c, step to 0.4 V | outside | within |
| full_tt_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_tt_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_125_108 | 4d, 10 µs paused startup | within | outside |
| full_tt_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_tt_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_125_120 | 4d, 10 µs paused startup | within | outside |
| full_tt_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_tt_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_125_132 | 4d, 10 µs paused startup | within | outside |
| full_tt_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_27_108 | 4c, step to 0.4 V | outside | within |
| full_tt_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_tt_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_27_108 | 4d, 10 µs paused startup | within | outside |
| full_tt_27_120 | 4c, step to 0.4 V | outside | within |
| full_tt_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_tt_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_27_120 | 4d, 10 µs paused startup | within | outside |
| full_tt_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_tt_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_27_132 | 4d, 10 µs paused startup | within | outside |
| full_tt_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_tt_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_tt_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_tt_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_tt_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_tt_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_tt_m40_132 | 4d, 10 µs paused startup | within | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881833 V → 0.901078 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.979 µs → 82510.571 µs (+757591.3 ns) | 40 of 91 | none |
| full_bcs_m40_120 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881843 V → 0.901071 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.890 µs → 82510.571 µs (+757681.0 ns) | 40 of 91 | none |
| full_ff_125_108 | no | 0.90898 to 0.91172 V → 0.98828 to 0.99102 V | n/a → 0.927353 V | pin held to the step deadline 0.000092 V → 0.988798 V (+988705.9 µV) | 12 V/s startup leaving valid low 75856.789 µs → 82529.265 µs (+6672476.5 ns) | 60 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now pin at the step deadline |
| full_ff_125_120 | no | 0.90898 to 0.91172 V → 0.98828 to 0.99102 V | n/a → 0.927353 V | pin held to the step deadline 0.000092 V → 0.988798 V (+988705.9 µV) | 12 V/s startup leaving valid low 75856.786 µs → 82529.265 µs (+6672479.2 ns) | 62 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now pin at the step deadline |
| full_ff_125_132 | no | 0.90898 to 0.91172 V → 0.98828 to 0.99102 V | n/a → 0.927395 V | pin held to the step deadline 0.000092 V → 0.988798 V (+988705.9 µV) | 12 V/s startup leaving valid low 75856.787 µs → 82529.256 µs (+6672469.8 ns) | 62 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now pin at the step deadline |
| full_ff_27_108 | no | 0.96367 to 0.96641 V → 0.98828 to 0.99102 V | 0.862363 V → 0.903536 V | pin held to the step deadline 0.000072 V → 0.990953 V (+990881.3 µV) | 12 V/s startup leaving valid low 80513.616 µs → 82517.863 µs (+2004246.3 ns) | 37 of 91 | none |
| full_ff_27_120 | no | 0.96367 to 0.96641 V → 0.98828 to 0.99102 V | 0.862286 V → 0.903487 V | pin held to the step deadline 0.000072 V → 0.990953 V (+990881.3 µV) | 12 V/s startup leaving valid low 80513.616 µs → 82517.863 µs (+2004246.3 ns) | 39 of 91 | none |
| full_ff_27_132 | no | 0.96367 to 0.96641 V → 0.98828 to 0.99102 V | 0.862363 V → 0.903495 V | pin held to the step deadline 0.000072 V → 0.990953 V (+990881.3 µV) | 12 V/s startup leaving valid low 80513.616 µs → 82517.912 µs (+2004296.2 ns) | 39 of 91 | none |
| full_ff_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.880397 V → 0.901066 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81728.851 µs → 82511.144 µs (+782293.5 ns) | 39 of 91 | none |
| full_ff_m40_120 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.880399 V → 0.901123 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81728.851 µs → 82511.175 µs (+782324.7 ns) | 38 of 91 | none |
| full_ff_m40_132 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.880407 V → 0.901092 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81728.854 µs → 82511.184 µs (+782329.6 ns) | 39 of 91 | none |
| full_fs_125_108 | no | 0.87344 to 0.87617 V → 0.98828 to 0.99102 V | 0.866970 V → 0.921444 V | maximum pin in the first 80 ms 0.958539 V → 0.178633 V (-779905.4 µV) | 12 V/s startup leaving valid low 72799.211 µs → 82534.840 µs (+9735629.1 ns) | 53 of 91 | none |
| full_fs_125_120 | no | 0.87344 to 0.87617 V → 0.98828 to 0.99102 V | 0.866946 V → 0.921523 V | maximum pin in the first 80 ms 0.958593 V → 0.178633 V (-779959.2 µV) | 12 V/s startup leaving valid low 72799.212 µs → 82534.840 µs (+9735628.4 ns) | 53 of 91 | none |
| full_fs_125_132 | no | 0.87344 to 0.87617 V → 0.98828 to 0.99102 V | 0.866987 V → 0.921434 V | maximum pin in the first 80 ms 0.958574 V → 0.178633 V (-779940.5 µV) | 12 V/s startup leaving valid low 72799.212 µs → 82534.920 µs (+9735707.9 ns) | 52 of 91 | none |
| full_fs_27_108 | no | 0.95820 to 0.96094 V → 0.98828 to 0.99102 V | 0.831309 V → 0.905233 V | pin held to the step deadline 0.000073 V → 0.990985 V (+990911.9 µV) | 12 V/s startup leaving valid low 80029.665 µs → 82517.882 µs (+2488216.9 ns) | 44 of 91 | none |
| full_fs_27_120 | no | 0.95820 to 0.96094 V → 0.98828 to 0.99102 V | 0.831310 V → 0.905235 V | pin held to the step deadline 0.000073 V → 0.990985 V (+990911.9 µV) | 12 V/s startup leaving valid low 80029.665 µs → 82517.880 µs (+2488215.0 ns) | 46 of 91 | none |
| full_fs_27_132 | no | 0.95820 to 0.96094 V → 0.98828 to 0.99102 V | 0.831403 V → 0.905236 V | pin held to the step deadline 0.000073 V → 0.990985 V (+990911.9 µV) | 12 V/s startup leaving valid low 80029.096 µs → 82517.882 µs (+2488786.5 ns) | 46 of 91 | none |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.873468 V → 0.902177 V | pin held to the step deadline 0.000062 V → 0.991015 V (+990952.3 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82500.950 µs (+720399.6 ns) | 39 of 91 | none |
| full_fs_m40_120 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.873491 V → 0.902162 V | pin held to the step deadline 0.000062 V → 0.991015 V (+990952.3 µV) | 12 V/s startup leaving valid low 81780.536 µs → 82508.633 µs (+728096.9 ns) | 42 of 91 | none |
| full_fs_m40_132 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.873537 V → 0.902162 V | pin held to the step deadline 0.000062 V → 0.991015 V (+990952.3 µV) | 12 V/s startup reaching half-rail 81780.733 µs → 82499.675 µs (+718941.3 ns) | 42 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_hbt_wcs_125_108 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913135 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 51 of 91 | none |
| full_hbt_wcs_125_120 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891731 V → 0.913026 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 54 of 91 | none |
| full_hbt_wcs_125_132 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913123 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.952 µs → 82528.616 µs (+3425664.0 ns) | 52 of 91 | none |
| full_hbt_wcs_27_108 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880128 V → 0.902188 V | 1 µs dip margin -0.458040 V → 0.291892 V (+749932.1 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.398 µs (+948953.1 ns) | 39 of 91 | none |
| full_hbt_wcs_27_120 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880123 V → 0.902203 V | pin at the step deadline 0.399863 V → 0.000674 V (-399189.3 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.399 µs (+948953.7 ns) | 38 of 91 | none |
| full_hbt_wcs_27_132 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880129 V → 0.902192 V | maximum pin in the first 80 ms 0.099879 V → 0.293030 V (+193151.2 µV) | 12 V/s startup leaving valid low 81566.447 µs → 82515.398 µs (+948951.0 ns) | 40 of 91 | none |
| full_res_bcs_125_108 | no | 0.95000 to 0.95273 V → 0.98828 to 0.99102 V | 0.891674 V → 0.912643 V | 1 µs dip margin -0.539899 V → 0.290741 V (+830639.9 µV) | 12 V/s startup leaving valid low 79344.948 µs → 82527.002 µs (+3182053.9 ns) | 51 of 87 | none |
| full_res_bcs_125_120 | no | 0.95000 to 0.95273 V → 0.98828 to 0.99102 V | 0.891687 V → 0.912643 V | 1 µs dip margin -0.599898 V → 0.289131 V (+889028.9 µV) | 12 V/s startup leaving valid low 79344.948 µs → 82527.002 µs (+3182053.9 ns) | 51 of 87 | none |
| full_res_bcs_125_132 | no | 0.95000 to 0.95273 V → 0.98828 to 0.99102 V | 0.891673 V → 0.912584 V | 1 µs dip margin -0.659896 V → 0.286918 V (+946814.3 µV) | 12 V/s startup leaving valid low 79345.002 µs → 82527.090 µs (+3182087.8 ns) | 51 of 87 | none |
| full_res_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.881815 V → 0.902338 V | 1 µs dip margin -0.539925 V → 0.291885 V (+831809.6 µV) | 12 V/s startup reaching half-rail 81612.520 µs → 82512.196 µs (+899675.8 ns) | 39 of 87 | none |
| full_res_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.881685 V → 0.902338 V | 1 µs dip margin -0.599925 V → 0.290007 V (+889932.4 µV) | 12 V/s startup reaching half-rail 81612.520 µs → 82512.196 µs (+899675.8 ns) | 39 of 87 | none |
| full_res_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.881816 V → 0.902338 V | 1 µs dip margin -0.659924 V → 0.288113 V (+948037.1 µV) | 12 V/s startup leaving valid low 81612.500 µs → 82514.136 µs (+901636.6 ns) | 39 of 87 | none |
| full_res_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894733 V → 0.901003 V | 1 µs dip margin -0.539937 V → 0.292263 V (+832199.9 µV) | 12 V/s startup reaching half-rail 82055.217 µs → 82500.950 µs (+445733.0 ns) | 41 of 87 | none |
| full_res_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894778 V → 0.900926 V | 1 µs dip margin -0.599938 V → 0.290445 V (+890382.7 µV) | 12 V/s startup leaving valid low 82054.350 µs → 82507.204 µs (+452854.1 ns) | 40 of 91 | none |
| full_res_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894780 V → 0.900919 V | 1 µs dip margin -0.659937 V → 0.288664 V (+948600.8 µV) | 12 V/s startup leaving valid low 82054.182 µs → 82507.647 µs (+453464.9 ns) | 38 of 87 | none |
| full_res_wcs_27_108 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.878554 V → 0.902195 V | maximum pin in the first 80 ms 0.099880 V → 0.291153 V (+191273.0 µV) | 12 V/s startup leaving valid low 81522.552 µs → 82516.538 µs (+993986.2 ns) | 40 of 91 | none |
| full_res_wcs_27_120 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.878554 V → 0.902203 V | 0.60 V fault minimum pin 0.580579 V → 0.000128 V (-580451.1 µV) | 12 V/s startup leaving valid low 81522.552 µs → 82516.539 µs (+993986.4 ns) | 39 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_27_132 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.878552 V → 0.902203 V | 0.60 V return pin at the start 0.599958 V → 0.000129 V (-599829.2 µV) | 12 V/s startup leaving valid low 81522.551 µs → 82516.537 µs (+993986.3 ns) | 39 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893799 V → 0.900896 V | 0.60 V fault minimum pin 0.516599 V → 0.000135 V (-516464.4 µV) | 12 V/s startup reaching half-rail 82031.235 µs → 82501.115 µs (+469880.9 ns) | 43 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893816 V → 0.901003 V | 0.60 V return pin at the start 0.600139 V → 0.000135 V (-600004.0 µV) | 12 V/s startup reaching half-rail 82030.405 µs → 82500.950 µs (+470544.8 ns) | 39 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893828 V → 0.900896 V | 0.60 V return pin at the start 0.600030 V → 0.000135 V (-599895.5 µV) | 12 V/s startup reaching half-rail 82030.097 µs → 82501.526 µs (+471428.9 ns) | 39 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_sf_125_108 | no | 0.96914 to 0.97188 V → 0.98828 to 0.99102 V | 0.896683 V → 0.908073 V | pin held to the step deadline 0.000096 V → 0.990730 V (+990633.7 µV) | 12 V/s startup leaving valid low 80940.830 µs → 82526.049 µs (+1585219.2 ns) | 46 of 87 | none |
| full_sf_125_120 | no | 0.96914 to 0.97188 V → 0.98828 to 0.99102 V | 0.896606 V → 0.908068 V | pin held to the step deadline 0.000096 V → 0.990730 V (+990633.7 µV) | 12 V/s startup leaving valid low 80940.830 µs → 82526.049 µs (+1585219.2 ns) | 48 of 87 | none |
| full_sf_125_132 | no | 0.96914 to 0.97188 V → 0.98828 to 0.99102 V | 0.896699 V → 0.908068 V | pin held to the step deadline 0.000096 V → 0.990730 V (+990633.7 µV) | 12 V/s startup leaving valid low 80940.827 µs → 82525.828 µs (+1585001.2 ns) | 50 of 87 | none |
| full_sf_27_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.893710 V → 0.901500 V | pin held to the step deadline 0.000075 V → 0.991012 V (+990936.3 µV) | 12 V/s startup leaving valid low 81851.574 µs → 82513.647 µs (+662073.1 ns) | 37 of 87 | none |
| full_sf_27_120 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.893706 V → 0.901483 V | pin held to the step deadline 0.000075 V → 0.991012 V (+990936.3 µV) | 12 V/s startup leaving valid low 81851.553 µs → 82513.560 µs (+662006.5 ns) | 37 of 87 | none |
| full_sf_27_132 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.893708 V → 0.901500 V | pin held to the step deadline 0.000075 V → 0.991012 V (+990936.3 µV) | 12 V/s startup leaving valid low 81851.582 µs → 82513.648 µs (+662065.9 ns) | 37 of 87 | none |
| full_sf_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.897401 V → 0.900816 V | 1 µs dip margin -0.539932 V → 0.293177 V (+833108.4 µV) | 12 V/s startup reaching half-rail 82067.128 µs → 82500.949 µs (+433821.9 ns) | 42 of 91 | none |
| full_sf_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.897401 V → 0.900781 V | 1 µs dip margin -0.599930 V → 0.291658 V (+891587.9 µV) | 12 V/s startup reaching half-rail 82059.044 µs → 82500.949 µs (+441905.0 ns) | 39 of 91 | none |
| full_sf_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.897337 V → 0.900807 V | 1 µs dip margin -0.659922 V → 0.290041 V (+949963.3 µV) | 12 V/s startup reaching half-rail 82059.581 µs → 82499.623 µs (+440042.1 ns) | 38 of 87 | none |
| full_ss_125_108 | no | 0.96914 to 0.97188 V → 0.98828 to 0.99102 V | 0.881058 V → 0.906578 V | pin held to the step deadline 0.000100 V → 0.990881 V (+990781.0 µV) | 12 V/s startup leaving valid low 80826.626 µs → 82525.399 µs (+1698772.2 ns) | 47 of 87 | none |
| full_ss_125_120 | no | 0.96914 to 0.97188 V → 0.98828 to 0.99102 V | 0.881061 V → 0.906658 V | pin held to the step deadline 0.000100 V → 0.990881 V (+990781.0 µV) | 12 V/s startup leaving valid low 80826.626 µs → 82525.399 µs (+1698772.3 ns) | 49 of 87 | none |
| full_ss_125_132 | no | 0.96914 to 0.97188 V → 0.98828 to 0.99102 V | 0.881073 V → 0.906643 V | pin held to the step deadline 0.000100 V → 0.990881 V (+990781.0 µV) | 12 V/s startup leaving valid low 80826.526 µs → 82525.423 µs (+1698896.7 ns) | 49 of 87 | none |
| full_ss_27_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893683 V → 0.901609 V | 1 µs dip margin -0.538626 V → 0.289575 V (+828201.1 µV) | 12 V/s startup leaving valid low 82018.651 µs → 82510.199 µs (+491547.9 ns) | 43 of 87 | none |
| full_ss_27_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893683 V → 0.901603 V | 1 µs dip margin -0.039652 V → 0.287267 V (+326918.9 µV) | 12 V/s startup reaching half-rail 82018.669 µs → 82500.951 µs (+482281.5 ns) | 45 of 87 | none |
| full_ss_27_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893683 V → 0.901622 V | 1 µs dip minimum filter node 0.604701 V → 0.475068 V (-129632.8 µV) | 12 V/s startup reaching half-rail 82018.639 µs → 82501.562 µs (+482922.6 ns) | 43 of 87 | none |
| full_ss_m40_108 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899257 V → 0.900883 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup leaving valid low 82240.111 µs → 82504.937 µs (+264826.8 ns) | 42 of 91 | none |
| full_ss_m40_120 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899323 V → 0.900883 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82240.372 µs → 82500.950 µs (+260578.2 ns) | 40 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_ss_m40_132 | no | n/a → 0.98828 to 0.99102 V | 0.899323 V → 0.900883 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82241.598 µs → 82498.938 µs (+257339.3 ns) | 38 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now rising midpoint; now rising bracket, high end; now pin at the high search hold; now rising bracket, low end |
| full_tt_125_108 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913135 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 51 of 91 | none |
| full_tt_125_120 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891731 V → 0.913026 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 54 of 91 | none |
| full_tt_125_132 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913123 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.952 µs → 82528.616 µs (+3425664.0 ns) | 52 of 91 | none |
| full_tt_27_108 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880128 V → 0.902188 V | 1 µs dip margin -0.458040 V → 0.291892 V (+749932.1 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.398 µs (+948953.1 ns) | 39 of 91 | none |
| full_tt_27_120 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880123 V → 0.902203 V | pin at the step deadline 0.399863 V → 0.000674 V (-399189.3 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.399 µs (+948953.7 ns) | 38 of 91 | none |
| full_tt_27_132 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880129 V → 0.902192 V | maximum pin in the first 80 ms 0.099879 V → 0.293030 V (+193151.2 µV) | 12 V/s startup leaving valid low 81566.447 µs → 82515.398 µs (+948951.0 ns) | 40 of 91 | none |
| full_tt_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894283 V → 0.900911 V | 1 µs dip margin -0.539839 V → 0.292321 V (+832159.7 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_tt_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.901020 V | 1 µs dip margin -0.390342 V → 0.290458 V (+680800.5 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_tt_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.900912 V | 1 µs dip minimum filter node 0.599406 V → 0.469573 V (-129833.1 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82501.272 µs (+459732.2 ns) | 40 of 91 | none |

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
| Bisected rising trip, 0.92 to 1.06 V | 68 | 0 | 0 | 31 |
| Rising trip, 100 µs paused startup | 68 | 0 | 0 | 31 |
| Rising trip, 10 µs paused startup | 68 | 0 | 0 | 31 |
| Row 3, one release and one assertion on the quasi-static sweep | 68 | 0 | 0 | 31 |
| Paired hysteresis, 50 to 150 mV | 68 | 0 | 0 | 31 |
| 4a, high through the 1 µs dip and 10 µs recovery | 68 | 0 | 0 | 31 |
| 4b, 3 µs fault at 0.60 V | 68 | 0 | 0 | 31 |
| 4b, 3 µs fault at falling trip − 50 mV | 65 | 0 | 3 | 31 |
| 4c, step to 0.4 V | 29 | 39 | 0 | 31 |
| 4c, cold 100 µs ramp | 68 | 0 | 0 | 31 |
| 4c, cold 10 µs ramp | 68 | 0 | 0 | 31 |
| Released high without pull-up | 68 | 0 | 0 | 31 |
| 4d, 12 V/s startup | 0 | 0 | 68 | 31 |
| 4d, return from 0.60 V | 0 | 68 | 0 | 31 |
| 4d, return from trip − 50 mV | 0 | 68 | 0 | 31 |
| 4d, 12 V/s recovery from 0.4 V | 59 | 0 | 9 | 31 |
| 4d, 100 µs paused startup | 0 | 1 | 67 | 31 |
| 4d, 10 µs paused startup | 0 | 68 | 0 | 31 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 5.475 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90102 | 88.63 | n/a | 0.901 | 6.330 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90091 | 88.74 | n/a | 0.901 | 7.201 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 5.550 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.45 | n/a | 0.902 | 6.362 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 7.191 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.91313 | 76.51 | n/a | 0.913 | 6.914 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91303 | 76.62 | n/a | 0.913 | 7.751 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.91312 | 76.53 | n/a | 0.913 | 8.606 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ss_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90088 | 88.77 | n/a | 0.901 | 5.253 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90088 | 88.77 | n/a | 0.901 | 6.106 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90088 | 88.77 | n/a | 0.901 | 6.975 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90161 | 88.04 | n/a | 0.902 | 5.302 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90160 | 88.05 | n/a | 0.902 | 6.109 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90162 | 88.03 | n/a | 0.902 | 6.933 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.90658 | 83.07 | n/a | 0.907 | 5.646 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90666 | 82.99 | n/a | 0.907 | 6.409 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.90664 | 83.01 | n/a | 0.907 | 7.189 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90107 | 88.58 | n/a | 0.901 | 5.686 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90112 | 88.53 | n/a | 0.901 | 6.545 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90109 | 88.56 | n/a | 0.901 | 7.420 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90354 | 86.11 | n/a | 0.904 | 5.879 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90349 | 86.16 | n/a | 0.903 | 6.705 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90349 | 86.15 | n/a | 0.903 | 7.550 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.92735 | 62.30 | n/a | 0.927 | 10.342 | 0.000 / 1.298 | 2 / 2 | yes |
| full_ff_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.92735 | 62.30 | n/a | 0.927 | 11.404 | 0.000 / 1.298 | 2 / 2 | yes |
| full_ff_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.92740 | 62.25 | n/a | 0.927 | 12.494 | 0.000 / 1.298 | 2 / 2 | yes |
| full_sf_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90082 | 88.83 | n/a | 0.901 | 5.367 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90078 | 88.87 | n/a | 0.901 | 6.221 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90081 | 88.84 | n/a | 0.901 | 7.092 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90150 | 88.15 | n/a | 0.901 | 5.423 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90148 | 88.17 | n/a | 0.901 | 6.233 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90150 | 88.15 | n/a | 0.901 | 7.060 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.90807 | 81.58 | n/a | 0.908 | 6.120 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.90807 | 81.58 | n/a | 0.908 | 6.914 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.90807 | 81.58 | n/a | 0.908 | 7.730 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90218 | 87.47 | n/a | 0.902 | 5.576 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90216 | 87.49 | n/a | 0.902 | 6.432 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90216 | 87.49 | n/a | 0.902 | 7.304 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90523 | 84.42 | n/a | 0.905 | 5.686 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90524 | 84.41 | n/a | 0.905 | 6.502 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90524 | 84.41 | n/a | 0.905 | 7.336 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.92144 | 68.20 | n/a | 0.921 | 8.109 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.92152 | 68.13 | n/a | 0.921 | 9.016 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.92143 | 68.21 | n/a | 0.921 | 9.939 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90100 | 88.65 | n/a | 0.901 | 6.012 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90093 | 88.72 | n/a | 0.901 | 6.950 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90092 | 88.73 | n/a | 0.901 | 7.904 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90234 | 87.31 | n/a | 0.902 | 6.087 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90234 | 87.31 | n/a | 0.902 | 6.977 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90234 | 87.31 | n/a | 0.902 | 7.885 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.91264 | 77.01 | n/a | 0.913 | 7.453 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91264 | 77.01 | n/a | 0.913 | 8.361 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.91258 | 77.06 | n/a | 0.913 | 9.290 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90090 | 88.75 | n/a | 0.901 | 5.031 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90100 | 88.65 | n/a | 0.901 | 5.818 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90090 | 88.75 | n/a | 0.901 | 6.619 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.45 | n/a | 0.902 | 5.105 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.45 | n/a | 0.902 | 5.853 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.45 | n/a | 0.902 | 6.616 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_108 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 5.550 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_120 | 0.98828 to 0.99102 | 0.98965 | 0.90220 | 87.45 | n/a | 0.902 | 6.362 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_132 | 0.98828 to 0.99102 | 0.98965 | 0.90219 | 87.46 | n/a | 0.902 | 7.191 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_108 | 0.98828 to 0.99102 | 0.98965 | 0.91313 | 76.51 | n/a | 0.913 | 6.914 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.91303 | 76.62 | n/a | 0.913 | 7.751 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_125_132 | 0.98828 to 0.99102 | 0.98965 | 0.91312 | 76.53 | n/a | 0.913 | 8.606 | 0.000 / 1.299 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90108 | 88.57 | n/a | 0.901 | 6.245 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90107 | 88.58 | n/a | 0.901 | 7.186 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_108 | 0.60000 | 0.00268 | 0.292 | yes |
| full_tt_m40_120 | 0.60000 | 0.00280 | 0.290 | yes |
| full_tt_m40_132 | 0.60000 | 0.00290 | 0.289 | yes |
| full_tt_27_108 | 0.59997 | 0.00360 | 0.292 | yes |
| full_tt_27_120 | 0.59997 | 0.00374 | 0.290 | yes |
| full_tt_27_132 | 0.59997 | 0.00389 | 0.288 | yes |
| full_tt_125_108 | 0.59876 | 0.00535 | 0.291 | yes |
| full_tt_125_120 | 0.59876 | 0.00551 | 0.289 | yes |
| full_tt_125_132 | 0.59876 | 0.00570 | 0.287 | yes |
| full_ss_m40_108 | 0.60000 | 0.00284 | 0.290 | yes |
| full_ss_m40_120 | 0.60000 | 0.00294 | 0.287 | yes |
| full_ss_m40_132 | 0.60000 | 0.00303 | 0.285 | yes |
| full_ss_27_108 | 0.60000 | 0.00382 | 0.290 | yes |
| full_ss_27_120 | 0.60000 | 0.00394 | 0.287 | yes |
| full_ss_27_132 | 0.60000 | 0.00408 | 0.285 | yes |
| full_ss_125_108 | 0.59972 | 0.00573 | 0.290 | yes |
| full_ss_125_120 | 0.59972 | 0.00584 | 0.288 | yes |
| full_ss_125_132 | 0.59972 | 0.00601 | 0.285 | yes |
| full_ff_m40_108 | 0.60000 | 0.00260 | 0.294 | yes |
| full_ff_m40_120 | 0.60000 | 0.00273 | 0.293 | yes |
| full_ff_m40_132 | 0.60000 | 0.00283 | 0.291 | yes |
| full_ff_27_108 | 0.59989 | 0.00346 | 0.293 | yes |
| full_ff_27_120 | 0.59989 | 0.00362 | 0.292 | yes |
| full_ff_27_132 | 0.59989 | 0.00379 | 0.290 | yes |
| full_ff_125_108 | 0.59642 | 0.00508 | 0.290 | yes |
| full_ff_125_120 | 0.59644 | 0.00528 | 0.288 | yes |
| full_ff_125_132 | 0.59644 | 0.00550 | 0.287 | yes |
| full_sf_m40_108 | 0.60000 | 0.00279 | 0.293 | yes |
| full_sf_m40_120 | 0.60000 | 0.00288 | 0.292 | yes |
| full_sf_m40_132 | 0.60000 | 0.00298 | 0.290 | yes |
| full_sf_27_108 | 0.59999 | 0.00375 | 0.293 | yes |
| full_sf_27_120 | 0.59999 | 0.00385 | 0.291 | yes |
| full_sf_27_132 | 0.59999 | 0.00398 | 0.289 | yes |
| full_sf_125_108 | 0.59952 | 0.00558 | 0.292 | yes |
| full_sf_125_120 | 0.59952 | 0.00570 | 0.291 | yes |
| full_sf_125_132 | 0.59952 | 0.00586 | 0.289 | yes |
| full_fs_m40_108 | 0.60000 | 0.00260 | 0.291 | yes |
| full_fs_m40_120 | 0.60000 | 0.00276 | 0.289 | yes |
| full_fs_m40_132 | 0.60000 | 0.00286 | 0.287 | yes |
| full_fs_27_108 | 0.59993 | 0.00349 | 0.291 | yes |
| full_fs_27_120 | 0.59993 | 0.00367 | 0.289 | yes |
| full_fs_27_132 | 0.59993 | 0.00381 | 0.287 | yes |
| full_fs_125_108 | 0.59737 | 0.00516 | 0.289 | yes |
| full_fs_125_120 | 0.59738 | 0.00537 | 0.286 | yes |
| full_fs_125_132 | 0.59738 | 0.00559 | 0.285 | yes |
| full_res_bcs_m40_108 | 0.60000 | 0.00239 | 0.292 | yes |
| full_res_bcs_m40_120 | 0.60000 | 0.00264 | 0.290 | yes |
| full_res_bcs_m40_132 | 0.60000 | 0.00278 | 0.289 | yes |
| full_res_bcs_27_108 | 0.59997 | 0.00330 | 0.292 | yes |
| full_res_bcs_27_120 | 0.59997 | 0.00356 | 0.290 | yes |
| full_res_bcs_27_132 | 0.59997 | 0.00376 | 0.288 | yes |
| full_res_bcs_125_108 | 0.59874 | 0.00505 | 0.291 | yes |
| full_res_bcs_125_120 | 0.59875 | 0.00533 | 0.289 | yes |
| full_res_bcs_125_132 | 0.59876 | 0.00559 | 0.287 | yes |
| full_res_wcs_m40_108 | 0.60000 | 0.00277 | 0.292 | yes |
| full_res_wcs_m40_120 | 0.60000 | 0.00283 | 0.291 | yes |
| full_res_wcs_m40_132 | 0.60000 | 0.00293 | 0.289 | yes |
| full_res_wcs_27_108 | 0.59997 | 0.00370 | 0.292 | yes |
| full_res_wcs_27_120 | 0.59997 | 0.00378 | 0.290 | yes |
| full_res_wcs_27_132 | 0.59997 | 0.00390 | 0.288 | yes |
| full_hbt_wcs_27_108 | 0.59997 | 0.00360 | 0.292 | yes |
| full_hbt_wcs_27_120 | 0.59997 | 0.00374 | 0.290 | yes |
| full_hbt_wcs_27_132 | 0.59997 | 0.00389 | 0.288 | yes |
| full_hbt_wcs_125_108 | 0.59876 | 0.00535 | 0.291 | yes |
| full_hbt_wcs_125_120 | 0.59876 | 0.00551 | 0.289 | yes |
| full_hbt_wcs_125_132 | 0.59876 | 0.00570 | 0.287 | yes |
| full_bcs_m40_108 | 0.60000 | 0.00239 | 0.294 | yes |
| full_bcs_m40_120 | 0.60000 | 0.00262 | 0.293 | yes |
| nocap_tt_m40_120 | 0.00005 | 0.00001 | -0.600 | no |
| nocap_tt_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_tt_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_ss_m40_120 | 0.00005 | 0.00001 | -0.600 | no |
| nocap_ss_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_ss_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_ff_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_ff_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_ff_125_120 | 0.00009 | 0.00004 | -0.600 | no |
| nocap_sf_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_sf_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_sf_125_120 | 0.00009 | 0.00003 | -0.600 | no |
| nocap_fs_m40_120 | 0.00005 | 0.00001 | -0.600 | no |
| nocap_fs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_fs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_res_bcs_m40_120 | 0.00005 | 0.00000 | -0.600 | no |
| nocap_res_bcs_27_120 | 0.00007 | 0.00000 | -0.600 | no |
| nocap_res_bcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_res_wcs_m40_120 | 0.00006 | 0.00001 | -0.600 | no |
| nocap_res_wcs_27_120 | 0.00007 | 0.00002 | -0.600 | no |
| nocap_res_wcs_125_120 | 0.00009 | 0.00004 | -0.600 | no |
| nocap_hbt_bcs_m40_120 | 0.00005 | 0.00001 | -0.600 | no |
| nocap_hbt_bcs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_hbt_bcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_hbt_wcs_m40_120 | 0.00005 | 0.00001 | -0.600 | no |
| nocap_hbt_wcs_27_120 | 0.00007 | 0.00001 | -0.600 | no |
| nocap_hbt_wcs_125_120 | 0.00009 | 0.00002 | -0.600 | no |
| nocap_bcs_m40_120 | 0.00005 | 0.00000 | -0.600 | no |
| nocap_bcs_27_120 | 0.00007 | 0.00000 | -0.600 | no |
| nocap_bcs_125_120 | 0.00009 | 0.00003 | -0.600 | no |
| nocap_wcs_m40_120 | 0.00006 | 0.00002 | -0.600 | no |
| nocap_wcs_27_120 | 0.00007 | 0.00002 | -0.600 | no |
| nocap_wcs_125_120 | 0.00009 | 0.00003 | -0.600 | no |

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
| full_ff_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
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
| full_fs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_fs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| nocap_tt_m40_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
| nocap_tt_27_120 | 9.901 | 9.901 | n/a | 9.901 | 9.901 |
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
| full_tt_m40_108 | 0.60 V | 0.60000 | 0.00013 | 1.847 | 1.788 | no | yes |
| full_tt_m40_108 | trip − 50 mV | 0.85091 | 0.00007 | 1.541 | 1.416 | no | yes |
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 1.961 | 1.888 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.85102 | 0.00007 | 1.650 | 1.525 | no | yes |
| full_tt_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.062 | 1.981 | no | yes |
| full_tt_m40_132 | trip − 50 mV | 0.85091 | 0.00007 | 1.746 | 1.621 | no | yes |
| full_tt_27_108 | 0.60 V | 0.60000 | 0.00013 | 1.945 | 1.885 | no | yes |
| full_tt_27_108 | trip − 50 mV | 0.85219 | 0.00008 | 1.660 | 1.535 | no | yes |
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.059 | 1.987 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.85220 | 0.00008 | 1.769 | 1.644 | no | yes |
| full_tt_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.162 | 2.081 | no | yes |
| full_tt_27_132 | trip − 50 mV | 0.85219 | 0.00008 | 1.866 | 1.741 | no | yes |
| full_tt_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.184 | 2.127 | no | yes |
| full_tt_125_108 | trip − 50 mV | 0.86313 | 0.00010 | 1.838 | 1.713 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.302 | 2.232 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.86303 | 0.00010 | 1.949 | 1.824 | no | yes |
| full_tt_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.407 | 2.328 | no | yes |
| full_tt_125_132 | trip − 50 mV | 0.86312 | 0.00010 | 2.048 | 1.923 | no | yes |
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.00019 | 1.935 | 1.875 | no | yes |
| full_ss_m40_108 | trip − 50 mV | 0.85088 | 0.00008 | 1.475 | 1.350 | no | yes |
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.00019 | 2.048 | 1.976 | no | yes |
| full_ss_m40_120 | trip − 50 mV | 0.85088 | 0.00008 | 1.583 | 1.458 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.00019 | 2.151 | 2.070 | no | yes |
| full_ss_m40_132 | trip − 50 mV | 0.85088 | 0.00008 | 1.679 | 1.554 | no | yes |
| full_ss_27_108 | 0.60 V | 0.60000 | 0.00017 | 1.926 | 1.867 | no | yes |
| full_ss_27_108 | trip − 50 mV | 0.85161 | 0.00009 | 1.589 | 1.464 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00017 | 2.041 | 1.969 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.85160 | 0.00009 | 1.698 | 1.573 | no | yes |
| full_ss_27_132 | 0.60 V | 0.60000 | 0.00017 | 2.145 | 2.064 | no | yes |
| full_ss_27_132 | trip − 50 mV | 0.85162 | 0.00009 | 1.795 | 1.670 | no | yes |
| full_ss_125_108 | 0.60 V | 0.60000 | 0.00017 | 2.113 | 2.055 | no | yes |
| full_ss_125_108 | trip − 50 mV | 0.85658 | 0.00011 | 1.773 | 1.648 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.00017 | 2.232 | 2.161 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.85666 | 0.00011 | 1.885 | 1.760 | no | yes |
| full_ss_125_132 | 0.60 V | 0.60000 | 0.00017 | 2.339 | 2.258 | no | yes |
| full_ss_125_132 | trip − 50 mV | 0.85664 | 0.00011 | 1.985 | 1.860 | no | yes |
| full_ff_m40_108 | 0.60 V | 0.60000 | 0.00010 | 1.853 | 1.793 | no | yes |
| full_ff_m40_108 | trip − 50 mV | 0.85106 | 0.00007 | 1.614 | 1.489 | no | yes |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00010 | 1.965 | 1.893 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.85112 | 0.00007 | 1.722 | 1.597 | no | yes |
| full_ff_m40_132 | 0.60 V | 0.60000 | 0.00010 | 2.067 | 1.985 | no | yes |
| full_ff_m40_132 | trip − 50 mV | 0.85109 | 0.00007 | 1.817 | 1.692 | no | yes |
| full_ff_27_108 | 0.60 V | 0.60000 | 0.00010 | 1.999 | 1.940 | no | yes |
| full_ff_27_108 | trip − 50 mV | 0.85354 | 0.00007 | 1.731 | 1.606 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.113 | 2.041 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.85349 | 0.00007 | 1.840 | 1.715 | no | yes |
| full_ff_27_132 | 0.60 V | 0.60000 | 0.00010 | 2.214 | 2.133 | no | yes |
| full_ff_27_132 | trip − 50 mV | 0.85349 | 0.00007 | 1.935 | 1.810 | no | yes |
| full_ff_125_108 | 0.60 V | 0.60000 | 0.00012 | 2.251 | 2.198 | no | yes |
| full_ff_125_108 | trip − 50 mV | 0.87735 | 0.00009 | 1.886 | 1.761 | no | yes |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00012 | 2.370 | 2.303 | no | yes |
| full_ff_125_120 | trip − 50 mV | 0.87735 | 0.00009 | 1.995 | 1.870 | no | yes |
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00012 | 2.471 | 2.395 | no | yes |
| full_ff_125_132 | trip − 50 mV | 0.87739 | 0.00009 | 2.090 | 1.965 | no | yes |
| full_sf_m40_108 | 0.60 V | 0.60000 | 0.00016 | 1.759 | 1.699 | no | yes |
| full_sf_m40_108 | trip − 50 mV | 0.85082 | 0.00008 | 1.486 | 1.361 | no | yes |
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00016 | 1.872 | 1.800 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.85078 | 0.00008 | 1.593 | 1.468 | no | yes |
| full_sf_m40_132 | 0.60 V | 0.60000 | 0.00016 | 1.976 | 1.894 | no | yes |
| full_sf_m40_132 | trip − 50 mV | 0.85081 | 0.00008 | 1.690 | 1.565 | no | yes |
| full_sf_27_108 | 0.60 V | 0.60000 | 0.00015 | 1.847 | 1.788 | no | yes |
| full_sf_27_108 | trip − 50 mV | 0.85150 | 0.00008 | 1.594 | 1.469 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00015 | 1.964 | 1.891 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.85148 | 0.00008 | 1.703 | 1.578 | no | yes |
| full_sf_27_132 | 0.60 V | 0.60000 | 0.00015 | 2.067 | 1.986 | no | yes |
| full_sf_27_132 | trip − 50 mV | 0.85150 | 0.00008 | 1.800 | 1.675 | no | yes |
| full_sf_125_108 | 0.60 V | 0.60000 | 0.00015 | 2.062 | 2.005 | no | yes |
| full_sf_125_108 | trip − 50 mV | 0.85807 | 0.00010 | 1.758 | 1.633 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 2.181 | 2.110 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.85807 | 0.00010 | 1.869 | 1.744 | no | yes |
| full_sf_125_132 | 0.60 V | 0.60000 | 0.00015 | 2.288 | 2.208 | no | yes |
| full_sf_125_132 | trip − 50 mV | 0.85807 | 0.00010 | 1.969 | 1.844 | no | yes |
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00012 | 1.942 | 1.883 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.85218 | 0.00007 | 1.594 | n/a | no | n/a |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.00012 | 2.054 | 1.981 | no | yes |
| full_fs_m40_120 | trip − 50 mV | 0.85216 | 0.00007 | 1.702 | 1.577 | no | yes |
| full_fs_m40_132 | 0.60 V | 0.60000 | 0.00012 | 2.155 | 2.074 | no | yes |
| full_fs_m40_132 | trip − 50 mV | 0.85216 | 0.00007 | 1.797 | 1.672 | no | yes |
| full_fs_27_108 | 0.60 V | 0.60000 | 0.00011 | 2.046 | 1.987 | no | yes |
| full_fs_27_108 | trip − 50 mV | 0.85523 | 0.00008 | 1.721 | 1.596 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 2.159 | 2.088 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.85523 | 0.00008 | 1.829 | 1.704 | no | yes |
| full_fs_27_132 | 0.60 V | 0.60000 | 0.00011 | 2.261 | 2.180 | no | yes |
| full_fs_27_132 | trip − 50 mV | 0.85523 | 0.00008 | 1.925 | 1.800 | no | yes |
| full_fs_125_108 | 0.60 V | 0.60000 | 0.00013 | 2.307 | 2.252 | no | yes |
| full_fs_125_108 | trip − 50 mV | 0.87144 | 0.00010 | 1.909 | 1.784 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.425 | 2.356 | no | yes |
| full_fs_125_120 | trip − 50 mV | 0.87152 | 0.00010 | 2.020 | 1.895 | no | yes |
| full_fs_125_132 | 0.60 V | 0.60000 | 0.00013 | 2.528 | 2.450 | no | yes |
| full_fs_125_132 | trip − 50 mV | 0.87143 | 0.00010 | 2.118 | 1.993 | no | yes |
| full_res_bcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 1.548 | 1.489 | no | yes |
| full_res_bcs_m40_108 | trip − 50 mV | 0.85100 | 0.00007 | 1.293 | 1.168 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 1.643 | 1.571 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.85093 | 0.00007 | 1.382 | n/a | no | n/a |
| full_res_bcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 1.728 | 1.646 | no | yes |
| full_res_bcs_m40_132 | trip − 50 mV | 0.85092 | 0.00007 | 1.461 | 1.336 | no | yes |
| full_res_bcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 1.624 | 1.564 | no | yes |
| full_res_bcs_27_108 | trip − 50 mV | 0.85234 | 0.00008 | 1.391 | 1.266 | no | yes |
| full_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 1.720 | 1.647 | no | yes |
| full_res_bcs_27_120 | trip − 50 mV | 0.85234 | 0.00008 | 1.481 | 1.356 | no | yes |
| full_res_bcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 1.804 | 1.723 | no | yes |
| full_res_bcs_27_132 | trip − 50 mV | 0.85234 | 0.00008 | 1.561 | 1.436 | no | yes |
| full_res_bcs_125_108 | 0.60 V | 0.60000 | 0.00013 | 1.817 | 1.760 | no | yes |
| full_res_bcs_125_108 | trip − 50 mV | 0.86264 | 0.00010 | 1.539 | 1.414 | no | yes |
| full_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 1.917 | 1.847 | no | yes |
| full_res_bcs_125_120 | trip − 50 mV | 0.86264 | 0.00010 | 1.632 | 1.507 | no | yes |
| full_res_bcs_125_132 | 0.60 V | 0.60000 | 0.00013 | 2.004 | 1.925 | no | yes |
| full_res_bcs_125_132 | trip − 50 mV | 0.86258 | 0.00010 | 1.712 | 1.587 | no | yes |
| full_res_wcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.173 | 2.114 | no | yes |
| full_res_wcs_m40_108 | trip − 50 mV | 0.85089 | 0.00007 | 1.814 | 1.689 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.308 | 2.235 | no | yes |
| full_res_wcs_m40_120 | trip − 50 mV | 0.85100 | 0.00007 | 1.942 | 1.817 | no | yes |
| full_res_wcs_m40_132 | 0.60 V | 0.60000 | 0.00013 | 2.428 | 2.347 | no | yes |
| full_res_wcs_m40_132 | trip − 50 mV | 0.85090 | 0.00007 | 2.057 | 1.932 | no | yes |
| full_res_wcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.296 | 2.237 | no | yes |
| full_res_wcs_27_108 | trip − 50 mV | 0.85220 | 0.00008 | 1.954 | 1.829 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.431 | 2.359 | no | yes |
| full_res_wcs_27_120 | trip − 50 mV | 0.85220 | 0.00008 | 2.085 | 1.960 | no | yes |
| full_res_wcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.554 | 2.473 | no | yes |
| full_res_wcs_27_132 | trip − 50 mV | 0.85220 | 0.00008 | 2.200 | 2.075 | no | yes |
| full_hbt_wcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 1.945 | 1.885 | no | yes |
| full_hbt_wcs_27_108 | trip − 50 mV | 0.85219 | 0.00008 | 1.660 | 1.535 | no | yes |
| full_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.059 | 1.987 | no | yes |
| full_hbt_wcs_27_120 | trip − 50 mV | 0.85220 | 0.00008 | 1.769 | 1.644 | no | yes |
| full_hbt_wcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.162 | 2.081 | no | yes |
| full_hbt_wcs_27_132 | trip − 50 mV | 0.85219 | 0.00008 | 1.866 | 1.741 | no | yes |
| full_hbt_wcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.184 | 2.127 | no | yes |
| full_hbt_wcs_125_108 | trip − 50 mV | 0.86313 | 0.00010 | 1.838 | 1.713 | no | yes |
| full_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.302 | 2.232 | no | yes |
| full_hbt_wcs_125_120 | trip − 50 mV | 0.86303 | 0.00010 | 1.949 | 1.824 | no | yes |
| full_hbt_wcs_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.407 | 2.328 | no | yes |
| full_hbt_wcs_125_132 | trip − 50 mV | 0.86312 | 0.00010 | 2.048 | 1.923 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00010 | 1.546 | 1.487 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.85108 | 0.00007 | 1.352 | n/a | no | n/a |
| full_bcs_m40_120 | 0.60 V | 0.60000 | 0.00010 | 1.642 | 1.569 | no | yes |
| full_bcs_m40_120 | trip − 50 mV | 0.85107 | 0.00007 | 1.441 | 1.316 | no | yes |
| nocap_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.394 | n/a | no | n/a |
| nocap_tt_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.386 | n/a | no | n/a |
| nocap_tt_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.395 | n/a | no | n/a |
| nocap_tt_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 0.60 V | 0.60000 | 0.00019 | 0.432 | n/a | no | n/a |
| nocap_ss_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 0.60 V | 0.60000 | 0.00017 | 0.405 | n/a | no | n/a |
| nocap_ss_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.397 | n/a | no | n/a |
| nocap_ss_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 0.60 V | 0.60000 | 0.00010 | 0.374 | n/a | no | n/a |
| nocap_ff_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 0.60 V | 0.60000 | 0.00010 | 0.380 | n/a | no | n/a |
| nocap_ff_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 0.60 V | 0.60000 | 0.00011 | 0.394 | n/a | no | n/a |
| nocap_ff_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 0.60 V | 0.60000 | 0.00016 | 0.368 | n/a | no | n/a |
| nocap_sf_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 0.60 V | 0.60000 | 0.00015 | 0.363 | n/a | no | n/a |
| nocap_sf_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 0.60 V | 0.60000 | 0.00015 | 0.374 | n/a | no | n/a |
| nocap_sf_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 0.60 V | 0.60000 | 0.00012 | 0.422 | n/a | no | n/a |
| nocap_fs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 0.410 | n/a | no | n/a |
| nocap_fs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 0.60 V | 0.60000 | 0.00012 | 0.417 | n/a | no | n/a |
| nocap_fs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.367 | n/a | no | n/a |
| nocap_res_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.359 | n/a | no | n/a |
| nocap_res_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.367 | n/a | no | n/a |
| nocap_res_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.421 | n/a | no | n/a |
| nocap_res_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.413 | n/a | no | n/a |
| nocap_res_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.423 | n/a | no | n/a |
| nocap_res_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.394 | n/a | no | n/a |
| nocap_hbt_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.386 | n/a | no | n/a |
| nocap_hbt_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.395 | n/a | no | n/a |
| nocap_hbt_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 0.394 | n/a | no | n/a |
| nocap_hbt_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 0.386 | n/a | no | n/a |
| nocap_hbt_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00013 | 0.395 | n/a | no | n/a |
| nocap_hbt_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 0.60 V | 0.60000 | 0.00010 | 0.347 | n/a | no | n/a |
| nocap_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 0.60 V | 0.60000 | 0.00010 | 0.353 | n/a | no | n/a |
| nocap_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 0.60 V | 0.60000 | 0.00011 | 0.365 | n/a | no | n/a |
| nocap_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 0.60 V | 0.60000 | 0.00019 | 0.462 | n/a | no | n/a |
| nocap_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 0.60 V | 0.60000 | 0.00017 | 0.432 | n/a | no | n/a |
| nocap_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 0.60 V | 0.60000 | 0.00016 | 0.424 | n/a | no | n/a |
| nocap_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_108 | 0.00086 | 0.00088 | 0.40053 | 3.392 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_120 | 0.00086 | 0.00088 | 0.40053 | 3.540 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_132 | 0.00086 | 0.00088 | 0.40053 | 3.682 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_108 | 0.00047 | 0.00047 | 0.00049 | 2.800 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_tt_27_120 | 0.00047 | 0.00047 | 0.00067 | 2.916 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_tt_27_132 | 0.00047 | 0.00047 | 0.29098 | 3.026 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_tt_125_108 | 0.00029 | 0.00029 | 0.00050 | 2.888 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.00029 | 0.00029 | 0.21750 | 3.004 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_tt_125_132 | 0.00029 | 0.00029 | 0.37753 | 3.108 | 1.31940 / 0.00000 / 1.31940 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_108 | 0.00332 | 0.11116 | 0.40022 | 29.936 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_120 | 0.00332 | 0.11116 | 0.40022 | 30.284 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_132 | 0.00332 | 0.11116 | 0.40022 | 30.568 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_108 | 0.00114 | 0.00117 | 0.40030 | 3.950 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.00114 | 0.00117 | 0.40030 | 4.156 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_132 | 0.00114 | 0.00117 | 0.40030 | 4.352 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_108 | 0.00048 | 0.00049 | 0.01502 | 2.957 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.00048 | 0.00049 | 0.37542 | 3.081 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_ss_125_132 | 0.00048 | 0.00049 | 0.39623 | 3.193 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_108 | 0.00036 | 0.00036 | 0.00036 | 2.647 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00036 | 0.00036 | 0.00036 | 2.754 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_132 | 0.00036 | 0.00036 | 0.00036 | 2.855 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_108 | 0.00025 | 0.00025 | 0.00026 | 2.617 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00025 | 0.00025 | 0.00027 | 2.726 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_ff_27_132 | 0.00025 | 0.00025 | 0.00028 | 2.826 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_ff_125_108 | 0.00019 | 0.00020 | 0.00050 | 2.904 | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00019 | 0.00020 | 0.25495 | 3.017 | 1.19795 / 0.00000 / 1.19795 | 4.36 / 3.25 / 9.90 |
| full_ff_125_132 | 0.00019 | 0.00020 | 0.36172 | 3.116 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_108 | 0.00155 | 0.00158 | 0.40079 | 3.412 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_120 | 0.00155 | 0.00158 | 0.40079 | 3.603 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_132 | 0.00155 | 0.00158 | 0.40079 | 3.786 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_108 | 0.00070 | 0.00070 | 0.00071 | 2.649 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.00070 | 0.00070 | 0.00073 | 2.778 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_132 | 0.00070 | 0.00070 | 0.00076 | 2.901 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_125_108 | 0.00036 | 0.00036 | 0.00043 | 2.685 | 1.07973 / 0.00000 / 1.07973 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.00036 | 0.00036 | 0.00049 | 2.804 | 1.19974 / 0.00000 / 1.19974 | 4.36 / 3.25 / 9.90 |
| full_sf_125_132 | 0.00036 | 0.00036 | 0.00062 | 2.911 | 1.31975 / 0.00000 / 1.31975 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_108 | 0.00054 | 0.00054 | 0.39998 | 28.783 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00054 | 0.00054 | 0.39998 | 29.112 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_132 | 0.00054 | 0.00054 | 0.39998 | 29.382 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_108 | 0.00033 | 0.00034 | 0.37135 | 3.086 | 1.07997 / 0.00000 / 1.07997 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00033 | 0.00034 | 0.39741 | 3.198 | 1.19997 / 0.00000 / 1.19997 | 4.36 / 3.25 / 9.90 |
| full_fs_27_132 | 0.00033 | 0.00034 | 0.39904 | 3.303 | 1.31997 / 0.00000 / 1.31997 | 4.36 / 3.25 / 9.90 |
| full_fs_125_108 | 0.00023 | 0.00024 | 0.35946 | 3.138 | 1.07871 / 0.00000 / 1.07871 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.00023 | 0.00024 | 0.37896 | 3.251 | 1.19878 / 0.00000 / 1.19878 | 4.36 / 3.25 / 9.90 |
| full_fs_125_132 | 0.00023 | 0.00024 | 0.38496 | 3.353 | 1.31884 / 0.00000 / 1.31884 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_108 | 0.00086 | 0.00088 | 0.08542 | 2.962 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00086 | 0.00088 | 0.37438 | 3.090 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_132 | 0.00086 | 0.00088 | 0.40030 | 3.212 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_108 | 0.00047 | 0.00047 | 0.00047 | 2.367 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_120 | 0.00047 | 0.00047 | 0.00047 | 2.463 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_132 | 0.00047 | 0.00047 | 0.00047 | 2.554 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_108 | 0.00029 | 0.00029 | 0.00031 | 2.405 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_120 | 0.00029 | 0.00029 | 0.00032 | 2.501 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_132 | 0.00029 | 0.00029 | 0.00032 | 2.586 | 1.31940 / 0.00000 / 1.31940 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_108 | 0.00086 | 0.00088 | 0.40049 | 3.861 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00086 | 0.00088 | 0.40049 | 4.030 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_132 | 0.00086 | 0.00088 | 0.40049 | 4.193 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_108 | 0.00047 | 0.00047 | 0.39975 | 3.273 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00047 | 0.00047 | 0.39985 | 3.412 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_132 | 0.00047 | 0.00047 | 0.39986 | 3.542 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_108 | 0.00047 | 0.00047 | 0.00049 | 2.800 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_120 | 0.00047 | 0.00047 | 0.00067 | 2.916 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_132 | 0.00047 | 0.00047 | 0.29098 | 3.026 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_108 | 0.00029 | 0.00029 | 0.00050 | 2.888 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_120 | 0.00029 | 0.00029 | 0.21750 | 3.004 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_132 | 0.00029 | 0.00029 | 0.37753 | 3.108 | 1.31940 / 0.00000 / 1.31940 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00036 | 0.00036 | 0.00036 | 2.231 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_120 | 0.00036 | 0.00036 | 0.00036 | 2.318 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_tt_m40_108 | return from 0.60 V | n/a | 0.468 to 0.613 | 0.474 to 0.618 | 1.080 to 1.080 | yes | no |
| full_tt_m40_108 | return from trip − 50 mV | n/a | 0.441 to 0.586 | 0.450 to 0.595 | 1.080 to 1.080 | yes | no |
| full_tt_m40_108 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_tt_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.117 to 1.345 | 0.122 to 1.350 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_tt_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 0.416 to 0.561 | 0.421 to 0.565 | 1.200 to 1.200 | yes | no |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 0.389 to 0.534 | 0.396 to 0.541 | 1.200 to 1.200 | yes | no |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_tt_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.035 to 1.263 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_tt_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -93.852 to 154.013 | -93.363 to 154.501 | 0.990 to 0.990 | yes | n/a |
| full_tt_m40_132 | return from 0.60 V | n/a | 0.382 to 0.527 | 0.386 to 0.531 | 1.320 to 1.320 | yes | no |
| full_tt_m40_132 | return from trip − 50 mV | n/a | 0.355 to 0.500 | 0.361 to 0.505 | 1.320 to 1.320 | yes | no |
| full_tt_m40_132 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_tt_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.035 to 1.263 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.506 to 0.629 | 0.515 to 0.637 | 1.053 to 1.065 | yes | no |
| full_tt_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -79.237 to 168.628 | -79.230 to 168.634 | 0.990 to 0.990 | yes | n/a |
| full_tt_27_108 | return from 0.60 V | n/a | 0.444 to 0.589 | 0.451 to 0.595 | 1.080 to 1.080 | yes | no |
| full_tt_27_108 | return from trip − 50 mV | n/a | 0.416 to 0.561 | 0.425 to 0.570 | 1.080 to 1.080 | yes | no |
| full_tt_27_108 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_tt_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.256 | 0.039 to 1.267 | 0.991 to 1.003 | yes | n/a |
| full_tt_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_tt_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -79.236 to 168.628 | -79.230 to 168.635 | 0.990 to 0.990 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.396 to 0.541 | 0.401 to 0.546 | 1.200 to 1.200 | yes | no |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.369 to 0.513 | 0.376 to 0.521 | 1.200 to 1.200 | yes | no |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_tt_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.029 to 1.257 | 0.040 to 1.268 | 0.991 to 1.003 | yes | n/a |
| full_tt_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_tt_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -79.237 to 168.627 | -79.230 to 168.634 | 0.990 to 0.990 | yes | n/a |
| full_tt_27_132 | return from 0.60 V | n/a | 0.366 to 0.510 | 0.370 to 0.515 | 1.320 to 1.320 | yes | no |
| full_tt_27_132 | return from trip − 50 mV | n/a | 0.339 to 0.484 | 0.345 to 0.489 | 1.320 to 1.320 | yes | no |
| full_tt_27_132 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_tt_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.256 | 0.039 to 1.267 | 0.991 to 1.003 | yes | n/a |
| full_tt_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_tt_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -66.005 to 181.860 | -65.956 to 181.909 | 0.990 to 0.990 | yes | n/a |
| full_tt_125_108 | return from 0.60 V | n/a | 0.418 to 0.562 | 0.425 to 0.570 | 1.080 to 1.080 | yes | no |
| full_tt_125_108 | return from trip − 50 mV | n/a | 0.388 to 0.533 | 0.398 to 0.543 | 1.080 to 1.080 | yes | no |
| full_tt_125_108 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_tt_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_tt_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_tt_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -66.005 to 181.860 | -65.956 to 181.909 | 0.990 to 0.990 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 0.373 to 0.518 | 0.379 to 0.524 | 1.200 to 1.200 | yes | no |
| full_tt_125_120 | return from trip − 50 mV | n/a | 0.345 to 0.490 | 0.353 to 0.498 | 1.200 to 1.200 | yes | no |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_tt_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_tt_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_tt_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -66.019 to 181.845 | -65.970 to 181.895 | 0.990 to 0.990 | yes | n/a |
| full_tt_125_132 | return from 0.60 V | n/a | 0.346 to 0.491 | 0.352 to 0.497 | 1.320 to 1.320 | yes | no |
| full_tt_125_132 | return from trip − 50 mV | n/a | 0.319 to 0.464 | 0.326 to 0.471 | 1.320 to 1.320 | yes | no |
| full_tt_125_132 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_tt_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_tt_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_ss_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -89.698 to 158.167 | -89.692 to 158.173 | 0.990 to 0.990 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 0.501 to 0.645 | 0.506 to 0.651 | 1.080 to 1.080 | yes | no |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 0.474 to 0.619 | 0.483 to 0.628 | 1.080 to 1.080 | yes | no |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | 0.9900223 to 0.9900330 | 2.895 to 3.805 | 2.901 to 3.811 | 0.990 to 0.990 | yes | yes |
| full_ss_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.070 to 1.298 | 0.083 to 1.311 | 0.992 to 1.004 | yes | n/a |
| full_ss_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.532 to 0.655 | 0.541 to 0.664 | 1.056 to 1.068 | yes | no |
| full_ss_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.685 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 0.446 to 0.591 | 0.451 to 0.595 | 1.200 to 1.200 | yes | no |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 0.419 to 0.563 | 0.426 to 0.571 | 1.200 to 1.200 | yes | no |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9900223 to 0.9900330 | 2.895 to 3.805 | 2.901 to 3.811 | 0.990 to 0.990 | yes | yes |
| full_ss_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.070 to 1.298 | 0.083 to 1.311 | 0.992 to 1.004 | yes | n/a |
| full_ss_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.532 to 0.655 | 0.541 to 0.664 | 1.056 to 1.068 | yes | no |
| full_ss_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -96.537 to 151.327 | -95.698 to 152.167 | 0.990 to 0.990 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 0.410 to 0.554 | 0.414 to 0.559 | 1.320 to 1.320 | yes | no |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 0.383 to 0.528 | 0.389 to 0.534 | 1.320 to 1.320 | yes | no |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | 0.9900223 to 0.9900330 | 2.895 to 3.805 | 2.902 to 3.812 | 0.990 to 0.990 | yes | yes |
| full_ss_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.070 to 1.298 | 0.083 to 1.311 | 0.992 to 1.004 | yes | n/a |
| full_ss_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.532 to 0.655 | 0.541 to 0.664 | 1.056 to 1.068 | yes | no |
| full_ss_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -84.436 to 163.428 | -84.429 to 163.436 | 0.990 to 0.990 | yes | n/a |
| full_ss_27_108 | return from 0.60 V | n/a | 0.475 to 0.619 | 0.482 to 0.626 | 1.080 to 1.080 | yes | no |
| full_ss_27_108 | return from trip − 50 mV | n/a | 0.447 to 0.592 | 0.457 to 0.602 | 1.080 to 1.080 | yes | no |
| full_ss_27_108 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.325 to 3.235 | 2.332 to 3.242 | 0.990 to 0.990 | yes | yes |
| full_ss_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.132 to 1.096 | -0.125 to 1.103 | 0.990 to 1.002 | yes | n/a |
| full_ss_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.487 to 0.610 | 0.496 to 0.619 | 1.051 to 1.063 | yes | no |
| full_ss_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.685 to 154.180 | 0.990 to 0.990 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 0.424 to 0.569 | 0.430 to 0.575 | 1.200 to 1.200 | yes | no |
| full_ss_27_120 | return from trip − 50 mV | n/a | 0.396 to 0.541 | 0.405 to 0.549 | 1.200 to 1.200 | yes | no |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.325 to 3.235 | 2.332 to 3.242 | 0.990 to 0.990 | yes | yes |
| full_ss_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.132 to 1.096 | -0.125 to 1.103 | 0.990 to 1.002 | yes | n/a |
| full_ss_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.547 to 0.670 | 0.554 to 0.676 | 1.057 to 1.069 | yes | no |
| full_ss_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -93.772 to 154.092 | -93.073 to 154.791 | 0.990 to 0.990 | yes | n/a |
| full_ss_27_132 | return from 0.60 V | n/a | 0.392 to 0.537 | 0.397 to 0.542 | 1.320 to 1.320 | yes | no |
| full_ss_27_132 | return from trip − 50 mV | n/a | 0.365 to 0.510 | 0.371 to 0.516 | 1.320 to 1.320 | yes | no |
| full_ss_27_132 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.325 to 3.235 | 2.332 to 3.242 | 0.990 to 0.990 | yes | yes |
| full_ss_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.132 to 1.096 | -0.125 to 1.103 | 0.990 to 1.002 | yes | n/a |
| full_ss_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.547 to 0.670 | 0.554 to 0.676 | 1.057 to 1.069 | yes | no |
| full_ss_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -69.237 to 178.628 | -69.204 to 178.660 | 0.990 to 0.990 | yes | n/a |
| full_ss_125_108 | return from 0.60 V | n/a | 0.444 to 0.589 | 0.452 to 0.597 | 1.080 to 1.080 | yes | no |
| full_ss_125_108 | return from trip − 50 mV | n/a | 0.415 to 0.559 | 0.426 to 0.570 | 1.080 to 1.080 | yes | no |
| full_ss_125_108 | 12 V/s recovery from 0.4 V | 0.9902679 to 0.9902786 | 2.491 to 3.401 | 2.499 to 3.409 | 0.990 to 0.990 | yes | yes |
| full_ss_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.079 to 1.149 | -0.071 to 1.157 | 0.990 to 1.002 | yes | n/a |
| full_ss_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.521 to 0.644 | 0.528 to 0.651 | 1.054 to 1.066 | yes | no |
| full_ss_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -69.237 to 178.628 | -69.204 to 178.660 | 0.990 to 0.990 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 0.398 to 0.543 | 0.405 to 0.550 | 1.200 to 1.200 | yes | no |
| full_ss_125_120 | return from trip − 50 mV | n/a | 0.370 to 0.515 | 0.379 to 0.524 | 1.200 to 1.200 | yes | no |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9902679 to 0.9902786 | 2.491 to 3.401 | 2.499 to 3.409 | 0.990 to 0.990 | yes | yes |
| full_ss_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.079 to 1.149 | -0.071 to 1.157 | 0.990 to 1.002 | yes | n/a |
| full_ss_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.521 to 0.644 | 0.528 to 0.651 | 1.054 to 1.066 | yes | no |
| full_ss_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -69.213 to 178.652 | -69.182 to 178.683 | 0.990 to 0.990 | yes | n/a |
| full_ss_125_132 | return from 0.60 V | n/a | 0.371 to 0.516 | 0.377 to 0.522 | 1.320 to 1.320 | yes | no |
| full_ss_125_132 | return from trip − 50 mV | n/a | 0.343 to 0.488 | 0.351 to 0.496 | 1.320 to 1.320 | yes | no |
| full_ss_125_132 | 12 V/s recovery from 0.4 V | 0.9902679 to 0.9902786 | 2.491 to 3.401 | 2.499 to 3.409 | 0.990 to 0.990 | yes | yes |
| full_ss_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.079 to 1.149 | -0.071 to 1.157 | 0.990 to 1.002 | yes | n/a |
| full_ss_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.521 to 0.644 | 0.528 to 0.651 | 1.054 to 1.066 | yes | no |
| full_ff_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -83.491 to 164.373 | -83.474 to 164.391 | 0.990 to 0.990 | yes | n/a |
| full_ff_m40_108 | return from 0.60 V | n/a | 0.439 to 0.584 | 0.444 to 0.589 | 1.080 to 1.080 | yes | no |
| full_ff_m40_108 | return from trip − 50 mV | n/a | 0.412 to 0.557 | 0.420 to 0.565 | 1.080 to 1.080 | yes | no |
| full_ff_m40_108 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.364 to 3.274 | 2.369 to 3.279 | 0.990 to 0.990 | yes | yes |
| full_ff_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.036 to 1.264 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_ff_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.469 to 0.592 | 0.478 to 0.600 | 1.048 to 1.060 | yes | no |
| full_ff_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -83.460 to 164.404 | -83.446 to 164.419 | 0.990 to 0.990 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 0.389 to 0.534 | 0.393 to 0.538 | 1.200 to 1.200 | yes | no |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 0.362 to 0.507 | 0.368 to 0.513 | 1.200 to 1.200 | yes | no |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.364 to 3.274 | 2.369 to 3.279 | 0.990 to 0.990 | yes | yes |
| full_ff_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.036 to 1.264 | 0.046 to 1.273 | 0.992 to 1.004 | yes | n/a |
| full_ff_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.469 to 0.592 | 0.478 to 0.600 | 1.048 to 1.060 | yes | no |
| full_ff_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -83.452 to 164.413 | -83.438 to 164.427 | 0.990 to 0.990 | yes | n/a |
| full_ff_m40_132 | return from 0.60 V | n/a | 0.356 to 0.501 | 0.360 to 0.504 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | return from trip − 50 mV | n/a | 0.330 to 0.475 | 0.334 to 0.479 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 2.364 to 3.274 | 2.369 to 3.279 | 0.990 to 0.990 | yes | yes |
| full_ff_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.036 to 1.264 | 0.046 to 1.274 | 0.992 to 1.004 | yes | n/a |
| full_ff_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.469 to 0.592 | 0.478 to 0.600 | 1.048 to 1.060 | yes | no |
| full_ff_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -76.773 to 171.092 | -76.741 to 171.123 | 0.990 to 0.990 | yes | n/a |
| full_ff_27_108 | return from 0.60 V | n/a | 0.418 to 0.563 | 0.423 to 0.568 | 1.080 to 1.080 | yes | no |
| full_ff_27_108 | return from trip − 50 mV | n/a | 0.391 to 0.536 | 0.399 to 0.544 | 1.080 to 1.080 | yes | no |
| full_ff_27_108 | 12 V/s recovery from 0.4 V | 0.9901932 to 0.9902039 | 1.163 to 2.073 | 1.168 to 2.078 | 0.990 to 0.990 | yes | yes |
| full_ff_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.018 to 1.246 | 0.029 to 1.257 | 0.991 to 1.003 | yes | n/a |
| full_ff_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.431 to 0.554 | 0.440 to 0.563 | 1.044 to 1.056 | yes | no |
| full_ff_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -76.773 to 171.092 | -76.741 to 171.123 | 0.990 to 0.990 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 0.370 to 0.515 | 0.375 to 0.520 | 1.200 to 1.200 | yes | no |
| full_ff_27_120 | return from trip − 50 mV | n/a | 0.344 to 0.489 | 0.351 to 0.496 | 1.200 to 1.200 | yes | no |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9901932 to 0.9902039 | 1.163 to 2.073 | 1.168 to 2.078 | 0.990 to 0.990 | yes | yes |
| full_ff_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.018 to 1.246 | 0.029 to 1.257 | 0.991 to 1.003 | yes | n/a |
| full_ff_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.431 to 0.554 | 0.440 to 0.563 | 1.044 to 1.056 | yes | no |
| full_ff_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -76.723 to 171.142 | -76.699 to 171.166 | 0.990 to 0.990 | yes | n/a |
| full_ff_27_132 | return from 0.60 V | n/a | 0.342 to 0.486 | 0.346 to 0.491 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | return from trip − 50 mV | n/a | 0.315 to 0.460 | 0.320 to 0.465 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | 12 V/s recovery from 0.4 V | 0.9901932 to 0.9902039 | 1.163 to 2.073 | 1.168 to 2.078 | 0.990 to 0.990 | yes | yes |
| full_ff_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.018 to 1.246 | 0.029 to 1.257 | 0.991 to 1.003 | yes | n/a |
| full_ff_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.483 to 0.606 | 0.488 to 0.611 | 1.050 to 1.062 | yes | no |
| full_ff_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -65.370 to 182.495 | -65.285 to 182.579 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_108 | return from 0.60 V | n/a | 0.395 to 0.540 | 0.402 to 0.547 | 1.080 to 1.080 | yes | no |
| full_ff_125_108 | return from trip − 50 mV | n/a | 0.365 to 0.510 | 0.375 to 0.519 | 1.080 to 1.080 | yes | no |
| full_ff_125_108 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.073 to 1.301 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_ff_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.474 to 0.597 | 1.048 to 1.060 | yes | no |
| full_ff_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -65.370 to 182.494 | -65.286 to 182.579 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_120 | return from 0.60 V | n/a | 0.351 to 0.495 | 0.357 to 0.501 | 1.200 to 1.200 | yes | no |
| full_ff_125_120 | return from trip − 50 mV | n/a | 0.322 to 0.467 | 0.330 to 0.475 | 1.200 to 1.200 | yes | no |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.073 to 1.301 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_ff_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.474 to 0.597 | 1.048 to 1.060 | yes | no |
| full_ff_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -65.379 to 182.485 | -65.313 to 182.552 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_132 | return from 0.60 V | n/a | 0.325 to 0.470 | 0.331 to 0.475 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | return from trip − 50 mV | n/a | 0.297 to 0.442 | 0.304 to 0.449 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 0.893 to 1.802 | 0.899 to 1.809 | 0.990 to 0.990 | yes | n/a |
| full_ff_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.073 to 1.301 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_ff_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.474 to 0.597 | 1.048 to 1.060 | yes | no |
| full_sf_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_sf_m40_108 | return from 0.60 V | n/a | 0.506 to 0.650 | 0.511 to 0.656 | 1.080 to 1.080 | yes | no |
| full_sf_m40_108 | return from trip − 50 mV | n/a | 0.479 to 0.624 | 0.487 to 0.632 | 1.080 to 1.080 | yes | no |
| full_sf_m40_108 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.232 to 3.142 | 2.237 to 3.147 | 0.990 to 0.990 | yes | yes |
| full_sf_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.092 to 1.319 | 0.101 to 1.329 | 0.992 to 1.004 | yes | n/a |
| full_sf_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.548 to 0.671 | 0.555 to 0.678 | 1.058 to 1.070 | yes | no |
| full_sf_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 0.449 to 0.594 | 0.453 to 0.598 | 1.200 to 1.200 | yes | no |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 0.422 to 0.567 | 0.429 to 0.574 | 1.200 to 1.200 | yes | no |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.232 to 3.141 | 2.237 to 3.147 | 0.990 to 0.990 | yes | yes |
| full_sf_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.092 to 1.319 | 0.101 to 1.329 | 0.992 to 1.004 | yes | n/a |
| full_sf_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.548 to 0.671 | 0.555 to 0.678 | 1.058 to 1.070 | yes | no |
| full_sf_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -95.678 to 152.186 | -95.013 to 152.852 | 0.990 to 0.990 | yes | n/a |
| full_sf_m40_132 | return from 0.60 V | n/a | 0.411 to 0.556 | 0.415 to 0.560 | 1.320 to 1.320 | yes | no |
| full_sf_m40_132 | return from trip − 50 mV | n/a | 0.384 to 0.529 | 0.390 to 0.535 | 1.320 to 1.320 | yes | no |
| full_sf_m40_132 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.232 to 3.142 | 2.237 to 3.147 | 0.990 to 0.990 | yes | yes |
| full_sf_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.078 to 1.306 | 0.090 to 1.317 | 0.992 to 1.004 | yes | n/a |
| full_sf_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.548 to 0.671 | 0.555 to 0.678 | 1.058 to 1.070 | yes | no |
| full_sf_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -80.988 to 166.876 | -80.982 to 166.882 | 0.990 to 0.990 | yes | n/a |
| full_sf_27_108 | return from 0.60 V | n/a | 0.483 to 0.627 | 0.489 to 0.633 | 1.080 to 1.080 | yes | no |
| full_sf_27_108 | return from trip − 50 mV | n/a | 0.455 to 0.599 | 0.463 to 0.608 | 1.080 to 1.080 | yes | no |
| full_sf_27_108 | 12 V/s recovery from 0.4 V | 0.9901184 to 0.9901291 | 2.885 to 3.795 | 2.891 to 3.801 | 0.990 to 0.990 | yes | yes |
| full_sf_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.197 to 1.031 | -0.188 to 1.040 | 0.989 to 1.001 | yes | n/a |
| full_sf_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.512 to 0.635 | 0.521 to 0.644 | 1.054 to 1.066 | yes | no |
| full_sf_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -81.076 to 166.789 | -81.062 to 166.803 | 0.990 to 0.990 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 0.429 to 0.574 | 0.434 to 0.579 | 1.200 to 1.200 | yes | no |
| full_sf_27_120 | return from trip − 50 mV | n/a | 0.402 to 0.547 | 0.410 to 0.555 | 1.200 to 1.200 | yes | no |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9901184 to 0.9901291 | 2.885 to 3.795 | 2.891 to 3.801 | 0.990 to 0.990 | yes | yes |
| full_sf_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.197 to 1.031 | -0.188 to 1.040 | 0.989 to 1.001 | yes | n/a |
| full_sf_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.512 to 0.635 | 0.521 to 0.644 | 1.054 to 1.066 | yes | no |
| full_sf_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -80.988 to 166.877 | -80.982 to 166.883 | 0.990 to 0.990 | yes | n/a |
| full_sf_27_132 | return from 0.60 V | n/a | 0.395 to 0.540 | 0.400 to 0.545 | 1.320 to 1.320 | yes | no |
| full_sf_27_132 | return from trip − 50 mV | n/a | 0.369 to 0.514 | 0.375 to 0.519 | 1.320 to 1.320 | yes | no |
| full_sf_27_132 | 12 V/s recovery from 0.4 V | 0.9901184 to 0.9901291 | 2.885 to 3.795 | 2.891 to 3.801 | 0.990 to 0.990 | yes | yes |
| full_sf_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.197 to 1.031 | -0.188 to 1.040 | 0.989 to 1.001 | yes | n/a |
| full_sf_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.512 to 0.635 | 0.521 to 0.644 | 1.054 to 1.066 | yes | no |
| full_sf_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -68.586 to 179.278 | -68.545 to 179.319 | 0.990 to 0.990 | yes | n/a |
| full_sf_125_108 | return from 0.60 V | n/a | 0.457 to 0.602 | 0.464 to 0.609 | 1.080 to 1.080 | yes | no |
| full_sf_125_108 | return from trip − 50 mV | n/a | 0.429 to 0.574 | 0.439 to 0.584 | 1.080 to 1.080 | yes | no |
| full_sf_125_108 | 12 V/s recovery from 0.4 V | 0.9902893 to 0.9903000 | 1.398 to 2.308 | 1.405 to 2.315 | 0.990 to 0.990 | yes | yes |
| full_sf_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.007 to 1.221 | -0.001 to 1.227 | 0.991 to 1.003 | yes | n/a |
| full_sf_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.537 to 0.660 | 0.543 to 0.666 | 1.056 to 1.068 | yes | no |
| full_sf_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -68.586 to 179.279 | -68.545 to 179.319 | 0.990 to 0.990 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 0.407 to 0.552 | 0.413 to 0.558 | 1.200 to 1.200 | yes | no |
| full_sf_125_120 | return from trip − 50 mV | n/a | 0.382 to 0.526 | 0.389 to 0.534 | 1.200 to 1.200 | yes | no |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9902893 to 0.9903000 | 1.398 to 2.308 | 1.405 to 2.315 | 0.990 to 0.990 | yes | yes |
| full_sf_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.007 to 1.221 | -0.001 to 1.227 | 0.991 to 1.003 | yes | n/a |
| full_sf_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.537 to 0.660 | 0.543 to 0.666 | 1.056 to 1.068 | yes | no |
| full_sf_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -68.808 to 179.057 | -68.758 to 179.106 | 0.990 to 0.990 | yes | n/a |
| full_sf_125_132 | return from 0.60 V | n/a | 0.377 to 0.522 | 0.383 to 0.528 | 1.320 to 1.320 | yes | no |
| full_sf_125_132 | return from trip − 50 mV | n/a | 0.352 to 0.497 | 0.359 to 0.503 | 1.320 to 1.320 | yes | no |
| full_sf_125_132 | 12 V/s recovery from 0.4 V | 0.9902893 to 0.9903000 | 1.398 to 2.308 | 1.405 to 2.315 | 0.990 to 0.990 | yes | yes |
| full_sf_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.007 to 1.221 | -0.001 to 1.227 | 0.991 to 1.003 | yes | n/a |
| full_sf_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.537 to 0.660 | 0.543 to 0.666 | 1.056 to 1.068 | yes | no |
| full_fs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.433 to 0.578 | 0.439 to 0.584 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.407 to 0.551 | 0.415 to 0.560 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.015 to 1.243 | 0.024 to 1.252 | 0.991 to 1.003 | yes | n/a |
| full_fs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.463 to 0.586 | 0.471 to 0.594 | 1.048 to 1.060 | yes | no |
| full_fs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -86.003 to 161.862 | -85.997 to 161.868 | 0.990 to 0.990 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 0.386 to 0.531 | 0.390 to 0.535 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 0.358 to 0.503 | 0.365 to 0.510 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | yes | yes |
| full_fs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.015 to 1.243 | 0.025 to 1.252 | 0.991 to 1.003 | yes | n/a |
| full_fs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.463 to 0.586 | 0.471 to 0.594 | 1.048 to 1.060 | yes | no |
| full_fs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -95.800 to 152.065 | -94.961 to 152.904 | 0.990 to 0.990 | yes | n/a |
| full_fs_m40_132 | return from 0.60 V | n/a | 0.355 to 0.499 | 0.359 to 0.503 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | return from trip − 50 mV | n/a | 0.328 to 0.473 | 0.333 to 0.478 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | yes | yes |
| full_fs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.015 to 1.243 | 0.024 to 1.252 | 0.991 to 1.003 | yes | n/a |
| full_fs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.463 to 0.586 | 0.471 to 0.594 | 1.048 to 1.060 | yes | no |
| full_fs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -76.753 to 171.111 | -76.746 to 171.119 | 0.990 to 0.990 | yes | n/a |
| full_fs_27_108 | return from 0.60 V | n/a | 0.409 to 0.554 | 0.416 to 0.561 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | return from trip − 50 mV | n/a | 0.381 to 0.526 | 0.390 to 0.535 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.769 to 2.679 | 1.776 to 2.686 | 0.990 to 0.990 | yes | yes |
| full_fs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.030 to 1.258 | 0.041 to 1.269 | 0.992 to 1.004 | yes | n/a |
| full_fs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.445 to 0.567 | 0.454 to 0.577 | 1.046 to 1.058 | yes | no |
| full_fs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -76.755 to 171.110 | -76.747 to 171.117 | 0.990 to 0.990 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 0.365 to 0.510 | 0.371 to 0.516 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | return from trip − 50 mV | n/a | 0.337 to 0.482 | 0.345 to 0.489 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.769 to 2.679 | 1.776 to 2.686 | 0.990 to 0.990 | yes | yes |
| full_fs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.030 to 1.258 | 0.041 to 1.269 | 0.992 to 1.004 | yes | n/a |
| full_fs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.445 to 0.567 | 0.454 to 0.577 | 1.046 to 1.058 | yes | no |
| full_fs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -76.753 to 171.111 | -76.746 to 171.119 | 0.990 to 0.990 | yes | n/a |
| full_fs_27_132 | return from 0.60 V | n/a | 0.338 to 0.483 | 0.343 to 0.488 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | return from trip − 50 mV | n/a | 0.310 to 0.455 | 0.316 to 0.461 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.769 to 2.679 | 1.776 to 2.686 | 0.990 to 0.990 | yes | yes |
| full_fs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.030 to 1.258 | 0.041 to 1.269 | 0.992 to 1.004 | yes | n/a |
| full_fs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.445 to 0.567 | 0.454 to 0.577 | 1.046 to 1.058 | yes | no |
| full_fs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -59.795 to 188.070 | -59.745 to 188.120 | 0.990 to 0.991 | yes | n/a |
| full_fs_125_108 | return from 0.60 V | n/a | 0.381 to 0.526 | 0.389 to 0.534 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | return from trip − 50 mV | n/a | 0.350 to 0.495 | 0.361 to 0.506 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | 12 V/s recovery from 0.4 V | 0.9904068 to 0.9904175 | 0.635 to 1.545 | 0.643 to 1.553 | 0.990 to 0.990 | yes | n/a |
| full_fs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.071 to 1.299 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_fs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.450 to 0.572 | 0.457 to 0.580 | 1.046 to 1.058 | yes | no |
| full_fs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -59.795 to 188.070 | -59.745 to 188.120 | 0.990 to 0.991 | yes | n/a |
| full_fs_125_120 | return from 0.60 V | n/a | 0.341 to 0.486 | 0.348 to 0.493 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | return from trip − 50 mV | n/a | 0.311 to 0.455 | 0.320 to 0.465 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9904068 to 0.9904175 | 0.635 to 1.545 | 0.643 to 1.553 | 0.990 to 0.990 | yes | n/a |
| full_fs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.071 to 1.299 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_fs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.450 to 0.572 | 0.457 to 0.580 | 1.046 to 1.058 | yes | no |
| full_fs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -59.715 to 188.149 | -59.669 to 188.196 | 0.990 to 0.991 | yes | n/a |
| full_fs_125_132 | return from 0.60 V | n/a | 0.319 to 0.463 | 0.325 to 0.469 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | return from trip − 50 mV | n/a | 0.288 to 0.433 | 0.296 to 0.441 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | 12 V/s recovery from 0.4 V | 0.9904068 to 0.9904175 | 0.635 to 1.545 | 0.643 to 1.553 | 0.990 to 0.990 | yes | n/a |
| full_fs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.071 to 1.299 | 0.079 to 1.307 | 0.992 to 1.004 | yes | n/a |
| full_fs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.450 to 0.572 | 0.457 to 0.580 | 1.046 to 1.058 | yes | no |
| full_res_bcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_m40_108 | return from 0.60 V | n/a | 0.405 to 0.549 | 0.410 to 0.555 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | return from trip − 50 mV | n/a | 0.381 to 0.526 | 0.389 to 0.534 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.011 to 1.217 | -0.004 to 1.224 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.419 to 0.542 | 0.428 to 0.551 | 1.042 to 1.054 | yes | no |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -87.431 to 160.433 | -87.426 to 160.439 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.358 to 0.503 | 0.362 to 0.507 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.333 to 0.478 | 0.340 to 0.485 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.017 to 1.211 | -0.009 to 1.219 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.419 to 0.542 | 0.428 to 0.551 | 1.042 to 1.054 | yes | no |
| full_res_bcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -86.988 to 160.876 | -86.983 to 160.882 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_m40_132 | return from 0.60 V | n/a | 0.328 to 0.472 | 0.331 to 0.476 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | return from trip − 50 mV | n/a | 0.304 to 0.449 | 0.309 to 0.454 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.240 to 3.150 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.037 to 1.191 | -0.026 to 1.202 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.419 to 0.542 | 0.428 to 0.551 | 1.042 to 1.054 | yes | no |
| full_res_bcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -82.482 to 165.382 | -82.440 to 165.425 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_27_108 | return from 0.60 V | n/a | 0.387 to 0.532 | 0.393 to 0.538 | 1.080 to 1.080 | yes | no |
| full_res_bcs_27_108 | return from trip − 50 mV | n/a | 0.363 to 0.508 | 0.372 to 0.517 | 1.080 to 1.080 | yes | no |
| full_res_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901291 to 0.9901398 | 2.478 to 3.388 | 2.485 to 3.395 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.011 to 1.217 | -0.001 to 1.227 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.395 to 0.518 | 0.404 to 0.527 | 1.040 to 1.052 | yes | no |
| full_res_bcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -82.482 to 165.382 | -82.440 to 165.425 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_27_120 | return from 0.60 V | n/a | 0.344 to 0.489 | 0.349 to 0.494 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | return from trip − 50 mV | n/a | 0.319 to 0.464 | 0.326 to 0.471 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901291 to 0.9901398 | 2.478 to 3.388 | 2.485 to 3.395 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.011 to 1.217 | -0.001 to 1.227 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.395 to 0.518 | 0.404 to 0.527 | 1.040 to 1.052 | yes | no |
| full_res_bcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -80.499 to 167.365 | -80.492 to 167.372 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_27_132 | return from 0.60 V | n/a | 0.316 to 0.461 | 0.321 to 0.466 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | return from trip − 50 mV | n/a | 0.292 to 0.437 | 0.298 to 0.443 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901291 to 0.9901398 | 2.478 to 3.388 | 2.485 to 3.395 | 0.990 to 0.990 | yes | yes |
| full_res_bcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.245 to 0.983 | -0.239 to 0.989 | 0.988 to 1.000 | yes | no |
| full_res_bcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.395 to 0.518 | 0.404 to 0.527 | 1.040 to 1.052 | yes | no |
| full_res_bcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -67.634 to 180.231 | -67.588 to 180.277 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_108 | return from 0.60 V | n/a | 0.369 to 0.514 | 0.377 to 0.522 | 1.080 to 1.080 | yes | no |
| full_res_bcs_125_108 | return from trip − 50 mV | n/a | 0.344 to 0.489 | 0.353 to 0.498 | 1.080 to 1.080 | yes | no |
| full_res_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903107 to 0.9903214 | 0.758 to 1.668 | 0.766 to 1.676 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.255 | 0.035 to 1.263 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.418 to 0.541 | 0.425 to 0.548 | 1.042 to 1.054 | yes | no |
| full_res_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -67.634 to 180.231 | -67.588 to 180.277 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_120 | return from 0.60 V | n/a | 0.329 to 0.474 | 0.336 to 0.481 | 1.200 to 1.200 | yes | no |
| full_res_bcs_125_120 | return from trip − 50 mV | n/a | 0.304 to 0.449 | 0.312 to 0.457 | 1.200 to 1.200 | yes | no |
| full_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903107 to 0.9903214 | 0.758 to 1.668 | 0.766 to 1.676 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.255 | 0.035 to 1.263 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.387 to 0.510 | 0.397 to 0.519 | 1.039 to 1.051 | yes | no |
| full_res_bcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -67.546 to 180.319 | -67.502 to 180.362 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_132 | return from 0.60 V | n/a | 0.306 to 0.451 | 0.312 to 0.457 | 1.320 to 1.320 | yes | no |
| full_res_bcs_125_132 | return from trip − 50 mV | n/a | 0.281 to 0.426 | 0.287 to 0.432 | 1.320 to 1.320 | yes | no |
| full_res_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903107 to 0.9903214 | 0.758 to 1.668 | 0.766 to 1.676 | 0.990 to 0.990 | yes | n/a |
| full_res_bcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.255 | 0.035 to 1.263 | 0.991 to 1.003 | yes | n/a |
| full_res_bcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.387 to 0.510 | 0.397 to 0.519 | 1.039 to 1.051 | yes | no |
| full_res_wcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -94.458 to 153.407 | -93.520 to 154.345 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_m40_108 | return from 0.60 V | n/a | 0.521 to 0.666 | 0.527 to 0.671 | 1.080 to 1.080 | yes | no |
| full_res_wcs_m40_108 | return from trip − 50 mV | n/a | 0.488 to 0.633 | 0.497 to 0.642 | 1.080 to 1.080 | yes | no |
| full_res_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 3.047 to 3.957 | 3.053 to 3.963 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.135 to 1.363 | 0.146 to 1.374 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.597 to 0.720 | 0.605 to 0.728 | 1.064 to 1.076 | yes | no |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -94.525 to 153.340 | -93.686 to 154.179 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 0.462 to 0.606 | 0.466 to 0.611 | 1.200 to 1.200 | yes | no |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 0.430 to 0.575 | 0.437 to 0.582 | 1.200 to 1.200 | yes | no |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.157 to 3.067 | 2.162 to 3.072 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.128 to 1.356 | 0.140 to 1.368 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.597 to 0.720 | 0.605 to 0.728 | 1.064 to 1.076 | yes | no |
| full_res_wcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -93.948 to 153.916 | -93.109 to 154.755 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_m40_132 | return from 0.60 V | n/a | 0.423 to 0.568 | 0.427 to 0.572 | 1.320 to 1.320 | yes | no |
| full_res_wcs_m40_132 | return from trip − 50 mV | n/a | 0.392 to 0.537 | 0.397 to 0.542 | 1.320 to 1.320 | yes | no |
| full_res_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.157 to 3.067 | 2.163 to 3.073 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.135 to 1.363 | 0.146 to 1.374 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.597 to 0.720 | 0.605 to 0.728 | 1.064 to 1.076 | yes | no |
| full_res_wcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -78.097 to 169.768 | -78.090 to 169.774 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_27_108 | return from 0.60 V | n/a | 0.489 to 0.634 | 0.495 to 0.640 | 1.080 to 1.080 | yes | no |
| full_res_wcs_27_108 | return from trip − 50 mV | n/a | 0.455 to 0.600 | 0.464 to 0.609 | 1.080 to 1.080 | yes | no |
| full_res_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901611 to 0.9901718 | 2.208 to 3.118 | 2.214 to 3.124 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.131 to 1.359 | 0.139 to 1.367 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.556 to 0.679 | 0.565 to 0.688 | 1.059 to 1.071 | yes | no |
| full_res_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -78.097 to 169.768 | -78.090 to 169.775 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 0.434 to 0.579 | 0.439 to 0.584 | 1.200 to 1.200 | yes | no |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 0.402 to 0.547 | 0.410 to 0.554 | 1.200 to 1.200 | yes | no |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901611 to 0.9901718 | 2.208 to 3.118 | 2.214 to 3.124 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.131 to 1.359 | 0.139 to 1.367 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.556 to 0.679 | 0.565 to 0.688 | 1.059 to 1.071 | yes | no |
| full_res_wcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -78.098 to 169.767 | -78.091 to 169.774 | 0.990 to 0.990 | yes | n/a |
| full_res_wcs_27_132 | return from 0.60 V | n/a | 0.399 to 0.544 | 0.404 to 0.549 | 1.320 to 1.320 | yes | no |
| full_res_wcs_27_132 | return from trip − 50 mV | n/a | 0.368 to 0.513 | 0.374 to 0.519 | 1.320 to 1.320 | yes | no |
| full_res_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901611 to 0.9901718 | 2.208 to 3.118 | 2.214 to 3.124 | 0.990 to 0.990 | yes | yes |
| full_res_wcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.131 to 1.359 | 0.139 to 1.367 | 0.993 to 1.005 | yes | n/a |
| full_res_wcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.556 to 0.679 | 0.565 to 0.688 | 1.059 to 1.071 | yes | no |
| full_hbt_wcs_27_108 | 12 V/s startup | 0.98828 to 0.99102 | -79.237 to 168.628 | -79.230 to 168.634 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_27_108 | return from 0.60 V | n/a | 0.444 to 0.589 | 0.451 to 0.595 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_27_108 | return from trip − 50 mV | n/a | 0.416 to 0.561 | 0.425 to 0.570 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_27_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.256 | 0.039 to 1.267 | 0.991 to 1.003 | yes | n/a |
| full_hbt_wcs_27_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_hbt_wcs_27_120 | 12 V/s startup | 0.98828 to 0.99102 | -79.236 to 168.628 | -79.230 to 168.635 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.396 to 0.541 | 0.401 to 0.546 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_27_120 | return from trip − 50 mV | n/a | 0.369 to 0.513 | 0.376 to 0.521 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_27_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.029 to 1.257 | 0.040 to 1.268 | 0.991 to 1.003 | yes | n/a |
| full_hbt_wcs_27_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_hbt_wcs_27_132 | 12 V/s startup | 0.98828 to 0.99102 | -79.237 to 168.627 | -79.230 to 168.634 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_27_132 | return from 0.60 V | n/a | 0.366 to 0.510 | 0.370 to 0.515 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_27_132 | return from trip − 50 mV | n/a | 0.339 to 0.484 | 0.345 to 0.489 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_27_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.028 to 1.256 | 0.039 to 1.267 | 0.991 to 1.003 | yes | n/a |
| full_hbt_wcs_27_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.468 to 0.591 | 0.478 to 0.601 | 1.048 to 1.060 | yes | no |
| full_hbt_wcs_125_108 | 12 V/s startup | 0.98828 to 0.99102 | -66.005 to 181.860 | -65.956 to 181.909 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_125_108 | return from 0.60 V | n/a | 0.418 to 0.562 | 0.425 to 0.570 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_125_108 | return from trip − 50 mV | n/a | 0.388 to 0.533 | 0.398 to 0.543 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_125_108 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_125_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_hbt_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -66.005 to 181.860 | -65.956 to 181.909 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_125_120 | return from 0.60 V | n/a | 0.373 to 0.518 | 0.379 to 0.524 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_125_120 | return from trip − 50 mV | n/a | 0.345 to 0.490 | 0.353 to 0.498 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_125_120 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_125_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_hbt_wcs_125_132 | 12 V/s startup | 0.98828 to 0.99102 | -66.019 to 181.845 | -65.970 to 181.895 | 0.990 to 0.990 | yes | n/a |
| full_hbt_wcs_125_132 | return from 0.60 V | n/a | 0.346 to 0.491 | 0.352 to 0.497 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_125_132 | return from trip − 50 mV | n/a | 0.319 to 0.464 | 0.326 to 0.471 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | yes | yes |
| full_hbt_wcs_125_132 | 100 µs paused startup | 0.98828 to 0.99102 | 0.105 to 1.333 | 0.112 to 1.340 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_125_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.492 to 0.614 | 0.498 to 0.621 | 1.051 to 1.063 | yes | no |
| full_bcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -84.065 to 163.800 | -84.052 to 163.813 | 0.990 to 0.990 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 0.381 to 0.526 | 0.386 to 0.531 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 0.358 to 0.503 | 0.365 to 0.510 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | yes | yes |
| full_bcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.077 to 1.151 | -0.068 to 1.160 | 0.990 to 1.002 | yes | n/a |
| full_bcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.376 to 0.499 | 0.385 to 0.508 | 1.037 to 1.049 | yes | no |
| full_bcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -84.065 to 163.800 | -84.052 to 163.813 | 0.990 to 0.990 | yes | n/a |
| full_bcs_m40_120 | return from 0.60 V | n/a | 0.336 to 0.481 | 0.340 to 0.485 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | return from trip − 50 mV | n/a | 0.312 to 0.457 | 0.318 to 0.462 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | yes | yes |
| full_bcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.052 to 1.176 | -0.042 to 1.186 | 0.991 to 1.003 | yes | n/a |
| full_bcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.376 to 0.499 | 0.385 to 0.508 | 1.037 to 1.049 | yes | no |
| nocap_tt_m40_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_tt_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 1.884 to 2.794 | 1.890 to 2.800 | 0.990 to 0.990 | yes | yes |
| nocap_tt_27_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.108 to 0.253 | 1.200 to 1.200 | yes | no |
| nocap_tt_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.585 to 2.495 | 1.594 to 2.504 | 0.990 to 0.990 | yes | yes |
| nocap_tt_125_120 | return from 0.60 V | n/a | 0.105 to 0.249 | 0.112 to 0.256 | 1.200 to 1.200 | yes | no |
| nocap_tt_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 0.909 to 1.819 | 0.926 to 1.836 | 0.990 to 0.990 | yes | n/a |
| nocap_ss_m40_120 | return from 0.60 V | n/a | 0.107 to 0.252 | 0.112 to 0.257 | 1.200 to 1.200 | yes | no |
| nocap_ss_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9900223 to 0.9900330 | 2.499 to 3.409 | 2.506 to 3.416 | 0.990 to 0.990 | yes | yes |
| nocap_ss_27_120 | return from 0.60 V | n/a | 0.107 to 0.251 | 0.113 to 0.258 | 1.200 to 1.200 | yes | no |
| nocap_ss_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.973 to 2.883 | 1.981 to 2.891 | 0.990 to 0.990 | yes | yes |
| nocap_ss_125_120 | return from 0.60 V | n/a | 0.108 to 0.253 | 0.116 to 0.261 | 1.200 to 1.200 | yes | no |
| nocap_ss_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9902679 to 0.9902786 | 1.966 to 2.876 | 1.980 to 2.890 | 0.990 to 0.990 | yes | yes |
| nocap_ff_m40_120 | return from 0.60 V | n/a | 0.098 to 0.243 | 0.103 to 0.248 | 1.200 to 1.200 | yes | no |
| nocap_ff_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.993 to 2.903 | 2.001 to 2.910 | 0.990 to 0.990 | yes | yes |
| nocap_ff_27_120 | return from 0.60 V | n/a | 0.099 to 0.244 | 0.104 to 0.249 | 1.200 to 1.200 | yes | no |
| nocap_ff_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9901932 to 0.9902039 | 0.656 to 1.566 | 0.667 to 1.577 | 0.990 to 0.990 | yes | n/a |
| nocap_ff_125_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.109 to 0.254 | 1.200 to 1.200 | yes | no |
| nocap_ff_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 0.419 to 1.329 | 0.441 to 1.351 | 0.990 to 0.990 | yes | n/a |
| nocap_sf_m40_120 | return from 0.60 V | n/a | 0.108 to 0.253 | 0.113 to 0.258 | 1.200 to 1.200 | yes | no |
| nocap_sf_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 1.850 to 2.759 | 1.855 to 2.765 | 0.990 to 0.990 | yes | yes |
| nocap_sf_27_120 | return from 0.60 V | n/a | 0.109 to 0.254 | 0.114 to 0.259 | 1.200 to 1.200 | yes | no |
| nocap_sf_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9901184 to 0.9901291 | 2.490 to 3.400 | 2.499 to 3.409 | 0.990 to 0.990 | yes | yes |
| nocap_sf_125_120 | return from 0.60 V | n/a | 0.112 to 0.256 | 0.118 to 0.263 | 1.200 to 1.200 | yes | no |
| nocap_sf_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9902893 to 0.9903000 | 0.790 to 1.700 | 0.805 to 1.715 | 0.990 to 0.990 | yes | n/a |
| nocap_fs_m40_120 | return from 0.60 V | n/a | 0.096 to 0.241 | 0.101 to 0.246 | 1.200 to 1.200 | yes | no |
| nocap_fs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 2.074 to 2.984 | 2.081 to 2.991 | 0.990 to 0.990 | yes | yes |
| nocap_fs_27_120 | return from 0.60 V | n/a | 0.096 to 0.241 | 0.102 to 0.247 | 1.200 to 1.200 | yes | no |
| nocap_fs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 1.405 to 2.315 | 1.414 to 2.324 | 0.990 to 0.990 | yes | yes |
| nocap_fs_125_120 | return from 0.60 V | n/a | 0.098 to 0.243 | 0.106 to 0.250 | 1.200 to 1.200 | yes | no |
| nocap_fs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9904068 to 0.9904175 | 0.089 to 0.999 | 0.108 to 1.018 | 0.990 to 0.990 | yes | no |
| nocap_res_bcs_m40_120 | return from 0.60 V | n/a | 0.089 to 0.234 | 0.094 to 0.239 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900543 to 0.9900650 | 1.950 to 2.860 | 1.956 to 2.866 | 0.990 to 0.990 | yes | yes |
| nocap_res_bcs_27_120 | return from 0.60 V | n/a | 0.089 to 0.234 | 0.095 to 0.240 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901291 to 0.9901398 | 2.178 to 3.088 | 2.187 to 3.097 | 0.990 to 0.990 | yes | yes |
| nocap_res_bcs_125_120 | return from 0.60 V | n/a | 0.092 to 0.236 | 0.098 to 0.243 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903107 to 0.9903214 | 0.278 to 1.188 | 0.294 to 1.204 | 0.990 to 0.990 | yes | n/a |
| nocap_res_wcs_m40_120 | return from 0.60 V | n/a | 0.115 to 0.260 | 0.120 to 0.265 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900757 to 0.9900864 | 1.734 to 2.644 | 1.741 to 2.651 | 0.990 to 0.990 | yes | yes |
| nocap_res_wcs_27_120 | return from 0.60 V | n/a | 0.115 to 0.260 | 0.121 to 0.266 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901611 to 0.9901718 | 1.753 to 2.662 | 1.762 to 2.672 | 0.990 to 0.990 | yes | yes |
| nocap_res_wcs_125_120 | return from 0.60 V | n/a | 0.118 to 0.263 | 0.125 to 0.270 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903427 to 0.9903534 | 0.482 to 1.392 | 0.500 to 1.409 | 0.990 to 0.990 | yes | n/a |
| nocap_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 1.884 to 2.794 | 1.890 to 2.800 | 0.990 to 0.990 | yes | yes |
| nocap_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.108 to 0.253 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.585 to 2.495 | 1.594 to 2.504 | 0.990 to 0.990 | yes | yes |
| nocap_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.105 to 0.249 | 0.112 to 0.256 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 0.909 to 1.819 | 0.926 to 1.836 | 0.990 to 0.990 | yes | n/a |
| nocap_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900650 to 0.9900757 | 1.884 to 2.794 | 1.890 to 2.800 | 0.990 to 0.990 | yes | yes |
| nocap_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.102 to 0.247 | 0.108 to 0.253 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901505 to 0.9901611 | 1.585 to 2.495 | 1.594 to 2.504 | 0.990 to 0.990 | yes | yes |
| nocap_hbt_wcs_125_120 | return from 0.60 V | n/a | 0.105 to 0.249 | 0.112 to 0.256 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903214 to 0.9903320 | 0.909 to 1.819 | 0.926 to 1.836 | 0.990 to 0.990 | yes | n/a |
| nocap_bcs_m40_120 | return from 0.60 V | n/a | 0.085 to 0.230 | 0.090 to 0.235 | 1.200 to 1.200 | yes | no |
| nocap_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900970 to 0.9901077 | 1.420 to 2.330 | 1.427 to 2.336 | 0.990 to 0.990 | yes | yes |
| nocap_bcs_27_120 | return from 0.60 V | n/a | 0.086 to 0.231 | 0.091 to 0.236 | 1.200 to 1.200 | yes | no |
| nocap_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901825 to 0.9901932 | 0.770 to 1.680 | 0.780 to 1.690 | 0.990 to 0.990 | yes | n/a |
| nocap_bcs_125_120 | return from 0.60 V | n/a | 0.089 to 0.234 | 0.096 to 0.241 | 1.200 to 1.200 | yes | no |
| nocap_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903320 to 0.9903427 | 0.154 to 1.064 | 0.175 to 1.084 | 0.990 to 0.990 | yes | n/a |
| nocap_wcs_m40_120 | return from 0.60 V | n/a | 0.120 to 0.265 | 0.126 to 0.271 | 1.200 to 1.200 | yes | no |
| nocap_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9900330 to 0.9900436 | 2.490 to 3.400 | 2.497 to 3.407 | 0.990 to 0.990 | yes | yes |
| nocap_wcs_27_120 | return from 0.60 V | n/a | 0.120 to 0.265 | 0.126 to 0.271 | 1.200 to 1.200 | yes | no |
| nocap_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9901077 to 0.9901184 | 2.331 to 3.241 | 2.339 to 3.249 | 0.990 to 0.990 | yes | yes |
| nocap_wcs_125_120 | return from 0.60 V | n/a | 0.122 to 0.266 | 0.129 to 0.274 | 1.200 to 1.200 | yes | no |
| nocap_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9903000 to 0.9903107 | 1.112 to 2.022 | 1.127 to 2.037 | 0.990 to 0.990 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_bcs_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573582, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_bcs_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573682, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `full_ff_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573771, timestep = 2.5e-17: trouble with node "xdut.cmp_b"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_fs_m40_120`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0825006, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_fs_m40_132`: 15 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573763, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`, 7 at `reltol=1.5e-3`
- `full_hbt_wcs_125_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 8.15985e-05, timestep = 2.5e-18: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_bcs_27_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0574005, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_bcs_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824995, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_res_wcs_m40_108`: 27 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824909, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 7 at `reltol=1.2e-3`, 5 at `method=gear`
- `full_res_wcs_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 8.06733e-05, timestep = 2.5e-18: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 2 at `reltol=1.2e-3`
- `full_res_wcs_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573864, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_sf_27_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573585, timestep = 2.5e-17: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_sf_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824982, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_27_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.057365, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_ss_m40_108`: 14 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0824904, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 14 at `reltol=1.2e-3`
- `full_ss_m40_120`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.057377, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_ss_m40_132`: 4 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573874, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`, 1 at `reltol=2e-3`
- `full_tt_125_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 8.15985e-05, timestep = 2.5e-18: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_tt_m40_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573664, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_tt_m40_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0825014, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_tt_m40_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573864, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `nocap_fs_m40_120`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573805, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `nocap_hbt_bcs_27_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573779, timestep = 2.5e-17: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `nocap_hbt_bcs_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573764, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 2 at `reltol=1.2e-3`
- `nocap_hbt_wcs_27_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573779, timestep = 2.5e-17: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `nocap_hbt_wcs_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573764, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 2 at `reltol=1.2e-3`
- `nocap_res_bcs_m40_120`: 4 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573764, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`, 1 at `reltol=2e-3`
- `nocap_res_wcs_m40_120`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573765, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `nocap_sf_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573775, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `nocap_ss_m40_120`: 26 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573769, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`, 6 at `method=gear`
- `nocap_tt_27_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573779, timestep = 2.5e-17: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`
- `nocap_tt_m40_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573764, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 2 at `reltol=1.2e-3`
- `nocap_wcs_27_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573828, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `nocap_wcs_m40_120`: 8 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0573773, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 8 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-28-switched-coupling/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-28-switched-coupling/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
