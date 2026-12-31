# Record 2026-12-30-csn05-campaign: por_reset reset-path characterization

Candidate campaign, not the export's. The DUT is `sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38_csn05_export.spice`, whose bytes were `design/por_reset.spice` in the worktree when the decks were submitted, so the DUT line below names that path; the committed export is unchanged. The first submission started 23 slices at once; 16 timed out launching at the provisioning script, were cancelled (each confirmed `cancelled`) and are not in this bundle. Their units were resubmitted in new slices, staggered.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f`.
<!-- reset-path-verified-units: ["full_bcs_125_108", "full_bcs_125_120", "full_bcs_125_132", "full_bcs_27_108", "full_bcs_27_120", "full_bcs_27_132", "full_bcs_m40_108", "full_bcs_m40_120", "full_bcs_m40_132", "full_ff_125_108", "full_ff_125_120", "full_ff_125_132", "full_ff_27_108", "full_ff_27_120", "full_ff_27_132", "full_ff_m40_108", "full_ff_m40_120", "full_ff_m40_132", "full_fs_125_108", "full_fs_125_120", "full_fs_125_132", "full_fs_27_108", "full_fs_27_120", "full_fs_27_132", "full_fs_m40_108", "full_fs_m40_120", "full_fs_m40_132", "full_hbt_bcs_125_108", "full_hbt_bcs_125_120", "full_hbt_bcs_125_132", "full_hbt_bcs_27_108", "full_hbt_bcs_27_120", "full_hbt_bcs_27_132", "full_hbt_bcs_m40_108", "full_hbt_bcs_m40_120", "full_hbt_bcs_m40_132", "full_hbt_wcs_125_108", "full_hbt_wcs_125_120", "full_hbt_wcs_125_132", "full_hbt_wcs_27_108", "full_hbt_wcs_27_120", "full_hbt_wcs_27_132", "full_hbt_wcs_m40_108", "full_hbt_wcs_m40_120", "full_hbt_wcs_m40_132", "full_res_bcs_125_108", "full_res_bcs_125_120", "full_res_bcs_125_132", "full_res_bcs_27_108", "full_res_bcs_27_120", "full_res_bcs_27_132", "full_res_bcs_m40_108", "full_res_bcs_m40_120", "full_res_bcs_m40_132", "full_res_wcs_125_108", "full_res_wcs_125_120", "full_res_wcs_125_132", "full_res_wcs_27_108", "full_res_wcs_27_120", "full_res_wcs_27_132", "full_res_wcs_m40_108", "full_res_wcs_m40_120", "full_res_wcs_m40_132", "full_sf_125_108", "full_sf_125_120", "full_sf_125_132", "full_sf_27_108", "full_sf_27_120", "full_sf_27_132", "full_sf_m40_108", "full_sf_m40_120", "full_sf_m40_132", "full_ss_125_108", "full_ss_125_120", "full_ss_125_132", "full_ss_27_108", "full_ss_27_120", "full_ss_27_132", "full_ss_m40_108", "full_ss_m40_120", "full_ss_m40_132", "full_tt_125_108", "full_tt_125_120", "full_tt_125_132", "full_tt_27_108", "full_tt_27_120", "full_tt_27_132", "full_tt_m40_108", "full_tt_m40_120", "full_tt_m40_132", "full_wcs_125_108", "full_wcs_125_120", "full_wcs_125_132", "full_wcs_27_108", "full_wcs_27_120", "full_wcs_27_132", "full_wcs_m40_108", "full_wcs_m40_120", "full_wcs_m40_132", "nocap_bcs_125_120", "nocap_bcs_27_120", "nocap_bcs_m40_120", "nocap_ff_125_120", "nocap_ff_27_120", "nocap_ff_m40_120", "nocap_fs_125_120", "nocap_fs_27_120", "nocap_fs_m40_120", "nocap_hbt_bcs_125_120", "nocap_hbt_bcs_27_120", "nocap_hbt_bcs_m40_120", "nocap_hbt_wcs_125_120", "nocap_hbt_wcs_27_120", "nocap_hbt_wcs_m40_120", "nocap_res_bcs_125_120", "nocap_res_bcs_27_120", "nocap_res_bcs_m40_120", "nocap_res_wcs_125_120", "nocap_res_wcs_27_120", "nocap_res_wcs_m40_120", "nocap_sf_125_120", "nocap_sf_27_120", "nocap_sf_m40_120", "nocap_ss_125_120", "nocap_ss_27_120", "nocap_ss_m40_120", "nocap_tt_125_120", "nocap_tt_27_120", "nocap_tt_m40_120", "nocap_wcs_125_120", "nocap_wcs_27_120", "nocap_wcs_m40_120", "nohys_bcs_125_120", "nohys_bcs_27_120", "nohys_bcs_m40_120", "nohys_ff_125_120", "nohys_ff_27_120", "nohys_ff_m40_120", "nohys_fs_125_120", "nohys_fs_27_120", "nohys_fs_m40_120", "nohys_hbt_bcs_125_120", "nohys_hbt_bcs_27_120", "nohys_hbt_bcs_m40_120", "nohys_hbt_wcs_125_120", "nohys_hbt_wcs_27_120", "nohys_hbt_wcs_m40_120", "nohys_res_bcs_125_120", "nohys_res_bcs_27_120", "nohys_res_bcs_m40_120", "nohys_res_wcs_125_120", "nohys_res_wcs_27_120", "nohys_res_wcs_m40_120", "nohys_sf_125_120", "nohys_sf_27_120", "nohys_sf_m40_120", "nohys_ss_125_120", "nohys_ss_27_120", "nohys_ss_m40_120", "nohys_tt_125_120", "nohys_tt_27_120", "nohys_tt_m40_120", "nohys_wcs_125_120", "nohys_wcs_27_120", "nohys_wcs_m40_120"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch), nocap (batch), nohys (batch)
- Job `full/01`: klt-sim-489947f37a13, c6i.4xlarge, pool of 8, 2623 s.
- Job `full/02`: klt-sim-4148e57cfe12, c6i.4xlarge, pool of 8, 2612 s.
- Job `full/08`: klt-sim-4ea63b7edbd1, m6i.4xlarge, pool of 8, 2625 s.
- Job `full/13`: klt-sim-27ac165ede1a, c7i.4xlarge, pool of 8, 1985 s.
- Job `full/14`: klt-sim-74e2bf3d7436, c7i.4xlarge, pool of 8, 2011 s.
- Job `full/15`: klt-sim-9079cd92eb80, c7i.4xlarge, pool of 8, 1997 s.
- Job `full/16`: klt-sim-de958d8346c6, c7i.4xlarge, pool of 8, 1991 s.
- Job `full/17`: klt-sim-4e721be59fe1, c6i.4xlarge, pool of 8, 2568 s.
- Job `full/18`: klt-sim-e8012719778e, c6i.4xlarge, pool of 8, 2568 s.
- Job `full/19`: klt-sim-93d94a57c009, c7i.4xlarge, pool of 8, 2031 s.
- Job `full/20`: klt-sim-151835abdef8, c6i.4xlarge, pool of 8, 2668 s.
- Job `full/21`: klt-sim-5e3b40aa3f8f, c7i.4xlarge, pool of 8, 1979 s.
- Job `full/22`: klt-sim-df5845ee9853, c7i.4xlarge, pool of 8, 2025 s.
- Job `nocap/00`: klt-sim-04fa97f1adc6, c7i.4xlarge, pool of 8, 1608 s.
- Job `nocap/02`: klt-sim-1095f1768b2b, c6i.4xlarge, pool of 8, 2055 s.
- Job `nocap/04`: klt-sim-9347d2d77b9c, c7i.4xlarge, pool of 8, 1607 s.
- Job `nocap/05`: klt-sim-d33bd7685416, c7i.4xlarge, pool of 8, 1589 s.
- Job `nocap/06`: klt-sim-749dc81784a6, c7i.4xlarge, pool of 8, 1609 s.
- Job `nohys/01`: klt-sim-a7e68eb81487, c7i.4xlarge, pool of 8, 19 s.
- Job `nohys/05`: klt-sim-5de4cf0823a3, c7i.4xlarge, pool of 8, 65 s.
- Job `nohys/06`: klt-sim-244922695273, m6i.4xlarge, pool of 8, 48 s.
- Job `nohys/07`: klt-sim-8b6f84e7cf42, m6i.4xlarge, pool of 8, 22 s.
- Job `nohys/08`: klt-sim-7409456eb11d, c6i.4xlarge, pool of 8, 22 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 99 in this record and 0 in earlier records. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_108 | 9.901 | 0.9820114 to 0.9820221 | 3.177 to 4.087 | 3.184 to 4.094 | 0.982 to 0.982 | within |
| full_bcs_125_120 | 9.901 | 0.9820114 to 0.9820221 | 3.177 to 4.087 | 3.184 to 4.094 | 0.982 to 0.982 | within |
| full_bcs_125_132 | 9.901 | 0.9820114 to 0.9820221 | 3.177 to 4.087 | 3.184 to 4.094 | 0.982 to 0.982 | within |
| full_bcs_27_108 | 9.901 | 0.9841797 to 0.9841904 | 3.151 to 4.061 | 3.157 to 4.066 | 0.984 to 0.984 | within |
| full_bcs_27_120 | 9.901 | 0.9841797 to 0.9841904 | 3.151 to 4.061 | 3.157 to 4.066 | 0.984 to 0.984 | within |
| full_bcs_27_132 | 9.901 | 0.9841797 to 0.9841904 | 3.151 to 4.061 | 3.157 to 4.066 | 0.984 to 0.984 | within |
| full_bcs_m40_108 | 9.901 | 0.9856216 to 0.9856323 | 2.402 to 3.312 | 2.407 to 3.317 | 0.986 to 0.986 | within |
| full_bcs_m40_120 | 9.901 | 0.9856216 to 0.9856323 | 2.402 to 3.312 | 2.407 to 3.317 | 0.986 to 0.986 | within |
| full_bcs_m40_132 | 9.901 | 0.9856216 to 0.9856323 | 2.403 to 3.312 | 2.407 to 3.317 | 0.986 to 0.986 | within |
| full_ff_125_108 | 9.901 | 0.9816910 to 0.9817017 | 3.120 to 4.030 | 3.127 to 4.037 | 0.982 to 0.982 | within |
| full_ff_125_120 | 9.901 | 0.9816910 to 0.9817017 | 3.120 to 4.030 | 3.127 to 4.037 | 0.982 to 0.982 | within |
| full_ff_125_132 | 9.901 | 0.9816910 to 0.9817017 | 3.120 to 4.030 | 3.127 to 4.037 | 0.982 to 0.982 | within |
| full_ff_27_108 | 9.901 | 0.9839233 to 0.9839340 | 3.218 to 4.128 | 3.224 to 4.134 | 0.984 to 0.984 | within |
| full_ff_27_120 | 9.901 | 0.9839233 to 0.9839340 | 3.218 to 4.128 | 3.224 to 4.134 | 0.984 to 0.984 | within |
| full_ff_27_132 | 9.901 | 0.9839233 to 0.9839340 | 3.218 to 4.128 | 3.224 to 4.134 | 0.984 to 0.984 | within |
| full_ff_m40_108 | 9.901 | 0.9854614 to 0.9854721 | 2.887 to 3.797 | 2.892 to 3.802 | 0.986 to 0.986 | within |
| full_ff_m40_120 | 9.901 | 0.9854614 to 0.9854721 | 2.887 to 3.797 | 2.892 to 3.802 | 0.986 to 0.986 | within |
| full_ff_m40_132 | 9.901 | 0.9854614 to 0.9854721 | 2.887 to 3.797 | 2.892 to 3.802 | 0.986 to 0.986 | within |
| full_fs_125_108 | 9.901 | 0.9784653 to 0.9784760 | 3.661 to 4.571 | 3.669 to 4.579 | 0.979 to 0.979 | within |
| full_fs_125_120 | 9.901 | 0.9784653 to 0.9784760 | 3.661 to 4.571 | 3.670 to 4.579 | 0.979 to 0.979 | within |
| full_fs_125_132 | 9.901 | 0.9784653 to 0.9784760 | 3.661 to 4.571 | 3.669 to 4.579 | 0.979 to 0.979 | within |
| full_fs_27_108 | 9.901 | 0.9841583 to 0.9841690 | 2.468 to 3.378 | 2.475 to 3.385 | 0.984 to 0.984 | within |
| full_fs_27_120 | 9.901 | 0.9841583 to 0.9841690 | 2.468 to 3.378 | 2.475 to 3.385 | 0.984 to 0.984 | within |
| full_fs_27_132 | 9.901 | 0.9841583 to 0.9841690 | 2.468 to 3.378 | 2.475 to 3.385 | 0.984 to 0.984 | within |
| full_fs_m40_108 | 9.901 | 0.9867752 to 0.9867859 | 2.604 to 3.513 | 2.609 to 3.519 | 0.987 to 0.987 | within |
| full_fs_m40_120 | 9.901 | 0.9867752 to 0.9867859 | 2.604 to 3.513 | 2.609 to 3.519 | 0.987 to 0.987 | within |
| full_fs_m40_132 | 9.901 | 0.9867752 to 0.9867859 | 2.603 to 3.513 | 2.609 to 3.519 | 0.987 to 0.987 | within |
| full_hbt_bcs_125_108 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_hbt_bcs_125_120 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_hbt_bcs_125_132 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_hbt_bcs_27_108 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_hbt_bcs_27_120 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_hbt_bcs_27_132 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_hbt_bcs_m40_108 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_hbt_bcs_m40_120 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_hbt_bcs_m40_132 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_hbt_wcs_125_108 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_hbt_wcs_125_120 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_hbt_wcs_125_132 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_hbt_wcs_27_108 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_hbt_wcs_27_120 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_hbt_wcs_27_132 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_hbt_wcs_m40_108 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_hbt_wcs_m40_120 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_hbt_wcs_m40_132 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_res_bcs_125_108 | 9.901 | 0.9829086 to 0.9829193 | 3.921 to 4.831 | 3.928 to 4.838 | 0.983 to 0.983 | within |
| full_res_bcs_125_120 | 9.901 | 0.9829086 to 0.9829193 | 3.921 to 4.831 | 3.928 to 4.838 | 0.983 to 0.983 | within |
| full_res_bcs_125_132 | 9.901 | 0.9829086 to 0.9829193 | 3.921 to 4.831 | 3.928 to 4.838 | 0.983 to 0.983 | within |
| full_res_bcs_27_108 | 9.901 | 0.9859848 to 0.9859955 | 2.528 to 3.438 | 2.535 to 3.445 | 0.986 to 0.986 | within |
| full_res_bcs_27_120 | 9.901 | 0.9859741 to 0.9859848 | 3.418 to 4.328 | 3.425 to 4.335 | 0.986 to 0.986 | within |
| full_res_bcs_27_132 | 9.901 | 0.9859741 to 0.9859848 | 3.418 to 4.328 | 3.425 to 4.335 | 0.986 to 0.986 | within |
| full_res_bcs_m40_108 | 9.901 | 0.9871704 to 0.9871811 | 2.626 to 3.536 | 2.631 to 3.541 | 0.987 to 0.987 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9871704 to 0.9871811 | 2.626 to 3.536 | 2.631 to 3.541 | 0.987 to 0.987 | within |
| full_res_bcs_m40_132 | 9.901 | 0.9871704 to 0.9871811 | 2.626 to 3.535 | 2.631 to 3.541 | 0.987 to 0.987 | within |
| full_res_wcs_125_108 | 9.901 | 0.9820328 to 0.9820435 | 4.342 to 5.252 | 4.349 to 5.259 | 0.982 to 0.982 | within |
| full_res_wcs_125_120 | 9.901 | 0.9820435 to 0.9820541 | 3.452 to 4.362 | 3.459 to 4.369 | 0.982 to 0.982 | within |
| full_res_wcs_125_132 | 9.901 | 0.9820328 to 0.9820435 | 4.342 to 5.252 | 4.349 to 5.259 | 0.982 to 0.982 | within |
| full_res_wcs_27_108 | 9.901 | 0.9855148 to 0.9855255 | 3.794 to 4.704 | 3.800 to 4.710 | 0.986 to 0.986 | within |
| full_res_wcs_27_120 | 9.901 | 0.9855148 to 0.9855255 | 3.794 to 4.704 | 3.800 to 4.710 | 0.986 to 0.986 | within |
| full_res_wcs_27_132 | 9.901 | 0.9855148 to 0.9855255 | 3.794 to 4.704 | 3.800 to 4.710 | 0.986 to 0.986 | within |
| full_res_wcs_m40_108 | 9.901 | 0.9868607 to 0.9868713 | 2.848 to 3.758 | 2.853 to 3.763 | 0.987 to 0.987 | within |
| full_res_wcs_m40_120 | 9.901 | 0.9868607 to 0.9868713 | 2.848 to 3.758 | 2.853 to 3.763 | 0.987 to 0.987 | within |
| full_res_wcs_m40_132 | 9.901 | 0.9868607 to 0.9868713 | 2.848 to 3.758 | 2.853 to 3.763 | 0.987 to 0.987 | within |
| full_sf_125_108 | 9.901 | 0.9836456 to 0.9836563 | 3.943 to 4.853 | 3.950 to 4.860 | 0.984 to 0.984 | within |
| full_sf_125_120 | 9.901 | 0.9836456 to 0.9836563 | 3.943 to 4.853 | 3.950 to 4.860 | 0.984 to 0.984 | within |
| full_sf_125_132 | 9.901 | 0.9836456 to 0.9836563 | 3.944 to 4.853 | 3.950 to 4.860 | 0.984 to 0.984 | within |
| full_sf_27_108 | 9.901 | 0.9859528 to 0.9859634 | 3.307 to 4.217 | 3.313 to 4.223 | 0.986 to 0.986 | within |
| full_sf_27_120 | 9.901 | 0.9859528 to 0.9859634 | 3.308 to 4.217 | 3.313 to 4.223 | 0.986 to 0.986 | within |
| full_sf_27_132 | 9.901 | 0.9859528 to 0.9859634 | 3.308 to 4.217 | 3.313 to 4.223 | 0.986 to 0.986 | within |
| full_sf_m40_108 | 9.901 | 0.9870956 to 0.9871063 | 2.635 to 3.545 | 2.640 to 3.550 | 0.987 to 0.987 | within |
| full_sf_m40_120 | 9.901 | 0.9870956 to 0.9871063 | 2.635 to 3.545 | 2.640 to 3.550 | 0.987 to 0.987 | within |
| full_sf_m40_132 | 9.901 | 0.9870956 to 0.9871063 | 2.635 to 3.545 | 2.640 to 3.550 | 0.987 to 0.987 | within |
| full_ss_125_108 | 9.901 | 0.9848419 to 0.9848526 | 3.723 to 4.633 | 3.731 to 4.641 | 0.985 to 0.985 | within |
| full_ss_125_120 | 9.901 | 0.9848419 to 0.9848526 | 3.723 to 4.633 | 3.731 to 4.641 | 0.985 to 0.985 | within |
| full_ss_125_132 | 9.901 | 0.9848419 to 0.9848526 | 3.723 to 4.633 | 3.731 to 4.641 | 0.985 to 0.985 | within |
| full_ss_27_108 | 9.901 | 0.9874695 to 0.9874802 | 3.037 to 3.947 | 3.045 to 3.954 | 0.988 to 0.988 | within |
| full_ss_27_120 | 9.901 | 0.9874695 to 0.9874802 | 3.037 to 3.947 | 3.044 to 3.954 | 0.988 to 0.988 | within |
| full_ss_27_132 | 9.901 | 0.9874695 to 0.9874802 | 3.037 to 3.947 | 3.044 to 3.954 | 0.988 to 0.988 | within |
| full_ss_m40_108 | 9.901 | 0.9885483 to 0.9885590 | 2.676 to 3.586 | 2.682 to 3.592 | 0.989 to 0.989 | within |
| full_ss_m40_120 | 9.901 | 0.9885376 to 0.9885483 | 3.566 to 4.476 | 3.573 to 4.482 | 0.989 to 0.989 | within |
| full_ss_m40_132 | 9.901 | 0.9885483 to 0.9885590 | 2.676 to 3.586 | 2.682 to 3.592 | 0.989 to 0.989 | within |
| full_tt_125_108 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_tt_125_120 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_tt_125_132 | 9.901 | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | within |
| full_tt_27_108 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_tt_27_120 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_tt_27_132 | 9.901 | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | within |
| full_tt_m40_108 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_tt_m40_120 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_tt_m40_132 | 9.901 | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | within |
| full_wcs_125_108 | 9.901 | 0.9844574 to 0.9844681 | 3.860 to 4.770 | 3.869 to 4.779 | 0.985 to 0.985 | within |
| full_wcs_125_120 | 9.901 | 0.9844574 to 0.9844681 | 3.860 to 4.770 | 3.869 to 4.779 | 0.985 to 0.985 | within |
| full_wcs_125_132 | 9.901 | 0.9844574 to 0.9844681 | 3.860 to 4.770 | 3.869 to 4.779 | 0.985 to 0.985 | within |
| full_wcs_27_108 | 9.901 | 0.9872559 to 0.9872665 | 3.473 to 4.383 | 3.481 to 4.391 | 0.987 to 0.987 | within |
| full_wcs_27_120 | 9.901 | 0.9872559 to 0.9872665 | 3.474 to 4.384 | 3.481 to 4.391 | 0.987 to 0.987 | within |
| full_wcs_27_132 | 9.901 | 0.9872559 to 0.9872665 | 3.474 to 4.384 | 3.481 to 4.391 | 0.987 to 0.987 | within |
| full_wcs_m40_108 | 9.901 | 0.9883881 to 0.9883987 | 3.617 to 4.527 | 3.624 to 4.534 | 0.988 to 0.988 | within |
| full_wcs_m40_120 | 9.901 | 0.9883881 to 0.9883987 | 3.618 to 4.527 | 3.624 to 4.534 | 0.988 to 0.988 | within |
| full_wcs_m40_132 | 9.901 | 0.9883881 to 0.9883987 | 3.617 to 4.527 | 3.623 to 4.533 | 0.988 to 0.988 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 99 units with an earlier result keep every verdict before the return; 99 change at least one.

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
| full_bcs_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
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
| full_ff_125_120 | 4d, 100 µs paused startup | unscored | outside |
| full_ff_125_120 | 4d, 10 µs paused startup | within | outside |
| full_ff_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_132 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_132 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_132 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_132 | 4c, step to 0.4 V | unscored | within |
| full_ff_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_ff_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_125_132 | 4d, 100 µs paused startup | unscored | outside |
| full_ff_125_132 | 4d, 10 µs paused startup | within | outside |
| full_ff_27_108 | 4c, step to 0.4 V | outside | within |
| full_ff_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_ff_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_ff_27_108 | 4d, 10 µs paused startup | within | outside |
| full_ff_27_120 | 4c, step to 0.4 V | outside | within |
| full_ff_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_ff_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_ff_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_ff_27_120 | 4d, 10 µs paused startup | within | outside |
| full_ff_27_132 | 4c, step to 0.4 V | outside | within |
| full_ff_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_ff_27_132 | 4d, 100 µs paused startup | unscored | outside |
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
| full_fs_125_108 | 4c, step to 0.4 V | outside | within |
| full_fs_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_108 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_120 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_120 | 4c, step to 0.4 V | outside | within |
| full_fs_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_fs_125_120 | 4d, 100 µs paused startup | outside | unscored |
| full_fs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_132 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_132 | 4c, step to 0.4 V | outside | within |
| full_fs_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_132 | 4d, return from 0.60 V | unscored | outside |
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
| full_fs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_fs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_fs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_fs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_fs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_bcs_125_108 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_125_120 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_125_132 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_27_108 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_120 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_132 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_bcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_res_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_120 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_132 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_27_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |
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
| full_ss_125_108 | 4d, 100 µs paused startup | unscored | outside |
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
| full_tt_27_132 | 4d, 100 µs paused startup | unscored | outside |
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
| full_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_wcs_125_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_125_108 | 4d, 100 µs paused startup | within | outside |
| full_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_120 | 4d, 100 µs paused startup | within | outside |
| full_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_132 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_wcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_27_108 | 4d, 100 µs paused startup | within | outside |
| full_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_27_120 | 4d, 100 µs paused startup | within | outside |
| full_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_27_132 | 4d, 100 µs paused startup | within | outside |
| full_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_wcs_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_wcs_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_wcs_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_108 | no | 0.91719 to 0.91992 V → 0.98008 to 0.98281 V | 0.916616 V → 0.922737 V | maximum pin in the first 80 ms 0.957688 V → 0.014109 V (-943579.3 µV) | 12 V/s startup reaching half-rail 76438.470 µs → 81830.957 µs (+5392487.0 ns) | 75 of 91 | now falling decision residual |
| full_bcs_125_120 | no | 0.91719 to 0.91992 V → 0.98008 to 0.98281 V | n/a → 0.922737 V | maximum pin in the first 80 ms 0.957676 V → 0.014109 V (-943567.2 µV) | 12 V/s startup reaching half-rail 76438.469 µs → 81830.957 µs (+5392488.4 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_bcs_125_132 | no | 0.91719 to 0.91992 V → 0.98008 to 0.98281 V | 0.916612 V → 0.922852 V | maximum pin in the first 80 ms 0.957735 V → 0.014109 V (-943625.9 µV) | 12 V/s startup leaving valid low 76438.064 µs → 81838.343 µs (+5400278.5 ns) | 74 of 91 | now falling decision residual |
| full_bcs_27_108 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.865243 V → 0.900586 V | 1 µs dip margin -0.539924 V → 0.293291 V (+833214.2 µV) | 12 V/s startup reaching half-rail 80632.814 µs → 82010.950 µs (+1378136.0 ns) | 71 of 91 | now falling decision residual |
| full_bcs_27_120 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.865126 V → 0.900612 V | 1 µs dip margin -0.599922 V → 0.291700 V (+891622.0 µV) | 12 V/s startup reaching half-rail 80632.814 µs → 82010.950 µs (+1378136.0 ns) | 71 of 91 | now falling decision residual |
| full_bcs_27_132 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.865243 V → 0.900643 V | 1 µs dip margin -0.659920 V → 0.290173 V (+950092.2 µV) | 12 V/s startup leaving valid low 80632.686 µs → 82017.875 µs (+1385188.7 ns) | 71 of 91 | now falling decision residual |
| full_bcs_m40_108 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.881833 V → 0.897656 V | 1 µs dip margin -0.539936 V → 0.293888 V (+833824.5 µV) | 12 V/s startup reaching half-rail 81752.995 µs → 82136.166 µs (+383171.3 ns) | 71 of 91 | now falling decision residual |
| full_bcs_m40_120 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.881843 V → 0.897619 V | 1 µs dip margin -0.599936 V → 0.292474 V (+892409.4 µV) | 12 V/s startup reaching half-rail 81752.940 µs → 82135.663 µs (+382723.0 ns) | 71 of 91 | now falling decision residual |
| full_bcs_m40_132 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.881844 V → 0.897660 V | 1 µs dip margin -0.659934 V → 0.290994 V (+950927.2 µV) | 12 V/s startup leaving valid low 81752.970 µs → 82138.134 µs (+385163.9 ns) | 71 of 91 | now falling decision residual |
| full_ff_125_108 | no | 0.90898 to 0.91172 V → 0.98008 to 0.98281 V | n/a → 0.924043 V | maximum pin in the first 80 ms 0.957633 V → 0.014112 V (-943521.1 µV) | 12 V/s startup leaving valid low 75856.789 µs → 81810.960 µs (+5954171.3 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_125_120 | no | 0.90898 to 0.91172 V → 0.98008 to 0.98281 V | n/a → 0.924048 V | maximum pin in the first 80 ms 0.957624 V → 0.014112 V (-943512.0 µV) | 12 V/s startup leaving valid low 75856.786 µs → 81811.346 µs (+5954559.5 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_125_132 | no | 0.90898 to 0.91172 V → 0.98008 to 0.98281 V | n/a → 0.923974 V | maximum pin in the first 80 ms 0.957662 V → 0.014112 V (-943550.0 µV) | 12 V/s startup leaving valid low 75856.787 µs → 81811.509 µs (+5954722.4 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_27_108 | no | 0.96367 to 0.96641 V → 0.98281 to 0.98555 V | 0.862363 V → 0.900473 V | pin held to the step deadline 0.000072 V → 0.985421 V (+985349.7 µV) | 12 V/s startup reaching half-rail 80513.681 µs → 81992.822 µs (+1479141.5 ns) | 71 of 91 | now falling decision residual |
| full_ff_27_120 | no | 0.96367 to 0.96641 V → 0.98281 to 0.98555 V | 0.862286 V → 0.900486 V | pin held to the step deadline 0.000072 V → 0.985421 V (+985349.7 µV) | 12 V/s startup reaching half-rail 80513.681 µs → 81995.037 µs (+1481355.6 ns) | 71 of 91 | now falling decision residual |
| full_ff_27_132 | no | 0.96367 to 0.96641 V → 0.98281 to 0.98555 V | 0.862363 V → 0.900523 V | pin held to the step deadline 0.000072 V → 0.985421 V (+985349.7 µV) | 12 V/s startup reaching half-rail 80513.680 µs → 81990.827 µs (+1477146.5 ns) | 72 of 91 | now falling decision residual |
| full_ff_m40_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880397 V → 0.897538 V | pin held to the step deadline 0.000062 V → 0.985543 V (+985481.2 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 82122.172 µs (+393299.4 ns) | 72 of 91 | now falling decision residual |
| full_ff_m40_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880399 V → 0.897400 V | pin held to the step deadline 0.000062 V → 0.985543 V (+985481.2 µV) | 12 V/s startup leaving valid low 81728.851 µs → 82124.919 µs (+396068.5 ns) | 71 of 91 | now falling decision residual |
| full_ff_m40_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880407 V → 0.897523 V | pin held to the step deadline 0.000062 V → 0.985543 V (+985481.2 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 82122.154 µs (+393282.2 ns) | 71 of 91 | now falling decision residual |
| full_fs_125_108 | no | 0.87344 to 0.87617 V → 0.97734 to 0.98008 V | 0.866970 V → 0.919072 V | maximum pin in the first 80 ms 0.958539 V → 0.040276 V (-918263.1 µV) | 12 V/s startup reaching half-rail 72799.607 µs → 81537.760 µs (+8738153.0 ns) | 74 of 91 | now falling decision residual |
| full_fs_125_120 | no | 0.87344 to 0.87617 V → 0.97734 to 0.98008 V | 0.866946 V → 0.919087 V | maximum pin in the first 80 ms 0.958593 V → 0.040276 V (-918316.9 µV) | 12 V/s startup leaving valid low 72799.212 µs → 81542.055 µs (+8742843.0 ns) | 74 of 91 | now falling decision residual |
| full_fs_125_132 | no | 0.87344 to 0.87617 V → 0.97734 to 0.98008 V | 0.866987 V → 0.919087 V | maximum pin in the first 80 ms 0.958574 V → 0.040276 V (-918298.3 µV) | 12 V/s startup reaching half-rail 72799.609 µs → 81534.289 µs (+8734680.5 ns) | 74 of 91 | now falling decision residual |
| full_fs_27_108 | no | 0.95820 to 0.96094 V → 0.98281 to 0.98555 V | 0.831309 V → 0.894417 V | pin held to the step deadline 0.000073 V → 0.985484 V (+985411.8 µV) | 12 V/s startup reaching half-rail 80029.764 µs → 82010.951 µs (+1981186.5 ns) | 71 of 91 | now falling decision residual |
| full_fs_27_120 | no | 0.95820 to 0.96094 V → 0.98281 to 0.98555 V | 0.831310 V → 0.894304 V | pin held to the step deadline 0.000073 V → 0.985484 V (+985411.8 µV) | 12 V/s startup reaching half-rail 80029.764 µs → 82010.951 µs (+1981186.5 ns) | 71 of 91 | now falling decision residual |
| full_fs_27_132 | no | 0.95820 to 0.96094 V → 0.98281 to 0.98555 V | 0.831403 V → 0.894417 V | pin held to the step deadline 0.000073 V → 0.985484 V (+985411.8 µV) | 12 V/s startup reaching half-rail 80029.403 µs → 82012.132 µs (+1982729.2 ns) | 71 of 91 | now falling decision residual |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.873468 V → 0.894180 V | 0.4 V step maximum pin 0.400095 V → 0.000265 V (-399830.1 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82232.572 µs (+452021.4 ns) | 50 of 91 | now falling decision residual |
| full_fs_m40_120 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.873491 V → 0.894150 V | 0.4 V step maximum pin 0.400095 V → 0.000265 V (-399830.1 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82230.950 µs (+450399.8 ns) | 50 of 91 | now falling decision residual |
| full_fs_m40_132 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.873537 V → 0.894149 V | 0.60 V return pin at the start 0.541867 V → 0.000058 V (-541809.0 µV) | 12 V/s startup reaching half-rail 81780.733 µs → 82232.531 µs (+451797.6 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_hbt_bcs_125_108 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.910682 V | maximum pin in the first 80 ms 0.959184 V → 0.050081 V (-909102.7 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81871.154 µs (+2768407.3 ns) | 74 of 91 | now falling decision residual |
| full_hbt_bcs_125_120 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891731 V → 0.910682 V | maximum pin in the first 80 ms 0.959184 V → 0.050081 V (-909102.8 µV) | 12 V/s startup reaching half-rail 79103.023 µs → 81869.114 µs (+2766090.7 ns) | 74 of 91 | now falling decision residual |
| full_hbt_bcs_125_132 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.910682 V | maximum pin in the first 80 ms 0.959293 V → 0.050081 V (-909212.3 µV) | 12 V/s startup leaving valid low 79102.952 µs → 81872.792 µs (+2769839.9 ns) | 74 of 91 | now falling decision residual |
| full_hbt_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880128 V → 0.898690 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82140.951 µs (+574480.6 ns) | 71 of 91 | now falling decision residual |
| full_hbt_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880123 V → 0.898690 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82140.951 µs (+574480.6 ns) | 71 of 91 | now falling decision residual |
| full_hbt_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880129 V → 0.898737 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 82144.284 µs (+577812.2 ns) | 70 of 91 | now falling decision residual |
| full_hbt_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894283 V → 0.898602 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82252.087 µs (+209672.2 ns) | 53 of 91 | now falling decision residual |
| full_hbt_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.898620 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82252.087 µs (+209672.3 ns) | 53 of 91 | now falling decision residual |
| full_hbt_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.898740 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82244.283 µs (+202743.1 ns) | 51 of 91 | now falling decision residual |
| full_hbt_wcs_125_108 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.910682 V | maximum pin in the first 80 ms 0.959184 V → 0.050081 V (-909102.7 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81871.154 µs (+2768407.3 ns) | 74 of 91 | now falling decision residual |
| full_hbt_wcs_125_120 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891731 V → 0.910682 V | maximum pin in the first 80 ms 0.959184 V → 0.050081 V (-909102.8 µV) | 12 V/s startup reaching half-rail 79103.023 µs → 81869.114 µs (+2766090.7 ns) | 74 of 91 | now falling decision residual |
| full_hbt_wcs_125_132 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.910682 V | maximum pin in the first 80 ms 0.959293 V → 0.050081 V (-909212.3 µV) | 12 V/s startup leaving valid low 79102.952 µs → 81872.792 µs (+2769839.9 ns) | 74 of 91 | now falling decision residual |
| full_hbt_wcs_27_108 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880128 V → 0.898690 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82140.951 µs (+574480.6 ns) | 71 of 91 | now falling decision residual |
| full_hbt_wcs_27_120 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880123 V → 0.898690 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82140.951 µs (+574480.6 ns) | 71 of 91 | now falling decision residual |
| full_hbt_wcs_27_132 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880129 V → 0.898737 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 82144.284 µs (+577812.2 ns) | 70 of 91 | now falling decision residual |
| full_hbt_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894283 V → 0.898602 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82252.087 µs (+209672.2 ns) | 53 of 91 | now falling decision residual |
| full_hbt_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.898620 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82252.087 µs (+209672.3 ns) | 53 of 91 | now falling decision residual |
| full_hbt_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.898740 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82244.283 µs (+202743.1 ns) | 51 of 91 | now falling decision residual |
| full_res_bcs_125_108 | no | 0.95000 to 0.95273 V → 0.98281 to 0.98555 V | 0.891674 V → 0.910463 V | maximum pin in the first 80 ms 0.959325 V → 0.050071 V (-909253.9 µV) | 12 V/s startup leaving valid low 79344.948 µs → 81911.221 µs (+2566273.2 ns) | 74 of 87 | now falling decision residual |
| full_res_bcs_125_120 | no | 0.95000 to 0.95273 V → 0.98281 to 0.98555 V | 0.891687 V → 0.910469 V | maximum pin in the first 80 ms 0.959181 V → 0.050071 V (-909110.4 µV) | 12 V/s startup leaving valid low 79344.948 µs → 81911.811 µs (+2566863.7 ns) | 74 of 87 | now falling decision residual |
| full_res_bcs_125_132 | no | 0.95000 to 0.95273 V → 0.98281 to 0.98555 V | 0.891673 V → 0.910466 V | 1 µs dip margin -0.659896 V → 0.285533 V (+945429.1 µV) | 12 V/s startup leaving valid low 79345.002 µs → 81912.747 µs (+2567745.0 ns) | 74 of 87 | now falling decision residual |
| full_res_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.881815 V → 0.899031 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81612.520 µs → 82160.951 µs (+548430.6 ns) | 71 of 87 | now falling decision residual |
| full_res_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.881685 V → 0.899083 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81612.520 µs → 82160.951 µs (+548430.6 ns) | 71 of 87 | now falling decision residual |
| full_res_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.881816 V → 0.899098 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81612.521 µs → 82164.284 µs (+551763.0 ns) | 71 of 87 | now falling decision residual |
| full_res_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894733 V → 0.898843 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82055.217 µs → 82260.950 µs (+205733.2 ns) | 53 of 87 | now falling decision residual |
| full_res_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894778 V → 0.898858 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82054.363 µs → 82260.950 µs (+206586.3 ns) | 54 of 91 | now falling decision residual |
| full_res_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894780 V → 0.898858 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82054.196 µs → 82265.904 µs (+211708.3 ns) | 53 of 87 | now falling decision residual |
| full_res_wcs_125_108 | no | 0.94453 to 0.94727 V → 0.98008 to 0.98281 V | 0.891752 V → 0.910939 V | pin held to the step deadline 0.946543 V → 0.000047 V (-946495.9 µV) | 12 V/s startup leaving valid low 78863.631 µs → 81837.381 µs (+2973750.2 ns) | 74 of 91 | now falling decision residual |
| full_res_wcs_125_120 | no | 0.94453 to 0.94727 V → 0.98008 to 0.98281 V | 0.891752 V → 0.910939 V | pin held to the step deadline 0.946543 V → 0.000047 V (-946495.9 µV) | 12 V/s startup reaching half-rail 78863.832 µs → 81833.559 µs (+2969726.7 ns) | 73 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_125_132 | no | 0.94453 to 0.94727 V → 0.98008 to 0.98281 V | 0.891745 V → 0.910935 V | pin held to the step deadline 0.946543 V → 0.000047 V (-946495.9 µV) | 12 V/s startup reaching half-rail 78863.868 µs → 81838.869 µs (+2975001.3 ns) | 73 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_27_108 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.878554 V → 0.898452 V | pin at the step deadline 0.399865 V → 0.000233 V (-399631.3 µV) | 12 V/s startup reaching half-rail 81522.580 µs → 82125.619 µs (+603039.4 ns) | 71 of 91 | now falling decision residual |
| full_res_wcs_27_120 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.878554 V → 0.898399 V | 0.60 V fault minimum pin 0.580579 V → 0.000064 V (-580515.5 µV) | 12 V/s startup reaching half-rail 81522.580 µs → 82124.818 µs (+602237.9 ns) | 70 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_27_132 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.878552 V → 0.898420 V | 0.60 V return pin at the start 0.599958 V → 0.000064 V (-599894.0 µV) | 12 V/s startup leaving valid low 81522.551 µs → 82130.254 µs (+607702.8 ns) | 70 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893799 V → 0.898483 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82031.235 µs → 82240.941 µs (+209706.4 ns) | 54 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893816 V → 0.898483 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82030.405 µs → 82240.941 µs (+210536.1 ns) | 51 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893828 V → 0.898483 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82030.097 µs → 82241.040 µs (+210942.8 ns) | 51 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_sf_125_108 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.896683 V → 0.905585 V | pin held to the step deadline 0.000096 V → 0.984974 V (+984877.8 µV) | 12 V/s startup reaching half-rail 80940.885 µs → 81966.929 µs (+1026044.6 ns) | 74 of 87 | now falling decision residual |
| full_sf_125_120 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.896606 V → 0.905564 V | pin held to the step deadline 0.000096 V → 0.984974 V (+984877.8 µV) | 12 V/s startup reaching half-rail 80940.885 µs → 81966.929 µs (+1026044.6 ns) | 74 of 87 | now falling decision residual |
| full_sf_125_132 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.896699 V → 0.905572 V | pin held to the step deadline 0.000096 V → 0.984974 V (+984877.8 µV) | 12 V/s startup reaching half-rail 80940.882 µs → 81973.426 µs (+1032543.8 ns) | 74 of 87 | now falling decision residual |
| full_sf_27_108 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.893710 V → 0.898980 V | 1 µs dip margin -0.539916 V → 0.292701 V (+832617.3 µV) | 12 V/s startup reaching half-rail 81851.589 µs → 82164.832 µs (+313242.3 ns) | 71 of 87 | now falling decision residual |
| full_sf_27_120 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.893706 V → 0.898963 V | 1 µs dip margin -0.599908 V → 0.291121 V (+891028.9 µV) | 12 V/s startup reaching half-rail 81851.568 µs → 82164.832 µs (+313263.3 ns) | 71 of 87 | now falling decision residual |
| full_sf_27_132 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.893708 V → 0.898963 V | 1 µs dip margin -0.659779 V → 0.289256 V (+949035.3 µV) | 12 V/s startup leaving valid low 81851.582 µs → 82166.844 µs (+315262.4 ns) | 71 of 87 | now falling decision residual |
| full_sf_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.897401 V → 0.898858 V | pin held to the step deadline 0.985547 V → 0.000033 V (-985514.0 µV) | 12 V/s startup reaching half-rail 82067.128 µs → 82255.638 µs (+188510.7 ns) | 51 of 91 | now falling decision residual |
| full_sf_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.897401 V → 0.898862 V | pin held to the step deadline 0.985547 V → 0.000033 V (-985514.0 µV) | 12 V/s startup leaving valid low 82058.782 µs → 82260.314 µs (+201532.3 ns) | 51 of 91 | now falling decision residual |
| full_sf_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.897337 V → 0.898850 V | pin held to the step deadline 0.985547 V → 0.000033 V (-985514.0 µV) | 12 V/s startup leaving valid low 82059.266 µs → 82261.006 µs (+201739.6 ns) | 50 of 87 | now falling decision residual |
| full_ss_125_108 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.881058 V → 0.904077 V | pin held to the step deadline 0.000100 V → 0.985276 V (+985176.1 µV) | 12 V/s startup reaching half-rail 80826.685 µs → 82068.852 µs (+1242167.5 ns) | 72 of 87 | now falling decision residual |
| full_ss_125_120 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.881061 V → 0.904085 V | pin held to the step deadline 0.000100 V → 0.985276 V (+985176.1 µV) | 12 V/s startup reaching half-rail 80826.685 µs → 82068.852 µs (+1242167.5 ns) | 72 of 87 | now falling decision residual |
| full_ss_125_132 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.881073 V → 0.904107 V | pin held to the step deadline 0.000100 V → 0.985276 V (+985176.1 µV) | 12 V/s startup reaching half-rail 80826.668 µs → 82064.286 µs (+1237617.7 ns) | 72 of 87 | now falling decision residual |
| full_ss_27_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893683 V → 0.899563 V | pin held to the step deadline 0.985546 V → 0.000039 V (-985506.8 µV) | 12 V/s startup reaching half-rail 82018.669 µs → 82290.944 µs (+272274.7 ns) | 68 of 87 | now falling decision residual |
| full_ss_27_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893683 V → 0.899532 V | pin held to the step deadline 0.985546 V → 0.000039 V (-985506.8 µV) | 12 V/s startup reaching half-rail 82018.669 µs → 82290.944 µs (+272274.7 ns) | 68 of 87 | now falling decision residual |
| full_ss_27_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893683 V → 0.899532 V | pin held to the step deadline 0.985546 V → 0.000039 V (-985506.8 µV) | 12 V/s startup reaching half-rail 82018.639 µs → 82284.284 µs (+265644.8 ns) | 50 of 87 | now falling decision residual |
| full_ss_m40_108 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899257 V → 0.900262 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82240.372 µs → 82378.141 µs (+137769.6 ns) | 52 of 91 | now falling decision residual |
| full_ss_m40_120 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899323 V → 0.900273 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82240.372 µs → 82378.141 µs (+137769.6 ns) | 50 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_ss_m40_132 | no | n/a → 0.98828 to 0.99102 V | 0.899323 V → 0.900300 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82241.598 µs → 82373.173 µs (+131574.4 ns) | 47 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual; now rising midpoint; now rising bracket, high end; now pin at the high search hold; now rising bracket, low end |
| full_tt_125_108 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.910682 V | maximum pin in the first 80 ms 0.959184 V → 0.050081 V (-909102.7 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81871.154 µs (+2768407.3 ns) | 74 of 91 | now falling decision residual |
| full_tt_125_120 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891731 V → 0.910682 V | maximum pin in the first 80 ms 0.959184 V → 0.050081 V (-909102.8 µV) | 12 V/s startup reaching half-rail 79103.023 µs → 81869.114 µs (+2766090.7 ns) | 74 of 91 | now falling decision residual |
| full_tt_125_132 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.910682 V | maximum pin in the first 80 ms 0.959293 V → 0.050081 V (-909212.3 µV) | 12 V/s startup leaving valid low 79102.952 µs → 81872.792 µs (+2769839.9 ns) | 74 of 91 | now falling decision residual |
| full_tt_27_108 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880128 V → 0.898690 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82140.951 µs (+574480.6 ns) | 71 of 91 | now falling decision residual |
| full_tt_27_120 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880123 V → 0.898690 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82140.951 µs (+574480.6 ns) | 71 of 91 | now falling decision residual |
| full_tt_27_132 | no | 0.97734 to 0.98008 V → 0.98555 to 0.98828 V | 0.880129 V → 0.898737 V | pin held to the step deadline 0.980065 V → 0.000037 V (-980028.6 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 82144.284 µs (+577812.2 ns) | 70 of 91 | now falling decision residual |
| full_tt_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894283 V → 0.898602 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82252.087 µs (+209672.2 ns) | 53 of 91 | now falling decision residual |
| full_tt_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.898620 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82252.087 µs (+209672.3 ns) | 53 of 91 | now falling decision residual |
| full_tt_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.898740 V | pin held to the step deadline 0.985547 V → 0.000032 V (-985514.8 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82244.283 µs (+202743.1 ns) | 51 of 91 | now falling decision residual |
| full_wcs_125_108 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.879643 V → 0.903847 V | pin at the step deadline 0.398991 V → 0.000245 V (-398745.9 µV) | 12 V/s startup reaching half-rail 80722.407 µs → 82036.735 µs (+1314328.7 ns) | 72 of 91 | now falling decision residual |
| full_wcs_125_120 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.879643 V → 0.903868 V | 0.60 V fault minimum pin 0.561790 V → 0.000083 V (-561707.5 µV) | 12 V/s startup reaching half-rail 80722.407 µs → 82036.735 µs (+1314328.7 ns) | 71 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_125_132 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.879643 V → 0.903864 V | 0.60 V return pin at the start 0.599044 V → 0.000083 V (-598960.7 µV) | 12 V/s startup reaching half-rail 80722.404 µs → 82034.286 µs (+1311882.0 ns) | 71 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_27_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893098 V → 0.899167 V | pin held to the step deadline 0.985546 V → 0.000039 V (-985506.8 µV) | 12 V/s startup reaching half-rail 81998.625 µs → 82270.951 µs (+272325.8 ns) | 64 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_27_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.892973 V → 0.899156 V | pin held to the step deadline 0.985546 V → 0.000039 V (-985506.8 µV) | 12 V/s startup reaching half-rail 81997.969 µs → 82270.951 µs (+272982.5 ns) | 64 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_27_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893098 V → 0.899218 V | pin held to the step deadline 0.985546 V → 0.000039 V (-985506.8 µV) | 12 V/s startup reaching half-rail 81996.034 µs → 82272.957 µs (+276923.4 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_m40_108 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899064 V → 0.900161 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82222.879 µs → 82361.116 µs (+138237.1 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_m40_120 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899074 V → 0.900108 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82223.298 µs → 82360.940 µs (+137642.2 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_m40_132 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899067 V → 0.900103 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82229.583 µs → 82362.293 µs (+132709.9 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |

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
| Bisected rising trip, 0.92 to 1.06 V | 99 | 0 | 0 | 0 |
| Rising trip, 100 µs paused startup | 99 | 0 | 0 | 0 |
| Rising trip, 10 µs paused startup | 99 | 0 | 0 | 0 |
| Row 3, one release and one assertion on the quasi-static sweep | 99 | 0 | 0 | 0 |
| Paired hysteresis, 50 to 150 mV | 99 | 0 | 0 | 0 |
| 4a, high through the 1 µs dip and 10 µs recovery | 99 | 0 | 0 | 0 |
| 4b, 3 µs fault at 0.60 V | 99 | 0 | 0 | 0 |
| 4b, 3 µs fault at falling trip − 50 mV | 99 | 0 | 0 | 0 |
| 4c, step to 0.4 V | 99 | 0 | 0 | 0 |
| 4c, cold 100 µs ramp | 99 | 0 | 0 | 0 |
| 4c, cold 10 µs ramp | 99 | 0 | 0 | 0 |
| Released high without pull-up | 99 | 0 | 0 | 0 |
| 4d, 12 V/s startup | 0 | 0 | 99 | 0 |
| 4d, return from 0.60 V | 0 | 99 | 0 | 0 |
| 4d, return from trip − 50 mV | 0 | 99 | 0 | 0 |
| 4d, 12 V/s recovery from 0.4 V | 99 | 0 | 0 | 0 |
| 4d, 100 µs paused startup | 0 | 61 | 38 | 0 |
| 4d, 10 µs paused startup | 0 | 99 | 0 | 0 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89860 | 88.31 | n/a | 0.899 | 5.497 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89862 | 88.29 | n/a | 0.899 | 6.361 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89874 | 88.17 | n/a | 0.899 | 7.245 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89869 | 88.22 | n/a | 0.899 | 5.625 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89869 | 88.22 | n/a | 0.899 | 6.454 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89874 | 88.18 | n/a | 0.899 | 7.308 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 9.096 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 10.105 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 11.160 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ss_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90026 | 89.39 | n/a | 0.900 | 5.267 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90027 | 89.38 | n/a | 0.900 | 6.123 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90030 | 89.35 | n/a | 0.900 | 6.997 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89956 | 87.35 | n/a | 0.900 | 5.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89953 | 87.38 | n/a | 0.900 | 6.135 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89953 | 87.38 | n/a | 0.900 | 6.967 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_108 | 0.98281 to 0.98555 | 0.98418 | 0.90408 | 80.10 | n/a | 0.904 | 6.168 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.90408 | 80.09 | n/a | 0.904 | 6.971 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_132 | 0.98281 to 0.98555 | 0.98418 | 0.90411 | 80.07 | n/a | 0.904 | 7.797 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89754 | 86.64 | n/a | 0.898 | 5.740 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89740 | 86.78 | n/a | 0.897 | 6.626 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89752 | 86.66 | n/a | 0.898 | 7.543 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.90047 | 83.71 | n/a | 0.900 | 6.180 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.90049 | 83.69 | n/a | 0.900 | 7.068 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.90052 | 83.66 | n/a | 0.901 | 8.001 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.92404 | 57.40 | n/a | 0.924 | 17.566 | 0.000 / 1.296 | 2 / 2 | yes |
| full_ff_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.92405 | 57.40 | n/a | 0.924 | 19.382 | 0.000 / 1.296 | 2 / 2 | yes |
| full_ff_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.92397 | 57.47 | n/a | 0.924 | 21.572 | 0.000 / 1.296 | 2 / 2 | yes |
| full_sf_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89886 | 88.06 | n/a | 0.899 | 5.384 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89886 | 88.05 | n/a | 0.899 | 6.243 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89885 | 88.06 | n/a | 0.899 | 7.122 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89898 | 87.93 | n/a | 0.899 | 5.463 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89896 | 87.95 | n/a | 0.899 | 6.282 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89896 | 87.95 | n/a | 0.899 | 7.123 | 0.000 / 1.300 | 2 / 2 | yes |
| full_sf_125_108 | 0.98281 to 0.98555 | 0.98418 | 0.90559 | 78.59 | n/a | 0.906 | 7.339 | 0.000 / 1.299 | 2 / 2 | yes |
| full_sf_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.90556 | 78.62 | n/a | 0.906 | 8.239 | 0.000 / 1.299 | 2 / 2 | yes |
| full_sf_125_132 | 0.98281 to 0.98555 | 0.98418 | 0.90557 | 78.61 | n/a | 0.906 | 9.181 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89418 | 92.73 | n/a | 0.894 | 5.608 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89415 | 92.76 | n/a | 0.894 | 6.480 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89415 | 92.77 | n/a | 0.894 | 7.376 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89442 | 89.76 | n/a | 0.894 | 5.830 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 6.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89442 | 89.76 | n/a | 0.894 | 7.557 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_108 | 0.97734 to 0.98008 | 0.97871 | 0.91907 | 59.64 | n/a | 0.919 | 11.868 | 0.000 / 1.298 | 2 / 2 | yes |
| full_fs_125_120 | 0.97734 to 0.98008 | 0.97871 | 0.91909 | 59.62 | n/a | 0.919 | 13.061 | 0.000 / 1.298 | 2 / 2 | yes |
| full_fs_125_132 | 0.97734 to 0.98008 | 0.97871 | 0.91909 | 59.62 | n/a | 0.919 | 14.308 | 0.000 / 1.298 | 2 / 2 | yes |
| full_res_bcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89884 | 88.07 | n/a | 0.899 | 6.035 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89886 | 88.06 | n/a | 0.899 | 6.982 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89886 | 88.06 | n/a | 0.899 | 7.950 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89903 | 87.88 | n/a | 0.899 | 6.164 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89908 | 87.83 | n/a | 0.899 | 7.070 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89910 | 87.82 | n/a | 0.899 | 8.005 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_108 | 0.98281 to 0.98555 | 0.98418 | 0.91046 | 73.72 | n/a | 0.910 | 9.634 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.91047 | 73.71 | n/a | 0.910 | 10.714 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_bcs_125_132 | 0.98281 to 0.98555 | 0.98418 | 0.91047 | 73.71 | n/a | 0.910 | 11.839 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89848 | 88.43 | n/a | 0.898 | 5.051 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89848 | 88.43 | n/a | 0.898 | 5.847 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89848 | 88.43 | n/a | 0.898 | 6.662 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89845 | 85.73 | n/a | 0.898 | 5.179 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89840 | 85.78 | n/a | 0.898 | 5.944 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89842 | 85.76 | n/a | 0.898 | 6.732 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.91094 | 70.51 | n/a | 0.911 | 8.651 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.91094 | 70.51 | n/a | 0.911 | 9.602 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.91093 | 70.51 | n/a | 0.911 | 10.599 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89860 | 88.31 | n/a | 0.899 | 5.497 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89862 | 88.29 | n/a | 0.899 | 6.361 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89874 | 88.17 | n/a | 0.899 | 7.245 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89869 | 88.22 | n/a | 0.899 | 5.625 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89869 | 88.22 | n/a | 0.899 | 6.454 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89874 | 88.18 | n/a | 0.899 | 7.308 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 9.096 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 10.105 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 11.160 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89860 | 88.31 | n/a | 0.899 | 5.497 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89862 | 88.29 | n/a | 0.899 | 6.361 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89874 | 88.17 | n/a | 0.899 | 7.245 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89869 | 88.22 | n/a | 0.899 | 5.625 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89869 | 88.22 | n/a | 0.899 | 6.454 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89874 | 88.18 | n/a | 0.899 | 7.308 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 9.096 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 10.105 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.91068 | 70.76 | n/a | 0.911 | 11.160 | 0.000 / 1.299 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89766 | 89.26 | n/a | 0.898 | 6.300 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89762 | 89.29 | n/a | 0.898 | 7.269 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89766 | 89.25 | n/a | 0.898 | 8.271 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.90059 | 83.59 | n/a | 0.901 | 6.740 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.90061 | 83.57 | n/a | 0.901 | 7.706 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.90064 | 83.54 | n/a | 0.901 | 8.719 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.92274 | 58.71 | n/a | 0.923 | 18.100 | 0.000 / 1.296 | 2 / 2 | yes |
| full_bcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.92274 | 58.71 | n/a | 0.923 | 19.958 | 0.000 / 1.296 | 2 / 2 | yes |
| full_bcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.92285 | 58.59 | n/a | 0.923 | 22.144 | 0.000 / 1.296 | 2 / 2 | yes |
| full_wcs_m40_108 | 0.98828 to 0.99102 | 0.98965 | 0.90016 | 89.49 | n/a | 0.900 | 4.840 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.90011 | 89.54 | n/a | 0.900 | 5.628 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_132 | 0.98828 to 0.99102 | 0.98965 | 0.90010 | 89.55 | n/a | 0.900 | 6.433 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89917 | 87.75 | n/a | 0.899 | 4.896 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89916 | 87.76 | n/a | 0.899 | 5.644 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89922 | 87.70 | n/a | 0.899 | 6.410 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_108 | 0.98281 to 0.98555 | 0.98418 | 0.90385 | 80.33 | n/a | 0.904 | 5.739 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.90387 | 80.31 | n/a | 0.904 | 6.482 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_132 | 0.98281 to 0.98555 | 0.98418 | 0.90386 | 80.32 | n/a | 0.904 | 7.248 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98724 | -0.33 | yes | 0.987 | 6.717 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98613 | 0.78 | yes | 0.986 | 6.826 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98437 | -0.19 | yes | 0.984 | 10.477 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_ss_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.98880 | 0.85 | yes | 0.989 | 6.478 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ss_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98775 | -0.83 | yes | 0.988 | 6.507 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ss_125_120 | 0.98555 to 0.98828 | 0.98691 | 0.98576 | 1.16 | yes | 0.986 | 7.357 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98579 | 1.13 | yes | 0.986 | 6.983 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.98462 | -0.44 | yes | 0.985 | 7.440 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98353 | 0.65 | yes | 0.983 | 19.713 | 0.000 / 1.296 | 2 / 2 | yes |
| nohys_sf_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98736 | -0.45 | yes | 0.987 | 6.598 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_sf_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98628 | 0.63 | yes | 0.986 | 6.654 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_sf_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98473 | -0.55 | yes | 0.985 | 8.621 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_fs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98708 | -0.16 | yes | 0.987 | 6.837 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.98492 | -0.74 | yes | 0.985 | 7.052 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.98193 | -0.49 | yes | 0.982 | 13.419 | 0.000 / 1.298 | 2 / 2 | yes |
| nohys_res_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98748 | -0.56 | yes | 0.987 | 7.383 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98639 | 0.52 | yes | 0.986 | 7.490 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98481 | -0.63 | yes | 0.985 | 11.134 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_res_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98712 | -0.20 | yes | 0.987 | 6.166 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98592 | 1.00 | yes | 0.986 | 6.278 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98396 | 0.22 | yes | 0.984 | 9.935 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_hbt_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98724 | -0.33 | yes | 0.987 | 6.717 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98613 | 0.78 | yes | 0.986 | 6.826 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98437 | -0.19 | yes | 0.984 | 10.477 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_hbt_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98724 | -0.33 | yes | 0.987 | 6.717 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98613 | 0.78 | yes | 0.986 | 6.826 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98437 | -0.19 | yes | 0.984 | 10.477 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98593 | 0.99 | yes | 0.986 | 7.672 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_bcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.98488 | -0.70 | yes | 0.985 | 8.125 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_bcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98397 | 0.21 | yes | 0.984 | 20.336 | 0.000 / 1.296 | 2 / 2 | yes |
| nohys_wcs_m40_120 | 0.98828 to 0.99102 | 0.98965 | 0.98863 | 1.02 | yes | 0.989 | 5.946 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98759 | -0.68 | yes | 0.988 | 5.977 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_wcs_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.98538 | -1.20 | yes | 0.985 | 6.829 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_108 | 0.60000 | 0.00031 | 0.292 | yes |
| full_tt_m40_120 | 0.60000 | 0.00033 | 0.290 | yes |
| full_tt_m40_132 | 0.60000 | 0.00004 | 0.289 | yes |
| full_tt_27_108 | 0.59995 | 0.00043 | 0.292 | yes |
| full_tt_27_120 | 0.59995 | 0.00045 | 0.290 | yes |
| full_tt_27_132 | 0.59995 | 0.00027 | 0.288 | yes |
| full_tt_125_108 | 0.59751 | 0.00066 | 0.289 | yes |
| full_tt_125_120 | 0.59751 | 0.00068 | 0.287 | yes |
| full_tt_125_132 | 0.59751 | 0.00066 | 0.286 | yes |
| full_ss_m40_108 | 0.60000 | 0.00030 | 0.290 | yes |
| full_ss_m40_120 | 0.60000 | 0.00032 | 0.287 | yes |
| full_ss_m40_132 | 0.60000 | 0.00016 | 0.285 | yes |
| full_ss_27_108 | 0.59999 | 0.00043 | 0.289 | yes |
| full_ss_27_120 | 0.59999 | 0.00046 | 0.287 | yes |
| full_ss_27_132 | 0.59999 | 0.00039 | 0.285 | yes |
| full_ss_125_108 | 0.59944 | 0.00069 | 0.289 | yes |
| full_ss_125_120 | 0.59945 | 0.00071 | 0.287 | yes |
| full_ss_125_132 | 0.59945 | 0.00073 | 0.285 | yes |
| full_ff_m40_108 | 0.59999 | 0.00031 | 0.294 | yes |
| full_ff_m40_120 | 0.59999 | 0.00032 | 0.292 | yes |
| full_ff_m40_132 | 0.59999 | 0.00008 | 0.291 | yes |
| full_ff_27_108 | 0.59978 | 0.00042 | 0.293 | yes |
| full_ff_27_120 | 0.59978 | 0.00044 | 0.292 | yes |
| full_ff_27_132 | 0.59978 | 0.00020 | 0.290 | yes |
| full_ff_125_108 | 0.59277 | 0.00062 | 0.286 | yes |
| full_ff_125_120 | 0.59278 | 0.00064 | 0.285 | yes |
| full_ff_125_132 | 0.59279 | 0.00059 | 0.283 | yes |
| full_sf_m40_108 | 0.60000 | 0.00034 | 0.293 | yes |
| full_sf_m40_120 | 0.60000 | 0.00036 | 0.292 | yes |
| full_sf_m40_132 | 0.60000 | 0.00019 | 0.290 | yes |
| full_sf_27_108 | 0.59999 | 0.00047 | 0.293 | yes |
| full_sf_27_120 | 0.59999 | 0.00048 | 0.291 | yes |
| full_sf_27_132 | 0.59999 | 0.00044 | 0.289 | yes |
| full_sf_125_108 | 0.59903 | 0.00070 | 0.292 | yes |
| full_sf_125_120 | 0.59904 | 0.00072 | 0.290 | yes |
| full_sf_125_132 | 0.59904 | 0.00073 | 0.288 | yes |
| full_fs_m40_108 | 0.60000 | 0.00028 | 0.291 | yes |
| full_fs_m40_120 | 0.60000 | 0.00030 | 0.289 | yes |
| full_fs_m40_132 | 0.60000 | 0.00007 | 0.287 | yes |
| full_fs_27_108 | 0.59986 | 0.00040 | 0.291 | yes |
| full_fs_27_120 | 0.59986 | 0.00042 | 0.289 | yes |
| full_fs_27_132 | 0.59986 | 0.00020 | 0.286 | yes |
| full_fs_125_108 | 0.59472 | 0.00062 | 0.286 | yes |
| full_fs_125_120 | 0.59472 | 0.00064 | 0.284 | yes |
| full_fs_125_132 | 0.59472 | 0.00050 | 0.282 | yes |
| full_res_bcs_m40_108 | 0.60000 | 0.00028 | 0.292 | yes |
| full_res_bcs_m40_120 | 0.60000 | 0.00031 | 0.290 | yes |
| full_res_bcs_m40_132 | 0.60000 | 0.00007 | 0.289 | yes |
| full_res_bcs_27_108 | 0.59995 | 0.00041 | 0.292 | yes |
| full_res_bcs_27_120 | 0.59995 | 0.00044 | 0.290 | yes |
| full_res_bcs_27_132 | 0.59995 | 0.00024 | 0.288 | yes |
| full_res_bcs_125_108 | 0.59748 | 0.00066 | 0.289 | yes |
| full_res_bcs_125_120 | 0.59749 | 0.00068 | 0.287 | yes |
| full_res_bcs_125_132 | 0.59750 | 0.00054 | 0.286 | yes |
| full_res_wcs_m40_108 | 0.60000 | 0.00032 | 0.292 | yes |
| full_res_wcs_m40_120 | 0.60000 | 0.00033 | 0.291 | yes |
| full_res_wcs_m40_132 | 0.60000 | 0.00027 | 0.289 | yes |
| full_res_wcs_27_108 | 0.59995 | 0.00043 | 0.292 | yes |
| full_res_wcs_27_120 | 0.59995 | 0.00044 | 0.290 | yes |
| full_res_wcs_27_132 | 0.59995 | 0.00043 | 0.288 | yes |
| full_res_wcs_125_108 | 0.59751 | 0.00064 | 0.290 | yes |
| full_res_wcs_125_120 | 0.59751 | 0.00066 | 0.287 | yes |
| full_res_wcs_125_132 | 0.59752 | 0.00067 | 0.286 | yes |
| full_hbt_bcs_m40_108 | 0.60000 | 0.00031 | 0.292 | yes |
| full_hbt_bcs_m40_120 | 0.60000 | 0.00033 | 0.290 | yes |
| full_hbt_bcs_m40_132 | 0.60000 | 0.00004 | 0.289 | yes |
| full_hbt_bcs_27_108 | 0.59995 | 0.00043 | 0.292 | yes |
| full_hbt_bcs_27_120 | 0.59995 | 0.00045 | 0.290 | yes |
| full_hbt_bcs_27_132 | 0.59995 | 0.00027 | 0.288 | yes |
| full_hbt_bcs_125_108 | 0.59751 | 0.00066 | 0.289 | yes |
| full_hbt_bcs_125_120 | 0.59751 | 0.00068 | 0.287 | yes |
| full_hbt_bcs_125_132 | 0.59751 | 0.00066 | 0.286 | yes |
| full_hbt_wcs_m40_108 | 0.60000 | 0.00031 | 0.292 | yes |
| full_hbt_wcs_m40_120 | 0.60000 | 0.00033 | 0.290 | yes |
| full_hbt_wcs_m40_132 | 0.60000 | 0.00004 | 0.289 | yes |
| full_hbt_wcs_27_108 | 0.59995 | 0.00043 | 0.292 | yes |
| full_hbt_wcs_27_120 | 0.59995 | 0.00045 | 0.290 | yes |
| full_hbt_wcs_27_132 | 0.59995 | 0.00027 | 0.288 | yes |
| full_hbt_wcs_125_108 | 0.59751 | 0.00066 | 0.289 | yes |
| full_hbt_wcs_125_120 | 0.59751 | 0.00068 | 0.287 | yes |
| full_hbt_wcs_125_132 | 0.59751 | 0.00066 | 0.286 | yes |
| full_bcs_m40_108 | 0.59999 | 0.00030 | 0.294 | yes |
| full_bcs_m40_120 | 0.59999 | 0.00032 | 0.292 | yes |
| full_bcs_m40_132 | 0.59999 | 0.00006 | 0.291 | yes |
| full_bcs_27_108 | 0.59978 | 0.00042 | 0.293 | yes |
| full_bcs_27_120 | 0.59978 | 0.00044 | 0.292 | yes |
| full_bcs_27_132 | 0.59978 | 0.00023 | 0.290 | yes |
| full_bcs_125_108 | 0.59262 | 0.00063 | 0.286 | yes |
| full_bcs_125_120 | 0.59267 | 0.00065 | 0.284 | yes |
| full_bcs_125_132 | 0.59269 | 0.00057 | 0.283 | yes |
| full_wcs_m40_108 | 0.60000 | 0.00032 | 0.290 | yes |
| full_wcs_m40_120 | 0.60000 | 0.00034 | 0.287 | yes |
| full_wcs_m40_132 | 0.60000 | 0.00032 | 0.285 | yes |
| full_wcs_27_108 | 0.59999 | 0.00044 | 0.289 | yes |
| full_wcs_27_120 | 0.59999 | 0.00046 | 0.287 | yes |
| full_wcs_27_132 | 0.59999 | 0.00047 | 0.285 | yes |
| full_wcs_125_108 | 0.59945 | 0.00068 | 0.289 | yes |
| full_wcs_125_120 | 0.59945 | 0.00070 | 0.287 | yes |
| full_wcs_125_132 | 0.59945 | 0.00071 | 0.285 | yes |
| nocap_tt_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_tt_27_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_tt_125_120 | 0.00005 | 0.00003 | -0.600 | no |
| nocap_ss_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_ss_27_120 | 0.00004 | 0.00001 | -0.600 | no |
| nocap_ss_125_120 | 0.00005 | 0.00002 | -0.600 | no |
| nocap_ff_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_ff_27_120 | 0.00004 | 0.00002 | -0.600 | no |
| nocap_ff_125_120 | 0.00005 | 0.00003 | -0.600 | no |
| nocap_sf_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_sf_27_120 | 0.00004 | 0.00001 | -0.600 | no |
| nocap_sf_125_120 | 0.00005 | 0.00003 | -0.600 | no |
| nocap_fs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_fs_27_120 | 0.00004 | 0.00001 | -0.600 | no |
| nocap_fs_125_120 | 0.00005 | 0.00003 | -0.600 | no |
| nocap_res_bcs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_res_bcs_27_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_res_bcs_125_120 | 0.00005 | 0.00002 | -0.600 | no |
| nocap_res_wcs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_res_wcs_27_120 | 0.00003 | 0.00002 | -0.600 | no |
| nocap_res_wcs_125_120 | 0.00005 | 0.00004 | -0.600 | no |
| nocap_hbt_bcs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_hbt_bcs_27_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_hbt_bcs_125_120 | 0.00005 | 0.00003 | -0.600 | no |
| nocap_hbt_wcs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_hbt_wcs_27_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_hbt_wcs_125_120 | 0.00005 | 0.00003 | -0.600 | no |
| nocap_bcs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_bcs_27_120 | 0.00004 | 0.00001 | -0.600 | no |
| nocap_bcs_125_120 | 0.00005 | 0.00002 | -0.600 | no |
| nocap_wcs_m40_120 | 0.00003 | 0.00001 | -0.600 | no |
| nocap_wcs_27_120 | 0.00004 | 0.00002 | -0.600 | no |
| nocap_wcs_125_120 | 0.00005 | 0.00003 | -0.600 | no |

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
| full_hbt_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_hbt_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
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
| full_tt_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.622 | 1.562 | no | yes |
| full_tt_m40_108 | trip − 50 mV | 0.84860 | 0.00004 | 1.915 | 1.790 | no | yes |
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.700 | 1.627 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.84862 | 0.00004 | 1.983 | 1.858 | no | yes |
| full_tt_m40_132 | 0.60 V | 0.60000 | 0.00007 | 1.767 | 1.685 | no | yes |
| full_tt_m40_132 | trip − 50 mV | 0.84874 | 0.00004 | 2.043 | 1.918 | no | yes |
| full_tt_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.818 | 1.758 | no | yes |
| full_tt_27_108 | trip − 50 mV | 0.84869 | 0.00004 | 2.069 | 1.944 | no | yes |
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.892 | 1.818 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.84869 | 0.00004 | 2.136 | 2.011 | no | yes |
| full_tt_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.955 | 1.873 | no | yes |
| full_tt_27_132 | trip − 50 mV | 0.84874 | 0.00004 | 2.193 | 2.068 | no | yes |
| full_tt_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.185 | 2.128 | no | yes |
| full_tt_125_108 | trip − 50 mV | 0.86068 | 0.00005 | 2.318 | 2.193 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.254 | 2.184 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.86068 | 0.00005 | 2.382 | 2.257 | no | yes |
| full_tt_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.310 | 2.230 | no | yes |
| full_tt_125_132 | trip − 50 mV | 0.86068 | 0.00005 | 2.434 | 2.309 | no | yes |
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.00009 | 1.489 | 1.429 | no | yes |
| full_ss_m40_108 | trip − 50 mV | 0.85026 | 0.00004 | 1.750 | 1.625 | no | yes |
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.00009 | 1.570 | 1.497 | no | yes |
| full_ss_m40_120 | trip − 50 mV | 0.85027 | 0.00004 | 1.819 | 1.694 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.00009 | 1.642 | 1.560 | no | yes |
| full_ss_m40_132 | trip − 50 mV | 0.85030 | 0.00004 | 1.883 | 1.758 | no | yes |
| full_ss_27_108 | 0.60 V | 0.60000 | 0.00008 | 1.624 | 1.564 | no | yes |
| full_ss_27_108 | trip − 50 mV | 0.84956 | 0.00004 | 1.901 | 1.776 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00008 | 1.704 | 1.631 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.84953 | 0.00004 | 1.970 | 1.845 | no | yes |
| full_ss_27_132 | 0.60 V | 0.60000 | 0.00008 | 1.775 | 1.694 | no | yes |
| full_ss_27_132 | trip − 50 mV | 0.84953 | 0.00004 | 2.032 | 1.907 | no | yes |
| full_ss_125_108 | 0.60 V | 0.60000 | 0.00008 | 1.984 | 1.925 | no | yes |
| full_ss_125_108 | trip − 50 mV | 0.85408 | 0.00005 | 2.170 | 2.045 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.00008 | 2.062 | 1.990 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.85408 | 0.00005 | 2.240 | 2.115 | no | yes |
| full_ss_125_132 | 0.60 V | 0.60000 | 0.00008 | 2.131 | 2.050 | no | yes |
| full_ss_125_132 | trip − 50 mV | 0.85411 | 0.00005 | 2.302 | 2.177 | no | yes |
| full_ff_m40_108 | 0.60 V | 0.60000 | 0.00005 | 1.813 | 1.752 | no | yes |
| full_ff_m40_108 | trip − 50 mV | 0.84754 | 0.00003 | 2.083 | 1.958 | no | yes |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00005 | 1.878 | 1.804 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.84740 | 0.00003 | 2.143 | 2.018 | no | yes |
| full_ff_m40_132 | 0.60 V | 0.60000 | 0.00005 | 1.930 | 1.848 | no | yes |
| full_ff_m40_132 | trip − 50 mV | 0.84752 | 0.00003 | 2.192 | 2.067 | no | yes |
| full_ff_27_108 | 0.60 V | 0.60000 | 0.00005 | 2.028 | 1.968 | no | yes |
| full_ff_27_108 | trip − 50 mV | 0.85047 | 0.00004 | 2.231 | 2.106 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00005 | 2.083 | 2.010 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.85049 | 0.00004 | 2.285 | 2.160 | no | yes |
| full_ff_27_132 | 0.60 V | 0.60000 | 0.00005 | 2.122 | 2.040 | no | yes |
| full_ff_27_132 | trip − 50 mV | 0.85052 | 0.00004 | 2.325 | 2.200 | no | yes |
| full_ff_125_108 | 0.60 V | 0.60000 | 0.00006 | 2.326 | 2.273 | no | yes |
| full_ff_125_108 | trip − 50 mV | 0.87404 | 0.00005 | 2.406 | 2.281 | no | yes |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00006 | 2.368 | 2.301 | no | yes |
| full_ff_125_120 | trip − 50 mV | 0.87405 | 0.00005 | 2.451 | 2.326 | no | yes |
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00006 | 2.384 | 2.307 | no | yes |
| full_ff_125_132 | trip − 50 mV | 0.87397 | 0.00005 | 2.473 | 2.348 | no | yes |
| full_sf_m40_108 | 0.60 V | 0.60000 | 0.00008 | 1.627 | 1.567 | no | yes |
| full_sf_m40_108 | trip − 50 mV | 0.84886 | 0.00004 | 1.917 | 1.792 | no | yes |
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00008 | 1.707 | 1.633 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.84886 | 0.00004 | 1.985 | 1.860 | no | yes |
| full_sf_m40_132 | 0.60 V | 0.60000 | 0.00008 | 1.777 | 1.695 | no | yes |
| full_sf_m40_132 | trip − 50 mV | 0.84885 | 0.00004 | 2.047 | 1.922 | no | yes |
| full_sf_27_108 | 0.60 V | 0.60000 | 0.00007 | 1.814 | 1.753 | no | yes |
| full_sf_27_108 | trip − 50 mV | 0.84898 | 0.00004 | 2.056 | 1.931 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00007 | 1.891 | 1.818 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.84896 | 0.00004 | 2.125 | 2.000 | no | yes |
| full_sf_27_132 | 0.60 V | 0.60000 | 0.00007 | 1.959 | 1.877 | no | yes |
| full_sf_27_132 | trip − 50 mV | 0.84896 | 0.00004 | 2.185 | 2.060 | no | yes |
| full_sf_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.156 | 2.097 | no | yes |
| full_sf_125_108 | trip − 50 mV | 0.85559 | 0.00005 | 2.278 | 2.153 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.231 | 2.159 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.85556 | 0.00005 | 2.346 | 2.221 | no | yes |
| full_sf_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.295 | 2.214 | no | yes |
| full_sf_125_132 | trip − 50 mV | 0.85557 | 0.00005 | 2.404 | 2.279 | no | yes |
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00006 | 1.617 | 1.555 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.84418 | 0.00003 | 1.903 | 1.778 | no | yes |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.00006 | 1.691 | 1.617 | no | yes |
| full_fs_m40_120 | trip − 50 mV | 0.84415 | 0.00003 | 1.967 | 1.842 | no | yes |
| full_fs_m40_132 | 0.60 V | 0.60000 | 0.00006 | 1.754 | 1.672 | no | yes |
| full_fs_m40_132 | trip − 50 mV | 0.84415 | 0.00003 | 2.024 | 1.899 | no | yes |
| full_fs_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.820 | 1.758 | no | yes |
| full_fs_27_108 | trip − 50 mV | 0.84442 | 0.00004 | 2.080 | 1.955 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.886 | 1.812 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.84430 | 0.00004 | 2.143 | 2.018 | no | yes |
| full_fs_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.941 | 1.858 | no | yes |
| full_fs_27_132 | trip − 50 mV | 0.84442 | 0.00004 | 2.195 | 2.070 | no | yes |
| full_fs_125_108 | 0.60 V | 0.60000 | 0.00006 | 2.192 | 2.137 | no | yes |
| full_fs_125_108 | trip − 50 mV | 0.86907 | 0.00005 | 2.342 | 2.217 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00006 | 2.251 | 2.182 | no | yes |
| full_fs_125_120 | trip − 50 mV | 0.86909 | 0.00005 | 2.399 | 2.274 | no | yes |
| full_fs_125_132 | 0.60 V | 0.60000 | 0.00006 | 2.290 | 2.212 | no | yes |
| full_fs_125_132 | trip − 50 mV | 0.86909 | 0.00005 | 2.439 | 2.314 | no | yes |
| full_res_bcs_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.363 | 1.302 | no | yes |
| full_res_bcs_m40_108 | trip − 50 mV | 0.84884 | 0.00004 | 1.602 | 1.477 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.431 | 1.358 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.84886 | 0.00004 | 1.660 | 1.535 | no | yes |
| full_res_bcs_m40_132 | 0.60 V | 0.60000 | 0.00007 | 1.491 | 1.409 | no | yes |
| full_res_bcs_m40_132 | trip − 50 mV | 0.84886 | 0.00004 | 1.712 | 1.587 | no | yes |
| full_res_bcs_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.520 | 1.460 | no | yes |
| full_res_bcs_27_108 | trip − 50 mV | 0.84903 | 0.00004 | 1.728 | 1.603 | no | yes |
| full_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.586 | 1.513 | no | yes |
| full_res_bcs_27_120 | trip − 50 mV | 0.84908 | 0.00004 | 1.785 | 1.660 | no | yes |
| full_res_bcs_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.642 | 1.560 | no | yes |
| full_res_bcs_27_132 | trip − 50 mV | 0.84910 | 0.00004 | 1.835 | 1.710 | no | yes |
| full_res_bcs_125_108 | 0.60 V | 0.60000 | 0.00007 | 1.819 | 1.762 | no | yes |
| full_res_bcs_125_108 | trip − 50 mV | 0.86046 | 0.00005 | 1.933 | 1.808 | no | yes |
| full_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 1.882 | 1.811 | no | yes |
| full_res_bcs_125_120 | trip − 50 mV | 0.86047 | 0.00005 | 1.988 | 1.863 | no | yes |
| full_res_bcs_125_132 | 0.60 V | 0.60000 | 0.00007 | 1.931 | 1.852 | no | yes |
| full_res_bcs_125_132 | trip − 50 mV | 0.86047 | 0.00005 | 2.035 | 1.910 | no | yes |
| full_res_wcs_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.906 | 1.845 | no | yes |
| full_res_wcs_m40_108 | trip − 50 mV | 0.84848 | 0.00004 | 2.259 | 2.134 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.992 | 1.919 | no | yes |
| full_res_wcs_m40_120 | trip − 50 mV | 0.84848 | 0.00004 | 2.337 | 2.212 | no | yes |
| full_res_wcs_m40_132 | 0.60 V | 0.60000 | 0.00007 | 2.069 | 1.987 | no | yes |
| full_res_wcs_m40_132 | trip − 50 mV | 0.84848 | 0.00004 | 2.405 | 2.280 | no | yes |
| full_res_wcs_27_108 | 0.60 V | 0.60000 | 0.00006 | 2.144 | 2.084 | no | yes |
| full_res_wcs_27_108 | trip − 50 mV | 0.84845 | 0.00004 | 2.445 | 2.320 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 2.226 | 2.153 | no | yes |
| full_res_wcs_27_120 | trip − 50 mV | 0.84840 | 0.00004 | 2.520 | 2.395 | no | yes |
| full_res_wcs_27_132 | 0.60 V | 0.60000 | 0.00006 | 2.296 | 2.214 | no | yes |
| full_res_wcs_27_132 | trip − 50 mV | 0.84842 | 0.00004 | 2.584 | 2.459 | no | yes |
| full_res_wcs_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.587 | 2.530 | no | yes |
| full_res_wcs_125_108 | trip − 50 mV | 0.86094 | 0.00005 | 2.743 | 2.618 | no | yes |
| full_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.663 | 2.592 | no | yes |
| full_res_wcs_125_120 | trip − 50 mV | 0.86094 | 0.00005 | 2.814 | 2.689 | no | yes |
| full_res_wcs_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.723 | 2.644 | no | yes |
| full_res_wcs_125_132 | trip − 50 mV | 0.86093 | 0.00006 | 2.871 | 2.746 | no | yes |
| full_hbt_bcs_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.622 | 1.562 | no | yes |
| full_hbt_bcs_m40_108 | trip − 50 mV | 0.84860 | 0.00004 | 1.915 | 1.790 | no | yes |
| full_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.700 | 1.627 | no | yes |
| full_hbt_bcs_m40_120 | trip − 50 mV | 0.84862 | 0.00004 | 1.983 | 1.858 | no | yes |
| full_hbt_bcs_m40_132 | 0.60 V | 0.60000 | 0.00007 | 1.767 | 1.685 | no | yes |
| full_hbt_bcs_m40_132 | trip − 50 mV | 0.84874 | 0.00004 | 2.043 | 1.918 | no | yes |
| full_hbt_bcs_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.818 | 1.758 | no | yes |
| full_hbt_bcs_27_108 | trip − 50 mV | 0.84869 | 0.00004 | 2.069 | 1.944 | no | yes |
| full_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.892 | 1.818 | no | yes |
| full_hbt_bcs_27_120 | trip − 50 mV | 0.84869 | 0.00004 | 2.136 | 2.011 | no | yes |
| full_hbt_bcs_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.955 | 1.873 | no | yes |
| full_hbt_bcs_27_132 | trip − 50 mV | 0.84874 | 0.00004 | 2.193 | 2.068 | no | yes |
| full_hbt_bcs_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.185 | 2.128 | no | yes |
| full_hbt_bcs_125_108 | trip − 50 mV | 0.86068 | 0.00005 | 2.318 | 2.193 | no | yes |
| full_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.254 | 2.184 | no | yes |
| full_hbt_bcs_125_120 | trip − 50 mV | 0.86068 | 0.00005 | 2.382 | 2.257 | no | yes |
| full_hbt_bcs_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.310 | 2.230 | no | yes |
| full_hbt_bcs_125_132 | trip − 50 mV | 0.86068 | 0.00005 | 2.434 | 2.309 | no | yes |
| full_hbt_wcs_m40_108 | 0.60 V | 0.60000 | 0.00007 | 1.622 | 1.562 | no | yes |
| full_hbt_wcs_m40_108 | trip − 50 mV | 0.84860 | 0.00004 | 1.915 | 1.790 | no | yes |
| full_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 1.700 | 1.627 | no | yes |
| full_hbt_wcs_m40_120 | trip − 50 mV | 0.84862 | 0.00004 | 1.983 | 1.858 | no | yes |
| full_hbt_wcs_m40_132 | 0.60 V | 0.60000 | 0.00007 | 1.767 | 1.685 | no | yes |
| full_hbt_wcs_m40_132 | trip − 50 mV | 0.84874 | 0.00004 | 2.043 | 1.918 | no | yes |
| full_hbt_wcs_27_108 | 0.60 V | 0.60000 | 0.00006 | 1.818 | 1.758 | no | yes |
| full_hbt_wcs_27_108 | trip − 50 mV | 0.84869 | 0.00004 | 2.069 | 1.944 | no | yes |
| full_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 1.892 | 1.818 | no | yes |
| full_hbt_wcs_27_120 | trip − 50 mV | 0.84869 | 0.00004 | 2.136 | 2.011 | no | yes |
| full_hbt_wcs_27_132 | 0.60 V | 0.60000 | 0.00006 | 1.955 | 1.873 | no | yes |
| full_hbt_wcs_27_132 | trip − 50 mV | 0.84874 | 0.00004 | 2.193 | 2.068 | no | yes |
| full_hbt_wcs_125_108 | 0.60 V | 0.60000 | 0.00007 | 2.185 | 2.128 | no | yes |
| full_hbt_wcs_125_108 | trip − 50 mV | 0.86068 | 0.00005 | 2.318 | 2.193 | no | yes |
| full_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 2.254 | 2.184 | no | yes |
| full_hbt_wcs_125_120 | trip − 50 mV | 0.86068 | 0.00005 | 2.382 | 2.257 | no | yes |
| full_hbt_wcs_125_132 | 0.60 V | 0.60000 | 0.00007 | 2.310 | 2.230 | no | yes |
| full_hbt_wcs_125_132 | trip − 50 mV | 0.86068 | 0.00005 | 2.434 | 2.309 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00005 | 1.518 | 1.458 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.84766 | 0.00003 | 1.740 | 1.615 | no | yes |
| full_bcs_m40_120 | 0.60 V | 0.60000 | 0.00005 | 1.578 | 1.504 | no | yes |
| full_bcs_m40_120 | trip − 50 mV | 0.84762 | 0.00003 | 1.793 | 1.668 | no | yes |
| full_bcs_m40_132 | 0.60 V | 0.60000 | 0.00005 | 1.625 | 1.543 | no | yes |
| full_bcs_m40_132 | trip − 50 mV | 0.84766 | 0.00003 | 1.838 | 1.713 | no | yes |
| full_bcs_27_108 | 0.60 V | 0.60000 | 0.00005 | 1.694 | 1.634 | no | yes |
| full_bcs_27_108 | trip − 50 mV | 0.85059 | 0.00004 | 1.862 | 1.737 | no | yes |
| full_bcs_27_120 | 0.60 V | 0.60000 | 0.00005 | 1.745 | 1.672 | no | yes |
| full_bcs_27_120 | trip − 50 mV | 0.85061 | 0.00004 | 1.911 | 1.786 | no | yes |
| full_bcs_27_132 | 0.60 V | 0.60000 | 0.00005 | 1.782 | 1.701 | no | yes |
| full_bcs_27_132 | trip − 50 mV | 0.85064 | 0.00004 | 1.948 | 1.823 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00006 | 1.940 | 1.886 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.87274 | 0.00005 | 2.009 | 1.884 | no | yes |
| full_bcs_125_120 | 0.60 V | 0.60000 | 0.00006 | 1.982 | 1.914 | no | yes |
| full_bcs_125_120 | trip − 50 mV | 0.87274 | 0.00005 | 2.050 | 1.925 | no | yes |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00006 | 2.003 | 1.925 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.87285 | 0.00005 | 2.075 | 1.950 | no | yes |
| full_wcs_m40_108 | 0.60 V | 0.60000 | 0.00009 | 1.739 | 1.679 | no | yes |
| full_wcs_m40_108 | trip − 50 mV | 0.85016 | 0.00004 | 2.062 | 1.937 | no | yes |
| full_wcs_m40_120 | 0.60 V | 0.60000 | 0.00009 | 1.830 | 1.757 | no | yes |
| full_wcs_m40_120 | trip − 50 mV | 0.85011 | 0.00004 | 2.141 | 2.016 | no | yes |
| full_wcs_m40_132 | 0.60 V | 0.60000 | 0.00009 | 1.913 | 1.831 | no | yes |
| full_wcs_m40_132 | trip − 50 mV | 0.85010 | 0.00004 | 2.213 | 2.088 | no | yes |
| full_wcs_27_108 | 0.60 V | 0.60000 | 0.00008 | 1.909 | 1.849 | no | yes |
| full_wcs_27_108 | trip − 50 mV | 0.84917 | 0.00004 | 2.243 | 2.118 | no | yes |
| full_wcs_27_120 | 0.60 V | 0.60000 | 0.00008 | 2.000 | 1.927 | no | yes |
| full_wcs_27_120 | trip − 50 mV | 0.84915 | 0.00004 | 2.323 | 2.198 | no | yes |
| full_wcs_27_132 | 0.60 V | 0.60000 | 0.00008 | 2.081 | 1.999 | no | yes |
| full_wcs_27_132 | trip − 50 mV | 0.84922 | 0.00004 | 2.395 | 2.270 | no | yes |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.00008 | 2.347 | 2.288 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.85385 | 0.00005 | 2.567 | 2.442 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.00008 | 2.435 | 2.363 | no | yes |
| full_wcs_125_120 | trip − 50 mV | 0.85387 | 0.00005 | 2.647 | 2.522 | no | yes |
| full_wcs_125_132 | 0.60 V | 0.60000 | 0.00008 | 2.513 | 2.432 | no | yes |
| full_wcs_125_132 | trip − 50 mV | 0.85386 | 0.00006 | 2.718 | 2.593 | no | yes |
| nocap_tt_m40_120 | 0.60 V | 0.60000 | 0.00007 | 0.484 | n/a | no | n/a |
| nocap_tt_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 0.60 V | 0.60000 | 0.00006 | 0.486 | n/a | no | n/a |
| nocap_tt_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 0.60 V | 0.60000 | 0.00007 | 0.500 | n/a | no | n/a |
| nocap_tt_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 0.60 V | 0.60000 | 0.00009 | 0.499 | n/a | no | n/a |
| nocap_ss_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 0.60 V | 0.60000 | 0.00008 | 0.482 | n/a | no | n/a |
| nocap_ss_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 0.60 V | 0.60000 | 0.00008 | 0.481 | n/a | no | n/a |
| nocap_ss_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 0.60 V | 0.60000 | 0.00005 | 0.492 | n/a | no | n/a |
| nocap_ff_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 0.60 V | 0.60000 | 0.00005 | 0.507 | n/a | no | n/a |
| nocap_ff_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 0.60 V | 0.60000 | 0.00006 | 0.512 | n/a | no | n/a |
| nocap_ff_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 0.60 V | 0.60000 | 0.00008 | 0.456 | n/a | no | n/a |
| nocap_sf_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 0.60 V | 0.60000 | 0.00007 | 0.454 | n/a | no | n/a |
| nocap_sf_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 0.60 V | 0.60000 | 0.00007 | 0.465 | n/a | no | n/a |
| nocap_sf_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 0.60 V | 0.60000 | 0.00006 | 0.509 | n/a | no | n/a |
| nocap_fs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 0.60 V | 0.60000 | 0.00006 | 0.519 | n/a | no | n/a |
| nocap_fs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 0.60 V | 0.60000 | 0.00006 | 0.535 | n/a | no | n/a |
| nocap_fs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 0.448 | n/a | no | n/a |
| nocap_res_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 0.450 | n/a | no | n/a |
| nocap_res_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 0.461 | n/a | no | n/a |
| nocap_res_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 0.521 | n/a | no | n/a |
| nocap_res_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 0.522 | n/a | no | n/a |
| nocap_res_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 0.539 | n/a | no | n/a |
| nocap_res_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 0.484 | n/a | no | n/a |
| nocap_hbt_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 0.486 | n/a | no | n/a |
| nocap_hbt_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 0.500 | n/a | no | n/a |
| nocap_hbt_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00007 | 0.484 | n/a | no | n/a |
| nocap_hbt_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00006 | 0.486 | n/a | no | n/a |
| nocap_hbt_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00007 | 0.500 | n/a | no | n/a |
| nocap_hbt_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 0.60 V | 0.60000 | 0.00005 | 0.454 | n/a | no | n/a |
| nocap_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 0.60 V | 0.60000 | 0.00005 | 0.467 | n/a | no | n/a |
| nocap_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 0.60 V | 0.60000 | 0.00006 | 0.472 | n/a | no | n/a |
| nocap_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 0.60 V | 0.60000 | 0.00009 | 0.536 | n/a | no | n/a |
| nocap_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 0.60 V | 0.60000 | 0.00008 | 0.516 | n/a | no | n/a |
| nocap_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 0.60 V | 0.60000 | 0.00008 | 0.517 | n/a | no | n/a |
| nocap_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.688 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_120 | 0.00043 | 0.00043 | 0.00043 | 1.787 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_132 | 0.00043 | 0.00043 | 0.00043 | 1.875 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_108 | 0.00023 | 0.00024 | 0.00023 | 1.708 | 1.07998 / 0.00000 / 1.07998 | 4.36 / 3.25 / 9.90 |
| full_tt_27_120 | 0.00023 | 0.00024 | 0.00023 | 1.799 | 1.19998 / 0.00000 / 1.19998 | 4.36 / 3.25 / 9.90 |
| full_tt_27_132 | 0.00023 | 0.00024 | 0.00023 | 1.877 | 1.31998 / 0.00000 / 1.31998 | 4.36 / 3.25 / 9.90 |
| full_tt_125_108 | 0.00014 | 0.00014 | 0.00014 | 2.160 | 1.07868 / 0.00000 / 1.07868 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.00014 | 0.00014 | 0.00014 | 2.238 | 1.19875 / 0.00000 / 1.19875 | 4.36 / 3.25 / 9.90 |
| full_tt_125_132 | 0.00014 | 0.00014 | 0.00014 | 2.299 | 1.31879 / 0.00000 / 1.31879 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_108 | 0.00160 | 0.00208 | 0.00160 | 2.033 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 5.26 / 9.90 |
| full_ss_m40_120 | 0.00160 | 0.00208 | 0.00160 | 2.167 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 5.26 / 9.90 |
| full_ss_m40_132 | 0.00160 | 0.00208 | 0.00160 | 2.276 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 5.26 / 9.90 |
| full_ss_27_108 | 0.00057 | 0.00057 | 0.00057 | 1.618 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.00057 | 0.00057 | 0.00057 | 1.728 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_132 | 0.00057 | 0.00057 | 0.00057 | 1.823 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_108 | 0.00024 | 0.00024 | 0.00024 | 1.920 | 1.07975 / 0.00000 / 1.07975 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.00024 | 0.00024 | 0.00024 | 2.016 | 1.19976 / 0.00000 / 1.19976 | 4.36 / 3.25 / 9.90 |
| full_ss_125_132 | 0.00024 | 0.00024 | 0.00024 | 2.100 | 1.31977 / 0.00000 / 1.31977 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_108 | 0.00018 | 0.00018 | 0.00018 | 1.683 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00018 | 0.00018 | 0.00018 | 1.760 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_132 | 0.00018 | 0.00018 | 0.00018 | 1.822 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_108 | 0.00012 | 0.00012 | 0.00012 | 1.887 | 1.07988 / 0.00000 / 1.07988 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00012 | 0.00012 | 0.00012 | 1.947 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_ff_27_132 | 0.00012 | 0.00012 | 0.00012 | 1.988 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |
| full_ff_125_108 | 0.00010 | 0.00010 | 0.00010 | 2.339 | 1.07573 / 0.00000 / 1.07573 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00010 | 0.00010 | 0.00010 | 2.375 | 1.19590 / 0.00000 / 1.19590 | 4.36 / 3.25 / 9.90 |
| full_ff_125_132 | 0.00010 | 0.00010 | 0.00010 | 2.381 | 1.31601 / 0.00000 / 1.31601 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_108 | 0.00077 | 0.00078 | 0.00076 | 1.639 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_120 | 0.00077 | 0.00078 | 0.00076 | 1.735 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_132 | 0.00077 | 0.00078 | 0.00076 | 1.821 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_108 | 0.00035 | 0.00035 | 0.00035 | 1.667 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.00035 | 0.00035 | 0.00035 | 1.760 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_sf_27_132 | 0.00035 | 0.00035 | 0.00035 | 1.842 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_sf_125_108 | 0.00018 | 0.00018 | 0.00018 | 2.095 | 1.07945 / 0.00000 / 1.07945 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.00018 | 0.00018 | 0.00018 | 2.178 | 1.19948 / 0.00000 / 1.19948 | 4.36 / 3.25 / 9.90 |
| full_sf_125_132 | 0.00018 | 0.00018 | 0.00018 | 2.240 | 1.31949 / 0.00000 / 1.31949 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_108 | 0.00027 | 0.00027 | 0.00026 | 1.760 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00027 | 0.00027 | 0.00026 | 1.870 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_132 | 0.00027 | 0.00027 | 0.00026 | 1.958 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_108 | 0.00017 | 0.00017 | 0.00017 | 1.771 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00017 | 0.00017 | 0.00017 | 1.859 | 1.19995 / 0.00000 / 1.19995 | 4.36 / 3.25 / 9.90 |
| full_fs_27_132 | 0.00017 | 0.00017 | 0.00017 | 1.927 | 1.31995 / 0.00000 / 1.31995 | 4.36 / 3.25 / 9.90 |
| full_fs_125_108 | 0.00012 | 0.00012 | 0.00012 | 2.228 | 1.07741 / 0.00000 / 1.07741 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.00012 | 0.00012 | 0.00012 | 2.294 | 1.19757 / 0.00000 / 1.19757 | 4.36 / 3.25 / 9.90 |
| full_fs_125_132 | 0.00012 | 0.00012 | 0.00012 | 2.337 | 1.31767 / 0.00000 / 1.31767 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.446 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00043 | 0.00043 | 0.00043 | 1.536 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_132 | 0.00043 | 0.00043 | 0.00043 | 1.611 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_108 | 0.00023 | 0.00023 | 0.00023 | 1.438 | 1.07998 / 0.00000 / 1.07998 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_120 | 0.00023 | 0.00023 | 0.00023 | 1.520 | 1.19998 / 0.00000 / 1.19998 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_132 | 0.00023 | 0.00023 | 0.00023 | 1.589 | 1.31998 / 0.00000 / 1.31998 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_108 | 0.00014 | 0.00014 | 0.00014 | 1.800 | 1.07868 / 0.00000 / 1.07868 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_120 | 0.00014 | 0.00014 | 0.00014 | 1.870 | 1.19875 / 0.00000 / 1.19875 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_132 | 0.00014 | 0.00014 | 0.00014 | 1.925 | 1.31879 / 0.00000 / 1.31879 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.944 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00043 | 0.00043 | 0.00043 | 2.056 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_132 | 0.00043 | 0.00043 | 0.00043 | 2.155 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_108 | 0.00023 | 0.00024 | 0.00023 | 1.999 | 1.07998 / 0.00000 / 1.07998 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00023 | 0.00024 | 0.00023 | 2.101 | 1.19998 / 0.00000 / 1.19998 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_132 | 0.00023 | 0.00024 | 0.00023 | 2.189 | 1.31998 / 0.00000 / 1.31998 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_108 | 0.00014 | 0.00014 | 0.00015 | 2.552 | 1.07868 / 0.00000 / 1.07868 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_120 | 0.00014 | 0.00014 | 0.00016 | 2.638 | 1.19875 / 0.00000 / 1.19875 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_132 | 0.00014 | 0.00014 | 0.00017 | 2.705 | 1.31879 / 0.00000 / 1.31879 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.688 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_120 | 0.00043 | 0.00043 | 0.00043 | 1.787 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_132 | 0.00043 | 0.00043 | 0.00043 | 1.875 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_108 | 0.00023 | 0.00024 | 0.00023 | 1.708 | 1.07998 / 0.00000 / 1.07998 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_120 | 0.00023 | 0.00024 | 0.00023 | 1.799 | 1.19998 / 0.00000 / 1.19998 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_132 | 0.00023 | 0.00024 | 0.00023 | 1.877 | 1.31998 / 0.00000 / 1.31998 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_108 | 0.00014 | 0.00014 | 0.00014 | 2.160 | 1.07868 / 0.00000 / 1.07868 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_120 | 0.00014 | 0.00014 | 0.00014 | 2.238 | 1.19875 / 0.00000 / 1.19875 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_132 | 0.00014 | 0.00014 | 0.00014 | 2.299 | 1.31879 / 0.00000 / 1.31879 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_108 | 0.00043 | 0.00043 | 0.00043 | 1.688 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_120 | 0.00043 | 0.00043 | 0.00043 | 1.787 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_132 | 0.00043 | 0.00043 | 0.00043 | 1.875 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_108 | 0.00023 | 0.00024 | 0.00023 | 1.708 | 1.07998 / 0.00000 / 1.07998 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_120 | 0.00023 | 0.00024 | 0.00023 | 1.799 | 1.19998 / 0.00000 / 1.19998 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_132 | 0.00023 | 0.00024 | 0.00023 | 1.877 | 1.31998 / 0.00000 / 1.31998 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_108 | 0.00014 | 0.00014 | 0.00014 | 2.160 | 1.07868 / 0.00000 / 1.07868 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_120 | 0.00014 | 0.00014 | 0.00014 | 2.238 | 1.19875 / 0.00000 / 1.19875 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_132 | 0.00014 | 0.00014 | 0.00014 | 2.299 | 1.31879 / 0.00000 / 1.31879 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00018 | 0.00018 | 0.00018 | 1.424 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_120 | 0.00018 | 0.00018 | 0.00018 | 1.495 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_132 | 0.00018 | 0.00018 | 0.00018 | 1.550 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_108 | 0.00012 | 0.00012 | 0.00012 | 1.584 | 1.07988 / 0.00000 / 1.07988 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_120 | 0.00012 | 0.00012 | 0.00012 | 1.640 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_132 | 0.00012 | 0.00012 | 0.00012 | 1.679 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00010 | 0.00010 | 0.00010 | 1.954 | 1.07573 / 0.00000 / 1.07573 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_120 | 0.00010 | 0.00010 | 0.00010 | 1.991 | 1.19590 / 0.00000 / 1.19590 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00010 | 0.00010 | 0.00010 | 2.005 | 1.31601 / 0.00000 / 1.31601 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_108 | 0.00160 | 0.00187 | 0.00160 | 2.295 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.65 / 9.90 |
| full_wcs_m40_120 | 0.00160 | 0.00187 | 0.00160 | 2.442 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.65 / 9.90 |
| full_wcs_m40_132 | 0.00160 | 0.00187 | 0.00160 | 2.565 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.65 / 9.90 |
| full_wcs_27_108 | 0.00057 | 0.00058 | 0.00057 | 1.874 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_120 | 0.00057 | 0.00058 | 0.00057 | 1.997 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_132 | 0.00057 | 0.00058 | 0.00057 | 2.106 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.00024 | 0.00024 | 0.00025 | 2.265 | 1.07975 / 0.00000 / 1.07975 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.00024 | 0.00024 | 0.00025 | 2.374 | 1.19976 / 0.00000 / 1.19976 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_132 | 0.00024 | 0.00024 | 0.00025 | 2.471 | 1.31977 / 0.00000 / 1.31977 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -114.796 to 133.069 | -114.684 to 133.180 | 0.987 to 0.987 | yes | n/a |
| full_tt_m40_108 | return from 0.60 V | n/a | 0.286 to 0.431 | 0.291 to 0.436 | 1.080 to 1.080 | yes | no |
| full_tt_m40_108 | return from trip − 50 mV | n/a | 0.282 to 0.427 | 0.290 to 0.434 | 1.080 to 1.080 | yes | no |
| full_tt_m40_108 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_tt_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_tt_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_tt_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -114.796 to 133.069 | -114.684 to 133.180 | 0.987 to 0.987 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 0.233 to 0.378 | 0.237 to 0.382 | 1.200 to 1.200 | yes | no |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 0.229 to 0.374 | 0.235 to 0.380 | 1.200 to 1.200 | yes | no |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_tt_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_tt_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_tt_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -123.325 to 124.539 | -122.488 to 125.377 | 0.987 to 0.987 | yes | n/a |
| full_tt_m40_132 | return from 0.60 V | n/a | 0.200 to 0.345 | 0.204 to 0.349 | 1.320 to 1.320 | yes | no |
| full_tt_m40_132 | return from trip − 50 mV | n/a | 0.195 to 0.340 | 0.200 to 0.345 | 1.320 to 1.320 | yes | no |
| full_tt_m40_132 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_tt_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_tt_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_tt_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -226.657 to 21.207 | -225.820 to 22.044 | 0.986 to 0.986 | yes | n/a |
| full_tt_27_108 | return from 0.60 V | n/a | 0.281 to 0.426 | 0.287 to 0.432 | 1.080 to 1.080 | yes | no |
| full_tt_27_108 | return from trip − 50 mV | n/a | 0.274 to 0.419 | 0.282 to 0.427 | 1.080 to 1.080 | yes | no |
| full_tt_27_108 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_tt_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_tt_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_tt_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -226.657 to 21.207 | -225.820 to 22.044 | 0.986 to 0.986 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.235 to 0.379 | 1.200 to 1.200 | yes | no |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.222 to 0.367 | 0.229 to 0.373 | 1.200 to 1.200 | yes | no |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_tt_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_tt_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_tt_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -223.324 to 24.540 | -222.487 to 25.378 | 0.986 to 0.986 | yes | n/a |
| full_tt_27_132 | return from 0.60 V | n/a | 0.198 to 0.343 | 0.203 to 0.347 | 1.320 to 1.320 | yes | no |
| full_tt_27_132 | return from trip − 50 mV | n/a | 0.190 to 0.334 | 0.195 to 0.340 | 1.320 to 1.320 | yes | no |
| full_tt_27_132 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_tt_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_tt_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_tt_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -39.887 to 207.977 | -39.791 to 208.074 | 0.982 to 0.983 | yes | n/a |
| full_tt_125_108 | return from 0.60 V | n/a | 0.281 to 0.425 | 0.288 to 0.433 | 1.080 to 1.080 | yes | no |
| full_tt_125_108 | return from trip − 50 mV | n/a | 0.267 to 0.412 | 0.276 to 0.421 | 1.080 to 1.080 | yes | no |
| full_tt_125_108 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_tt_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_tt_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_tt_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -42.347 to 205.518 | -41.928 to 205.937 | 0.982 to 0.983 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.236 to 0.380 | 1.200 to 1.200 | yes | no |
| full_tt_125_120 | return from trip − 50 mV | n/a | 0.215 to 0.360 | 0.223 to 0.368 | 1.200 to 1.200 | yes | no |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_tt_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_tt_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_tt_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -38.250 to 209.615 | -38.129 to 209.736 | 0.982 to 0.983 | yes | n/a |
| full_tt_125_132 | return from 0.60 V | n/a | 0.199 to 0.344 | 0.205 to 0.350 | 1.320 to 1.320 | yes | no |
| full_tt_125_132 | return from trip − 50 mV | n/a | 0.183 to 0.328 | 0.190 to 0.334 | 1.320 to 1.320 | yes | no |
| full_tt_125_132 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_tt_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_tt_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_ss_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -217.183 to 30.681 | -216.494 to 31.371 | 0.988 to 0.989 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 0.301 to 0.446 | 0.306 to 0.451 | 1.080 to 1.080 | yes | no |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 0.298 to 0.443 | 0.307 to 0.451 | 1.080 to 1.080 | yes | no |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | 0.9885483 to 0.9885590 | 2.676 to 3.586 | 2.682 to 3.592 | 0.989 to 0.989 | yes | yes |
| full_ss_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.103 to 1.124 | -0.097 to 1.131 | 0.990 to 1.002 | yes | n/a |
| full_ss_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.378 to 0.501 | 0.383 to 0.506 | 1.037 to 1.049 | yes | no |
| full_ss_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -217.183 to 30.681 | -216.494 to 31.370 | 0.988 to 0.989 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 0.246 to 0.391 | 0.251 to 0.396 | 1.200 to 1.200 | yes | no |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 0.243 to 0.388 | 0.250 to 0.395 | 1.200 to 1.200 | yes | no |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9885376 to 0.9885483 | 3.566 to 4.476 | 3.573 to 4.482 | 0.989 to 0.989 | yes | yes |
| full_ss_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.102 to 1.125 | -0.096 to 1.132 | 0.990 to 1.002 | yes | n/a |
| full_ss_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.378 to 0.501 | 0.383 to 0.506 | 1.037 to 1.049 | yes | no |
| full_ss_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -222.242 to 25.623 | -221.463 to 26.402 | 0.988 to 0.989 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 0.213 to 0.358 | 0.217 to 0.362 | 1.320 to 1.320 | yes | no |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 0.210 to 0.355 | 0.215 to 0.360 | 1.320 to 1.320 | yes | no |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | 0.9885483 to 0.9885590 | 2.676 to 3.586 | 2.682 to 3.592 | 0.989 to 0.989 | yes | yes |
| full_ss_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.103 to 1.125 | -0.097 to 1.131 | 0.990 to 1.002 | yes | n/a |
| full_ss_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.378 to 0.501 | 0.383 to 0.506 | 1.037 to 1.049 | yes | no |
| full_ss_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -76.661 to 171.203 | -75.827 to 172.038 | 0.987 to 0.988 | yes | n/a |
| full_ss_27_108 | return from 0.60 V | n/a | 0.296 to 0.441 | 0.303 to 0.448 | 1.080 to 1.080 | yes | no |
| full_ss_27_108 | return from trip − 50 mV | n/a | 0.291 to 0.436 | 0.300 to 0.445 | 1.080 to 1.080 | yes | no |
| full_ss_27_108 | 12 V/s recovery from 0.4 V | 0.9874695 to 0.9874802 | 3.037 to 3.947 | 3.045 to 3.954 | 0.988 to 0.988 | yes | yes |
| full_ss_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.409 to 0.819 | -0.402 to 0.826 | 0.983 to 0.995 | yes | no |
| full_ss_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.385 to 0.508 | 0.391 to 0.514 | 1.035 to 1.047 | yes | no |
| full_ss_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -76.661 to 171.203 | -75.827 to 172.038 | 0.987 to 0.988 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 0.242 to 0.387 | 0.248 to 0.393 | 1.200 to 1.200 | yes | no |
| full_ss_27_120 | return from trip − 50 mV | n/a | 0.237 to 0.382 | 0.245 to 0.389 | 1.200 to 1.200 | yes | no |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9874695 to 0.9874802 | 3.037 to 3.947 | 3.044 to 3.954 | 0.988 to 0.988 | yes | yes |
| full_ss_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.409 to 0.819 | -0.402 to 0.826 | 0.983 to 0.995 | yes | no |
| full_ss_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.385 to 0.508 | 0.391 to 0.514 | 1.035 to 1.047 | yes | no |
| full_ss_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -83.325 to 164.540 | -82.487 to 165.378 | 0.987 to 0.988 | yes | n/a |
| full_ss_27_132 | return from 0.60 V | n/a | 0.211 to 0.356 | 0.216 to 0.361 | 1.320 to 1.320 | yes | no |
| full_ss_27_132 | return from trip − 50 mV | n/a | 0.205 to 0.350 | 0.211 to 0.356 | 1.320 to 1.320 | yes | no |
| full_ss_27_132 | 12 V/s recovery from 0.4 V | 0.9874695 to 0.9874802 | 3.037 to 3.947 | 3.044 to 3.954 | 0.988 to 0.988 | yes | yes |
| full_ss_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.409 to 0.819 | -0.402 to 0.826 | 0.983 to 0.995 | yes | no |
| full_ss_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.385 to 0.508 | 0.391 to 0.514 | 1.035 to 1.047 | yes | no |
| full_ss_125_108 | 12 V/s startup | 0.98281 to 0.98555 | -70.776 to 177.088 | -70.054 to 177.811 | 0.985 to 0.985 | yes | n/a |
| full_ss_125_108 | return from 0.60 V | n/a | 0.296 to 0.441 | 0.304 to 0.449 | 1.080 to 1.080 | yes | no |
| full_ss_125_108 | return from trip − 50 mV | n/a | 0.284 to 0.429 | 0.295 to 0.439 | 1.080 to 1.080 | yes | no |
| full_ss_125_108 | 12 V/s recovery from 0.4 V | 0.9848419 to 0.9848526 | 3.723 to 4.633 | 3.731 to 4.641 | 0.985 to 0.985 | yes | yes |
| full_ss_125_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.522 to 0.706 | -0.476 to 0.752 | 0.980 to 0.992 | yes | no |
| full_ss_125_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.384 to 0.506 | 0.391 to 0.514 | 1.032 to 1.044 | yes | no |
| full_ss_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -70.776 to 177.088 | -70.054 to 177.811 | 0.985 to 0.985 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 0.243 to 0.388 | 0.250 to 0.395 | 1.200 to 1.200 | yes | no |
| full_ss_125_120 | return from trip − 50 mV | n/a | 0.232 to 0.377 | 0.240 to 0.385 | 1.200 to 1.200 | yes | no |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9848419 to 0.9848526 | 3.723 to 4.633 | 3.731 to 4.641 | 0.985 to 0.985 | yes | yes |
| full_ss_125_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.522 to 0.706 | -0.476 to 0.752 | 0.980 to 0.992 | yes | no |
| full_ss_125_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.384 to 0.506 | 0.391 to 0.514 | 1.032 to 1.044 | yes | no |
| full_ss_125_132 | 12 V/s startup | 0.98281 to 0.98555 | -75.458 to 172.406 | -74.620 to 173.244 | 0.985 to 0.985 | yes | n/a |
| full_ss_125_132 | return from 0.60 V | n/a | 0.212 to 0.357 | 0.219 to 0.363 | 1.320 to 1.320 | yes | no |
| full_ss_125_132 | return from trip − 50 mV | n/a | 0.200 to 0.345 | 0.207 to 0.352 | 1.320 to 1.320 | yes | no |
| full_ss_125_132 | 12 V/s recovery from 0.4 V | 0.9848419 to 0.9848526 | 3.723 to 4.633 | 3.731 to 4.641 | 0.985 to 0.985 | yes | yes |
| full_ss_125_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.522 to 0.706 | -0.476 to 0.752 | 0.980 to 0.992 | yes | no |
| full_ss_125_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.384 to 0.506 | 0.391 to 0.514 | 1.032 to 1.044 | yes | no |
| full_ff_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -16.823 to 231.041 | -16.735 to 231.130 | 0.985 to 0.986 | yes | n/a |
| full_ff_m40_108 | return from 0.60 V | n/a | 0.272 to 0.416 | 0.276 to 0.421 | 1.080 to 1.080 | yes | no |
| full_ff_m40_108 | return from trip − 50 mV | n/a | 0.266 to 0.411 | 0.273 to 0.418 | 1.080 to 1.080 | yes | no |
| full_ff_m40_108 | 12 V/s recovery from 0.4 V | 0.9854614 to 0.9854721 | 2.887 to 3.797 | 2.892 to 3.802 | 0.986 to 0.986 | yes | yes |
| full_ff_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.050 to 1.278 | 0.055 to 1.282 | 0.986 to 0.998 | yes | n/a |
| full_ff_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.306 to 0.428 | 0.313 to 0.435 | 1.023 to 1.035 | yes | no |
| full_ff_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -13.987 to 233.877 | -13.982 to 233.882 | 0.985 to 0.986 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 0.220 to 0.365 | 0.224 to 0.369 | 1.200 to 1.200 | yes | no |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 0.214 to 0.359 | 0.219 to 0.364 | 1.200 to 1.200 | yes | no |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9854614 to 0.9854721 | 2.887 to 3.797 | 2.892 to 3.802 | 0.986 to 0.986 | yes | yes |
| full_ff_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.017 to 1.245 | 0.022 to 1.249 | 0.986 to 0.998 | yes | n/a |
| full_ff_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.359 to 0.482 | 0.363 to 0.486 | 1.029 to 1.041 | yes | no |
| full_ff_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -17.481 to 230.384 | -16.752 to 231.112 | 0.985 to 0.986 | yes | n/a |
| full_ff_m40_132 | return from 0.60 V | n/a | 0.187 to 0.332 | 0.191 to 0.336 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | return from trip − 50 mV | n/a | 0.180 to 0.325 | 0.185 to 0.329 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | 12 V/s recovery from 0.4 V | 0.9854614 to 0.9854721 | 2.887 to 3.797 | 2.892 to 3.802 | 0.986 to 0.986 | yes | yes |
| full_ff_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.017 to 1.245 | 0.022 to 1.249 | 0.986 to 0.998 | yes | n/a |
| full_ff_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.306 to 0.428 | 0.313 to 0.435 | 1.023 to 1.035 | yes | no |
| full_ff_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -146.239 to 101.625 | -146.084 to 101.781 | 0.984 to 0.984 | yes | n/a |
| full_ff_27_108 | return from 0.60 V | n/a | 0.267 to 0.412 | 0.272 to 0.417 | 1.080 to 1.080 | yes | no |
| full_ff_27_108 | return from trip − 50 mV | n/a | 0.258 to 0.403 | 0.265 to 0.410 | 1.080 to 1.080 | yes | no |
| full_ff_27_108 | 12 V/s recovery from 0.4 V | 0.9839233 to 0.9839340 | 3.218 to 4.128 | 3.224 to 4.134 | 0.984 to 0.984 | yes | yes |
| full_ff_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.718 to 0.510 | -0.682 to 0.546 | 0.977 to 0.989 | yes | no |
| full_ff_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.298 to 0.421 | 0.304 to 0.427 | 1.022 to 1.034 | yes | no |
| full_ff_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -143.953 to 103.912 | -143.870 to 103.995 | 0.984 to 0.984 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 0.216 to 0.361 | 0.221 to 0.366 | 1.200 to 1.200 | yes | no |
| full_ff_27_120 | return from trip − 50 mV | n/a | 0.206 to 0.351 | 0.212 to 0.357 | 1.200 to 1.200 | yes | no |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9839233 to 0.9839340 | 3.218 to 4.128 | 3.224 to 4.134 | 0.984 to 0.984 | yes | yes |
| full_ff_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.705 to 0.523 | -0.649 to 0.579 | 0.978 to 0.990 | yes | no |
| full_ff_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.298 to 0.421 | 0.304 to 0.427 | 1.022 to 1.034 | yes | no |
| full_ff_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -148.723 to 99.142 | -148.079 to 99.785 | 0.984 to 0.984 | yes | n/a |
| full_ff_27_132 | return from 0.60 V | n/a | 0.185 to 0.330 | 0.190 to 0.335 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | return from trip − 50 mV | n/a | 0.174 to 0.319 | 0.179 to 0.324 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | 12 V/s recovery from 0.4 V | 0.9839233 to 0.9839340 | 3.218 to 4.128 | 3.224 to 4.134 | 0.984 to 0.984 | yes | yes |
| full_ff_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.691 to 0.537 | -0.652 to 0.576 | 0.978 to 0.990 | yes | no |
| full_ff_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.298 to 0.421 | 0.304 to 0.427 | 1.022 to 1.034 | yes | no |
| full_ff_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -100.081 to 147.783 | -100.053 to 147.812 | 0.982 to 0.982 | yes | n/a |
| full_ff_125_108 | return from 0.60 V | n/a | 0.268 to 0.413 | 0.275 to 0.420 | 1.080 to 1.080 | yes | no |
| full_ff_125_108 | return from trip − 50 mV | n/a | 0.254 to 0.399 | 0.263 to 0.408 | 1.080 to 1.080 | yes | no |
| full_ff_125_108 | 12 V/s recovery from 0.4 V | 0.9816910 to 0.9817017 | 3.120 to 4.030 | 3.127 to 4.037 | 0.982 to 0.982 | yes | yes |
| full_ff_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | -0.716 to 0.512 | -0.692 to 0.536 | 0.975 to 0.987 | yes | no |
| full_ff_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.344 to 0.467 | 0.350 to 0.473 | 1.025 to 1.037 | yes | no |
| full_ff_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -99.696 to 148.168 | -99.680 to 148.185 | 0.982 to 0.982 | yes | n/a |
| full_ff_125_120 | return from 0.60 V | n/a | 0.218 to 0.363 | 0.224 to 0.369 | 1.200 to 1.200 | yes | no |
| full_ff_125_120 | return from trip − 50 mV | n/a | 0.202 to 0.347 | 0.210 to 0.355 | 1.200 to 1.200 | yes | no |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9816910 to 0.9817017 | 3.120 to 4.030 | 3.127 to 4.037 | 0.982 to 0.982 | yes | yes |
| full_ff_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | -0.716 to 0.512 | -0.692 to 0.536 | 0.975 to 0.987 | yes | no |
| full_ff_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.344 to 0.467 | 0.350 to 0.473 | 1.025 to 1.037 | yes | no |
| full_ff_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -99.533 to 148.332 | -99.522 to 148.342 | 0.982 to 0.982 | yes | n/a |
| full_ff_125_132 | return from 0.60 V | n/a | 0.189 to 0.334 | 0.195 to 0.340 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | return from trip − 50 mV | n/a | 0.172 to 0.317 | 0.179 to 0.324 | 1.320 to 1.320 | yes | no |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | 0.9816910 to 0.9817017 | 3.120 to 4.030 | 3.127 to 4.037 | 0.982 to 0.982 | yes | yes |
| full_ff_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | -0.716 to 0.512 | -0.692 to 0.536 | 0.975 to 0.987 | yes | no |
| full_ff_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.344 to 0.467 | 0.350 to 0.473 | 1.025 to 1.037 | yes | no |
| full_sf_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -111.334 to 136.531 | -111.133 to 136.732 | 0.987 to 0.987 | yes | n/a |
| full_sf_m40_108 | return from 0.60 V | n/a | 0.311 to 0.455 | 0.315 to 0.460 | 1.080 to 1.080 | yes | no |
| full_sf_m40_108 | return from trip − 50 mV | n/a | 0.306 to 0.450 | 0.314 to 0.458 | 1.080 to 1.080 | yes | no |
| full_sf_m40_108 | 12 V/s recovery from 0.4 V | 0.9870956 to 0.9871063 | 2.635 to 3.545 | 2.640 to 3.550 | 0.987 to 0.987 | yes | yes |
| full_sf_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.031 to 1.197 | -0.026 to 1.202 | 0.988 to 1.000 | yes | n/a |
| full_sf_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.356 to 0.479 | 0.362 to 0.485 | 1.032 to 1.044 | yes | no |
| full_sf_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -106.457 to 141.408 | -106.412 to 141.453 | 0.987 to 0.987 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 0.253 to 0.398 | 0.258 to 0.402 | 1.200 to 1.200 | yes | no |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 0.249 to 0.394 | 0.255 to 0.400 | 1.200 to 1.200 | yes | no |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9870956 to 0.9871063 | 2.635 to 3.545 | 2.640 to 3.550 | 0.987 to 0.987 | yes | yes |
| full_sf_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.031 to 1.197 | -0.026 to 1.202 | 0.988 to 1.000 | yes | n/a |
| full_sf_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.400 to 0.522 | 0.404 to 0.527 | 1.037 to 1.049 | yes | no |
| full_sf_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -105.765 to 142.100 | -105.760 to 142.105 | 0.987 to 0.987 | yes | n/a |
| full_sf_m40_132 | return from 0.60 V | n/a | 0.219 to 0.363 | 0.222 to 0.367 | 1.320 to 1.320 | yes | no |
| full_sf_m40_132 | return from trip − 50 mV | n/a | 0.214 to 0.359 | 0.218 to 0.363 | 1.320 to 1.320 | yes | no |
| full_sf_m40_132 | 12 V/s recovery from 0.4 V | 0.9870956 to 0.9871063 | 2.635 to 3.545 | 2.640 to 3.550 | 0.987 to 0.987 | yes | yes |
| full_sf_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.027 to 1.200 | -0.022 to 1.206 | 0.988 to 1.000 | yes | n/a |
| full_sf_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.356 to 0.479 | 0.362 to 0.485 | 1.032 to 1.044 | yes | no |
| full_sf_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -202.123 to 45.741 | -201.939 to 45.925 | 0.986 to 0.986 | yes | n/a |
| full_sf_27_108 | return from 0.60 V | n/a | 0.306 to 0.451 | 0.312 to 0.457 | 1.080 to 1.080 | yes | no |
| full_sf_27_108 | return from trip − 50 mV | n/a | 0.299 to 0.444 | 0.307 to 0.452 | 1.080 to 1.080 | yes | no |
| full_sf_27_108 | 12 V/s recovery from 0.4 V | 0.9859528 to 0.9859634 | 3.307 to 4.217 | 3.313 to 4.223 | 0.986 to 0.986 | yes | yes |
| full_sf_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.130 to 1.098 | -0.124 to 1.104 | 0.987 to 0.999 | yes | n/a |
| full_sf_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.336 to 0.459 | 0.344 to 0.467 | 1.030 to 1.042 | yes | no |
| full_sf_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -202.123 to 45.741 | -201.939 to 45.925 | 0.986 to 0.986 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 0.250 to 0.395 | 0.255 to 0.400 | 1.200 to 1.200 | yes | no |
| full_sf_27_120 | return from trip − 50 mV | n/a | 0.243 to 0.388 | 0.250 to 0.395 | 1.200 to 1.200 | yes | no |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9859528 to 0.9859634 | 3.308 to 4.217 | 3.313 to 4.223 | 0.986 to 0.986 | yes | yes |
| full_sf_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.073 to 1.155 | -0.067 to 1.160 | 0.987 to 0.999 | yes | n/a |
| full_sf_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.336 to 0.459 | 0.344 to 0.467 | 1.030 to 1.042 | yes | no |
| full_sf_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -199.927 to 47.938 | -199.921 to 47.944 | 0.986 to 0.986 | yes | n/a |
| full_sf_27_132 | return from 0.60 V | n/a | 0.216 to 0.361 | 0.221 to 0.366 | 1.320 to 1.320 | yes | no |
| full_sf_27_132 | return from trip − 50 mV | n/a | 0.209 to 0.353 | 0.214 to 0.359 | 1.320 to 1.320 | yes | no |
| full_sf_27_132 | 12 V/s recovery from 0.4 V | 0.9859528 to 0.9859634 | 3.308 to 4.217 | 3.313 to 4.223 | 0.986 to 0.986 | yes | yes |
| full_sf_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.073 to 1.155 | -0.067 to 1.160 | 0.987 to 0.999 | yes | n/a |
| full_sf_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.336 to 0.459 | 0.344 to 0.467 | 1.030 to 1.042 | yes | no |
| full_sf_125_108 | 12 V/s startup | 0.98281 to 0.98555 | -172.588 to 75.277 | -171.977 to 75.888 | 0.983 to 0.984 | yes | n/a |
| full_sf_125_108 | return from 0.60 V | n/a | 0.306 to 0.451 | 0.313 to 0.458 | 1.080 to 1.080 | yes | no |
| full_sf_125_108 | return from trip − 50 mV | n/a | 0.294 to 0.439 | 0.303 to 0.448 | 1.080 to 1.080 | yes | no |
| full_sf_125_108 | 12 V/s recovery from 0.4 V | 0.9836456 to 0.9836563 | 3.943 to 4.853 | 3.950 to 4.860 | 0.984 to 0.984 | yes | yes |
| full_sf_125_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.694 to 0.534 | -0.656 to 0.572 | 0.978 to 0.990 | yes | no |
| full_sf_125_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.390 to 0.513 | 0.397 to 0.519 | 1.033 to 1.045 | yes | no |
| full_sf_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -172.588 to 75.277 | -171.977 to 75.888 | 0.983 to 0.984 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 0.250 to 0.395 | 0.256 to 0.401 | 1.200 to 1.200 | yes | no |
| full_sf_125_120 | return from trip − 50 mV | n/a | 0.239 to 0.383 | 0.246 to 0.391 | 1.200 to 1.200 | yes | no |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9836456 to 0.9836563 | 3.943 to 4.853 | 3.950 to 4.860 | 0.984 to 0.984 | yes | yes |
| full_sf_125_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.694 to 0.534 | -0.656 to 0.572 | 0.978 to 0.990 | yes | no |
| full_sf_125_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.391 to 0.513 | 0.397 to 0.520 | 1.033 to 1.045 | yes | no |
| full_sf_125_132 | 12 V/s startup | 0.98281 to 0.98555 | -165.571 to 82.293 | -165.480 to 82.385 | 0.984 to 0.984 | yes | n/a |
| full_sf_125_132 | return from 0.60 V | n/a | 0.217 to 0.362 | 0.223 to 0.368 | 1.320 to 1.320 | yes | no |
| full_sf_125_132 | return from trip − 50 mV | n/a | 0.204 to 0.349 | 0.210 to 0.355 | 1.320 to 1.320 | yes | no |
| full_sf_125_132 | 12 V/s recovery from 0.4 V | 0.9836456 to 0.9836563 | 3.944 to 4.853 | 3.950 to 4.860 | 0.984 to 0.984 | yes | yes |
| full_sf_125_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.694 to 0.534 | -0.656 to 0.572 | 0.978 to 0.990 | yes | no |
| full_sf_125_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.391 to 0.513 | 0.397 to 0.520 | 1.033 to 1.045 | yes | no |
| full_fs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -134.302 to 113.563 | -134.199 to 113.665 | 0.987 to 0.987 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.263 to 0.408 | 0.268 to 0.413 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.260 to 0.405 | 0.268 to 0.413 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9867752 to 0.9867859 | 2.604 to 3.513 | 2.609 to 3.519 | 0.987 to 0.987 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.427 to 0.801 | -0.421 to 0.806 | 0.983 to 0.995 | yes | no |
| full_fs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.333 to 0.455 | 0.338 to 0.461 | 1.029 to 1.041 | yes | no |
| full_fs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -136.658 to 111.206 | -135.821 to 112.044 | 0.987 to 0.987 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 0.214 to 0.359 | 0.218 to 0.363 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 0.210 to 0.355 | 0.216 to 0.361 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9867752 to 0.9867859 | 2.604 to 3.513 | 2.609 to 3.519 | 0.987 to 0.987 | yes | yes |
| full_fs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.427 to 0.801 | -0.421 to 0.806 | 0.983 to 0.995 | yes | no |
| full_fs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.333 to 0.455 | 0.338 to 0.461 | 1.029 to 1.041 | yes | no |
| full_fs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -134.370 to 113.495 | -134.240 to 113.625 | 0.987 to 0.987 | yes | n/a |
| full_fs_m40_132 | return from 0.60 V | n/a | 0.183 to 0.328 | 0.187 to 0.332 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | return from trip − 50 mV | n/a | 0.179 to 0.324 | 0.184 to 0.329 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | 12 V/s recovery from 0.4 V | 0.9867752 to 0.9867859 | 2.603 to 3.513 | 2.609 to 3.519 | 0.987 to 0.987 | yes | yes |
| full_fs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.427 to 0.801 | -0.421 to 0.806 | 0.983 to 0.995 | yes | no |
| full_fs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.332 to 0.455 | 0.338 to 0.461 | 1.029 to 1.041 | yes | no |
| full_fs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -128.792 to 119.073 | -127.955 to 119.909 | 0.984 to 0.984 | yes | n/a |
| full_fs_27_108 | return from 0.60 V | n/a | 0.258 to 0.403 | 0.264 to 0.409 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | return from trip − 50 mV | n/a | 0.251 to 0.396 | 0.260 to 0.405 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | 12 V/s recovery from 0.4 V | 0.9841583 to 0.9841690 | 2.468 to 3.378 | 2.475 to 3.385 | 0.984 to 0.984 | yes | yes |
| full_fs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.739 to 0.489 | -0.703 to 0.525 | 0.977 to 0.989 | yes | no |
| full_fs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.329 to 0.452 | 0.335 to 0.458 | 1.026 to 1.038 | yes | no |
| full_fs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -128.792 to 119.073 | -127.955 to 119.909 | 0.984 to 0.984 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 0.210 to 0.355 | 0.216 to 0.361 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | return from trip − 50 mV | n/a | 0.203 to 0.348 | 0.210 to 0.354 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9841583 to 0.9841690 | 2.468 to 3.378 | 2.475 to 3.385 | 0.984 to 0.984 | yes | yes |
| full_fs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.739 to 0.489 | -0.703 to 0.525 | 0.977 to 0.989 | yes | no |
| full_fs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.329 to 0.452 | 0.335 to 0.458 | 1.026 to 1.038 | yes | no |
| full_fs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -127.493 to 120.372 | -126.774 to 121.091 | 0.984 to 0.984 | yes | n/a |
| full_fs_27_132 | return from 0.60 V | n/a | 0.181 to 0.326 | 0.186 to 0.331 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | return from trip − 50 mV | n/a | 0.173 to 0.318 | 0.178 to 0.323 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | 12 V/s recovery from 0.4 V | 0.9841583 to 0.9841690 | 2.468 to 3.378 | 2.475 to 3.385 | 0.984 to 0.984 | yes | yes |
| full_fs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.739 to 0.489 | -0.703 to 0.525 | 0.977 to 0.989 | yes | no |
| full_fs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.329 to 0.452 | 0.335 to 0.458 | 1.026 to 1.038 | yes | no |
| full_fs_125_108 | 12 V/s startup | 0.97734 to 0.98008 | -146.090 to 101.774 | -145.417 to 102.448 | 0.978 to 0.979 | yes | n/a |
| full_fs_125_108 | return from 0.60 V | n/a | 0.257 to 0.402 | 0.265 to 0.410 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | return from trip − 50 mV | n/a | 0.241 to 0.386 | 0.252 to 0.396 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | 12 V/s recovery from 0.4 V | 0.9784653 to 0.9784760 | 3.661 to 4.571 | 3.669 to 4.579 | 0.979 to 0.979 | yes | yes |
| full_fs_125_108 | 100 µs paused startup | 0.97734 to 0.98008 | -0.087 to 1.141 | -0.079 to 1.149 | 0.979 to 0.991 | yes | n/a |
| full_fs_125_108 | 10 µs paused startup | 0.97734 to 0.98008 | 0.335 to 0.458 | 0.343 to 0.465 | 1.021 to 1.033 | yes | no |
| full_fs_125_120 | 12 V/s startup | 0.97734 to 0.98008 | -141.122 to 106.743 | -141.090 to 106.775 | 0.978 to 0.979 | yes | n/a |
| full_fs_125_120 | return from 0.60 V | n/a | 0.211 to 0.356 | 0.218 to 0.362 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | return from trip − 50 mV | n/a | 0.193 to 0.338 | 0.202 to 0.347 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9784653 to 0.9784760 | 3.661 to 4.571 | 3.670 to 4.579 | 0.979 to 0.979 | yes | yes |
| full_fs_125_120 | 100 µs paused startup | 0.97734 to 0.98008 | -0.087 to 1.141 | -0.079 to 1.149 | 0.979 to 0.991 | yes | n/a |
| full_fs_125_120 | 10 µs paused startup | 0.97734 to 0.98008 | 0.335 to 0.458 | 0.343 to 0.465 | 1.021 to 1.033 | yes | no |
| full_fs_125_132 | 12 V/s startup | 0.97734 to 0.98008 | -149.724 to 98.141 | -148.888 to 98.977 | 0.978 to 0.979 | yes | n/a |
| full_fs_125_132 | return from 0.60 V | n/a | 0.183 to 0.328 | 0.189 to 0.334 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | return from trip − 50 mV | n/a | 0.165 to 0.310 | 0.172 to 0.317 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | 12 V/s recovery from 0.4 V | 0.9784653 to 0.9784760 | 3.661 to 4.571 | 3.669 to 4.579 | 0.979 to 0.979 | yes | yes |
| full_fs_125_132 | 100 µs paused startup | 0.97734 to 0.98008 | -0.087 to 1.141 | -0.079 to 1.149 | 0.979 to 0.991 | yes | n/a |
| full_fs_125_132 | 10 µs paused startup | 0.97734 to 0.98008 | 0.335 to 0.458 | 0.343 to 0.465 | 1.021 to 1.033 | yes | no |
| full_res_bcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -106.659 to 141.206 | -105.821 to 142.044 | 0.987 to 0.987 | yes | n/a |
| full_res_bcs_m40_108 | return from 0.60 V | n/a | 0.247 to 0.392 | 0.252 to 0.397 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | return from trip − 50 mV | n/a | 0.247 to 0.392 | 0.254 to 0.399 | 1.080 to 1.080 | yes | no |
| full_res_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9871704 to 0.9871811 | 2.626 to 3.536 | 2.631 to 3.541 | 0.987 to 0.987 | yes | yes |
| full_res_bcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.544 to 0.683 | -0.539 to 0.689 | 0.982 to 0.994 | yes | no |
| full_res_bcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.324 to 0.447 | 0.330 to 0.452 | 1.028 to 1.040 | yes | no |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -106.659 to 141.206 | -105.821 to 142.044 | 0.987 to 0.987 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 0.198 to 0.343 | 0.203 to 0.347 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 0.198 to 0.343 | 0.204 to 0.348 | 1.200 to 1.200 | yes | no |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9871704 to 0.9871811 | 2.626 to 3.536 | 2.631 to 3.541 | 0.987 to 0.987 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.544 to 0.683 | -0.539 to 0.689 | 0.982 to 0.994 | yes | no |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.324 to 0.447 | 0.330 to 0.452 | 1.028 to 1.040 | yes | no |
| full_res_bcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -100.969 to 146.896 | -100.867 to 146.998 | 0.987 to 0.987 | yes | n/a |
| full_res_bcs_m40_132 | return from 0.60 V | n/a | 0.168 to 0.313 | 0.172 to 0.317 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | return from trip − 50 mV | n/a | 0.167 to 0.312 | 0.172 to 0.317 | 1.320 to 1.320 | yes | no |
| full_res_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9871704 to 0.9871811 | 2.626 to 3.535 | 2.631 to 3.541 | 0.987 to 0.987 | yes | yes |
| full_res_bcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.544 to 0.683 | -0.539 to 0.689 | 0.982 to 0.994 | yes | no |
| full_res_bcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.324 to 0.447 | 0.330 to 0.452 | 1.028 to 1.040 | yes | no |
| full_res_bcs_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -206.658 to 41.207 | -205.820 to 42.044 | 0.986 to 0.986 | yes | n/a |
| full_res_bcs_27_108 | return from 0.60 V | n/a | 0.245 to 0.390 | 0.251 to 0.396 | 1.080 to 1.080 | yes | no |
| full_res_bcs_27_108 | return from trip − 50 mV | n/a | 0.244 to 0.389 | 0.252 to 0.397 | 1.080 to 1.080 | yes | no |
| full_res_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9859848 to 0.9859955 | 2.528 to 3.438 | 2.535 to 3.445 | 0.986 to 0.986 | yes | yes |
| full_res_bcs_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.502 to 0.726 | -0.496 to 0.732 | 0.982 to 0.994 | yes | no |
| full_res_bcs_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.309 to 0.432 | 0.315 to 0.438 | 1.026 to 1.038 | yes | no |
| full_res_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -206.658 to 41.207 | -205.820 to 42.044 | 0.986 to 0.986 | yes | n/a |
| full_res_bcs_27_120 | return from 0.60 V | n/a | 0.197 to 0.342 | 0.202 to 0.347 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | return from trip − 50 mV | n/a | 0.196 to 0.341 | 0.202 to 0.347 | 1.200 to 1.200 | yes | no |
| full_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9859741 to 0.9859848 | 3.418 to 4.328 | 3.425 to 4.335 | 0.986 to 0.986 | yes | yes |
| full_res_bcs_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.502 to 0.726 | -0.496 to 0.732 | 0.982 to 0.994 | yes | no |
| full_res_bcs_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.309 to 0.432 | 0.315 to 0.438 | 1.026 to 1.038 | yes | no |
| full_res_bcs_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -203.324 to 44.540 | -202.487 to 45.378 | 0.986 to 0.986 | yes | n/a |
| full_res_bcs_27_132 | return from 0.60 V | n/a | 0.168 to 0.313 | 0.173 to 0.318 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | return from trip − 50 mV | n/a | 0.166 to 0.311 | 0.171 to 0.316 | 1.320 to 1.320 | yes | no |
| full_res_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9859741 to 0.9859848 | 3.418 to 4.328 | 3.425 to 4.335 | 0.986 to 0.986 | yes | yes |
| full_res_bcs_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.502 to 0.726 | -0.496 to 0.732 | 0.982 to 0.994 | yes | no |
| full_res_bcs_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.309 to 0.432 | 0.315 to 0.438 | 1.026 to 1.038 | yes | no |
| full_res_bcs_125_108 | 12 V/s startup | 0.98281 to 0.98555 | -227.685 to 20.179 | -227.565 to 20.299 | 0.983 to 0.983 | yes | n/a |
| full_res_bcs_125_108 | return from 0.60 V | n/a | 0.251 to 0.395 | 0.258 to 0.403 | 1.080 to 1.080 | yes | no |
| full_res_bcs_125_108 | return from trip − 50 mV | n/a | 0.247 to 0.392 | 0.256 to 0.401 | 1.080 to 1.080 | yes | no |
| full_res_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9829086 to 0.9829193 | 3.921 to 4.831 | 3.928 to 4.838 | 0.983 to 0.983 | yes | yes |
| full_res_bcs_125_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.835 to 0.393 | -0.804 to 0.423 | 0.976 to 0.988 | yes | no |
| full_res_bcs_125_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.312 to 0.435 | 0.319 to 0.442 | 1.024 to 1.036 | yes | no |
| full_res_bcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -227.095 to 20.770 | -226.977 to 20.888 | 0.983 to 0.983 | yes | n/a |
| full_res_bcs_125_120 | return from 0.60 V | n/a | 0.203 to 0.348 | 0.210 to 0.355 | 1.200 to 1.200 | yes | no |
| full_res_bcs_125_120 | return from trip − 50 mV | n/a | 0.199 to 0.344 | 0.207 to 0.352 | 1.200 to 1.200 | yes | no |
| full_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9829086 to 0.9829193 | 3.921 to 4.831 | 3.928 to 4.838 | 0.983 to 0.983 | yes | yes |
| full_res_bcs_125_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.835 to 0.393 | -0.804 to 0.423 | 0.976 to 0.988 | yes | no |
| full_res_bcs_125_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.312 to 0.435 | 0.319 to 0.442 | 1.024 to 1.036 | yes | no |
| full_res_bcs_125_132 | 12 V/s startup | 0.98281 to 0.98555 | -226.159 to 21.705 | -226.122 to 21.743 | 0.983 to 0.983 | yes | n/a |
| full_res_bcs_125_132 | return from 0.60 V | n/a | 0.175 to 0.320 | 0.181 to 0.326 | 1.320 to 1.320 | yes | no |
| full_res_bcs_125_132 | return from trip − 50 mV | n/a | 0.170 to 0.315 | 0.177 to 0.322 | 1.320 to 1.320 | yes | no |
| full_res_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9829086 to 0.9829193 | 3.921 to 4.831 | 3.928 to 4.838 | 0.983 to 0.983 | yes | yes |
| full_res_bcs_125_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.835 to 0.393 | -0.804 to 0.423 | 0.976 to 0.988 | yes | no |
| full_res_bcs_125_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.312 to 0.435 | 0.319 to 0.442 | 1.024 to 1.036 | yes | no |
| full_res_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -126.662 to 121.203 | -125.830 to 122.035 | 0.987 to 0.987 | yes | n/a |
| full_res_wcs_m40_108 | return from 0.60 V | n/a | 0.322 to 0.467 | 0.328 to 0.472 | 1.080 to 1.080 | yes | no |
| full_res_wcs_m40_108 | return from trip − 50 mV | n/a | 0.303 to 0.448 | 0.311 to 0.456 | 1.080 to 1.080 | yes | no |
| full_res_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9868607 to 0.9868713 | 2.848 to 3.758 | 2.853 to 3.763 | 0.987 to 0.987 | yes | yes |
| full_res_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 0.014 to 1.242 | 0.020 to 1.248 | 0.989 to 1.001 | yes | n/a |
| full_res_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.377 to 0.500 | 0.382 to 0.505 | 1.034 to 1.046 | yes | no |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -126.662 to 121.203 | -125.830 to 122.035 | 0.987 to 0.987 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 0.265 to 0.410 | 0.269 to 0.414 | 1.200 to 1.200 | yes | no |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 0.245 to 0.389 | 0.251 to 0.396 | 1.200 to 1.200 | yes | no |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9868607 to 0.9868713 | 2.848 to 3.758 | 2.853 to 3.763 | 0.987 to 0.987 | yes | yes |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 0.014 to 1.242 | 0.019 to 1.247 | 0.989 to 1.001 | yes | n/a |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.377 to 0.500 | 0.382 to 0.505 | 1.034 to 1.046 | yes | no |
| full_res_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -125.765 to 122.099 | -125.731 to 122.134 | 0.987 to 0.987 | yes | n/a |
| full_res_wcs_m40_132 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.233 to 0.378 | 1.320 to 1.320 | yes | no |
| full_res_wcs_m40_132 | return from trip − 50 mV | n/a | 0.207 to 0.352 | 0.212 to 0.357 | 1.320 to 1.320 | yes | no |
| full_res_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9868607 to 0.9868713 | 2.848 to 3.758 | 2.853 to 3.763 | 0.987 to 0.987 | yes | yes |
| full_res_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 0.014 to 1.242 | 0.019 to 1.247 | 0.989 to 1.001 | yes | n/a |
| full_res_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.413 to 0.535 | 0.418 to 0.541 | 1.038 to 1.050 | yes | no |
| full_res_wcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -13.489 to 234.376 | -13.287 to 234.578 | 0.985 to 0.986 | yes | n/a |
| full_res_wcs_27_108 | return from 0.60 V | n/a | 0.312 to 0.457 | 0.318 to 0.463 | 1.080 to 1.080 | yes | no |
| full_res_wcs_27_108 | return from trip − 50 mV | n/a | 0.285 to 0.429 | 0.293 to 0.438 | 1.080 to 1.080 | yes | no |
| full_res_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9855148 to 0.9855255 | 3.794 to 4.704 | 3.800 to 4.710 | 0.986 to 0.986 | yes | yes |
| full_res_wcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.131 to 1.359 | 0.137 to 1.365 | 0.987 to 0.999 | yes | n/a |
| full_res_wcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.415 to 0.537 | 0.420 to 0.543 | 1.036 to 1.048 | yes | no |
| full_res_wcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -14.264 to 233.600 | -14.089 to 233.776 | 0.985 to 0.986 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 0.255 to 0.400 | 0.261 to 0.406 | 1.200 to 1.200 | yes | no |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 0.226 to 0.371 | 0.233 to 0.378 | 1.200 to 1.200 | yes | no |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9855148 to 0.9855255 | 3.794 to 4.704 | 3.800 to 4.710 | 0.986 to 0.986 | yes | yes |
| full_res_wcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.131 to 1.359 | 0.137 to 1.365 | 0.987 to 0.999 | yes | n/a |
| full_res_wcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.415 to 0.537 | 0.420 to 0.543 | 1.036 to 1.048 | yes | no |
| full_res_wcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -8.652 to 239.212 | -8.646 to 239.219 | 0.985 to 0.986 | yes | n/a |
| full_res_wcs_27_132 | return from 0.60 V | n/a | 0.221 to 0.366 | 0.226 to 0.371 | 1.320 to 1.320 | yes | no |
| full_res_wcs_27_132 | return from trip − 50 mV | n/a | 0.189 to 0.334 | 0.195 to 0.340 | 1.320 to 1.320 | yes | no |
| full_res_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9855148 to 0.9855255 | 3.794 to 4.704 | 3.800 to 4.710 | 0.986 to 0.986 | yes | yes |
| full_res_wcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.131 to 1.359 | 0.137 to 1.365 | 0.987 to 0.999 | yes | n/a |
| full_res_wcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.357 to 0.480 | 0.366 to 0.488 | 1.029 to 1.041 | yes | no |
| full_res_wcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -73.661 to 174.204 | -73.478 to 174.387 | 0.982 to 0.982 | yes | n/a |
| full_res_wcs_125_108 | return from 0.60 V | n/a | 0.295 to 0.440 | 0.302 to 0.447 | 1.080 to 1.080 | yes | no |
| full_res_wcs_125_108 | return from trip − 50 mV | n/a | 0.248 to 0.393 | 0.258 to 0.403 | 1.080 to 1.080 | yes | no |
| full_res_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9820328 to 0.9820435 | 4.342 to 5.252 | 4.349 to 5.259 | 0.982 to 0.982 | yes | yes |
| full_res_wcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.110 to 1.338 | 0.117 to 1.345 | 0.984 to 0.996 | yes | n/a |
| full_res_wcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.410 to 0.532 | 0.416 to 0.539 | 1.033 to 1.045 | yes | no |
| full_res_wcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -78.078 to 169.787 | -77.483 to 170.382 | 0.982 to 0.982 | yes | n/a |
| full_res_wcs_125_120 | return from 0.60 V | n/a | 0.238 to 0.383 | 0.244 to 0.389 | 1.200 to 1.200 | yes | no |
| full_res_wcs_125_120 | return from trip − 50 mV | n/a | 0.188 to 0.333 | 0.196 to 0.341 | 1.200 to 1.200 | yes | no |
| full_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9820435 to 0.9820541 | 3.452 to 4.362 | 3.459 to 4.369 | 0.982 to 0.982 | yes | yes |
| full_res_wcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.110 to 1.338 | 0.117 to 1.345 | 0.984 to 0.996 | yes | n/a |
| full_res_wcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.410 to 0.532 | 0.416 to 0.539 | 1.033 to 1.045 | yes | no |
| full_res_wcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -72.322 to 175.543 | -72.172 to 175.692 | 0.982 to 0.982 | yes | n/a |
| full_res_wcs_125_132 | return from 0.60 V | n/a | 0.204 to 0.349 | 0.210 to 0.355 | 1.320 to 1.320 | yes | no |
| full_res_wcs_125_132 | return from trip − 50 mV | n/a | 0.152 to 0.297 | 0.159 to 0.303 | 1.320 to 1.320 | yes | no |
| full_res_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9820328 to 0.9820435 | 4.342 to 5.252 | 4.349 to 5.259 | 0.982 to 0.982 | yes | yes |
| full_res_wcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.110 to 1.338 | 0.117 to 1.345 | 0.984 to 0.996 | yes | n/a |
| full_res_wcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.410 to 0.532 | 0.416 to 0.539 | 1.033 to 1.045 | yes | no |
| full_hbt_bcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -114.796 to 133.069 | -114.684 to 133.180 | 0.987 to 0.987 | yes | n/a |
| full_hbt_bcs_m40_108 | return from 0.60 V | n/a | 0.286 to 0.431 | 0.291 to 0.436 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_m40_108 | return from trip − 50 mV | n/a | 0.282 to 0.427 | 0.290 to 0.434 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_hbt_bcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_hbt_bcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_hbt_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -114.796 to 133.069 | -114.684 to 133.180 | 0.987 to 0.987 | yes | n/a |
| full_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.233 to 0.378 | 0.237 to 0.382 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | 0.229 to 0.374 | 0.235 to 0.380 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_hbt_bcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_hbt_bcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_hbt_bcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -123.325 to 124.539 | -122.488 to 125.377 | 0.987 to 0.987 | yes | n/a |
| full_hbt_bcs_m40_132 | return from 0.60 V | n/a | 0.200 to 0.345 | 0.204 to 0.349 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_m40_132 | return from trip − 50 mV | n/a | 0.195 to 0.340 | 0.200 to 0.345 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_hbt_bcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_hbt_bcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_hbt_bcs_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -226.657 to 21.207 | -225.820 to 22.044 | 0.986 to 0.986 | yes | n/a |
| full_hbt_bcs_27_108 | return from 0.60 V | n/a | 0.281 to 0.426 | 0.287 to 0.432 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_27_108 | return from trip − 50 mV | n/a | 0.274 to 0.419 | 0.282 to 0.427 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_hbt_bcs_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_hbt_bcs_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_hbt_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -226.657 to 21.207 | -225.820 to 22.044 | 0.986 to 0.986 | yes | n/a |
| full_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.235 to 0.379 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_27_120 | return from trip − 50 mV | n/a | 0.222 to 0.367 | 0.229 to 0.373 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_hbt_bcs_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_hbt_bcs_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_hbt_bcs_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -223.324 to 24.540 | -222.487 to 25.378 | 0.986 to 0.986 | yes | n/a |
| full_hbt_bcs_27_132 | return from 0.60 V | n/a | 0.198 to 0.343 | 0.203 to 0.347 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_27_132 | return from trip − 50 mV | n/a | 0.190 to 0.334 | 0.195 to 0.340 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_hbt_bcs_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_hbt_bcs_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_hbt_bcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -39.887 to 207.977 | -39.791 to 208.074 | 0.982 to 0.983 | yes | n/a |
| full_hbt_bcs_125_108 | return from 0.60 V | n/a | 0.281 to 0.425 | 0.288 to 0.433 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_125_108 | return from trip − 50 mV | n/a | 0.267 to 0.412 | 0.276 to 0.421 | 1.080 to 1.080 | yes | no |
| full_hbt_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_hbt_bcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_hbt_bcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_hbt_bcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -42.347 to 205.518 | -41.928 to 205.937 | 0.982 to 0.983 | yes | n/a |
| full_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.236 to 0.380 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_125_120 | return from trip − 50 mV | n/a | 0.215 to 0.360 | 0.223 to 0.368 | 1.200 to 1.200 | yes | no |
| full_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_hbt_bcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_hbt_bcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_hbt_bcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -38.250 to 209.615 | -38.129 to 209.736 | 0.982 to 0.983 | yes | n/a |
| full_hbt_bcs_125_132 | return from 0.60 V | n/a | 0.199 to 0.344 | 0.205 to 0.350 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_125_132 | return from trip − 50 mV | n/a | 0.183 to 0.328 | 0.190 to 0.334 | 1.320 to 1.320 | yes | no |
| full_hbt_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_hbt_bcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_hbt_bcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_hbt_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -114.796 to 133.069 | -114.684 to 133.180 | 0.987 to 0.987 | yes | n/a |
| full_hbt_wcs_m40_108 | return from 0.60 V | n/a | 0.286 to 0.431 | 0.291 to 0.436 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_m40_108 | return from trip − 50 mV | n/a | 0.282 to 0.427 | 0.290 to 0.434 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_hbt_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_hbt_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_hbt_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -114.796 to 133.069 | -114.684 to 133.180 | 0.987 to 0.987 | yes | n/a |
| full_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.233 to 0.378 | 0.237 to 0.382 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | 0.229 to 0.374 | 0.235 to 0.380 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_hbt_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_hbt_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_hbt_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -123.325 to 124.539 | -122.488 to 125.377 | 0.987 to 0.987 | yes | n/a |
| full_hbt_wcs_m40_132 | return from 0.60 V | n/a | 0.200 to 0.345 | 0.204 to 0.349 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_m40_132 | return from trip − 50 mV | n/a | 0.195 to 0.340 | 0.200 to 0.345 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.161 to 4.071 | 3.166 to 4.076 | 0.987 to 0.987 | yes | yes |
| full_hbt_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.828 to 0.400 | -0.788 to 0.439 | 0.979 to 0.991 | yes | no |
| full_hbt_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.329 to 0.452 | 0.334 to 0.457 | 1.028 to 1.040 | yes | no |
| full_hbt_wcs_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -226.657 to 21.207 | -225.820 to 22.044 | 0.986 to 0.986 | yes | n/a |
| full_hbt_wcs_27_108 | return from 0.60 V | n/a | 0.281 to 0.426 | 0.287 to 0.432 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_27_108 | return from trip − 50 mV | n/a | 0.274 to 0.419 | 0.282 to 0.427 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_hbt_wcs_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_hbt_wcs_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_hbt_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -226.657 to 21.207 | -225.820 to 22.044 | 0.986 to 0.986 | yes | n/a |
| full_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.235 to 0.379 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_27_120 | return from trip − 50 mV | n/a | 0.222 to 0.367 | 0.229 to 0.373 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_hbt_wcs_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_hbt_wcs_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_hbt_wcs_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -223.324 to 24.540 | -222.487 to 25.378 | 0.986 to 0.986 | yes | n/a |
| full_hbt_wcs_27_132 | return from 0.60 V | n/a | 0.198 to 0.343 | 0.203 to 0.347 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_27_132 | return from trip − 50 mV | n/a | 0.190 to 0.334 | 0.195 to 0.340 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.915 to 3.825 | 2.921 to 3.831 | 0.986 to 0.986 | yes | yes |
| full_hbt_wcs_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.501 to 0.727 | -0.495 to 0.733 | 0.982 to 0.994 | yes | no |
| full_hbt_wcs_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.349 to 0.472 | 0.355 to 0.478 | 1.031 to 1.043 | yes | no |
| full_hbt_wcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -39.887 to 207.977 | -39.791 to 208.074 | 0.982 to 0.983 | yes | n/a |
| full_hbt_wcs_125_108 | return from 0.60 V | n/a | 0.281 to 0.425 | 0.288 to 0.433 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_125_108 | return from trip − 50 mV | n/a | 0.267 to 0.412 | 0.276 to 0.421 | 1.080 to 1.080 | yes | no |
| full_hbt_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_hbt_wcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_hbt_wcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_hbt_wcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -42.347 to 205.518 | -41.928 to 205.937 | 0.982 to 0.983 | yes | n/a |
| full_hbt_wcs_125_120 | return from 0.60 V | n/a | 0.229 to 0.374 | 0.236 to 0.380 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_125_120 | return from trip − 50 mV | n/a | 0.215 to 0.360 | 0.223 to 0.368 | 1.200 to 1.200 | yes | no |
| full_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_hbt_wcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_hbt_wcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_hbt_wcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -38.250 to 209.615 | -38.129 to 209.736 | 0.982 to 0.983 | yes | n/a |
| full_hbt_wcs_125_132 | return from 0.60 V | n/a | 0.199 to 0.344 | 0.205 to 0.350 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_125_132 | return from trip − 50 mV | n/a | 0.183 to 0.328 | 0.190 to 0.334 | 1.320 to 1.320 | yes | no |
| full_hbt_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.987 to 4.897 | 3.994 to 4.904 | 0.983 to 0.983 | yes | yes |
| full_hbt_wcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.099 to 1.327 | 0.106 to 1.334 | 0.984 to 0.996 | yes | n/a |
| full_hbt_wcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.371 to 0.494 | 0.378 to 0.501 | 1.028 to 1.040 | yes | no |
| full_bcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -230.661 to 17.203 | -230.605 to 17.260 | 0.986 to 0.986 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 0.236 to 0.381 | 0.241 to 0.386 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 0.237 to 0.382 | 0.243 to 0.388 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9856216 to 0.9856323 | 2.402 to 3.312 | 2.407 to 3.317 | 0.986 to 0.986 | yes | yes |
| full_bcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.248 to 0.980 | -0.243 to 0.984 | 0.985 to 0.997 | yes | no |
| full_bcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.260 to 0.383 | 0.265 to 0.388 | 1.020 to 1.032 | yes | no |
| full_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -231.324 to 16.541 | -231.108 to 16.757 | 0.986 to 0.986 | yes | n/a |
| full_bcs_m40_120 | return from 0.60 V | n/a | 0.189 to 0.334 | 0.193 to 0.338 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | return from trip − 50 mV | n/a | 0.189 to 0.333 | 0.194 to 0.339 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9856216 to 0.9856323 | 2.402 to 3.312 | 2.407 to 3.317 | 0.986 to 0.986 | yes | yes |
| full_bcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.248 to 0.980 | -0.243 to 0.984 | 0.985 to 0.997 | yes | no |
| full_bcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.260 to 0.383 | 0.265 to 0.388 | 1.020 to 1.032 | yes | no |
| full_bcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -228.637 to 19.228 | -228.632 to 19.232 | 0.986 to 0.986 | yes | n/a |
| full_bcs_m40_132 | return from 0.60 V | n/a | 0.159 to 0.303 | 0.162 to 0.307 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | return from trip − 50 mV | n/a | 0.158 to 0.303 | 0.162 to 0.307 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9856216 to 0.9856323 | 2.403 to 3.312 | 2.407 to 3.317 | 0.986 to 0.986 | yes | yes |
| full_bcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.248 to 0.980 | -0.243 to 0.984 | 0.985 to 0.997 | yes | no |
| full_bcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.260 to 0.383 | 0.265 to 0.388 | 1.020 to 1.032 | yes | no |
| full_bcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -128.792 to 119.072 | -127.956 to 119.909 | 0.984 to 0.984 | yes | n/a |
| full_bcs_27_108 | return from 0.60 V | n/a | 0.235 to 0.380 | 0.240 to 0.385 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | return from trip − 50 mV | n/a | 0.234 to 0.379 | 0.241 to 0.386 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9841797 to 0.9841904 | 3.151 to 4.061 | 3.157 to 4.066 | 0.984 to 0.984 | yes | yes |
| full_bcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.713 to 0.515 | -0.675 to 0.553 | 0.977 to 0.989 | yes | no |
| full_bcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.254 to 0.377 | 0.261 to 0.384 | 1.017 to 1.029 | yes | no |
| full_bcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -128.792 to 119.072 | -127.956 to 119.909 | 0.984 to 0.984 | yes | n/a |
| full_bcs_27_120 | return from 0.60 V | n/a | 0.189 to 0.333 | 0.193 to 0.338 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | return from trip − 50 mV | n/a | 0.187 to 0.332 | 0.193 to 0.337 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9841797 to 0.9841904 | 3.151 to 4.061 | 3.157 to 4.066 | 0.984 to 0.984 | yes | yes |
| full_bcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.713 to 0.515 | -0.675 to 0.553 | 0.977 to 0.989 | yes | no |
| full_bcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.302 to 0.424 | 0.307 to 0.429 | 1.022 to 1.034 | yes | no |
| full_bcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -121.031 to 126.833 | -120.995 to 126.870 | 0.984 to 0.984 | yes | n/a |
| full_bcs_27_132 | return from 0.60 V | n/a | 0.160 to 0.304 | 0.164 to 0.309 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | return from trip − 50 mV | n/a | 0.157 to 0.302 | 0.162 to 0.307 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9841797 to 0.9841904 | 3.151 to 4.061 | 3.157 to 4.066 | 0.984 to 0.984 | yes | yes |
| full_bcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | -0.713 to 0.515 | -0.675 to 0.553 | 0.977 to 0.989 | yes | no |
| full_bcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.254 to 0.377 | 0.261 to 0.384 | 1.017 to 1.029 | yes | no |
| full_bcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -80.923 to 166.941 | -80.084 to 167.780 | 0.982 to 0.982 | yes | n/a |
| full_bcs_125_108 | return from 0.60 V | n/a | 0.244 to 0.389 | 0.250 to 0.395 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 0.241 to 0.386 | 0.250 to 0.395 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9820114 to 0.9820221 | 3.177 to 4.087 | 3.184 to 4.094 | 0.982 to 0.982 | yes | yes |
| full_bcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | -0.059 to 1.169 | -0.053 to 1.175 | 0.982 to 0.994 | yes | n/a |
| full_bcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 0.310 to 0.433 | 0.316 to 0.439 | 1.021 to 1.033 | yes | no |
| full_bcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -80.923 to 166.941 | -80.084 to 167.780 | 0.982 to 0.982 | yes | n/a |
| full_bcs_125_120 | return from 0.60 V | n/a | 0.197 to 0.342 | 0.203 to 0.348 | 1.200 to 1.200 | yes | no |
| full_bcs_125_120 | return from trip − 50 mV | n/a | 0.193 to 0.338 | 0.201 to 0.346 | 1.200 to 1.200 | yes | no |
| full_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9820114 to 0.9820221 | 3.177 to 4.087 | 3.184 to 4.094 | 0.982 to 0.982 | yes | yes |
| full_bcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | -0.059 to 1.169 | -0.053 to 1.175 | 0.982 to 0.994 | yes | n/a |
| full_bcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 0.310 to 0.433 | 0.316 to 0.439 | 1.021 to 1.033 | yes | no |
| full_bcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -72.699 to 175.166 | -72.692 to 175.172 | 0.982 to 0.982 | yes | n/a |
| full_bcs_125_132 | return from 0.60 V | n/a | 0.169 to 0.314 | 0.175 to 0.320 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 0.165 to 0.309 | 0.171 to 0.316 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9820114 to 0.9820221 | 3.177 to 4.087 | 3.184 to 4.094 | 0.982 to 0.982 | yes | yes |
| full_bcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | -0.059 to 1.169 | -0.053 to 1.175 | 0.982 to 0.994 | yes | n/a |
| full_bcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 0.310 to 0.433 | 0.316 to 0.439 | 1.021 to 1.033 | yes | no |
| full_wcs_m40_108 | 12 V/s startup | 0.98828 to 0.99102 | -234.457 to 13.408 | -233.520 to 14.345 | 0.988 to 0.988 | yes | n/a |
| full_wcs_m40_108 | return from 0.60 V | n/a | 0.342 to 0.487 | 0.348 to 0.493 | 1.080 to 1.080 | yes | no |
| full_wcs_m40_108 | return from trip − 50 mV | n/a | 0.329 to 0.474 | 0.338 to 0.483 | 1.080 to 1.080 | yes | no |
| full_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9883881 to 0.9883987 | 3.617 to 4.527 | 3.624 to 4.534 | 0.988 to 0.988 | yes | yes |
| full_wcs_m40_108 | 100 µs paused startup | 0.98828 to 0.99102 | -0.753 to 0.475 | -0.724 to 0.504 | 0.982 to 0.994 | yes | no |
| full_wcs_m40_108 | 10 µs paused startup | 0.98828 to 0.99102 | 0.425 to 0.548 | 0.431 to 0.554 | 1.043 to 1.055 | yes | no |
| full_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -234.528 to 13.337 | -233.695 to 14.169 | 0.988 to 0.988 | yes | n/a |
| full_wcs_m40_120 | return from 0.60 V | n/a | 0.283 to 0.428 | 0.288 to 0.432 | 1.200 to 1.200 | yes | no |
| full_wcs_m40_120 | return from trip − 50 mV | n/a | 0.269 to 0.414 | 0.276 to 0.421 | 1.200 to 1.200 | yes | no |
| full_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9883881 to 0.9883987 | 3.618 to 4.527 | 3.624 to 4.534 | 0.988 to 0.988 | yes | yes |
| full_wcs_m40_120 | 100 µs paused startup | 0.98828 to 0.99102 | -0.753 to 0.475 | -0.724 to 0.504 | 0.982 to 0.994 | yes | no |
| full_wcs_m40_120 | 10 µs paused startup | 0.98828 to 0.99102 | 0.425 to 0.548 | 0.431 to 0.554 | 1.043 to 1.055 | yes | no |
| full_wcs_m40_132 | 12 V/s startup | 0.98828 to 0.99102 | -233.073 to 14.792 | -232.343 to 15.522 | 0.988 to 0.988 | yes | n/a |
| full_wcs_m40_132 | return from 0.60 V | n/a | 0.247 to 0.392 | 0.251 to 0.396 | 1.320 to 1.320 | yes | no |
| full_wcs_m40_132 | return from trip − 50 mV | n/a | 0.233 to 0.377 | 0.238 to 0.383 | 1.320 to 1.320 | yes | no |
| full_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9883881 to 0.9883987 | 3.617 to 4.527 | 3.623 to 4.533 | 0.988 to 0.988 | yes | yes |
| full_wcs_m40_132 | 100 µs paused startup | 0.98828 to 0.99102 | -0.059 to 1.169 | -0.053 to 1.175 | 0.990 to 1.002 | yes | n/a |
| full_wcs_m40_132 | 10 µs paused startup | 0.98828 to 0.99102 | 0.425 to 0.548 | 0.431 to 0.554 | 1.043 to 1.055 | yes | no |
| full_wcs_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -96.658 to 151.206 | -95.820 to 152.045 | 0.987 to 0.987 | yes | n/a |
| full_wcs_27_108 | return from 0.60 V | n/a | 0.334 to 0.479 | 0.340 to 0.485 | 1.080 to 1.080 | yes | no |
| full_wcs_27_108 | return from trip − 50 mV | n/a | 0.314 to 0.459 | 0.324 to 0.469 | 1.080 to 1.080 | yes | no |
| full_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9872559 to 0.9872665 | 3.473 to 4.383 | 3.481 to 4.391 | 0.987 to 0.987 | yes | yes |
| full_wcs_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.741 to 0.487 | -0.695 to 0.532 | 0.980 to 0.992 | yes | no |
| full_wcs_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 0.429 to 0.552 | 0.436 to 0.559 | 1.041 to 1.053 | yes | no |
| full_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -96.658 to 151.206 | -95.820 to 152.045 | 0.987 to 0.987 | yes | n/a |
| full_wcs_27_120 | return from 0.60 V | n/a | 0.275 to 0.420 | 0.281 to 0.426 | 1.200 to 1.200 | yes | no |
| full_wcs_27_120 | return from trip − 50 mV | n/a | 0.255 to 0.400 | 0.263 to 0.407 | 1.200 to 1.200 | yes | no |
| full_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9872559 to 0.9872665 | 3.474 to 4.384 | 3.481 to 4.391 | 0.987 to 0.987 | yes | yes |
| full_wcs_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.741 to 0.487 | -0.695 to 0.532 | 0.980 to 0.992 | yes | no |
| full_wcs_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 0.429 to 0.552 | 0.436 to 0.559 | 1.041 to 1.053 | yes | no |
| full_wcs_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -94.584 to 153.280 | -93.813 to 154.051 | 0.987 to 0.987 | yes | n/a |
| full_wcs_27_132 | return from 0.60 V | n/a | 0.241 to 0.386 | 0.246 to 0.391 | 1.320 to 1.320 | yes | no |
| full_wcs_27_132 | return from trip − 50 mV | n/a | 0.219 to 0.364 | 0.225 to 0.370 | 1.320 to 1.320 | yes | no |
| full_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9872559 to 0.9872665 | 3.474 to 4.384 | 3.481 to 4.391 | 0.987 to 0.987 | yes | yes |
| full_wcs_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.741 to 0.487 | -0.695 to 0.532 | 0.980 to 0.992 | yes | no |
| full_wcs_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 0.429 to 0.552 | 0.436 to 0.559 | 1.041 to 1.053 | yes | no |
| full_wcs_125_108 | 12 V/s startup | 0.98281 to 0.98555 | -102.779 to 145.086 | -102.171 to 145.694 | 0.984 to 0.985 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 0.322 to 0.467 | 0.330 to 0.475 | 1.080 to 1.080 | yes | no |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 0.287 to 0.431 | 0.297 to 0.442 | 1.080 to 1.080 | yes | no |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9844574 to 0.9844681 | 3.860 to 4.770 | 3.869 to 4.779 | 0.985 to 0.985 | yes | yes |
| full_wcs_125_108 | 100 µs paused startup | 0.98281 to 0.98555 | -0.577 to 0.651 | -0.530 to 0.698 | 0.979 to 0.991 | yes | no |
| full_wcs_125_108 | 10 µs paused startup | 0.98281 to 0.98555 | 0.424 to 0.547 | 0.432 to 0.555 | 1.037 to 1.049 | yes | no |
| full_wcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -102.779 to 145.086 | -102.171 to 145.694 | 0.984 to 0.985 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 0.264 to 0.409 | 0.271 to 0.416 | 1.200 to 1.200 | yes | no |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 0.227 to 0.371 | 0.235 to 0.380 | 1.200 to 1.200 | yes | no |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9844574 to 0.9844681 | 3.860 to 4.770 | 3.869 to 4.779 | 0.985 to 0.985 | yes | yes |
| full_wcs_125_120 | 100 µs paused startup | 0.98281 to 0.98555 | -0.579 to 0.649 | -0.536 to 0.691 | 0.979 to 0.991 | yes | no |
| full_wcs_125_120 | 10 µs paused startup | 0.98281 to 0.98555 | 0.424 to 0.547 | 0.432 to 0.555 | 1.037 to 1.049 | yes | no |
| full_wcs_125_132 | 12 V/s startup | 0.98281 to 0.98555 | -105.458 to 142.406 | -104.620 to 143.244 | 0.984 to 0.985 | yes | n/a |
| full_wcs_125_132 | return from 0.60 V | n/a | 0.230 to 0.375 | 0.237 to 0.381 | 1.320 to 1.320 | yes | no |
| full_wcs_125_132 | return from trip − 50 mV | n/a | 0.189 to 0.334 | 0.197 to 0.341 | 1.320 to 1.320 | yes | no |
| full_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9844574 to 0.9844681 | 3.860 to 4.770 | 3.869 to 4.779 | 0.985 to 0.985 | yes | yes |
| full_wcs_125_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.093 to 1.321 | 0.101 to 1.329 | 0.987 to 0.999 | yes | n/a |
| full_wcs_125_132 | 10 µs paused startup | 0.98281 to 0.98555 | 0.424 to 0.547 | 0.432 to 0.555 | 1.037 to 1.049 | yes | no |
| nocap_tt_m40_120 | return from 0.60 V | n/a | 0.112 to 0.257 | 0.119 to 0.264 | 1.200 to 1.200 | yes | no |
| nocap_tt_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.026 to 3.936 | 3.034 to 3.944 | 0.987 to 0.987 | yes | yes |
| nocap_tt_27_120 | return from 0.60 V | n/a | 0.116 to 0.261 | 0.123 to 0.268 | 1.200 to 1.200 | yes | no |
| nocap_tt_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.787 to 3.697 | 2.796 to 3.706 | 0.986 to 0.986 | yes | yes |
| nocap_tt_125_120 | return from 0.60 V | n/a | 0.129 to 0.274 | 0.138 to 0.283 | 1.200 to 1.200 | yes | no |
| nocap_tt_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.881 to 4.791 | 3.891 to 4.801 | 0.983 to 0.983 | yes | yes |
| nocap_ss_m40_120 | return from 0.60 V | n/a | 0.116 to 0.261 | 0.124 to 0.269 | 1.200 to 1.200 | yes | no |
| nocap_ss_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9885483 to 0.9885590 | 2.533 to 3.443 | 2.541 to 3.451 | 0.989 to 0.989 | yes | yes |
| nocap_ss_27_120 | return from 0.60 V | n/a | 0.120 to 0.264 | 0.128 to 0.273 | 1.200 to 1.200 | yes | no |
| nocap_ss_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9874695 to 0.9874802 | 2.901 to 3.811 | 2.911 to 3.821 | 0.988 to 0.988 | yes | yes |
| nocap_ss_125_120 | return from 0.60 V | n/a | 0.130 to 0.275 | 0.140 to 0.284 | 1.200 to 1.200 | yes | no |
| nocap_ss_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9848419 to 0.9848526 | 3.595 to 4.505 | 3.606 to 4.516 | 0.985 to 0.985 | yes | yes |
| nocap_ff_m40_120 | return from 0.60 V | n/a | 0.109 to 0.254 | 0.115 to 0.260 | 1.200 to 1.200 | yes | no |
| nocap_ff_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9854614 to 0.9854721 | 2.761 to 3.671 | 2.769 to 3.678 | 0.986 to 0.986 | yes | yes |
| nocap_ff_27_120 | return from 0.60 V | n/a | 0.114 to 0.258 | 0.120 to 0.265 | 1.200 to 1.200 | yes | no |
| nocap_ff_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9839233 to 0.9839340 | 3.101 to 4.011 | 3.109 to 4.019 | 0.984 to 0.984 | yes | yes |
| nocap_ff_125_120 | return from 0.60 V | n/a | 0.131 to 0.275 | 0.140 to 0.285 | 1.200 to 1.200 | yes | no |
| nocap_ff_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9816910 to 0.9817017 | 3.060 to 3.969 | 3.078 to 3.988 | 0.982 to 0.982 | yes | yes |
| nocap_sf_m40_120 | return from 0.60 V | n/a | 0.123 to 0.268 | 0.130 to 0.275 | 1.200 to 1.200 | yes | no |
| nocap_sf_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9870956 to 0.9871063 | 2.487 to 3.397 | 2.495 to 3.405 | 0.987 to 0.987 | yes | yes |
| nocap_sf_27_120 | return from 0.60 V | n/a | 0.127 to 0.272 | 0.135 to 0.280 | 1.200 to 1.200 | yes | no |
| nocap_sf_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9859528 to 0.9859634 | 3.167 to 4.077 | 3.176 to 4.086 | 0.986 to 0.986 | yes | yes |
| nocap_sf_125_120 | return from 0.60 V | n/a | 0.141 to 0.285 | 0.149 to 0.294 | 1.200 to 1.200 | yes | no |
| nocap_sf_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9836456 to 0.9836563 | 3.816 to 4.726 | 3.826 to 4.736 | 0.984 to 0.984 | yes | yes |
| nocap_fs_m40_120 | return from 0.60 V | n/a | 0.102 to 0.246 | 0.109 to 0.253 | 1.200 to 1.200 | yes | no |
| nocap_fs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9867752 to 0.9867859 | 2.480 to 3.390 | 2.489 to 3.399 | 0.987 to 0.987 | yes | yes |
| nocap_fs_27_120 | return from 0.60 V | n/a | 0.105 to 0.250 | 0.113 to 0.258 | 1.200 to 1.200 | yes | no |
| nocap_fs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9841583 to 0.9841690 | 2.352 to 3.262 | 2.361 to 3.271 | 0.984 to 0.984 | yes | yes |
| nocap_fs_125_120 | return from 0.60 V | n/a | 0.118 to 0.263 | 0.128 to 0.273 | 1.200 to 1.200 | yes | no |
| nocap_fs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9784653 to 0.9784760 | 3.587 to 4.497 | 3.601 to 4.511 | 0.979 to 0.979 | yes | yes |
| nocap_res_bcs_m40_120 | return from 0.60 V | n/a | 0.099 to 0.244 | 0.106 to 0.251 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9871704 to 0.9871811 | 2.517 to 3.427 | 2.525 to 3.435 | 0.987 to 0.987 | yes | yes |
| nocap_res_bcs_27_120 | return from 0.60 V | n/a | 0.103 to 0.248 | 0.110 to 0.255 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9859848 to 0.9859955 | 2.425 to 3.335 | 2.434 to 3.344 | 0.986 to 0.986 | yes | yes |
| nocap_res_bcs_125_120 | return from 0.60 V | n/a | 0.115 to 0.260 | 0.124 to 0.269 | 1.200 to 1.200 | yes | no |
| nocap_res_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9829086 to 0.9829193 | 3.833 to 4.743 | 3.843 to 4.753 | 0.983 to 0.983 | yes | yes |
| nocap_res_wcs_m40_120 | return from 0.60 V | n/a | 0.125 to 0.270 | 0.132 to 0.277 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9868607 to 0.9868713 | 2.684 to 3.594 | 2.693 to 3.602 | 0.987 to 0.987 | yes | yes |
| nocap_res_wcs_27_120 | return from 0.60 V | n/a | 0.129 to 0.274 | 0.137 to 0.281 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9855255 to 0.9855362 | 2.748 to 3.658 | 2.758 to 3.667 | 0.986 to 0.986 | yes | yes |
| nocap_res_wcs_125_120 | return from 0.60 V | n/a | 0.143 to 0.287 | 0.152 to 0.297 | 1.200 to 1.200 | yes | no |
| nocap_res_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9820328 to 0.9820435 | 4.215 to 5.124 | 4.225 to 5.135 | 0.982 to 0.982 | yes | yes |
| nocap_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.112 to 0.257 | 0.119 to 0.264 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.026 to 3.936 | 3.034 to 3.944 | 0.987 to 0.987 | yes | yes |
| nocap_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.116 to 0.261 | 0.123 to 0.268 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.787 to 3.697 | 2.796 to 3.706 | 0.986 to 0.986 | yes | yes |
| nocap_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.129 to 0.274 | 0.138 to 0.283 | 1.200 to 1.200 | yes | no |
| nocap_hbt_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.881 to 4.791 | 3.891 to 4.801 | 0.983 to 0.983 | yes | yes |
| nocap_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.112 to 0.257 | 0.119 to 0.264 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9869995 to 0.9870102 | 3.026 to 3.936 | 3.034 to 3.944 | 0.987 to 0.987 | yes | yes |
| nocap_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.116 to 0.261 | 0.123 to 0.268 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9857391 to 0.9857498 | 2.787 to 3.697 | 2.796 to 3.706 | 0.986 to 0.986 | yes | yes |
| nocap_hbt_wcs_125_120 | return from 0.60 V | n/a | 0.129 to 0.274 | 0.138 to 0.283 | 1.200 to 1.200 | yes | no |
| nocap_hbt_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9824493 to 0.9824600 | 3.881 to 4.791 | 3.891 to 4.801 | 0.983 to 0.983 | yes | yes |
| nocap_bcs_m40_120 | return from 0.60 V | n/a | 0.096 to 0.241 | 0.102 to 0.247 | 1.200 to 1.200 | yes | no |
| nocap_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9856216 to 0.9856323 | 2.301 to 3.211 | 2.308 to 3.218 | 0.986 to 0.986 | yes | yes |
| nocap_bcs_27_120 | return from 0.60 V | n/a | 0.101 to 0.245 | 0.107 to 0.252 | 1.200 to 1.200 | yes | no |
| nocap_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9841797 to 0.9841904 | 3.056 to 3.966 | 3.064 to 3.973 | 0.984 to 0.984 | yes | yes |
| nocap_bcs_125_120 | return from 0.60 V | n/a | 0.116 to 0.261 | 0.126 to 0.271 | 1.200 to 1.200 | yes | no |
| nocap_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9820114 to 0.9820221 | 3.117 to 4.027 | 3.131 to 4.041 | 0.982 to 0.982 | yes | yes |
| nocap_wcs_m40_120 | return from 0.60 V | n/a | 0.129 to 0.274 | 0.137 to 0.282 | 1.200 to 1.200 | yes | no |
| nocap_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9883881 to 0.9883987 | 3.443 to 4.353 | 3.452 to 4.362 | 0.988 to 0.988 | yes | yes |
| nocap_wcs_27_120 | return from 0.60 V | n/a | 0.133 to 0.278 | 0.141 to 0.286 | 1.200 to 1.200 | yes | no |
| nocap_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9872559 to 0.9872665 | 3.309 to 4.218 | 3.319 to 4.229 | 0.987 to 0.987 | yes | yes |
| nocap_wcs_125_120 | return from 0.60 V | n/a | 0.144 to 0.289 | 0.154 to 0.298 | 1.200 to 1.200 | yes | no |
| nocap_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9844574 to 0.9844681 | 3.706 to 4.616 | 3.717 to 4.627 | 0.985 to 0.985 | yes | yes |
| nohys_tt_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -93.203 to 154.661 | -92.815 to 155.049 | 0.987 to 0.987 | yes | n/a |
| nohys_tt_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -195.199 to 52.665 | -192.224 to 55.640 | 0.986 to 0.986 | yes | n/a |
| nohys_tt_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -117.327 to 130.537 | -114.351 to 133.514 | 0.984 to 0.984 | yes | n/a |
| nohys_ss_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -193.070 to 54.795 | -190.089 to 57.775 | 0.989 to 0.989 | yes | n/a |
| nohys_ss_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -55.202 to 192.662 | -52.224 to 195.641 | 0.988 to 0.988 | yes | n/a |
| nohys_ss_125_120 | 12 V/s startup | 0.98555 to 0.98828 | -225.197 to 22.667 | -222.221 to 25.643 | 0.986 to 0.986 | yes | n/a |
| nohys_ff_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -225.199 to 22.666 | -222.225 to 25.639 | 0.986 to 0.986 | yes | n/a |
| nohys_ff_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -90.559 to 157.306 | -89.388 to 158.476 | 0.984 to 0.985 | yes | n/a |
| nohys_ff_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -197.314 to 50.551 | -194.322 to 53.543 | 0.983 to 0.983 | yes | n/a |
| nohys_sf_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -85.202 to 162.662 | -82.225 to 165.639 | 0.987 to 0.988 | yes | n/a |
| nohys_sf_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -177.196 to 70.668 | -177.148 to 70.716 | 0.986 to 0.986 | yes | n/a |
| nohys_sf_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -87.330 to 160.535 | -84.355 to 163.510 | 0.985 to 0.985 | yes | n/a |
| nohys_fs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -115.201 to 132.663 | -112.225 to 135.640 | 0.987 to 0.987 | yes | n/a |
| nohys_fs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -67.332 to 180.533 | -64.359 to 183.505 | 0.985 to 0.985 | yes | n/a |
| nohys_fs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -119.452 to 128.413 | -116.474 to 131.391 | 0.981 to 0.982 | yes | n/a |
| nohys_res_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -85.202 to 162.662 | -82.225 to 165.640 | 0.987 to 0.988 | yes | n/a |
| nohys_res_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -175.200 to 72.665 | -172.224 to 75.640 | 0.986 to 0.986 | yes | n/a |
| nohys_res_bcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -87.327 to 160.538 | -84.347 to 163.518 | 0.985 to 0.985 | yes | n/a |
| nohys_res_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -105.202 to 142.663 | -102.225 to 145.640 | 0.987 to 0.987 | yes | n/a |
| nohys_res_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -215.199 to 32.666 | -212.224 to 35.640 | 0.986 to 0.986 | yes | n/a |
| nohys_res_wcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -157.326 to 90.539 | -154.349 to 93.515 | 0.984 to 0.984 | yes | n/a |
| nohys_hbt_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -93.203 to 154.661 | -92.815 to 155.049 | 0.987 to 0.987 | yes | n/a |
| nohys_hbt_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -195.199 to 52.665 | -192.224 to 55.640 | 0.986 to 0.986 | yes | n/a |
| nohys_hbt_bcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -117.327 to 130.537 | -114.351 to 133.514 | 0.984 to 0.984 | yes | n/a |
| nohys_hbt_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -93.203 to 154.661 | -92.815 to 155.049 | 0.987 to 0.987 | yes | n/a |
| nohys_hbt_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -195.199 to 52.665 | -192.224 to 55.640 | 0.986 to 0.986 | yes | n/a |
| nohys_hbt_wcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -117.327 to 130.537 | -114.351 to 133.514 | 0.984 to 0.984 | yes | n/a |
| nohys_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -205.199 to 42.665 | -202.225 to 45.639 | 0.986 to 0.986 | yes | n/a |
| nohys_bcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -67.332 to 180.532 | -64.360 to 183.505 | 0.985 to 0.985 | yes | n/a |
| nohys_bcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -157.315 to 90.550 | -154.322 to 93.542 | 0.984 to 0.984 | yes | n/a |
| nohys_wcs_m40_120 | 12 V/s startup | 0.98828 to 0.99102 | -213.069 to 34.795 | -210.089 to 37.775 | 0.988 to 0.989 | yes | n/a |
| nohys_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -75.202 to 172.663 | -72.224 to 175.641 | 0.987 to 0.988 | yes | n/a |
| nohys_wcs_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -27.332 to 220.532 | -24.357 to 223.508 | 0.985 to 0.985 | yes | n/a |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_bcs_125_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0566946, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ff_27_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.000181886, timestep = 6.25e-19: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ff_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0569869, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_27_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0571609, timestep = 2.5e-17: trouble with node "xdut.cmp_b"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_ss_m40_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0572482, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_m40_132`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0823679, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_wcs_27_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0571338, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_wcs_m40_108`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0823545, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_wcs_m40_132`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.000182398, timestep = 6.25e-19: trouble with node "xdut.rb2"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `nocap_sf_125_120`: 18 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 7.27655e-05, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 18 at `reltol=1.2e-3`
- `nocap_ss_m40_120`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0572485, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-30-csn05-campaign/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-30-csn05-campaign/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
