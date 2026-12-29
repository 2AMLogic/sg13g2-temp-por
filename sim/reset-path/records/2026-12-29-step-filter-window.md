# Record 2026-12-29-step-filter-window: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 10 candidate(s) on the batch fleet: job `klt-sim-952dd1cbf5f6`, c7i.4xlarge, pool of 8, 176 of 176 decks passed in 286 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows 2026-12-29-step-inverter-strength, which left RF between 700 and 850 µm and RF 700 µm with more CF or C2 untested. It supersedes nothing. k_* netlists are clamp_inv_p12n8 variants and n_* drop the clamp; the name gives RF in µm, then cf/c2 = plate side in µm, p/n = XIBP/XIBN multiplier (defaults 45, 36, 12, 8).

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `k_rf1044_p24n2`: SHA-256 `31582f0d2910aee976911f2081a9926d041bc9fef807fcff9960362ef36f272e` (`k_rf1044_p24n2.spice`)
- `k_rf700_c2_30`: SHA-256 `6a707e6c659a41e4941126998eb80d535f05d9028aa4602dfba32a99ce57e8ed` (`k_rf700_c2_30.spice`)
- `k_rf700_c2_42`: SHA-256 `6eb1b113558dcdbbc6e4bfab711de67ce52f57c6924b0e119f5c29e707eda880` (`k_rf700_c2_42.spice`)
- `k_rf700_cf50`: SHA-256 `df6e87f3d74155292b52a61a2b3921a7fb19d4710f28bb1cd5ec2256c3578383` (`k_rf700_cf50.spice`)
- `k_rf775`: SHA-256 `b028f6a4af75934585ebed5e64285ca20cbeabfb960fae801f614a629a91e347` (`k_rf775.spice`)
- `k_rf850_n2`: SHA-256 `efa6e21422361d042139d2a0d27b3e09ba292f9ba7671b4b93573b216cf7690b` (`k_rf850_n2.spice`)
- `k_rf850_n4`: SHA-256 `3eb63594d36ad5720a3068657dc00ae6fe179451f56aca3d54f241b072cbf5f9` (`k_rf850_n4.spice`)
- `k_rf850_p24n4`: SHA-256 `2486e88fa847fb78a0f3b409e37c487f8063a660b7586403032792e5244439f2` (`k_rf850_p24n4.spice`)
- `n_rf700_n2`: SHA-256 `417f3dc2780ed9c5177b3f3ea742ae724136d20ed4078296d16b2096ee512504` (`n_rf700_n2.spice`)
- `n_rf850_n2`: SHA-256 `ff23b487de563e51f29099b2b4f0e2e83d90c3f115c0534ef7d3a41def301163` (`n_rf850_n2.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_m40_108` 0.9008 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `fs_m40_120` 0.9022 V, `fs_125_132` 0.9214 V, `ff_125_132` 0.9274 V, `bcs_125_132` 0.9258 V, `res_bcs_125_132` 0.9126 V, `res_bcs_m40_132` 0.9009 V, `tt_27_132` 0.9022 V, `res_wcs_125_132` 0.9136 V, `sf_125_132` 0.9081 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

### bcs_125_132

all families best case, 125 °C, 1.32 V.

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

### bcs_125_132 (`k_rf1044_p24n2`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.353 V; pin minimum 0.589 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.066 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.539 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.491 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.451 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.417 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0119 | 0.3980 | 0.6449 | -0.0004 | 0.4993 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.4023 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2708 | 0.0022 | 0.3831 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.1179 | 0.3827 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0403 | 0.3984 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0069 | 0.3994 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0005 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0005 | 0.3995 | 0.0001 |

### bcs_125_132 (`k_rf700_c2_30`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.246 V; pin minimum 0.589 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.447 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.394 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.357 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.330 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2088 | 0.2109 | 0.2011 | 0.1432 | 0.0125 | 0.4039 | 0.6682 | -0.0001 | 0.4992 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0009 | 0.3582 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.1953 | 0.0026 | 0.3830 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0548 | 0.3789 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0101 | 0.3948 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0008 | 0.3961 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### bcs_125_132 (`k_rf700_c2_42`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.297 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.638 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.583 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.546 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.520 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0123 | 0.4037 | 0.6639 | -0.0001 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0010 | 0.3867 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.2327 | 0.0008 | 0.3837 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0721 | 0.3609 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0135 | 0.3942 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3960 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### bcs_125_132 (`k_rf700_cf50`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.300 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.139 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.713 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.648 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.601 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.568 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0123 | 0.4058 | 0.6895 | -0.0001 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0010 | 0.3900 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.2379 | 0.0007 | 0.3838 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0823 | 0.3395 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0194 | 0.3931 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0018 | 0.3959 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### bcs_125_132 (`k_rf775`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.297 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.677 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.620 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.580 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.551 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2088 | 0.2109 | 0.2011 | 0.1432 | 0.0124 | 0.4024 | 0.6682 | -0.0001 | 0.4992 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0009 | 0.3843 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2330 | 0.0008 | 0.3837 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0788 | 0.3486 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0173 | 0.3935 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0015 | 0.3960 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### bcs_125_132 (`k_rf850_n2`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.284 V; pin minimum 0.581 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.328 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.283 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.249 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.219 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2088 | 0.2110 | 0.2011 | 0.1432 | 0.0122 | 0.3992 | 0.6398 | -0.0003 | 0.4992 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.3733 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2219 | 0.0047 | 0.3821 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0647 | 0.3934 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0139 | 0.3986 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0013 | 0.3990 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3990 | 0.0001 |

### bcs_125_132 (`k_rf850_n4`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.298 V; pin minimum 0.590 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.521 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.471 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.434 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.405 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0120 | 0.4001 | 0.6503 | -0.0002 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.3806 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2316 | 0.0017 | 0.3833 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0754 | 0.3805 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0170 | 0.3968 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0016 | 0.3980 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3981 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3981 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3981 | 0.0001 |

### bcs_125_132 (`k_rf850_p24n4`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.315 V; pin minimum 0.589 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.480 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.433 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.398 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.368 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2089 | 0.2110 | 0.2012 | 0.1432 | 0.0121 | 0.4002 | 0.6518 | -0.0002 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.3880 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2434 | 0.0025 | 0.3830 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0925 | 0.3840 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0264 | 0.3979 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0034 | 0.3989 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0005 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0005 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0005 | 0.3990 | 0.0001 |

### bcs_125_132 (`n_rf700_n2`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.298 V; pin minimum 0.586 V, maximum 1.316 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.015 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.532 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.435 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.350 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.277 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0130 | 0.4188 | 0.8605 | -0.0002 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0015 | 0.5606 | -0.0000 | 0.3841 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.3093 | 0.0003 | 0.3839 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0768 | 0.3903 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0130 | 0.3986 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0008 | 0.3990 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |

### bcs_125_132 (`n_rf850_n2`)

all families best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.360 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.032 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.813 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.699 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.598 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.509 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0127 | 0.4133 | 0.8525 | -0.0002 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0013 | 0.5952 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.3645 | 0.0001 | 0.3840 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0003 | 0.1239 | 0.3458 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0284 | 0.3978 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0026 | 0.3990 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |

### bcs_m40_108

all families best case, −40 °C, 1.08 V.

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

### bcs_m40_108 (`k_rf1044_p24n2`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.361 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.861 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.801 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.681 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.579 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1117 | 0.4786 | 0.7034 | -0.0001 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0006 | 0.4805 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3167 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0002 | 0.1218 | 0.3962 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0367 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0059 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf700_c2_30`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.259 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.439 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.345 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.289 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.284 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2377 | 0.1127 | 0.4870 | 0.6785 | -0.0001 | 0.4959 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0008 | 0.4201 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.2123 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0467 | 0.3998 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0078 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf700_c2_42`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.295 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.587 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.509 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.462 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.392 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1141 | 0.4908 | 0.6971 | -0.0001 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0009 | 0.4554 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.2574 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0596 | 0.3997 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0098 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0005 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf700_cf50`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.680 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.575 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.514 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.498 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0924 | 0.0934 | 0.0908 | 0.2377 | 0.1135 | 0.4895 | 0.6923 | -0.0001 | 0.4959 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0009 | 0.4547 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.2656 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0744 | 0.3991 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0155 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf775`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.311 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.643 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.546 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.518 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.463 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0923 | 0.0934 | 0.0908 | 0.2378 | 0.1130 | 0.4860 | 0.6898 | -0.0001 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0008 | 0.4527 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.2616 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0693 | 0.3994 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0134 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf850_n2`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.284 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.526 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.442 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.379 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.295 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0923 | 0.0934 | 0.0908 | 0.2378 | 0.1125 | 0.4838 | 0.6918 | -0.0001 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.4436 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.2481 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0623 | 0.3999 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0127 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0010 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf850_n4`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.304 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.518 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.480 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.402 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0923 | 0.0934 | 0.0908 | 0.2378 | 0.1128 | 0.4837 | 0.6906 | -0.0001 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.4515 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.2615 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0701 | 0.3997 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0147 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`k_rf850_p24n4`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.319 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.655 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.580 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.521 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.438 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0923 | 0.0934 | 0.0908 | 0.2378 | 0.1125 | 0.4843 | 0.6964 | -0.0001 | 0.4958 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0008 | 0.4602 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.2773 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0867 | 0.3995 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0219 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0026 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |

### bcs_m40_108 (`n_rf700_n2`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.230 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.009 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.428 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.282 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.179 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.102 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2377 | 0.1145 | 0.4973 | 0.7495 | -0.0001 | 0.4960 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0010 | 0.4855 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.2422 | -0.0001 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0452 | 0.3999 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0068 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### bcs_m40_108 (`n_rf850_n2`)

all families best case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.283 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.673 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.507 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.387 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.297 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2377 | 0.1128 | 0.4893 | 0.7432 | -0.0001 | 0.4960 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0009 | 0.5170 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3010 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0771 | 0.3997 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0155 | 0.4000 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### ff_125_132

fast MOS, 125 °C, 1.32 V.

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

### ff_125_132 (`k_rf1044_p24n2`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.101 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.830 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.775 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.731 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.689 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2164 | 0.2172 | 0.2090 | 0.1385 | 0.0059 | 0.4003 | 0.6552 | -0.0004 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4229 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3052 | 0.0008 | 0.3837 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1550 | 0.2875 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0638 | 0.3968 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0140 | 0.3993 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0008 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3995 | 0.0001 |

### ff_125_132 (`k_rf700_c2_30`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.299 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail -0.646 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.709 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.648 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.606 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.575 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2163 | 0.2171 | 0.2089 | 0.1385 | 0.0063 | 0.4058 | 0.6807 | -0.0001 | 0.4993 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0009 | 0.3847 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.2341 | 0.0008 | 0.3837 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.0832 | 0.3369 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0206 | 0.3928 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0020 | 0.3959 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_125_132 (`k_rf700_c2_42`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.351 V; pin minimum 0.593 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.945 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.882 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.840 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.810 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2162 | 0.2171 | 0.2088 | 0.1385 | 0.0063 | 0.4052 | 0.6719 | -0.0001 | 0.4993 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0010 | 0.4105 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.2718 | 0.0003 | 0.3839 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1023 | 0.1070 | 0.2156 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0279 | 0.3910 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0026 | 0.3958 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_125_132 (`k_rf700_cf50`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.353 V; pin minimum 0.593 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.036 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.960 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.907 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.867 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2164 | 0.2172 | 0.2090 | 0.1385 | 0.0062 | 0.4073 | 0.7012 | -0.0001 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0010 | 0.4139 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.2761 | 0.0002 | 0.3839 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1114 | 0.0535 | 0.3348 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0368 | 0.3882 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0047 | 0.3956 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_125_132 (`k_rf775`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.350 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.987 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.921 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.876 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.842 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2162 | 0.2170 | 0.2088 | 0.1385 | 0.0063 | 0.4042 | 0.6783 | -0.0001 | 0.4992 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0009 | 0.4077 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.2707 | 0.0003 | 0.3839 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1065 | 0.0741 | 0.2962 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0334 | 0.3894 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0038 | 0.3957 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3961 | 0.0001 |

### ff_125_132 (`k_rf850_n2`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.340 V; pin minimum 0.591 V, maximum 1.316 V; `cmp` crosses half-rail at 0.189 µs and 1.258 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.587 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.536 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.497 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.463 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2163 | 0.2172 | 0.2089 | 0.1385 | 0.0060 | 0.4016 | 0.6519 | -0.0003 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.3989 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.2619 | 0.0014 | 0.3835 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.0994 | 0.3798 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0274 | 0.3978 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0033 | 0.3989 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0004 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3990 | 0.0001 |

### ff_125_132 (`k_rf850_n4`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.351 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.815 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.756 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.713 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.679 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2162 | 0.2170 | 0.2088 | 0.1385 | 0.0062 | 0.4021 | 0.6613 | -0.0002 | 0.4992 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.4050 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.2705 | 0.0005 | 0.3838 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1110 | 0.3064 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0328 | 0.3949 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0041 | 0.3978 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0004 | 0.3981 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3981 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3981 | 0.0001 |

### ff_125_132 (`k_rf850_p24n4`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.365 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail -0.657 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.754 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.701 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.660 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.625 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2163 | 0.2171 | 0.2089 | 0.1385 | 0.0061 | 0.4022 | 0.6622 | -0.0002 | 0.4993 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.4109 | 0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.2801 | 0.0008 | 0.3837 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1272 | 0.3357 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0447 | 0.3964 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0076 | 0.3988 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0005 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0005 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0005 | 0.3990 | 0.0001 |

### ff_125_132 (`n_rf700_n2`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.592 V, maximum 1.316 V; `cmp` crosses half-rail at 0.191 µs and 1.258 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.191 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.839 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.725 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.625 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.536 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5462 | 0.2162 | 0.2171 | 0.2089 | 0.1385 | 0.0069 | 0.4182 | 0.8644 | -0.0002 | 0.4993 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0014 | 0.6071 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0009 | 0.3734 | 0.0000 | 0.3840 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1274 | 0.3339 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0289 | 0.3977 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0025 | 0.3990 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |

### ff_125_132 (`n_rf850_n2`)

fast MOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.428 V; pin minimum 0.593 V, maximum 1.316 V; `cmp` crosses half-rail at 0.191 µs and 1.258 µs from the fall; smallest pin margin above half-rail -0.033 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.316 V; `cmp` crosses half-rail at 0.191 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.180 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.043 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.922 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.815 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5462 | 0.2163 | 0.2172 | 0.2089 | 0.1385 | 0.0066 | 0.4133 | 0.8552 | -0.0002 | 0.4994 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0012 | 0.6360 | -0.0000 | 0.3840 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.4253 | 0.0000 | 0.3840 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1796 | 0.0185 | 0.3743 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0558 | 0.3949 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0072 | 0.3988 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |

### fs_125_132

fast NMOS, slow PMOS, 125 °C, 1.32 V.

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

### fs_125_132 (`k_rf1044_p24n2`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.430 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.191 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.476 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.104 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.191 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.165 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.075 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.002 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.944 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0099 | 0.4168 | 0.7019 | -0.0003 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0008 | 0.4622 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3328 | 0.0001 | 0.3827 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1568 | 0.0250 | 0.3676 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0655 | 0.3951 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0135 | 0.3992 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0004 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0003 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0003 | 0.3995 | 0.0001 |

### fs_125_132 (`k_rf700_c2_30`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.315 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.934 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.827 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.753 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.704 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1497 | 0.1443 | 0.1552 | 0.0105 | 0.4262 | 0.7268 | -0.0001 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0011 | 0.4182 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.2513 | 0.0001 | 0.3827 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.0795 | 0.1359 | 0.1850 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0211 | 0.3913 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0019 | 0.3955 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |

### fs_125_132 (`k_rf700_c2_42`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.373 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.162 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.054 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.980 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.932 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5508 | 0.1502 | 0.1498 | 0.1444 | 0.1552 | 0.0102 | 0.4254 | 0.7172 | -0.0001 | 0.5305 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0011 | 0.4469 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.2923 | 0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1012 | 0.0257 | 0.3673 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0283 | 0.3887 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0025 | 0.3954 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |

### fs_125_132 (`k_rf700_cf50`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.298 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.171 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.080 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.019 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1497 | 0.1442 | 0.1552 | 0.0108 | 0.4281 | 0.7459 | -0.0001 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0012 | 0.4504 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0008 | 0.2986 | 0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1140 | 0.0141 | 0.3752 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0382 | 0.3837 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0047 | 0.3950 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |

### fs_125_132 (`k_rf775`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.372 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.233 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.116 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.036 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.982 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1501 | 0.1497 | 0.1443 | 0.1552 | 0.0102 | 0.4237 | 0.7244 | -0.0001 | 0.5304 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0010 | 0.4442 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.2926 | 0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1075 | 0.0189 | 0.3721 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0344 | 0.3859 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0038 | 0.3952 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3957 | 0.0001 |

### fs_125_132 (`k_rf850_n2`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.362 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.841 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.754 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.690 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.642 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1497 | 0.1443 | 0.1552 | 0.0100 | 0.4196 | 0.7001 | -0.0003 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.4353 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.2829 | 0.0001 | 0.3827 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1047 | 0.3275 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0285 | 0.3973 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0033 | 0.3988 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3989 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3989 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3989 | 0.0001 |

### fs_125_132 (`k_rf850_n4`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.374 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.070 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.969 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.897 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.845 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5508 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0102 | 0.4203 | 0.7085 | -0.0002 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.4417 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.2926 | 0.0000 | 0.3827 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1098 | 0.0432 | 0.3523 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0339 | 0.3934 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0041 | 0.3976 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3979 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3979 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3979 | 0.0001 |

### fs_125_132 (`k_rf850_p24n4`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.388 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.281 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.027 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.937 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.869 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.819 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0102 | 0.4204 | 0.7089 | -0.0002 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.4482 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3036 | 0.0001 | 0.3827 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1228 | 0.0602 | 0.3340 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0446 | 0.3953 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0070 | 0.3987 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0003 | 0.3989 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3989 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3989 | 0.0001 |

### fs_125_132 (`n_rf700_n2`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.194 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.194 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.961 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.822 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.707 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.611 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1497 | 0.1442 | 0.1552 | 0.0118 | 0.4403 | 0.8740 | -0.0002 | 0.5303 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0016 | 0.6108 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0010 | 0.3736 | -0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1152 | 0.1139 | 0.2797 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0258 | 0.3975 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0020 | 0.3989 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0000 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0000 | 0.3990 | 0.0001 |

### fs_125_132 (`n_rf850_n2`)

fast NMOS, slow PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.430 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.193 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.282 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.193 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.327 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.163 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.025 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.910 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1502 | 0.1498 | 0.1444 | 0.1552 | 0.0110 | 0.4335 | 0.8655 | -0.0002 | 0.5305 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0014 | 0.6409 | -0.0000 | 0.3833 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.4274 | -0.0000 | 0.3828 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.1697 | 0.0068 | 0.3797 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0511 | 0.3940 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0061 | 0.3987 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3990 | 0.0001 |

### fs_m40_120

fast NMOS, slow PMOS, −40 °C, 1.20 V.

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

### fs_m40_120 (`k_rf1044_p24n2`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.450 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.740 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.489 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.276 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.095 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0355 | 0.2524 | 0.0289 | 0.4811 | 0.7626 | -0.0002 | 0.5409 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0008 | 0.5519 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3921 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1626 | 0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0646 | 0.3996 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0109 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf700_c2_30`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.348 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.140 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.859 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.698 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.617 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0355 | 0.2524 | 0.0306 | 0.4899 | 0.7372 | -0.0001 | 0.5409 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0011 | 0.4994 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.2878 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0757 | 0.1245 | 0.4010 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0177 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf700_c2_42`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.384 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.316 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.039 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.920 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.781 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0365 | 0.0360 | 0.0356 | 0.2524 | 0.0316 | 0.4932 | 0.7578 | -0.0001 | 0.5409 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0012 | 0.5342 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0007 | 0.3381 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0932 | 0.0287 | 0.4004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0227 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0016 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf700_cf50`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.490 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.177 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.001 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.922 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0366 | 0.0360 | 0.0357 | 0.2524 | 0.0310 | 0.4923 | 0.7554 | -0.0001 | 0.5410 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0012 | 0.5333 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0007 | 0.3452 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1113 | 0.0067 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0337 | 0.3998 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0035 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf775`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.404 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.411 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.115 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.964 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.882 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0365 | 0.0359 | 0.0355 | 0.2524 | 0.0309 | 0.4889 | 0.7510 | -0.0001 | 0.5409 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0010 | 0.5295 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0007 | 0.3394 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1026 | 0.0138 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0291 | 0.3998 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0026 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf850_n2`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.295 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.006 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.879 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.725 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0355 | 0.2524 | 0.0300 | 0.4861 | 0.7506 | -0.0001 | 0.5408 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.5215 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3264 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0999 | 0.0425 | 0.4005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0267 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0026 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf850_n4`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.397 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.400 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.102 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.980 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.838 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0366 | 0.0360 | 0.0356 | 0.2524 | 0.0303 | 0.4862 | 0.7506 | -0.0001 | 0.5409 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.5284 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3398 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1077 | 0.0162 | 0.4003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0307 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0031 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`k_rf850_p24n4`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.409 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.062 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.421 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.147 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.030 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.879 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0356 | 0.2524 | 0.0300 | 0.4865 | 0.7558 | -0.0001 | 0.5409 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0010 | 0.5354 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3540 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1214 | 0.0112 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0400 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0050 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`n_rf700_n2`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.304 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.020 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.144 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.819 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.611 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.465 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0328 | 0.5001 | 0.8193 | -0.0001 | 0.5411 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0013 | 0.5954 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0008 | 0.3458 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.0837 | 0.1089 | 0.4010 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0166 | 0.4000 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0010 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### fs_m40_120 (`n_rf850_n2`)

fast NMOS, slow PMOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.498 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.131 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.894 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.727 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0309 | 0.4919 | 0.8118 | -0.0001 | 0.5411 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0011 | 0.6207 | -0.0000 | 0.4145 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0007 | 0.4036 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1278 | 0.0049 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0344 | 0.3999 | 0.0003 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0033 | 0.4000 | 0.0003 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0003 |

### res_bcs_125_132

resistor and capacitor best case, 125 °C, 1.32 V.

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

### res_bcs_125_132 (`k_rf1044_p24n2`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.366 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.066 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.656 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.592 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.541 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.502 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1690 | 0.1610 | 0.1767 | 0.0156 | 0.4222 | 0.6860 | -0.0004 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.4266 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2859 | 0.0006 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0003 | 0.1203 | 0.3833 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0399 | 0.3991 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0067 | 0.3997 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0003 | 0.3997 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0003 | 0.3998 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0003 | 0.3998 | 0.0001 |

### res_bcs_125_132 (`k_rf700_c2_30`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.249 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.468 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.398 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.349 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.317 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5384 | 0.1677 | 0.1689 | 0.1610 | 0.1768 | 0.0166 | 0.4307 | 0.7101 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0012 | 0.3793 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2028 | 0.0012 | 0.3931 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0533 | 0.3880 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0096 | 0.3973 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0007 | 0.3980 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_bcs_125_132 (`k_rf700_c2_42`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.303 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.020 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.646 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.576 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.529 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.499 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1610 | 0.1768 | 0.0165 | 0.4302 | 0.7040 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0013 | 0.4090 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.2417 | 0.0003 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0696 | 0.3774 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0125 | 0.3970 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0008 | 0.3980 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_bcs_125_132 (`k_rf700_cf50`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.308 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.658 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.739 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.655 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.596 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.556 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5384 | 0.1678 | 0.1689 | 0.1610 | 0.1768 | 0.0166 | 0.4328 | 0.7312 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0013 | 0.4134 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.2494 | 0.0002 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0003 | 0.0821 | 0.3602 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0187 | 0.3963 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0017 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_bcs_125_132 (`k_rf775`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.305 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.696 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.620 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.568 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.535 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5384 | 0.1677 | 0.1689 | 0.1610 | 0.1768 | 0.0164 | 0.4285 | 0.7095 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0012 | 0.4070 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0007 | 0.2435 | 0.0003 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0775 | 0.3681 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0164 | 0.3966 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0013 | 0.3979 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_bcs_125_132 (`k_rf850_n2`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.292 V; pin minimum 0.596 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.399 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.340 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.297 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.264 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1610 | 0.1768 | 0.0160 | 0.4246 | 0.6823 | -0.0003 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.3957 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2321 | 0.0017 | 0.3930 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0656 | 0.3956 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0141 | 0.3992 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0013 | 0.3995 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |

### res_bcs_125_132 (`k_rf850_n4`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.306 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.573 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.505 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.457 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.424 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1690 | 0.1610 | 0.1768 | 0.0160 | 0.4254 | 0.6920 | -0.0002 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.4036 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2430 | 0.0006 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0757 | 0.3869 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0169 | 0.3983 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0015 | 0.3990 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |

### res_bcs_125_132 (`k_rf850_p24n4`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.555 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.492 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.445 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.412 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1610 | 0.1768 | 0.0162 | 0.4255 | 0.6929 | -0.0002 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0011 | 0.4113 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0007 | 0.2555 | 0.0008 | 0.3931 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0919 | 0.3885 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0252 | 0.3989 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0032 | 0.3995 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |

### res_bcs_125_132 (`n_rf700_n2`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.294 V; pin minimum 0.596 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.544 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.440 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.354 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.279 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1690 | 0.1610 | 0.1768 | 0.0177 | 0.4458 | 0.8731 | -0.0002 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0018 | 0.5676 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.3104 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0715 | 0.3946 | 0.0001 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0115 | 0.3993 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0006 | 0.3995 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |

### res_bcs_125_132 (`n_rf850_n2`)

resistor and capacitor best case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.360 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.831 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.708 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.604 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.514 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1690 | 0.1610 | 0.1768 | 0.0172 | 0.4392 | 0.8662 | -0.0002 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0016 | 0.6045 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.3688 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0003 | 0.1185 | 0.3622 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0257 | 0.3989 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0021 | 0.3995 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |

### res_bcs_m40_132

resistor and capacitor best case, −40 °C, 1.32 V.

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

### res_bcs_m40_132 (`k_rf1044_p24n2`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.416 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.113 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.891 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.755 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.703 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0253 | 0.4433 | 0.7289 | -0.0002 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0010 | 0.5073 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3298 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.1145 | 0.1416 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0350 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0048 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf700_c2_30`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.262 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.013 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.642 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.442 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.336 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.276 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0243 | 0.4508 | 0.7289 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0014 | 0.4519 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.2221 | -0.0002 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0486 | 0.3998 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0074 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf700_c2_42`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.335 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.780 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.585 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.473 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.408 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0241 | 0.4514 | 0.7343 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0015 | 0.4870 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0008 | 0.2671 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0617 | 0.3995 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0093 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf700_cf50`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.333 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.583 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.901 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.682 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.556 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.481 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0243 | 0.4514 | 0.7363 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0015 | 0.4869 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0008 | 0.2788 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0766 | 0.3541 | 0.0135 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0152 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0011 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf775`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.330 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.849 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.640 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.524 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.450 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0249 | 0.4483 | 0.7269 | -0.0001 | 0.5370 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0013 | 0.4831 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.2721 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0721 | 0.3981 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0128 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf850_n2`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.760 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.553 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.427 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.349 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0562 | 0.0555 | 0.2736 | -0.0250 | 0.4456 | 0.7172 | -0.0001 | 0.5368 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0012 | 0.4726 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.2582 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0648 | 0.3998 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0122 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf850_n4`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.340 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.839 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.629 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.504 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.425 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0251 | 0.4459 | 0.7207 | -0.0001 | 0.5370 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0012 | 0.4805 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.2719 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0730 | 0.3991 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0140 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0010 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`k_rf850_p24n4`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.364 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.869 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.669 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.550 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.478 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5343 | 0.0568 | 0.0562 | 0.0555 | 0.2736 | -0.0249 | 0.4464 | 0.7261 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0012 | 0.4894 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.2889 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0900 | 0.3937 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0202 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0020 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`n_rf700_n2`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.256 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.010 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.749 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.507 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.345 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.227 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0569 | 0.0563 | 0.0556 | 0.2736 | -0.0214 | 0.4650 | 0.8783 | -0.0001 | 0.5369 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0018 | 0.5963 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0009 | 0.3057 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0573 | 0.3998 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0077 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_bcs_m40_132 (`n_rf850_n2`)

resistor and capacitor best case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.333 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.039 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.764 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.579 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.447 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0570 | 0.0564 | 0.0556 | 0.2736 | -0.0228 | 0.4582 | 0.8717 | -0.0001 | 0.5371 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0016 | 0.6299 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0009 | 0.3732 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0935 | 0.2072 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0181 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### res_wcs_125_132

resistor and capacitor worst case, 125 °C, 1.32 V.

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

### res_wcs_125_132 (`k_rf1044_p24n2`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.464 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.145 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.320 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.235 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.169 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.117 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | -0.0005 | 0.4215 | 0.7045 | -0.0003 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0008 | 0.4657 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3543 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1950 | 0.0135 | 0.3904 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.0938 | 0.3941 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0250 | 0.3994 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0011 | 0.3997 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3997 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3997 | 0.0001 |

### res_wcs_125_132 (`k_rf700_c2_30`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.358 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.028 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.934 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.870 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.830 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | 0.0001 | 0.4286 | 0.7341 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0011 | 0.4303 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.2823 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1080 | 0.0760 | 0.3640 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0352 | 0.3936 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0046 | 0.3977 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_125_132 (`k_rf700_c2_42`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.414 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.296 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.202 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.140 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.102 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | 0.0000 | 0.4275 | 0.7196 | -0.0001 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0012 | 0.4552 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0008 | 0.3217 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.1390 | 0.0131 | 0.3906 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0472 | 0.3903 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0061 | 0.3976 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_125_132 (`k_rf700_cf50`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.415 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.089 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.429 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.317 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.236 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.185 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5726 | 0.1821 | 0.1813 | 0.1758 | 0.1682 | 0.0001 | 0.4300 | 0.7535 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0012 | 0.4589 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0008 | 0.3264 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.1507 | 0.0081 | 0.3917 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.0597 | 0.3847 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0102 | 0.3972 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_125_132 (`k_rf775`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.411 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.084 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.357 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.255 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.187 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.143 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | -0.0001 | 0.4264 | 0.7290 | -0.0001 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0011 | 0.4520 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3200 | 0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1434 | 0.0109 | 0.3911 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0543 | 0.3875 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0084 | 0.3974 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3980 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3980 | 0.0001 |

### res_wcs_125_132 (`k_rf850_n2`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.404 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.074 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.976 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 1.897 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.839 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.797 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1819 | 0.1812 | 0.1757 | 0.1682 | -0.0002 | 0.4235 | 0.7041 | -0.0003 | 0.5227 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0009 | 0.4444 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3127 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1384 | 0.1219 | 0.3292 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0479 | 0.3976 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0078 | 0.3994 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |

### res_wcs_125_132 (`k_rf850_n4`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.415 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.084 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.210 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.118 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.054 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.011 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1820 | 0.1813 | 0.1758 | 0.1682 | -0.0003 | 0.4241 | 0.7128 | -0.0002 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.4497 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3208 | 0.0000 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1472 | 0.0207 | 0.3887 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0550 | 0.3938 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0093 | 0.3987 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3990 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3990 | 0.0001 |

### res_wcs_125_132 (`k_rf850_p24n4`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.426 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.107 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.163 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.080 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.019 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.976 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1758 | 0.1682 | -0.0003 | 0.4241 | 0.7122 | -0.0002 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.4548 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3295 | 0.0001 | 0.3932 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1591 | 0.0283 | 0.3865 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0675 | 0.3953 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0142 | 0.3992 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0005 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3995 | 0.0001 |

### res_wcs_125_132 (`n_rf700_n2`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.437 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.198 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.198 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.196 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.051 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.930 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.826 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1758 | 0.1682 | 0.0008 | 0.4393 | 0.8818 | -0.0002 | 0.5228 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0017 | 0.6540 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0011 | 0.4350 | -0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.1745 | 0.0142 | 0.3906 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0502 | 0.3974 | 0.0001 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0058 | 0.3994 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |

### res_wcs_125_132 (`n_rf850_n2`)

resistor and capacitor worst case, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.494 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.198 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.097 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.198 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.608 µs | 0.0002 V | 0.0002 V | 0.0001 V | 9.90 ns |
| 0.45 V | 2.435 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 2.289 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.162 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1821 | 0.1814 | 0.1758 | 0.1682 | 0.0003 | 0.4339 | 0.8729 | -0.0002 | 0.5229 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0014 | 0.6790 | -0.0000 | 0.3933 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.4843 | -0.0000 | 0.3933 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2361 | 0.0015 | 0.3930 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.0891 | 0.3897 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0147 | 0.3992 | 0.0001 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3995 | 0.0001 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3995 | 0.0001 |

### sf_125_132

slow NMOS, fast PMOS, 125 °C, 1.32 V.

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

### sf_125_132 (`k_rf1044_p24n2`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.407 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.100 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.778 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.721 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.673 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.637 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0016 | 0.4224 | 0.6904 | -0.0004 | 0.5144 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0009 | 0.4351 | 0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3144 | 0.0006 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1581 | 0.3693 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0628 | 0.3992 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0143 | 0.3998 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0007 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0004 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0004 | 0.3999 | 0.0002 |

### sf_125_132 (`k_rf700_c2_30`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.297 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.554 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.493 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.450 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.423 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2015 | 0.2026 | 0.1940 | 0.1902 | 0.0019 | 0.4289 | 0.7207 | -0.0001 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0013 | 0.3975 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0008 | 0.2397 | 0.0008 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.0796 | 0.3874 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0189 | 0.3984 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0019 | 0.3991 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |

### sf_125_132 (`k_rf700_c2_42`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.352 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.768 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.708 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.667 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.641 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0020 | 0.4280 | 0.7084 | -0.0001 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0014 | 0.4236 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0009 | 0.2789 | 0.0002 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1037 | 0.3660 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0249 | 0.3980 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0024 | 0.3990 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |

### sf_125_132 (`k_rf700_cf50`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.354 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.858 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.784 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.732 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.696 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5601 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0021 | 0.4304 | 0.7411 | -0.0001 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0014 | 0.4284 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0009 | 0.2849 | 0.0002 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0004 | 0.1163 | 0.3290 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0343 | 0.3973 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0045 | 0.3990 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3991 | 0.0002 |

### sf_125_132 (`k_rf775`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.351 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.807 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.743 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.697 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.668 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0019 | 0.4270 | 0.7164 | -0.0001 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0012 | 0.4207 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0008 | 0.2779 | 0.0002 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1104 | 0.3519 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0304 | 0.3977 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0036 | 0.3990 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3991 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3991 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3991 | 0.0002 |

### sf_125_132 (`k_rf850_n2`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.342 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.513 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.459 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.417 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.387 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5601 | 0.2014 | 0.2025 | 0.1939 | 0.1902 | 0.0018 | 0.4241 | 0.6892 | -0.0003 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.4114 | 0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.2698 | 0.0011 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.0983 | 0.3942 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0275 | 0.3995 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0035 | 0.3998 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3998 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3998 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3998 | 0.0002 |

### sf_125_132 (`k_rf850_n4`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.354 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.691 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.632 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.588 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.559 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0017 | 0.4247 | 0.6987 | -0.0002 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.4174 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.2782 | 0.0004 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1098 | 0.3809 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0316 | 0.3988 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0042 | 0.3995 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3996 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3996 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3996 | 0.0002 |

### sf_125_132 (`k_rf850_p24n4`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.367 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.070 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.667 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.611 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.567 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.537 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2014 | 0.2025 | 0.1939 | 0.1902 | 0.0018 | 0.4247 | 0.6985 | -0.0002 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.4236 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0008 | 0.2884 | 0.0006 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1264 | 0.3830 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0429 | 0.3991 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0075 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0004 | 0.3998 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0004 | 0.3998 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0004 | 0.3998 | 0.0002 |

### sf_125_132 (`n_rf700_n2`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.370 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.752 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.642 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.547 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.463 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0029 | 0.4399 | 0.8799 | -0.0002 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0020 | 0.6184 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0012 | 0.3797 | 0.0000 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0004 | 0.1230 | 0.3851 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0267 | 0.3995 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0022 | 0.3998 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3998 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3998 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3998 | 0.0002 |

### sf_125_132 (`n_rf850_n2`)

slow NMOS, fast PMOS, 125 °C, 1.32 V.

- **dip**: `flt` minimum 0.431 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.657 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.077 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.946 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.832 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.731 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0025 | 0.4349 | 0.8721 | -0.0002 | 0.5145 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0017 | 0.6487 | -0.0000 | 0.3977 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.4332 | -0.0000 | 0.3977 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.1785 | 0.0367 | 0.3949 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0521 | 0.3988 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0064 | 0.3997 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3998 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3998 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3998 | 0.0002 |

### ss_m40_120

slow MOS, −40 °C, 1.20 V.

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

### ss_m40_120 (`k_rf1044_p24n2`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.451 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.086 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.080 µs | 0.3624 V | 0.3624 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.674 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.353 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.097 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0240 | 0.0230 | 0.0232 | 0.3055 | -0.0469 | 0.4534 | 0.7787 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3792 | 0.0025 | 0.5671 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.4013 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1641 | -0.0057 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0663 | 0.3672 | 0.2253 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0109 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf700_c2_30`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.346 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.451 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 1.968 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.724 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.590 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0242 | 0.0232 | 0.0234 | 0.3055 | -0.0454 | 0.4630 | 0.7716 | -0.0001 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3791 | 0.0035 | 0.5357 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.3057 | -0.0001 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.0769 | 0.0449 | 0.4018 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0192 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf700_c2_42`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.621 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.140 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.952 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.750 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0233 | 0.3055 | -0.0448 | 0.4640 | 0.7789 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3792 | 0.0037 | 0.5651 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0017 | 0.3560 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.0962 | 0.0077 | 0.4014 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0247 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0017 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf700_cf50`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.818 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.291 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.021 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.895 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0241 | 0.0231 | 0.0234 | 0.3055 | -0.0450 | 0.4647 | 0.7868 | -0.0001 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3791 | 0.0037 | 0.5648 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0017 | 0.3642 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1152 | -0.0017 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0362 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0036 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf775`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.721 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.219 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.979 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.852 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5240 | 0.0241 | 0.0231 | 0.0233 | 0.3055 | -0.0455 | 0.4611 | 0.7794 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3791 | 0.0033 | 0.5575 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.3549 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1046 | 0.0023 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0310 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0027 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf850_n2`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.374 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.038 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.630 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.155 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.965 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.746 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0232 | 0.3055 | -0.0458 | 0.4584 | 0.7753 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3792 | 0.0030 | 0.5481 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.3423 | -0.0001 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1045 | 0.0083 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0288 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0027 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf850_n4`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.396 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.722 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.229 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.044 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.833 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0241 | 0.0231 | 0.0233 | 0.3055 | -0.0459 | 0.4584 | 0.7763 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3792 | 0.0030 | 0.5536 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.3540 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1108 | 0.0022 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0327 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0032 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`k_rf850_p24n4`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.409 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.732 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.268 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.085 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.866 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0232 | 0.3055 | -0.0458 | 0.4586 | 0.7782 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3792 | 0.0030 | 0.5598 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.3686 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1247 | -0.0010 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0425 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0049 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`n_rf700_n2`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.301 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.497 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 1.979 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.687 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.490 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0243 | 0.0232 | 0.0235 | 0.3055 | -0.0446 | 0.4676 | 0.8197 | -0.0001 | 0.5545 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0287 | 0.0148 | 0.2961 | 0.3790 | 0.0044 | 0.6597 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0018 | 0.3881 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.0942 | 0.0155 | 0.4014 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0194 | 0.4000 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0011 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_120 (`n_rf850_n2`)

slow MOS, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.374 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.038 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.874 µs | 0.0017 V | 0.0017 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.301 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.971 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.745 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5240 | 0.0242 | 0.0232 | 0.0235 | 0.3055 | -0.0458 | 0.4610 | 0.8125 | -0.0001 | 0.5545 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3790 | 0.0037 | 0.6753 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0017 | 0.4409 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1403 | -0.0053 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0393 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0036 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132

slow MOS, −40 °C, 1.32 V.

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

### ss_m40_132 (`k_rf1044_p24n2`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.486 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.094 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.088 µs | 0.3698 V | 0.3698 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.577 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.311 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.184 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0277 | 0.0265 | 0.0268 | 0.3066 | -0.0847 | 0.4401 | 0.7798 | -0.0002 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0033 | 0.5735 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.4065 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1667 | -0.0055 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0672 | 0.3621 | 0.2673 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0111 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf700_c2_30`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.332 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.460 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 1.966 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.721 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.569 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0277 | 0.0266 | 0.0268 | 0.3066 | -0.0841 | 0.4466 | 0.7689 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3649 | 0.0047 | 0.5449 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.3129 | -0.0001 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.0786 | 0.0390 | 0.4018 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0197 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf700_c2_42`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.416 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.629 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.137 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.895 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.781 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0277 | 0.0266 | 0.0268 | 0.3066 | -0.0833 | 0.4481 | 0.7843 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3293 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0049 | 0.5734 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0017 | 0.3629 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.0984 | 0.0056 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0253 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0017 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf700_cf50`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.413 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.826 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.290 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.018 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.848 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0277 | 0.0266 | 0.0269 | 0.3066 | -0.0838 | 0.4485 | 0.7915 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3649 | 0.0049 | 0.5726 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0017 | 0.3704 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1174 | -0.0023 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0369 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0037 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf775`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.422 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.728 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.218 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.959 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.801 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0277 | 0.0266 | 0.0269 | 0.3066 | -0.0840 | 0.4454 | 0.7809 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3650 | 0.0044 | 0.5650 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.3611 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1068 | 0.0010 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0317 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0027 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf850_n2`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.408 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.041 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.638 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.147 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.893 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.770 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0277 | 0.0265 | 0.0268 | 0.3066 | -0.0842 | 0.4430 | 0.7724 | -0.0001 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3652 | 0.0039 | 0.5558 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.3487 | -0.0001 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1066 | 0.0062 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0294 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0027 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf850_n4`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.429 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.730 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.227 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.969 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.820 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0277 | 0.0266 | 0.0269 | 0.3066 | -0.0843 | 0.4432 | 0.7755 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3650 | 0.0039 | 0.5609 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.3604 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1130 | 0.0010 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0334 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0032 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`k_rf850_p24n4`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.442 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.063 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.740 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.262 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.012 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.894 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0277 | 0.0266 | 0.0268 | 0.3066 | -0.0841 | 0.4435 | 0.7794 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0040 | 0.5671 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.3746 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1271 | -0.0020 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0433 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0050 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`n_rf700_n2`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.334 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.572 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.049 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.757 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.558 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0277 | 0.0266 | 0.0269 | 0.3066 | -0.0817 | 0.4561 | 0.8842 | -0.0001 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3291 | 0.0159 | 0.0280 | 0.0155 | 0.2961 | 0.3651 | 0.0062 | 0.7179 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0020 | 0.4293 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1065 | 0.0024 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0221 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### ss_m40_132 (`n_rf850_n2`)

slow MOS, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.412 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.963 µs | 0.0965 V | 0.0965 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.387 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.055 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.826 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0278 | 0.0267 | 0.0270 | 0.3066 | -0.0829 | 0.4501 | 0.8766 | -0.0001 | 0.5631 |
| 0.5 µs | 0.4000 | 0.3292 | 0.0159 | 0.0280 | 0.0156 | 0.2961 | 0.3649 | 0.0052 | 0.7326 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0019 | 0.4813 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1578 | -0.0051 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0445 | 0.3952 | 0.0022 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0041 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### tt_27_120

typical point, 27 °C, 1.20 V.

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

### tt_27_120 (`k_rf1044_p24n2`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.451 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.101 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.164 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.064 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.993 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.983 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0969 | 0.0942 | 0.2321 | 0.0252 | 0.4482 | 0.7126 | -0.0002 | 0.5246 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.4977 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3557 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.1561 | 0.0313 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0604 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0121 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_120 (`k_rf700_c2_30`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail -0.599 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.713 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.612 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.546 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.504 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0969 | 0.0943 | 0.2321 | 0.0259 | 0.4569 | 0.7184 | -0.0001 | 0.5247 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0012 | 0.4462 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.2601 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.0775 | 0.3952 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0167 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0014 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_120 (`k_rf700_c2_42`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.391 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.898 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.803 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.744 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.720 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0969 | 0.0943 | 0.2321 | 0.0265 | 0.4574 | 0.7205 | -0.0001 | 0.5247 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0013 | 0.4776 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.3055 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.0994 | 0.3663 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0214 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0018 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_120 (`k_rf700_cf50`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.390 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.022 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.907 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.833 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.784 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0969 | 0.0942 | 0.2322 | 0.0265 | 0.4589 | 0.7358 | -0.0001 | 0.5246 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0013 | 0.4780 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.3116 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.1093 | 0.1623 | 0.3944 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0311 | 0.3996 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0036 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_120 (`k_rf775`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.395 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.965 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.861 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.794 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.751 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0969 | 0.0943 | 0.2321 | 0.0257 | 0.4549 | 0.7228 | -0.0001 | 0.5247 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.4746 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3068 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.1053 | 0.2589 | 0.3039 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0271 | 0.3997 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0028 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_120 (`k_rf850_n2`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.790 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.693 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.626 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.595 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0966 | 0.0969 | 0.0942 | 0.2321 | 0.0255 | 0.4516 | 0.7091 | -0.0002 | 0.5246 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.4679 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.2981 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1006 | 0.3954 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0258 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0029 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_120 (`k_rf850_n4`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.399 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.919 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.816 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.748 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.707 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0968 | 0.0942 | 0.2322 | 0.0258 | 0.4520 | 0.7136 | -0.0001 | 0.5245 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.4741 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3088 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.1094 | 0.3191 | 0.0101 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0292 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0034 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_120 (`k_rf850_p24n4`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.411 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.069 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.939 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.847 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.784 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.757 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0966 | 0.0969 | 0.0942 | 0.2321 | 0.0258 | 0.4523 | 0.7156 | -0.0001 | 0.5246 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.4808 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3211 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.1253 | 0.2922 | 0.1541 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0385 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0058 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_120 (`n_rf700_n2`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.782 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.626 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.508 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.414 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0968 | 0.0970 | 0.0943 | 0.2321 | 0.0280 | 0.4678 | 0.8186 | -0.0001 | 0.5247 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0015 | 0.5777 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.3448 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.0937 | 0.3970 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0183 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_120 (`n_rf850_n2`)

typical point, 27 °C, 1.20 V.

- **dip**: `flt` minimum 0.389 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail -0.597 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.098 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.919 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.782 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.672 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0968 | 0.0970 | 0.0943 | 0.2321 | 0.0267 | 0.4607 | 0.8112 | -0.0001 | 0.5247 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0013 | 0.6057 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.3985 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1384 | 0.0507 | 0.3998 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0370 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0041 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_132

typical, 27 °C, 1.32 V.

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

### tt_27_132 (`k_rf1044_p24n2`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.459 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.103 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.162 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.060 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.988 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.934 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0110 | 0.4388 | 0.7215 | -0.0002 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.4998 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3573 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.1569 | 0.0290 | 0.3997 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0608 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0121 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_132 (`k_rf700_c2_30`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.659 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.711 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.607 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.541 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.499 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0103 | 0.4458 | 0.7262 | -0.0001 | 0.5341 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0012 | 0.4491 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.2622 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.0783 | 0.3950 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0169 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0014 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_132 (`k_rf700_c2_42`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.388 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.896 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.799 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.739 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.702 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0101 | 0.4464 | 0.7329 | -0.0001 | 0.5341 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0013 | 0.4805 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.3078 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.0999 | 0.3546 | 0.0006 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0217 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0018 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_132 (`k_rf700_cf50`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.391 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.020 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.903 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.827 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.777 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1007 | 0.1003 | 0.0982 | 0.2332 | -0.0097 | 0.4478 | 0.7483 | -0.0001 | 0.5339 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0013 | 0.4809 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.3138 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.1098 | 0.1496 | 0.3962 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0314 | 0.3996 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0036 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_132 (`k_rf775`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.387 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.963 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.857 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.789 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.745 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0103 | 0.4442 | 0.7323 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.4771 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3088 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.1058 | 0.2488 | 0.3292 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0274 | 0.3997 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0028 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0002 |

### tt_27_132 (`k_rf850_n2`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.788 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.688 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.620 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.572 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5542 | 0.1007 | 0.1003 | 0.0982 | 0.2332 | -0.0106 | 0.4411 | 0.7148 | -0.0002 | 0.5339 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.4707 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3002 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1015 | 0.3952 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0260 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0029 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_132 (`k_rf850_n4`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.390 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.916 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.812 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.742 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.695 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0107 | 0.4417 | 0.7210 | -0.0001 | 0.5341 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.4767 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3107 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.1099 | 0.3079 | 0.0443 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0295 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0034 | 0.3999 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_132 (`k_rf850_p24n4`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.406 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.068 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.938 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.843 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.779 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.732 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0106 | 0.4419 | 0.7241 | -0.0001 | 0.5340 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.4834 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3231 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0003 | 0.1260 | 0.2830 | 0.2095 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0388 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0059 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_132 (`n_rf700_n2`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.353 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.853 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.696 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.576 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.480 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5543 | 0.1008 | 0.1004 | 0.0984 | 0.2331 | -0.0077 | 0.4596 | 0.8826 | -0.0001 | 0.5341 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0016 | 0.6259 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.3771 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1058 | 0.3934 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0206 | 0.3999 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### tt_27_132 (`n_rf850_n2`)

typical, 27 °C, 1.32 V.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.185 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.004 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.50 V | 1.864 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.753 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5542 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0086 | 0.4533 | 0.8747 | -0.0001 | 0.5341 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0014 | 0.6557 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.4331 | -0.0000 | 0.3997 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1546 | 0.0137 | 0.3998 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0416 | 0.3998 | 0.0002 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0045 | 0.4000 | 0.0002 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0002 |

### wcs_m40_108

all families worst case, −40 °C, 1.08 V.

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

### wcs_m40_108 (`k_rf1044_p24n2`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.465 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.113 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.704 µs | 0.4006 V | 0.4019 V | 0.0016 V | 9.90 ns |
| 0.45 V | 3.031 µs | 0.3245 V | 0.3245 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.614 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.323 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0246 | 0.0238 | 0.0239 | 0.3026 | -0.0123 | 0.4634 | 0.7278 | -0.0001 | 0.5451 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0024 | 0.6355 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4811 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2399 | -0.0009 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0999 | 0.0525 | 0.4007 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0246 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf700_c2_30`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.312 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.789 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.273 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.076 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.845 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0246 | 0.0238 | 0.0239 | 0.3026 | -0.0084 | 0.4812 | 0.7777 | -0.0001 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3211 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0031 | 0.5493 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.3487 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1087 | 0.0008 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0348 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0035 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf700_c2_42`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.405 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.312 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.081 µs | 0.3639 V | 0.3639 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.514 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.167 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.935 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0246 | 0.0238 | 0.0239 | 0.3026 | -0.0098 | 0.4762 | 0.7459 | -0.0000 | 0.5451 |
| 0.5 µs | 0.4000 | 0.3211 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0035 | 0.6144 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0018 | 0.4297 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1503 | -0.0040 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0488 | 0.3698 | 0.1957 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0050 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf700_cf50`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.312 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.070 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.221 µs | 0.4016 V | 0.4016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.671 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.411 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.148 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0245 | 0.0238 | 0.0238 | 0.3026 | -0.0083 | 0.4815 | 0.7813 | -0.0000 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3211 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0032 | 0.5759 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0017 | 0.4023 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1561 | -0.0032 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0568 | 0.2985 | 0.3928 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0085 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf775`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.060 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.105 µs | 0.3789 V | 0.3789 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.667 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.306 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.054 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0245 | 0.0237 | 0.0238 | 0.3026 | -0.0094 | 0.4768 | 0.7752 | -0.0000 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0029 | 0.5698 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.3949 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1443 | -0.0038 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0517 | 0.3623 | 0.2545 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0066 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf850_n2`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.117 µs | 0.3878 V | 0.3878 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.567 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.200 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.944 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0245 | 0.0238 | 0.0238 | 0.3026 | -0.0109 | 0.4706 | 0.7487 | -0.0001 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0028 | 0.6023 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.4185 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1595 | -0.0044 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0547 | 0.3590 | 0.2818 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0074 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf850_n4`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.168 µs | 0.3992 V | 0.3992 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.672 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.297 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.038 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0245 | 0.0237 | 0.0238 | 0.3026 | -0.0106 | 0.4717 | 0.7576 | -0.0000 | 0.5450 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0027 | 0.5855 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4109 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1592 | -0.0035 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0567 | 0.3348 | 0.3632 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0081 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`k_rf850_p24n4`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.429 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.080 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.221 µs | 0.4019 V | 0.4019 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.686 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.319 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.065 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0245 | 0.0238 | 0.0238 | 0.3026 | -0.0109 | 0.4705 | 0.7472 | -0.0001 | 0.5451 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3829 | 0.0028 | 0.6098 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.4374 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1823 | -0.0032 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0709 | 0.2926 | 0.3953 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0119 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`n_rf700_n2`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.336 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail -0.540 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.032 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.777 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.209 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.883 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.660 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0247 | 0.0239 | 0.0240 | 0.3026 | -0.0098 | 0.4775 | 0.7580 | -0.0001 | 0.5452 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3827 | 0.0035 | 0.6293 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0017 | 0.4045 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1244 | -0.0032 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0336 | 0.3999 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0030 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_108 (`n_rf850_n2`)

all families worst case, −40 °C, 1.08 V.

- **dip**: `flt` minimum 0.401 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.197 µs | 0.4015 V | 0.4015 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.568 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.197 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.941 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0247 | 0.0239 | 0.0240 | 0.3026 | -0.0116 | 0.4704 | 0.7507 | -0.0001 | 0.5452 |
| 0.5 µs | 0.4000 | 0.3213 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3826 | 0.0030 | 0.6398 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0016 | 0.4474 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1733 | -0.0037 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0585 | 0.3134 | 0.3866 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0080 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120

all families worst case, −40 °C, 1.20 V.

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

### wcs_m40_120 (`k_rf1044_p24n2`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.505 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.125 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.549 µs | 0.4010 V | 0.4019 V | 0.0016 V | 9.90 ns |
| 0.45 V | 3.089 µs | 0.4360 V | 0.4360 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.743 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.454 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0265 | 0.0267 | 0.3037 | -0.0669 | 0.4431 | 0.7799 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3647 | 0.0031 | 0.5877 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4429 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2147 | -0.0019 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0904 | 0.1008 | 0.4012 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0219 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf700_c2_30`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.416 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.801 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.272 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.999 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.842 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0276 | 0.0266 | 0.0268 | 0.3037 | -0.0658 | 0.4513 | 0.7780 | -0.0001 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3297 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0044 | 0.5612 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.3579 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1120 | -0.0007 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0359 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0036 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf700_c2_42`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.448 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.054 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.003 µs | 0.2072 V | 0.2072 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.478 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.267 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.039 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0265 | 0.0267 | 0.3037 | -0.0655 | 0.4517 | 0.7801 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3297 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0046 | 0.5873 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0017 | 0.4070 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1395 | -0.0042 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0455 | 0.3826 | 0.0248 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0046 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf700_cf50`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.237 µs | 0.4018 V | 0.4018 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.659 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.356 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.209 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0265 | 0.0267 | 0.3037 | -0.0654 | 0.4526 | 0.7920 | -0.0000 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3297 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0046 | 0.5866 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0018 | 0.4112 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1605 | -0.0030 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0578 | 0.2781 | 0.3982 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0088 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf775`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.467 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.068 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.119 µs | 0.3864 V | 0.3864 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.567 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.297 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.156 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0276 | 0.0266 | 0.0268 | 0.3037 | -0.0660 | 0.4494 | 0.7832 | -0.0001 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0041 | 0.5804 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0016 | 0.4037 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1484 | -0.0037 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0530 | 0.3530 | 0.3105 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0068 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf850_n2`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.444 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.065 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.032 µs | 0.2758 V | 0.2758 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.503 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.296 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.047 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0274 | 0.0265 | 0.0267 | 0.3037 | -0.0663 | 0.4469 | 0.7772 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0037 | 0.5721 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.3940 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1481 | -0.0045 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0508 | 0.3751 | 0.1015 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0069 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf850_n4`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.462 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.134 µs | 0.3925 V | 0.3925 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.591 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.379 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.144 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0266 | 0.0268 | 0.3037 | -0.0662 | 0.4471 | 0.7790 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0037 | 0.5765 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4037 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1557 | -0.0036 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0557 | 0.3470 | 0.3344 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0079 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`k_rf850_p24n4`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.470 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.089 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.136 µs | 0.3949 V | 0.3949 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.623 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.424 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.176 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0276 | 0.0266 | 0.0268 | 0.3037 | -0.0662 | 0.4472 | 0.7802 | -0.0001 | 0.5543 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0037 | 0.5817 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.4150 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1703 | -0.0039 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0680 | 0.3444 | 0.3446 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0111 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`n_rf700_n2`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.377 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.877 µs | 0.0017 V | 0.0017 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.302 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.973 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.747 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0267 | 0.0269 | 0.3037 | -0.0649 | 0.4551 | 0.8230 | -0.0001 | 0.5544 |
| 0.5 µs | 0.4000 | 0.3296 | 0.0167 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0055 | 0.6917 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0019 | 0.4506 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1426 | -0.0054 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0389 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0035 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_120 (`n_rf850_n2`)

all families worst case, −40 °C, 1.20 V.

- **dip**: `flt` minimum 0.444 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.316 µs | 0.4018 V | 0.4020 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.679 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.307 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.047 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0267 | 0.0269 | 0.3037 | -0.0661 | 0.4493 | 0.8152 | -0.0001 | 0.5545 |
| 0.5 µs | 0.4000 | 0.3297 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0045 | 0.7014 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0017 | 0.4932 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1980 | -0.0023 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0649 | 0.2084 | 0.4020 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0092 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132

all families worst case, −40 °C, 1.32 V.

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

### wcs_m40_132 (`k_rf1044_p24n2`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.542 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.137 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.554 µs | 0.4010 V | 0.4019 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.994 µs | 0.1744 V | 0.1744 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.687 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.555 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0326 | 0.0315 | 0.0318 | 0.3048 | -0.0969 | 0.4347 | 0.7835 | -0.0002 | 0.5628 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3478 | 0.0044 | 0.5923 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4466 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2171 | -0.0018 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0912 | 0.0951 | 0.4012 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0222 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf700_c2_30`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.808 µs | 0.0016 V | 0.0016 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.270 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 1.996 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.825 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0327 | 0.0316 | 0.0318 | 0.3048 | -0.0966 | 0.4406 | 0.7779 | -0.0001 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0065 | 0.5683 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0016 | 0.3636 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1141 | -0.0014 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0366 | 0.3998 | 0.0016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0037 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf700_c2_42`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.484 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.060 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.010 µs | 0.2268 V | 0.2268 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.475 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.207 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.077 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0328 | 0.0317 | 0.0319 | 0.3048 | -0.0959 | 0.4416 | 0.7889 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3478 | 0.0068 | 0.5940 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0018 | 0.4127 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1422 | -0.0042 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0463 | 0.3792 | 0.0627 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0047 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf700_cf50`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.477 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.077 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.243 µs | 0.4019 V | 0.4019 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.658 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.352 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.162 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0328 | 0.0317 | 0.0320 | 0.3048 | -0.0962 | 0.4423 | 0.7999 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0068 | 0.5929 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0018 | 0.4162 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1630 | -0.0029 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0583 | 0.2667 | 0.3998 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0089 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf775`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.485 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.126 µs | 0.3891 V | 0.3891 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.567 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.279 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.102 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0329 | 0.0318 | 0.0320 | 0.3048 | -0.0966 | 0.4394 | 0.7881 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3475 | 0.0060 | 0.5865 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0016 | 0.4087 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1508 | -0.0037 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0536 | 0.3460 | 0.3365 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0069 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf850_n2`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.477 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.038 µs | 0.2892 V | 0.2892 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.500 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.214 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.065 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5685 | 0.0327 | 0.0317 | 0.0319 | 0.3048 | -0.0967 | 0.4373 | 0.7783 | -0.0001 | 0.5629 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3477 | 0.0054 | 0.5783 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.3991 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1504 | -0.0045 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0516 | 0.3724 | 0.1405 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0070 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf850_n4`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.494 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.140 µs | 0.3944 V | 0.3944 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.590 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.300 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.125 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0328 | 0.0317 | 0.0320 | 0.3048 | -0.0967 | 0.4375 | 0.7817 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3477 | 0.0054 | 0.5826 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4087 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1581 | -0.0036 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0564 | 0.3387 | 0.3556 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0080 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`k_rf850_p24n4`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.504 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.097 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.143 µs | 0.3963 V | 0.3963 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.621 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.341 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.202 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0328 | 0.0317 | 0.0320 | 0.3048 | -0.0966 | 0.4377 | 0.7846 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3477 | 0.0055 | 0.5876 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.4198 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1728 | -0.0038 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0687 | 0.3349 | 0.3642 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0113 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`n_rf700_n2`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.415 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.965 µs | 0.1009 V | 0.1009 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.386 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.054 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.827 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0329 | 0.0318 | 0.0321 | 0.3048 | -0.0946 | 0.4486 | 0.8882 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3323 | 0.0171 | 0.0283 | 0.0167 | 0.2940 | 0.3478 | 0.0087 | 0.7493 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0021 | 0.4910 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.1602 | -0.0051 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0440 | 0.3951 | 0.0022 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0039 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |

### wcs_m40_132 (`n_rf850_n2`)

all families worst case, −40 °C, 1.32 V.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.422 µs | 0.4013 V | 0.4020 V | 0.0016 V | 9.90 ns |
| 0.45 V | 2.783 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.406 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.145 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0329 | 0.0318 | 0.0320 | 0.3048 | -0.0955 | 0.4433 | 0.8797 | -0.0001 | 0.5630 |
| 0.5 µs | 0.4000 | 0.3324 | 0.0171 | 0.0283 | 0.0167 | 0.2940 | 0.3477 | 0.0072 | 0.7597 | -0.0000 | 0.4269 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0019 | 0.5356 | -0.0000 | 0.4089 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0008 | 0.2225 | -0.0012 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0718 | 0.1339 | 0.4016 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0104 | 0.4000 | 0.0016 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0016 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0016 |
