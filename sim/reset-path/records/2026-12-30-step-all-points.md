# Record 2026-12-30-step-all-points: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 1 candidate(s) on the batch fleet: job `klt-sim-ebf6cf8d71ec`, m6i.4xlarge, pool of 8, 198 of 198 decks passed in 385 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows 2026-12-30-step-c2-wide, whose k_rf600_c2_54 (RF 600 µm, C2 plate side 54 µm) kept the dip and met the 0.40 V step at all 16 probed points; this runs it and the export at the points of all 99 full campaign units. It supersedes nothing and is not the campaign. The decks are the ones step_probe.py --all generates, submitted with klt sim from one request.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `k_rf600_c2_54`: SHA-256 `7fd30dc08a84be08afd4e2a4692a1b86437c8137a4a45a6306fd262ebdd8e078` (`clamp_inv_p12n8_rf600_c2_54.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`tt_m40_108` 0.9009 V, `tt_m40_120` 0.9010 V, `tt_m40_132` 0.9009 V, `tt_27_108` 0.9022 V, `tt_27_120` 0.9022 V, `tt_27_132` 0.9022 V, `tt_125_108` 0.9131 V, `tt_125_120` 0.9130 V, `tt_125_132` 0.9131 V, `ss_m40_108` 0.9009 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `ss_27_108` 0.9016 V, `ss_27_120` 0.9016 V, `ss_27_132` 0.9016 V, `ss_125_108` 0.9066 V, `ss_125_120` 0.9067 V, `ss_125_132` 0.9066 V, `ff_m40_108` 0.9011 V, `ff_m40_120` 0.9011 V, `ff_m40_132` 0.9011 V, `ff_27_108` 0.9035 V, `ff_27_120` 0.9035 V, `ff_27_132` 0.9035 V, `ff_125_108` 0.9274 V, `ff_125_120` 0.9274 V, `ff_125_132` 0.9274 V, `sf_m40_108` 0.9008 V, `sf_m40_120` 0.9008 V, `sf_m40_132` 0.9008 V, `sf_27_108` 0.9015 V, `sf_27_120` 0.9015 V, `sf_27_132` 0.9015 V, `sf_125_108` 0.9081 V, `sf_125_120` 0.9081 V, `sf_125_132` 0.9081 V, `fs_m40_108` 0.9022 V, `fs_m40_120` 0.9022 V, `fs_m40_132` 0.9022 V, `fs_27_108` 0.9052 V, `fs_27_120` 0.9052 V, `fs_27_132` 0.9052 V, `fs_125_108` 0.9214 V, `fs_125_120` 0.9215 V, `fs_125_132` 0.9214 V, `res_bcs_m40_108` 0.9010 V, `res_bcs_m40_120` 0.9009 V, `res_bcs_m40_132` 0.9009 V, `res_bcs_27_108` 0.9023 V, `res_bcs_27_120` 0.9023 V, `res_bcs_27_132` 0.9023 V, `res_bcs_125_108` 0.9126 V, `res_bcs_125_120` 0.9126 V, `res_bcs_125_132` 0.9126 V, `res_wcs_m40_108` 0.9009 V, `res_wcs_m40_120` 0.9010 V, `res_wcs_m40_132` 0.9009 V, `res_wcs_27_108` 0.9022 V, `res_wcs_27_120` 0.9022 V, `res_wcs_27_132` 0.9022 V, `res_wcs_125_108` 0.9136 V, `res_wcs_125_120` 0.9136 V, `res_wcs_125_132` 0.9136 V, `hbt_bcs_m40_108` 0.9009 V, `hbt_bcs_m40_120` 0.9010 V, `hbt_bcs_m40_132` 0.9009 V, `hbt_bcs_27_108` 0.9022 V, `hbt_bcs_27_120` 0.9022 V, `hbt_bcs_27_132` 0.9022 V, `hbt_bcs_125_108` 0.9131 V, `hbt_bcs_125_120` 0.9130 V, `hbt_bcs_125_132` 0.9131 V, `hbt_wcs_m40_108` 0.9009 V, `hbt_wcs_m40_120` 0.9010 V, `hbt_wcs_m40_132` 0.9009 V, `hbt_wcs_27_108` 0.9022 V, `hbt_wcs_27_120` 0.9022 V, `hbt_wcs_27_132` 0.9022 V, `hbt_wcs_125_108` 0.9131 V, `hbt_wcs_125_120` 0.9130 V, `hbt_wcs_125_132` 0.9131 V, `bcs_m40_108` 0.9011 V, `bcs_m40_120` 0.9011 V, `bcs_m40_132` 0.9011 V, `bcs_27_108` 0.9035 V, `bcs_27_120` 0.9035 V, `bcs_27_132` 0.9035 V, `bcs_125_108` 0.9258 V, `bcs_125_120` 0.9258 V, `bcs_125_132` 0.9258 V, `wcs_m40_108` 0.9008 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_27_108` 0.9016 V, `wcs_27_120` 0.9016 V, `wcs_27_132` 0.9016 V, `wcs_125_108` 0.9066 V, `wcs_125_120` 0.9066 V, `wcs_125_132` 0.9066 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

### bcs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.343 V; pin minimum 0.596 V, maximum 1.078 V; `cmp` crosses half-rail at 0.126 µs and 1.327 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.078 V; `cmp` crosses half-rail at 0.126 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.406 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.205 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.047 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.921 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4476 | 0.1873 | 0.1999 | 0.1806 | 0.1426 | 0.1832 | 0.4326 | 0.7401 | -0.0002 | 0.4825 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0255 | 0.5418 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0164 | 0.3563 | 0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0063 | 0.1404 | 0.0098 | 0.3900 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0016 | 0.0361 | 0.3822 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0002 | 0.0033 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.301 V; pin minimum 0.592 V, maximum 1.076 V; `cmp` crosses half-rail at 0.159 µs and 1.299 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.015 V; pin minimum 0.000 V, maximum 1.076 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.639 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.594 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.561 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.547 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4741 | 0.1974 | 0.2056 | 0.1904 | 0.1409 | 0.0385 | 0.3739 | 0.6094 | -0.0001 | 0.4792 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0012 | 0.3891 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.2367 | 0.0007 | 0.3838 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0648 | 0.3702 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0093 | 0.3949 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0005 | 0.3961 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |

### bcs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.375 V; pin minimum 0.596 V, maximum 1.198 V; `cmp` crosses half-rail at 0.146 µs and 1.293 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.198 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.502 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.299 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.140 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.011 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4949 | 0.1933 | 0.2003 | 0.1864 | 0.1441 | 0.0902 | 0.4408 | 0.8031 | -0.0002 | 0.4927 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0281 | 0.5930 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0180 | 0.3908 | -0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0071 | 0.1572 | 0.0057 | 0.3910 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0019 | 0.0415 | 0.3787 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0002 | 0.0038 | 0.3935 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.311 V; pin minimum 0.592 V, maximum 1.196 V; `cmp` crosses half-rail at 0.170 µs and 1.270 µs from the fall; smallest pin margin above half-rail 0.283 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.196 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.638 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.590 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.558 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.535 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5022 | 0.2032 | 0.2081 | 0.1959 | 0.1421 | 0.0234 | 0.3949 | 0.6303 | -0.0001 | 0.4897 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0012 | 0.3933 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.2398 | 0.0007 | 0.3838 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0661 | 0.3688 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0094 | 0.3949 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3961 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |

### bcs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.404 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.156 µs and 1.277 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.584 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.379 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.219 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.088 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5271 | 0.1969 | 0.2012 | 0.1898 | 0.1457 | 0.0606 | 0.4403 | 0.8647 | -0.0002 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0305 | 0.6394 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0195 | 0.4218 | -0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0078 | 0.1723 | 0.0035 | 0.3915 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0021 | 0.0467 | 0.3747 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0002 | 0.0043 | 0.3934 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.311 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.638 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.589 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.555 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.533 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2088 | 0.2110 | 0.2011 | 0.1432 | 0.0124 | 0.4051 | 0.6491 | -0.0001 | 0.4993 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0012 | 0.3966 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.2422 | 0.0006 | 0.3838 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0671 | 0.3676 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0096 | 0.3949 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3961 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3961 | 0.0001 |

### bcs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.335 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.145 µs and 1.321 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.145 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.184 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.969 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.815 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.698 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4834 | 0.1258 | 0.1289 | 0.1230 | 0.2014 | 0.0805 | 0.4534 | 0.7412 | -0.0001 | 0.4931 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0270 | 0.5574 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0168 | 0.3625 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0055 | 0.1241 | 0.0173 | 0.3995 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0012 | 0.0287 | 0.3990 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0001 | 0.0024 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### bcs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.296 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.159 µs and 1.294 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.012 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.553 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.529 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.472 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.422 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4838 | 0.1300 | 0.1325 | 0.1271 | 0.2004 | 0.0782 | 0.4463 | 0.6629 | -0.0001 | 0.4933 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0011 | 0.4369 | -0.0000 | 0.3993 |
| 1 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0006 | 0.2549 | 0.0000 | 0.3993 |
| 2 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0001 | 0.0547 | 0.3978 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0072 | 0.3997 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0003 | 0.3998 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |

### bcs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.368 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.290 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.273 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.055 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.901 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.783 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5104 | 0.1279 | 0.1297 | 0.1250 | 0.2026 | 0.0442 | 0.4456 | 0.8049 | -0.0001 | 0.5025 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0298 | 0.6071 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0185 | 0.3963 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0062 | 0.1401 | 0.0061 | 0.3996 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0014 | 0.0328 | 0.3988 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0001 | 0.0027 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### bcs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.168 µs and 1.265 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.013 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.168 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.550 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.505 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.489 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.468 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5101 | 0.1333 | 0.1346 | 0.1303 | 0.2013 | 0.0369 | 0.4421 | 0.6712 | -0.0001 | 0.5029 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0011 | 0.4411 | -0.0000 | 0.3993 |
| 1 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0006 | 0.2583 | 0.0000 | 0.3993 |
| 2 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0001 | 0.0559 | 0.3977 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0073 | 0.3997 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0003 | 0.3998 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |

### bcs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.398 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.169 µs and 1.273 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.169 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.355 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.135 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.979 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.859 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5367 | 0.1298 | 0.1306 | 0.1268 | 0.2038 | 0.0297 | 0.4458 | 0.8681 | -0.0001 | 0.5114 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0326 | 0.6556 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0202 | 0.4287 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0069 | 0.1560 | 0.0024 | 0.3996 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0016 | 0.0370 | 0.3985 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0001 | 0.0031 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3844 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### bcs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.337 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.176 µs and 1.249 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.176 µs and 3.249 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.547 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.501 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.476 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.465 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5365 | 0.1370 | 0.1374 | 0.1339 | 0.2022 | 0.0109 | 0.4381 | 0.6830 | -0.0001 | 0.5118 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0011 | 0.4436 | -0.0000 | 0.3993 |
| 1 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0007 | 0.2602 | 0.0000 | 0.3993 |
| 2 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0001 | 0.0565 | 0.3976 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0074 | 0.3997 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0003 | 0.3998 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.0836 | 0.1296 | 0.0817 | 0.1937 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |

### bcs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.327 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.152 µs and 1.319 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.152 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.231 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.925 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.727 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.588 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4827 | 0.0894 | 0.0907 | 0.0880 | 0.2384 | 0.0450 | 0.4498 | 0.7412 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0315 | 0.5718 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0189 | 0.3703 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0055 | 0.1168 | 0.0274 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0012 | 0.0265 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0001 | 0.0022 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.278 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.010 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.583 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.459 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.373 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.313 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2378 | 0.1134 | 0.4918 | 0.6821 | -0.0000 | 0.4959 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0011 | 0.4797 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0006 | 0.2754 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0528 | 0.3998 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0066 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.363 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and 1.288 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.318 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.010 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.810 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.670 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5087 | 0.0912 | 0.0918 | 0.0897 | 0.2394 | 0.0236 | 0.4460 | 0.8054 | -0.0001 | 0.5043 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0351 | 0.6222 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0209 | 0.4052 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0063 | 0.1326 | 0.0078 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0014 | 0.0303 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0001 | 0.0025 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.308 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.155 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.011 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.155 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.553 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.490 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.432 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.374 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5083 | 0.0946 | 0.0949 | 0.0930 | 0.2385 | 0.0433 | 0.4590 | 0.7014 | -0.0001 | 0.5046 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0011 | 0.4720 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0006 | 0.2686 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0511 | 0.3998 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0064 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.395 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.175 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.400 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.088 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.887 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.746 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5347 | 0.0928 | 0.0928 | 0.0912 | 0.2404 | 0.0148 | 0.4474 | 0.8694 | -0.0001 | 0.5125 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0387 | 0.6717 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0229 | 0.4386 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0071 | 0.1484 | 0.0022 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0016 | 0.0341 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0001 | 0.0028 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.334 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.247 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.012 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.247 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.553 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.470 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.429 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.418 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0973 | 0.0972 | 0.0957 | 0.2392 | 0.0010 | 0.4429 | 0.7014 | -0.0001 | 0.5129 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0011 | 0.4759 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0006 | 0.2721 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0520 | 0.3998 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0065 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### ff_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.403 V; pin minimum 0.596 V, maximum 1.078 V; `cmp` crosses half-rail at 0.133 µs and 1.336 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.078 V; `cmp` crosses half-rail at 0.133 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.904 µs | 0.0005 V | 0.0005 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.664 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.477 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.325 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4681 | 0.1946 | 0.2041 | 0.1883 | 0.1379 | 0.1291 | 0.4363 | 0.7418 | -0.0002 | 0.4824 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0243 | 0.5747 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0169 | 0.4078 | -0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0080 | 0.1973 | 0.0016 | 0.3919 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0029 | 0.0715 | 0.3322 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0004 | 0.0098 | 0.3922 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0002 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.356 V; pin minimum 0.593 V, maximum 1.076 V; `cmp` crosses half-rail at 0.170 µs and 1.305 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.076 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.949 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.898 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.861 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.843 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4868 | 0.2042 | 0.2107 | 0.1976 | 0.1363 | 0.0277 | 0.3850 | 0.6117 | -0.0001 | 0.4792 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0011 | 0.4122 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.2773 | 0.0002 | 0.3840 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1001 | 0.1354 | 0.1392 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0217 | 0.3926 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0015 | 0.3960 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.438 V; pin minimum 0.596 V, maximum 1.198 V; `cmp` crosses half-rail at 0.152 µs and 1.301 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.198 V; `cmp` crosses half-rail at 0.152 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.017 µs | 0.2551 V | 0.2551 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.776 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.587 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.432 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5123 | 0.1998 | 0.2051 | 0.1933 | 0.1395 | 0.0724 | 0.4354 | 0.8048 | -0.0002 | 0.4927 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0267 | 0.6267 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0185 | 0.4450 | -0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0089 | 0.2178 | 0.0009 | 0.3921 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0033 | 0.0813 | 0.2398 | 0.0013 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0005 | 0.0112 | 0.3918 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0002 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.367 V; pin minimum 0.593 V, maximum 1.196 V; `cmp` crosses half-rail at 0.181 µs and 1.275 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.196 V; `cmp` crosses half-rail at 0.181 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.950 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.896 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.860 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.833 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5168 | 0.2103 | 0.2136 | 0.2033 | 0.1374 | 0.0155 | 0.3986 | 0.6336 | -0.0001 | 0.4897 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0011 | 0.4165 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.2805 | 0.0002 | 0.3840 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1015 | 0.1166 | 0.2012 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0221 | 0.3925 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0015 | 0.3960 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.471 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.160 µs and 1.284 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.116 µs | 0.3617 V | 0.3617 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.873 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.682 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.526 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5448 | 0.2033 | 0.2062 | 0.1965 | 0.1411 | 0.0492 | 0.4359 | 0.8663 | -0.0002 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0289 | 0.6748 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0200 | 0.4794 | -0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0096 | 0.2365 | 0.0005 | 0.3921 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0037 | 0.0904 | 0.0976 | 0.3181 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0006 | 0.0126 | 0.3915 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0002 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.367 V; pin minimum 0.593 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.283 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.951 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.895 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.859 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.833 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2163 | 0.2172 | 0.2089 | 0.1385 | 0.0063 | 0.4062 | 0.6532 | -0.0001 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0011 | 0.4200 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.2831 | 0.0002 | 0.3840 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1026 | 0.1035 | 0.2383 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0225 | 0.3924 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0016 | 0.3960 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.399 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.153 µs and 1.331 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.153 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.617 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.368 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.187 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.050 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4967 | 0.1304 | 0.1327 | 0.1278 | 0.1979 | 0.0578 | 0.4423 | 0.7428 | -0.0001 | 0.4932 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0255 | 0.5886 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0173 | 0.4144 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0073 | 0.1831 | 0.0005 | 0.3996 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0023 | 0.0576 | 0.3962 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0003 | 0.0074 | 0.3996 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### ff_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.361 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.170 µs and 1.300 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.849 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.819 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.751 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.693 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4966 | 0.1349 | 0.1368 | 0.1322 | 0.1970 | 0.0508 | 0.4404 | 0.6635 | -0.0001 | 0.4933 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0010 | 0.4648 | -0.0000 | 0.3993 |
| 1 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0007 | 0.3074 | -0.0000 | 0.3993 |
| 2 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0002 | 0.0973 | 0.3783 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0176 | 0.3996 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0011 | 0.3998 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |

### ff_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.435 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and 1.297 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.060 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.725 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.473 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.292 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.153 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.1325 | 0.1337 | 0.1298 | 0.1992 | 0.0344 | 0.4400 | 0.8068 | -0.0001 | 0.5025 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0281 | 0.6403 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0190 | 0.4514 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0082 | 0.2048 | 0.0002 | 0.3996 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0026 | 0.0657 | 0.3943 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0003 | 0.0084 | 0.3996 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### ff_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.386 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.180 µs and 1.270 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.181 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.848 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.796 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.778 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.751 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5253 | 0.1387 | 0.1394 | 0.1359 | 0.1979 | 0.0191 | 0.4358 | 0.6733 | -0.0001 | 0.5028 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0011 | 0.4689 | -0.0000 | 0.3993 |
| 1 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0007 | 0.3107 | -0.0000 | 0.3993 |
| 2 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0002 | 0.0989 | 0.3755 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0179 | 0.3996 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0011 | 0.3998 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |

### ff_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.468 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.175 µs and 1.280 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.067 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.826 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.571 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.387 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.246 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5542 | 0.1346 | 0.1349 | 0.1317 | 0.2004 | 0.0226 | 0.4411 | 0.8700 | -0.0001 | 0.5114 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0307 | 0.6911 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0207 | 0.4877 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0091 | 0.2264 | 0.0000 | 0.3996 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0029 | 0.0742 | 0.3912 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0004 | 0.0095 | 0.3996 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3850 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### ff_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.404 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.190 µs and 1.253 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.847 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.794 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.765 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.754 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5539 | 0.1431 | 0.1429 | 0.1402 | 0.1987 | -0.0011 | 0.4336 | 0.6869 | -0.0001 | 0.5118 |
| 0.5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0011 | 0.4715 | -0.0000 | 0.3993 |
| 1 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0007 | 0.3129 | -0.0000 | 0.3993 |
| 2 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0002 | 0.1000 | 0.3734 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0181 | 0.3996 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0011 | 0.3998 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.0864 | 0.1322 | 0.0846 | 0.1901 | 0.3997 | 0.0000 | 0.0001 | 0.3998 | 0.0001 |

### ff_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.396 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.161 µs and 1.328 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.647 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.299 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.071 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.911 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4954 | 0.0932 | 0.0941 | 0.0918 | 0.2357 | 0.0306 | 0.4412 | 0.7429 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0555 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0295 | 0.6017 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0195 | 0.4227 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0075 | 0.1750 | 0.0002 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0022 | 0.0529 | 0.3997 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0003 | 0.0066 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### ff_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.351 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.153 µs and 1.298 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.153 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.873 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.730 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.632 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.563 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4952 | 0.0962 | 0.0968 | 0.0947 | 0.2351 | 0.0708 | 0.4659 | 0.6810 | -0.0000 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0011 | 0.5087 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0007 | 0.3354 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0002 | 0.0963 | 0.3956 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0163 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### ff_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.433 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.174 µs and 1.295 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.054 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.174 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.754 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.403 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.174 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.012 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5236 | 0.0950 | 0.0953 | 0.0935 | 0.2368 | 0.0171 | 0.4412 | 0.8073 | -0.0001 | 0.5043 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0555 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0327 | 0.6544 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0215 | 0.4606 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0085 | 0.1973 | 0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0025 | 0.0605 | 0.3995 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0003 | 0.0076 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### ff_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.162 µs and 1.267 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.162 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.845 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.774 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.703 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.635 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5231 | 0.0988 | 0.0989 | 0.0973 | 0.2359 | 0.0160 | 0.4451 | 0.7030 | -0.0001 | 0.5046 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0555 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0011 | 0.5026 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0007 | 0.3301 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0002 | 0.0939 | 0.3965 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0159 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### ff_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.467 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.182 µs and 1.278 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.060 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.182 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.854 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.500 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.269 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.105 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5519 | 0.0967 | 0.0966 | 0.0952 | 0.2378 | 0.0098 | 0.4430 | 0.8714 | -0.0001 | 0.5125 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0555 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0360 | 0.7063 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0235 | 0.4977 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0096 | 0.2198 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0029 | 0.0682 | 0.3992 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0004 | 0.0086 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.3877 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### ff_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.407 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.168 µs and 1.251 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.168 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.845 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.752 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.705 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.688 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5513 | 0.1023 | 0.1020 | 0.1008 | 0.2366 | -0.0170 | 0.4354 | 0.7050 | -0.0001 | 0.5129 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0555 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0011 | 0.5062 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0007 | 0.3332 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0002 | 0.0953 | 0.3960 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0162 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0554 | 0.0921 | 0.0545 | 0.2293 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### fs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.405 V; pin minimum 0.597 V, maximum 1.079 V; `cmp` crosses half-rail at 0.150 µs and 1.332 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.150 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.138 µs | 0.3594 V | 0.3594 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.813 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.579 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.398 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4850 | 0.1342 | 0.1382 | 0.1292 | 0.1543 | 0.0850 | 0.4568 | 0.7449 | -0.0002 | 0.5101 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0325 | 0.5861 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0223 | 0.4168 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0100 | 0.1940 | 0.0005 | 0.3917 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0035 | 0.0689 | 0.1154 | 0.3020 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0005 | 0.0097 | 0.3910 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.358 V; pin minimum 0.595 V, maximum 1.077 V; `cmp` crosses half-rail at 0.173 µs and 1.302 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.077 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.121 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.026 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.971 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.892 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4918 | 0.1410 | 0.1438 | 0.1358 | 0.1528 | 0.0447 | 0.3903 | 0.6511 | -0.0001 | 0.5079 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0013 | 0.4456 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.2941 | 0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.0957 | 0.0346 | 0.3608 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0213 | 0.3912 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0014 | 0.3956 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |

### fs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.442 V; pin minimum 0.597 V, maximum 1.199 V; `cmp` crosses half-rail at 0.165 µs and 1.299 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.069 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.251 µs | 0.3789 V | 0.3789 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.924 µs | 0.0005 V | 0.0005 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.686 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.504 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5194 | 0.1368 | 0.1389 | 0.1316 | 0.1560 | 0.0579 | 0.4551 | 0.8088 | -0.0002 | 0.5216 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0358 | 0.6383 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0245 | 0.4545 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0111 | 0.2158 | 0.0002 | 0.3917 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0039 | 0.0781 | 0.0528 | 0.3691 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0006 | 0.0111 | 0.3906 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.381 V; pin minimum 0.595 V, maximum 1.198 V; `cmp` crosses half-rail at 0.184 µs and 1.273 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.198 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.126 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.030 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.964 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.938 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5215 | 0.1454 | 0.1464 | 0.1399 | 0.1540 | 0.0255 | 0.4160 | 0.6731 | -0.0001 | 0.5196 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0014 | 0.4518 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.2990 | 0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.0979 | 0.0306 | 0.3640 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0219 | 0.3910 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0014 | 0.3956 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |

### fs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.475 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.282 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.077 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.352 µs | 0.3849 V | 0.3849 V | 0.0002 V | 9.90 ns |
| 0.45 V | 3.023 µs | 0.2991 V | 0.2991 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.784 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.599 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5501 | 0.1390 | 0.1399 | 0.1337 | 0.1577 | 0.0423 | 0.4560 | 0.8719 | -0.0002 | 0.5322 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0390 | 0.6881 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0266 | 0.4904 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0122 | 0.2366 | 0.0001 | 0.3917 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0044 | 0.0871 | 0.0307 | 0.3817 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0006 | 0.0125 | 0.3901 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.392 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.193 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.193 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.128 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.031 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.967 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.925 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0107 | 0.4267 | 0.6947 | -0.0001 | 0.5304 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0014 | 0.4562 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.3023 | 0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.0993 | 0.0284 | 0.3657 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0223 | 0.3909 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0014 | 0.3956 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3957 | 0.0001 |

### fs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.399 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.175 µs and 1.328 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.086 µs | 0.3711 V | 0.3711 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.599 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.324 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.132 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4963 | 0.0678 | 0.0685 | 0.0659 | 0.2146 | 0.0413 | 0.4676 | 0.7450 | -0.0001 | 0.5252 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0515 | 0.0698 | 0.0501 | 0.2067 | 0.3561 | 0.0556 | 0.6352 | -0.0000 | 0.4031 |
| 1 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0347 | 0.4524 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0132 | 0.1962 | 0.0000 | 0.3995 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0041 | 0.0644 | 0.2558 | 0.2076 |
| 5 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0005 | 0.0087 | 0.3994 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |

### fs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.340 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and 1.299 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.054 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.882 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.761 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.673 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4961 | 0.0712 | 0.0716 | 0.0692 | 0.2137 | 0.1041 | 0.4906 | 0.6863 | -0.0000 | 0.5257 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0013 | 0.5039 | -0.0000 | 0.4029 |
| 1 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0008 | 0.3240 | -0.0000 | 0.3992 |
| 2 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0002 | 0.0887 | 0.1084 | 0.3957 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0167 | 0.3994 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0009 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### fs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.437 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.188 µs and 1.296 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.188 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.198 µs | 0.3974 V | 0.3974 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.705 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.428 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.233 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5251 | 0.0693 | 0.0694 | 0.0673 | 0.2159 | 0.0282 | 0.4676 | 0.8094 | -0.0001 | 0.5356 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0515 | 0.0698 | 0.0501 | 0.2067 | 0.3560 | 0.0636 | 0.6902 | -0.0000 | 0.4032 |
| 1 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0387 | 0.4930 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0151 | 0.2207 | -0.0000 | 0.3995 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0047 | 0.0732 | 0.1511 | 0.3899 |
| 5 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0006 | 0.0099 | 0.3994 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |

### fs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.373 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.040 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.949 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.836 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.747 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5245 | 0.0735 | 0.0733 | 0.0715 | 0.2147 | 0.0474 | 0.4821 | 0.7238 | -0.0001 | 0.5360 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0013 | 0.5030 | -0.0000 | 0.4030 |
| 1 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0008 | 0.3233 | -0.0000 | 0.3992 |
| 2 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0002 | 0.0885 | 0.1113 | 0.3954 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0167 | 0.3994 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0009 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### fs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.472 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.196 µs and 1.279 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.063 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.303 µs | 0.3990 V | 0.3990 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.803 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.524 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.328 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5536 | 0.0708 | 0.0704 | 0.0687 | 0.2172 | 0.0198 | 0.4694 | 0.8734 | -0.0001 | 0.5451 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0515 | 0.0698 | 0.0501 | 0.2067 | 0.3559 | 0.0728 | 0.7443 | -0.0000 | 0.4033 |
| 1 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0430 | 0.5327 | -0.0000 | 0.3996 |
| 2 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0169 | 0.2453 | -0.0000 | 0.3995 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3563 | 0.0053 | 0.0822 | 0.0659 | 0.3984 |
| 5 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0007 | 0.0112 | 0.3993 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0001 | 0.3996 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3564 | 0.0000 | 0.0000 | 0.3996 | 0.0003 |

### fs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.400 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.252 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.045 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.923 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.865 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.808 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5530 | 0.0765 | 0.0759 | 0.0744 | 0.2156 | 0.0077 | 0.4661 | 0.7324 | -0.0001 | 0.5455 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0013 | 0.5088 | -0.0000 | 0.4030 |
| 1 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0009 | 0.3283 | -0.0000 | 0.3992 |
| 2 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0002 | 0.0898 | 0.0918 | 0.3968 |
| 3.125 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0171 | 0.3994 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0009 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.0514 | 0.0698 | 0.0501 | 0.2067 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0002 |

### fs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.393 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.190 µs and 1.325 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 28.783 µs | 0.4000 V | 0.4000 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.788 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.345 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.071 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4950 | 0.0325 | 0.0323 | 0.0317 | 0.2523 | 0.0210 | 0.4734 | 0.7446 | -0.0001 | 0.5313 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0269 | 0.0330 | 0.0263 | 0.2460 | 0.1025 | 0.5148 | 0.6725 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1214 | 0.5165 | 0.6132 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1237 | 0.4966 | 0.5374 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1239 | 0.4724 | 0.4862 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1239 | 0.4296 | 0.4309 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1240 | 0.3190 | 0.3182 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1241 | 0.0698 | 0.0693 | 0.3872 | 0.0007 |
| 80 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1242 | 0.0068 | 0.0063 | 0.4000 | 0.0005 |

### fs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.322 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.145 µs and 1.297 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.145 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.185 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.877 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.692 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.570 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4949 | 0.0350 | 0.0346 | 0.0341 | 0.2516 | 0.1087 | 0.5367 | 0.6888 | -0.0000 | 0.5318 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0013 | 0.5210 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0008 | 0.3244 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0785 | 0.0851 | 0.4009 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0146 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.435 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.203 µs and 1.294 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.203 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 29.112 µs | 0.4000 V | 0.4000 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.891 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.446 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.172 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5232 | 0.0338 | 0.0333 | 0.0329 | 0.2533 | 0.0134 | 0.4751 | 0.8092 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0269 | 0.0330 | 0.0263 | 0.2460 | 0.1015 | 0.5217 | 0.7232 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1212 | 0.5239 | 0.6504 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1237 | 0.5038 | 0.5589 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1238 | 0.4799 | 0.4994 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1239 | 0.4375 | 0.4397 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1240 | 0.3263 | 0.3256 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1241 | 0.0715 | 0.0710 | 0.3440 | 0.0018 |
| 80 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1242 | 0.0068 | 0.0063 | 0.4000 | 0.0005 |

### fs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.360 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.277 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.966 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.777 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.652 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0365 | 0.0359 | 0.0356 | 0.2524 | 0.0318 | 0.4945 | 0.7362 | -0.0000 | 0.5410 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0014 | 0.5647 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.3656 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0910 | 0.0311 | 0.4004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0174 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.472 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.211 µs and 1.277 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.211 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 29.382 µs | 0.4000 V | 0.4000 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.987 µs | 0.1505 V | 0.1505 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.541 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.265 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5514 | 0.0350 | 0.0343 | 0.0341 | 0.2544 | 0.0083 | 0.4777 | 0.8737 | -0.0001 | 0.5491 |
| 0.5 µs | 0.4000 | 0.3342 | 0.0269 | 0.0330 | 0.0263 | 0.2460 | 0.1005 | 0.5275 | 0.7735 | -0.0000 | 0.4147 |
| 1 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1211 | 0.5302 | 0.6871 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1236 | 0.5097 | 0.5795 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1238 | 0.4859 | 0.5116 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1239 | 0.4440 | 0.4472 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1240 | 0.3324 | 0.3317 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1241 | 0.0729 | 0.0724 | 0.2947 | 0.0106 |
| 80 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1242 | 0.0068 | 0.0063 | 0.4000 | 0.0005 |

### fs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.394 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.163 µs and 1.250 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.163 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.242 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.011 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.848 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.724 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5505 | 0.0388 | 0.0380 | 0.0378 | 0.2532 | -0.0185 | 0.4691 | 0.7636 | -0.0001 | 0.5494 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0014 | 0.5536 | -0.0000 | 0.4146 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.3552 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0876 | 0.0408 | 0.4005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0166 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### hbt_bcs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.406 V; pin minimum 0.599 V, maximum 1.079 V; `cmp` crosses half-rail at 0.147 µs and 1.337 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.147 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.889 µs | 0.0005 V | 0.0005 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.415 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.256 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4928 | 0.1565 | 0.1623 | 0.1509 | 0.1715 | 0.1022 | 0.4544 | 0.7450 | -0.0002 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0362 | 0.5857 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0247 | 0.4176 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0112 | 0.1988 | 0.0009 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0039 | 0.0703 | 0.3608 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0006 | 0.0098 | 0.3959 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### hbt_bcs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.361 V; pin minimum 0.597 V, maximum 1.079 V; `cmp` crosses half-rail at 0.164 µs and 1.309 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.935 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.867 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.828 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.801 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4966 | 0.1639 | 0.1684 | 0.1581 | 0.1697 | 0.0480 | 0.4107 | 0.6426 | -0.0001 | 0.5015 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0014 | 0.4340 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2882 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.0980 | 0.2325 | 0.0226 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0197 | 0.3962 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0013 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### hbt_bcs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.443 V; pin minimum 0.599 V, maximum 1.199 V; `cmp` crosses half-rail at 0.162 µs and 1.301 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.069 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.162 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.004 µs | 0.2176 V | 0.2176 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.728 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.524 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.364 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5254 | 0.1597 | 0.1630 | 0.1538 | 0.1734 | 0.0618 | 0.4486 | 0.8095 | -0.0002 | 0.5133 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0400 | 0.6385 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0272 | 0.4558 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0125 | 0.2208 | 0.0004 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0044 | 0.0802 | 0.3158 | 0.0007 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0006 | 0.0112 | 0.3957 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### hbt_bcs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.597 V, maximum 1.199 V; `cmp` crosses half-rail at 0.175 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.940 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.869 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.825 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.797 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5263 | 0.1695 | 0.1715 | 0.1633 | 0.1710 | 0.0232 | 0.4251 | 0.6682 | -0.0001 | 0.5127 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0015 | 0.4398 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2928 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.0994 | 0.2002 | 0.1491 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0202 | 0.3962 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0014 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### hbt_bcs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.477 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and 1.284 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.108 µs | 0.3777 V | 0.3777 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.830 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.461 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5555 | 0.1624 | 0.1640 | 0.1564 | 0.1751 | 0.0426 | 0.4486 | 0.8735 | -0.0002 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0437 | 0.6888 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0297 | 0.4922 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0138 | 0.2417 | 0.0002 | 0.3967 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0050 | 0.0895 | 0.1490 | 0.3303 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0007 | 0.0126 | 0.3955 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### hbt_bcs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.184 µs and 1.260 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.943 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.872 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.826 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.800 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5560 | 0.1751 | 0.1752 | 0.1686 | 0.1723 | 0.0067 | 0.4302 | 0.6914 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0015 | 0.4444 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2963 | 0.0000 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.1006 | 0.1768 | 0.2304 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0206 | 0.3961 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0014 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### hbt_bcs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.400 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and 1.331 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.800 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.423 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.185 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.014 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4974 | 0.0896 | 0.0910 | 0.0873 | 0.2322 | 0.0496 | 0.4597 | 0.7448 | -0.0001 | 0.5140 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0545 | 0.6095 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0342 | 0.4344 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0132 | 0.1903 | 0.0002 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0041 | 0.0615 | 0.3971 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0005 | 0.0082 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### hbt_bcs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.347 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and 1.304 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.869 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.677 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.603 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4971 | 0.0935 | 0.0946 | 0.0912 | 0.2311 | 0.0896 | 0.4826 | 0.6847 | -0.0001 | 0.5144 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4875 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3150 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0915 | 0.3880 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0155 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### hbt_bcs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.437 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.298 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.916 µs | 0.0007 V | 0.0007 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.290 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.118 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5261 | 0.0914 | 0.0920 | 0.0891 | 0.2336 | 0.0298 | 0.4570 | 0.8095 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3807 | 0.0624 | 0.6639 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0384 | 0.4746 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0151 | 0.2146 | 0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0047 | 0.0706 | 0.3949 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0006 | 0.0094 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### hbt_bcs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.379 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.859 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.749 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.678 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0969 | 0.0942 | 0.2322 | 0.0272 | 0.4603 | 0.7063 | -0.0001 | 0.5245 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4884 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3157 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0920 | 0.3876 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0155 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### hbt_bcs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.472 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.281 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.025 µs | 0.2901 V | 0.2901 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.632 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.388 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.213 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5546 | 0.0933 | 0.0932 | 0.0908 | 0.2350 | 0.0191 | 0.4580 | 0.8740 | -0.0001 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0554 | 0.2230 | 0.3807 | 0.0715 | 0.7179 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0427 | 0.5143 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0170 | 0.2393 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0053 | 0.0797 | 0.3140 | 0.0423 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0007 | 0.0107 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### hbt_bcs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.405 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.860 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.778 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.728 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.717 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5542 | 0.1007 | 0.1003 | 0.0983 | 0.2331 | -0.0094 | 0.4491 | 0.7218 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4924 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3192 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0934 | 0.3861 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0158 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### hbt_bcs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.394 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.173 µs and 1.329 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.392 µs | 0.4004 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.566 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.200 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.958 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4956 | 0.0529 | 0.0532 | 0.0518 | 0.2702 | 0.0257 | 0.4623 | 0.7442 | -0.0001 | 0.5189 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0291 | 0.0571 | 0.0285 | 0.2625 | 0.3807 | 0.2076 | 0.6581 | -0.0000 | 0.4058 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.0997 | 0.4970 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0244 | 0.2273 | -0.0001 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0069 | 0.0747 | 0.1288 | 0.4005 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0009 | 0.0104 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### hbt_bcs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.331 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and 1.302 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.034 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.779 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.618 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.509 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4954 | 0.0558 | 0.0559 | 0.0546 | 0.2695 | 0.0695 | 0.4962 | 0.6872 | -0.0000 | 0.5192 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0016 | 0.5224 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0010 | 0.3328 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0849 | 0.2438 | 0.3948 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0145 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### hbt_bcs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.434 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.186 µs and 1.296 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.540 µs | 0.4002 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.674 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.304 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.060 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0544 | 0.0542 | 0.0532 | 0.2715 | 0.0142 | 0.4620 | 0.8091 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0291 | 0.0571 | 0.0285 | 0.2625 | 0.3806 | 0.2465 | 0.7146 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.1308 | 0.5466 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0297 | 0.2642 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0082 | 0.0881 | 0.0568 | 0.4003 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0011 | 0.0124 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### hbt_bcs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.042 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.863 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.702 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.592 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5233 | 0.0582 | 0.0578 | 0.0570 | 0.2704 | -0.0025 | 0.4611 | 0.7343 | -0.0000 | 0.5284 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0017 | 0.5310 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.3408 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0867 | 0.2125 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0149 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### hbt_bcs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.470 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.194 µs and 1.279 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.194 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.681 µs | 0.4001 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.400 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0560 | 0.0555 | 0.0548 | 0.2726 | 0.0075 | 0.4637 | 0.8738 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0292 | 0.0571 | 0.0286 | 0.2625 | 0.3806 | 0.2848 | 0.7697 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.1630 | 0.5949 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0360 | 0.3025 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0097 | 0.1028 | 0.0222 | 0.4001 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0013 | 0.0145 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### hbt_bcs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.403 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.167 µs and 1.252 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.039 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.839 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.762 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.662 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5514 | 0.0616 | 0.0610 | 0.0604 | 0.2712 | -0.0436 | 0.4457 | 0.7425 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0017 | 0.5332 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.3428 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0871 | 0.2050 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0151 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### hbt_wcs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.406 V; pin minimum 0.599 V, maximum 1.079 V; `cmp` crosses half-rail at 0.147 µs and 1.337 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.147 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.889 µs | 0.0005 V | 0.0005 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.415 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.256 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4928 | 0.1565 | 0.1623 | 0.1509 | 0.1715 | 0.1022 | 0.4544 | 0.7450 | -0.0002 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0362 | 0.5857 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0247 | 0.4176 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0112 | 0.1988 | 0.0009 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0039 | 0.0703 | 0.3608 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0006 | 0.0098 | 0.3959 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### hbt_wcs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.361 V; pin minimum 0.597 V, maximum 1.079 V; `cmp` crosses half-rail at 0.164 µs and 1.309 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.935 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.867 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.828 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.801 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4966 | 0.1639 | 0.1684 | 0.1581 | 0.1697 | 0.0480 | 0.4107 | 0.6426 | -0.0001 | 0.5015 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0014 | 0.4340 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2882 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.0980 | 0.2325 | 0.0226 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0197 | 0.3962 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0013 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### hbt_wcs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.443 V; pin minimum 0.599 V, maximum 1.199 V; `cmp` crosses half-rail at 0.162 µs and 1.301 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.069 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.162 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.004 µs | 0.2176 V | 0.2176 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.728 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.524 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.364 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5254 | 0.1597 | 0.1630 | 0.1538 | 0.1734 | 0.0618 | 0.4486 | 0.8095 | -0.0002 | 0.5133 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0400 | 0.6385 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0272 | 0.4558 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0125 | 0.2208 | 0.0004 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0044 | 0.0802 | 0.3158 | 0.0007 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0006 | 0.0112 | 0.3957 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### hbt_wcs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.597 V, maximum 1.199 V; `cmp` crosses half-rail at 0.175 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.940 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.869 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.825 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.797 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5263 | 0.1695 | 0.1715 | 0.1633 | 0.1710 | 0.0232 | 0.4251 | 0.6682 | -0.0001 | 0.5127 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0015 | 0.4398 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2928 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.0994 | 0.2002 | 0.1491 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0202 | 0.3962 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0014 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### hbt_wcs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.477 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and 1.284 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.108 µs | 0.3777 V | 0.3777 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.830 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.461 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5555 | 0.1624 | 0.1640 | 0.1564 | 0.1751 | 0.0426 | 0.4486 | 0.8735 | -0.0002 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0437 | 0.6888 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0297 | 0.4922 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0138 | 0.2417 | 0.0002 | 0.3967 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0050 | 0.0895 | 0.1490 | 0.3303 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0007 | 0.0126 | 0.3955 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### hbt_wcs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.184 µs and 1.260 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.943 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.872 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.826 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.800 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5560 | 0.1751 | 0.1752 | 0.1686 | 0.1723 | 0.0067 | 0.4302 | 0.6914 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0015 | 0.4444 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2963 | 0.0000 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.1006 | 0.1768 | 0.2304 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0206 | 0.3961 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0014 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### hbt_wcs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.400 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and 1.331 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.800 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.423 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.185 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.014 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4974 | 0.0896 | 0.0910 | 0.0873 | 0.2322 | 0.0496 | 0.4597 | 0.7448 | -0.0001 | 0.5140 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0545 | 0.6095 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0342 | 0.4344 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0132 | 0.1903 | 0.0002 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0041 | 0.0615 | 0.3971 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0005 | 0.0082 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### hbt_wcs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.347 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and 1.304 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.869 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.677 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.603 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4971 | 0.0935 | 0.0946 | 0.0912 | 0.2311 | 0.0896 | 0.4826 | 0.6847 | -0.0001 | 0.5144 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4875 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3150 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0915 | 0.3880 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0155 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### hbt_wcs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.437 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.298 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.916 µs | 0.0007 V | 0.0007 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.290 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.118 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5261 | 0.0914 | 0.0920 | 0.0891 | 0.2336 | 0.0298 | 0.4570 | 0.8095 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3807 | 0.0624 | 0.6639 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0384 | 0.4746 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0151 | 0.2146 | 0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0047 | 0.0706 | 0.3949 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0006 | 0.0094 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### hbt_wcs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.379 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.859 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.749 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.678 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0969 | 0.0942 | 0.2322 | 0.0272 | 0.4603 | 0.7063 | -0.0001 | 0.5245 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4884 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3157 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0920 | 0.3876 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0155 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### hbt_wcs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.472 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.281 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.025 µs | 0.2901 V | 0.2901 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.632 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.388 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.213 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5546 | 0.0933 | 0.0932 | 0.0908 | 0.2350 | 0.0191 | 0.4580 | 0.8740 | -0.0001 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0554 | 0.2230 | 0.3807 | 0.0715 | 0.7179 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0427 | 0.5143 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0170 | 0.2393 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0053 | 0.0797 | 0.3140 | 0.0423 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0007 | 0.0107 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### hbt_wcs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.405 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.860 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.778 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.728 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.717 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5542 | 0.1007 | 0.1003 | 0.0983 | 0.2331 | -0.0094 | 0.4491 | 0.7218 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4924 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3192 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0934 | 0.3861 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0158 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### hbt_wcs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.394 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.173 µs and 1.329 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.392 µs | 0.4004 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.566 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.200 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.958 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4956 | 0.0529 | 0.0532 | 0.0518 | 0.2702 | 0.0257 | 0.4623 | 0.7442 | -0.0001 | 0.5189 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0291 | 0.0571 | 0.0285 | 0.2625 | 0.3807 | 0.2076 | 0.6581 | -0.0000 | 0.4058 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.0997 | 0.4970 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0244 | 0.2273 | -0.0001 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0069 | 0.0747 | 0.1288 | 0.4005 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0009 | 0.0104 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### hbt_wcs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.331 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and 1.302 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.034 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.779 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.618 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.509 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4954 | 0.0558 | 0.0559 | 0.0546 | 0.2695 | 0.0695 | 0.4962 | 0.6872 | -0.0000 | 0.5192 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0016 | 0.5224 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0010 | 0.3328 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0849 | 0.2438 | 0.3948 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0145 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### hbt_wcs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.434 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.186 µs and 1.296 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.540 µs | 0.4002 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.674 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.304 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.060 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0544 | 0.0542 | 0.0532 | 0.2715 | 0.0142 | 0.4620 | 0.8091 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0291 | 0.0571 | 0.0285 | 0.2625 | 0.3806 | 0.2465 | 0.7146 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.1308 | 0.5466 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0297 | 0.2642 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0082 | 0.0881 | 0.0568 | 0.4003 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0011 | 0.0124 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### hbt_wcs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.042 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.863 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.702 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.592 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5233 | 0.0582 | 0.0578 | 0.0570 | 0.2704 | -0.0025 | 0.4611 | 0.7343 | -0.0000 | 0.5284 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0017 | 0.5310 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.3408 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0867 | 0.2125 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0149 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### hbt_wcs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.470 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.194 µs and 1.279 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.194 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.681 µs | 0.4001 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.400 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0560 | 0.0555 | 0.0548 | 0.2726 | 0.0075 | 0.4637 | 0.8738 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0292 | 0.0571 | 0.0286 | 0.2625 | 0.3806 | 0.2848 | 0.7697 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.1630 | 0.5949 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0360 | 0.3025 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0097 | 0.1028 | 0.0222 | 0.4001 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0013 | 0.0145 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### hbt_wcs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.403 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.167 µs and 1.252 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.039 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.839 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.762 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.662 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5514 | 0.0616 | 0.0610 | 0.0604 | 0.2712 | -0.0436 | 0.4457 | 0.7425 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0017 | 0.5332 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.3428 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0871 | 0.2050 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0151 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.345 V; pin minimum 0.599 V, maximum 1.079 V; `cmp` crosses half-rail at 0.140 µs and 1.327 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.140 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.405 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.172 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.001 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.868 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4763 | 0.1504 | 0.1578 | 0.1445 | 0.1759 | 0.1314 | 0.4669 | 0.7432 | -0.0002 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0383 | 0.5547 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0241 | 0.3671 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0088 | 0.1408 | 0.0077 | 0.3960 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0022 | 0.0361 | 0.3900 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0002 | 0.0034 | 0.3967 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.301 V; pin minimum 0.597 V, maximum 1.079 V; `cmp` crosses half-rail at 0.154 µs and 1.302 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.013 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.154 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.625 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.566 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.533 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.510 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4835 | 0.1574 | 0.1633 | 0.1512 | 0.1742 | 0.0681 | 0.3940 | 0.6402 | -0.0001 | 0.5015 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0015 | 0.4088 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.2422 | 0.0003 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0599 | 0.3846 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0082 | 0.3974 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0004 | 0.3980 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |

### res_bcs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.378 V; pin minimum 0.599 V, maximum 1.199 V; `cmp` crosses half-rail at 0.156 µs and 1.294 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.501 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.265 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.092 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.957 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5097 | 0.1538 | 0.1583 | 0.1476 | 0.1778 | 0.0772 | 0.4562 | 0.8073 | -0.0002 | 0.5132 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0424 | 0.6059 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0266 | 0.4021 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0099 | 0.1580 | 0.0039 | 0.3964 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0025 | 0.0414 | 0.3879 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0003 | 0.0038 | 0.3966 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.318 V; pin minimum 0.597 V, maximum 1.199 V; `cmp` crosses half-rail at 0.164 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.628 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.567 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.528 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.503 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5110 | 0.1626 | 0.1658 | 0.1561 | 0.1755 | 0.0374 | 0.4241 | 0.6650 | -0.0001 | 0.5126 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0015 | 0.4149 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.2469 | 0.0003 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0615 | 0.3836 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0085 | 0.3974 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0004 | 0.3980 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |

### res_bcs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.408 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.165 µs and 1.277 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.586 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.349 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.174 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.037 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.1564 | 0.1590 | 0.1500 | 0.1796 | 0.0530 | 0.4545 | 0.8712 | -0.0002 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0465 | 0.6543 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0290 | 0.4349 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0109 | 0.1744 | 0.0021 | 0.3965 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0029 | 0.0467 | 0.3853 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0003 | 0.0043 | 0.3966 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.317 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.629 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.568 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.527 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.503 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1689 | 0.1610 | 0.1768 | 0.0165 | 0.4320 | 0.6869 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0015 | 0.4192 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.2501 | 0.0002 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0627 | 0.3828 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0086 | 0.3974 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0004 | 0.3980 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3980 | 0.0001 |

### res_bcs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.331 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.156 µs and 1.322 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.367 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.029 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.822 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.674 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4846 | 0.0854 | 0.0874 | 0.0831 | 0.2354 | 0.0670 | 0.4716 | 0.7430 | -0.0001 | 0.5140 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0599 | 0.5829 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0337 | 0.3853 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0100 | 0.1323 | 0.0077 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0023 | 0.0320 | 0.3994 | 0.0005 |
| 5 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0002 | 0.0028 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_bcs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.275 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.143 µs and 1.298 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.009 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.143 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.574 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.495 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.410 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.347 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4844 | 0.0891 | 0.0907 | 0.0867 | 0.2343 | 0.1309 | 0.4941 | 0.6850 | -0.0001 | 0.5144 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0016 | 0.4580 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0009 | 0.2558 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0002 | 0.0502 | 0.3989 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0062 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0002 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### res_bcs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.367 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and 1.291 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.463 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.117 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.908 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.759 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5109 | 0.0871 | 0.0881 | 0.0846 | 0.2367 | 0.0388 | 0.4641 | 0.8074 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0693 | 0.6358 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0379 | 0.4229 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0115 | 0.1502 | 0.0025 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0027 | 0.0368 | 0.3992 | 0.0005 |
| 5 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0002 | 0.0033 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_bcs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.305 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.153 µs and 1.267 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.011 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.153 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.563 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.490 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.468 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.408 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5104 | 0.0917 | 0.0924 | 0.0892 | 0.2353 | 0.0555 | 0.4758 | 0.7049 | -0.0001 | 0.5246 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0016 | 0.4584 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0009 | 0.2560 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0002 | 0.0502 | 0.3989 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0062 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0002 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### res_bcs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.400 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.554 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.199 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.987 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.837 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5372 | 0.0888 | 0.0890 | 0.0862 | 0.2381 | 0.0256 | 0.4639 | 0.8717 | -0.0001 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0805 | 0.6880 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0423 | 0.4594 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0130 | 0.1685 | 0.0008 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0031 | 0.0418 | 0.3990 | 0.0005 |
| 5 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0003 | 0.0037 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3033 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.3799 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_bcs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.331 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.159 µs and 1.251 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.012 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.563 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.491 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.447 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.438 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5367 | 0.0950 | 0.0949 | 0.0923 | 0.2363 | 0.0092 | 0.4584 | 0.7187 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0016 | 0.4627 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0009 | 0.2597 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0002 | 0.0511 | 0.3989 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0063 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0002 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0545 | 0.0921 | 0.0530 | 0.2264 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### res_bcs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.319 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and 1.320 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.963 µs | 0.0866 V | 0.0866 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.171 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.848 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.637 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4830 | 0.0497 | 0.0502 | 0.0485 | 0.2726 | 0.0366 | 0.4717 | 0.7425 | -0.0001 | 0.5188 |
| 0.5 µs | 0.4000 | 0.3037 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3795 | 0.2359 | 0.6429 | -0.0000 | 0.4058 |
| 1 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.1111 | 0.4650 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0199 | 0.1717 | -0.0003 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0045 | 0.0444 | 0.3959 | 0.0010 |
| 5 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0004 | 0.0041 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.253 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.142 µs and 1.295 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.008 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.142 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.732 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.508 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.365 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.271 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4829 | 0.0526 | 0.0528 | 0.0513 | 0.2718 | 0.1175 | 0.5304 | 0.6881 | -0.0000 | 0.5193 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0017 | 0.4920 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0009 | 0.2657 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0497 | 0.3998 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.358 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.289 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.090 µs | 0.3745 V | 0.3745 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.258 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.932 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.720 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5089 | 0.0511 | 0.0511 | 0.0498 | 0.2738 | 0.0199 | 0.4681 | 0.8070 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0278 | 0.0559 | 0.0271 | 0.2651 | 0.3795 | 0.2745 | 0.6973 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.1432 | 0.5122 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0242 | 0.2018 | -0.0002 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0054 | 0.0526 | 0.3281 | 0.2528 |
| 5 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0005 | 0.0048 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.288 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.154 µs and 1.264 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.009 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.154 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.733 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.578 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.437 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.340 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5084 | 0.0543 | 0.0541 | 0.0531 | 0.2728 | 0.0294 | 0.4818 | 0.7349 | -0.0000 | 0.5284 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0017 | 0.4986 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0009 | 0.2716 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0511 | 0.3997 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0058 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.393 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.186 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.212 µs | 0.4003 V | 0.4003 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.340 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.009 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.797 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5350 | 0.0523 | 0.0520 | 0.0511 | 0.2749 | 0.0121 | 0.4693 | 0.8716 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0278 | 0.0559 | 0.0271 | 0.2651 | 0.3794 | 0.3129 | 0.7509 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.1755 | 0.5585 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0295 | 0.2344 | -0.0001 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0063 | 0.0616 | 0.2293 | 0.3972 |
| 5 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0006 | 0.0057 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.319 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.010 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.731 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.552 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.484 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.398 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0227 | 0.4566 | 0.7403 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0018 | 0.5020 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0010 | 0.2747 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0518 | 0.3997 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0059 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_wcs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.458 V; pin minimum 0.599 V, maximum 1.079 V; `cmp` crosses half-rail at 0.153 µs and 1.346 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.103 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.153 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.416 µs | 0.3947 V | 0.3947 V | 0.0003 V | 9.90 ns |
| 0.45 V | 3.101 µs | 0.4301 V | 0.4301 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.866 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.681 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5065 | 0.1618 | 0.1664 | 0.1565 | 0.1675 | 0.0828 | 0.4462 | 0.7465 | -0.0002 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0340 | 0.6097 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0248 | 0.4594 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0131 | 0.2534 | 0.0001 | 0.3967 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0057 | 0.1134 | 0.0262 | 0.3935 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0011 | 0.0222 | 0.3938 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.411 V; pin minimum 0.598 V, maximum 1.079 V; `cmp` crosses half-rail at 0.175 µs and 1.315 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.059 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.272 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.195 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.150 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.118 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5088 | 0.1699 | 0.1732 | 0.1642 | 0.1657 | 0.0336 | 0.4156 | 0.6445 | -0.0001 | 0.5015 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0014 | 0.4537 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.3252 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.1369 | 0.0144 | 0.3904 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0389 | 0.3928 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0037 | 0.3978 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.497 V; pin minimum 0.599 V, maximum 1.199 V; `cmp` crosses half-rail at 0.167 µs and 1.309 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.118 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.555 µs | 0.3957 V | 0.3957 V | 0.0003 V | 9.90 ns |
| 0.45 V | 3.236 µs | 0.4441 V | 0.4441 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.998 µs | 0.1791 V | 0.1791 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.810 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5399 | 0.1650 | 0.1675 | 0.1595 | 0.1694 | 0.0509 | 0.4433 | 0.8111 | -0.0002 | 0.5133 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0375 | 0.6639 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0272 | 0.5006 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0145 | 0.2789 | 0.0001 | 0.3967 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0065 | 0.1275 | 0.0135 | 0.3953 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0013 | 0.0254 | 0.3931 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0004 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.431 V; pin minimum 0.598 V, maximum 1.199 V; `cmp` crosses half-rail at 0.187 µs and 1.281 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.187 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.280 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.200 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.151 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.119 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5407 | 0.1759 | 0.1770 | 0.1699 | 0.1670 | 0.0134 | 0.4244 | 0.6709 | -0.0001 | 0.5126 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0014 | 0.4596 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.3299 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.1398 | 0.0127 | 0.3908 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0399 | 0.3925 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0038 | 0.3978 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.535 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.176 µs and 1.291 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.132 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.176 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.679 µs | 0.3961 V | 0.3961 V | 0.0003 V | 9.90 ns |
| 0.45 V | 3.358 µs | 0.4461 V | 0.4461 V | 0.0002 V | 9.90 ns |
| 0.50 V | 3.117 µs | 0.4893 V | 0.4893 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.927 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5719 | 0.1680 | 0.1688 | 0.1622 | 0.1712 | 0.0342 | 0.4440 | 0.8752 | -0.0002 | 0.5234 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0410 | 0.7158 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0296 | 0.5400 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0158 | 0.3028 | 0.0000 | 0.3967 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0072 | 0.1410 | 0.0077 | 0.3959 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0014 | 0.0286 | 0.3923 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0004 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.431 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.285 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.204 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.153 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.124 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1821 | 0.1814 | 0.1759 | 0.1682 | -0.0002 | 0.4284 | 0.6953 | -0.0001 | 0.5229 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0014 | 0.4640 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.3334 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.1419 | 0.0116 | 0.3910 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0406 | 0.3923 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0038 | 0.3977 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.454 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.171 µs and 1.341 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.087 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.273 µs | 0.3997 V | 0.3997 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.852 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.582 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.385 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5095 | 0.0934 | 0.0944 | 0.0912 | 0.2294 | 0.0387 | 0.4523 | 0.7462 | -0.0001 | 0.5141 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3814 | 0.0497 | 0.6306 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0339 | 0.4749 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0160 | 0.2488 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0061 | 0.0999 | 0.1030 | 0.3991 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0011 | 0.0186 | 0.3997 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0002 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_wcs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.405 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.156 µs and 1.310 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.191 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.082 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.969 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.883 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5091 | 0.0977 | 0.0984 | 0.0955 | 0.2282 | 0.0575 | 0.4661 | 0.6846 | -0.0001 | 0.5144 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0014 | 0.5109 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0010 | 0.3619 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.1288 | 0.0183 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0319 | 0.3996 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0027 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### res_wcs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.493 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.184 µs and 1.305 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.098 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.412 µs | 0.3999 V | 0.3999 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.983 µs | 0.0897 V | 0.0897 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.709 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.510 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5403 | 0.0954 | 0.0956 | 0.0932 | 0.2309 | 0.0232 | 0.4518 | 0.8111 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0589 | 0.0961 | 0.0575 | 0.2200 | 0.3814 | 0.0565 | 0.6866 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0379 | 0.5178 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0181 | 0.2783 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0069 | 0.1139 | 0.0305 | 0.3998 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0013 | 0.0213 | 0.3996 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0002 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_wcs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.437 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.181 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.087 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.053 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.971 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5398 | 0.1015 | 0.1014 | 0.0992 | 0.2293 | 0.0073 | 0.4501 | 0.7075 | -0.0001 | 0.5245 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0014 | 0.5118 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0010 | 0.3627 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.1293 | 0.0177 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0320 | 0.3996 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0027 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### res_wcs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.531 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.193 µs and 1.288 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.111 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.193 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.541 µs | 0.3999 V | 0.3999 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.105 µs | 0.4478 V | 0.4478 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.827 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.625 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5711 | 0.0976 | 0.0972 | 0.0952 | 0.2322 | 0.0139 | 0.4533 | 0.8758 | -0.0001 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0589 | 0.0961 | 0.0575 | 0.2200 | 0.3814 | 0.0640 | 0.7419 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0421 | 0.5602 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0202 | 0.3069 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0078 | 0.1280 | 0.0109 | 0.3999 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0014 | 0.0242 | 0.3996 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0003 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3815 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_wcs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.462 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.183 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.092 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.034 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.022 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5707 | 0.1065 | 0.1059 | 0.1042 | 0.2303 | -0.0220 | 0.4430 | 0.7243 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0014 | 0.5156 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0010 | 0.3659 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.1310 | 0.0155 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0325 | 0.3996 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0027 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### res_wcs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.452 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.181 µs and 1.338 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.079 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.181 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.861 µs | 0.4000 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.995 µs | 0.1806 V | 0.1806 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.583 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.308 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0559 | 0.0560 | 0.0548 | 0.2682 | 0.0190 | 0.4562 | 0.7456 | -0.0001 | 0.5188 |
| 0.5 µs | 0.4000 | 0.3040 | 0.0305 | 0.0583 | 0.0299 | 0.2601 | 0.3815 | 0.1808 | 0.6708 | -0.0000 | 0.4057 |
| 1 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0880 | 0.5246 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0282 | 0.2817 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0096 | 0.1128 | 0.0131 | 0.4001 |
| 5 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0017 | 0.0217 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0002 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_wcs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.397 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.155 µs and 1.308 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.155 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.358 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.072 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.890 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.768 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5072 | 0.0590 | 0.0590 | 0.0579 | 0.2673 | 0.0337 | 0.4714 | 0.6866 | -0.0000 | 0.5193 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.4000 | 0.0016 | 0.5452 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0011 | 0.3842 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0004 | 0.1245 | 0.0132 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0001 | 0.0301 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_wcs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.492 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.194 µs and 1.303 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.090 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.194 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.030 µs | 0.4000 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 3.124 µs | 0.4473 V | 0.4473 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.708 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.430 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0577 | 0.0574 | 0.0566 | 0.2694 | 0.0096 | 0.4571 | 0.8106 | -0.0001 | 0.5281 |
| 0.5 µs | 0.4000 | 0.3041 | 0.0305 | 0.0583 | 0.0299 | 0.2601 | 0.3815 | 0.2197 | 0.7285 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.1164 | 0.5757 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0341 | 0.3225 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0113 | 0.1314 | 0.0034 | 0.4000 |
| 5 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0020 | 0.0256 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0003 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_wcs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.433 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.273 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.374 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.170 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.989 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.865 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5373 | 0.0621 | 0.0617 | 0.0610 | 0.2682 | -0.0249 | 0.4485 | 0.7338 | -0.0000 | 0.5284 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0297 | 0.2601 | 0.4000 | 0.0016 | 0.5558 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0011 | 0.3935 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0004 | 0.1291 | 0.0090 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0001 | 0.0313 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0024 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_wcs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.531 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.203 µs and 1.286 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.101 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.203 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.193 µs | 0.4000 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 3.245 µs | 0.4505 V | 0.4506 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.824 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.545 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0597 | 0.0591 | 0.0585 | 0.2706 | 0.0036 | 0.4592 | 0.8755 | -0.0001 | 0.5365 |
| 0.5 µs | 0.4000 | 0.3043 | 0.0306 | 0.0583 | 0.0300 | 0.2601 | 0.3814 | 0.2584 | 0.7854 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3818 | 0.1482 | 0.6262 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0407 | 0.3629 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0133 | 0.1514 | 0.0005 | 0.4000 |
| 5 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0024 | 0.0298 | 0.3999 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0003 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0302 | 0.0583 | 0.0296 | 0.2601 | 0.3819 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_wcs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.465 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.369 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.150 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.063 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.949 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5677 | 0.0668 | 0.0661 | 0.0656 | 0.2691 | -0.0580 | 0.4388 | 0.7443 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3036 | 0.0303 | 0.0583 | 0.0297 | 0.2601 | 0.4000 | 0.0016 | 0.5570 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0011 | 0.3946 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0004 | 0.1296 | 0.0086 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0001 | 0.0314 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0024 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0301 | 0.0584 | 0.0296 | 0.2601 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### sf_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.407 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.142 µs and 1.341 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.141 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.685 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.443 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.263 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.121 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4982 | 0.1783 | 0.1873 | 0.1720 | 0.1896 | 0.1353 | 0.4565 | 0.7448 | -0.0002 | 0.4940 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0428 | 0.5854 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0290 | 0.4191 | -0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0133 | 0.2044 | 0.0018 | 0.3988 |
| 3.125 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0045 | 0.0713 | 0.3855 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0007 | 0.0100 | 0.3982 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.361 V; pin minimum 0.599 V, maximum 1.079 V; `cmp` crosses half-rail at 0.153 µs and 1.315 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.153 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.760 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.714 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.684 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.675 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5002 | 0.1863 | 0.1939 | 0.1797 | 0.1874 | 0.0542 | 0.4190 | 0.6359 | -0.0001 | 0.4941 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0016 | 0.4219 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0010 | 0.2815 | 0.0002 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0004 | 0.0957 | 0.3761 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0183 | 0.3984 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0013 | 0.3991 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |

### sf_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.443 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.157 µs and 1.304 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.069 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.157 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.804 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.558 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.375 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.231 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.1826 | 0.1881 | 0.1760 | 0.1917 | 0.0683 | 0.4431 | 0.8095 | -0.0002 | 0.5045 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0477 | 0.6389 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0321 | 0.4579 | -0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0149 | 0.2265 | 0.0008 | 0.3988 |
| 3.125 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0052 | 0.0818 | 0.3783 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0008 | 0.0115 | 0.3981 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.366 V; pin minimum 0.599 V, maximum 1.199 V; `cmp` crosses half-rail at 0.164 µs and 1.280 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.767 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.718 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.686 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.667 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5301 | 0.1940 | 0.1979 | 0.1870 | 0.1888 | 0.0204 | 0.4268 | 0.6630 | -0.0001 | 0.5047 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0016 | 0.4281 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.2864 | 0.0002 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0004 | 0.0984 | 0.3732 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0188 | 0.3984 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0013 | 0.3991 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |

### sf_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.477 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.286 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.077 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.911 µs | 0.0006 V | 0.0006 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.661 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.476 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.329 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5593 | 0.1867 | 0.1896 | 0.1798 | 0.1935 | 0.0412 | 0.4415 | 0.8740 | -0.0002 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0525 | 0.6898 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0351 | 0.4948 | -0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0163 | 0.2473 | 0.0004 | 0.3989 |
| 3.125 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0059 | 0.0922 | 0.3657 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0009 | 0.0130 | 0.3980 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.771 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.722 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.687 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.667 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0021 | 0.4291 | 0.6873 | -0.0001 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0016 | 0.4327 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.2898 | 0.0001 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0004 | 0.1003 | 0.3708 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0192 | 0.3984 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0014 | 0.3991 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |

### sf_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.399 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.152 µs and 1.335 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.152 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.649 µs | 0.0007 V | 0.0007 V | 0.0007 V | 9.90 ns |
| 0.45 V | 2.281 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.062 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.906 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4987 | 0.1123 | 0.1151 | 0.1097 | 0.2505 | 0.0640 | 0.4547 | 0.7443 | -0.0001 | 0.5030 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0798 | 0.6068 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0458 | 0.4376 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0174 | 0.2006 | 0.0005 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0052 | 0.0651 | 0.3991 | 0.0007 |
| 5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0007 | 0.0090 | 0.3999 | 0.0007 |
| 10 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0001 | 0.4000 | 0.0007 |
| 30 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0000 | 0.4000 | 0.0007 |
| 80 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0000 | 0.4000 | 0.0007 |

### sf_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.352 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.309 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.694 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.669 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.599 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.535 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4983 | 0.1169 | 0.1193 | 0.1143 | 0.2491 | 0.0725 | 0.4638 | 0.6764 | -0.0001 | 0.5034 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0017 | 0.4659 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0011 | 0.3013 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0003 | 0.0825 | 0.3984 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0001 | 0.0143 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### sf_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.436 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.300 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.778 µs | 0.0007 V | 0.0007 V | 0.0007 V | 9.90 ns |
| 0.45 V | 2.391 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.169 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.010 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5273 | 0.1148 | 0.1162 | 0.1121 | 0.2521 | 0.0308 | 0.4473 | 0.8092 | -0.0001 | 0.5129 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0512 | 0.2400 | 0.3912 | 0.0982 | 0.6634 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0526 | 0.4805 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0201 | 0.2276 | 0.0001 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0061 | 0.0755 | 0.3984 | 0.0007 |
| 5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0008 | 0.0104 | 0.3999 | 0.0007 |
| 10 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0001 | 0.4000 | 0.0007 |
| 30 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0000 | 0.4000 | 0.0007 |
| 80 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0000 | 0.4000 | 0.0007 |

### sf_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.383 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.157 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.157 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.697 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.642 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.616 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.606 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5269 | 0.1216 | 0.1226 | 0.1189 | 0.2502 | 0.0067 | 0.4428 | 0.6942 | -0.0001 | 0.5134 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0017 | 0.4718 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0011 | 0.3064 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0003 | 0.0847 | 0.3982 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0001 | 0.0147 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### sf_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.471 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.174 µs and 1.283 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.065 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.174 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.901 µs | 0.0008 V | 0.0008 V | 0.0007 V | 9.90 ns |
| 0.45 V | 2.495 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.269 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.107 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5560 | 0.1176 | 0.1179 | 0.1148 | 0.2536 | 0.0167 | 0.4475 | 0.8741 | -0.0001 | 0.5221 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0512 | 0.2400 | 0.3912 | 0.1233 | 0.7201 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0606 | 0.5241 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0229 | 0.2553 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0071 | 0.0869 | 0.3969 | 0.0007 |
| 5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0009 | 0.0119 | 0.3999 | 0.0007 |
| 10 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0001 | 0.4000 | 0.0007 |
| 30 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0000 | 0.4000 | 0.0007 |
| 80 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.3912 | 0.0000 | 0.0000 | 0.4000 | 0.0007 |

### sf_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.698 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.642 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.612 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.595 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5558 | 0.1275 | 0.1275 | 0.1247 | 0.2513 | -0.0253 | 0.4368 | 0.7133 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0525 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0018 | 0.4754 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0011 | 0.3095 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0003 | 0.0861 | 0.3981 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0001 | 0.0149 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3033 | 0.0524 | 0.1225 | 0.0511 | 0.2400 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### sf_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.394 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.156 µs and 1.332 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.157 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.412 µs | 0.4003 V | 0.4008 V | 0.0015 V | 9.90 ns |
| 0.45 V | 2.421 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.50 V | 2.078 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 1.856 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4968 | 0.0755 | 0.0765 | 0.0742 | 0.2887 | 0.0324 | 0.4529 | 0.7438 | -0.0001 | 0.5066 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.2940 | 0.6491 | -0.0000 | 0.4015 |
| 1 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.1983 | 0.5182 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0500 | 0.2817 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0122 | 0.0989 | 0.1017 | 0.4005 |
| 5 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0016 | 0.0145 | 0.4000 | 0.0015 |
| 10 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0001 | 0.4000 | 0.0015 |
| 30 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0000 | 0.4000 | 0.0015 |
| 80 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0000 | 0.4000 | 0.0015 |

### sf_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.339 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and 1.306 µs from the fall; smallest pin margin above half-rail 0.293 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.909 µs | 0.0008 V | 0.0008 V | 0.0008 V | 9.90 ns |
| 0.45 V | 1.692 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.549 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.451 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4964 | 0.0791 | 0.0799 | 0.0778 | 0.2877 | 0.0318 | 0.4595 | 0.6849 | -0.0000 | 0.5070 |
| 0.5 µs | 0.4000 | 0.3037 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.4000 | 0.0021 | 0.5218 | -0.0000 | 0.4015 |
| 1 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0014 | 0.3386 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0004 | 0.0901 | 0.3964 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0001 | 0.0147 | 0.4000 | 0.0008 |
| 5 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0008 |
| 10 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |
| 30 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |
| 80 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |

### sf_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.433 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and 1.298 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.603 µs | 0.4001 V | 0.4008 V | 0.0015 V | 9.90 ns |
| 0.45 V | 2.532 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.50 V | 2.184 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 1.959 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5250 | 0.0776 | 0.0778 | 0.0762 | 0.2901 | 0.0137 | 0.4497 | 0.8087 | -0.0001 | 0.5157 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0246 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.3364 | 0.7070 | -0.0000 | 0.4015 |
| 1 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.2359 | 0.5697 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.0698 | 0.3302 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0154 | 0.1211 | 0.0269 | 0.4001 |
| 5 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0020 | 0.0179 | 0.4000 | 0.0015 |
| 10 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0001 | 0.4000 | 0.0015 |
| 30 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0000 | 0.4000 | 0.0015 |
| 80 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0000 | 0.4000 | 0.0015 |

### sf_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.861 µs | 0.0008 V | 0.0008 V | 0.0008 V | 9.90 ns |
| 0.45 V | 1.737 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.630 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.532 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5244 | 0.0828 | 0.0829 | 0.0814 | 0.2887 | -0.0319 | 0.4389 | 0.7198 | -0.0001 | 0.5160 |
| 0.5 µs | 0.4000 | 0.3037 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.4000 | 0.0021 | 0.5073 | -0.0000 | 0.4016 |
| 1 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0013 | 0.3253 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0003 | 0.0850 | 0.3995 | 0.0008 |
| 3.125 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0001 | 0.0139 | 0.4000 | 0.0008 |
| 5 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0008 |
| 10 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |
| 30 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |
| 80 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |

### sf_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.468 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.281 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.786 µs | 0.4000 V | 0.4008 V | 0.0015 V | 9.90 ns |
| 0.45 V | 2.640 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.50 V | 2.282 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.055 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5533 | 0.0799 | 0.0796 | 0.0784 | 0.2914 | 0.0051 | 0.4508 | 0.8736 | -0.0001 | 0.5239 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0246 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.3786 | 0.7641 | -0.0000 | 0.4016 |
| 1 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.2731 | 0.6206 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3933 | 0.0964 | 0.3757 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0193 | 0.1458 | 0.0052 | 0.4000 |
| 5 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0025 | 0.0219 | 0.4000 | 0.0015 |
| 10 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0001 | 0.4000 | 0.0015 |
| 30 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0000 | 0.4000 | 0.0015 |
| 80 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.3934 | 0.0000 | 0.0000 | 0.4000 | 0.0015 |

### sf_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.407 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.862 µs | 0.0008 V | 0.0008 V | 0.0008 V | 9.90 ns |
| 0.45 V | 1.710 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.621 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.597 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5529 | 0.0881 | 0.0877 | 0.0867 | 0.2897 | -0.0633 | 0.4319 | 0.7289 | -0.0001 | 0.5244 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0245 | 0.0865 | 0.0240 | 0.2795 | 0.4000 | 0.0021 | 0.5116 | -0.0000 | 0.4016 |
| 1 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0013 | 0.3293 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0003 | 0.0865 | 0.3993 | 0.0008 |
| 3.125 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0001 | 0.0141 | 0.4000 | 0.0008 |
| 5 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0008 |
| 10 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |
| 30 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |
| 80 µs | 0.4000 | 0.3037 | 0.0244 | 0.0865 | 0.0239 | 0.2795 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0008 |

### ss_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.408 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.158 µs and 1.338 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.957 µs | 0.0149 V | 0.0149 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.600 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.366 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.192 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5000 | 0.1188 | 0.1228 | 0.1139 | 0.2068 | 0.0876 | 0.4713 | 0.7466 | -0.0002 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0686 | 0.6027 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0441 | 0.4358 | -0.0000 | 0.3990 |
| 2 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0187 | 0.2079 | 0.0004 | 0.3990 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0063 | 0.0744 | 0.3711 | 0.0007 |
| 5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0009 | 0.0108 | 0.3979 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |

### ss_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.354 V; pin minimum 0.599 V, maximum 1.080 V; `cmp` crosses half-rail at 0.151 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.151 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.894 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.814 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.786 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.716 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5001 | 0.1248 | 0.1281 | 0.1198 | 0.2048 | 0.0823 | 0.4444 | 0.6673 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3993 | 0.0019 | 0.4503 | -0.0000 | 0.3988 |
| 1 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0012 | 0.2926 | 0.0000 | 0.3980 |
| 2 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0004 | 0.0936 | 0.3484 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0001 | 0.0171 | 0.3983 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0011 | 0.3990 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |

### ss_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.445 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.172 µs and 1.302 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.066 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.081 µs | 0.3756 V | 0.3756 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.715 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.477 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.300 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.1212 | 0.1234 | 0.1161 | 0.2089 | 0.0536 | 0.4642 | 0.8113 | -0.0002 | 0.5343 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0785 | 0.6574 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0495 | 0.4766 | -0.0000 | 0.3990 |
| 2 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0212 | 0.2327 | 0.0001 | 0.3990 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0073 | 0.0850 | 0.2556 | 0.2381 |
| 5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0010 | 0.0124 | 0.3978 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |

### ss_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.599 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.279 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.904 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.824 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.772 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.754 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.1298 | 0.1312 | 0.1245 | 0.2063 | 0.0328 | 0.4530 | 0.6953 | -0.0001 | 0.5345 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3993 | 0.0020 | 0.4587 | -0.0000 | 0.3988 |
| 1 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0013 | 0.2994 | 0.0000 | 0.3980 |
| 2 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0004 | 0.0963 | 0.3302 | 0.0007 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0001 | 0.0177 | 0.3982 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0011 | 0.3990 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |

### ss_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.480 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.180 µs and 1.285 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.074 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.180 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.194 µs | 0.3962 V | 0.3962 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.820 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.578 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.399 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5592 | 0.1237 | 0.1245 | 0.1184 | 0.2108 | 0.0361 | 0.4638 | 0.8760 | -0.0002 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0895 | 0.7101 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0550 | 0.5160 | -0.0000 | 0.3990 |
| 2 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0236 | 0.2567 | 0.0001 | 0.3990 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0082 | 0.0956 | 0.1102 | 0.3917 |
| 5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0012 | 0.0141 | 0.3977 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3774 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |

### ss_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.385 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.168 µs and 1.261 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.168 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.913 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.830 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.744 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5592 | 0.1357 | 0.1356 | 0.1302 | 0.2077 | 0.0022 | 0.4513 | 0.7224 | -0.0001 | 0.5455 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0764 | 0.1938 | 0.3993 | 0.0020 | 0.4650 | -0.0000 | 0.3988 |
| 1 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0013 | 0.3046 | 0.0000 | 0.3980 |
| 2 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0004 | 0.0976 | 0.2942 | 0.0192 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0001 | 0.0182 | 0.3982 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0012 | 0.3990 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0794 | 0.1313 | 0.0763 | 0.1938 | 0.3993 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |

### ss_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.398 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.177 µs and 1.333 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.950 µs | 0.4000 V | 0.4003 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.657 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.275 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.036 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4980 | 0.0532 | 0.0537 | 0.0515 | 0.2675 | 0.0412 | 0.4811 | 0.7460 | -0.0001 | 0.5375 |
| 0.5 µs | 0.4000 | 0.3045 | 0.0329 | 0.0637 | 0.0320 | 0.2568 | 0.3697 | 0.3658 | 0.6752 | -0.0000 | 0.4090 |
| 1 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3703 | 0.2688 | 0.5566 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3703 | 0.1084 | 0.3430 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0247 | 0.1396 | 0.0038 | 0.4000 |
| 5 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0035 | 0.0233 | 0.3998 | 0.0011 |
| 10 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0002 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### ss_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.328 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.149 µs and 1.309 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.149 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.986 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.635 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.537 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4975 | 0.0570 | 0.0572 | 0.0552 | 0.2662 | 0.0774 | 0.5095 | 0.6905 | -0.0001 | 0.5380 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0024 | 0.5168 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0015 | 0.3265 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.0881 | 0.3096 | 0.3258 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0146 | 0.3999 | 0.0006 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0006 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |

### ss_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.438 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.190 µs and 1.299 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.156 µs | 0.4000 V | 0.4003 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.774 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.382 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.141 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5265 | 0.0547 | 0.0545 | 0.0529 | 0.2691 | 0.0244 | 0.4785 | 0.8108 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3046 | 0.0330 | 0.0637 | 0.0320 | 0.2568 | 0.3695 | 0.4111 | 0.7309 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3703 | 0.3074 | 0.6070 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3703 | 0.1420 | 0.3896 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0316 | 0.1688 | 0.0005 | 0.4000 |
| 5 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0043 | 0.0289 | 0.3997 | 0.0011 |
| 10 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0002 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### ss_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.366 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.955 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.45 V | 1.849 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.720 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.620 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5260 | 0.0596 | 0.0592 | 0.0577 | 0.2674 | 0.0043 | 0.4760 | 0.7349 | -0.0001 | 0.5485 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0023 | 0.5096 | -0.0000 | 0.4094 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0015 | 0.3199 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.0863 | 0.3288 | 0.2523 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0142 | 0.3999 | 0.0006 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0006 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |

### ss_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.475 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.198 µs and 1.282 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.062 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.198 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.352 µs | 0.4000 V | 0.4003 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.884 µs | 0.0006 V | 0.0006 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.482 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.238 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5551 | 0.0564 | 0.0557 | 0.0545 | 0.2707 | 0.0146 | 0.4794 | 0.8756 | -0.0001 | 0.5577 |
| 0.5 µs | 0.4000 | 0.3048 | 0.0330 | 0.0637 | 0.0321 | 0.2568 | 0.3693 | 0.4560 | 0.7856 | -0.0000 | 0.4094 |
| 1 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3703 | 0.3454 | 0.6565 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3703 | 0.1743 | 0.4326 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0405 | 0.2013 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0053 | 0.0354 | 0.3996 | 0.0011 |
| 10 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0002 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3039 | 0.0327 | 0.0638 | 0.0317 | 0.2568 | 0.3704 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### ss_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.399 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.168 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.168 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.963 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.45 V | 1.812 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.737 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.689 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5545 | 0.0636 | 0.0627 | 0.0616 | 0.2686 | -0.0374 | 0.4598 | 0.7516 | -0.0001 | 0.5581 |
| 0.5 µs | 0.4000 | 0.3036 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0024 | 0.5164 | -0.0000 | 0.4095 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0015 | 0.3262 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.0881 | 0.3106 | 0.3225 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0145 | 0.3999 | 0.0006 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0006 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |

### ss_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.389 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.187 µs and 1.330 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.187 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 29.936 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.385 µs | 0.4506 V | 0.4510 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.514 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.131 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4966 | 0.0195 | 0.0188 | 0.0189 | 0.3054 | 0.0192 | 0.4876 | 0.7453 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0161 | 0.0272 | 0.0158 | 0.2961 | 0.0847 | 0.5187 | 0.6735 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3334 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1095 | 0.5243 | 0.6155 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1154 | 0.5065 | 0.5430 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1158 | 0.4819 | 0.4936 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1159 | 0.4378 | 0.4386 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1160 | 0.3212 | 0.3205 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.0670 | 0.0667 | 0.3393 | 0.1945 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1163 | 0.0042 | 0.0039 | 0.4000 | 0.0033 |

### ss_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.310 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.158 µs and 1.306 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.158 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.512 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 1.989 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.714 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.536 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4961 | 0.0222 | 0.0214 | 0.0214 | 0.3045 | 0.0230 | 0.4970 | 0.6899 | -0.0000 | 0.5451 |
| 0.5 µs | 0.4000 | 0.3125 | 0.0135 | 0.0309 | 0.0132 | 0.2961 | 0.3931 | 0.0035 | 0.5658 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0020 | 0.3560 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.0857 | 0.0190 | 0.4015 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0171 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.433 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.200 µs and 1.297 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.200 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 30.284 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.537 µs | 0.4503 V | 0.4510 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.620 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.234 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5248 | 0.0204 | 0.0195 | 0.0197 | 0.3068 | 0.0100 | 0.4880 | 0.8100 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3342 | 0.0161 | 0.0272 | 0.0158 | 0.2961 | 0.0833 | 0.5253 | 0.7244 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3334 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1091 | 0.5318 | 0.6528 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1153 | 0.5141 | 0.5646 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1158 | 0.4900 | 0.5072 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1159 | 0.4464 | 0.4480 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1160 | 0.3295 | 0.3287 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.0690 | 0.0686 | 0.3268 | 0.2798 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1163 | 0.0042 | 0.0040 | 0.4000 | 0.0033 |

### ss_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.352 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.613 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.080 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.800 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.620 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5240 | 0.0241 | 0.0231 | 0.0233 | 0.3055 | -0.0449 | 0.4638 | 0.7393 | -0.0000 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3234 | 0.0152 | 0.0287 | 0.0148 | 0.2961 | 0.3792 | 0.0048 | 0.6178 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0022 | 0.4050 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1014 | 0.0015 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0207 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.472 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.208 µs and 1.280 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.209 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 30.568 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.684 µs | 0.4501 V | 0.4510 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.720 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.330 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5529 | 0.0217 | 0.0206 | 0.0210 | 0.3081 | 0.0039 | 0.4898 | 0.8748 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3343 | 0.0161 | 0.0271 | 0.0158 | 0.2961 | 0.0821 | 0.5311 | 0.7750 | -0.0000 | 0.4270 |
| 1 µs | 0.4000 | 0.3334 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1088 | 0.5381 | 0.6898 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1152 | 0.5203 | 0.5854 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1157 | 0.4964 | 0.5196 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1159 | 0.4534 | 0.4559 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1160 | 0.3362 | 0.3355 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.0706 | 0.0702 | 0.3136 | 0.3353 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1163 | 0.0042 | 0.0040 | 0.4000 | 0.0033 |

### ss_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.390 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.541 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.125 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.877 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.696 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0276 | 0.0264 | 0.0267 | 0.3065 | -0.0824 | 0.4518 | 0.7796 | -0.0001 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3292 | 0.0159 | 0.0280 | 0.0155 | 0.2961 | 0.3653 | 0.0059 | 0.5887 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0021 | 0.3781 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.0925 | 0.0093 | 0.4014 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0186 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### tt_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.406 V; pin minimum 0.599 V, maximum 1.079 V; `cmp` crosses half-rail at 0.147 µs and 1.337 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.147 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.889 µs | 0.0005 V | 0.0005 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.415 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.256 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4928 | 0.1565 | 0.1623 | 0.1509 | 0.1715 | 0.1022 | 0.4544 | 0.7450 | -0.0002 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0362 | 0.5857 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0247 | 0.4176 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0112 | 0.1988 | 0.0009 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0039 | 0.0703 | 0.3608 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0006 | 0.0098 | 0.3959 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### tt_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.361 V; pin minimum 0.597 V, maximum 1.079 V; `cmp` crosses half-rail at 0.164 µs and 1.309 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.079 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.935 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.867 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.828 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.801 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4966 | 0.1639 | 0.1684 | 0.1581 | 0.1697 | 0.0480 | 0.4107 | 0.6426 | -0.0001 | 0.5015 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0014 | 0.4340 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2882 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.0980 | 0.2325 | 0.0226 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0197 | 0.3962 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0013 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### tt_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.443 V; pin minimum 0.599 V, maximum 1.199 V; `cmp` crosses half-rail at 0.162 µs and 1.301 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.069 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.162 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.004 µs | 0.2176 V | 0.2176 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.728 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.524 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.364 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5254 | 0.1597 | 0.1630 | 0.1538 | 0.1734 | 0.0618 | 0.4486 | 0.8095 | -0.0002 | 0.5133 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0400 | 0.6385 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0272 | 0.4558 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0125 | 0.2208 | 0.0004 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0044 | 0.0802 | 0.3158 | 0.0007 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0006 | 0.0112 | 0.3957 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### tt_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.597 V, maximum 1.199 V; `cmp` crosses half-rail at 0.175 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.199 V; `cmp` crosses half-rail at 0.175 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.940 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.869 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.825 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.797 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5263 | 0.1695 | 0.1715 | 0.1633 | 0.1710 | 0.0232 | 0.4251 | 0.6682 | -0.0001 | 0.5127 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0015 | 0.4398 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2928 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.0994 | 0.2002 | 0.1491 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0202 | 0.3962 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0014 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### tt_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.477 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and 1.284 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.108 µs | 0.3777 V | 0.3777 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.830 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.461 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5555 | 0.1624 | 0.1640 | 0.1564 | 0.1751 | 0.0426 | 0.4486 | 0.8735 | -0.0002 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0437 | 0.6888 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0297 | 0.4922 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0138 | 0.2417 | 0.0002 | 0.3967 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0050 | 0.0895 | 0.1490 | 0.3303 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0007 | 0.0126 | 0.3955 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3807 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### tt_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.184 µs and 1.260 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.943 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.872 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.826 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.800 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5560 | 0.1751 | 0.1752 | 0.1686 | 0.1723 | 0.0067 | 0.4302 | 0.6914 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0015 | 0.4444 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0010 | 0.2963 | 0.0000 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0003 | 0.1006 | 0.1768 | 0.2304 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0001 | 0.0206 | 0.3961 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0014 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1083 | 0.1669 | 0.1046 | 0.1600 | 0.3970 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### tt_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.400 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and 1.331 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.800 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.423 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.185 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.014 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4974 | 0.0896 | 0.0910 | 0.0873 | 0.2322 | 0.0496 | 0.4597 | 0.7448 | -0.0001 | 0.5140 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0545 | 0.6095 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0342 | 0.4344 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0132 | 0.1903 | 0.0002 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0041 | 0.0615 | 0.3971 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0005 | 0.0082 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.347 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and 1.304 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.150 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.869 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.677 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.603 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4971 | 0.0935 | 0.0946 | 0.0912 | 0.2311 | 0.0896 | 0.4826 | 0.6847 | -0.0001 | 0.5144 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4875 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3150 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0915 | 0.3880 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0155 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.437 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.298 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.916 µs | 0.0007 V | 0.0007 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.290 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.118 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5261 | 0.0914 | 0.0920 | 0.0891 | 0.2336 | 0.0298 | 0.4570 | 0.8095 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3807 | 0.0624 | 0.6639 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0384 | 0.4746 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0151 | 0.2146 | 0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0047 | 0.0706 | 0.3949 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0006 | 0.0094 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.379 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.859 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.776 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.749 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.678 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0969 | 0.0942 | 0.2322 | 0.0272 | 0.4603 | 0.7063 | -0.0001 | 0.5245 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4884 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3157 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0920 | 0.3876 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0155 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.472 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.281 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.025 µs | 0.2901 V | 0.2901 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.632 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.388 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.213 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5546 | 0.0933 | 0.0932 | 0.0908 | 0.2350 | 0.0191 | 0.4580 | 0.8740 | -0.0001 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0554 | 0.2230 | 0.3807 | 0.0715 | 0.7179 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0427 | 0.5143 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0170 | 0.2393 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0053 | 0.0797 | 0.3140 | 0.0423 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0007 | 0.0107 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.405 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.860 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.778 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.728 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.717 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5542 | 0.1007 | 0.1003 | 0.0983 | 0.2331 | -0.0094 | 0.4491 | 0.7218 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.4924 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3192 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.0934 | 0.3861 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0158 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0009 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.394 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.173 µs and 1.329 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.392 µs | 0.4004 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.566 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.200 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.958 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4956 | 0.0529 | 0.0532 | 0.0518 | 0.2702 | 0.0257 | 0.4623 | 0.7442 | -0.0001 | 0.5189 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0291 | 0.0571 | 0.0285 | 0.2625 | 0.3807 | 0.2076 | 0.6581 | -0.0000 | 0.4058 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.0997 | 0.4970 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0244 | 0.2273 | -0.0001 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0069 | 0.0747 | 0.1288 | 0.4005 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0009 | 0.0104 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### tt_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.331 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and 1.302 µs from the fall; smallest pin margin above half-rail 0.292 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.148 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.034 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.779 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.618 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.509 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4954 | 0.0558 | 0.0559 | 0.0546 | 0.2695 | 0.0695 | 0.4962 | 0.6872 | -0.0000 | 0.5192 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0016 | 0.5224 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0010 | 0.3328 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0849 | 0.2438 | 0.3948 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0145 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### tt_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.434 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.186 µs and 1.296 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.186 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.540 µs | 0.4002 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.674 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.304 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.060 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0544 | 0.0542 | 0.0532 | 0.2715 | 0.0142 | 0.4620 | 0.8091 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0291 | 0.0571 | 0.0285 | 0.2625 | 0.3806 | 0.2465 | 0.7146 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.1308 | 0.5466 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0297 | 0.2642 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0082 | 0.0881 | 0.0568 | 0.4003 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0011 | 0.0124 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### tt_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.042 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.863 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.702 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.592 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5233 | 0.0582 | 0.0578 | 0.0570 | 0.2704 | -0.0025 | 0.4611 | 0.7343 | -0.0000 | 0.5284 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0017 | 0.5310 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.3408 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0867 | 0.2125 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0149 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### tt_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.470 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.194 µs and 1.279 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.194 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.681 µs | 0.4001 V | 0.4005 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.400 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0560 | 0.0555 | 0.0548 | 0.2726 | 0.0075 | 0.4637 | 0.8738 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3039 | 0.0292 | 0.0571 | 0.0286 | 0.2625 | 0.3806 | 0.2848 | 0.7697 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3808 | 0.1630 | 0.5949 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0360 | 0.3025 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0097 | 0.1028 | 0.0222 | 0.4001 |
| 5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0013 | 0.0145 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3809 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### tt_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.403 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.167 µs and 1.252 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.039 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.839 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.762 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.662 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5514 | 0.0616 | 0.0610 | 0.0604 | 0.2712 | -0.0436 | 0.4457 | 0.7425 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0017 | 0.5332 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.3428 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.0871 | 0.2050 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0151 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### wcs_125_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.460 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.347 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.098 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.470 µs | 0.3986 V | 0.3986 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.070 µs | 0.4228 V | 0.4228 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.801 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.599 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5125 | 0.1235 | 0.1267 | 0.1188 | 0.2031 | 0.0713 | 0.4615 | 0.7482 | -0.0002 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0821 | 0.1338 | 0.0792 | 0.1898 | 0.3781 | 0.0630 | 0.6237 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0437 | 0.4750 | -0.0000 | 0.3990 |
| 2 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0219 | 0.2631 | 0.0000 | 0.3990 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0092 | 0.1168 | 0.0240 | 0.3983 |
| 5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0018 | 0.0236 | 0.3967 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0004 | 0.3986 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |

### wcs_125_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.408 V; pin minimum 0.599 V, maximum 1.080 V; `cmp` crosses half-rail at 0.159 µs and 1.320 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.158 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.222 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.132 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.099 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.018 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5124 | 0.1303 | 0.1328 | 0.1255 | 0.2011 | 0.0575 | 0.4464 | 0.6688 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0018 | 0.4712 | -0.0000 | 0.3987 |
| 1 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0013 | 0.3337 | -0.0000 | 0.3980 |
| 2 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0005 | 0.1298 | 0.0201 | 0.3971 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0001 | 0.0344 | 0.3967 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0031 | 0.3989 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |

### wcs_125_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.500 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.310 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.112 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.617 µs | 0.3988 V | 0.3988 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.207 µs | 0.4480 V | 0.4480 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.933 µs | 0.0004 V | 0.0004 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.729 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5442 | 0.1261 | 0.1276 | 0.1212 | 0.2052 | 0.0445 | 0.4580 | 0.8132 | -0.0002 | 0.5342 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0821 | 0.1338 | 0.0792 | 0.1898 | 0.3781 | 0.0716 | 0.6795 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0489 | 0.5183 | -0.0000 | 0.3990 |
| 2 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0245 | 0.2915 | 0.0000 | 0.3990 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0104 | 0.1320 | 0.0108 | 0.3987 |
| 5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0021 | 0.0271 | 0.3962 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0004 | 0.3986 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |

### wcs_125_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.436 V; pin minimum 0.599 V, maximum 1.200 V; `cmp` crosses half-rail at 0.169 µs and 1.284 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.169 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.237 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.145 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.087 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.064 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5441 | 0.1360 | 0.1367 | 0.1309 | 0.2025 | 0.0167 | 0.4476 | 0.6976 | -0.0001 | 0.5346 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0019 | 0.4794 | -0.0000 | 0.3988 |
| 1 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0013 | 0.3406 | -0.0000 | 0.3980 |
| 2 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0005 | 0.1337 | 0.0163 | 0.3973 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0001 | 0.0356 | 0.3966 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0032 | 0.3989 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |

### wcs_125_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.539 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.187 µs and 1.291 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.126 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.187 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.750 µs | 0.3989 V | 0.3989 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.332 µs | 0.4490 V | 0.4490 V | 0.0003 V | 9.90 ns |
| 0.50 V | 3.055 µs | 0.4685 V | 0.4685 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.848 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5758 | 0.1290 | 0.1291 | 0.1239 | 0.2071 | 0.0286 | 0.4582 | 0.8780 | -0.0002 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0821 | 0.1338 | 0.0792 | 0.1898 | 0.3781 | 0.0809 | 0.7335 | -0.0000 | 0.3997 |
| 1 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0542 | 0.5602 | -0.0000 | 0.3990 |
| 2 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0271 | 0.3185 | -0.0000 | 0.3990 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0117 | 0.1470 | 0.0054 | 0.3989 |
| 5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3781 | 0.0023 | 0.0307 | 0.3957 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0005 | 0.3986 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3782 | 0.0000 | 0.0001 | 0.3986 | 0.0005 |

### wcs_125_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.441 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.177 µs and 1.265 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.248 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.154 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.093 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.057 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5760 | 0.1427 | 0.1420 | 0.1374 | 0.2040 | -0.0077 | 0.4467 | 0.7257 | -0.0001 | 0.5455 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0792 | 0.1898 | 0.3992 | 0.0019 | 0.4857 | -0.0000 | 0.3988 |
| 1 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0013 | 0.3457 | -0.0000 | 0.3980 |
| 2 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0005 | 0.1367 | 0.0140 | 0.3974 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0001 | 0.0366 | 0.3965 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0033 | 0.3989 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0820 | 0.1338 | 0.0791 | 0.1898 | 0.3992 | 0.0000 | 0.0001 | 0.3991 | 0.0002 |

### wcs_27_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.455 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.185 µs and 1.342 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.083 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.401 µs | 0.4000 V | 0.4003 V | 0.0011 V | 9.90 ns |
| 0.45 V | 3.091 µs | 0.4303 V | 0.4303 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.669 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.400 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5100 | 0.0564 | 0.0567 | 0.0548 | 0.2649 | 0.0324 | 0.4731 | 0.7475 | -0.0001 | 0.5375 |
| 0.5 µs | 0.4000 | 0.3047 | 0.0344 | 0.0650 | 0.0335 | 0.2539 | 0.3711 | 0.3432 | 0.6843 | -0.0000 | 0.4090 |
| 1 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3720 | 0.2527 | 0.5753 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3720 | 0.1107 | 0.3800 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0305 | 0.1826 | 0.0002 | 0.4000 |
| 5 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0056 | 0.0413 | 0.3994 | 0.0012 |
| 10 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0001 | 0.0006 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### wcs_27_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.393 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.155 µs and 1.315 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.155 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.308 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.45 V | 2.072 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.915 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.803 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5096 | 0.0605 | 0.0605 | 0.0588 | 0.2636 | 0.0433 | 0.4866 | 0.6907 | -0.0001 | 0.5380 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0339 | 0.0652 | 0.0330 | 0.2539 | 0.4000 | 0.0022 | 0.5398 | -0.0000 | 0.4091 |
| 1 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0016 | 0.3776 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0005 | 0.1264 | 0.0180 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0001 | 0.0305 | 0.3998 | 0.0006 |
| 5 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0024 | 0.4000 | 0.0006 |
| 10 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 30 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 80 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |

### wcs_27_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.496 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.197 µs and 1.306 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.095 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.635 µs | 0.4000 V | 0.4003 V | 0.0011 V | 9.90 ns |
| 0.45 V | 3.229 µs | 0.4504 V | 0.4504 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.798 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.526 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5407 | 0.0582 | 0.0578 | 0.0564 | 0.2666 | 0.0187 | 0.4724 | 0.8125 | -0.0001 | 0.5480 |
| 0.5 µs | 0.4000 | 0.3050 | 0.0345 | 0.0650 | 0.0336 | 0.2539 | 0.3708 | 0.3903 | 0.7416 | -0.0000 | 0.4093 |
| 1 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3720 | 0.2916 | 0.6278 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3720 | 0.1434 | 0.4268 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0391 | 0.2183 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0070 | 0.0508 | 0.3989 | 0.0012 |
| 10 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0001 | 0.0007 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### wcs_27_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.430 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.279 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.279 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.45 V | 2.160 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.014 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.900 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5401 | 0.0641 | 0.0635 | 0.0623 | 0.2649 | -0.0174 | 0.4626 | 0.7351 | -0.0001 | 0.5485 |
| 0.5 µs | 0.4000 | 0.3036 | 0.0340 | 0.0652 | 0.0331 | 0.2539 | 0.4000 | 0.0022 | 0.5338 | -0.0000 | 0.4093 |
| 1 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0015 | 0.3722 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0005 | 0.1238 | 0.0218 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0001 | 0.0297 | 0.3998 | 0.0006 |
| 5 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0006 |
| 10 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 30 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 80 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |

### wcs_27_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.536 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.206 µs and 1.288 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.106 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.206 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.856 µs | 0.4000 V | 0.4003 V | 0.0011 V | 9.90 ns |
| 0.45 V | 3.359 µs | 0.4502 V | 0.4504 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.919 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.643 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5715 | 0.0603 | 0.0594 | 0.0584 | 0.2682 | 0.0099 | 0.4738 | 0.8774 | -0.0001 | 0.5577 |
| 0.5 µs | 0.4000 | 0.3052 | 0.0346 | 0.0650 | 0.0337 | 0.2539 | 0.3706 | 0.4355 | 0.7978 | -0.0000 | 0.4093 |
| 1 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3720 | 0.3298 | 0.6791 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3720 | 0.1754 | 0.4707 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0502 | 0.2566 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0085 | 0.0614 | 0.3527 | 0.0222 |
| 10 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0001 | 0.0009 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3038 | 0.0340 | 0.0651 | 0.0331 | 0.2540 | 0.3721 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### wcs_27_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.462 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.261 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.287 µs | 0.0006 V | 0.0006 V | 0.0006 V | 9.90 ns |
| 0.45 V | 2.122 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.039 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.983 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5710 | 0.0693 | 0.0683 | 0.0674 | 0.2661 | -0.0509 | 0.4521 | 0.7535 | -0.0001 | 0.5582 |
| 0.5 µs | 0.4000 | 0.3037 | 0.0340 | 0.0652 | 0.0331 | 0.2539 | 0.4000 | 0.0022 | 0.5401 | -0.0000 | 0.4095 |
| 1 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0016 | 0.3779 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0005 | 0.1265 | 0.0178 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0001 | 0.0305 | 0.3998 | 0.0006 |
| 5 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0024 | 0.4000 | 0.0006 |
| 10 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 30 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |
| 80 µs | 0.4000 | 0.3034 | 0.0339 | 0.0652 | 0.0330 | 0.2540 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0006 |

### wcs_m40_108

one of the full campaign's points.

- **dip**: `flt` minimum 0.452 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.196 µs and 1.340 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.077 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 35.668 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.842 µs | 0.4501 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.927 µs | 0.0007 V | 0.0007 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.497 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5085 | 0.0217 | 0.0211 | 0.0211 | 0.3036 | 0.0141 | 0.4814 | 0.7467 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3345 | 0.0170 | 0.0279 | 0.0166 | 0.2940 | 0.0978 | 0.5269 | 0.6841 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3334 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1413 | 0.5472 | 0.6357 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1529 | 0.5364 | 0.5744 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1535 | 0.5155 | 0.5299 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1536 | 0.4770 | 0.4789 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1537 | 0.3760 | 0.3756 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1539 | 0.1029 | 0.1027 | 0.0484 | 0.4001 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1540 | 0.0035 | 0.0034 | 0.4000 | 0.0033 |

### wcs_m40_108 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.381 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.312 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.032 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.875 µs | 0.0017 V | 0.0017 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.299 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.990 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.790 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0247 | 0.0239 | 0.0240 | 0.3026 | -0.0110 | 0.4730 | 0.6898 | -0.0000 | 0.5452 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3827 | 0.0039 | 0.5860 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0020 | 0.4099 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1289 | -0.0044 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0353 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0025 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120

one of the full campaign's points.

- **dip**: `flt` minimum 0.495 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.209 µs and 1.304 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.087 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.209 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 36.140 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 4.017 µs | 0.4500 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.056 µs | 0.4266 V | 0.4266 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.620 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5388 | 0.0230 | 0.0221 | 0.0223 | 0.3050 | 0.0062 | 0.4826 | 0.8116 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3347 | 0.0170 | 0.0278 | 0.0166 | 0.2940 | 0.0956 | 0.5330 | 0.7371 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3334 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1406 | 0.5552 | 0.6766 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1528 | 0.5451 | 0.6002 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1535 | 0.5248 | 0.5470 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1536 | 0.4872 | 0.4907 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1537 | 0.3855 | 0.3851 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1539 | 0.1065 | 0.1062 | 0.0377 | 0.4001 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1540 | 0.0036 | 0.0035 | 0.4000 | 0.0033 |

### wcs_m40_120 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.424 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.990 µs | 0.1707 V | 0.1707 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.406 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.092 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.889 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0276 | 0.0266 | 0.0268 | 0.3037 | -0.0657 | 0.4513 | 0.7389 | -0.0000 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0167 | 0.0286 | 0.0164 | 0.2940 | 0.3647 | 0.0059 | 0.6359 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0023 | 0.4540 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1504 | -0.0043 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0419 | 0.3903 | 0.0048 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0030 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132

one of the full campaign's points.

- **dip**: `flt` minimum 0.535 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.218 µs and 1.286 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.098 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.218 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 36.519 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 4.184 µs | 0.4500 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.176 µs | 0.5010 V | 0.5010 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.736 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5693 | 0.0248 | 0.0238 | 0.0241 | 0.3064 | 0.0006 | 0.4847 | 0.8766 | -0.0001 | 0.5625 |
| 0.5 µs | 0.4000 | 0.3348 | 0.0170 | 0.0278 | 0.0167 | 0.2940 | 0.0940 | 0.5385 | 0.7900 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3334 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1402 | 0.5619 | 0.7171 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1527 | 0.5520 | 0.6251 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1534 | 0.5320 | 0.5628 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1536 | 0.4953 | 0.5006 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1537 | 0.3931 | 0.3927 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.1094 | 0.1092 | 0.0306 | 0.4001 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1540 | 0.0037 | 0.0036 | 0.4000 | 0.0033 |

### wcs_m40_132 (`k_rf600_c2_54`)

one of the full campaign's points.

- **dip**: `flt` minimum 0.461 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.911 µs | 0.0027 V | 0.0027 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.464 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.183 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.980 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0327 | 0.0316 | 0.0318 | 0.3048 | -0.0952 | 0.4445 | 0.7800 | -0.0001 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3324 | 0.0171 | 0.0283 | 0.0167 | 0.2940 | 0.3481 | 0.0081 | 0.6081 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0021 | 0.4299 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1381 | -0.0047 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0383 | 0.3996 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0027 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
