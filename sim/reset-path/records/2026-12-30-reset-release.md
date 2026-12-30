# Record 2026-12-30-reset-release: por_reset reset-path characterization

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `4491616d446fee1ee442415dd9dd973a821b40eaf0405d7673bb3aea081cb6e8`.
<!-- reset-path-verified-units: ["full_bcs_125_108", "full_bcs_125_120", "full_bcs_125_132", "full_bcs_27_108", "full_bcs_27_120", "full_bcs_27_132", "full_bcs_m40_108", "full_bcs_m40_120", "full_bcs_m40_132", "full_ff_125_108", "full_ff_125_120", "full_ff_125_132", "full_ff_27_108", "full_ff_27_120", "full_ff_27_132", "full_ff_m40_108", "full_ff_m40_120", "full_ff_m40_132", "full_fs_125_108", "full_fs_125_120", "full_fs_125_132", "full_fs_27_108", "full_fs_27_120", "full_fs_27_132", "full_fs_m40_108", "full_fs_m40_120", "full_fs_m40_132", "full_hbt_bcs_125_108", "full_hbt_bcs_125_120", "full_hbt_bcs_125_132", "full_hbt_bcs_27_108", "full_hbt_bcs_27_120", "full_hbt_bcs_27_132", "full_hbt_bcs_m40_108", "full_hbt_bcs_m40_120", "full_hbt_bcs_m40_132", "full_hbt_wcs_125_108", "full_hbt_wcs_125_120", "full_hbt_wcs_125_132", "full_hbt_wcs_27_108", "full_hbt_wcs_27_120", "full_hbt_wcs_27_132", "full_hbt_wcs_m40_108", "full_hbt_wcs_m40_120", "full_hbt_wcs_m40_132", "full_res_bcs_125_108", "full_res_bcs_125_120", "full_res_bcs_125_132", "full_res_bcs_27_108", "full_res_bcs_27_120", "full_res_bcs_27_132", "full_res_bcs_m40_108", "full_res_bcs_m40_120", "full_res_bcs_m40_132", "full_res_wcs_125_108", "full_res_wcs_125_120", "full_res_wcs_125_132", "full_res_wcs_27_108", "full_res_wcs_27_120", "full_res_wcs_27_132", "full_res_wcs_m40_108", "full_res_wcs_m40_120", "full_res_wcs_m40_132", "full_sf_125_108", "full_sf_125_120", "full_sf_125_132", "full_sf_27_108", "full_sf_27_120", "full_sf_27_132", "full_sf_m40_108", "full_sf_m40_120", "full_sf_m40_132", "full_ss_125_108", "full_ss_125_120", "full_ss_125_132", "full_ss_27_108", "full_ss_27_120", "full_ss_27_132", "full_ss_m40_108", "full_ss_m40_120", "full_ss_m40_132", "full_tt_125_108", "full_tt_125_120", "full_tt_125_132", "full_tt_27_108", "full_tt_27_120", "full_tt_27_132", "full_tt_m40_108", "full_tt_m40_120", "full_tt_m40_132", "full_wcs_125_108", "full_wcs_125_120", "full_wcs_125_132", "full_wcs_27_108", "full_wcs_27_120", "full_wcs_27_132", "full_wcs_m40_108", "full_wcs_m40_120", "full_wcs_m40_132", "nocap_bcs_125_120", "nocap_bcs_27_120", "nocap_bcs_m40_120", "nocap_ff_125_120", "nocap_ff_27_120", "nocap_ff_m40_120", "nocap_fs_125_120", "nocap_fs_27_120", "nocap_fs_m40_120", "nocap_hbt_bcs_125_120", "nocap_hbt_bcs_27_120", "nocap_hbt_bcs_m40_120", "nocap_hbt_wcs_125_120", "nocap_hbt_wcs_27_120", "nocap_hbt_wcs_m40_120", "nocap_res_bcs_125_120", "nocap_res_bcs_27_120", "nocap_res_bcs_m40_120", "nocap_res_wcs_125_120", "nocap_res_wcs_27_120", "nocap_res_wcs_m40_120", "nocap_sf_125_120", "nocap_sf_27_120", "nocap_sf_m40_120", "nocap_ss_125_120", "nocap_ss_27_120", "nocap_ss_m40_120", "nocap_tt_125_120", "nocap_tt_27_120", "nocap_tt_m40_120", "nocap_wcs_125_120", "nocap_wcs_27_120", "nocap_wcs_m40_120", "nohys_bcs_125_120", "nohys_bcs_27_120", "nohys_bcs_m40_120", "nohys_ff_125_120", "nohys_ff_27_120", "nohys_ff_m40_120", "nohys_fs_125_120", "nohys_fs_27_120", "nohys_fs_m40_120", "nohys_hbt_bcs_125_120", "nohys_hbt_bcs_27_120", "nohys_hbt_bcs_m40_120", "nohys_hbt_wcs_125_120", "nohys_hbt_wcs_27_120", "nohys_hbt_wcs_m40_120", "nohys_res_bcs_125_120", "nohys_res_bcs_27_120", "nohys_res_bcs_m40_120", "nohys_res_wcs_125_120", "nohys_res_wcs_27_120", "nohys_res_wcs_m40_120", "nohys_sf_125_120", "nohys_sf_27_120", "nohys_sf_m40_120", "nohys_ss_125_120", "nohys_ss_27_120", "nohys_ss_m40_120", "nohys_tt_125_120", "nohys_tt_27_120", "nohys_tt_m40_120", "nohys_wcs_125_120", "nohys_wcs_27_120", "nohys_wcs_m40_120"] -->
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (local-parallel), nocap (local-parallel), nohys (local-parallel)
- Job `full/00`: local ngspice, pool of 2.
- Job `full/01`: local ngspice, pool of 2.
- Job `full/02`: local ngspice, pool of 2.
- Job `full/03`: local ngspice, pool of 2.
- Job `full/04`: local ngspice, pool of 2.
- Job `full/05`: local ngspice, pool of 2.
- Job `full/06`: local ngspice, pool of 2.
- Job `full/07`: local ngspice, pool of 2.
- Job `full/08`: local ngspice, pool of 2.
- Job `full/09`: local ngspice, pool of 2.
- Job `full/10`: local ngspice, pool of 2.
- Job `full/11`: local ngspice, pool of 2.
- Job `full/12`: local ngspice, pool of 2.
- Job `full/13`: local ngspice, pool of 2.
- Job `full/14`: local ngspice, pool of 2.
- Job `full/15`: local ngspice, pool of 2.
- Job `full/16`: local ngspice, pool of 2.
- Job `full/17`: local ngspice, pool of 2.
- Job `full/18`: local ngspice, pool of 2.
- Job `full/19`: local ngspice, pool of 2.
- Job `full/20`: local ngspice, pool of 2.
- Job `full/21`: local ngspice, pool of 2.
- Job `full/22`: local ngspice, pool of 2.
- Job `full/23`: local ngspice, pool of 2.
- Job `full/24`: local ngspice, pool of 2.
- Job `full/25`: local ngspice, pool of 2.
- Job `full/26`: local ngspice, pool of 2.
- Job `full/27`: local ngspice, pool of 2.
- Job `full/28`: local ngspice, pool of 2.
- Job `full/29`: local ngspice, pool of 2.
- Job `full/30`: local ngspice, pool of 2.
- Job `full/31`: local ngspice, pool of 2.
- Job `full/32`: local ngspice, pool of 2.
- Job `full/33`: local ngspice, pool of 2.
- Job `full/34`: local ngspice, pool of 2.
- Job `full/35`: local ngspice, pool of 2.
- Job `full/36`: local ngspice, pool of 2.
- Job `full/37`: local ngspice, pool of 2.
- Job `full/38`: local ngspice, pool of 2.
- Job `full/39`: local ngspice, pool of 2.
- Job `full/40`: local ngspice, pool of 2.
- Job `full/41`: local ngspice, pool of 2.
- Job `full/42`: local ngspice, pool of 2.
- Job `full/43`: local ngspice, pool of 2.
- Job `full/44`: local ngspice, pool of 2.
- Job `full/45`: local ngspice, pool of 2.
- Job `full/46`: local ngspice, pool of 2.
- Job `full/47`: local ngspice, pool of 2.
- Job `full/48`: local ngspice, pool of 2.
- Job `full/49`: local ngspice, pool of 2.
- Job `nocap/50`: local ngspice, pool of 2.
- Job `nocap/51`: local ngspice, pool of 2.
- Job `nocap/52`: local ngspice, pool of 2.
- Job `nocap/53`: local ngspice, pool of 2.
- Job `nocap/54`: local ngspice, pool of 2.
- Job `nocap/55`: local ngspice, pool of 2.
- Job `nocap/56`: local ngspice, pool of 2.
- Job `nocap/57`: local ngspice, pool of 2.
- Job `nocap/58`: local ngspice, pool of 2.
- Job `nocap/59`: local ngspice, pool of 2.
- Job `nocap/60`: local ngspice, pool of 2.
- Job `nocap/61`: local ngspice, pool of 2.
- Job `nocap/62`: local ngspice, pool of 2.
- Job `nocap/63`: local ngspice, pool of 2.
- Job `nocap/64`: local ngspice, pool of 2.
- Job `nocap/65`: local ngspice, pool of 2.
- Job `nocap/66`: local ngspice, pool of 2.
- Job `nohys/00`: local ngspice, pool of 2.
- Job `nohys/01`: local ngspice, pool of 2.
- Job `nohys/02`: local ngspice, pool of 2.
- Job `nohys/03`: local ngspice, pool of 2.
- Job `nohys/04`: local ngspice, pool of 2.
- Job `nohys/05`: local ngspice, pool of 2.
- Job `nohys/06`: local ngspice, pool of 2.
- Job `nohys/07`: local ngspice, pool of 2.
- Job `nohys/08`: local ngspice, pool of 2.
- Job `nohys/09`: local ngspice, pool of 2.
- Job `nohys/10`: local ngspice, pool of 2.
- Job `nohys/11`: local ngspice, pool of 2.
- Job `nohys/12`: local ngspice, pool of 2.
- Job `nohys/13`: local ngspice, pool of 2.
- Job `nohys/14`: local ngspice, pool of 2.
- Job `nohys/15`: local ngspice, pool of 2.
- Job `nohys/16`: local ngspice, pool of 2.
- Job `nohys/17`: local ngspice, pool of 2.
- Job `nohys/18`: local ngspice, pool of 2.
- Job `nohys/19`: local ngspice, pool of 2.
- Job `nohys/20`: local ngspice, pool of 2.
- Job `nohys/21`: local ngspice, pool of 2.
- Job `nohys/22`: local ngspice, pool of 2.
- Job `nohys/23`: local ngspice, pool of 2.
- Job `nohys/24`: local ngspice, pool of 2.
- Job `nohys/25`: local ngspice, pool of 2.
- Job `nohys/26`: local ngspice, pool of 2.
- Job `nohys/27`: local ngspice, pool of 2.
- Job `nohys/28`: local ngspice, pool of 2.
- Job `nohys/29`: local ngspice, pool of 2.
- Job `nohys/30`: local ngspice, pool of 2.
- Job `nohys/31`: local ngspice, pool of 2.
- Job `nohys/32`: local ngspice, pool of 2.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 99 in this record and 0 in earlier records. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_108 | 9.901 | 0.9799393 to 0.9799500 | 13.772 to 14.682 | 13.779 to 14.689 | 0.980 to 0.980 | within |
| full_bcs_125_120 | 9.901 | 0.9799393 to 0.9799500 | 13.772 to 14.682 | 13.779 to 14.689 | 0.980 to 0.980 | within |
| full_bcs_125_132 | 9.901 | 0.9799393 to 0.9799500 | 13.772 to 14.682 | 13.779 to 14.689 | 0.980 to 0.980 | within |
| full_bcs_27_108 | 9.901 | 0.9830368 to 0.9830475 | 7.975 to 8.885 | 7.980 to 8.890 | 0.983 to 0.983 | within |
| full_bcs_27_120 | 9.901 | 0.9830368 to 0.9830475 | 7.975 to 8.885 | 7.980 to 8.890 | 0.983 to 0.983 | within |
| full_bcs_27_132 | 9.901 | 0.9830368 to 0.9830475 | 7.975 to 8.885 | 7.980 to 8.890 | 0.983 to 0.983 | within |
| full_bcs_m40_108 | 9.901 | 0.9849915 to 0.9850021 | 7.532 to 8.442 | 7.537 to 8.447 | 0.985 to 0.985 | within |
| full_bcs_m40_120 | 9.901 | 0.9849915 to 0.9850021 | 7.532 to 8.442 | 7.537 to 8.447 | 0.985 to 0.985 | within |
| full_bcs_m40_132 | 9.901 | 0.9849808 to 0.9849915 | 8.422 to 9.332 | 8.427 to 9.337 | 0.985 to 0.985 | within |
| full_ff_125_108 | 9.901 | 0.9796188 to 0.9796295 | 17.838 to 18.747 | 17.844 to 18.754 | 0.980 to 0.980 | within |
| full_ff_125_120 | 9.901 | 0.9796188 to 0.9796295 | 17.838 to 18.747 | 17.844 to 18.754 | 0.980 to 0.980 | within |
| full_ff_125_132 | 9.901 | 0.9796188 to 0.9796295 | 17.838 to 18.748 | 17.845 to 18.754 | 0.980 to 0.980 | within |
| full_ff_27_108 | 9.901 | 0.9827805 to 0.9827911 | 8.170 to 9.080 | 8.175 to 9.085 | 0.983 to 0.983 | within |
| full_ff_27_120 | 9.901 | 0.9827805 to 0.9827911 | 8.170 to 9.080 | 8.175 to 9.085 | 0.983 to 0.983 | within |
| full_ff_27_132 | 9.901 | 0.9827805 to 0.9827911 | 8.170 to 9.079 | 8.175 to 9.085 | 0.983 to 0.983 | within |
| full_ff_m40_108 | 9.901 | 0.9848526 to 0.9848633 | 9.348 to 10.258 | 9.353 to 10.263 | 0.985 to 0.985 | within |
| full_ff_m40_120 | 9.901 | 0.9848633 to 0.9848740 | 8.458 to 9.368 | 8.462 to 9.372 | 0.985 to 0.985 | within |
| full_ff_m40_132 | 9.901 | 0.9848526 to 0.9848633 | 9.348 to 10.258 | 9.353 to 10.262 | 0.985 to 0.985 | within |
| full_fs_125_108 | 9.901 | 0.9741394 to 0.9741501 | 13.104 to 14.014 | 13.113 to 14.022 | 0.974 to 0.974 | within |
| full_fs_125_120 | 9.901 | 0.9741394 to 0.9741501 | 13.104 to 14.014 | 13.113 to 14.023 | 0.974 to 0.974 | within |
| full_fs_125_132 | 9.901 | 0.9741394 to 0.9741501 | 13.104 to 14.014 | 13.112 to 14.022 | 0.974 to 0.974 | within |
| full_fs_27_108 | 9.901 | 0.9821075 to 0.9821182 | 8.145 to 9.055 | 8.152 to 9.061 | 0.982 to 0.982 | within |
| full_fs_27_120 | 9.901 | 0.9821075 to 0.9821182 | 8.145 to 9.055 | 8.152 to 9.061 | 0.982 to 0.982 | within |
| full_fs_27_132 | 9.901 | 0.9820969 to 0.9821075 | 9.035 to 9.945 | 9.042 to 9.952 | 0.982 to 0.982 | within |
| full_fs_m40_108 | 9.901 | 0.9860168 to 0.9860275 | 9.695 to 10.605 | 9.700 to 10.610 | 0.986 to 0.986 | within |
| full_fs_m40_120 | 9.901 | 0.9860168 to 0.9860275 | 9.694 to 10.604 | 9.700 to 10.610 | 0.986 to 0.986 | within |
| full_fs_m40_132 | 9.901 | 0.9860168 to 0.9860275 | 9.694 to 10.604 | 9.700 to 10.610 | 0.986 to 0.986 | within |
| full_hbt_bcs_125_108 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_hbt_bcs_125_120 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_hbt_bcs_125_132 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_hbt_bcs_27_108 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_hbt_bcs_27_120 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_hbt_bcs_27_132 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_hbt_bcs_m40_108 | 9.901 | 0.9863480 to 0.9863586 | 10.404 to 11.313 | 10.409 to 11.319 | 0.986 to 0.986 | within |
| full_hbt_bcs_m40_120 | 9.901 | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.429 | 0.986 to 0.986 | within |
| full_hbt_bcs_m40_132 | 9.901 | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.428 | 0.986 to 0.986 | within |
| full_hbt_wcs_125_108 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_hbt_wcs_125_120 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_hbt_wcs_125_132 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_hbt_wcs_27_108 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_hbt_wcs_27_120 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_hbt_wcs_27_132 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_hbt_wcs_m40_108 | 9.901 | 0.9863480 to 0.9863586 | 10.404 to 11.313 | 10.409 to 11.319 | 0.986 to 0.986 | within |
| full_hbt_wcs_m40_120 | 9.901 | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.429 | 0.986 to 0.986 | within |
| full_hbt_wcs_m40_132 | 9.901 | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.428 | 0.986 to 0.986 | within |
| full_res_bcs_125_108 | 9.901 | 0.9806335 to 0.9806442 | 9.748 to 10.658 | 9.756 to 10.666 | 0.981 to 0.981 | within |
| full_res_bcs_125_120 | 9.901 | 0.9806442 to 0.9806549 | 8.858 to 9.768 | 8.866 to 9.776 | 0.981 to 0.981 | within |
| full_res_bcs_125_132 | 9.901 | 0.9806442 to 0.9806549 | 8.858 to 9.768 | 8.866 to 9.775 | 0.981 to 0.981 | within |
| full_res_bcs_27_108 | 9.901 | 0.9849380 to 0.9849487 | 8.781 to 9.691 | 8.787 to 9.697 | 0.985 to 0.985 | within |
| full_res_bcs_27_120 | 9.901 | 0.9849380 to 0.9849487 | 8.781 to 9.691 | 8.787 to 9.697 | 0.985 to 0.985 | within |
| full_res_bcs_27_132 | 9.901 | 0.9849380 to 0.9849487 | 8.781 to 9.691 | 8.787 to 9.697 | 0.985 to 0.985 | within |
| full_res_bcs_m40_108 | 9.901 | 0.9864975 to 0.9865082 | 8.481 to 9.391 | 8.486 to 9.396 | 0.987 to 0.987 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9864975 to 0.9865082 | 8.481 to 9.391 | 8.486 to 9.396 | 0.987 to 0.987 | within |
| full_res_bcs_m40_132 | 9.901 | 0.9864975 to 0.9865082 | 8.481 to 9.391 | 8.486 to 9.396 | 0.987 to 0.987 | within |
| full_res_wcs_125_108 | 9.901 | 0.9796722 to 0.9796829 | 11.782 to 12.692 | 11.789 to 12.699 | 0.980 to 0.980 | within |
| full_res_wcs_125_120 | 9.901 | 0.9796722 to 0.9796829 | 11.782 to 12.692 | 11.789 to 12.699 | 0.980 to 0.980 | within |
| full_res_wcs_125_132 | 9.901 | 0.9796722 to 0.9796829 | 11.781 to 12.691 | 11.789 to 12.699 | 0.980 to 0.980 | within |
| full_res_wcs_27_108 | 9.901 | 0.9845108 to 0.9845215 | 10.047 to 10.957 | 10.054 to 10.963 | 0.985 to 0.985 | within |
| full_res_wcs_27_120 | 9.901 | 0.9845108 to 0.9845215 | 10.047 to 10.957 | 10.054 to 10.963 | 0.985 to 0.985 | within |
| full_res_wcs_27_132 | 9.901 | 0.9845108 to 0.9845215 | 10.047 to 10.957 | 10.054 to 10.964 | 0.985 to 0.985 | within |
| full_res_wcs_m40_108 | 9.901 | 0.9862305 to 0.9862411 | 11.223 to 12.133 | 11.228 to 12.138 | 0.986 to 0.986 | within |
| full_res_wcs_m40_120 | 9.901 | 0.9862305 to 0.9862411 | 11.223 to 12.133 | 11.228 to 12.138 | 0.986 to 0.986 | within |
| full_res_wcs_m40_132 | 9.901 | 0.9862305 to 0.9862411 | 11.223 to 12.133 | 11.228 to 12.138 | 0.986 to 0.986 | within |
| full_sf_125_108 | 9.901 | 0.9820648 to 0.9820755 | 9.382 to 10.292 | 9.389 to 10.299 | 0.982 to 0.982 | within |
| full_sf_125_120 | 9.901 | 0.9820541 to 0.9820648 | 10.272 to 11.182 | 10.279 to 11.189 | 0.982 to 0.982 | within |
| full_sf_125_132 | 9.901 | 0.9820541 to 0.9820648 | 10.272 to 11.182 | 10.279 to 11.189 | 0.982 to 0.982 | within |
| full_sf_27_108 | 9.901 | 0.9850235 to 0.9850342 | 9.678 to 10.588 | 9.684 to 10.594 | 0.985 to 0.985 | within |
| full_sf_27_120 | 9.901 | 0.9850235 to 0.9850342 | 9.678 to 10.588 | 9.684 to 10.594 | 0.985 to 0.985 | within |
| full_sf_27_132 | 9.901 | 0.9850235 to 0.9850342 | 9.678 to 10.588 | 9.684 to 10.594 | 0.985 to 0.985 | within |
| full_sf_m40_108 | 9.901 | 0.9864548 to 0.9864655 | 10.237 to 11.147 | 10.242 to 11.152 | 0.987 to 0.987 | within |
| full_sf_m40_120 | 9.901 | 0.9864548 to 0.9864655 | 10.237 to 11.147 | 10.242 to 11.152 | 0.987 to 0.987 | within |
| full_sf_m40_132 | 9.901 | 0.9864548 to 0.9864655 | 10.237 to 11.147 | 10.242 to 11.152 | 0.987 to 0.987 | within |
| full_ss_125_108 | 9.901 | 0.9828979 to 0.9829086 | 9.763 to 10.673 | 9.771 to 10.681 | 0.983 to 0.983 | within |
| full_ss_125_120 | 9.901 | 0.9828979 to 0.9829086 | 9.763 to 10.673 | 9.771 to 10.681 | 0.983 to 0.983 | within |
| full_ss_125_132 | 9.901 | 0.9828979 to 0.9829086 | 9.763 to 10.673 | 9.771 to 10.681 | 0.983 to 0.983 | within |
| full_ss_27_108 | 9.901 | 0.9864868 to 0.9864975 | 10.380 to 11.290 | 10.387 to 11.297 | 0.987 to 0.987 | within |
| full_ss_27_120 | 9.901 | 0.9864868 to 0.9864975 | 10.380 to 11.290 | 10.387 to 11.297 | 0.987 to 0.987 | within |
| full_ss_27_132 | 9.901 | 0.9864868 to 0.9864975 | 10.380 to 11.289 | 10.387 to 11.297 | 0.987 to 0.987 | within |
| full_ss_m40_108 | 9.901 | 0.9878647 to 0.9878754 | 10.948 to 11.858 | 10.955 to 11.865 | 0.988 to 0.988 | within |
| full_ss_m40_120 | 9.901 | 0.9878647 to 0.9878754 | 10.948 to 11.857 | 10.954 to 11.864 | 0.988 to 0.988 | within |
| full_ss_m40_132 | 9.901 | 0.9878647 to 0.9878754 | 10.947 to 11.857 | 10.954 to 11.863 | 0.988 to 0.988 | within |
| full_tt_125_108 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_tt_125_120 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_tt_125_132 | 9.901 | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | within |
| full_tt_27_108 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_tt_27_120 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_tt_27_132 | 9.901 | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | within |
| full_tt_m40_108 | 9.901 | 0.9863480 to 0.9863586 | 10.404 to 11.313 | 10.409 to 11.319 | 0.986 to 0.986 | within |
| full_tt_m40_120 | 9.901 | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.429 | 0.986 to 0.986 | within |
| full_tt_m40_132 | 9.901 | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.428 | 0.986 to 0.986 | within |
| full_wcs_125_108 | 9.901 | 0.9824707 to 0.9824814 | 10.902 to 11.811 | 10.910 to 11.820 | 0.983 to 0.983 | within |
| full_wcs_125_120 | 9.901 | 0.9824707 to 0.9824814 | 10.902 to 11.811 | 10.910 to 11.820 | 0.983 to 0.983 | within |
| full_wcs_125_132 | 9.901 | 0.9824707 to 0.9824814 | 10.901 to 11.811 | 10.910 to 11.820 | 0.983 to 0.983 | within |
| full_wcs_27_108 | 9.901 | 0.9862946 to 0.9863052 | 11.495 to 12.405 | 11.502 to 12.412 | 0.986 to 0.986 | within |
| full_wcs_27_120 | 9.901 | 0.9862946 to 0.9863052 | 11.495 to 12.405 | 11.502 to 12.412 | 0.986 to 0.986 | within |
| full_wcs_27_132 | 9.901 | 0.9862946 to 0.9863052 | 11.495 to 12.405 | 11.502 to 12.412 | 0.986 to 0.986 | within |
| full_wcs_m40_108 | 9.901 | 0.9877365 to 0.9877472 | 12.144 to 13.053 | 12.150 to 13.060 | 0.988 to 0.988 | within |
| full_wcs_m40_120 | 9.901 | 0.9877365 to 0.9877472 | 12.143 to 13.052 | 12.149 to 13.059 | 0.988 to 0.988 | within |
| full_wcs_m40_132 | 9.901 | 0.9877365 to 0.9877472 | 12.142 to 13.052 | 12.149 to 13.059 | 0.988 to 0.988 | within |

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
| full_bcs_125_108 | 4d, return from 0.60 V | unscored | within |
| full_bcs_125_108 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_125_108 | 4d, 100 µs paused startup | unscored | within |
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
| full_bcs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_bcs_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_bcs_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_132 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_bcs_125_132 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_108 | 4d, return from 0.60 V | outside | within |
| full_bcs_27_108 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_120 | 4d, return from 0.60 V | outside | within |
| full_bcs_27_120 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_132 | 4d, return from 0.60 V | outside | within |
| full_bcs_27_132 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_108 | 4d, return from 0.60 V | outside | within |
| full_bcs_m40_108 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_120 | 4d, return from 0.60 V | outside | within |
| full_bcs_m40_120 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_132 | 4d, return from 0.60 V | outside | within |
| full_bcs_m40_132 | 4d, return from trip − 50 mV | outside | within |
| full_bcs_m40_132 | 4d, 100 µs paused startup | unscored | within |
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
| full_ff_125_108 | 4d, return from 0.60 V | unscored | within |
| full_ff_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_ff_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_120 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_120 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_120 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_120 | 4c, step to 0.4 V | unscored | within |
| full_ff_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_120 | 4d, return from 0.60 V | unscored | within |
| full_ff_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_ff_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_ff_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_ff_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_ff_125_132 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_ff_125_132 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ff_125_132 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ff_125_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ff_125_132 | 4c, step to 0.4 V | unscored | within |
| full_ff_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_ff_125_132 | 4d, return from 0.60 V | unscored | within |
| full_ff_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_ff_27_108 | 4c, step to 0.4 V | outside | within |
| full_ff_27_108 | 4d, return from 0.60 V | unscored | within |
| full_ff_27_108 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_ff_27_120 | 4c, step to 0.4 V | outside | within |
| full_ff_27_120 | 4d, return from 0.60 V | unscored | within |
| full_ff_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_ff_27_132 | 4c, step to 0.4 V | outside | within |
| full_ff_27_132 | 4d, return from 0.60 V | unscored | within |
| full_ff_27_132 | 4d, return from trip − 50 mV | outside | within |
| full_ff_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_ff_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ff_m40_108 | 4c, step to 0.4 V | outside | within |
| full_ff_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_ff_m40_108 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_ff_m40_120 | 4c, step to 0.4 V | outside | within |
| full_ff_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_ff_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_ff_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_ff_m40_132 | 4c, step to 0.4 V | outside | within |
| full_ff_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_ff_m40_132 | 4d, return from trip − 50 mV | outside | within |
| full_ff_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_fs_125_108 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_108 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_108 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_108 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_108 | 4c, step to 0.4 V | outside | within |
| full_fs_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_108 | 4d, return from 0.60 V | unscored | within |
| full_fs_125_108 | 4d, return from trip − 50 mV | outside | within |
| full_fs_125_108 | 4d, 100 µs paused startup | outside | within |
| full_fs_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_120 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_120 | 4c, step to 0.4 V | outside | within |
| full_fs_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_fs_125_120 | 4d, return from trip − 50 mV | outside | within |
| full_fs_125_120 | 4d, 100 µs paused startup | outside | within |
| full_fs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_fs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_fs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_fs_125_132 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_fs_125_132 | 4c, step to 0.4 V | outside | within |
| full_fs_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_fs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_fs_125_132 | 4d, return from trip − 50 mV | outside | within |
| full_fs_125_132 | 4d, 100 µs paused startup | outside | within |
| full_fs_27_108 | 4c, step to 0.4 V | outside | within |
| full_fs_27_108 | 4d, return from 0.60 V | unscored | within |
| full_fs_27_108 | 4d, return from trip − 50 mV | outside | within |
| full_fs_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_fs_27_120 | 4c, step to 0.4 V | outside | within |
| full_fs_27_120 | 4d, return from 0.60 V | outside | within |
| full_fs_27_120 | 4d, return from trip − 50 mV | outside | within |
| full_fs_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_fs_27_132 | 4c, step to 0.4 V | outside | within |
| full_fs_27_132 | 4d, return from 0.60 V | outside | within |
| full_fs_27_132 | 4d, return from trip − 50 mV | outside | within |
| full_fs_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_fs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_fs_m40_108 | 4d, return from trip − 50 mV | outside | within |
| full_fs_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_fs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_120 | 4d, return from 0.60 V | outside | within |
| full_fs_m40_120 | 4d, return from trip − 50 mV | outside | within |
| full_fs_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_fs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_fs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_fs_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_fs_m40_132 | 4d, return from trip − 50 mV | outside | within |
| full_fs_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_108 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_108 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_27_108 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_120 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_132 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_m40_108 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_hbt_bcs_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_bcs_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_108 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_108 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_27_108 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_120 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_27_132 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_hbt_wcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_hbt_wcs_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_hbt_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_hbt_wcs_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_108 | 4d, return from 0.60 V | unscored | within |
| full_res_bcs_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_res_bcs_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_res_bcs_125_120 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_res_bcs_125_132 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_108 | 4d, return from 0.60 V | unscored | within |
| full_res_bcs_27_108 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_120 | 4d, return from 0.60 V | outside | within |
| full_res_bcs_27_120 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_27_132 | 4d, return from 0.60 V | outside | within |
| full_res_bcs_27_132 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_res_bcs_m40_108 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_bcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_120 | 4d, return from 0.60 V | outside | within |
| full_res_bcs_m40_120 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_res_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_res_bcs_m40_132 | 4d, return from 0.60 V | outside | within |
| full_res_bcs_m40_132 | 4d, return from trip − 50 mV | outside | within |
| full_res_bcs_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_res_wcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_27_108 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_res_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_27_120 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_res_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_27_132 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_res_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_res_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_res_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_m40_132 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_res_wcs_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_res_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_res_wcs_m40_132 | 4d, 100 µs paused startup | unscored | outside |
| full_sf_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_108 | 4c, step to 0.4 V | outside | within |
| full_sf_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_sf_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_120 | 4c, step to 0.4 V | outside | within |
| full_sf_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_sf_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_125_132 | 4c, step to 0.4 V | outside | within |
| full_sf_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_sf_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_108 | 4c, step to 0.4 V | outside | within |
| full_sf_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_sf_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_120 | 4c, step to 0.4 V | outside | within |
| full_sf_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_sf_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_sf_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_27_132 | 4c, step to 0.4 V | outside | within |
| full_sf_27_132 | 4d, return from 0.60 V | unscored | within |
| full_sf_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_sf_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_sf_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_108 | 4c, step to 0.4 V | outside | within |
| full_sf_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_sf_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_120 | 4c, step to 0.4 V | outside | within |
| full_sf_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_sf_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_sf_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_sf_m40_132 | 4c, step to 0.4 V | outside | within |
| full_sf_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_sf_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_sf_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_ss_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_125_108 | 4c, step to 0.4 V | outside | within |
| full_ss_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_ss_125_120 | 4c, step to 0.4 V | outside | within |
| full_ss_125_120 | 4d, return from 0.60 V | unscored | within |
| full_ss_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_ss_125_132 | 4c, step to 0.4 V | outside | within |
| full_ss_125_132 | 4d, return from 0.60 V | unscored | within |
| full_ss_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_ss_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_27_108 | 4c, step to 0.4 V | outside | within |
| full_ss_27_108 | 4d, return from 0.60 V | unscored | within |
| full_ss_27_108 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_ss_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_27_120 | 4c, step to 0.4 V | outside | within |
| full_ss_27_120 | 4d, return from 0.60 V | unscored | within |
| full_ss_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_ss_27_132 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_ss_27_132 | 4c, step to 0.4 V | outside | within |
| full_ss_27_132 | 4d, return from 0.60 V | unscored | within |
| full_ss_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_ss_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_108 | 4c, step to 0.4 V | outside | within |
| full_ss_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_108 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_ss_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_ss_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_120 | 4c, step to 0.4 V | outside | within |
| full_ss_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_ss_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_ss_m40_132 | Bisected rising trip, 0.92 to 1.06 V | unscored | within |
| full_ss_m40_132 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_ss_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_ss_m40_132 | 4c, step to 0.4 V | outside | within |
| full_ss_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_ss_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_ss_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_ss_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_tt_125_108 | 4c, step to 0.4 V | outside | within |
| full_tt_125_108 | 4d, return from 0.60 V | unscored | within |
| full_tt_125_108 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_125_108 | 4d, 100 µs paused startup | unscored | within |
| full_tt_125_120 | 4c, step to 0.4 V | outside | within |
| full_tt_125_120 | 4d, return from 0.60 V | unscored | within |
| full_tt_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_125_120 | 4d, 100 µs paused startup | unscored | within |
| full_tt_125_132 | 4c, step to 0.4 V | outside | within |
| full_tt_125_132 | 4d, return from 0.60 V | unscored | within |
| full_tt_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_125_132 | 4d, 100 µs paused startup | unscored | within |
| full_tt_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_27_108 | 4c, step to 0.4 V | outside | within |
| full_tt_27_108 | 4d, return from 0.60 V | unscored | within |
| full_tt_27_108 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_27_108 | 4d, 100 µs paused startup | unscored | within |
| full_tt_27_120 | 4c, step to 0.4 V | outside | within |
| full_tt_27_120 | 4d, return from 0.60 V | unscored | within |
| full_tt_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_27_120 | 4d, 100 µs paused startup | unscored | within |
| full_tt_27_132 | 4c, step to 0.4 V | outside | within |
| full_tt_27_132 | 4d, return from 0.60 V | unscored | within |
| full_tt_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_27_132 | 4d, 100 µs paused startup | unscored | within |
| full_tt_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_m40_108 | 4c, step to 0.4 V | outside | within |
| full_tt_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_tt_m40_108 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_m40_108 | 4d, 100 µs paused startup | unscored | within |
| full_tt_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_tt_m40_120 | 4c, step to 0.4 V | outside | within |
| full_tt_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_tt_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_m40_120 | 4d, 100 µs paused startup | unscored | within |
| full_tt_m40_132 | 4c, step to 0.4 V | outside | within |
| full_tt_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_tt_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_tt_m40_132 | 4d, 100 µs paused startup | unscored | within |
| full_wcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_120 | 4c, step to 0.4 V | outside | within |
| full_wcs_125_120 | 4d, return from 0.60 V | unscored | within |
| full_wcs_125_120 | 4d, return from trip − 50 mV | unscored | within |
| full_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_132 | 4c, step to 0.4 V | outside | within |
| full_wcs_125_132 | 4d, return from 0.60 V | unscored | within |
| full_wcs_125_132 | 4d, return from trip − 50 mV | unscored | within |
| full_wcs_27_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_wcs_27_108 | 4d, return from 0.60 V | unscored | within |
| full_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_wcs_27_120 | 4d, return from 0.60 V | unscored | within |
| full_wcs_27_120 | 4d, return from trip − 50 mV | unscored | within |
| full_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_wcs_27_132 | 4d, return from 0.60 V | unscored | within |
| full_wcs_27_132 | 4d, return from trip − 50 mV | unscored | within |
| full_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_wcs_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_108 | 4d, return from 0.60 V | unscored | within |
| full_wcs_m40_108 | 4d, 100 µs paused startup | unscored | outside |
| full_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_120 | 4c, step to 0.4 V | outside | within |
| full_wcs_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_120 | 4d, return from 0.60 V | unscored | within |
| full_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | within |
| full_wcs_m40_120 | 4d, 100 µs paused startup | unscored | outside |
| full_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_wcs_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_132 | 4d, return from 0.60 V | unscored | within |
| full_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | within |
| full_wcs_m40_132 | 4d, 100 µs paused startup | unscored | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_108 | no | 0.91719 to 0.91992 V → 0.97734 to 0.98008 V | 0.916616 V → 0.921004 V | maximum pin in the first 80 ms 0.957688 V → 0.103146 V (-854542.0 µV) | 12 V/s startup leaving valid low 76438.064 µs → 81669.626 µs (+5231561.2 ns) | 75 of 91 | now falling decision residual |
| full_bcs_125_120 | no | 0.91719 to 0.91992 V → 0.97734 to 0.98008 V | n/a → 0.921004 V | 1 µs dip margin -0.599893 V → 0.291330 V (+891222.6 µV) | 12 V/s startup leaving valid low 76438.062 µs → 81671.686 µs (+5233624.1 ns) | 67 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_bcs_125_132 | no | 0.91719 to 0.91992 V → 0.97734 to 0.98008 V | 0.916612 V → 0.921032 V | 1 µs dip margin -0.659887 V → 0.289711 V (+949597.4 µV) | 12 V/s startup leaving valid low 76438.064 µs → 81665.935 µs (+5227870.8 ns) | 75 of 91 | now falling decision residual |
| full_bcs_27_108 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.865243 V → 0.898907 V | 1 µs dip margin -0.539924 V → 0.293596 V (+833519.6 µV) | 12 V/s startup leaving valid low 80632.753 µs → 81925.745 µs (+1292992.0 ns) | 72 of 91 | now falling decision residual |
| full_bcs_27_120 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.865126 V → 0.898908 V | 1 µs dip margin -0.599922 V → 0.292062 V (+891983.6 µV) | 12 V/s startup reaching half-rail 80632.814 µs → 81925.443 µs (+1292628.3 ns) | 72 of 91 | now falling decision residual |
| full_bcs_27_132 | no | 0.96641 to 0.96914 V → 0.98281 to 0.98555 V | 0.865243 V → 0.898902 V | 1 µs dip margin -0.659920 V → 0.290554 V (+950473.6 µV) | 12 V/s startup leaving valid low 80632.686 µs → 81922.771 µs (+1290085.0 ns) | 72 of 91 | now falling decision residual |
| full_bcs_m40_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.881833 V → 0.896257 V | pin held to the step deadline 0.000062 V → 0.985546 V (+985484.7 µV) | 12 V/s startup reaching half-rail 81752.995 µs → 82080.944 µs (+327949.7 ns) | 69 of 91 | now falling decision residual |
| full_bcs_m40_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.881843 V → 0.896337 V | pin held to the step deadline 0.000062 V → 0.985546 V (+985484.7 µV) | 12 V/s startup reaching half-rail 81752.940 µs → 82080.944 µs (+328004.4 ns) | 69 of 91 | now falling decision residual |
| full_bcs_m40_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.881844 V → 0.896292 V | pin held to the step deadline 0.000062 V → 0.985546 V (+985484.7 µV) | 12 V/s startup leaving valid low 81752.970 µs → 82089.347 µs (+336377.1 ns) | 69 of 91 | now falling decision residual |
| full_ff_125_108 | no | 0.90898 to 0.91172 V → 0.97734 to 0.98008 V | n/a → 0.922326 V | pin held to the step deadline 0.000092 V → 0.979774 V (+979682.1 µV) | 12 V/s startup leaving valid low 75856.789 µs → 81632.447 µs (+5775657.8 ns) | 65 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_125_120 | no | 0.90898 to 0.91172 V → 0.97734 to 0.98008 V | n/a → 0.922363 V | pin held to the step deadline 0.000092 V → 0.979774 V (+979682.1 µV) | 12 V/s startup reaching half-rail 75857.238 µs → 81630.939 µs (+5773701.1 ns) | 66 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_125_132 | no | 0.90898 to 0.91172 V → 0.97734 to 0.98008 V | n/a → 0.922301 V | pin held to the step deadline 0.000092 V → 0.979774 V (+979682.1 µV) | 12 V/s startup reaching half-rail 75857.239 µs → 81634.273 µs (+5777033.7 ns) | 66 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now falling decision residual; now pin at the step deadline |
| full_ff_27_108 | no | 0.96367 to 0.96641 V → 0.98008 to 0.98281 V | 0.862363 V → 0.898859 V | pin at the step deadline 0.399430 V → 0.007272 V (-392157.6 µV) | 12 V/s startup leaving valid low 80513.616 µs → 81906.224 µs (+1392607.9 ns) | 72 of 91 | now falling decision residual |
| full_ff_27_120 | no | 0.96367 to 0.96641 V → 0.98008 to 0.98281 V | 0.862286 V → 0.898830 V | 0.4 V step maximum pin 0.399573 V → 0.007273 V (-392300.3 µV) | 12 V/s startup leaving valid low 80513.616 µs → 81906.142 µs (+1392525.8 ns) | 72 of 91 | now falling decision residual |
| full_ff_27_132 | no | 0.96367 to 0.96641 V → 0.98008 to 0.98281 V | 0.862363 V → 0.898780 V | 0.4 V step maximum pin 0.399614 V → 0.007274 V (-392340.2 µV) | 12 V/s startup leaving valid low 80513.616 µs → 81899.477 µs (+1385860.8 ns) | 72 of 91 | now falling decision residual |
| full_ff_m40_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880397 V → 0.896083 V | pin held to the step deadline 0.000062 V → 0.985546 V (+985484.7 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 82072.594 µs (+343722.2 ns) | 69 of 91 | now falling decision residual |
| full_ff_m40_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880399 V → 0.895995 V | pin held to the step deadline 0.000062 V → 0.985546 V (+985484.7 µV) | 12 V/s startup reaching half-rail 81728.872 µs → 82072.594 µs (+343722.2 ns) | 69 of 91 | now falling decision residual |
| full_ff_m40_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.880407 V → 0.896083 V | pin held to the step deadline 0.000062 V → 0.985546 V (+985484.7 µV) | 12 V/s startup leaving valid low 81728.854 µs → 82081.005 µs (+352150.6 ns) | 69 of 91 | now falling decision residual |
| full_fs_125_108 | no | 0.87344 to 0.87617 V → 0.97188 to 0.97461 V | 0.866970 V → 0.916319 V | maximum pin in the first 80 ms 0.958539 V → 0.162594 V (-795944.8 µV) | 12 V/s startup leaving valid low 72799.211 µs → 81189.660 µs (+8390448.3 ns) | 75 of 91 | now falling decision residual |
| full_fs_125_120 | no | 0.87344 to 0.87617 V → 0.97188 to 0.97461 V | 0.866946 V → 0.916307 V | maximum pin in the first 80 ms 0.958593 V → 0.162594 V (-795998.5 µV) | 12 V/s startup reaching half-rail 72799.609 µs → 81180.940 µs (+8381331.1 ns) | 75 of 91 | now falling decision residual |
| full_fs_125_132 | no | 0.87344 to 0.87617 V → 0.97188 to 0.97461 V | 0.866987 V → 0.916308 V | maximum pin in the first 80 ms 0.958574 V → 0.162594 V (-795979.9 µV) | 12 V/s startup leaving valid low 72799.212 µs → 81175.934 µs (+8376721.8 ns) | 75 of 91 | now falling decision residual |
| full_fs_27_108 | no | 0.95820 to 0.96094 V → 0.98008 to 0.98281 V | 0.831309 V → 0.884823 V | pin at the step deadline 0.399503 V → 0.008096 V (-391407.1 µV) | 12 V/s startup leaving valid low 80029.665 µs → 81846.573 µs (+1816907.3 ns) | 72 of 91 | now falling decision residual |
| full_fs_27_120 | no | 0.95820 to 0.96094 V → 0.98008 to 0.98281 V | 0.831310 V → 0.884845 V | 0.4 V step maximum pin 0.399517 V → 0.008097 V (-391420.5 µV) | 12 V/s startup leaving valid low 80029.665 µs → 81846.573 µs (+1816907.3 ns) | 72 of 91 | now falling decision residual |
| full_fs_27_132 | no | 0.95820 to 0.96094 V → 0.98008 to 0.98281 V | 0.831403 V → 0.884815 V | 0.4 V step maximum pin 0.399522 V → 0.008098 V (-391424.1 µV) | 12 V/s startup leaving valid low 80029.096 µs → 81850.086 µs (+1820990.3 ns) | 72 of 91 | now falling decision residual |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.873468 V → 0.888776 V | 0.4 V step maximum pin 0.400095 V → 0.006746 V (-393348.9 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82170.902 µs (+390351.7 ns) | 54 of 91 | now falling decision residual |
| full_fs_m40_120 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.873491 V → 0.888691 V | 0.4 V step maximum pin 0.400095 V → 0.006746 V (-393348.6 µV) | 12 V/s startup leaving valid low 81780.536 µs → 82177.467 µs (+396930.9 ns) | 54 of 91 | now falling decision residual |
| full_fs_m40_132 | no | 0.98008 to 0.98281 V → 0.98555 to 0.98828 V | 0.873537 V → 0.888776 V | 0.60 V return pin at the start 0.541867 V → 0.004234 V (-537633.1 µV) | 12 V/s startup reaching half-rail 81780.733 µs → 82170.660 µs (+389927.1 ns) | 53 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_hbt_bcs_125_108 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.908899 V | maximum pin in the first 80 ms 0.959184 V → 0.130247 V (-828937.4 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81687.301 µs (+2584554.2 ns) | 75 of 91 | now falling decision residual |
| full_hbt_bcs_125_120 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891731 V → 0.908948 V | maximum pin in the first 80 ms 0.959184 V → 0.130247 V (-828937.4 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81687.301 µs (+2584554.2 ns) | 75 of 91 | now falling decision residual |
| full_hbt_bcs_125_132 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.908905 V | maximum pin in the first 80 ms 0.959293 V → 0.130247 V (-829046.9 µV) | 12 V/s startup reaching half-rail 79103.088 µs → 81674.272 µs (+2571184.2 ns) | 75 of 91 | now falling decision residual |
| full_hbt_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880128 V → 0.896578 V | 1 µs dip margin -0.458040 V → 0.292037 V (+750076.2 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82060.943 µs (+494472.6 ns) | 72 of 91 | now falling decision residual |
| full_hbt_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880123 V → 0.896447 V | pin at the step deadline 0.399863 V → 0.009075 V (-390787.9 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82060.943 µs (+494472.6 ns) | 72 of 91 | now falling decision residual |
| full_hbt_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880129 V → 0.896447 V | pin at the step deadline 0.399865 V → 0.009076 V (-390788.8 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 82054.276 µs (+487804.3 ns) | 72 of 91 | now falling decision residual |
| full_hbt_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894283 V → 0.897658 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82202.796 µs (+160382.0 ns) | 51 of 91 | now falling decision residual |
| full_hbt_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.897584 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82204.995 µs (+162581.2 ns) | 51 of 91 | now falling decision residual |
| full_hbt_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.897584 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82201.039 µs (+159498.7 ns) | 50 of 91 | now falling decision residual |
| full_hbt_wcs_125_108 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.908899 V | maximum pin in the first 80 ms 0.959184 V → 0.130247 V (-828937.4 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81687.301 µs (+2584554.2 ns) | 75 of 91 | now falling decision residual |
| full_hbt_wcs_125_120 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891731 V → 0.908948 V | maximum pin in the first 80 ms 0.959184 V → 0.130247 V (-828937.4 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81687.301 µs (+2584554.2 ns) | 75 of 91 | now falling decision residual |
| full_hbt_wcs_125_132 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.908905 V | maximum pin in the first 80 ms 0.959293 V → 0.130247 V (-829046.9 µV) | 12 V/s startup reaching half-rail 79103.088 µs → 81674.272 µs (+2571184.2 ns) | 75 of 91 | now falling decision residual |
| full_hbt_wcs_27_108 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880128 V → 0.896578 V | 1 µs dip margin -0.458040 V → 0.292037 V (+750076.2 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82060.943 µs (+494472.6 ns) | 72 of 91 | now falling decision residual |
| full_hbt_wcs_27_120 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880123 V → 0.896447 V | pin at the step deadline 0.399863 V → 0.009075 V (-390787.9 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82060.943 µs (+494472.6 ns) | 72 of 91 | now falling decision residual |
| full_hbt_wcs_27_132 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880129 V → 0.896447 V | pin at the step deadline 0.399865 V → 0.009076 V (-390788.8 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 82054.276 µs (+487804.3 ns) | 72 of 91 | now falling decision residual |
| full_hbt_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894283 V → 0.897658 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82202.796 µs (+160382.0 ns) | 51 of 91 | now falling decision residual |
| full_hbt_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.897584 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82204.995 µs (+162581.2 ns) | 51 of 91 | now falling decision residual |
| full_hbt_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.897584 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82201.039 µs (+159498.7 ns) | 50 of 91 | now falling decision residual |
| full_res_bcs_125_108 | no | 0.95000 to 0.95273 V → 0.98008 to 0.98281 V | 0.891674 V → 0.908652 V | pin held to the step deadline 0.952011 V → 0.008738 V (-943273.8 µV) | 12 V/s startup reaching half-rail 79345.149 µs → 81722.899 µs (+2377749.8 ns) | 75 of 87 | now falling decision residual |
| full_res_bcs_125_120 | no | 0.95000 to 0.95273 V → 0.98008 to 0.98281 V | 0.891687 V → 0.908609 V | pin held to the step deadline 0.952011 V → 0.008738 V (-943273.8 µV) | 12 V/s startup reaching half-rail 79345.149 µs → 81722.899 µs (+2377749.8 ns) | 75 of 87 | now falling decision residual |
| full_res_bcs_125_132 | no | 0.95000 to 0.95273 V → 0.98008 to 0.98281 V | 0.891673 V → 0.908607 V | 1 µs dip margin -0.659896 V → 0.288267 V (+948164.0 µV) | 12 V/s startup reaching half-rail 79345.127 µs → 81722.260 µs (+2377133.5 ns) | 75 of 87 | now falling decision residual |
| full_res_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.881815 V → 0.896921 V | 1 µs dip margin -0.539925 V → 0.291931 V (+831856.0 µV) | 12 V/s startup reaching half-rail 81612.520 µs → 82085.171 µs (+472651.0 ns) | 72 of 87 | now falling decision residual |
| full_res_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.881685 V → 0.896828 V | 1 µs dip margin -0.599925 V → 0.290077 V (+890002.1 µV) | 12 V/s startup reaching half-rail 81612.520 µs → 82081.532 µs (+469012.1 ns) | 72 of 87 | now falling decision residual |
| full_res_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.881816 V → 0.896938 V | 1 µs dip margin -0.659924 V → 0.288295 V (+948218.9 µV) | 12 V/s startup reaching half-rail 81612.521 µs → 82074.276 µs (+461755.0 ns) | 72 of 87 | now falling decision residual |
| full_res_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894733 V → 0.897898 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82055.217 µs → 82215.344 µs (+160127.2 ns) | 51 of 87 | now falling decision residual |
| full_res_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894778 V → 0.897812 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82054.363 µs → 82216.160 µs (+161796.6 ns) | 52 of 91 | now falling decision residual |
| full_res_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894780 V → 0.897883 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82054.196 µs → 82204.278 µs (+150081.9 ns) | 51 of 87 | now falling decision residual |
| full_res_wcs_125_108 | no | 0.94453 to 0.94727 V → 0.97734 to 0.98008 V | 0.891752 V → 0.909228 V | maximum pin in the first 80 ms 0.959295 V → 0.130266 V (-829029.7 µV) | 12 V/s startup leaving valid low 78863.631 µs → 81648.041 µs (+2784410.4 ns) | 75 of 91 | now falling decision residual |
| full_res_wcs_125_120 | no | 0.94453 to 0.94727 V → 0.97734 to 0.98008 V | 0.891752 V → 0.909213 V | maximum pin in the first 80 ms 0.959287 V → 0.130266 V (-829020.8 µV) | 12 V/s startup leaving valid low 78863.631 µs → 81647.608 µs (+2783977.0 ns) | 74 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_125_132 | no | 0.94453 to 0.94727 V → 0.97734 to 0.98008 V | 0.891745 V → 0.909229 V | maximum pin in the first 80 ms 0.959236 V → 0.130266 V (-828970.1 µV) | 12 V/s startup leaving valid low 78863.726 µs → 81650.155 µs (+2786429.6 ns) | 74 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_27_108 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.878554 V → 0.896119 V | 0.4 V step maximum pin 0.399865 V → 0.009080 V (-390785.1 µV) | 12 V/s startup reaching half-rail 81522.580 µs → 82047.481 µs (+524900.8 ns) | 72 of 91 | now falling decision residual |
| full_res_wcs_27_120 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.878554 V → 0.896218 V | 0.60 V fault minimum pin 0.580579 V → 0.006299 V (-574279.7 µV) | 12 V/s startup reaching half-rail 81522.580 µs → 82047.481 µs (+524900.8 ns) | 71 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_27_132 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.878552 V → 0.896218 V | 0.60 V return pin at the start 0.599958 V → 0.006300 V (-593657.7 µV) | 12 V/s startup reaching half-rail 81522.582 µs → 82050.533 µs (+527951.6 ns) | 71 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893799 V → 0.897403 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82031.235 µs → 82180.944 µs (+149709.7 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893816 V → 0.897373 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup leaving valid low 82030.389 µs → 82188.778 µs (+158389.7 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_res_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893828 V → 0.897418 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82030.097 µs → 82192.736 µs (+162638.4 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_sf_125_108 | no | 0.96914 to 0.97188 V → 0.98008 to 0.98281 V | 0.896683 V → 0.904117 V | 1 µs dip margin -0.539877 V → 0.292787 V (+832664.7 µV) | 12 V/s startup leaving valid low 80940.830 µs → 81846.378 µs (+905548.0 ns) | 75 of 87 | now falling decision residual |
| full_sf_125_120 | no | 0.96914 to 0.97188 V → 0.98008 to 0.98281 V | 0.896606 V → 0.904148 V | 1 µs dip margin -0.599802 V → 0.291030 V (+890831.8 µV) | 12 V/s startup leaving valid low 80940.830 µs → 81846.180 µs (+905349.6 ns) | 75 of 87 | now falling decision residual |
| full_sf_125_132 | no | 0.96914 to 0.97188 V → 0.98008 to 0.98281 V | 0.896699 V → 0.904243 V | 1 µs dip margin -0.659238 V → 0.289228 V (+948466.7 µV) | 12 V/s startup leaving valid low 80940.827 µs → 81839.403 µs (+898576.3 ns) | 75 of 87 | now falling decision residual |
| full_sf_27_108 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.893710 V → 0.897950 V | pin held to the step deadline 0.000075 V → 0.985545 V (+985469.2 µV) | 12 V/s startup reaching half-rail 81851.589 µs → 82088.785 µs (+237195.9 ns) | 72 of 87 | now falling decision residual |
| full_sf_27_120 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.893706 V → 0.897990 V | pin held to the step deadline 0.000075 V → 0.985545 V (+985469.2 µV) | 12 V/s startup reaching half-rail 81851.568 µs → 82089.993 µs (+238424.2 ns) | 72 of 87 | now falling decision residual |
| full_sf_27_132 | no | 0.98008 to 0.98281 V → 0.98281 to 0.98555 V | 0.893708 V → 0.897951 V | pin held to the step deadline 0.000075 V → 0.985545 V (+985469.2 µV) | 12 V/s startup reaching half-rail 81851.597 µs → 82091.016 µs (+239419.2 ns) | 72 of 87 | now falling decision residual |
| full_sf_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.897401 V → 0.898260 V | pin held to the step deadline 0.985547 V → 0.003890 V (-981656.6 µV) | 12 V/s startup reaching half-rail 82067.128 µs → 82207.507 µs (+140379.0 ns) | 52 of 91 | now falling decision residual |
| full_sf_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.897401 V → 0.898243 V | pin held to the step deadline 0.985547 V → 0.003890 V (-981656.6 µV) | 12 V/s startup leaving valid low 82058.782 µs → 82207.460 µs (+148678.4 ns) | 52 of 91 | now falling decision residual |
| full_sf_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.897337 V → 0.898246 V | pin held to the step deadline 0.985547 V → 0.003890 V (-981656.6 µV) | 12 V/s startup leaving valid low 82059.266 µs → 82212.996 µs (+153729.3 ns) | 51 of 87 | now falling decision residual |
| full_ss_125_108 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.881058 V → 0.901443 V | pin held to the step deadline 0.000100 V → 0.985483 V (+985383.3 µV) | 12 V/s startup leaving valid low 80826.626 µs → 81916.704 µs (+1090077.6 ns) | 74 of 87 | now falling decision residual |
| full_ss_125_120 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.881061 V → 0.901442 V | pin held to the step deadline 0.000100 V → 0.985483 V (+985383.3 µV) | 12 V/s startup leaving valid low 80826.626 µs → 81916.911 µs (+1090284.2 ns) | 74 of 87 | now falling decision residual |
| full_ss_125_132 | no | 0.96914 to 0.97188 V → 0.98281 to 0.98555 V | 0.881073 V → 0.901457 V | pin held to the step deadline 0.000100 V → 0.985483 V (+985383.3 µV) | 12 V/s startup leaving valid low 80826.526 µs → 81909.922 µs (+1083396.2 ns) | 74 of 87 | now falling decision residual |
| full_ss_27_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893683 V → 0.897778 V | pin held to the step deadline 0.985546 V → 0.005836 V (-979710.0 µV) | 12 V/s startup reaching half-rail 82018.669 µs → 82215.102 µs (+196432.5 ns) | 51 of 87 | now falling decision residual |
| full_ss_27_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893683 V → 0.897683 V | pin held to the step deadline 0.985546 V → 0.005836 V (-979710.0 µV) | 12 V/s startup leaving valid low 82018.651 µs → 82215.674 µs (+197023.1 ns) | 51 of 87 | now falling decision residual |
| full_ss_27_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893683 V → 0.897681 V | pin held to the step deadline 0.985546 V → 0.005836 V (-979710.0 µV) | 12 V/s startup reaching half-rail 82018.639 µs → 82204.276 µs (+185636.4 ns) | 50 of 87 | now falling decision residual |
| full_ss_m40_108 | no | unchanged | 0.899257 V → 0.899511 V | 1 µs dip margin -0.539881 V → 0.289829 V (+829710.3 µV) | 12 V/s startup leaving valid low 82240.111 µs → 82327.330 µs (+87219.4 ns) | 43 of 91 | now falling decision residual |
| full_ss_m40_120 | no | unchanged | 0.899323 V → 0.899542 V | 1 µs dip margin -0.593192 V → 0.287553 V (+880744.6 µV) | 12 V/s startup leaving valid low 82240.111 µs → 82327.059 µs (+86948.4 ns) | 41 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_ss_m40_132 | no | n/a → 0.98555 to 0.98828 V | 0.899323 V → 0.899563 V | 0.60 V return pin at the start 0.600306 V → 0.005292 V (-595013.9 µV) | 12 V/s startup reaching half-rail 82241.598 µs → 82330.328 µs (+88729.5 ns) | 40 of 86 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual; now rising midpoint; now rising bracket, high end; now pin at the high search hold; now rising bracket, low end |
| full_tt_125_108 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.908899 V | maximum pin in the first 80 ms 0.959184 V → 0.130247 V (-828937.4 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81687.301 µs (+2584554.2 ns) | 75 of 91 | now falling decision residual |
| full_tt_125_120 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891731 V → 0.908948 V | maximum pin in the first 80 ms 0.959184 V → 0.130247 V (-828937.4 µV) | 12 V/s startup leaving valid low 79102.747 µs → 81687.301 µs (+2584554.2 ns) | 75 of 91 | now falling decision residual |
| full_tt_125_132 | no | 0.94727 to 0.95000 V → 0.98008 to 0.98281 V | 0.891763 V → 0.908905 V | maximum pin in the first 80 ms 0.959293 V → 0.130247 V (-829046.9 µV) | 12 V/s startup reaching half-rail 79103.088 µs → 81674.272 µs (+2571184.2 ns) | 75 of 91 | now falling decision residual |
| full_tt_27_108 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880128 V → 0.896578 V | 1 µs dip margin -0.458040 V → 0.292037 V (+750076.2 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82060.943 µs (+494472.6 ns) | 72 of 91 | now falling decision residual |
| full_tt_27_120 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880123 V → 0.896447 V | pin at the step deadline 0.399863 V → 0.009075 V (-390787.9 µV) | 12 V/s startup reaching half-rail 81566.470 µs → 82060.943 µs (+494472.6 ns) | 72 of 91 | now falling decision residual |
| full_tt_27_132 | no | 0.97734 to 0.98008 V → 0.98281 to 0.98555 V | 0.880129 V → 0.896447 V | pin at the step deadline 0.399865 V → 0.009076 V (-390788.8 µV) | 12 V/s startup reaching half-rail 81566.472 µs → 82054.276 µs (+487804.3 ns) | 72 of 91 | now falling decision residual |
| full_tt_m40_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894283 V → 0.897658 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82202.796 µs (+160382.0 ns) | 51 of 91 | now falling decision residual |
| full_tt_m40_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.897584 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82204.995 µs (+162581.2 ns) | 51 of 91 | now falling decision residual |
| full_tt_m40_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.894298 V → 0.897584 V | pin held to the step deadline 0.985547 V → 0.003778 V (-981768.3 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82201.039 µs (+159498.7 ns) | 50 of 91 | now falling decision residual |
| full_wcs_125_108 | no | 0.96641 to 0.96914 V → 0.98008 to 0.98281 V | 0.879643 V → 0.901248 V | pin held to the step deadline 0.969003 V → 0.009303 V (-959699.6 µV) | 12 V/s startup leaving valid low 80722.341 µs → 81877.152 µs (+1154811.3 ns) | 74 of 91 | now falling decision residual |
| full_wcs_125_120 | no | 0.96641 to 0.96914 V → 0.98008 to 0.98281 V | 0.879643 V → 0.901240 V | pin held to the step deadline 0.969003 V → 0.009303 V (-959699.6 µV) | 12 V/s startup leaving valid low 80722.341 µs → 81877.567 µs (+1155226.9 ns) | 73 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_125_132 | no | 0.96641 to 0.96914 V → 0.98008 to 0.98281 V | 0.879643 V → 0.901269 V | pin held to the step deadline 0.969003 V → 0.009303 V (-959699.6 µV) | 12 V/s startup leaving valid low 80722.340 µs → 81880.587 µs (+1158247.1 ns) | 73 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_27_108 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893098 V → 0.897325 V | pin held to the step deadline 0.985546 V → 0.005836 V (-979710.0 µV) | 12 V/s startup reaching half-rail 81998.625 µs → 82190.943 µs (+192317.3 ns) | 50 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_27_120 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.892973 V → 0.897418 V | pin held to the step deadline 0.985546 V → 0.005836 V (-979710.0 µV) | 12 V/s startup reaching half-rail 81997.969 µs → 82190.943 µs (+192974.0 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_27_132 | no | 0.98281 to 0.98555 V → 0.98555 to 0.98828 V | 0.893098 V → 0.897418 V | pin held to the step deadline 0.985546 V → 0.005836 V (-979710.0 µV) | 12 V/s startup reaching half-rail 81996.034 µs → 82201.249 µs (+205214.5 ns) | 49 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_m40_108 | no | unchanged | 0.899064 V → 0.899412 V | 0.60 V return pin at the start 0.600079 V → 0.005292 V (-594787.5 µV) | 12 V/s startup leaving valid low 82222.564 µs → 82320.977 µs (+98412.7 ns) | 41 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_m40_120 | no | unchanged | 0.899074 V → 0.899443 V | 0.60 V return pin at the start 0.600022 V → 0.005292 V (-594730.2 µV) | 12 V/s startup leaving valid low 82222.931 µs → 82318.190 µs (+95258.9 ns) | 41 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |
| full_wcs_m40_132 | no | unchanged | 0.899067 V → 0.899443 V | 0.60 V return pin at the start 0.600007 V → 0.005292 V (-594715.4 µV) | 12 V/s startup leaving valid low 82229.267 µs → 82321.102 µs (+91834.5 ns) | 40 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again; now falling decision residual |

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
| 4d, return from 0.60 V | 99 | 0 | 0 | 0 |
| 4d, return from trip − 50 mV | 99 | 0 | 0 | 0 |
| 4d, 12 V/s recovery from 0.4 V | 99 | 0 | 0 | 0 |
| 4d, 100 µs paused startup | 93 | 6 | 0 | 0 |
| 4d, 10 µs paused startup | 99 | 0 | 0 | 0 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89766 | 89.26 | n/a | 0.898 | 4.141 | 0.005 / 1.300 | 2 / 2 | yes |
| full_tt_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89758 | 89.33 | n/a | 0.898 | 4.778 | 0.005 / 1.300 | 2 / 2 | yes |
| full_tt_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89758 | 89.33 | n/a | 0.898 | 5.431 | 0.005 / 1.300 | 2 / 2 | yes |
| full_tt_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89658 | 87.60 | n/a | 0.897 | 4.201 | 0.006 / 1.300 | 2 / 2 | yes |
| full_tt_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89645 | 87.73 | n/a | 0.896 | 4.814 | 0.006 / 1.300 | 2 / 2 | yes |
| full_tt_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89645 | 87.73 | n/a | 0.896 | 5.446 | 0.006 / 1.300 | 2 / 2 | yes |
| full_tt_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.90890 | 72.55 | n/a | 0.909 | 4.905 | 0.009 / 1.300 | 2 / 2 | yes |
| full_tt_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.90895 | 72.50 | n/a | 0.909 | 5.541 | 0.009 / 1.300 | 2 / 2 | yes |
| full_tt_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.90891 | 72.54 | n/a | 0.909 | 6.223 | 0.009 / 1.300 | 2 / 2 | yes |
| full_ss_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89951 | 87.40 | n/a | 0.899 | 3.988 | 0.005 / 1.300 | 2 / 2 | yes |
| full_ss_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89954 | 87.37 | n/a | 0.900 | 4.619 | 0.005 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89956 | 87.35 | n/a | 0.900 | 5.263 | 0.005 / 1.300 | 2 / 2 | yes |
| full_ss_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89778 | 89.14 | n/a | 0.898 | 4.030 | 0.007 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89768 | 89.23 | n/a | 0.898 | 4.631 | 0.007 / 1.300 | 2 / 2 | yes |
| full_ss_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89768 | 89.23 | n/a | 0.898 | 5.246 | 0.007 / 1.300 | 2 / 2 | yes |
| full_ss_125_108 | 0.98281 to 0.98555 | 0.98418 | 0.90144 | 82.74 | n/a | 0.901 | 4.336 | 0.011 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.98281 to 0.98555 | 0.98418 | 0.90144 | 82.74 | n/a | 0.901 | 4.913 | 0.011 / 1.300 | 2 / 2 | yes |
| full_ss_125_132 | 0.98281 to 0.98555 | 0.98418 | 0.90146 | 82.72 | n/a | 0.901 | 5.508 | 0.011 / 1.300 | 2 / 2 | yes |
| full_ff_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89608 | 88.10 | n/a | 0.896 | 4.301 | 0.004 / 1.300 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89599 | 88.19 | n/a | 0.896 | 4.958 | 0.004 / 1.300 | 2 / 2 | yes |
| full_ff_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89608 | 88.10 | n/a | 0.896 | 5.643 | 0.004 / 1.300 | 2 / 2 | yes |
| full_ff_27_108 | 0.98008 to 0.98281 | 0.98145 | 0.89886 | 82.59 | n/a | 0.899 | 4.423 | 0.006 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.98008 to 0.98281 | 0.98145 | 0.89883 | 82.62 | n/a | 0.899 | 5.076 | 0.006 / 1.300 | 2 / 2 | yes |
| full_ff_27_132 | 0.98008 to 0.98281 | 0.98145 | 0.89878 | 82.66 | n/a | 0.899 | 5.769 | 0.006 / 1.300 | 2 / 2 | yes |
| full_ff_125_108 | 0.97734 to 0.98008 | 0.97871 | 0.92233 | 56.39 | n/a | 0.922 | 6.349 | 0.009 / 1.300 | 2 / 2 | yes |
| full_ff_125_120 | 0.97734 to 0.98008 | 0.97871 | 0.92236 | 56.35 | n/a | 0.922 | 7.344 | 0.009 / 1.300 | 2 / 2 | yes |
| full_ff_125_132 | 0.97734 to 0.98008 | 0.97871 | 0.92230 | 56.41 | n/a | 0.922 | 8.713 | 0.009 / 1.300 | 2 / 2 | yes |
| full_sf_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89826 | 88.65 | n/a | 0.898 | 4.066 | 0.005 / 1.300 | 2 / 2 | yes |
| full_sf_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89824 | 88.67 | n/a | 0.898 | 4.700 | 0.005 / 1.300 | 2 / 2 | yes |
| full_sf_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89825 | 88.67 | n/a | 0.898 | 5.347 | 0.005 / 1.300 | 2 / 2 | yes |
| full_sf_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89795 | 86.23 | n/a | 0.898 | 4.118 | 0.007 / 1.300 | 2 / 2 | yes |
| full_sf_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89799 | 86.19 | n/a | 0.898 | 4.725 | 0.007 / 1.300 | 2 / 2 | yes |
| full_sf_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89795 | 86.23 | n/a | 0.898 | 5.347 | 0.007 / 1.300 | 2 / 2 | yes |
| full_sf_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.90412 | 77.33 | n/a | 0.904 | 4.752 | 0.010 / 1.300 | 2 / 2 | yes |
| full_sf_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.90415 | 77.30 | n/a | 0.904 | 5.380 | 0.010 / 1.300 | 2 / 2 | yes |
| full_sf_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.90424 | 77.20 | n/a | 0.904 | 6.046 | 0.010 / 1.300 | 2 / 2 | yes |
| full_fs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.88878 | 98.14 | n/a | 0.889 | 4.214 | 0.004 / 1.300 | 2 / 2 | yes |
| full_fs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.88869 | 98.22 | n/a | 0.889 | 4.858 | 0.004 / 1.300 | 2 / 2 | yes |
| full_fs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.88878 | 98.14 | n/a | 0.889 | 5.522 | 0.004 / 1.300 | 2 / 2 | yes |
| full_fs_27_108 | 0.98008 to 0.98281 | 0.98145 | 0.88482 | 96.62 | n/a | 0.885 | 4.291 | 0.006 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.98008 to 0.98281 | 0.98145 | 0.88484 | 96.60 | n/a | 0.885 | 4.916 | 0.006 / 1.300 | 2 / 2 | yes |
| full_fs_27_132 | 0.98008 to 0.98281 | 0.98145 | 0.88482 | 96.63 | n/a | 0.885 | 5.567 | 0.006 / 1.300 | 2 / 2 | yes |
| full_fs_125_108 | 0.97188 to 0.97461 | 0.97324 | 0.91632 | 56.92 | n/a | 0.916 | 5.201 | 0.009 / 1.300 | 2 / 2 | yes |
| full_fs_125_120 | 0.97188 to 0.97461 | 0.97324 | 0.91631 | 56.94 | n/a | 0.916 | 5.865 | 0.009 / 1.300 | 2 / 2 | yes |
| full_fs_125_132 | 0.97188 to 0.97461 | 0.97324 | 0.91631 | 56.93 | n/a | 0.916 | 6.589 | 0.009 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89790 | 89.02 | n/a | 0.898 | 4.552 | 0.005 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89781 | 89.10 | n/a | 0.898 | 5.250 | 0.005 / 1.300 | 2 / 2 | yes |
| full_res_bcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89788 | 89.03 | n/a | 0.898 | 5.965 | 0.005 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89692 | 87.26 | n/a | 0.897 | 4.613 | 0.006 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89683 | 87.35 | n/a | 0.897 | 5.284 | 0.006 / 1.300 | 2 / 2 | yes |
| full_res_bcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89694 | 87.24 | n/a | 0.897 | 5.975 | 0.006 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.90865 | 72.79 | n/a | 0.909 | 5.318 | 0.009 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.90861 | 72.84 | n/a | 0.909 | 6.006 | 0.009 / 1.300 | 2 / 2 | yes |
| full_res_bcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.90861 | 72.84 | n/a | 0.909 | 6.740 | 0.009 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89740 | 89.51 | n/a | 0.897 | 3.801 | 0.005 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89737 | 89.54 | n/a | 0.897 | 4.387 | 0.005 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89742 | 89.50 | n/a | 0.897 | 4.989 | 0.005 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89612 | 88.06 | n/a | 0.896 | 3.860 | 0.006 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89622 | 87.96 | n/a | 0.896 | 4.425 | 0.006 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89622 | 87.96 | n/a | 0.896 | 5.009 | 0.006 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_108 | 0.97734 to 0.98008 | 0.97871 | 0.90923 | 69.48 | n/a | 0.909 | 4.564 | 0.009 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_120 | 0.97734 to 0.98008 | 0.97871 | 0.90921 | 69.50 | n/a | 0.909 | 5.157 | 0.009 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_132 | 0.97734 to 0.98008 | 0.97871 | 0.90923 | 69.48 | n/a | 0.909 | 5.797 | 0.009 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89766 | 89.26 | n/a | 0.898 | 4.141 | 0.005 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89758 | 89.33 | n/a | 0.898 | 4.778 | 0.005 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89758 | 89.33 | n/a | 0.898 | 5.431 | 0.005 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89658 | 87.60 | n/a | 0.897 | 4.201 | 0.006 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89645 | 87.73 | n/a | 0.896 | 4.814 | 0.006 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89645 | 87.73 | n/a | 0.896 | 5.446 | 0.006 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.90890 | 72.55 | n/a | 0.909 | 4.905 | 0.009 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.90895 | 72.50 | n/a | 0.909 | 5.541 | 0.009 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.90891 | 72.54 | n/a | 0.909 | 6.223 | 0.009 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89766 | 89.26 | n/a | 0.898 | 4.141 | 0.005 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89758 | 89.33 | n/a | 0.898 | 4.778 | 0.005 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89758 | 89.33 | n/a | 0.898 | 5.431 | 0.005 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89658 | 87.60 | n/a | 0.897 | 4.201 | 0.006 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89645 | 87.73 | n/a | 0.896 | 4.814 | 0.006 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89645 | 87.73 | n/a | 0.896 | 5.446 | 0.006 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.90890 | 72.55 | n/a | 0.909 | 4.905 | 0.009 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.90895 | 72.50 | n/a | 0.909 | 5.541 | 0.009 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.90891 | 72.54 | n/a | 0.909 | 6.223 | 0.009 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89626 | 87.92 | n/a | 0.896 | 4.727 | 0.004 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89634 | 87.84 | n/a | 0.896 | 5.446 | 0.004 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89629 | 87.89 | n/a | 0.896 | 6.192 | 0.004 / 1.300 | 2 / 2 | yes |
| full_bcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89891 | 85.27 | n/a | 0.899 | 4.849 | 0.006 / 1.300 | 2 / 2 | yes |
| full_bcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89891 | 85.27 | n/a | 0.899 | 5.560 | 0.006 / 1.300 | 2 / 2 | yes |
| full_bcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89890 | 85.28 | n/a | 0.899 | 6.313 | 0.006 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.97734 to 0.98008 | 0.97871 | 0.92100 | 57.71 | n/a | 0.921 | 6.754 | 0.009 / 1.300 | 2 / 2 | yes |
| full_bcs_125_120 | 0.97734 to 0.98008 | 0.97871 | 0.92100 | 57.71 | n/a | 0.921 | 7.773 | 0.009 / 1.300 | 2 / 2 | yes |
| full_bcs_125_132 | 0.97734 to 0.98008 | 0.97871 | 0.92103 | 57.68 | n/a | 0.921 | 9.123 | 0.009 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89941 | 87.50 | n/a | 0.899 | 3.661 | 0.005 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89944 | 87.47 | n/a | 0.899 | 4.241 | 0.005 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89944 | 87.47 | n/a | 0.899 | 4.834 | 0.005 / 1.300 | 2 / 2 | yes |
| full_wcs_27_108 | 0.98555 to 0.98828 | 0.98691 | 0.89732 | 89.59 | n/a | 0.897 | 3.702 | 0.007 / 1.300 | 2 / 2 | yes |
| full_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.89742 | 89.50 | n/a | 0.897 | 4.255 | 0.007 / 1.300 | 2 / 2 | yes |
| full_wcs_27_132 | 0.98555 to 0.98828 | 0.98691 | 0.89742 | 89.50 | n/a | 0.897 | 4.821 | 0.007 / 1.300 | 2 / 2 | yes |
| full_wcs_125_108 | 0.98008 to 0.98281 | 0.98145 | 0.90125 | 80.20 | n/a | 0.901 | 4.005 | 0.011 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.98008 to 0.98281 | 0.98145 | 0.90124 | 80.21 | n/a | 0.901 | 4.538 | 0.011 / 1.300 | 2 / 2 | yes |
| full_wcs_125_132 | 0.98008 to 0.98281 | 0.98145 | 0.90127 | 80.18 | n/a | 0.901 | 5.088 | 0.011 / 1.300 | 2 / 2 | yes |
| nohys_tt_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98655 | 0.36 | yes | 0.986 | 5.164 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_tt_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98499 | 1.92 | yes | 0.985 | 5.210 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_tt_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.98114 | 8.51 | no | 0.981 | 5.928 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_ss_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98808 | -1.17 | yes | 0.988 | 5.004 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_ss_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98676 | 0.15 | yes | 0.987 | 5.026 | 0.007 / 1.300 | 2 / 2 | yes |
| nohys_ss_125_120 | 0.98555 to 0.98828 | 0.98691 | 0.98348 | 3.43 | yes | 0.983 | 5.314 | 0.011 / 1.300 | 2 / 2 | yes |
| nohys_ff_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98508 | 1.83 | yes | 0.985 | 5.346 | 0.004 / 1.300 | 2 / 2 | yes |
| nohys_ff_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98320 | 3.71 | n/a | 0.983 | 5.471 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_ff_125_120 | 0.99375 to 0.99648 | 0.99512 | 0.97943 | 15.69 | no | 0.979 | 7.687 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_sf_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98664 | 0.27 | yes | 0.987 | 5.085 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_sf_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98532 | 1.59 | yes | 0.985 | 5.120 | 0.007 / 1.300 | 2 / 2 | yes |
| nohys_sf_125_120 | 0.98555 to 0.98828 | 0.98691 | 0.98263 | 4.29 | n/a | 0.983 | 5.776 | 0.010 / 1.300 | 2 / 2 | yes |
| nohys_fs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98628 | 0.63 | yes | 0.986 | 5.245 | 0.004 / 1.300 | 2 / 2 | yes |
| nohys_fs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98271 | 4.20 | n/a | 0.983 | 5.313 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_fs_125_120 | 0.99102 to 0.99375 | 0.99238 | 0.97437 | 18.02 | no | 0.974 | 6.236 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98676 | 0.15 | yes | 0.987 | 5.683 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98523 | 1.69 | yes | 0.985 | 5.727 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.98170 | 7.95 | no | 0.982 | 6.441 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98641 | 0.50 | yes | 0.986 | 4.736 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98483 | 2.08 | yes | 0.985 | 4.782 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.98063 | 9.02 | no | 0.980 | 5.504 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98655 | 0.36 | yes | 0.986 | 5.164 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98499 | 1.92 | yes | 0.985 | 5.210 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.98114 | 8.51 | no | 0.981 | 5.928 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98655 | 0.36 | yes | 0.986 | 5.164 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98499 | 1.92 | yes | 0.985 | 5.210 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_125_120 | 0.98828 to 0.99102 | 0.98965 | 0.98114 | 8.51 | no | 0.981 | 5.928 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_bcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98521 | 1.71 | yes | 0.985 | 5.880 | 0.004 / 1.300 | 2 / 2 | yes |
| nohys_bcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98348 | 3.43 | yes | 0.983 | 6.003 | 0.006 / 1.300 | 2 / 2 | yes |
| nohys_bcs_125_120 | 0.99102 to 0.99375 | 0.99238 | 0.98004 | 12.35 | no | 0.980 | 8.163 | 0.009 / 1.300 | 2 / 2 | yes |
| nohys_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98796 | -1.05 | yes | 0.988 | 4.588 | 0.005 / 1.300 | 2 / 2 | yes |
| nohys_wcs_27_120 | 0.98555 to 0.98828 | 0.98691 | 0.98653 | 0.39 | yes | 0.986 | 4.611 | 0.007 / 1.300 | 2 / 2 | yes |
| nohys_wcs_125_120 | 0.98555 to 0.98828 | 0.98691 | 0.98307 | 3.85 | n/a | 0.983 | 4.899 | 0.011 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_108 | 0.60000 | 0.00092 | 0.292 | yes |
| full_tt_m40_120 | 0.60000 | 0.00096 | 0.291 | yes |
| full_tt_m40_132 | 0.60000 | 0.00099 | 0.289 | yes |
| full_tt_27_108 | 0.59999 | 0.00127 | 0.292 | yes |
| full_tt_27_120 | 0.59999 | 0.00131 | 0.290 | yes |
| full_tt_27_132 | 0.59999 | 0.00134 | 0.288 | yes |
| full_tt_125_108 | 0.59971 | 0.00194 | 0.292 | yes |
| full_tt_125_120 | 0.59971 | 0.00197 | 0.290 | yes |
| full_tt_125_132 | 0.59971 | 0.00199 | 0.288 | yes |
| full_ss_m40_108 | 0.60000 | 0.00091 | 0.290 | yes |
| full_ss_m40_120 | 0.60000 | 0.00096 | 0.288 | yes |
| full_ss_m40_132 | 0.60000 | 0.00101 | 0.286 | yes |
| full_ss_27_108 | 0.60000 | 0.00128 | 0.290 | yes |
| full_ss_27_120 | 0.60000 | 0.00134 | 0.287 | yes |
| full_ss_27_132 | 0.60000 | 0.00138 | 0.285 | yes |
| full_ss_125_108 | 0.59985 | 0.00202 | 0.290 | yes |
| full_ss_125_120 | 0.59985 | 0.00206 | 0.288 | yes |
| full_ss_125_132 | 0.59985 | 0.00210 | 0.286 | yes |
| full_ff_m40_108 | 0.60000 | 0.00092 | 0.294 | yes |
| full_ff_m40_120 | 0.60000 | 0.00094 | 0.293 | yes |
| full_ff_m40_132 | 0.60000 | 0.00087 | 0.291 | yes |
| full_ff_27_108 | 0.59998 | 0.00125 | 0.294 | yes |
| full_ff_27_120 | 0.59998 | 0.00126 | 0.292 | yes |
| full_ff_27_132 | 0.59998 | 0.00128 | 0.291 | yes |
| full_ff_125_108 | 0.59945 | 0.00182 | 0.293 | yes |
| full_ff_125_120 | 0.59945 | 0.00183 | 0.291 | yes |
| full_ff_125_132 | 0.59945 | 0.00183 | 0.290 | yes |
| full_sf_m40_108 | 0.60000 | 0.00103 | 0.293 | yes |
| full_sf_m40_120 | 0.60000 | 0.00105 | 0.292 | yes |
| full_sf_m40_132 | 0.60000 | 0.00107 | 0.290 | yes |
| full_sf_27_108 | 0.60000 | 0.00138 | 0.293 | yes |
| full_sf_27_120 | 0.60000 | 0.00141 | 0.291 | yes |
| full_sf_27_132 | 0.60000 | 0.00143 | 0.290 | yes |
| full_sf_125_108 | 0.59983 | 0.00206 | 0.293 | yes |
| full_sf_125_120 | 0.59983 | 0.00209 | 0.291 | yes |
| full_sf_125_132 | 0.59983 | 0.00212 | 0.289 | yes |
| full_fs_m40_108 | 0.60000 | 0.00082 | 0.291 | yes |
| full_fs_m40_120 | 0.60000 | 0.00087 | 0.289 | yes |
| full_fs_m40_132 | 0.60000 | 0.00090 | 0.287 | yes |
| full_fs_27_108 | 0.59998 | 0.00117 | 0.291 | yes |
| full_fs_27_120 | 0.59998 | 0.00120 | 0.289 | yes |
| full_fs_27_132 | 0.59998 | 0.00123 | 0.287 | yes |
| full_fs_125_108 | 0.59950 | 0.00182 | 0.291 | yes |
| full_fs_125_120 | 0.59950 | 0.00185 | 0.289 | yes |
| full_fs_125_132 | 0.59950 | 0.00187 | 0.287 | yes |
| full_res_bcs_m40_108 | 0.60000 | 0.00085 | 0.293 | yes |
| full_res_bcs_m40_120 | 0.60000 | 0.00090 | 0.291 | yes |
| full_res_bcs_m40_132 | 0.60000 | 0.00095 | 0.289 | yes |
| full_res_bcs_27_108 | 0.59999 | 0.00122 | 0.292 | yes |
| full_res_bcs_27_120 | 0.59999 | 0.00127 | 0.290 | yes |
| full_res_bcs_27_132 | 0.59999 | 0.00132 | 0.288 | yes |
| full_res_bcs_125_108 | 0.59970 | 0.00194 | 0.292 | yes |
| full_res_bcs_125_120 | 0.59970 | 0.00199 | 0.290 | yes |
| full_res_bcs_125_132 | 0.59971 | 0.00203 | 0.288 | yes |
| full_res_wcs_m40_108 | 0.60000 | 0.00094 | 0.292 | yes |
| full_res_wcs_m40_120 | 0.60000 | 0.00096 | 0.291 | yes |
| full_res_wcs_m40_132 | 0.60000 | 0.00098 | 0.289 | yes |
| full_res_wcs_27_108 | 0.59999 | 0.00127 | 0.292 | yes |
| full_res_wcs_27_120 | 0.59999 | 0.00129 | 0.290 | yes |
| full_res_wcs_27_132 | 0.59999 | 0.00130 | 0.288 | yes |
| full_res_wcs_125_108 | 0.59971 | 0.00188 | 0.292 | yes |
| full_res_wcs_125_120 | 0.59971 | 0.00191 | 0.290 | yes |
| full_res_wcs_125_132 | 0.59971 | 0.00192 | 0.288 | yes |
| full_hbt_bcs_m40_108 | 0.60000 | 0.00092 | 0.292 | yes |
| full_hbt_bcs_m40_120 | 0.60000 | 0.00096 | 0.291 | yes |
| full_hbt_bcs_m40_132 | 0.60000 | 0.00099 | 0.289 | yes |
| full_hbt_bcs_27_108 | 0.59999 | 0.00127 | 0.292 | yes |
| full_hbt_bcs_27_120 | 0.59999 | 0.00131 | 0.290 | yes |
| full_hbt_bcs_27_132 | 0.59999 | 0.00134 | 0.288 | yes |
| full_hbt_bcs_125_108 | 0.59971 | 0.00194 | 0.292 | yes |
| full_hbt_bcs_125_120 | 0.59971 | 0.00197 | 0.290 | yes |
| full_hbt_bcs_125_132 | 0.59971 | 0.00199 | 0.288 | yes |
| full_hbt_wcs_m40_108 | 0.60000 | 0.00092 | 0.292 | yes |
| full_hbt_wcs_m40_120 | 0.60000 | 0.00096 | 0.291 | yes |
| full_hbt_wcs_m40_132 | 0.60000 | 0.00099 | 0.289 | yes |
| full_hbt_wcs_27_108 | 0.59999 | 0.00127 | 0.292 | yes |
| full_hbt_wcs_27_120 | 0.59999 | 0.00131 | 0.290 | yes |
| full_hbt_wcs_27_132 | 0.59999 | 0.00134 | 0.288 | yes |
| full_hbt_wcs_125_108 | 0.59971 | 0.00194 | 0.292 | yes |
| full_hbt_wcs_125_120 | 0.59971 | 0.00197 | 0.290 | yes |
| full_hbt_wcs_125_132 | 0.59971 | 0.00199 | 0.288 | yes |
| full_bcs_m40_108 | 0.60000 | 0.00089 | 0.294 | yes |
| full_bcs_m40_120 | 0.60000 | 0.00092 | 0.293 | yes |
| full_bcs_m40_132 | 0.60000 | 0.00094 | 0.291 | yes |
| full_bcs_27_108 | 0.59998 | 0.00124 | 0.294 | yes |
| full_bcs_27_120 | 0.59998 | 0.00127 | 0.292 | yes |
| full_bcs_27_132 | 0.59998 | 0.00129 | 0.291 | yes |
| full_bcs_125_108 | 0.59944 | 0.00185 | 0.293 | yes |
| full_bcs_125_120 | 0.59945 | 0.00187 | 0.291 | yes |
| full_bcs_125_132 | 0.59945 | 0.00188 | 0.290 | yes |
| full_wcs_m40_108 | 0.60000 | 0.00096 | 0.290 | yes |
| full_wcs_m40_120 | 0.60000 | 0.00100 | 0.288 | yes |
| full_wcs_m40_132 | 0.60000 | 0.00103 | 0.285 | yes |
| full_wcs_27_108 | 0.60000 | 0.00131 | 0.290 | yes |
| full_wcs_27_120 | 0.60000 | 0.00135 | 0.287 | yes |
| full_wcs_27_132 | 0.60000 | 0.00137 | 0.285 | yes |
| full_wcs_125_108 | 0.59985 | 0.00199 | 0.290 | yes |
| full_wcs_125_120 | 0.59985 | 0.00201 | 0.288 | yes |
| full_wcs_125_132 | 0.59985 | 0.00204 | 0.285 | yes |
| nocap_tt_m40_120 | 0.00391 | 0.00003 | -0.596 | no |
| nocap_tt_27_120 | 0.00567 | 0.00005 | -0.594 | no |
| nocap_tt_125_120 | 0.00918 | 0.00009 | -0.591 | no |
| nocap_ss_m40_120 | 0.00406 | 0.00004 | -0.596 | no |
| nocap_ss_27_120 | 0.00588 | 0.00004 | -0.594 | no |
| nocap_ss_125_120 | 0.00950 | 0.00007 | -0.591 | no |
| nocap_ff_m40_120 | 0.00382 | 0.00004 | -0.596 | no |
| nocap_ff_27_120 | 0.00553 | 0.00006 | -0.594 | no |
| nocap_ff_125_120 | 0.00857 | 0.00010 | -0.591 | no |
| nocap_sf_m40_120 | 0.00398 | 0.00004 | -0.596 | no |
| nocap_sf_27_120 | 0.00577 | 0.00005 | -0.594 | no |
| nocap_sf_125_120 | 0.00932 | 0.00008 | -0.591 | no |
| nocap_fs_m40_120 | 0.00386 | 0.00003 | -0.596 | no |
| nocap_fs_27_120 | 0.00560 | 0.00005 | -0.594 | no |
| nocap_fs_125_120 | 0.00900 | 0.00009 | -0.591 | no |
| nocap_res_bcs_m40_120 | 0.00391 | 0.00002 | -0.596 | no |
| nocap_res_bcs_27_120 | 0.00566 | 0.00003 | -0.594 | no |
| nocap_res_bcs_125_120 | 0.00915 | 0.00006 | -0.591 | no |
| nocap_res_wcs_m40_120 | 0.00392 | 0.00005 | -0.596 | no |
| nocap_res_wcs_27_120 | 0.00568 | 0.00006 | -0.594 | no |
| nocap_res_wcs_125_120 | 0.00921 | 0.00012 | -0.591 | no |
| nocap_hbt_bcs_m40_120 | 0.00391 | 0.00003 | -0.596 | no |
| nocap_hbt_bcs_27_120 | 0.00567 | 0.00005 | -0.594 | no |
| nocap_hbt_bcs_125_120 | 0.00918 | 0.00009 | -0.591 | no |
| nocap_hbt_wcs_m40_120 | 0.00391 | 0.00003 | -0.596 | no |
| nocap_hbt_wcs_27_120 | 0.00567 | 0.00005 | -0.594 | no |
| nocap_hbt_wcs_125_120 | 0.00918 | 0.00009 | -0.591 | no |
| nocap_bcs_m40_120 | 0.00382 | 0.00002 | -0.596 | no |
| nocap_bcs_27_120 | 0.00552 | 0.00004 | -0.594 | no |
| nocap_bcs_125_120 | 0.00856 | 0.00007 | -0.591 | no |
| nocap_wcs_m40_120 | 0.00406 | 0.00005 | -0.596 | no |
| nocap_wcs_27_120 | 0.00589 | 0.00006 | -0.594 | no |
| nocap_wcs_125_120 | 0.00952 | 0.00010 | -0.590 | no |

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
| full_tt_m40_108 | 0.60 V | 0.60000 | 0.00453 | 1.663 | 1.602 | no | yes |
| full_tt_m40_108 | trip − 50 mV | 0.84766 | 0.00382 | 1.958 | 1.833 | no | yes |
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00453 | 1.739 | 1.665 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.84758 | 0.00382 | 2.025 | 1.900 | no | yes |
| full_tt_m40_132 | 0.60 V | 0.60000 | 0.00453 | 1.806 | 1.724 | no | yes |
| full_tt_m40_132 | trip − 50 mV | 0.84758 | 0.00382 | 2.085 | 1.960 | no | yes |
| full_tt_27_108 | 0.60 V | 0.60000 | 0.00630 | 1.881 | 1.821 | no | yes |
| full_tt_27_108 | trip − 50 mV | 0.84658 | 0.00555 | 2.129 | 2.004 | no | yes |
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00630 | 1.953 | 1.879 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.84645 | 0.00555 | 2.196 | 2.071 | no | yes |
| full_tt_27_132 | 0.60 V | 0.60000 | 0.00630 | 2.016 | 1.934 | no | yes |
| full_tt_27_132 | trip − 50 mV | 0.84645 | 0.00555 | 2.252 | 2.127 | no | yes |
| full_tt_125_108 | 0.60 V | 0.60000 | 0.00949 | 2.301 | 2.243 | no | yes |
| full_tt_125_108 | trip − 50 mV | 0.85890 | 0.00882 | 2.424 | 2.299 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00950 | 2.368 | 2.297 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.85895 | 0.00883 | 2.488 | 2.363 | no | yes |
| full_tt_125_132 | 0.60 V | 0.60000 | 0.00951 | 2.424 | 2.344 | no | yes |
| full_tt_125_132 | trip − 50 mV | 0.85891 | 0.00885 | 2.539 | 2.414 | no | yes |
| full_ss_m40_108 | 0.60 V | 0.60000 | 0.00529 | 1.521 | 1.461 | no | yes |
| full_ss_m40_108 | trip − 50 mV | 0.84951 | 0.00414 | 1.789 | 1.664 | no | yes |
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.00529 | 1.601 | 1.528 | no | yes |
| full_ss_m40_120 | trip − 50 mV | 0.84954 | 0.00414 | 1.858 | 1.733 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.00529 | 1.673 | 1.591 | no | yes |
| full_ss_m40_132 | trip − 50 mV | 0.84956 | 0.00414 | 1.922 | 1.797 | no | yes |
| full_ss_27_108 | 0.60 V | 0.60000 | 0.00722 | 1.679 | 1.618 | no | yes |
| full_ss_27_108 | trip − 50 mV | 0.84778 | 0.00601 | 1.954 | 1.829 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00722 | 1.757 | 1.684 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.84768 | 0.00601 | 2.024 | 1.899 | no | yes |
| full_ss_27_132 | 0.60 V | 0.60000 | 0.00722 | 1.828 | 1.746 | no | yes |
| full_ss_27_132 | trip − 50 mV | 0.84768 | 0.00601 | 2.086 | 1.961 | no | yes |
| full_ss_125_108 | 0.60 V | 0.60000 | 0.01063 | 2.080 | 2.021 | no | yes |
| full_ss_125_108 | trip − 50 mV | 0.85144 | 0.00949 | 2.261 | 2.136 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.01063 | 2.157 | 2.084 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.85144 | 0.00949 | 2.332 | 2.207 | no | yes |
| full_ss_125_132 | 0.60 V | 0.60000 | 0.01063 | 2.226 | 2.145 | no | yes |
| full_ss_125_132 | trip − 50 mV | 0.85146 | 0.00949 | 2.394 | 2.269 | no | yes |
| full_ff_m40_108 | 0.60 V | 0.60000 | 0.00397 | 1.862 | 1.801 | no | yes |
| full_ff_m40_108 | trip − 50 mV | 0.84608 | 0.00357 | 2.129 | 2.004 | no | yes |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00397 | 1.926 | 1.853 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.84599 | 0.00357 | 2.190 | 2.065 | no | yes |
| full_ff_m40_132 | 0.60 V | 0.60000 | 0.00397 | 1.979 | 1.897 | no | yes |
| full_ff_m40_132 | trip − 50 mV | 0.84608 | 0.00357 | 2.239 | 2.114 | no | yes |
| full_ff_27_108 | 0.60 V | 0.60000 | 0.00559 | 2.104 | 2.044 | no | yes |
| full_ff_27_108 | trip − 50 mV | 0.84886 | 0.00518 | 2.302 | 2.177 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00559 | 2.160 | 2.087 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.84883 | 0.00518 | 2.357 | 2.232 | no | yes |
| full_ff_27_132 | 0.60 V | 0.60000 | 0.00559 | 2.201 | 2.119 | no | yes |
| full_ff_27_132 | trip − 50 mV | 0.84878 | 0.00519 | 2.397 | 2.272 | no | yes |
| full_ff_125_108 | 0.60 V | 0.60000 | 0.00865 | 2.464 | 2.410 | no | yes |
| full_ff_125_108 | trip − 50 mV | 0.87233 | 0.00834 | 2.525 | 2.400 | no | yes |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00867 | 2.503 | 2.435 | no | yes |
| full_ff_125_120 | trip − 50 mV | 0.87236 | 0.00836 | 2.568 | 2.443 | no | yes |
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00867 | 2.518 | 2.440 | no | yes |
| full_ff_125_132 | trip − 50 mV | 0.87230 | 0.00837 | 2.589 | 2.464 | no | yes |
| full_sf_m40_108 | 0.60 V | 0.60000 | 0.00488 | 1.664 | 1.604 | no | yes |
| full_sf_m40_108 | trip − 50 mV | 0.84826 | 0.00398 | 1.958 | 1.833 | no | yes |
| full_sf_m40_120 | 0.60 V | 0.60000 | 0.00488 | 1.742 | 1.668 | no | yes |
| full_sf_m40_120 | trip − 50 mV | 0.84824 | 0.00398 | 2.026 | 1.901 | no | yes |
| full_sf_m40_132 | 0.60 V | 0.60000 | 0.00488 | 1.812 | 1.730 | no | yes |
| full_sf_m40_132 | trip − 50 mV | 0.84825 | 0.00398 | 2.088 | 1.963 | no | yes |
| full_sf_27_108 | 0.60 V | 0.60000 | 0.00673 | 1.871 | 1.811 | no | yes |
| full_sf_27_108 | trip − 50 mV | 0.84795 | 0.00577 | 2.113 | 1.988 | no | yes |
| full_sf_27_120 | 0.60 V | 0.60000 | 0.00673 | 1.947 | 1.874 | no | yes |
| full_sf_27_120 | trip − 50 mV | 0.84799 | 0.00577 | 2.181 | 2.056 | no | yes |
| full_sf_27_132 | 0.60 V | 0.60000 | 0.00673 | 2.015 | 1.933 | no | yes |
| full_sf_27_132 | trip − 50 mV | 0.84795 | 0.00577 | 2.242 | 2.117 | no | yes |
| full_sf_125_108 | 0.60 V | 0.60000 | 0.01003 | 2.255 | 2.196 | no | yes |
| full_sf_125_108 | trip − 50 mV | 0.85412 | 0.00914 | 2.372 | 2.247 | no | yes |
| full_sf_125_120 | 0.60 V | 0.60000 | 0.01004 | 2.329 | 2.256 | no | yes |
| full_sf_125_120 | trip − 50 mV | 0.85415 | 0.00915 | 2.439 | 2.314 | no | yes |
| full_sf_125_132 | 0.60 V | 0.60000 | 0.01004 | 2.392 | 2.312 | no | yes |
| full_sf_125_132 | trip − 50 mV | 0.85424 | 0.00916 | 2.497 | 2.372 | no | yes |
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00423 | 1.662 | 1.599 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.83878 | 0.00370 | 1.949 | 1.824 | no | yes |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.00423 | 1.734 | 1.659 | no | yes |
| full_fs_m40_120 | trip − 50 mV | 0.83869 | 0.00370 | 2.015 | 1.890 | no | yes |
| full_fs_m40_132 | 0.60 V | 0.60000 | 0.00423 | 1.796 | 1.712 | no | yes |
| full_fs_m40_132 | trip − 50 mV | 0.83878 | 0.00370 | 2.072 | 1.947 | no | yes |
| full_fs_27_108 | 0.60 V | 0.60000 | 0.00593 | 1.889 | 1.826 | no | yes |
| full_fs_27_108 | trip − 50 mV | 0.83482 | 0.00537 | 2.162 | 2.037 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00593 | 1.954 | 1.878 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.83484 | 0.00537 | 2.227 | 2.102 | no | yes |
| full_fs_27_132 | 0.60 V | 0.60000 | 0.00593 | 2.007 | 1.923 | no | yes |
| full_fs_27_132 | trip − 50 mV | 0.83481 | 0.00537 | 2.280 | 2.155 | no | yes |
| full_fs_125_108 | 0.60 V | 0.60000 | 0.00903 | 2.331 | 2.275 | no | yes |
| full_fs_125_108 | trip − 50 mV | 0.86632 | 0.00855 | 2.471 | 2.346 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00904 | 2.388 | 2.319 | no | yes |
| full_fs_125_120 | trip − 50 mV | 0.86631 | 0.00857 | 2.526 | 2.401 | no | yes |
| full_fs_125_132 | 0.60 V | 0.60000 | 0.00905 | 2.428 | 2.350 | no | yes |
| full_fs_125_132 | trip − 50 mV | 0.86631 | 0.00858 | 2.566 | 2.441 | no | yes |
| full_res_bcs_m40_108 | 0.60 V | 0.60000 | 0.00453 | 1.402 | 1.342 | no | yes |
| full_res_bcs_m40_108 | trip − 50 mV | 0.84790 | 0.00382 | 1.642 | 1.517 | no | yes |
| full_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 1.469 | 1.396 | no | yes |
| full_res_bcs_m40_120 | trip − 50 mV | 0.84781 | 0.00382 | 1.700 | 1.575 | no | yes |
| full_res_bcs_m40_132 | 0.60 V | 0.60000 | 0.00453 | 1.528 | 1.446 | no | yes |
| full_res_bcs_m40_132 | trip − 50 mV | 0.84788 | 0.00382 | 1.752 | 1.627 | no | yes |
| full_res_bcs_27_108 | 0.60 V | 0.60000 | 0.00630 | 1.580 | 1.520 | no | yes |
| full_res_bcs_27_108 | trip − 50 mV | 0.84692 | 0.00555 | 1.783 | 1.658 | no | yes |
| full_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 1.644 | 1.570 | no | yes |
| full_res_bcs_27_120 | trip − 50 mV | 0.84683 | 0.00555 | 1.841 | 1.716 | no | yes |
| full_res_bcs_27_132 | 0.60 V | 0.60000 | 0.00630 | 1.699 | 1.617 | no | yes |
| full_res_bcs_27_132 | trip − 50 mV | 0.84694 | 0.00555 | 1.891 | 1.766 | no | yes |
| full_res_bcs_125_108 | 0.60 V | 0.60000 | 0.00947 | 1.925 | 1.868 | no | yes |
| full_res_bcs_125_108 | trip − 50 mV | 0.85865 | 0.00879 | 2.029 | 1.904 | no | yes |
| full_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00947 | 1.985 | 1.914 | no | yes |
| full_res_bcs_125_120 | trip − 50 mV | 0.85861 | 0.00879 | 2.085 | 1.960 | no | yes |
| full_res_bcs_125_132 | 0.60 V | 0.60000 | 0.00947 | 2.035 | 1.955 | no | yes |
| full_res_bcs_125_132 | trip − 50 mV | 0.85861 | 0.00879 | 2.132 | 2.007 | no | yes |
| full_res_wcs_m40_108 | 0.60 V | 0.60000 | 0.00453 | 1.948 | 1.887 | no | yes |
| full_res_wcs_m40_108 | trip − 50 mV | 0.84740 | 0.00382 | 2.305 | 2.180 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 2.033 | 1.960 | no | yes |
| full_res_wcs_m40_120 | trip − 50 mV | 0.84737 | 0.00382 | 2.382 | 2.257 | no | yes |
| full_res_wcs_m40_132 | 0.60 V | 0.60000 | 0.00453 | 2.109 | 2.027 | no | yes |
| full_res_wcs_m40_132 | trip − 50 mV | 0.84742 | 0.00382 | 2.450 | 2.325 | no | yes |
| full_res_wcs_27_108 | 0.60 V | 0.60000 | 0.00630 | 2.211 | 2.150 | no | yes |
| full_res_wcs_27_108 | trip − 50 mV | 0.84612 | 0.00556 | 2.508 | 2.383 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 2.292 | 2.218 | no | yes |
| full_res_wcs_27_120 | trip − 50 mV | 0.84622 | 0.00556 | 2.584 | 2.459 | no | yes |
| full_res_wcs_27_132 | 0.60 V | 0.60000 | 0.00630 | 2.362 | 2.280 | no | yes |
| full_res_wcs_27_132 | trip − 50 mV | 0.84622 | 0.00556 | 2.648 | 2.523 | no | yes |
| full_res_wcs_125_108 | 0.60 V | 0.60000 | 0.00968 | 2.712 | 2.655 | no | yes |
| full_res_wcs_125_108 | trip − 50 mV | 0.85923 | 0.00928 | 2.857 | 2.732 | no | yes |
| full_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00979 | 2.788 | 2.717 | no | yes |
| full_res_wcs_125_120 | trip − 50 mV | 0.85921 | 0.00953 | 2.928 | 2.803 | no | yes |
| full_res_wcs_125_132 | 0.60 V | 0.60000 | 0.00989 | 2.849 | 2.769 | no | yes |
| full_res_wcs_125_132 | trip − 50 mV | 0.85923 | 0.00987 | 2.985 | 2.860 | no | yes |
| full_hbt_bcs_m40_108 | 0.60 V | 0.60000 | 0.00453 | 1.663 | 1.602 | no | yes |
| full_hbt_bcs_m40_108 | trip − 50 mV | 0.84766 | 0.00382 | 1.958 | 1.833 | no | yes |
| full_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 1.739 | 1.665 | no | yes |
| full_hbt_bcs_m40_120 | trip − 50 mV | 0.84758 | 0.00382 | 2.025 | 1.900 | no | yes |
| full_hbt_bcs_m40_132 | 0.60 V | 0.60000 | 0.00453 | 1.806 | 1.724 | no | yes |
| full_hbt_bcs_m40_132 | trip − 50 mV | 0.84758 | 0.00382 | 2.085 | 1.960 | no | yes |
| full_hbt_bcs_27_108 | 0.60 V | 0.60000 | 0.00630 | 1.881 | 1.821 | no | yes |
| full_hbt_bcs_27_108 | trip − 50 mV | 0.84658 | 0.00555 | 2.129 | 2.004 | no | yes |
| full_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 1.953 | 1.879 | no | yes |
| full_hbt_bcs_27_120 | trip − 50 mV | 0.84645 | 0.00555 | 2.196 | 2.071 | no | yes |
| full_hbt_bcs_27_132 | 0.60 V | 0.60000 | 0.00630 | 2.016 | 1.934 | no | yes |
| full_hbt_bcs_27_132 | trip − 50 mV | 0.84645 | 0.00555 | 2.252 | 2.127 | no | yes |
| full_hbt_bcs_125_108 | 0.60 V | 0.60000 | 0.00949 | 2.301 | 2.243 | no | yes |
| full_hbt_bcs_125_108 | trip − 50 mV | 0.85890 | 0.00882 | 2.424 | 2.299 | no | yes |
| full_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00950 | 2.368 | 2.297 | no | yes |
| full_hbt_bcs_125_120 | trip − 50 mV | 0.85895 | 0.00883 | 2.488 | 2.363 | no | yes |
| full_hbt_bcs_125_132 | 0.60 V | 0.60000 | 0.00951 | 2.424 | 2.344 | no | yes |
| full_hbt_bcs_125_132 | trip − 50 mV | 0.85891 | 0.00885 | 2.539 | 2.414 | no | yes |
| full_hbt_wcs_m40_108 | 0.60 V | 0.60000 | 0.00453 | 1.663 | 1.602 | no | yes |
| full_hbt_wcs_m40_108 | trip − 50 mV | 0.84766 | 0.00382 | 1.958 | 1.833 | no | yes |
| full_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 1.739 | 1.665 | no | yes |
| full_hbt_wcs_m40_120 | trip − 50 mV | 0.84758 | 0.00382 | 2.025 | 1.900 | no | yes |
| full_hbt_wcs_m40_132 | 0.60 V | 0.60000 | 0.00453 | 1.806 | 1.724 | no | yes |
| full_hbt_wcs_m40_132 | trip − 50 mV | 0.84758 | 0.00382 | 2.085 | 1.960 | no | yes |
| full_hbt_wcs_27_108 | 0.60 V | 0.60000 | 0.00630 | 1.881 | 1.821 | no | yes |
| full_hbt_wcs_27_108 | trip − 50 mV | 0.84658 | 0.00555 | 2.129 | 2.004 | no | yes |
| full_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 1.953 | 1.879 | no | yes |
| full_hbt_wcs_27_120 | trip − 50 mV | 0.84645 | 0.00555 | 2.196 | 2.071 | no | yes |
| full_hbt_wcs_27_132 | 0.60 V | 0.60000 | 0.00630 | 2.016 | 1.934 | no | yes |
| full_hbt_wcs_27_132 | trip − 50 mV | 0.84645 | 0.00555 | 2.252 | 2.127 | no | yes |
| full_hbt_wcs_125_108 | 0.60 V | 0.60000 | 0.00949 | 2.301 | 2.243 | no | yes |
| full_hbt_wcs_125_108 | trip − 50 mV | 0.85890 | 0.00882 | 2.424 | 2.299 | no | yes |
| full_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00950 | 2.368 | 2.297 | no | yes |
| full_hbt_wcs_125_120 | trip − 50 mV | 0.85895 | 0.00883 | 2.488 | 2.363 | no | yes |
| full_hbt_wcs_125_132 | 0.60 V | 0.60000 | 0.00951 | 2.424 | 2.344 | no | yes |
| full_hbt_wcs_125_132 | trip − 50 mV | 0.85891 | 0.00885 | 2.539 | 2.414 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00397 | 1.565 | 1.505 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.84626 | 0.00357 | 1.783 | 1.658 | no | yes |
| full_bcs_m40_120 | 0.60 V | 0.60000 | 0.00397 | 1.622 | 1.549 | no | yes |
| full_bcs_m40_120 | trip − 50 mV | 0.84634 | 0.00357 | 1.837 | 1.712 | no | yes |
| full_bcs_m40_132 | 0.60 V | 0.60000 | 0.00397 | 1.670 | 1.588 | no | yes |
| full_bcs_m40_132 | trip − 50 mV | 0.84629 | 0.00357 | 1.882 | 1.757 | no | yes |
| full_bcs_27_108 | 0.60 V | 0.60000 | 0.00559 | 1.764 | 1.704 | no | yes |
| full_bcs_27_108 | trip − 50 mV | 0.84891 | 0.00518 | 1.927 | 1.802 | no | yes |
| full_bcs_27_120 | 0.60 V | 0.60000 | 0.00559 | 1.815 | 1.742 | no | yes |
| full_bcs_27_120 | trip − 50 mV | 0.84891 | 0.00518 | 1.977 | 1.852 | no | yes |
| full_bcs_27_132 | 0.60 V | 0.60000 | 0.00559 | 1.853 | 1.771 | no | yes |
| full_bcs_27_132 | trip − 50 mV | 0.84890 | 0.00518 | 2.013 | 1.888 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00857 | 2.065 | 2.010 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.87100 | 0.00824 | 2.118 | 1.993 | no | yes |
| full_bcs_125_120 | 0.60 V | 0.60000 | 0.00857 | 2.104 | 2.035 | no | yes |
| full_bcs_125_120 | trip − 50 mV | 0.87100 | 0.00824 | 2.158 | 2.033 | no | yes |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00857 | 2.124 | 2.046 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.87103 | 0.00825 | 2.181 | 2.056 | no | yes |
| full_wcs_m40_108 | 0.60 V | 0.60000 | 0.00529 | 1.771 | 1.711 | no | yes |
| full_wcs_m40_108 | trip − 50 mV | 0.84941 | 0.00414 | 2.104 | 1.979 | no | yes |
| full_wcs_m40_120 | 0.60 V | 0.60000 | 0.00529 | 1.861 | 1.788 | no | yes |
| full_wcs_m40_120 | trip − 50 mV | 0.84944 | 0.00414 | 2.183 | 2.058 | no | yes |
| full_wcs_m40_132 | 0.60 V | 0.60000 | 0.00529 | 1.944 | 1.862 | no | yes |
| full_wcs_m40_132 | trip − 50 mV | 0.84944 | 0.00414 | 2.255 | 2.130 | no | yes |
| full_wcs_27_108 | 0.60 V | 0.60000 | 0.00722 | 1.967 | 1.906 | no | yes |
| full_wcs_27_108 | trip − 50 mV | 0.84732 | 0.00601 | 2.300 | 2.175 | no | yes |
| full_wcs_27_120 | 0.60 V | 0.60000 | 0.00722 | 2.056 | 1.982 | no | yes |
| full_wcs_27_120 | trip − 50 mV | 0.84742 | 0.00601 | 2.380 | 2.255 | no | yes |
| full_wcs_27_132 | 0.60 V | 0.60000 | 0.00722 | 2.136 | 2.054 | no | yes |
| full_wcs_27_132 | trip − 50 mV | 0.84742 | 0.00601 | 2.452 | 2.327 | no | yes |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.01066 | 2.449 | 2.390 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.85125 | 0.00957 | 2.665 | 2.540 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.01068 | 2.537 | 2.464 | no | yes |
| full_wcs_125_120 | trip − 50 mV | 0.85124 | 0.00963 | 2.745 | 2.620 | no | yes |
| full_wcs_125_132 | 0.60 V | 0.60000 | 0.01070 | 2.616 | 2.534 | no | yes |
| full_wcs_125_132 | trip − 50 mV | 0.85127 | 0.00972 | 2.817 | 2.692 | no | yes |
| nocap_tt_m40_120 | 0.60 V | 0.60000 | 0.00453 | 0.520 | n/a | no | n/a |
| nocap_tt_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 0.60 V | 0.60000 | 0.00630 | 0.537 | n/a | no | n/a |
| nocap_tt_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 0.60 V | 0.60000 | 0.00946 | 0.587 | n/a | no | n/a |
| nocap_tt_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 0.60 V | 0.60000 | 0.00529 | 0.532 | n/a | no | n/a |
| nocap_ss_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 0.60 V | 0.60000 | 0.00722 | 0.529 | n/a | no | n/a |
| nocap_ss_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 0.60 V | 0.60000 | 0.01062 | 0.557 | n/a | no | n/a |
| nocap_ss_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 0.60 V | 0.60000 | 0.00397 | 0.533 | n/a | no | n/a |
| nocap_ff_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 0.60 V | 0.60000 | 0.00559 | 0.570 | n/a | no | n/a |
| nocap_ff_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 0.60 V | 0.60000 | 0.00855 | 0.607 | n/a | no | n/a |
| nocap_ff_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 0.60 V | 0.60000 | 0.00488 | 0.487 | n/a | no | n/a |
| nocap_sf_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 0.60 V | 0.60000 | 0.00673 | 0.501 | n/a | no | n/a |
| nocap_sf_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 0.60 V | 0.60000 | 0.01001 | 0.541 | n/a | no | n/a |
| nocap_sf_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 0.60 V | 0.60000 | 0.00423 | 0.548 | n/a | no | n/a |
| nocap_fs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 0.60 V | 0.60000 | 0.00593 | 0.575 | n/a | no | n/a |
| nocap_fs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 0.60 V | 0.60000 | 0.00898 | 0.637 | n/a | no | n/a |
| nocap_fs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 0.482 | n/a | no | n/a |
| nocap_res_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 0.499 | n/a | no | n/a |
| nocap_res_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 0.60 V | 0.60000 | 0.00946 | 0.542 | n/a | no | n/a |
| nocap_res_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 0.558 | n/a | no | n/a |
| nocap_res_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 0.576 | n/a | no | n/a |
| nocap_res_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 0.60 V | 0.60000 | 0.00946 | 0.632 | n/a | no | n/a |
| nocap_res_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 0.520 | n/a | no | n/a |
| nocap_hbt_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 0.537 | n/a | no | n/a |
| nocap_hbt_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00946 | 0.587 | n/a | no | n/a |
| nocap_hbt_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00453 | 0.520 | n/a | no | n/a |
| nocap_hbt_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00630 | 0.537 | n/a | no | n/a |
| nocap_hbt_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00946 | 0.587 | n/a | no | n/a |
| nocap_hbt_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 0.60 V | 0.60000 | 0.00397 | 0.493 | n/a | no | n/a |
| nocap_bcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 0.60 V | 0.60000 | 0.00559 | 0.525 | n/a | no | n/a |
| nocap_bcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 0.60 V | 0.60000 | 0.00855 | 0.560 | n/a | no | n/a |
| nocap_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 0.60 V | 0.60000 | 0.00529 | 0.570 | n/a | no | n/a |
| nocap_wcs_m40_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 0.60 V | 0.60000 | 0.00722 | 0.565 | n/a | no | n/a |
| nocap_wcs_27_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 0.60 V | 0.60000 | 0.01062 | 0.597 | n/a | no | n/a |
| nocap_wcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_108 | 0.00784 | 0.00797 | 0.00782 | 1.727 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_120 | 0.00784 | 0.00797 | 0.00782 | 1.823 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_132 | 0.00784 | 0.00797 | 0.00783 | 1.909 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_108 | 0.00909 | 0.00921 | 0.00907 | 1.789 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_120 | 0.00909 | 0.00921 | 0.00908 | 1.876 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_132 | 0.00909 | 0.00921 | 0.00908 | 1.953 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_125_108 | 0.01143 | 0.01158 | 0.01153 | 2.302 | 1.07986 / 0.00001 / 1.07986 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.01143 | 0.01158 | 0.01156 | 2.373 | 1.19987 / 0.00001 / 1.19987 | 4.36 / 3.25 / 9.90 |
| full_tt_125_132 | 0.01143 | 0.01158 | 0.01159 | 2.433 | 1.31988 / 0.00001 / 1.31988 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_108 | 0.01134 | 0.02024 | 0.01130 | 2.046 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_120 | 0.01134 | 0.02024 | 0.01130 | 2.172 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_132 | 0.01134 | 0.02024 | 0.01130 | 2.278 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_108 | 0.01196 | 0.01223 | 0.01194 | 1.693 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.01196 | 0.01223 | 0.01194 | 1.798 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_132 | 0.01196 | 0.01223 | 0.01194 | 1.892 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_108 | 0.01382 | 0.01403 | 0.01384 | 2.049 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.01382 | 0.01403 | 0.01385 | 2.141 | 1.19995 / 0.00000 / 1.19995 | 4.36 / 3.25 / 9.90 |
| full_ss_125_132 | 0.01382 | 0.01403 | 0.01386 | 2.224 | 1.31995 / 0.00000 / 1.31995 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_108 | 0.00590 | 0.00596 | 0.00589 | 1.736 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00590 | 0.00596 | 0.00589 | 1.810 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_132 | 0.00590 | 0.00596 | 0.00589 | 1.871 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_108 | 0.00727 | 0.00734 | 0.00727 | 1.970 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00727 | 0.00734 | 0.00727 | 2.027 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_ff_27_132 | 0.00727 | 0.00734 | 0.00727 | 2.066 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_ff_125_108 | 0.00976 | 0.00991 | 0.01008 | 2.516 | 1.07972 / 0.00002 / 1.07972 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00976 | 0.00991 | 0.01011 | 2.546 | 1.19973 / 0.00002 / 1.19973 | 4.36 / 3.25 / 9.90 |
| full_ff_125_132 | 0.00976 | 0.00991 | 0.01012 | 2.549 | 1.31975 / 0.00002 / 1.31975 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_108 | 0.00931 | 0.00952 | 0.00929 | 1.686 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_120 | 0.00931 | 0.00952 | 0.00929 | 1.779 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_m40_132 | 0.00931 | 0.00952 | 0.00929 | 1.866 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_108 | 0.01035 | 0.01052 | 0.01034 | 1.749 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_120 | 0.01035 | 0.01052 | 0.01034 | 1.839 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_sf_27_132 | 0.01035 | 0.01052 | 0.01034 | 1.921 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_sf_125_108 | 0.01251 | 0.01267 | 0.01256 | 2.223 | 1.07992 / 0.00001 / 1.07992 | 4.36 / 3.25 / 9.90 |
| full_sf_125_120 | 0.01251 | 0.01267 | 0.01257 | 2.302 | 1.19992 / 0.00001 / 1.19992 | 4.36 / 3.25 / 9.90 |
| full_sf_125_132 | 0.01251 | 0.01267 | 0.01259 | 2.362 | 1.31993 / 0.00001 / 1.31993 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_108 | 0.00676 | 0.00686 | 0.00675 | 1.800 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00676 | 0.00686 | 0.00675 | 1.900 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_132 | 0.00676 | 0.00686 | 0.00675 | 1.985 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_108 | 0.00810 | 0.00820 | 0.00810 | 1.856 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00810 | 0.00820 | 0.00810 | 1.938 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_fs_27_132 | 0.00810 | 0.00820 | 0.00810 | 2.004 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_fs_125_108 | 0.01058 | 0.01077 | 0.01078 | 2.401 | 1.07979 / 0.00001 / 1.07979 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.01058 | 0.01077 | 0.01083 | 2.459 | 1.19980 / 0.00001 / 1.19980 | 4.36 / 3.25 / 9.90 |
| full_fs_125_132 | 0.01058 | 0.01077 | 0.01087 | 2.498 | 1.31982 / 0.00001 / 1.31982 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_108 | 0.00784 | 0.00797 | 0.00782 | 1.490 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_120 | 0.00784 | 0.00797 | 0.00782 | 1.574 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_m40_132 | 0.00784 | 0.00797 | 0.00782 | 1.648 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_108 | 0.00909 | 0.00921 | 0.00907 | 1.519 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_120 | 0.00909 | 0.00921 | 0.00907 | 1.595 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_27_132 | 0.00909 | 0.00921 | 0.00907 | 1.660 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_108 | 0.01143 | 0.01158 | 0.01144 | 1.934 | 1.07986 / 0.00001 / 1.07986 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_120 | 0.01143 | 0.01158 | 0.01145 | 1.998 | 1.19987 / 0.00001 / 1.19987 | 4.36 / 3.25 / 9.90 |
| full_res_bcs_125_132 | 0.01143 | 0.01158 | 0.01145 | 2.049 | 1.31988 / 0.00001 / 1.31988 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_108 | 0.00784 | 0.00797 | 0.00783 | 1.981 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00784 | 0.00797 | 0.00783 | 2.090 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_132 | 0.00784 | 0.00797 | 0.00783 | 2.187 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_108 | 0.00909 | 0.00921 | 0.00908 | 2.082 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00909 | 0.00921 | 0.00908 | 2.181 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_132 | 0.00909 | 0.00921 | 0.00908 | 2.267 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_108 | 0.01143 | 0.01159 | 0.01213 | 2.704 | 1.07986 / 0.00001 / 1.07986 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_120 | 0.01143 | 0.01159 | 0.01310 | 2.785 | 1.19987 / 0.00001 / 1.19987 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_132 | 0.01143 | 0.01159 | 0.01777 | 2.850 | 1.31988 / 0.00001 / 1.31988 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_108 | 0.00784 | 0.00797 | 0.00782 | 1.727 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_120 | 0.00784 | 0.00797 | 0.00782 | 1.823 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_132 | 0.00784 | 0.00797 | 0.00783 | 1.909 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_108 | 0.00909 | 0.00921 | 0.00907 | 1.789 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_120 | 0.00909 | 0.00921 | 0.00908 | 1.876 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_132 | 0.00909 | 0.00921 | 0.00908 | 1.953 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_108 | 0.01143 | 0.01158 | 0.01153 | 2.302 | 1.07986 / 0.00001 / 1.07986 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_120 | 0.01143 | 0.01158 | 0.01156 | 2.373 | 1.19987 / 0.00001 / 1.19987 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_132 | 0.01143 | 0.01158 | 0.01159 | 2.433 | 1.31988 / 0.00001 / 1.31988 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_108 | 0.00784 | 0.00797 | 0.00782 | 1.727 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_120 | 0.00784 | 0.00797 | 0.00782 | 1.823 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_132 | 0.00784 | 0.00797 | 0.00783 | 1.909 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_108 | 0.00909 | 0.00921 | 0.00907 | 1.789 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_120 | 0.00909 | 0.00921 | 0.00908 | 1.876 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_132 | 0.00909 | 0.00921 | 0.00908 | 1.953 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_108 | 0.01143 | 0.01158 | 0.01153 | 2.302 | 1.07986 / 0.00001 / 1.07986 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_120 | 0.01143 | 0.01158 | 0.01156 | 2.373 | 1.19987 / 0.00001 / 1.19987 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_132 | 0.01143 | 0.01158 | 0.01159 | 2.433 | 1.31988 / 0.00001 / 1.31988 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00590 | 0.00596 | 0.00589 | 1.478 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_120 | 0.00590 | 0.00596 | 0.00589 | 1.544 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_132 | 0.00590 | 0.00596 | 0.00589 | 1.598 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_108 | 0.00727 | 0.00734 | 0.00727 | 1.664 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_120 | 0.00727 | 0.00734 | 0.00727 | 1.716 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_132 | 0.00727 | 0.00734 | 0.00727 | 1.754 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00976 | 0.00990 | 0.00981 | 2.115 | 1.07972 / 0.00002 / 1.07972 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_120 | 0.00976 | 0.00990 | 0.00982 | 2.146 | 1.19973 / 0.00002 / 1.19973 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00976 | 0.00990 | 0.00982 | 2.155 | 1.31975 / 0.00002 / 1.31975 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_108 | 0.01134 | 0.01812 | 0.01130 | 2.295 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_120 | 0.01134 | 0.01812 | 0.01131 | 2.436 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_132 | 0.01134 | 0.01812 | 0.01131 | 2.556 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_108 | 0.01196 | 0.01223 | 0.01194 | 1.947 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_120 | 0.01196 | 0.01223 | 0.01194 | 2.067 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_132 | 0.01196 | 0.01223 | 0.01194 | 2.174 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.01382 | 0.01404 | 0.01395 | 2.400 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.01382 | 0.01404 | 0.01402 | 2.505 | 1.19995 / 0.00000 / 1.19995 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_132 | 0.01382 | 0.01404 | 0.01412 | 2.600 | 1.31995 / 0.00000 / 1.31995 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -164.044 to 83.821 | -163.975 to 83.890 | 0.986 to 0.987 | yes | n/a |
| full_tt_m40_108 | return from 0.60 V | n/a | 5.228 to 5.373 | 5.233 to 5.378 | 1.080 to 1.080 | yes | yes |
| full_tt_m40_108 | return from trip − 50 mV | n/a | 5.556 to 5.701 | 5.565 to 5.710 | 1.080 to 1.080 | yes | yes |
| full_tt_m40_108 | 12 V/s recovery from 0.4 V | 0.9863480 to 0.9863586 | 10.404 to 11.313 | 10.409 to 11.319 | 0.986 to 0.986 | yes | yes |
| full_tt_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_tt_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.123 to 6.246 | 6.128 to 6.250 | 1.080 to 1.080 | yes | yes |
| full_tt_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -161.838 to 86.027 | -161.775 to 86.089 | 0.986 to 0.987 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 4.501 to 4.645 | 4.505 to 4.650 | 1.200 to 1.200 | yes | yes |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 4.755 to 4.900 | 4.763 to 4.908 | 1.200 to 1.200 | yes | yes |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.429 | 0.986 to 0.986 | yes | yes |
| full_tt_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_tt_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 5.499 to 5.622 | 5.503 to 5.626 | 1.200 to 1.200 | yes | yes |
| full_tt_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -165.749 to 82.116 | -165.732 to 82.132 | 0.986 to 0.987 | yes | n/a |
| full_tt_m40_132 | return from 0.60 V | n/a | 3.949 to 4.094 | 3.953 to 4.098 | 1.320 to 1.320 | yes | yes |
| full_tt_m40_132 | return from trip − 50 mV | n/a | 4.144 to 4.289 | 4.152 to 4.296 | 1.320 to 1.320 | yes | yes |
| full_tt_m40_132 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.428 | 0.986 to 0.986 | yes | yes |
| full_tt_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_tt_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.095 to 5.218 | 5.099 to 5.222 | 1.320 to 1.320 | yes | yes |
| full_tt_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -78.805 to 169.060 | -77.964 to 169.901 | 0.985 to 0.985 | yes | n/a |
| full_tt_27_108 | return from 0.60 V | n/a | 4.516 to 4.660 | 4.522 to 4.667 | 1.080 to 1.080 | yes | yes |
| full_tt_27_108 | return from trip − 50 mV | n/a | 4.771 to 4.916 | 4.781 to 4.926 | 1.080 to 1.080 | yes | yes |
| full_tt_27_108 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_tt_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 5.020 to 6.248 | 5.033 to 6.261 | 1.046 to 1.058 | yes | yes |
| full_tt_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 5.362 to 5.485 | 5.371 to 5.494 | 1.080 to 1.080 | yes | yes |
| full_tt_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -78.805 to 169.060 | -77.964 to 169.901 | 0.985 to 0.985 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 3.925 to 4.069 | 3.930 to 4.075 | 1.200 to 1.200 | yes | yes |
| full_tt_27_120 | return from trip − 50 mV | n/a | 4.105 to 4.250 | 4.115 to 4.259 | 1.200 to 1.200 | yes | yes |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_tt_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 4.657 to 5.885 | 4.703 to 5.931 | 1.042 to 1.054 | yes | yes |
| full_tt_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.867 to 4.990 | 4.877 to 4.999 | 1.200 to 1.200 | yes | yes |
| full_tt_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -85.472 to 162.393 | -84.630 to 163.234 | 0.985 to 0.985 | yes | n/a |
| full_tt_27_132 | return from 0.60 V | n/a | 3.455 to 3.600 | 3.460 to 3.605 | 1.320 to 1.320 | yes | yes |
| full_tt_27_132 | return from trip − 50 mV | n/a | 3.579 to 3.724 | 3.588 to 3.732 | 1.320 to 1.320 | yes | yes |
| full_tt_27_132 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_tt_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 4.657 to 5.885 | 4.703 to 5.931 | 1.042 to 1.054 | yes | yes |
| full_tt_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 4.642 to 4.765 | 4.646 to 4.769 | 1.320 to 1.320 | yes | yes |
| full_tt_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -223.740 to 24.124 | -223.689 to 24.175 | 0.980 to 0.980 | yes | n/a |
| full_tt_125_108 | return from 0.60 V | n/a | 4.480 to 4.625 | 4.489 to 4.634 | 1.080 to 1.080 | yes | yes |
| full_tt_125_108 | return from trip − 50 mV | n/a | 4.669 to 4.813 | 4.681 to 4.826 | 1.080 to 1.080 | yes | yes |
| full_tt_125_108 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_tt_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 5.659 to 6.887 | 5.673 to 6.901 | 1.051 to 1.063 | yes | yes |
| full_tt_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 5.592 to 5.715 | 5.602 to 5.725 | 1.080 to 1.080 | yes | yes |
| full_tt_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -223.740 to 24.124 | -223.689 to 24.175 | 0.980 to 0.980 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 3.692 to 3.836 | 3.699 to 3.844 | 1.200 to 1.200 | yes | yes |
| full_tt_125_120 | return from trip − 50 mV | n/a | 3.781 to 3.926 | 3.793 to 3.938 | 1.200 to 1.200 | yes | yes |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_tt_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 5.528 to 6.756 | 5.575 to 6.803 | 1.050 to 1.062 | yes | yes |
| full_tt_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.941 to 5.063 | 4.951 to 5.074 | 1.200 to 1.200 | yes | yes |
| full_tt_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -237.611 to 10.253 | -236.769 to 11.095 | 0.980 to 0.980 | yes | n/a |
| full_tt_125_132 | return from 0.60 V | n/a | 3.103 to 3.248 | 3.110 to 3.255 | 1.320 to 1.320 | yes | yes |
| full_tt_125_132 | return from trip − 50 mV | n/a | 3.120 to 3.264 | 3.131 to 3.276 | 1.320 to 1.320 | yes | yes |
| full_tt_125_132 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_tt_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 5.659 to 6.887 | 5.673 to 6.901 | 1.051 to 1.063 | yes | yes |
| full_tt_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 4.539 to 4.662 | 4.550 to 4.673 | 1.320 to 1.320 | yes | yes |
| full_ss_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -39.441 to 208.424 | -39.434 to 208.430 | 0.988 to 0.988 | yes | n/a |
| full_ss_m40_108 | return from 0.60 V | n/a | 6.143 to 6.288 | 6.149 to 6.293 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_108 | return from trip − 50 mV | n/a | 6.528 to 6.673 | 6.537 to 6.682 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_108 | 12 V/s recovery from 0.4 V | 0.9878647 to 0.9878754 | 10.948 to 11.858 | 10.955 to 11.865 | 0.988 to 0.988 | yes | yes |
| full_ss_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 7.236 to 8.464 | 7.245 to 8.473 | 1.075 to 1.080 | yes | yes |
| full_ss_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 7.017 to 7.140 | 7.023 to 7.145 | 1.080 to 1.080 | yes | yes |
| full_ss_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -39.712 to 208.153 | -39.690 to 208.175 | 0.988 to 0.988 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 5.252 to 5.396 | 5.256 to 5.401 | 1.200 to 1.200 | yes | yes |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 5.566 to 5.711 | 5.574 to 5.719 | 1.200 to 1.200 | yes | yes |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9878647 to 0.9878754 | 10.948 to 11.857 | 10.954 to 11.864 | 0.988 to 0.988 | yes | yes |
| full_ss_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 7.185 to 8.413 | 7.202 to 8.430 | 1.075 to 1.087 | yes | yes |
| full_ss_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 6.237 to 6.360 | 6.242 to 6.364 | 1.200 to 1.200 | yes | yes |
| full_ss_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -36.465 to 211.399 | -36.443 to 211.421 | 0.988 to 0.988 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 4.610 to 4.755 | 4.614 to 4.759 | 1.320 to 1.320 | yes | yes |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 4.864 to 5.009 | 4.871 to 5.015 | 1.320 to 1.320 | yes | yes |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | 0.9878647 to 0.9878754 | 10.947 to 11.857 | 10.954 to 11.863 | 0.988 to 0.988 | yes | yes |
| full_ss_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 7.184 to 8.412 | 7.202 to 8.430 | 1.075 to 1.087 | yes | yes |
| full_ss_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.731 to 5.854 | 5.739 to 5.862 | 1.320 to 1.320 | yes | yes |
| full_ss_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -151.716 to 96.149 | -151.669 to 96.196 | 0.986 to 0.987 | yes | n/a |
| full_ss_27_108 | return from 0.60 V | n/a | 5.293 to 5.438 | 5.300 to 5.445 | 1.080 to 1.080 | yes | yes |
| full_ss_27_108 | return from trip − 50 mV | n/a | 5.605 to 5.750 | 5.615 to 5.760 | 1.080 to 1.080 | yes | yes |
| full_ss_27_108 | 12 V/s recovery from 0.4 V | 0.9864868 to 0.9864975 | 10.380 to 11.290 | 10.387 to 11.297 | 0.987 to 0.987 | yes | yes |
| full_ss_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | 5.463 to 6.691 | 5.499 to 6.727 | 1.054 to 1.066 | yes | yes |
| full_ss_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.142 to 6.265 | 6.148 to 6.271 | 1.080 to 1.080 | yes | yes |
| full_ss_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -151.096 to 96.768 | -151.081 to 96.784 | 0.986 to 0.987 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 4.617 to 4.762 | 4.623 to 4.768 | 1.200 to 1.200 | yes | yes |
| full_ss_27_120 | return from trip − 50 mV | n/a | 4.861 to 5.006 | 4.870 to 5.015 | 1.200 to 1.200 | yes | yes |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9864868 to 0.9864975 | 10.380 to 11.290 | 10.387 to 11.297 | 0.987 to 0.987 | yes | yes |
| full_ss_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | 5.867 to 7.095 | 5.874 to 7.101 | 1.059 to 1.071 | yes | yes |
| full_ss_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 5.580 to 5.702 | 5.585 to 5.708 | 1.200 to 1.200 | yes | yes |
| full_ss_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -163.338 to 84.527 | -162.495 to 85.370 | 0.986 to 0.987 | yes | n/a |
| full_ss_27_132 | return from 0.60 V | n/a | 4.108 to 4.253 | 4.114 to 4.258 | 1.320 to 1.320 | yes | yes |
| full_ss_27_132 | return from trip − 50 mV | n/a | 4.293 to 4.438 | 4.301 to 4.446 | 1.320 to 1.320 | yes | yes |
| full_ss_27_132 | 12 V/s recovery from 0.4 V | 0.9864868 to 0.9864975 | 10.380 to 11.289 | 10.387 to 11.297 | 0.987 to 0.987 | yes | yes |
| full_ss_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | 5.867 to 7.095 | 5.873 to 7.101 | 1.059 to 1.071 | yes | yes |
| full_ss_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.251 to 5.374 | 5.256 to 5.379 | 1.320 to 1.320 | yes | yes |
| full_ss_125_108 | 12 V/s startup | 0.98281 to 0.98555 | -222.202 to 25.662 | -222.158 to 25.707 | 0.983 to 0.983 | yes | n/a |
| full_ss_125_108 | return from 0.60 V | n/a | 4.481 to 4.625 | 4.489 to 4.634 | 1.080 to 1.080 | yes | yes |
| full_ss_125_108 | return from trip − 50 mV | n/a | 4.686 to 4.830 | 4.698 to 4.843 | 1.080 to 1.080 | yes | yes |
| full_ss_125_108 | 12 V/s recovery from 0.4 V | 0.9828979 to 0.9829086 | 9.763 to 10.673 | 9.771 to 10.681 | 0.983 to 0.983 | yes | yes |
| full_ss_125_108 | 100 µs paused startup | 0.98281 to 0.98555 | 4.980 to 6.207 | 5.028 to 6.256 | 1.046 to 1.058 | yes | yes |
| full_ss_125_108 | 10 µs paused startup | 0.98281 to 0.98555 | 5.321 to 5.443 | 5.331 to 5.454 | 1.080 to 1.080 | yes | yes |
| full_ss_125_120 | 12 V/s startup | 0.98281 to 0.98555 | -221.996 to 25.869 | -221.982 to 25.883 | 0.983 to 0.983 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 3.906 to 4.051 | 3.914 to 4.059 | 1.200 to 1.200 | yes | yes |
| full_ss_125_120 | return from trip − 50 mV | n/a | 4.031 to 4.176 | 4.043 to 4.188 | 1.200 to 1.200 | yes | yes |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9828979 to 0.9829086 | 9.763 to 10.673 | 9.771 to 10.681 | 0.983 to 0.983 | yes | yes |
| full_ss_125_120 | 100 µs paused startup | 0.98281 to 0.98555 | 5.148 to 6.376 | 5.164 to 6.392 | 1.048 to 1.060 | yes | yes |
| full_ss_125_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.936 to 5.059 | 4.943 to 5.065 | 1.200 to 1.200 | yes | yes |
| full_ss_125_132 | 12 V/s startup | 0.98281 to 0.98555 | -228.984 to 18.881 | -228.942 to 18.923 | 0.983 to 0.983 | yes | n/a |
| full_ss_125_132 | return from 0.60 V | n/a | 3.452 to 3.596 | 3.458 to 3.603 | 1.320 to 1.320 | yes | yes |
| full_ss_125_132 | return from trip − 50 mV | n/a | 3.516 to 3.661 | 3.527 to 3.672 | 1.320 to 1.320 | yes | yes |
| full_ss_125_132 | 12 V/s recovery from 0.4 V | 0.9828979 to 0.9829086 | 9.763 to 10.673 | 9.771 to 10.681 | 0.983 to 0.983 | yes | yes |
| full_ss_125_132 | 100 µs paused startup | 0.98281 to 0.98555 | 5.249 to 6.477 | 5.265 to 6.493 | 1.049 to 1.061 | yes | yes |
| full_ss_125_132 | 10 µs paused startup | 0.98281 to 0.98555 | 4.617 to 4.740 | 4.628 to 4.750 | 1.320 to 1.320 | yes | yes |
| full_ff_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -66.415 to 181.450 | -66.312 to 181.553 | 0.985 to 0.985 | yes | n/a |
| full_ff_m40_108 | return from 0.60 V | n/a | 4.414 to 4.559 | 4.419 to 4.564 | 1.080 to 1.080 | yes | yes |
| full_ff_m40_108 | return from trip − 50 mV | n/a | 4.678 to 4.823 | 4.687 to 4.832 | 1.080 to 1.080 | yes | yes |
| full_ff_m40_108 | 12 V/s recovery from 0.4 V | 0.9848526 to 0.9848633 | 9.348 to 10.258 | 9.353 to 10.263 | 0.985 to 0.985 | yes | yes |
| full_ff_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 4.763 to 5.991 | 4.808 to 6.036 | 1.043 to 1.055 | yes | yes |
| full_ff_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 5.298 to 5.421 | 5.305 to 5.428 | 1.080 to 1.080 | yes | yes |
| full_ff_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -66.415 to 181.450 | -66.312 to 181.553 | 0.985 to 0.985 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 3.781 to 3.926 | 3.785 to 3.930 | 1.200 to 1.200 | yes | yes |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 3.970 to 4.115 | 3.978 to 4.123 | 1.200 to 1.200 | yes | yes |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9848633 to 0.9848740 | 8.458 to 9.368 | 8.462 to 9.372 | 0.985 to 0.985 | yes | yes |
| full_ff_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 4.763 to 5.991 | 4.808 to 6.036 | 1.043 to 1.055 | yes | yes |
| full_ff_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.825 to 4.947 | 4.828 to 4.951 | 1.200 to 1.200 | yes | yes |
| full_ff_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -57.901 to 189.963 | -57.891 to 189.973 | 0.985 to 0.985 | yes | n/a |
| full_ff_m40_132 | return from 0.60 V | n/a | 3.277 to 3.422 | 3.281 to 3.426 | 1.320 to 1.320 | yes | yes |
| full_ff_m40_132 | return from trip − 50 mV | n/a | 3.411 to 3.556 | 3.419 to 3.563 | 1.320 to 1.320 | yes | yes |
| full_ff_m40_132 | 12 V/s recovery from 0.4 V | 0.9848526 to 0.9848633 | 9.348 to 10.258 | 9.353 to 10.262 | 0.985 to 0.985 | yes | yes |
| full_ff_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 4.763 to 5.991 | 4.808 to 6.036 | 1.043 to 1.055 | yes | yes |
| full_ff_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 4.492 to 4.615 | 4.495 to 4.618 | 1.320 to 1.320 | yes | yes |
| full_ff_27_108 | 12 V/s startup | 0.98008 to 0.98281 | -4.818 to 243.047 | -4.797 to 243.068 | 0.983 to 0.983 | yes | n/a |
| full_ff_27_108 | return from 0.60 V | n/a | 3.800 to 3.945 | 3.806 to 3.951 | 1.080 to 1.080 | yes | yes |
| full_ff_27_108 | return from trip − 50 mV | n/a | 3.993 to 4.138 | 4.004 to 4.148 | 1.080 to 1.080 | yes | yes |
| full_ff_27_108 | 12 V/s recovery from 0.4 V | 0.9827805 to 0.9827911 | 8.170 to 9.080 | 8.175 to 9.085 | 0.983 to 0.983 | yes | yes |
| full_ff_27_108 | 100 µs paused startup | 0.98008 to 0.98281 | 4.508 to 5.735 | 4.554 to 5.782 | 1.037 to 1.049 | yes | yes |
| full_ff_27_108 | 10 µs paused startup | 0.98008 to 0.98281 | 4.741 to 4.863 | 4.750 to 4.873 | 1.080 to 1.080 | yes | yes |
| full_ff_27_120 | 12 V/s startup | 0.98008 to 0.98281 | -4.900 to 242.965 | -4.884 to 242.980 | 0.983 to 0.983 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 3.233 to 3.378 | 3.238 to 3.383 | 1.200 to 1.200 | yes | yes |
| full_ff_27_120 | return from trip − 50 mV | n/a | 3.354 to 3.499 | 3.363 to 3.508 | 1.200 to 1.200 | yes | yes |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9827805 to 0.9827911 | 8.170 to 9.080 | 8.175 to 9.085 | 0.983 to 0.983 | yes | yes |
| full_ff_27_120 | 100 µs paused startup | 0.98008 to 0.98281 | 4.481 to 5.709 | 4.528 to 5.755 | 1.037 to 1.049 | yes | yes |
| full_ff_27_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.271 to 4.394 | 4.279 to 4.402 | 1.200 to 1.200 | yes | yes |
| full_ff_27_132 | 12 V/s startup | 0.98008 to 0.98281 | -11.565 to 236.300 | -11.528 to 236.336 | 0.983 to 0.983 | yes | n/a |
| full_ff_27_132 | return from 0.60 V | n/a | 2.780 to 2.925 | 2.785 to 2.930 | 1.320 to 1.320 | yes | yes |
| full_ff_27_132 | return from trip − 50 mV | n/a | 2.850 to 2.995 | 2.859 to 3.004 | 1.320 to 1.320 | yes | yes |
| full_ff_27_132 | 12 V/s recovery from 0.4 V | 0.9827805 to 0.9827911 | 8.170 to 9.079 | 8.175 to 9.085 | 0.983 to 0.983 | yes | yes |
| full_ff_27_132 | 100 µs paused startup | 0.98008 to 0.98281 | 4.675 to 5.903 | 4.688 to 5.916 | 1.039 to 1.051 | yes | yes |
| full_ff_27_132 | 10 µs paused startup | 0.98008 to 0.98281 | 3.979 to 4.101 | 3.987 to 4.110 | 1.320 to 1.320 | yes | yes |
| full_ff_125_108 | 12 V/s startup | 0.97734 to 0.98008 | -50.730 to 197.134 | -50.723 to 197.141 | 0.979 to 0.980 | yes | n/a |
| full_ff_125_108 | return from 0.60 V | n/a | 7.482 to 7.627 | 7.490 to 7.635 | 1.080 to 1.080 | yes | yes |
| full_ff_125_108 | return from trip − 50 mV | n/a | 7.891 to 8.036 | 7.904 to 8.049 | 1.080 to 1.080 | yes | yes |
| full_ff_125_108 | 12 V/s recovery from 0.4 V | 0.9796188 to 0.9796295 | 17.838 to 18.747 | 17.844 to 18.754 | 0.980 to 0.980 | yes | yes |
| full_ff_125_108 | 100 µs paused startup | 0.97734 to 0.98008 | 10.005 to 11.233 | 10.016 to 11.244 | 1.080 to 1.080 | yes | yes |
| full_ff_125_108 | 10 µs paused startup | 0.97734 to 0.98008 | 9.205 to 9.328 | 9.213 to 9.336 | 1.080 to 1.080 | yes | yes |
| full_ff_125_120 | 12 V/s startup | 0.97734 to 0.98008 | -53.079 to 194.786 | -52.238 to 195.627 | 0.979 to 0.980 | yes | n/a |
| full_ff_125_120 | return from 0.60 V | n/a | 4.892 to 5.037 | 4.900 to 5.044 | 1.200 to 1.200 | yes | yes |
| full_ff_125_120 | return from trip − 50 mV | n/a | 5.111 to 5.256 | 5.124 to 5.269 | 1.200 to 1.200 | yes | yes |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9796188 to 0.9796295 | 17.838 to 18.747 | 17.844 to 18.754 | 0.980 to 0.980 | yes | yes |
| full_ff_125_120 | 100 µs paused startup | 0.97734 to 0.98008 | 9.632 to 10.860 | 9.680 to 10.908 | 1.096 to 1.108 | yes | yes |
| full_ff_125_120 | 10 µs paused startup | 0.97734 to 0.98008 | 6.970 to 7.093 | 6.976 to 7.098 | 1.200 to 1.200 | yes | yes |
| full_ff_125_132 | 12 V/s startup | 0.97734 to 0.98008 | -49.746 to 198.119 | -48.904 to 198.960 | 0.979 to 0.980 | yes | n/a |
| full_ff_125_132 | return from 0.60 V | n/a | 3.515 to 3.659 | 3.522 to 3.666 | 1.320 to 1.320 | yes | yes |
| full_ff_125_132 | return from trip − 50 mV | n/a | 3.613 to 3.758 | 3.625 to 3.770 | 1.320 to 1.320 | yes | yes |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | 0.9796188 to 0.9796295 | 17.838 to 18.748 | 17.845 to 18.754 | 0.980 to 0.980 | yes | yes |
| full_ff_125_132 | 100 µs paused startup | 0.97734 to 0.98008 | 9.632 to 10.860 | 9.680 to 10.908 | 1.096 to 1.108 | yes | yes |
| full_ff_125_132 | 10 µs paused startup | 0.97734 to 0.98008 | 5.705 to 5.827 | 5.714 to 5.837 | 1.320 to 1.320 | yes | yes |
| full_sf_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -159.311 to 88.554 | -159.264 to 88.600 | 0.986 to 0.987 | yes | n/a |
| full_sf_m40_108 | return from 0.60 V | n/a | 5.472 to 5.617 | 5.477 to 5.622 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_108 | return from trip − 50 mV | n/a | 5.783 to 5.928 | 5.792 to 5.937 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_108 | 12 V/s recovery from 0.4 V | 0.9864548 to 0.9864655 | 10.237 to 11.147 | 10.242 to 11.152 | 0.987 to 0.987 | yes | yes |
| full_sf_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 6.127 to 7.355 | 6.173 to 7.400 | 1.062 to 1.074 | yes | yes |
| full_sf_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.295 to 6.417 | 6.304 to 6.426 | 1.080 to 1.080 | yes | yes |
| full_sf_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -159.311 to 88.554 | -159.264 to 88.600 | 0.986 to 0.987 | yes | n/a |
| full_sf_m40_120 | return from 0.60 V | n/a | 4.731 to 4.876 | 4.736 to 4.881 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_120 | return from trip − 50 mV | n/a | 4.974 to 5.119 | 4.983 to 5.128 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9864548 to 0.9864655 | 10.237 to 11.147 | 10.242 to 11.152 | 0.987 to 0.987 | yes | yes |
| full_sf_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 6.259 to 7.487 | 6.270 to 7.498 | 1.064 to 1.076 | yes | yes |
| full_sf_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 5.674 to 5.797 | 5.678 to 5.801 | 1.200 to 1.200 | yes | yes |
| full_sf_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -153.775 to 94.090 | -153.696 to 94.168 | 0.986 to 0.987 | yes | n/a |
| full_sf_m40_132 | return from 0.60 V | n/a | 4.162 to 4.307 | 4.166 to 4.311 | 1.320 to 1.320 | yes | yes |
| full_sf_m40_132 | return from trip − 50 mV | n/a | 4.346 to 4.490 | 4.353 to 4.498 | 1.320 to 1.320 | yes | yes |
| full_sf_m40_132 | 12 V/s recovery from 0.4 V | 0.9864548 to 0.9864655 | 10.237 to 11.147 | 10.242 to 11.152 | 0.987 to 0.987 | yes | yes |
| full_sf_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 6.376 to 7.604 | 6.390 to 7.618 | 1.065 to 1.077 | yes | yes |
| full_sf_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.291 to 5.414 | 5.295 to 5.418 | 1.320 to 1.320 | yes | yes |
| full_sf_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -50.208 to 197.656 | -50.121 to 197.744 | 0.985 to 0.985 | yes | n/a |
| full_sf_27_108 | return from 0.60 V | n/a | 4.746 to 4.891 | 4.752 to 4.897 | 1.080 to 1.080 | yes | yes |
| full_sf_27_108 | return from trip − 50 mV | n/a | 4.993 to 5.138 | 5.003 to 5.148 | 1.080 to 1.080 | yes | yes |
| full_sf_27_108 | 12 V/s recovery from 0.4 V | 0.9850235 to 0.9850342 | 9.678 to 10.588 | 9.684 to 10.594 | 0.985 to 0.985 | yes | yes |
| full_sf_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 5.544 to 6.772 | 5.590 to 6.818 | 1.053 to 1.065 | yes | yes |
| full_sf_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 5.558 to 5.681 | 5.567 to 5.690 | 1.080 to 1.080 | yes | yes |
| full_sf_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -48.988 to 198.876 | -48.914 to 198.951 | 0.985 to 0.985 | yes | n/a |
| full_sf_27_120 | return from 0.60 V | n/a | 4.126 to 4.271 | 4.131 to 4.276 | 1.200 to 1.200 | yes | yes |
| full_sf_27_120 | return from trip − 50 mV | n/a | 4.303 to 4.448 | 4.313 to 4.458 | 1.200 to 1.200 | yes | yes |
| full_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9850235 to 0.9850342 | 9.678 to 10.588 | 9.684 to 10.594 | 0.985 to 0.985 | yes | yes |
| full_sf_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 5.544 to 6.772 | 5.590 to 6.818 | 1.053 to 1.065 | yes | yes |
| full_sf_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 5.049 to 5.172 | 5.057 to 5.180 | 1.200 to 1.200 | yes | yes |
| full_sf_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -47.972 to 199.892 | -47.890 to 199.975 | 0.985 to 0.985 | yes | n/a |
| full_sf_27_132 | return from 0.60 V | n/a | 3.626 to 3.771 | 3.631 to 3.776 | 1.320 to 1.320 | yes | yes |
| full_sf_27_132 | return from trip − 50 mV | n/a | 3.748 to 3.893 | 3.757 to 3.901 | 1.320 to 1.320 | yes | yes |
| full_sf_27_132 | 12 V/s recovery from 0.4 V | 0.9850235 to 0.9850342 | 9.678 to 10.588 | 9.684 to 10.594 | 0.985 to 0.985 | yes | yes |
| full_sf_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 5.544 to 6.772 | 5.590 to 6.818 | 1.053 to 1.065 | yes | yes |
| full_sf_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 4.789 to 4.912 | 4.794 to 4.916 | 1.320 to 1.320 | yes | yes |
| full_sf_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -64.664 to 183.201 | -64.648 to 183.217 | 0.982 to 0.982 | yes | n/a |
| full_sf_125_108 | return from 0.60 V | n/a | 3.967 to 4.111 | 3.975 to 4.119 | 1.080 to 1.080 | yes | yes |
| full_sf_125_108 | return from trip − 50 mV | n/a | 4.145 to 4.290 | 4.157 to 4.302 | 1.080 to 1.080 | yes | yes |
| full_sf_125_108 | 12 V/s recovery from 0.4 V | 0.9820648 to 0.9820755 | 9.382 to 10.292 | 9.389 to 10.299 | 0.982 to 0.982 | yes | yes |
| full_sf_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 4.853 to 6.081 | 4.901 to 6.129 | 1.042 to 1.054 | yes | yes |
| full_sf_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 4.962 to 5.084 | 4.968 to 5.090 | 1.080 to 1.080 | yes | yes |
| full_sf_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -64.862 to 183.003 | -64.822 to 183.043 | 0.982 to 0.982 | yes | n/a |
| full_sf_125_120 | return from 0.60 V | n/a | 3.326 to 3.471 | 3.334 to 3.478 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | return from trip − 50 mV | n/a | 3.427 to 3.572 | 3.439 to 3.584 | 1.200 to 1.200 | yes | yes |
| full_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9820541 to 0.9820648 | 10.272 to 11.182 | 10.279 to 11.189 | 0.982 to 0.982 | yes | yes |
| full_sf_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 4.853 to 6.081 | 4.901 to 6.129 | 1.042 to 1.054 | yes | yes |
| full_sf_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.390 to 4.513 | 4.400 to 4.523 | 1.200 to 1.200 | yes | yes |
| full_sf_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -71.639 to 176.226 | -71.602 to 176.262 | 0.982 to 0.982 | yes | n/a |
| full_sf_125_132 | return from 0.60 V | n/a | 2.830 to 2.974 | 2.836 to 2.981 | 1.320 to 1.320 | yes | yes |
| full_sf_125_132 | return from trip − 50 mV | n/a | 2.869 to 3.014 | 2.881 to 3.026 | 1.320 to 1.320 | yes | yes |
| full_sf_125_132 | 12 V/s recovery from 0.4 V | 0.9820541 to 0.9820648 | 10.272 to 11.182 | 10.279 to 11.189 | 0.982 to 0.982 | yes | yes |
| full_sf_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 4.853 to 6.081 | 4.901 to 6.128 | 1.042 to 1.054 | yes | yes |
| full_sf_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 4.173 to 4.296 | 4.178 to 4.301 | 1.320 to 1.320 | yes | yes |
| full_fs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -195.917 to 51.948 | -195.869 to 51.996 | 0.986 to 0.986 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 5.016 to 5.161 | 5.022 to 5.167 | 1.080 to 1.080 | yes | yes |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 5.352 to 5.496 | 5.360 to 5.505 | 1.080 to 1.080 | yes | yes |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | 0.9860168 to 0.9860275 | 9.695 to 10.605 | 9.700 to 10.610 | 0.986 to 0.986 | yes | yes |
| full_fs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 5.140 to 6.368 | 5.181 to 6.409 | 1.050 to 1.062 | yes | yes |
| full_fs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 5.882 to 6.005 | 5.887 to 6.010 | 1.080 to 1.080 | yes | yes |
| full_fs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -189.304 to 58.560 | -189.295 to 58.569 | 0.986 to 0.986 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 4.312 to 4.456 | 4.316 to 4.461 | 1.200 to 1.200 | yes | yes |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 4.572 to 4.716 | 4.579 to 4.724 | 1.200 to 1.200 | yes | yes |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9860168 to 0.9860275 | 9.694 to 10.604 | 9.700 to 10.610 | 0.986 to 0.986 | yes | yes |
| full_fs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 5.140 to 6.368 | 5.181 to 6.409 | 1.050 to 1.062 | yes | yes |
| full_fs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 5.244 to 5.367 | 5.253 to 5.376 | 1.200 to 1.200 | yes | yes |
| full_fs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -196.140 to 51.725 | -196.110 to 51.754 | 0.986 to 0.986 | yes | n/a |
| full_fs_m40_132 | return from 0.60 V | n/a | 3.778 to 3.923 | 3.782 to 3.927 | 1.320 to 1.320 | yes | yes |
| full_fs_m40_132 | return from trip − 50 mV | n/a | 3.981 to 4.125 | 3.987 to 4.132 | 1.320 to 1.320 | yes | yes |
| full_fs_m40_132 | 12 V/s recovery from 0.4 V | 0.9860168 to 0.9860275 | 9.694 to 10.604 | 9.700 to 10.610 | 0.986 to 0.986 | yes | yes |
| full_fs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 5.140 to 6.368 | 5.181 to 6.409 | 1.050 to 1.062 | yes | yes |
| full_fs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 4.927 to 5.050 | 4.931 to 5.054 | 1.320 to 1.320 | yes | yes |
| full_fs_27_108 | 12 V/s startup | 0.98008 to 0.98281 | -64.469 to 183.396 | -64.435 to 183.430 | 0.982 to 0.982 | yes | n/a |
| full_fs_27_108 | return from 0.60 V | n/a | 4.337 to 4.482 | 4.344 to 4.489 | 1.080 to 1.080 | yes | yes |
| full_fs_27_108 | return from trip − 50 mV | n/a | 4.569 to 4.714 | 4.579 to 4.724 | 1.080 to 1.080 | yes | yes |
| full_fs_27_108 | 12 V/s recovery from 0.4 V | 0.9821075 to 0.9821182 | 8.145 to 9.055 | 8.152 to 9.061 | 0.982 to 0.982 | yes | yes |
| full_fs_27_108 | 100 µs paused startup | 0.98008 to 0.98281 | 4.709 to 5.937 | 4.723 to 5.951 | 1.039 to 1.051 | yes | yes |
| full_fs_27_108 | 10 µs paused startup | 0.98008 to 0.98281 | 5.231 to 5.354 | 5.240 to 5.363 | 1.080 to 1.080 | yes | yes |
| full_fs_27_120 | 12 V/s startup | 0.98008 to 0.98281 | -64.469 to 183.396 | -64.435 to 183.430 | 0.982 to 0.982 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 3.771 to 3.915 | 3.776 to 3.921 | 1.200 to 1.200 | yes | yes |
| full_fs_27_120 | return from trip − 50 mV | n/a | 3.926 to 4.071 | 3.935 to 4.080 | 1.200 to 1.200 | yes | yes |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9821075 to 0.9821182 | 8.145 to 9.055 | 8.152 to 9.061 | 0.982 to 0.982 | yes | yes |
| full_fs_27_120 | 100 µs paused startup | 0.98008 to 0.98281 | 4.608 to 5.836 | 4.622 to 5.850 | 1.038 to 1.050 | yes | yes |
| full_fs_27_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.823 to 4.946 | 4.828 to 4.951 | 1.200 to 1.200 | yes | yes |
| full_fs_27_132 | 12 V/s startup | 0.98008 to 0.98281 | -60.956 to 186.909 | -60.937 to 186.927 | 0.982 to 0.982 | yes | n/a |
| full_fs_27_132 | return from 0.60 V | n/a | 3.324 to 3.469 | 3.329 to 3.474 | 1.320 to 1.320 | yes | yes |
| full_fs_27_132 | return from trip − 50 mV | n/a | 3.425 to 3.570 | 3.433 to 3.577 | 1.320 to 1.320 | yes | yes |
| full_fs_27_132 | 12 V/s recovery from 0.4 V | 0.9820969 to 0.9821075 | 9.035 to 9.945 | 9.042 to 9.952 | 0.982 to 0.982 | yes | yes |
| full_fs_27_132 | 100 µs paused startup | 0.98008 to 0.98281 | 4.709 to 5.937 | 4.723 to 5.951 | 1.039 to 1.051 | yes | yes |
| full_fs_27_132 | 10 µs paused startup | 0.98008 to 0.98281 | 4.479 to 4.602 | 4.488 to 4.610 | 1.320 to 1.320 | yes | yes |
| full_fs_125_108 | 12 V/s startup | 0.97188 to 0.97461 | -37.788 to 210.076 | -37.693 to 210.171 | 0.974 to 0.974 | yes | n/a |
| full_fs_125_108 | return from 0.60 V | n/a | 6.156 to 6.301 | 6.165 to 6.310 | 1.080 to 1.080 | yes | yes |
| full_fs_125_108 | return from trip − 50 mV | n/a | 6.382 to 6.526 | 6.394 to 6.539 | 1.080 to 1.080 | yes | yes |
| full_fs_125_108 | 12 V/s recovery from 0.4 V | 0.9741394 to 0.9741501 | 13.104 to 14.014 | 13.113 to 14.022 | 0.974 to 0.974 | yes | yes |
| full_fs_125_108 | 100 µs paused startup | 0.97188 to 0.97461 | 7.961 to 9.189 | 7.999 to 9.227 | 1.071 to 1.080 | yes | yes |
| full_fs_125_108 | 10 µs paused startup | 0.97188 to 0.97461 | 7.596 to 7.719 | 7.603 to 7.726 | 1.080 to 1.080 | yes | yes |
| full_fs_125_120 | 12 V/s startup | 0.97188 to 0.97461 | -47.347 to 200.518 | -46.508 to 201.356 | 0.974 to 0.974 | yes | n/a |
| full_fs_125_120 | return from 0.60 V | n/a | 4.801 to 4.945 | 4.808 to 4.953 | 1.200 to 1.200 | yes | yes |
| full_fs_125_120 | return from trip − 50 mV | n/a | 4.885 to 5.030 | 4.897 to 5.042 | 1.200 to 1.200 | yes | yes |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9741394 to 0.9741501 | 13.104 to 14.014 | 13.113 to 14.023 | 0.974 to 0.974 | yes | yes |
| full_fs_125_120 | 100 µs paused startup | 0.97188 to 0.97461 | 7.625 to 8.853 | 7.673 to 8.901 | 1.067 to 1.079 | yes | yes |
| full_fs_125_120 | 10 µs paused startup | 0.97188 to 0.97461 | 6.381 to 6.503 | 6.387 to 6.510 | 1.200 to 1.200 | yes | yes |
| full_fs_125_132 | 12 V/s startup | 0.97188 to 0.97461 | -51.514 to 196.350 | -51.135 to 196.730 | 0.974 to 0.974 | yes | n/a |
| full_fs_125_132 | return from 0.60 V | n/a | 3.890 to 4.034 | 3.896 to 4.041 | 1.320 to 1.320 | yes | yes |
| full_fs_125_132 | return from trip − 50 mV | n/a | 3.884 to 4.029 | 3.896 to 4.040 | 1.320 to 1.320 | yes | yes |
| full_fs_125_132 | 12 V/s recovery from 0.4 V | 0.9741394 to 0.9741501 | 13.104 to 14.014 | 13.112 to 14.022 | 0.974 to 0.974 | yes | yes |
| full_fs_125_132 | 100 µs paused startup | 0.97188 to 0.97461 | 7.894 to 9.122 | 7.910 to 9.138 | 1.070 to 1.082 | yes | yes |
| full_fs_125_132 | 10 µs paused startup | 0.97188 to 0.97461 | 5.608 to 5.731 | 5.618 to 5.741 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -151.477 to 96.387 | -151.427 to 96.438 | 0.986 to 0.987 | yes | n/a |
| full_res_bcs_m40_108 | return from 0.60 V | n/a | 4.524 to 4.669 | 4.529 to 4.674 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_m40_108 | return from trip − 50 mV | n/a | 4.938 to 5.083 | 4.947 to 5.092 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9864975 to 0.9865082 | 8.481 to 9.391 | 8.486 to 9.396 | 0.987 to 0.987 | yes | yes |
| full_res_bcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 4.369 to 5.597 | 4.410 to 5.638 | 1.041 to 1.053 | yes | yes |
| full_res_bcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 5.280 to 5.402 | 5.284 to 5.407 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -150.654 to 97.211 | -150.611 to 97.254 | 0.986 to 0.987 | yes | n/a |
| full_res_bcs_m40_120 | return from 0.60 V | n/a | 3.883 to 4.028 | 3.888 to 4.033 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_m40_120 | return from trip − 50 mV | n/a | 4.243 to 4.388 | 4.250 to 4.395 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9864975 to 0.9865082 | 8.481 to 9.391 | 8.486 to 9.396 | 0.987 to 0.987 | yes | yes |
| full_res_bcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 4.369 to 5.597 | 4.410 to 5.638 | 1.041 to 1.053 | yes | yes |
| full_res_bcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 4.694 to 4.816 | 4.702 to 4.825 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -163.334 to 84.531 | -162.493 to 85.371 | 0.986 to 0.987 | yes | n/a |
| full_res_bcs_m40_132 | return from 0.60 V | n/a | 3.399 to 3.544 | 3.403 to 3.548 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_m40_132 | return from trip − 50 mV | n/a | 3.710 to 3.855 | 3.717 to 3.861 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9864975 to 0.9865082 | 8.481 to 9.391 | 8.486 to 9.396 | 0.987 to 0.987 | yes | yes |
| full_res_bcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 4.369 to 5.597 | 4.410 to 5.638 | 1.041 to 1.053 | yes | yes |
| full_res_bcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 4.453 to 4.576 | 4.457 to 4.580 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -53.808 to 194.056 | -53.735 to 194.129 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_27_108 | return from 0.60 V | n/a | 3.944 to 4.089 | 3.951 to 4.095 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_27_108 | return from trip − 50 mV | n/a | 4.323 to 4.468 | 4.333 to 4.477 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9849380 to 0.9849487 | 8.781 to 9.691 | 8.787 to 9.697 | 0.985 to 0.985 | yes | yes |
| full_res_bcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 4.319 to 5.546 | 4.324 to 5.552 | 1.037 to 1.049 | yes | yes |
| full_res_bcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 4.618 to 4.741 | 4.628 to 4.751 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -57.493 to 190.372 | -57.374 to 190.490 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_27_120 | return from 0.60 V | n/a | 3.424 to 3.569 | 3.429 to 3.574 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_27_120 | return from trip − 50 mV | n/a | 3.749 to 3.894 | 3.758 to 3.903 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9849380 to 0.9849487 | 8.781 to 9.691 | 8.787 to 9.697 | 0.985 to 0.985 | yes | yes |
| full_res_bcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 3.741 to 4.969 | 3.787 to 5.015 | 1.031 to 1.043 | yes | yes |
| full_res_bcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.271 to 4.394 | 4.276 to 4.399 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -65.472 to 182.393 | -64.630 to 183.234 | 0.985 to 0.985 | yes | n/a |
| full_res_bcs_27_132 | return from 0.60 V | n/a | 3.012 to 3.157 | 3.017 to 3.162 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_27_132 | return from trip − 50 mV | n/a | 3.292 to 3.437 | 3.300 to 3.444 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9849380 to 0.9849487 | 8.781 to 9.691 | 8.787 to 9.697 | 0.985 to 0.985 | yes | yes |
| full_res_bcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 4.205 to 5.433 | 4.214 to 5.442 | 1.036 to 1.048 | yes | yes |
| full_res_bcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 3.966 to 4.089 | 3.975 to 4.098 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -188.474 to 59.391 | -188.142 to 59.722 | 0.981 to 0.981 | yes | n/a |
| full_res_bcs_125_108 | return from 0.60 V | n/a | 3.952 to 4.096 | 3.960 to 4.104 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_125_108 | return from trip − 50 mV | n/a | 4.387 to 4.532 | 4.398 to 4.543 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9806335 to 0.9806442 | 9.748 to 10.658 | 9.756 to 10.666 | 0.981 to 0.981 | yes | yes |
| full_res_bcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 4.557 to 5.785 | 4.599 to 5.826 | 1.038 to 1.050 | yes | yes |
| full_res_bcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 4.773 to 4.896 | 4.780 to 4.902 | 1.080 to 1.080 | yes | yes |
| full_res_bcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -188.474 to 59.391 | -188.142 to 59.722 | 0.981 to 0.981 | yes | n/a |
| full_res_bcs_125_120 | return from 0.60 V | n/a | 3.301 to 3.446 | 3.309 to 3.453 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_125_120 | return from trip − 50 mV | n/a | 3.670 to 3.815 | 3.681 to 3.826 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9806442 to 0.9806549 | 8.858 to 9.768 | 8.866 to 9.776 | 0.981 to 0.981 | yes | yes |
| full_res_bcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 4.669 to 5.896 | 4.690 to 5.918 | 1.039 to 1.051 | yes | yes |
| full_res_bcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.248 to 4.370 | 4.253 to 4.376 | 1.200 to 1.200 | yes | yes |
| full_res_bcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -189.164 to 58.700 | -188.782 to 59.083 | 0.981 to 0.981 | yes | n/a |
| full_res_bcs_125_132 | return from 0.60 V | n/a | 2.808 to 2.953 | 2.814 to 2.959 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_125_132 | return from trip − 50 mV | n/a | 3.116 to 3.261 | 3.126 to 3.271 | 1.320 to 1.320 | yes | yes |
| full_res_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9806442 to 0.9806549 | 8.858 to 9.768 | 8.866 to 9.775 | 0.981 to 0.981 | yes | yes |
| full_res_bcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 4.668 to 5.896 | 4.690 to 5.918 | 1.039 to 1.051 | yes | yes |
| full_res_bcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 3.889 to 4.012 | 3.900 to 4.023 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -186.667 to 61.198 | -185.827 to 62.038 | 0.986 to 0.986 | yes | n/a |
| full_res_wcs_m40_108 | return from 0.60 V | n/a | 5.869 to 6.014 | 5.875 to 6.019 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_m40_108 | return from trip − 50 mV | n/a | 5.835 to 5.980 | 5.845 to 5.990 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9862305 to 0.9862411 | 11.223 to 12.133 | 11.228 to 12.138 | 0.986 to 0.986 | yes | yes |
| full_res_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.821 to 0.407 | -0.780 to 0.448 | 0.979 to 0.991 | yes | no |
| full_res_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.945 to 7.068 | 6.954 to 7.077 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -177.992 to 69.872 | -177.978 to 69.886 | 0.986 to 0.986 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 5.043 to 5.188 | 5.047 to 5.192 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 4.908 to 5.053 | 4.917 to 5.062 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9862305 to 0.9862411 | 11.223 to 12.133 | 11.228 to 12.138 | 0.986 to 0.986 | yes | yes |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.821 to 0.407 | -0.780 to 0.448 | 0.979 to 0.991 | yes | no |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 6.302 to 6.425 | 6.306 to 6.429 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -174.115 to 73.749 | -174.035 to 73.830 | 0.986 to 0.986 | yes | n/a |
| full_res_wcs_m40_132 | return from 0.60 V | n/a | 4.418 to 4.562 | 4.422 to 4.567 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_m40_132 | return from trip − 50 mV | n/a | 4.209 to 4.354 | 4.217 to 4.362 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9862305 to 0.9862411 | 11.223 to 12.133 | 11.228 to 12.138 | 0.986 to 0.986 | yes | yes |
| full_res_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.821 to 0.407 | -0.780 to 0.448 | 0.979 to 0.991 | yes | no |
| full_res_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.793 to 5.916 | 5.801 to 5.924 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -91.466 to 156.399 | -91.426 to 156.439 | 0.984 to 0.985 | yes | n/a |
| full_res_wcs_27_108 | return from 0.60 V | n/a | 4.958 to 5.103 | 4.965 to 5.109 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_108 | return from trip − 50 mV | n/a | 4.747 to 4.891 | 4.758 to 4.902 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9845108 to 0.9845215 | 10.047 to 10.957 | 10.054 to 10.963 | 0.985 to 0.985 | yes | yes |
| full_res_wcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 5.579 to 6.807 | 5.626 to 6.854 | 1.053 to 1.065 | yes | yes |
| full_res_wcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 6.209 to 6.332 | 6.214 to 6.337 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -91.466 to 156.399 | -91.426 to 156.439 | 0.984 to 0.985 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 4.282 to 4.426 | 4.287 to 4.432 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 3.958 to 4.103 | 3.968 to 4.113 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9845108 to 0.9845215 | 10.047 to 10.957 | 10.054 to 10.963 | 0.985 to 0.985 | yes | yes |
| full_res_wcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 5.579 to 6.807 | 5.626 to 6.854 | 1.053 to 1.065 | yes | yes |
| full_res_wcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 5.567 to 5.690 | 5.577 to 5.699 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -88.422 to 159.442 | -88.373 to 159.491 | 0.984 to 0.985 | yes | n/a |
| full_res_wcs_27_132 | return from 0.60 V | n/a | 3.748 to 3.893 | 3.753 to 3.898 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_27_132 | return from trip − 50 mV | n/a | 3.354 to 3.498 | 3.363 to 3.508 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9845108 to 0.9845215 | 10.047 to 10.957 | 10.054 to 10.964 | 0.985 to 0.985 | yes | yes |
| full_res_wcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 5.579 to 6.807 | 5.626 to 6.854 | 1.053 to 1.065 | yes | yes |
| full_res_wcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 5.209 to 5.331 | 5.218 to 5.341 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_125_108 | 12 V/s startup | 0.97734 to 0.98008 | -35.136 to 212.729 | -35.072 to 212.793 | 0.980 to 0.980 | yes | n/a |
| full_res_wcs_125_108 | return from 0.60 V | n/a | 4.561 to 4.706 | 4.570 to 4.715 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_108 | return from trip − 50 mV | n/a | 3.796 to 3.941 | 3.809 to 3.954 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9796722 to 0.9796829 | 11.782 to 12.692 | 11.789 to 12.699 | 0.980 to 0.980 | yes | yes |
| full_res_wcs_125_108 | 100 µs paused startup | 0.97734 to 0.98008 | 6.733 to 7.961 | 6.777 to 8.004 | 1.061 to 1.073 | yes | yes |
| full_res_wcs_125_108 | 10 µs paused startup | 0.97734 to 0.98008 | 6.565 to 6.688 | 6.575 to 6.698 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_120 | 12 V/s startup | 0.97734 to 0.98008 | -35.569 to 212.295 | -35.464 to 212.401 | 0.980 to 0.980 | yes | n/a |
| full_res_wcs_125_120 | return from 0.60 V | n/a | 3.598 to 3.743 | 3.606 to 3.751 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_125_120 | return from trip − 50 mV | n/a | 2.689 to 2.834 | 2.702 to 2.847 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9796722 to 0.9796829 | 11.782 to 12.692 | 11.789 to 12.699 | 0.980 to 0.980 | yes | yes |
| full_res_wcs_125_120 | 100 µs paused startup | 0.97734 to 0.98008 | 7.084 to 8.312 | 7.091 to 8.319 | 1.065 to 1.077 | yes | yes |
| full_res_wcs_125_120 | 10 µs paused startup | 0.97734 to 0.98008 | 5.763 to 5.886 | 5.774 to 5.896 | 1.200 to 1.200 | yes | yes |
| full_res_wcs_125_132 | 12 V/s startup | 0.97734 to 0.98008 | -33.022 to 214.843 | -33.014 to 214.851 | 0.980 to 0.980 | yes | n/a |
| full_res_wcs_125_132 | return from 0.60 V | n/a | 2.912 to 3.056 | 2.919 to 3.063 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_125_132 | return from trip − 50 mV | n/a | 1.949 to 2.094 | 1.961 to 2.106 | 1.320 to 1.320 | yes | yes |
| full_res_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9796722 to 0.9796829 | 11.781 to 12.691 | 11.789 to 12.699 | 0.980 to 0.980 | yes | yes |
| full_res_wcs_125_132 | 100 µs paused startup | 0.97734 to 0.98008 | 6.694 to 7.922 | 6.733 to 7.961 | 1.061 to 1.073 | yes | yes |
| full_res_wcs_125_132 | 10 µs paused startup | 0.97734 to 0.98008 | 5.262 to 5.385 | 5.273 to 5.395 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -164.044 to 83.821 | -163.975 to 83.890 | 0.986 to 0.987 | yes | n/a |
| full_hbt_bcs_m40_108 | return from 0.60 V | n/a | 5.228 to 5.373 | 5.233 to 5.378 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_m40_108 | return from trip − 50 mV | n/a | 5.556 to 5.701 | 5.565 to 5.710 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9863480 to 0.9863586 | 10.404 to 11.313 | 10.409 to 11.319 | 0.986 to 0.986 | yes | yes |
| full_hbt_bcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_hbt_bcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.123 to 6.246 | 6.128 to 6.250 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -161.838 to 86.027 | -161.775 to 86.089 | 0.986 to 0.987 | yes | n/a |
| full_hbt_bcs_m40_120 | return from 0.60 V | n/a | 4.501 to 4.645 | 4.505 to 4.650 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | 4.755 to 4.900 | 4.763 to 4.908 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.429 | 0.986 to 0.986 | yes | yes |
| full_hbt_bcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_hbt_bcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 5.499 to 5.622 | 5.503 to 5.626 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -165.749 to 82.116 | -165.732 to 82.132 | 0.986 to 0.987 | yes | n/a |
| full_hbt_bcs_m40_132 | return from 0.60 V | n/a | 3.949 to 4.094 | 3.953 to 4.098 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_m40_132 | return from trip − 50 mV | n/a | 4.144 to 4.289 | 4.152 to 4.296 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.428 | 0.986 to 0.986 | yes | yes |
| full_hbt_bcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_hbt_bcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.095 to 5.218 | 5.099 to 5.222 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -78.805 to 169.060 | -77.964 to 169.901 | 0.985 to 0.985 | yes | n/a |
| full_hbt_bcs_27_108 | return from 0.60 V | n/a | 4.516 to 4.660 | 4.522 to 4.667 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_27_108 | return from trip − 50 mV | n/a | 4.771 to 4.916 | 4.781 to 4.926 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_hbt_bcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 5.020 to 6.248 | 5.033 to 6.261 | 1.046 to 1.058 | yes | yes |
| full_hbt_bcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 5.362 to 5.485 | 5.371 to 5.494 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -78.805 to 169.060 | -77.964 to 169.901 | 0.985 to 0.985 | yes | n/a |
| full_hbt_bcs_27_120 | return from 0.60 V | n/a | 3.925 to 4.069 | 3.930 to 4.075 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_27_120 | return from trip − 50 mV | n/a | 4.105 to 4.250 | 4.115 to 4.259 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_hbt_bcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 4.657 to 5.885 | 4.703 to 5.931 | 1.042 to 1.054 | yes | yes |
| full_hbt_bcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.867 to 4.990 | 4.877 to 4.999 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -85.472 to 162.393 | -84.630 to 163.234 | 0.985 to 0.985 | yes | n/a |
| full_hbt_bcs_27_132 | return from 0.60 V | n/a | 3.455 to 3.600 | 3.460 to 3.605 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_27_132 | return from trip − 50 mV | n/a | 3.579 to 3.724 | 3.588 to 3.732 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_hbt_bcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 4.657 to 5.885 | 4.703 to 5.931 | 1.042 to 1.054 | yes | yes |
| full_hbt_bcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 4.642 to 4.765 | 4.646 to 4.769 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -223.740 to 24.124 | -223.689 to 24.175 | 0.980 to 0.980 | yes | n/a |
| full_hbt_bcs_125_108 | return from 0.60 V | n/a | 4.480 to 4.625 | 4.489 to 4.634 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_125_108 | return from trip − 50 mV | n/a | 4.669 to 4.813 | 4.681 to 4.826 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_hbt_bcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 5.659 to 6.887 | 5.673 to 6.901 | 1.051 to 1.063 | yes | yes |
| full_hbt_bcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 5.592 to 5.715 | 5.602 to 5.725 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -223.740 to 24.124 | -223.689 to 24.175 | 0.980 to 0.980 | yes | n/a |
| full_hbt_bcs_125_120 | return from 0.60 V | n/a | 3.692 to 3.836 | 3.699 to 3.844 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_125_120 | return from trip − 50 mV | n/a | 3.781 to 3.926 | 3.793 to 3.938 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_hbt_bcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 5.528 to 6.756 | 5.575 to 6.803 | 1.050 to 1.062 | yes | yes |
| full_hbt_bcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.941 to 5.063 | 4.951 to 5.074 | 1.200 to 1.200 | yes | yes |
| full_hbt_bcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -237.611 to 10.253 | -236.769 to 11.095 | 0.980 to 0.980 | yes | n/a |
| full_hbt_bcs_125_132 | return from 0.60 V | n/a | 3.103 to 3.248 | 3.110 to 3.255 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_125_132 | return from trip − 50 mV | n/a | 3.120 to 3.264 | 3.131 to 3.276 | 1.320 to 1.320 | yes | yes |
| full_hbt_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_hbt_bcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 5.659 to 6.887 | 5.673 to 6.901 | 1.051 to 1.063 | yes | yes |
| full_hbt_bcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 4.539 to 4.662 | 4.550 to 4.673 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -164.044 to 83.821 | -163.975 to 83.890 | 0.986 to 0.987 | yes | n/a |
| full_hbt_wcs_m40_108 | return from 0.60 V | n/a | 5.228 to 5.373 | 5.233 to 5.378 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_m40_108 | return from trip − 50 mV | n/a | 5.556 to 5.701 | 5.565 to 5.710 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9863480 to 0.9863586 | 10.404 to 11.313 | 10.409 to 11.319 | 0.986 to 0.986 | yes | yes |
| full_hbt_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_hbt_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.123 to 6.246 | 6.128 to 6.250 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -161.838 to 86.027 | -161.775 to 86.089 | 0.986 to 0.987 | yes | n/a |
| full_hbt_wcs_m40_120 | return from 0.60 V | n/a | 4.501 to 4.645 | 4.505 to 4.650 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | 4.755 to 4.900 | 4.763 to 4.908 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.429 | 0.986 to 0.986 | yes | yes |
| full_hbt_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_hbt_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 5.499 to 5.622 | 5.503 to 5.626 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -165.749 to 82.116 | -165.732 to 82.132 | 0.986 to 0.987 | yes | n/a |
| full_hbt_wcs_m40_132 | return from 0.60 V | n/a | 3.949 to 4.094 | 3.953 to 4.098 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_m40_132 | return from trip − 50 mV | n/a | 4.144 to 4.289 | 4.152 to 4.296 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 9.513 to 10.423 | 9.519 to 10.428 | 0.986 to 0.986 | yes | yes |
| full_hbt_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 5.440 to 6.668 | 5.473 to 6.701 | 1.054 to 1.066 | yes | yes |
| full_hbt_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.095 to 5.218 | 5.099 to 5.222 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -78.805 to 169.060 | -77.964 to 169.901 | 0.985 to 0.985 | yes | n/a |
| full_hbt_wcs_27_108 | return from 0.60 V | n/a | 4.516 to 4.660 | 4.522 to 4.667 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_27_108 | return from trip − 50 mV | n/a | 4.771 to 4.916 | 4.781 to 4.926 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_hbt_wcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 5.020 to 6.248 | 5.033 to 6.261 | 1.046 to 1.058 | yes | yes |
| full_hbt_wcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 5.362 to 5.485 | 5.371 to 5.494 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -78.805 to 169.060 | -77.964 to 169.901 | 0.985 to 0.985 | yes | n/a |
| full_hbt_wcs_27_120 | return from 0.60 V | n/a | 3.925 to 4.069 | 3.930 to 4.075 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_27_120 | return from trip − 50 mV | n/a | 4.105 to 4.250 | 4.115 to 4.259 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_hbt_wcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 4.657 to 5.885 | 4.703 to 5.931 | 1.042 to 1.054 | yes | yes |
| full_hbt_wcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.867 to 4.990 | 4.877 to 4.999 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -85.472 to 162.393 | -84.630 to 163.234 | 0.985 to 0.985 | yes | n/a |
| full_hbt_wcs_27_132 | return from 0.60 V | n/a | 3.455 to 3.600 | 3.460 to 3.605 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_27_132 | return from trip − 50 mV | n/a | 3.579 to 3.724 | 3.588 to 3.732 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 9.333 to 10.243 | 9.339 to 10.249 | 0.985 to 0.985 | yes | yes |
| full_hbt_wcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 4.657 to 5.885 | 4.703 to 5.931 | 1.042 to 1.054 | yes | yes |
| full_hbt_wcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 4.642 to 4.765 | 4.646 to 4.769 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -223.740 to 24.124 | -223.689 to 24.175 | 0.980 to 0.980 | yes | n/a |
| full_hbt_wcs_125_108 | return from 0.60 V | n/a | 4.480 to 4.625 | 4.489 to 4.634 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_125_108 | return from trip − 50 mV | n/a | 4.669 to 4.813 | 4.681 to 4.826 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_hbt_wcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 5.659 to 6.887 | 5.673 to 6.901 | 1.051 to 1.063 | yes | yes |
| full_hbt_wcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 5.592 to 5.715 | 5.602 to 5.725 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -223.740 to 24.124 | -223.689 to 24.175 | 0.980 to 0.980 | yes | n/a |
| full_hbt_wcs_125_120 | return from 0.60 V | n/a | 3.692 to 3.836 | 3.699 to 3.844 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_125_120 | return from trip − 50 mV | n/a | 3.781 to 3.926 | 3.793 to 3.938 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_hbt_wcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 5.528 to 6.756 | 5.575 to 6.803 | 1.050 to 1.062 | yes | yes |
| full_hbt_wcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 4.941 to 5.063 | 4.951 to 5.074 | 1.200 to 1.200 | yes | yes |
| full_hbt_wcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -237.611 to 10.253 | -236.769 to 11.095 | 0.980 to 0.980 | yes | n/a |
| full_hbt_wcs_125_132 | return from 0.60 V | n/a | 3.103 to 3.248 | 3.110 to 3.255 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_125_132 | return from trip − 50 mV | n/a | 3.120 to 3.264 | 3.131 to 3.276 | 1.320 to 1.320 | yes | yes |
| full_hbt_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 10.550 to 11.460 | 10.558 to 11.468 | 0.980 to 0.980 | yes | yes |
| full_hbt_wcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 5.659 to 6.887 | 5.673 to 6.901 | 1.051 to 1.063 | yes | yes |
| full_hbt_wcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 4.539 to 4.662 | 4.550 to 4.673 | 1.320 to 1.320 | yes | yes |
| full_bcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -58.801 to 189.063 | -57.962 to 189.903 | 0.985 to 0.985 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 3.859 to 4.004 | 3.864 to 4.009 | 1.080 to 1.080 | yes | yes |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 4.254 to 4.399 | 4.262 to 4.407 | 1.080 to 1.080 | yes | yes |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9849915 to 0.9850021 | 7.532 to 8.442 | 7.537 to 8.447 | 0.985 to 0.985 | yes | yes |
| full_bcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 3.890 to 5.118 | 3.935 to 5.163 | 1.033 to 1.045 | yes | yes |
| full_bcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 4.630 to 4.753 | 4.634 to 4.757 | 1.080 to 1.080 | yes | yes |
| full_bcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -58.801 to 189.063 | -57.962 to 189.903 | 0.985 to 0.985 | yes | n/a |
| full_bcs_m40_120 | return from 0.60 V | n/a | 3.303 to 3.448 | 3.307 to 3.452 | 1.200 to 1.200 | yes | yes |
| full_bcs_m40_120 | return from trip − 50 mV | n/a | 3.640 to 3.785 | 3.648 to 3.793 | 1.200 to 1.200 | yes | yes |
| full_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9849915 to 0.9850021 | 7.532 to 8.442 | 7.537 to 8.447 | 0.985 to 0.985 | yes | yes |
| full_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 4.058 to 5.285 | 4.070 to 5.297 | 1.034 to 1.046 | yes | yes |
| full_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 4.116 to 4.239 | 4.124 to 4.247 | 1.200 to 1.200 | yes | yes |
| full_bcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -49.559 to 198.306 | -49.543 to 198.322 | 0.985 to 0.985 | yes | n/a |
| full_bcs_m40_132 | return from 0.60 V | n/a | 2.859 to 3.004 | 2.863 to 3.008 | 1.320 to 1.320 | yes | yes |
| full_bcs_m40_132 | return from trip − 50 mV | n/a | 3.149 to 3.294 | 3.156 to 3.301 | 1.320 to 1.320 | yes | yes |
| full_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9849808 to 0.9849915 | 8.422 to 9.332 | 8.427 to 9.337 | 0.985 to 0.985 | yes | yes |
| full_bcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 4.129 to 5.357 | 4.141 to 5.369 | 1.035 to 1.047 | yes | yes |
| full_bcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 3.915 to 4.037 | 3.918 to 4.041 | 1.320 to 1.320 | yes | yes |
| full_bcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -213.161 to 34.704 | -213.152 to 34.713 | 0.983 to 0.983 | yes | n/a |
| full_bcs_27_108 | return from 0.60 V | n/a | 3.378 to 3.523 | 3.384 to 3.529 | 1.080 to 1.080 | yes | yes |
| full_bcs_27_108 | return from trip − 50 mV | n/a | 3.748 to 3.893 | 3.758 to 3.902 | 1.080 to 1.080 | yes | yes |
| full_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9830368 to 0.9830475 | 7.975 to 8.885 | 7.980 to 8.890 | 0.983 to 0.983 | yes | yes |
| full_bcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 3.610 to 4.838 | 3.656 to 4.884 | 1.029 to 1.041 | yes | yes |
| full_bcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 4.126 to 4.249 | 4.131 to 4.254 | 1.080 to 1.080 | yes | yes |
| full_bcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -213.540 to 34.325 | -213.464 to 34.401 | 0.983 to 0.983 | yes | n/a |
| full_bcs_27_120 | return from 0.60 V | n/a | 2.882 to 3.027 | 2.887 to 3.032 | 1.200 to 1.200 | yes | yes |
| full_bcs_27_120 | return from trip − 50 mV | n/a | 3.197 to 3.342 | 3.206 to 3.351 | 1.200 to 1.200 | yes | yes |
| full_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9830368 to 0.9830475 | 7.975 to 8.885 | 7.980 to 8.890 | 0.983 to 0.983 | yes | yes |
| full_bcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 3.757 to 4.985 | 3.803 to 5.031 | 1.031 to 1.043 | yes | yes |
| full_bcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 3.733 to 3.855 | 3.737 to 3.860 | 1.200 to 1.200 | yes | yes |
| full_bcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -216.135 to 31.730 | -216.083 to 31.782 | 0.983 to 0.983 | yes | n/a |
| full_bcs_27_132 | return from 0.60 V | n/a | 2.481 to 2.625 | 2.485 to 2.630 | 1.320 to 1.320 | yes | yes |
| full_bcs_27_132 | return from trip − 50 mV | n/a | 2.750 to 2.895 | 2.758 to 2.903 | 1.320 to 1.320 | yes | yes |
| full_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9830368 to 0.9830475 | 7.975 to 8.885 | 7.980 to 8.890 | 0.983 to 0.983 | yes | yes |
| full_bcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 3.610 to 4.838 | 3.656 to 4.884 | 1.029 to 1.041 | yes | yes |
| full_bcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 3.511 to 3.634 | 3.515 to 3.638 | 1.320 to 1.320 | yes | yes |
| full_bcs_125_108 | 12 V/s startup | 0.97734 to 0.98008 | -13.552 to 234.313 | -13.404 to 234.460 | 0.980 to 0.980 | yes | n/a |
| full_bcs_125_108 | return from 0.60 V | n/a | 5.987 to 6.132 | 5.995 to 6.140 | 1.080 to 1.080 | yes | yes |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 6.777 to 6.922 | 6.789 to 6.934 | 1.080 to 1.080 | yes | yes |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9799393 to 0.9799500 | 13.772 to 14.682 | 13.779 to 14.689 | 0.980 to 0.980 | yes | yes |
| full_bcs_125_108 | 100 µs paused startup | 0.97734 to 0.98008 | 7.759 to 8.987 | 7.772 to 9.000 | 1.073 to 1.080 | yes | yes |
| full_bcs_125_108 | 10 µs paused startup | 0.97734 to 0.98008 | 7.014 to 7.137 | 7.024 to 7.147 | 1.080 to 1.080 | yes | yes |
| full_bcs_125_120 | 12 V/s startup | 0.97734 to 0.98008 | -11.491 to 236.373 | -11.446 to 236.419 | 0.980 to 0.980 | yes | n/a |
| full_bcs_125_120 | return from 0.60 V | n/a | 4.224 to 4.369 | 4.231 to 4.376 | 1.200 to 1.200 | yes | yes |
| full_bcs_125_120 | return from trip − 50 mV | n/a | 4.878 to 5.023 | 4.890 to 5.034 | 1.200 to 1.200 | yes | yes |
| full_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9799393 to 0.9799500 | 13.772 to 14.682 | 13.779 to 14.689 | 0.980 to 0.980 | yes | yes |
| full_bcs_125_120 | 100 µs paused startup | 0.97734 to 0.98008 | 7.446 to 8.674 | 7.491 to 8.718 | 1.070 to 1.082 | yes | yes |
| full_bcs_125_120 | 10 µs paused startup | 0.97734 to 0.98008 | 5.540 to 5.662 | 5.545 to 5.668 | 1.200 to 1.200 | yes | yes |
| full_bcs_125_132 | 12 V/s startup | 0.97734 to 0.98008 | -17.242 to 230.623 | -16.863 to 231.002 | 0.980 to 0.980 | yes | n/a |
| full_bcs_125_132 | return from 0.60 V | n/a | 3.164 to 3.309 | 3.171 to 3.315 | 1.320 to 1.320 | yes | yes |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 3.694 to 3.838 | 3.705 to 3.850 | 1.320 to 1.320 | yes | yes |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9799393 to 0.9799500 | 13.772 to 14.682 | 13.779 to 14.689 | 0.980 to 0.980 | yes | yes |
| full_bcs_125_132 | 100 µs paused startup | 0.97734 to 0.98008 | 7.616 to 8.844 | 7.630 to 8.858 | 1.072 to 1.084 | yes | yes |
| full_bcs_125_132 | 10 µs paused startup | 0.97734 to 0.98008 | 4.723 to 4.846 | 4.728 to 4.851 | 1.320 to 1.320 | yes | yes |
| full_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -45.794 to 202.071 | -45.732 to 202.132 | 0.988 to 0.988 | yes | n/a |
| full_wcs_m40_108 | return from 0.60 V | n/a | 6.983 to 7.128 | 6.989 to 7.134 | 1.080 to 1.080 | yes | yes |
| full_wcs_m40_108 | return from trip − 50 mV | n/a | 7.111 to 7.256 | 7.121 to 7.266 | 1.080 to 1.080 | yes | yes |
| full_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9877365 to 0.9877472 | 12.144 to 13.053 | 12.150 to 13.060 | 0.988 to 0.988 | yes | yes |
| full_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | -0.564 to 0.664 | -0.537 to 0.691 | 0.982 to 0.994 | yes | no |
| full_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 7.996 to 8.118 | 8.005 to 8.128 | 1.080 to 1.080 | yes | yes |
| full_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -48.581 to 199.283 | -48.567 to 199.298 | 0.988 to 0.988 | yes | n/a |
| full_wcs_m40_120 | return from 0.60 V | n/a | 5.973 to 6.118 | 5.978 to 6.123 | 1.200 to 1.200 | yes | yes |
| full_wcs_m40_120 | return from trip − 50 mV | n/a | 6.008 to 6.153 | 6.017 to 6.162 | 1.200 to 1.200 | yes | yes |
| full_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9877365 to 0.9877472 | 12.143 to 13.052 | 12.149 to 13.059 | 0.988 to 0.988 | yes | yes |
| full_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | -0.564 to 0.664 | -0.537 to 0.691 | 0.982 to 0.994 | yes | no |
| full_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 7.156 to 7.278 | 7.160 to 7.283 | 1.200 to 1.200 | yes | yes |
| full_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -45.669 to 202.196 | -45.648 to 202.217 | 0.988 to 0.988 | yes | n/a |
| full_wcs_m40_132 | return from 0.60 V | n/a | 5.245 to 5.390 | 5.250 to 5.394 | 1.320 to 1.320 | yes | yes |
| full_wcs_m40_132 | return from trip − 50 mV | n/a | 5.207 to 5.351 | 5.214 to 5.359 | 1.320 to 1.320 | yes | yes |
| full_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9877365 to 0.9877472 | 12.142 to 13.052 | 12.149 to 13.059 | 0.988 to 0.988 | yes | yes |
| full_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | -0.564 to 0.664 | -0.537 to 0.691 | 0.982 to 0.994 | yes | no |
| full_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 6.575 to 6.698 | 6.579 to 6.702 | 1.320 to 1.320 | yes | yes |
| full_wcs_27_108 | 12 V/s startup | 0.98555 to 0.98828 | -176.671 to 71.194 | -175.828 to 72.036 | 0.986 to 0.986 | yes | n/a |
| full_wcs_27_108 | return from 0.60 V | n/a | 5.947 to 6.092 | 5.954 to 6.099 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_108 | return from trip − 50 mV | n/a | 5.920 to 6.065 | 5.931 to 6.076 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9862946 to 0.9863052 | 11.495 to 12.405 | 11.502 to 12.412 | 0.986 to 0.986 | yes | yes |
| full_wcs_27_108 | 100 µs paused startup | 0.98555 to 0.98828 | 6.418 to 7.646 | 6.457 to 7.685 | 1.066 to 1.078 | yes | yes |
| full_wcs_27_108 | 10 µs paused startup | 0.98555 to 0.98828 | 6.979 to 7.101 | 6.987 to 7.109 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -176.671 to 71.194 | -175.828 to 72.036 | 0.986 to 0.986 | yes | n/a |
| full_wcs_27_120 | return from 0.60 V | n/a | 5.181 to 5.326 | 5.187 to 5.332 | 1.200 to 1.200 | yes | yes |
| full_wcs_27_120 | return from trip − 50 mV | n/a | 5.055 to 5.200 | 5.065 to 5.210 | 1.200 to 1.200 | yes | yes |
| full_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9862946 to 0.9863052 | 11.495 to 12.405 | 11.502 to 12.412 | 0.986 to 0.986 | yes | yes |
| full_wcs_27_120 | 100 µs paused startup | 0.98555 to 0.98828 | 6.831 to 8.059 | 6.838 to 8.066 | 1.070 to 1.082 | yes | yes |
| full_wcs_27_120 | 10 µs paused startup | 0.98555 to 0.98828 | 6.392 to 6.515 | 6.397 to 6.520 | 1.200 to 1.200 | yes | yes |
| full_wcs_27_132 | 12 V/s startup | 0.98555 to 0.98828 | -165.583 to 82.282 | -165.522 to 82.342 | 0.986 to 0.987 | yes | n/a |
| full_wcs_27_132 | return from 0.60 V | n/a | 4.602 to 4.747 | 4.607 to 4.752 | 1.320 to 1.320 | yes | yes |
| full_wcs_27_132 | return from trip − 50 mV | n/a | 4.402 to 4.546 | 4.410 to 4.555 | 1.320 to 1.320 | yes | yes |
| full_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9862946 to 0.9863052 | 11.495 to 12.405 | 11.502 to 12.412 | 0.986 to 0.986 | yes | yes |
| full_wcs_27_132 | 100 µs paused startup | 0.98555 to 0.98828 | 6.687 to 7.915 | 6.695 to 7.923 | 1.069 to 1.081 | yes | yes |
| full_wcs_27_132 | 10 µs paused startup | 0.98555 to 0.98828 | 5.929 to 6.052 | 5.938 to 6.060 | 1.320 to 1.320 | yes | yes |
| full_wcs_125_108 | 12 V/s startup | 0.98008 to 0.98281 | -33.890 to 213.975 | -33.839 to 214.025 | 0.982 to 0.983 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 4.817 to 4.961 | 4.826 to 4.970 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 4.430 to 4.575 | 4.443 to 4.588 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9824707 to 0.9824814 | 10.902 to 11.811 | 10.910 to 11.820 | 0.983 to 0.983 | yes | yes |
| full_wcs_125_108 | 100 µs paused startup | 0.98008 to 0.98281 | 6.070 to 7.298 | 6.118 to 7.346 | 1.056 to 1.068 | yes | yes |
| full_wcs_125_108 | 10 µs paused startup | 0.98008 to 0.98281 | 6.143 to 6.266 | 6.154 to 6.276 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_120 | 12 V/s startup | 0.98008 to 0.98281 | -33.474 to 214.390 | -33.454 to 214.411 | 0.982 to 0.983 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 4.137 to 4.282 | 4.145 to 4.290 | 1.200 to 1.200 | yes | yes |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 3.622 to 3.767 | 3.634 to 3.779 | 1.200 to 1.200 | yes | yes |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9824707 to 0.9824814 | 10.902 to 11.811 | 10.910 to 11.820 | 0.983 to 0.983 | yes | yes |
| full_wcs_125_120 | 100 µs paused startup | 0.98008 to 0.98281 | 6.239 to 7.467 | 6.254 to 7.482 | 1.058 to 1.070 | yes | yes |
| full_wcs_125_120 | 10 µs paused startup | 0.98008 to 0.98281 | 5.641 to 5.764 | 5.652 to 5.774 | 1.200 to 1.200 | yes | yes |
| full_wcs_125_132 | 12 V/s startup | 0.98008 to 0.98281 | -30.454 to 217.410 | -30.401 to 217.463 | 0.982 to 0.983 | yes | n/a |
| full_wcs_125_132 | return from 0.60 V | n/a | 3.603 to 3.747 | 3.609 to 3.754 | 1.320 to 1.320 | yes | yes |
| full_wcs_125_132 | return from trip − 50 mV | n/a | 2.997 to 3.142 | 3.009 to 3.154 | 1.320 to 1.320 | yes | yes |
| full_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9824707 to 0.9824814 | 10.901 to 11.811 | 10.910 to 11.820 | 0.983 to 0.983 | yes | yes |
| full_wcs_125_132 | 100 µs paused startup | 0.98008 to 0.98281 | 6.070 to 7.298 | 6.118 to 7.346 | 1.056 to 1.068 | yes | yes |
| full_wcs_125_132 | 10 µs paused startup | 0.98008 to 0.98281 | 5.290 to 5.413 | 5.300 to 5.423 | 1.320 to 1.320 | yes | yes |
| nocap_tt_m40_120 | return from 0.60 V | n/a | 1.711 to 1.856 | 1.720 to 1.865 | 1.200 to 1.200 | yes | yes |
| nocap_tt_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_m40_120 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 5.863 to 6.773 | 5.872 to 6.782 | 0.986 to 0.986 | yes | yes |
| nocap_tt_27_120 | return from 0.60 V | n/a | 1.478 to 1.623 | 1.487 to 1.632 | 1.200 to 1.200 | yes | yes |
| nocap_tt_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_27_120 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 6.145 to 7.055 | 6.155 to 7.064 | 0.985 to 0.985 | yes | yes |
| nocap_tt_125_120 | return from 0.60 V | n/a | 1.367 to 1.512 | 1.378 to 1.523 | 1.200 to 1.200 | yes | yes |
| nocap_tt_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_tt_125_120 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 7.145 to 8.055 | 7.157 to 8.067 | 0.980 to 0.980 | yes | yes |
| nocap_ss_m40_120 | return from 0.60 V | n/a | 2.006 to 2.150 | 2.014 to 2.159 | 1.200 to 1.200 | yes | yes |
| nocap_ss_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9878647 to 0.9878754 | 6.678 to 7.588 | 6.687 to 7.597 | 0.988 to 0.988 | yes | yes |
| nocap_ss_27_120 | return from 0.60 V | n/a | 1.752 to 1.896 | 1.761 to 1.906 | 1.200 to 1.200 | yes | yes |
| nocap_ss_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9864868 to 0.9864975 | 6.695 to 7.604 | 6.705 to 7.615 | 0.987 to 0.987 | yes | yes |
| nocap_ss_125_120 | return from 0.60 V | n/a | 1.477 to 1.621 | 1.488 to 1.633 | 1.200 to 1.200 | yes | yes |
| nocap_ss_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9828979 to 0.9829086 | 6.564 to 7.474 | 6.576 to 7.486 | 0.983 to 0.983 | yes | yes |
| nocap_ff_m40_120 | return from 0.60 V | n/a | 1.430 to 1.574 | 1.438 to 1.583 | 1.200 to 1.200 | yes | yes |
| nocap_ff_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_m40_120 | 12 V/s recovery from 0.4 V | 0.9848633 to 0.9848740 | 5.338 to 6.248 | 5.346 to 6.256 | 0.985 to 0.985 | yes | yes |
| nocap_ff_27_120 | return from 0.60 V | n/a | 1.205 to 1.349 | 1.214 to 1.359 | 1.200 to 1.200 | yes | yes |
| nocap_ff_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_27_120 | 12 V/s recovery from 0.4 V | 0.9827805 to 0.9827911 | 5.400 to 6.310 | 5.409 to 6.319 | 0.983 to 0.983 | yes | yes |
| nocap_ff_125_120 | return from 0.60 V | n/a | 1.615 to 1.760 | 1.626 to 1.771 | 1.200 to 1.200 | yes | yes |
| nocap_ff_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_ff_125_120 | 12 V/s recovery from 0.4 V | 0.9796188 to 0.9796295 | 10.682 to 11.592 | 10.693 to 11.603 | 0.980 to 0.980 | yes | yes |
| nocap_sf_m40_120 | return from 0.60 V | n/a | 1.855 to 1.999 | 1.863 to 2.008 | 1.200 to 1.200 | yes | yes |
| nocap_sf_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_m40_120 | 12 V/s recovery from 0.4 V | 0.9864548 to 0.9864655 | 6.457 to 7.367 | 6.465 to 7.375 | 0.987 to 0.987 | yes | yes |
| nocap_sf_27_120 | return from 0.60 V | n/a | 1.607 to 1.751 | 1.616 to 1.761 | 1.200 to 1.200 | yes | yes |
| nocap_sf_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_27_120 | 12 V/s recovery from 0.4 V | 0.9850235 to 0.9850342 | 6.372 to 7.282 | 6.382 to 7.292 | 0.985 to 0.985 | yes | yes |
| nocap_sf_125_120 | return from 0.60 V | n/a | 1.273 to 1.418 | 1.284 to 1.429 | 1.200 to 1.200 | yes | yes |
| nocap_sf_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_sf_125_120 | 12 V/s recovery from 0.4 V | 0.9820648 to 0.9820755 | 6.429 to 7.339 | 6.440 to 7.350 | 0.982 to 0.982 | yes | yes |
| nocap_fs_m40_120 | return from 0.60 V | n/a | 1.599 to 1.744 | 1.608 to 1.752 | 1.200 to 1.200 | yes | yes |
| nocap_fs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_m40_120 | 12 V/s recovery from 0.4 V | 0.9860168 to 0.9860275 | 6.177 to 7.087 | 6.186 to 7.096 | 0.986 to 0.986 | yes | yes |
| nocap_fs_27_120 | return from 0.60 V | n/a | 1.377 to 1.522 | 1.387 to 1.532 | 1.200 to 1.200 | yes | yes |
| nocap_fs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_27_120 | 12 V/s recovery from 0.4 V | 0.9821075 to 0.9821182 | 5.055 to 5.965 | 5.065 to 5.975 | 0.982 to 0.982 | yes | yes |
| nocap_fs_125_120 | return from 0.60 V | n/a | 1.719 to 1.863 | 1.730 to 1.875 | 1.200 to 1.200 | yes | yes |
| nocap_fs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_fs_125_120 | 12 V/s recovery from 0.4 V | 0.9741394 to 0.9741501 | 8.263 to 9.173 | 8.275 to 9.185 | 0.974 to 0.974 | yes | yes |
| nocap_res_bcs_m40_120 | return from 0.60 V | n/a | 1.570 to 1.715 | 1.578 to 1.723 | 1.200 to 1.200 | yes | yes |
| nocap_res_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9864975 to 0.9865082 | 5.507 to 6.416 | 5.515 to 6.425 | 0.987 to 0.987 | yes | yes |
| nocap_res_bcs_27_120 | return from 0.60 V | n/a | 1.361 to 1.506 | 1.370 to 1.515 | 1.200 to 1.200 | yes | yes |
| nocap_res_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9849380 to 0.9849487 | 6.179 to 7.089 | 6.189 to 7.099 | 0.985 to 0.985 | yes | yes |
| nocap_res_bcs_125_120 | return from 0.60 V | n/a | 1.245 to 1.390 | 1.256 to 1.401 | 1.200 to 1.200 | yes | yes |
| nocap_res_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9806442 to 0.9806549 | 6.160 to 7.070 | 6.171 to 7.081 | 0.981 to 0.981 | yes | yes |
| nocap_res_wcs_m40_120 | return from 0.60 V | n/a | 1.851 to 1.996 | 1.860 to 2.005 | 1.200 to 1.200 | yes | yes |
| nocap_res_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9862305 to 0.9862411 | 6.831 to 7.741 | 6.840 to 7.749 | 0.986 to 0.986 | yes | yes |
| nocap_res_wcs_27_120 | return from 0.60 V | n/a | 1.594 to 1.739 | 1.604 to 1.748 | 1.200 to 1.200 | yes | yes |
| nocap_res_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9845108 to 0.9845215 | 6.214 to 7.124 | 6.224 to 7.134 | 0.985 to 0.985 | yes | yes |
| nocap_res_wcs_125_120 | return from 0.60 V | n/a | 1.492 to 1.637 | 1.504 to 1.649 | 1.200 to 1.200 | yes | yes |
| nocap_res_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9796722 to 0.9796829 | 7.563 to 8.473 | 7.575 to 8.485 | 0.980 to 0.980 | yes | yes |
| nocap_hbt_bcs_m40_120 | return from 0.60 V | n/a | 1.711 to 1.856 | 1.720 to 1.865 | 1.200 to 1.200 | yes | yes |
| nocap_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 5.863 to 6.773 | 5.872 to 6.782 | 0.986 to 0.986 | yes | yes |
| nocap_hbt_bcs_27_120 | return from 0.60 V | n/a | 1.478 to 1.623 | 1.487 to 1.632 | 1.200 to 1.200 | yes | yes |
| nocap_hbt_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 6.145 to 7.055 | 6.155 to 7.064 | 0.985 to 0.985 | yes | yes |
| nocap_hbt_bcs_125_120 | return from 0.60 V | n/a | 1.367 to 1.512 | 1.378 to 1.523 | 1.200 to 1.200 | yes | yes |
| nocap_hbt_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 7.145 to 8.055 | 7.157 to 8.067 | 0.980 to 0.980 | yes | yes |
| nocap_hbt_wcs_m40_120 | return from 0.60 V | n/a | 1.711 to 1.856 | 1.720 to 1.865 | 1.200 to 1.200 | yes | yes |
| nocap_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9863586 to 0.9863693 | 5.863 to 6.773 | 5.872 to 6.782 | 0.986 to 0.986 | yes | yes |
| nocap_hbt_wcs_27_120 | return from 0.60 V | n/a | 1.478 to 1.623 | 1.487 to 1.632 | 1.200 to 1.200 | yes | yes |
| nocap_hbt_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9847137 to 0.9847244 | 6.145 to 7.055 | 6.155 to 7.064 | 0.985 to 0.985 | yes | yes |
| nocap_hbt_wcs_125_120 | return from 0.60 V | n/a | 1.367 to 1.512 | 1.378 to 1.523 | 1.200 to 1.200 | yes | yes |
| nocap_hbt_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9801315 to 0.9801422 | 7.145 to 8.055 | 7.157 to 8.067 | 0.980 to 0.980 | yes | yes |
| nocap_bcs_m40_120 | return from 0.60 V | n/a | 1.315 to 1.460 | 1.323 to 1.467 | 1.200 to 1.200 | yes | yes |
| nocap_bcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9849915 to 0.9850021 | 4.987 to 5.897 | 4.995 to 5.905 | 0.985 to 0.985 | yes | yes |
| nocap_bcs_27_120 | return from 0.60 V | n/a | 1.113 to 1.258 | 1.122 to 1.267 | 1.200 to 1.200 | yes | yes |
| nocap_bcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_27_120 | 12 V/s recovery from 0.4 V | 0.9830368 to 0.9830475 | 5.716 to 6.626 | 5.724 to 6.634 | 0.983 to 0.983 | yes | yes |
| nocap_bcs_125_120 | return from 0.60 V | n/a | 1.389 to 1.534 | 1.400 to 1.545 | 1.200 to 1.200 | yes | yes |
| nocap_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_bcs_125_120 | 12 V/s recovery from 0.4 V | 0.9799393 to 0.9799500 | 9.071 to 9.981 | 9.082 to 9.991 | 0.980 to 0.980 | yes | yes |
| nocap_wcs_m40_120 | return from 0.60 V | n/a | 2.171 to 2.316 | 2.180 to 2.325 | 1.200 to 1.200 | yes | yes |
| nocap_wcs_m40_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9877365 to 0.9877472 | 7.004 to 7.913 | 7.013 to 7.923 | 0.988 to 0.988 | yes | yes |
| nocap_wcs_27_120 | return from 0.60 V | n/a | 1.892 to 2.037 | 1.902 to 2.047 | 1.200 to 1.200 | yes | yes |
| nocap_wcs_27_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9862946 to 0.9863052 | 7.065 to 7.975 | 7.076 to 7.986 | 0.986 to 0.986 | yes | yes |
| nocap_wcs_125_120 | return from 0.60 V | n/a | 1.595 to 1.739 | 1.606 to 1.751 | 1.200 to 1.200 | yes | yes |
| nocap_wcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| nocap_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9824707 to 0.9824814 | 7.034 to 7.944 | 7.047 to 7.957 | 0.983 to 0.983 | yes | yes |
| nohys_tt_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -125.234 to 122.630 | -122.246 to 125.619 | 0.987 to 0.987 | yes | n/a |
| nohys_tt_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -187.006 to 60.859 | -186.906 to 60.958 | 0.986 to 0.986 | yes | n/a |
| nohys_tt_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -151.335 to 96.529 | -151.322 to 96.542 | 0.989 to 0.989 | yes | n/a |
| nohys_ss_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -5.238 to 242.626 | -2.246 to 245.618 | 0.988 to 0.988 | yes | n/a |
| nohys_ss_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -105.249 to 142.616 | -102.254 to 145.611 | 0.987 to 0.987 | yes | n/a |
| nohys_ss_125_120 | 12 V/s startup | 0.98555 to 0.98828 | -55.288 to 192.577 | -52.277 to 195.588 | 0.988 to 0.988 | yes | n/a |
| nohys_ff_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -215.232 to 32.632 | -212.246 to 35.618 | 0.986 to 0.986 | yes | n/a |
| nohys_ff_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -196.881 to 50.983 | -196.729 to 51.135 | 0.986 to 0.986 | yes | n/a |
| nohys_ff_125_120 | 12 V/s startup | 0.99375 to 0.99648 | -158.883 to 88.981 | -155.862 to 92.002 | 0.995 to 0.995 | yes | n/a |
| nohys_sf_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -125.233 to 122.632 | -122.245 to 125.620 | 0.987 to 0.987 | yes | n/a |
| nohys_sf_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -193.013 to 54.851 | -192.309 to 55.556 | 0.986 to 0.986 | yes | n/a |
| nohys_sf_125_120 | 12 V/s startup | 0.98555 to 0.98828 | -67.200 to 180.664 | -67.156 to 180.709 | 0.987 to 0.988 | yes | n/a |
| nohys_fs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -145.230 to 102.634 | -142.244 to 105.621 | 0.987 to 0.987 | yes | n/a |
| nohys_fs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -205.247 to 42.617 | -202.255 to 45.610 | 0.986 to 0.986 | yes | n/a |
| nohys_fs_125_120 | 12 V/s startup | 0.99102 to 0.99375 | -151.018 to 96.846 | -148.000 to 99.864 | 0.992 to 0.992 | yes | n/a |
| nohys_res_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -115.233 to 132.631 | -112.245 to 135.620 | 0.987 to 0.987 | yes | n/a |
| nohys_res_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -162.606 to 85.259 | -162.228 to 85.636 | 0.986 to 0.987 | yes | n/a |
| nohys_res_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -153.148 to 94.716 | -150.136 to 97.728 | 0.989 to 0.989 | yes | n/a |
| nohys_res_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -135.233 to 112.631 | -132.245 to 115.619 | 0.987 to 0.987 | yes | n/a |
| nohys_res_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -195.246 to 52.618 | -192.254 to 55.611 | 0.986 to 0.986 | yes | n/a |
| nohys_res_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -153.149 to 94.715 | -150.137 to 97.727 | 0.989 to 0.989 | yes | n/a |
| nohys_hbt_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -125.234 to 122.630 | -122.246 to 125.619 | 0.987 to 0.987 | yes | n/a |
| nohys_hbt_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -187.006 to 60.859 | -186.906 to 60.958 | 0.986 to 0.986 | yes | n/a |
| nohys_hbt_bcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -151.335 to 96.529 | -151.322 to 96.542 | 0.989 to 0.989 | yes | n/a |
| nohys_hbt_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -125.234 to 122.630 | -122.246 to 125.619 | 0.987 to 0.987 | yes | n/a |
| nohys_hbt_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -187.006 to 60.859 | -186.906 to 60.958 | 0.986 to 0.986 | yes | n/a |
| nohys_hbt_wcs_125_120 | 12 V/s startup | 0.98828 to 0.99102 | -151.335 to 96.529 | -151.322 to 96.542 | 0.989 to 0.989 | yes | n/a |
| nohys_bcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -205.235 to 42.630 | -202.248 to 45.617 | 0.986 to 0.986 | yes | n/a |
| nohys_bcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -186.903 to 60.962 | -186.760 to 61.105 | 0.986 to 0.986 | yes | n/a |
| nohys_bcs_125_120 | 12 V/s startup | 0.99102 to 0.99375 | -12.930 to 234.935 | -12.885 to 234.980 | 0.994 to 0.994 | yes | n/a |
| nohys_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -15.239 to 232.626 | -12.247 to 235.618 | 0.988 to 0.988 | yes | n/a |
| nohys_wcs_27_120 | 12 V/s startup | 0.98555 to 0.98828 | -115.250 to 132.614 | -112.255 to 135.610 | 0.987 to 0.987 | yes | n/a |
| nohys_wcs_125_120 | 12 V/s startup | 0.98555 to 0.98828 | -65.493 to 182.371 | -64.737 to 183.128 | 0.988 to 0.988 | yes | n/a |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_bcs_125_120`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.000181333, timestep = 6.25e-19: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_res_bcs_27_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.107262, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_125_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0567808, timestep = 2.5e-17: trouble with node "xdut.cmp_b"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `nocap_ff_27_120`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0567678, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 2 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-30-reset-release/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-30-reset-release/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
