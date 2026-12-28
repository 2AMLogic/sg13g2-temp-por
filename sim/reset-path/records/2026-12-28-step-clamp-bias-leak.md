# Record 2026-12-28-step-clamp-bias-leak: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 7 candidate(s) on the batch fleet: job `klt-sim-0e3937253d20`, c7i.4xlarge, pool of 8, 128 of 128 decks passed in 205 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Clamp on the filter node (XPK source flt, gate vdd, charging kx; XNK discharging flt), kx leaking through a copy of the bias gate (XNKL). Netlists f, n, o, p, q, r vary the clamp's sizes on csn_oa_w1_ianb20; x is f's clamp on the export's comparator.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `f`: SHA-256 `bbb785c2032ca4efc5ce574ee33aa395721370c30349213502316f7f5fd0c796` (`f.spice`)
- `n`: SHA-256 `db9e68d61ac6114795b28167e76fdfde4401493ee9025f3b86edb20f3caf390d` (`n.spice`)
- `o`: SHA-256 `58661a052ee643c10175dbda99063d4ee31e450a44212dbf73989b294f659854` (`o.spice`)
- `p`: SHA-256 `1e6167ee56723e2bbda67b9f82e2713ca7cffe9dcb22059746b2ed057f900e33` (`p.spice`)
- `q`: SHA-256 `236fc4af751c5d2a2fea2e01db04607006653c3c2e47372cf2df89be76aa2780` (`q.spice`)
- `r`: SHA-256 `2c6a8da7457bc2aa3acd718ea7e1649d7c4c40b0213d31b1fef60e53132a4351` (`r.spice`)
- `x`: SHA-256 `e64d8a62867e4e88ace3371c78955e30122679e17bf8d9c68900c2f07cb8edf2` (`x.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_m40_108` 0.9008 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `fs_m40_120` 0.9022 V, `fs_125_132` 0.9214 V, `ff_125_132` 0.9274 V, `bcs_125_132` 0.9258 V, `res_bcs_125_132` 0.9126 V, `res_bcs_m40_132` 0.9009 V, `tt_27_132` 0.9022 V, `res_wcs_125_132` 0.9136 V, `sf_125_132` 0.9081 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

### bcs_125_132

fast, hot, highest supply.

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

### bcs_125_132 (`f`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.261 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.790 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.677 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.595 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.531 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2084 | 0.2106 | 0.2006 | 0.1435 | 0.0125 | 0.3979 | 0.6510 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3535 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2217 | 0.0008 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0698 | 0.3374 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0143 | 0.3910 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`n`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.251 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.748 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.636 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.554 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.491 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2084 | 0.2106 | 0.2007 | 0.1435 | 0.0124 | 0.3968 | 0.6304 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3403 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2126 | 0.0010 | 0.3920 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0659 | 0.3478 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0135 | 0.3913 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`o`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.269 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.755 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.669 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.605 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.550 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2084 | 0.2106 | 0.2006 | 0.1435 | 0.0123 | 0.3923 | 0.5544 | -0.0004 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3452 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2154 | 0.0009 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0663 | 0.3469 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0132 | 0.3913 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0009 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`p`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.209 V; pin minimum 0.594 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.688 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.561 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.462 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.382 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2079 | 0.2102 | 0.2001 | 0.1440 | 0.0128 | 0.3974 | 0.6461 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3227 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0003 | 0.2002 | 0.0015 | 0.3919 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0607 | 0.3579 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0123 | 0.3916 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0009 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`q`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.259 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.779 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.667 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.586 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.523 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2084 | 0.2107 | 0.2007 | 0.1435 | 0.0124 | 0.3975 | 0.6424 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3502 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2194 | 0.0008 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0688 | 0.3404 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0140 | 0.3911 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`r`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.242 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.661 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.576 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.512 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.456 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2082 | 0.2104 | 0.2004 | 0.1437 | 0.0124 | 0.3906 | 0.5277 | -0.0004 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3171 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0003 | 0.1958 | 0.0017 | 0.3919 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0582 | 0.3618 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0115 | 0.3918 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0008 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`x`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.263 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.155 µs and 1.277 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.155 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.863 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.732 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.634 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.556 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5271 | 0.1966 | 0.2009 | 0.1894 | 0.1461 | 0.0605 | 0.4270 | 0.6507 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0165 | 0.3592 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0104 | 0.2302 | 0.0006 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0035 | 0.0776 | 0.2975 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0008 | 0.0170 | 0.3903 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0013 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3827 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### bcs_m40_108

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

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

### bcs_m40_108 (`f`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.629 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.667 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.668 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0915 | 0.0926 | 0.0899 | 0.2385 | 0.1168 | 0.4830 | 0.7198 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3515 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0003 | 0.1967 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0519 | 0.3997 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0108 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`n`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.537 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.600 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.500 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.630 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0915 | 0.0925 | 0.0899 | 0.2384 | 0.1168 | 0.4807 | 0.6945 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3411 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0003 | 0.1896 | 0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0499 | 0.3997 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0104 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`o`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.685 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.659 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.663 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0914 | 0.0925 | 0.0899 | 0.2384 | 0.1161 | 0.4795 | 0.6821 | -0.0002 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3715 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0003 | 0.2111 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0562 | 0.3996 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0117 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`p`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.320 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.415 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.553 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.656 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4824 | 0.0908 | 0.0919 | 0.0892 | 0.2389 | 0.1218 | 0.4850 | 0.7174 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.2783 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0002 | 0.1496 | 0.0020 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0384 | 0.3999 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0080 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`q`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.320 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.630 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.656 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.666 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0915 | 0.0926 | 0.0899 | 0.2385 | 0.1170 | 0.4829 | 0.7166 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3518 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0003 | 0.1969 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0520 | 0.3997 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0108 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`r`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.320 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.564 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.463 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.594 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.551 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0913 | 0.0923 | 0.0897 | 0.2384 | 0.1172 | 0.4759 | 0.6467 | -0.0002 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3287 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0002 | 0.1811 | 0.0001 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0474 | 0.3998 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0099 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`x`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.327 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.152 µs and 1.319 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.152 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.770 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.747 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.718 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.588 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4826 | 0.0886 | 0.0899 | 0.0871 | 0.2392 | 0.0465 | 0.4491 | 0.7198 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0197 | 0.3835 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0110 | 0.2265 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0030 | 0.0645 | 0.3993 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0007 | 0.0143 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0001 | 0.0012 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.3872 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### ff_125_132

fast MOS, hot, highest supply.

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

### ff_125_132 (`f`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.311 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.158 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.024 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.928 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.853 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2158 | 0.2167 | 0.2084 | 0.1389 | 0.0063 | 0.4006 | 0.6642 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.3755 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2584 | 0.0003 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1076 | 0.0342 | 0.3810 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0304 | 0.3852 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0033 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`n`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.301 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.105 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.974 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.878 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.806 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2159 | 0.2168 | 0.2085 | 0.1389 | 0.0062 | 0.3996 | 0.6446 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.3613 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2479 | 0.0003 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1020 | 0.0449 | 0.3751 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0286 | 0.3860 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0031 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`o`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.315 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.113 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.002 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.924 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.859 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2157 | 0.2166 | 0.2083 | 0.1389 | 0.0063 | 0.3953 | 0.5630 | -0.0004 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.3665 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2513 | 0.0003 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1029 | 0.0428 | 0.3764 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0283 | 0.3861 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0029 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`p`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.267 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.038 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.888 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.772 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.679 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2153 | 0.2162 | 0.2078 | 0.1393 | 0.0067 | 0.4002 | 0.6600 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2071 | 0.1349 | 0.1280 | 0.3904 | 0.0005 | 0.3439 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2351 | 0.0005 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.0950 | 0.0678 | 0.3576 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0264 | 0.3870 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0028 | 0.3937 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`q`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.309 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.038 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.144 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.012 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.916 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.843 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2158 | 0.2167 | 0.2084 | 0.1389 | 0.0063 | 0.4001 | 0.6560 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.3718 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2556 | 0.0003 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1061 | 0.0367 | 0.3798 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0299 | 0.3854 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0032 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`r`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.287 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.001 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.888 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.810 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.742 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2156 | 0.2165 | 0.2082 | 0.1390 | 0.0063 | 0.3940 | 0.5381 | -0.0004 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3374 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2298 | 0.0006 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0914 | 0.0887 | 0.3342 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0248 | 0.3876 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0026 | 0.3937 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`x`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.311 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.159 µs and 1.284 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.239 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.082 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.967 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.877 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5448 | 0.2029 | 0.2058 | 0.1961 | 0.1415 | 0.0493 | 0.4250 | 0.6637 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0157 | 0.3802 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0108 | 0.2656 | 0.0002 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0047 | 0.1155 | 0.0243 | 0.3853 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0014 | 0.0346 | 0.3831 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0002 | 0.0041 | 0.3934 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3832 | 0.0001 | 0.0001 | 0.3942 | 0.0002 |

### fs_125_132

the export's smallest dip margin.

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

### fs_125_132 (`f`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.318 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.431 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.221 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.071 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.963 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1493 | 0.1490 | 0.1435 | 0.1556 | 0.0110 | 0.4176 | 0.7178 | -0.0003 | 0.5319 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.3997 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.2715 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1084 | 0.0112 | 0.3890 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0322 | 0.3796 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0037 | 0.3927 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`n`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.306 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.383 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.174 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.023 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.917 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1496 | 0.1492 | 0.1438 | 0.1556 | 0.0104 | 0.4163 | 0.6977 | -0.0003 | 0.5322 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.3856 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2608 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1034 | 0.0139 | 0.3882 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0305 | 0.3809 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0035 | 0.3928 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`o`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.320 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.398 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.202 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.062 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.961 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5508 | 0.1494 | 0.1491 | 0.1436 | 0.1556 | 0.0103 | 0.4105 | 0.6222 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.3922 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.2655 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1052 | 0.0129 | 0.3885 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0308 | 0.3807 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0034 | 0.3928 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`p`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.261 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.294 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.063 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.889 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.757 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1487 | 0.1484 | 0.1429 | 0.1561 | 0.0117 | 0.4171 | 0.7146 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3610 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2419 | 0.0001 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.0946 | 0.0209 | 0.3859 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0275 | 0.3830 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0031 | 0.3929 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`q`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.317 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.039 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.423 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.214 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.065 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.958 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1494 | 0.1491 | 0.1436 | 0.1556 | 0.0108 | 0.4172 | 0.7104 | -0.0003 | 0.5321 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.3973 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.2697 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1075 | 0.0116 | 0.3889 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0319 | 0.3798 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0036 | 0.3927 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`r`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.282 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.189 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.283 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.080 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.933 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.824 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1492 | 0.1489 | 0.1434 | 0.1558 | 0.0104 | 0.4083 | 0.5961 | -0.0003 | 0.5319 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3596 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2406 | 0.0001 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.0937 | 0.0218 | 0.3855 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0270 | 0.3833 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0030 | 0.3929 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`x`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.282 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.558 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.313 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.141 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.012 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5500 | 0.1384 | 0.1393 | 0.1330 | 0.1581 | 0.0430 | 0.4448 | 0.7180 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0219 | 0.4093 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0148 | 0.2844 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0061 | 0.1199 | 0.0070 | 0.3901 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0019 | 0.0383 | 0.3738 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0003 | 0.0048 | 0.3924 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3676 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_m40_120

the step takes 29 µs on the fleet.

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

### fs_m40_120 (`f`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.484 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.318 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.286 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5225 | 0.0357 | 0.0351 | 0.0347 | 0.2533 | 0.0330 | 0.4857 | 0.7850 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0005 | 0.3410 | -0.0000 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0003 | 0.2045 | -0.0001 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0694 | 0.0511 | 0.4004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0197 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`n`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.447 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.966 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.189 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0356 | 0.0350 | 0.0346 | 0.2532 | 0.0335 | 0.4840 | 0.7585 | -0.0001 | 0.5403 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0005 | 0.3278 | -0.0000 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0003 | 0.1962 | -0.0001 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0665 | 0.0617 | 0.4005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0189 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0022 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`o`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.581 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.327 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.267 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5225 | 0.0356 | 0.0350 | 0.0346 | 0.2532 | 0.0323 | 0.4824 | 0.7429 | -0.0002 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0005 | 0.3738 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0003 | 0.2267 | -0.0001 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0773 | 0.0301 | 0.4003 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0221 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0025 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`p`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.155 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.155 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.120 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.107 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.248 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5225 | 0.0349 | 0.0343 | 0.0339 | 0.2538 | 0.0369 | 0.4880 | 0.7839 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0242 | 0.0349 | 0.0236 | 0.2459 | 0.4000 | 0.0003 | 0.2254 | -0.0001 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1368 | -0.0001 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0463 | 0.2209 | 0.3907 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0129 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`q`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.487 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.310 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.284 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5225 | 0.0356 | 0.0351 | 0.0347 | 0.2533 | 0.0330 | 0.4855 | 0.7823 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0005 | 0.3419 | -0.0000 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0003 | 0.2051 | -0.0001 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0696 | 0.0504 | 0.4004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0198 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`r`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.389 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.939 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.147 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0354 | 0.0348 | 0.0344 | 0.2532 | 0.0338 | 0.4801 | 0.7076 | -0.0002 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0005 | 0.3096 | -0.0000 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0003 | 0.1845 | -0.0002 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0623 | 0.0808 | 0.4005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0177 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0020 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`x`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.435 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.203 µs and 1.294 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.203 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 24.471 µs | 0.4000 V | 0.4000 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.532 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.390 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.170 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5232 | 0.0329 | 0.0324 | 0.0319 | 0.2542 | 0.0140 | 0.4740 | 0.7851 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0269 | 0.0330 | 0.0263 | 0.2460 | 0.1019 | 0.4318 | 0.4358 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1216 | 0.4224 | 0.4232 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1239 | 0.3998 | 0.3995 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1240 | 0.3748 | 0.3743 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1240 | 0.3339 | 0.3332 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1240 | 0.2334 | 0.2327 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1241 | 0.0497 | 0.0492 | 0.3992 | 0.0005 |
| 80 µs | 0.4000 | 0.3332 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.1242 | 0.0065 | 0.0061 | 0.4000 | 0.0005 |

### res_bcs_125_132

short filter, hot, highest supply.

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

### res_bcs_125_132 (`f`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.254 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.799 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.663 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.562 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.486 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1672 | 0.1684 | 0.1604 | 0.1771 | 0.0168 | 0.4230 | 0.6982 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.3687 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2283 | 0.0003 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0704 | 0.3602 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0151 | 0.3951 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0012 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`n`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.239 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.760 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.524 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.449 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0165 | 0.4216 | 0.6784 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.3561 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2192 | 0.0004 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0668 | 0.3666 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0143 | 0.3952 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0011 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`o`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.259 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.769 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.646 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.559 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.490 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1672 | 0.1684 | 0.1604 | 0.1771 | 0.0162 | 0.4159 | 0.5997 | -0.0004 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.3596 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2216 | 0.0004 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0676 | 0.3654 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0144 | 0.3952 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0011 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`p`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.202 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.015 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.702 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.550 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.429 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.336 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1667 | 0.1679 | 0.1598 | 0.1776 | 0.0176 | 0.4226 | 0.6951 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1638 | 0.1010 | 0.1647 | 0.3973 | 0.0007 | 0.3378 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0004 | 0.2063 | 0.0007 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0618 | 0.3733 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0132 | 0.3954 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0010 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`q`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.252 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.791 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.656 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.556 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.482 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0165 | 0.4225 | 0.6907 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.3662 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2265 | 0.0003 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0697 | 0.3617 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0149 | 0.3951 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0012 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`r`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.220 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.681 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.555 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.462 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.388 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1671 | 0.1683 | 0.1603 | 0.1773 | 0.0161 | 0.4141 | 0.5756 | -0.0004 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0007 | 0.3317 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0004 | 0.2019 | 0.0008 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0600 | 0.3753 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0128 | 0.3955 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0010 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`x`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.259 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.163 µs and 1.278 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.020 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.163 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.909 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.742 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.621 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.531 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.1560 | 0.1586 | 0.1496 | 0.1800 | 0.0530 | 0.4416 | 0.6985 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0249 | 0.3785 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0154 | 0.2425 | 0.0002 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0050 | 0.0817 | 0.2525 | 0.0325 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0012 | 0.0192 | 0.3944 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0001 | 0.0017 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3801 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_m40_132

short filter, cold, highest supply.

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

### res_bcs_m40_132 (`f`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.327 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.816 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.402 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.127 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.226 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0561 | 0.0556 | 0.0548 | 0.2740 | -0.0215 | 0.4447 | 0.7288 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.2995 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0003 | 0.1594 | -0.0003 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0422 | 0.3975 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0087 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`n`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.261 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.018 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.789 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.368 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.085 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.919 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0561 | 0.0556 | 0.0548 | 0.2739 | -0.0216 | 0.4430 | 0.7067 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.2893 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0003 | 0.1539 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0406 | 0.3994 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0084 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`o`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.888 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.517 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.331 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.334 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0562 | 0.0556 | 0.0548 | 0.2739 | -0.0229 | 0.4383 | 0.6437 | -0.0002 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3274 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0004 | 0.1751 | -0.0004 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0464 | 0.3529 | 0.0437 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0096 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`p`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.303 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.020 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.569 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.073 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.681 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.918 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0554 | 0.0549 | 0.0541 | 0.2744 | -0.0173 | 0.4461 | 0.7271 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0278 | 0.0561 | 0.0271 | 0.2648 | 0.4000 | 0.0004 | 0.2141 | -0.0002 | 0.4058 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.1153 | 0.0071 | 0.4005 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0298 | 0.3999 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0062 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`q`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.325 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.819 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.405 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.132 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.205 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0561 | 0.0556 | 0.0548 | 0.2739 | -0.0217 | 0.4444 | 0.7254 | -0.0001 | 0.5365 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.3008 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0003 | 0.1601 | -0.0003 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0424 | 0.3970 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0088 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`r`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.246 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.741 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.355 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.151 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.096 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0560 | 0.0555 | 0.0547 | 0.2740 | -0.0220 | 0.4364 | 0.6161 | -0.0002 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0005 | 0.2736 | -0.0001 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0003 | 0.1447 | 0.0003 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0380 | 0.3998 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0079 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`x`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.341 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.145 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.528 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.212 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.289 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5350 | 0.0517 | 0.0513 | 0.0504 | 0.2753 | 0.0123 | 0.4585 | 0.7289 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3038 | 0.0278 | 0.0559 | 0.0271 | 0.2651 | 0.3795 | 0.0617 | 0.3676 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0267 | 0.2171 | -0.0001 | 0.4004 |
| 2 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0068 | 0.0660 | 0.1787 | 0.4003 |
| 3.125 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0016 | 0.0161 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0001 | 0.0015 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3036 | 0.0277 | 0.0559 | 0.0271 | 0.2651 | 0.3796 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_wcs_125_132

long filter, hot, highest supply.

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

### res_wcs_125_132 (`f`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.357 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.067 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.570 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.383 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.244 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.143 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1813 | 0.1807 | 0.1750 | 0.1686 | 0.0002 | 0.4223 | 0.7197 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.4089 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2997 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1463 | 0.0062 | 0.3961 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0546 | 0.3802 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0091 | 0.3960 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`n`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.345 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.514 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.328 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.189 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.089 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1815 | 0.1809 | 0.1752 | 0.1686 | -0.0001 | 0.4214 | 0.7020 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3951 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2890 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1401 | 0.0080 | 0.3959 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0519 | 0.3822 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0087 | 0.3960 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`o`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.358 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.068 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.360 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.238 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.145 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1814 | 0.1807 | 0.1751 | 0.1686 | -0.0001 | 0.4171 | 0.6233 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.4000 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2925 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1419 | 0.0074 | 0.3960 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0525 | 0.3817 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0087 | 0.3960 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`p`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.307 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.054 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.440 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.230 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.068 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.941 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1807 | 0.1801 | 0.1744 | 0.1691 | 0.0007 | 0.4222 | 0.7175 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1118 | 0.1702 | 0.1083 | 0.1555 | 0.3966 | 0.0007 | 0.3778 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2754 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1321 | 0.0111 | 0.3956 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0483 | 0.3844 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0081 | 0.3961 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`q`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.355 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.067 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.558 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.372 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.235 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.136 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1814 | 0.1808 | 0.1751 | 0.1686 | 0.0001 | 0.4220 | 0.7131 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.4060 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2974 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1450 | 0.0065 | 0.3961 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0540 | 0.3806 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0090 | 0.3960 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`r`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.408 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.231 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.100 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.000 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1812 | 0.1806 | 0.1749 | 0.1688 | -0.0001 | 0.4159 | 0.6015 | -0.0004 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3710 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2699 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1288 | 0.0128 | 0.3954 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0468 | 0.3853 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0078 | 0.3961 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`x`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.358 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.174 µs and 1.291 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.070 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.174 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.696 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.472 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.312 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.189 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5720 | 0.1675 | 0.1683 | 0.1617 | 0.1716 | 0.0346 | 0.4350 | 0.7202 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0222 | 0.4146 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0162 | 0.3089 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0080 | 0.1575 | 0.0040 | 0.3963 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0032 | 0.0627 | 0.3724 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0006 | 0.0114 | 0.3957 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3813 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### sf_125_132

slow NMOS, fast PMOS, hot.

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

### sf_125_132 (`f`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.306 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.937 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.811 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.713 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.638 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2009 | 0.2020 | 0.1934 | 0.1905 | 0.0021 | 0.4230 | 0.7034 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0008 | 0.3845 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0006 | 0.2645 | 0.0002 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.1071 | 0.2511 | 0.1997 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0306 | 0.3964 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0037 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`n`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.295 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.893 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.767 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.670 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.594 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2008 | 0.2019 | 0.1933 | 0.1905 | 0.0023 | 0.4222 | 0.6861 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0008 | 0.3721 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2553 | 0.0003 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.1023 | 0.3279 | 0.0010 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0291 | 0.3966 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0036 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`o`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.308 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.659 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.038 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.893 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.784 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.703 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.640 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2009 | 0.2020 | 0.1934 | 0.1905 | 0.0018 | 0.4180 | 0.6051 | -0.0004 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0008 | 0.3724 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2555 | 0.0003 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.1022 | 0.3281 | 0.0010 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0291 | 0.3966 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0035 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`p`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.259 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.851 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.707 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.592 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.495 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2003 | 0.2015 | 0.1928 | 0.1911 | 0.0026 | 0.4230 | 0.7013 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1039 | 0.1958 | 0.1004 | 0.1765 | 0.3989 | 0.0008 | 0.3610 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2470 | 0.0004 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0977 | 0.3546 | 0.0006 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0277 | 0.3968 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0034 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`q`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.304 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.927 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.802 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.705 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.631 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2009 | 0.2020 | 0.1934 | 0.1905 | 0.0021 | 0.4227 | 0.6964 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0008 | 0.3818 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0006 | 0.2625 | 0.0002 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.1059 | 0.2644 | 0.1350 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0302 | 0.3965 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0037 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`r`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.280 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.802 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.687 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.600 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.531 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2007 | 0.2018 | 0.1932 | 0.1907 | 0.0020 | 0.4170 | 0.5851 | -0.0004 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3483 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2375 | 0.0005 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0926 | 0.3651 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0263 | 0.3969 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0032 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`x`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.311 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.286 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.055 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.891 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.774 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.683 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5595 | 0.1862 | 0.1892 | 0.1793 | 0.1939 | 0.0413 | 0.4316 | 0.7034 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3889 | 0.0269 | 0.3912 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0184 | 0.2760 | 0.0001 | 0.3989 |
| 2 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0077 | 0.1206 | 0.0797 | 0.3934 |
| 3.125 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0024 | 0.0373 | 0.3956 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0004 | 0.0051 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3889 | 0.0001 | 0.0001 | 0.3987 | 0.0004 |

### ss_m40_120

the step never asserts within 12 µs.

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

### ss_m40_120 (`f`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.431 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.515 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.447 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0233 | 0.0223 | 0.0226 | 0.3064 | -0.0447 | 0.4562 | 0.8025 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3798 | 0.0008 | 0.1723 | -0.0059 | 0.4255 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.1061 | -0.0082 | 0.4070 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0363 | 0.1661 | 0.4024 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0104 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`n`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.379 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.932 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.352 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0232 | 0.0222 | 0.0224 | 0.3065 | -0.0442 | 0.4557 | 0.7887 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3235 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3800 | 0.0007 | 0.1658 | -0.0066 | 0.4254 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.1002 | -0.0083 | 0.4068 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0343 | 0.1896 | 0.4025 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0097 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0011 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`o`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.790 µs | 0.0040 V | 0.0040 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.513 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.423 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0232 | 0.0222 | 0.0225 | 0.3065 | -0.0443 | 0.4555 | 0.7833 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3235 | 0.0152 | 0.0287 | 0.0149 | 0.2960 | 0.3800 | 0.0011 | 0.2639 | -0.0003 | 0.4262 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1583 | -0.0036 | 0.4083 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0545 | 0.0518 | 0.4017 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0158 | 0.3996 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0018 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`p`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.129 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.438 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.441 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5237 | 0.0225 | 0.0215 | 0.0217 | 0.3071 | -0.0421 | 0.4574 | 0.8028 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3230 | 0.0151 | 0.0287 | 0.0148 | 0.2961 | 0.3807 | 0.0006 | 0.1288 | -0.0118 | 0.4246 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0768 | -0.0010 | 0.4064 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0262 | 0.3228 | 0.3861 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0073 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`q`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.433 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.516 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.449 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0233 | 0.0223 | 0.0225 | 0.3064 | -0.0444 | 0.4563 | 0.8018 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3799 | 0.0008 | 0.1726 | -0.0058 | 0.4255 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.1063 | -0.0082 | 0.4070 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0364 | 0.1652 | 0.4024 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0104 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`r`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.622 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.936 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.318 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0228 | 0.0219 | 0.0221 | 0.3066 | -0.0434 | 0.4544 | 0.7583 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3232 | 0.0152 | 0.0287 | 0.0148 | 0.2960 | 0.3804 | 0.0009 | 0.2153 | -0.0015 | 0.4259 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1312 | -0.0058 | 0.4078 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0450 | 0.0951 | 0.4020 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0130 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`x`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.433 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.200 µs and 1.297 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.200 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 16.694 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.922 µs | 0.0026 V | 0.0026 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.585 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.235 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5248 | 0.0198 | 0.0189 | 0.0191 | 0.3077 | 0.0105 | 0.4879 | 0.8027 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0161 | 0.0272 | 0.0158 | 0.2961 | 0.0801 | 0.2121 | 0.2069 | -0.0022 | 0.4260 |
| 1 µs | 0.4000 | 0.3334 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1097 | 0.2088 | 0.2085 | -0.0003 | 0.4084 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1159 | 0.2018 | 0.2014 | -0.0001 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1161 | 0.1890 | 0.1885 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1161 | 0.1666 | 0.1661 | 0.0002 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.1148 | 0.1144 | 0.0193 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.0237 | 0.0234 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1163 | 0.0036 | 0.0034 | 0.4000 | 0.0033 |

### ss_m40_132

slow MOS, cold, highest supply.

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

### ss_m40_132 (`f`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.453 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.444 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.432 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.113 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.964 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0265 | 0.0253 | 0.0256 | 0.3071 | -0.0820 | 0.4419 | 0.7956 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3664 | 0.0010 | 0.1768 | -0.0053 | 0.4258 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.1087 | -0.0081 | 0.4071 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0372 | 0.1566 | 0.4024 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0106 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`n`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.428 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.396 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.340 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.715 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.629 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0266 | 0.0255 | 0.0258 | 0.3070 | -0.0819 | 0.4409 | 0.7770 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3665 | 0.0010 | 0.1706 | -0.0060 | 0.4257 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.1031 | -0.0083 | 0.4069 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0353 | 0.1778 | 0.4025 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0100 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`o`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.448 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.799 µs | 0.0044 V | 0.0044 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.837 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.464 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.952 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0266 | 0.0254 | 0.0257 | 0.3070 | -0.0826 | 0.4382 | 0.7323 | -0.0002 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2960 | 0.3665 | 0.0015 | 0.2703 | -0.0002 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1617 | -0.0034 | 0.4084 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0556 | 0.0481 | 0.4016 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0161 | 0.3994 | 0.0034 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0018 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`p`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.452 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.146 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.896 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.520 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.898 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0255 | 0.0244 | 0.0247 | 0.3076 | -0.0788 | 0.4430 | 0.7959 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3290 | 0.0159 | 0.0279 | 0.0155 | 0.2961 | 0.3680 | 0.0007 | 0.1318 | -0.0113 | 0.4248 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0789 | -0.0025 | 0.4064 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0269 | 0.3091 | 0.3935 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0075 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`q`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.453 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.444 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.436 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.096 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.965 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0264 | 0.0253 | 0.0256 | 0.3071 | -0.0818 | 0.4418 | 0.7932 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3665 | 0.0010 | 0.1766 | -0.0053 | 0.4258 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.1086 | -0.0081 | 0.4071 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0372 | 0.1568 | 0.4024 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0106 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`r`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.416 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.630 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.587 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.962 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.579 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0262 | 0.0251 | 0.0254 | 0.3071 | -0.0817 | 0.4371 | 0.7111 | -0.0002 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3293 | 0.0160 | 0.0279 | 0.0156 | 0.2960 | 0.3673 | 0.0012 | 0.2202 | -0.0013 | 0.4261 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1338 | -0.0056 | 0.4079 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0459 | 0.0899 | 0.4020 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0132 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`x`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.467 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.208 µs and 1.280 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.208 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 16.713 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.734 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.271 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.050 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5530 | 0.0210 | 0.0198 | 0.0202 | 0.3087 | 0.0042 | 0.4841 | 0.7961 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3342 | 0.0161 | 0.0272 | 0.0158 | 0.2961 | 0.0793 | 0.2122 | 0.2072 | -0.0021 | 0.4262 |
| 1 µs | 0.4000 | 0.3334 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1095 | 0.2094 | 0.2090 | -0.0003 | 0.4084 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1159 | 0.2023 | 0.2019 | -0.0001 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1161 | 0.1895 | 0.1890 | -0.0001 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1161 | 0.1669 | 0.1664 | 0.0002 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.1151 | 0.1146 | 0.0189 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1162 | 0.0237 | 0.0234 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.1163 | 0.0036 | 0.0034 | 0.4000 | 0.0033 |

### tt_27_120

typical point.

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

### tt_27_120 (`f`)

typical point.

- **dip**: `flt` minimum 0.413 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.021 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.785 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.775 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0958 | 0.0960 | 0.0933 | 0.2326 | 0.0290 | 0.4507 | 0.7273 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3856 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2496 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0889 | 0.2163 | 0.3813 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0249 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0029 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`n`)

typical point.

- **dip**: `flt` minimum 0.380 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.988 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.749 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.575 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.513 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0959 | 0.0962 | 0.0935 | 0.2325 | 0.0288 | 0.4491 | 0.7080 | -0.0002 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3756 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2418 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0859 | 0.2571 | 0.3380 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0240 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0028 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`o`)

typical point.

- **dip**: `flt` minimum 0.406 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.055 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.820 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.661 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.770 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0958 | 0.0961 | 0.0934 | 0.2325 | 0.0280 | 0.4451 | 0.6603 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3958 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0005 | 0.2580 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0923 | 0.1693 | 0.3950 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0259 | 0.3995 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0031 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`p`)

typical point.

- **dip**: `flt` minimum 0.399 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.847 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.570 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.356 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.600 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0951 | 0.0954 | 0.0927 | 0.2331 | 0.0332 | 0.4521 | 0.7257 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0569 | 0.0943 | 0.0555 | 0.2229 | 0.3999 | 0.0006 | 0.3346 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2106 | 0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0737 | 0.3898 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0204 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0024 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`q`)

typical point.

- **dip**: `flt` minimum 0.408 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.022 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.787 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.735 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0958 | 0.0961 | 0.0934 | 0.2326 | 0.0291 | 0.4504 | 0.7218 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3859 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2500 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0891 | 0.2141 | 0.3823 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0249 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0029 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`r`)

typical point.

- **dip**: `flt` minimum 0.363 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.944 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.690 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.499 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.464 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0957 | 0.0960 | 0.0933 | 0.2326 | 0.0290 | 0.4433 | 0.6363 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3627 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2317 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0819 | 0.2939 | 0.1950 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0228 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0027 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`x`)

typical point.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.298 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.054 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.227 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.905 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.698 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.832 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5261 | 0.0906 | 0.0912 | 0.0883 | 0.2341 | 0.0307 | 0.4513 | 0.7273 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0325 | 0.4162 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0206 | 0.2835 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0074 | 0.1103 | 0.0387 | 0.3998 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0022 | 0.0337 | 0.3993 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0003 | 0.0045 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132

typical at the highest supply.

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

### tt_27_132 (`f`)

typical at the highest supply.

- **dip**: `flt` minimum 0.273 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.030 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.018 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.781 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.608 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.475 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.0999 | 0.0995 | 0.0974 | 0.2335 | -0.0083 | 0.4399 | 0.7272 | -0.0002 | 0.5333 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3874 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2511 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0895 | 0.2075 | 0.3853 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0251 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0030 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`n`)

typical at the highest supply.

- **dip**: `flt` minimum 0.239 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.985 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.746 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.570 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.435 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1001 | 0.0997 | 0.0976 | 0.2335 | -0.0089 | 0.4385 | 0.7080 | -0.0002 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3775 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2433 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0865 | 0.2499 | 0.3501 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0242 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0029 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`o`)

typical at the highest supply.

- **dip**: `flt` minimum 0.309 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.050 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.811 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.642 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.533 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1000 | 0.0996 | 0.0975 | 0.2334 | -0.0095 | 0.4337 | 0.6368 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3969 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0005 | 0.2588 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0926 | 0.1651 | 0.3956 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0260 | 0.3995 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0031 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`p`)

typical at the highest supply.

- **dip**: `flt` minimum 0.185 V; pin minimum 0.581 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.020 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.845 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.567 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.350 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.167 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.0993 | 0.0989 | 0.0968 | 0.2339 | -0.0062 | 0.4405 | 0.7256 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0569 | 0.0943 | 0.0555 | 0.2229 | 0.3999 | 0.0006 | 0.3366 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2120 | 0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0743 | 0.3870 | 0.0006 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0206 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0024 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`q`)

typical at the highest supply.

- **dip**: `flt` minimum 0.263 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.020 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.783 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.610 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.479 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1000 | 0.0996 | 0.0975 | 0.2335 | -0.0087 | 0.4395 | 0.7220 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3880 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2516 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.0897 | 0.2045 | 0.3867 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0252 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0030 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`r`)

typical at the highest supply.

- **dip**: `flt` minimum 0.232 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.937 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.678 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.488 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.355 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.0999 | 0.0995 | 0.0974 | 0.2336 | -0.0093 | 0.4321 | 0.6134 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3632 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2321 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0820 | 0.2928 | 0.2018 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0229 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0027 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`x`)

typical at the highest supply.

- **dip**: `flt` minimum 0.289 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.183 µs and 1.281 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.183 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.223 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.901 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.693 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.539 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5546 | 0.0927 | 0.0926 | 0.0902 | 0.2354 | 0.0195 | 0.4478 | 0.7277 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0568 | 0.0941 | 0.0554 | 0.2230 | 0.3808 | 0.0326 | 0.4177 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0207 | 0.2847 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0075 | 0.1109 | 0.0369 | 0.3998 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0022 | 0.0339 | 0.3993 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0003 | 0.0045 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0568 | 0.0941 | 0.0553 | 0.2230 | 0.3808 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### wcs_m40_108

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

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

### wcs_m40_108 (`f`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.200 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.408 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0242 | 0.0234 | 0.0235 | 0.3033 | -0.0098 | 0.4664 | 0.7463 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0022 | 0.5960 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0012 | 0.4343 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1879 | -0.0013 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0683 | 0.0272 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0118 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`n`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.004 µs | 0.4004 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.409 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0241 | 0.0233 | 0.0234 | 0.3034 | -0.0099 | 0.4663 | 0.7460 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0020 | 0.5279 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0011 | 0.3763 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1577 | -0.0024 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0568 | 0.0571 | 0.4005 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0097 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`o`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.181 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.408 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0242 | 0.0234 | 0.0235 | 0.3033 | -0.0104 | 0.4661 | 0.7463 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3209 | 0.0156 | 0.0298 | 0.0153 | 0.2939 | 0.3833 | 0.0022 | 0.5893 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0012 | 0.4288 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1849 | -0.0014 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0671 | 0.0294 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0116 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`p`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.186 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.319 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.408 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0237 | 0.0229 | 0.0230 | 0.3046 | -0.0085 | 0.4671 | 0.7463 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3204 | 0.0155 | 0.0299 | 0.0152 | 0.2939 | 0.3840 | 0.0022 | 0.5912 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0012 | 0.4303 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1857 | -0.0013 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0674 | 0.0287 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0116 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`q`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.202 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.408 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0243 | 0.0235 | 0.0236 | 0.3033 | -0.0101 | 0.4663 | 0.7463 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3209 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3834 | 0.0022 | 0.5969 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0012 | 0.4349 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1883 | -0.0013 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0684 | 0.0269 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0118 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`r`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.979 µs | 0.4005 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.409 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0238 | 0.0230 | 0.0231 | 0.3038 | -0.0091 | 0.4667 | 0.7460 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3206 | 0.0156 | 0.0298 | 0.0152 | 0.2938 | 0.3837 | 0.0019 | 0.5198 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0011 | 0.3691 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1542 | -0.0025 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0555 | 0.0620 | 0.4005 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0095 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`x`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.452 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.196 µs and 1.340 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.077 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 35.150 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.843 µs | 0.4501 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.928 µs | 0.0007 V | 0.0007 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.497 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5085 | 0.0214 | 0.0207 | 0.0208 | 0.3043 | 0.0143 | 0.4816 | 0.7465 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3345 | 0.0170 | 0.0279 | 0.0166 | 0.2940 | 0.0977 | 0.5189 | 0.6388 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3334 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1414 | 0.5383 | 0.6003 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1530 | 0.5266 | 0.5512 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1536 | 0.5049 | 0.5135 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1536 | 0.4658 | 0.4667 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1537 | 0.3657 | 0.3652 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1539 | 0.0992 | 0.0990 | 0.0625 | 0.4001 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1540 | 0.0034 | 0.0033 | 0.4000 | 0.0033 |

### wcs_m40_120

joint slow corner: the step never asserts.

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

### wcs_m40_120 (`f`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.788 µs | 0.0046 V | 0.0046 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.837 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.848 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0267 | 0.0257 | 0.0259 | 0.3046 | -0.0650 | 0.4452 | 0.8037 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2939 | 0.3656 | 0.0010 | 0.1941 | -0.0035 | 0.4259 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1264 | -0.0066 | 0.4075 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0525 | 0.0716 | 0.4018 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0186 | 0.3993 | 0.0034 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0030 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`n`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.731 µs | 0.0034 V | 0.0034 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.043 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.715 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0265 | 0.0256 | 0.0257 | 0.3046 | -0.0648 | 0.4447 | 0.7896 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2939 | 0.3657 | 0.0010 | 0.1891 | -0.0040 | 0.4259 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.1199 | -0.0074 | 0.4073 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0497 | 0.0851 | 0.4019 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0176 | 0.3998 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0029 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`o`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.192 µs | 0.3807 V | 0.3807 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.835 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.817 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0266 | 0.0257 | 0.0258 | 0.3046 | -0.0653 | 0.4443 | 0.7834 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0165 | 0.2938 | 0.3656 | 0.0014 | 0.2830 | -0.0002 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1855 | -0.0018 | 0.4085 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0767 | 0.0135 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0272 | 0.3496 | 0.3370 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0045 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`p`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.484 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.725 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.837 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0257 | 0.0247 | 0.0249 | 0.3053 | -0.0626 | 0.4462 | 0.8039 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3296 | 0.0168 | 0.0286 | 0.0164 | 0.2939 | 0.3669 | 0.0008 | 0.1544 | -0.0081 | 0.4253 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0960 | -0.0077 | 0.4065 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0393 | 0.1635 | 0.4024 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0137 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0022 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`q`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.787 µs | 0.0045 V | 0.0045 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.843 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.849 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0266 | 0.0257 | 0.0259 | 0.3046 | -0.0649 | 0.4452 | 0.8029 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2939 | 0.3656 | 0.0010 | 0.1938 | -0.0035 | 0.4259 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1263 | -0.0067 | 0.4075 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0524 | 0.0718 | 0.4018 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0185 | 0.3993 | 0.0034 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0030 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`r`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.007 µs | 0.2088 V | 0.2088 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.101 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.682 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0261 | 0.0252 | 0.0254 | 0.3047 | -0.0642 | 0.4434 | 0.7596 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3297 | 0.0168 | 0.0286 | 0.0164 | 0.2939 | 0.3664 | 0.0012 | 0.2344 | -0.0007 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1556 | -0.0037 | 0.4082 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0646 | 0.0328 | 0.4015 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0229 | 0.3752 | 0.1213 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0037 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`x`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.495 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.209 µs and 1.304 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.087 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.209 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 19.714 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.215 µs | 0.4503 V | 0.4503 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.989 µs | 0.1470 V | 0.1470 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.621 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5388 | 0.0222 | 0.0213 | 0.0215 | 0.3059 | 0.0068 | 0.4826 | 0.8040 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3345 | 0.0170 | 0.0279 | 0.0166 | 0.2940 | 0.0911 | 0.2297 | 0.2223 | -0.0013 | 0.4262 |
| 1 µs | 0.4000 | 0.3334 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1405 | 0.2207 | 0.2206 | -0.0002 | 0.4085 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1533 | 0.2159 | 0.2157 | -0.0001 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.2049 | 0.2046 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.1845 | 0.1842 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.1352 | 0.1350 | 0.0046 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1539 | 0.0335 | 0.0334 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1540 | 0.0016 | 0.0016 | 0.4000 | 0.0033 |

### wcs_m40_132

the export's slowest step.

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

### wcs_m40_132 (`f`)

the export's slowest step.

- **dip**: `flt` minimum 0.513 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.089 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.797 µs | 0.0052 V | 0.0052 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.688 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.161 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.249 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0313 | 0.0302 | 0.0304 | 0.3053 | -0.0947 | 0.4362 | 0.8003 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3329 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3492 | 0.0014 | 0.1975 | -0.0032 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1286 | -0.0064 | 0.4076 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0534 | 0.0675 | 0.4017 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0189 | 0.3988 | 0.0035 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0031 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`n`)

the export's slowest step.

- **dip**: `flt` minimum 0.481 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.744 µs | 0.0035 V | 0.0035 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.586 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.865 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.776 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0314 | 0.0303 | 0.0306 | 0.3052 | -0.0948 | 0.4354 | 0.7830 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3329 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3492 | 0.0014 | 0.1931 | -0.0037 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.1224 | -0.0072 | 0.4074 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0507 | 0.0796 | 0.4018 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0179 | 0.3997 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0029 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`o`)

the export's slowest step.

- **dip**: `flt` minimum 0.505 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.087 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.201 µs | 0.3837 V | 0.3837 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.135 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.616 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.242 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0313 | 0.0302 | 0.0304 | 0.3052 | -0.0954 | 0.4331 | 0.7390 | -0.0002 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3329 | 0.0172 | 0.0283 | 0.0169 | 0.2938 | 0.3494 | 0.0021 | 0.2886 | -0.0001 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1888 | -0.0017 | 0.4085 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0780 | 0.0121 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0277 | 0.3446 | 0.3513 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0046 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`p`)

the export's slowest step.

- **dip**: `flt` minimum 0.510 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.088 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.499 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.114 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.518 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.163 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0301 | 0.0290 | 0.0293 | 0.3058 | -0.0924 | 0.4369 | 0.8005 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3328 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3510 | 0.0011 | 0.1574 | -0.0077 | 0.4256 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0981 | -0.0080 | 0.4066 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0402 | 0.1543 | 0.4023 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0141 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`q`)

the export's slowest step.

- **dip**: `flt` minimum 0.513 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.089 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.798 µs | 0.0053 V | 0.0053 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.691 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.142 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.253 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0314 | 0.0303 | 0.0305 | 0.3053 | -0.0948 | 0.4362 | 0.7982 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3330 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3492 | 0.0014 | 0.1976 | -0.0032 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1287 | -0.0064 | 0.4076 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0535 | 0.0673 | 0.4018 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0189 | 0.3987 | 0.0035 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0031 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`r`)

the export's slowest step.

- **dip**: `flt` minimum 0.471 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.016 µs | 0.2193 V | 0.2193 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.860 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.130 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.723 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5682 | 0.0309 | 0.0299 | 0.0301 | 0.3053 | -0.0946 | 0.4322 | 0.7194 | -0.0002 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3329 | 0.0172 | 0.0283 | 0.0168 | 0.2939 | 0.3501 | 0.0017 | 0.2390 | -0.0006 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1582 | -0.0035 | 0.4083 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0657 | 0.0305 | 0.4015 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0233 | 0.3737 | 0.1430 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0038 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`x`)

the export's slowest step.

- **dip**: `flt` minimum 0.524 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.217 µs and 1.286 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.095 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.218 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 19.746 µs | 0.4002 V | 0.4002 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.000 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 1.348 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.343 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5693 | 0.0238 | 0.0227 | 0.0230 | 0.3069 | 0.0010 | 0.4796 | 0.8008 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3347 | 0.0170 | 0.0278 | 0.0166 | 0.2940 | 0.0896 | 0.2300 | 0.2227 | -0.0013 | 0.4264 |
| 1 µs | 0.4000 | 0.3334 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1401 | 0.2214 | 0.2214 | -0.0002 | 0.4086 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1533 | 0.2166 | 0.2163 | -0.0001 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.2055 | 0.2052 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.1850 | 0.1847 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1538 | 0.1356 | 0.1353 | 0.0044 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1539 | 0.0336 | 0.0335 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.1540 | 0.0016 | 0.0016 | 0.4000 | 0.0033 |
