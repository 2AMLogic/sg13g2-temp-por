# Record 2026-12-30-sweep-csn05-all-points: por_reset quasi-static sweep probe (issue #83)

Batch job `klt-sim-a5870a5a5554`, c7i.4xlarge, pool of 8, 198 of 198 decks passed in 211 s. Each deck runs the paired 12 V/s ramp and sweep of campaign's `full` deck with only its `trips` bench (ideal 0.75 V reference, section 1 load). Characterization only: nothing here is graded against a ratified bound.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `w05`: SHA-256 `b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f` (`sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38_csn05.spice`)

## Netlists over the probed points

| Netlist | Points | Missing | Not one release and one assertion | Hysteresis outside 50-150 mV | Hysteresis min / max (mV) | Largest released current (µA) | Largest peak current (µA) |
|---|---:|---:|---|---|---:|---:|---:|
| `export` | 99 | 0 | 0 | 0 | 62.97 / 89.23 | 13.20 | 644.58 |
| `w05` | 99 | 0 | 0 | 0 | 57.69 / 92.64 | 22.14 | 1806.80 |

Points: `tt_m40_108`, `tt_m40_120`, `tt_m40_132`, `tt_27_108`, `tt_27_120`, `tt_27_132`, `tt_125_108`, `tt_125_120`, `tt_125_132`, `ss_m40_108`, `ss_m40_120`, `ss_m40_132`, `ss_27_108`, `ss_27_120`, `ss_27_132`, `ss_125_108`, `ss_125_120`, `ss_125_132`, `ff_m40_108`, `ff_m40_120`, `ff_m40_132`, `ff_27_108`, `ff_27_120`, `ff_27_132`, `ff_125_108`, `ff_125_120`, `ff_125_132`, `sf_m40_108`, `sf_m40_120`, `sf_m40_132`, `sf_27_108`, `sf_27_120`, `sf_27_132`, `sf_125_108`, `sf_125_120`, `sf_125_132`, `fs_m40_108`, `fs_m40_120`, `fs_m40_132`, `fs_27_108`, `fs_27_120`, `fs_27_132`, `fs_125_108`, `fs_125_120`, `fs_125_132`, `res_bcs_m40_108`, `res_bcs_m40_120`, `res_bcs_m40_132`, `res_bcs_27_108`, `res_bcs_27_120`, `res_bcs_27_132`, `res_bcs_125_108`, `res_bcs_125_120`, `res_bcs_125_132`, `res_wcs_m40_108`, `res_wcs_m40_120`, `res_wcs_m40_132`, `res_wcs_27_108`, `res_wcs_27_120`, `res_wcs_27_132`, `res_wcs_125_108`, `res_wcs_125_120`, `res_wcs_125_132`, `hbt_bcs_m40_108`, `hbt_bcs_m40_120`, `hbt_bcs_m40_132`, `hbt_bcs_27_108`, `hbt_bcs_27_120`, `hbt_bcs_27_132`, `hbt_bcs_125_108`, `hbt_bcs_125_120`, `hbt_bcs_125_132`, `hbt_wcs_m40_108`, `hbt_wcs_m40_120`, `hbt_wcs_m40_132`, `hbt_wcs_27_108`, `hbt_wcs_27_120`, `hbt_wcs_27_132`, `hbt_wcs_125_108`, `hbt_wcs_125_120`, `hbt_wcs_125_132`, `bcs_m40_108`, `bcs_m40_120`, `bcs_m40_132`, `bcs_27_108`, `bcs_27_120`, `bcs_27_132`, `bcs_125_108`, `bcs_125_120`, `bcs_125_132`, `wcs_m40_108`, `wcs_m40_120`, `wcs_m40_132`, `wcs_27_108`, `wcs_27_120`, `wcs_27_132`, `wcs_125_108`, `wcs_125_120`, `wcs_125_132`. Released current is the average 0.5 to 1.5 ms before the downward sweep; peak current is the largest over ramp, hold, sweep and bottom hold. Per-unit values are in `stdout.json.gz`.
