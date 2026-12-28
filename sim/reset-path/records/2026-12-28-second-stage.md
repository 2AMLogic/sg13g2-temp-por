# Record 2026-12-28-second-stage: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 3 candidate(s) on the batch fleet: job `klt-sim-32fb737b452e`, c7i.4xlarge, pool of 8, 32 of 32 decks passed in 54 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows [2026-12-28-step-floor-retimed](2026-12-28-step-floor-retimed.md): the same eight points on the export, with three candidates whose second-stage pull-down is gated by oa instead of the bias gate and whose buffer NMOS is 20 um.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `csn_oa_ianb20`: SHA-256 `9478002e930fe93c13def54dfbb3bb013cc10049dbd343788b9ef68d664eac97` (`csn_oa_ianb20.spice`)
- `csn_oa_w1_ianb20`: SHA-256 `527c87a27ea12ca101db75b168c3c6889ece033ff13c058ee329a3d95180c045` (`csn_oa_w1_ianb20.spice`)
- `nmos_stage_ianb20`: SHA-256 `7d9696affa92cf2af2a77a5d13b51650e23b349d230b9d884863304b5cd4afab` (`nmos_stage_ianb20.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `tt_m40_120` 0.9010 V, `ss_m40_120` 0.9009 V, `fs_m40_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `ss_27_120` 0.9016 V, `res_wcs_27_120` 0.9022 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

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

### bcs_m40_108 (`csn_oa_ianb20`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.157 µs and 1.287 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.157 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.093 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.846 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.677 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.558 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4817 | 0.0937 | 0.0946 | 0.0921 | 0.2377 | 0.0505 | 0.4518 | 0.7411 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5394 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3388 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0975 | 0.1250 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0206 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`csn_oa_w1_ianb20`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.320 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.085 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.840 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.671 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1120 | 0.4824 | 0.7414 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5360 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3364 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0966 | 0.1342 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0204 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`nmos_stage_ianb20`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.330 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.185 µs and 1.242 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.185 µs and 3.242 µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.096 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.850 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.683 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.567 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4823 | 0.0936 | 0.0944 | 0.0920 | 0.2377 | 0.0565 | 0.4544 | 0.7411 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5409 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3399 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0979 | 0.1211 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0207 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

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

### fs_m40_120 (`csn_oa_ianb20`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.163 µs and 1.263 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.163 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.281 µs | 0.3995 V | 0.3995 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.696 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.341 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.101 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5214 | 0.0393 | 0.0387 | 0.0383 | 0.2525 | -0.0209 | 0.4566 | 0.8090 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6420 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4420 | -0.0000 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1649 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0482 | 0.1977 | 0.3961 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0057 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`csn_oa_w1_ianb20`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.271 µs | 0.3993 V | 0.3993 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.689 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.336 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0286 | 0.4844 | 0.8092 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6366 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4382 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1630 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0476 | 0.2045 | 0.3948 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`nmos_stage_ianb20`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.164 µs and 1.239 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.164 µs and 3.239 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.279 µs | 0.3995 V | 0.3995 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.695 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.340 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.101 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0382 | 0.0372 | 0.0371 | 0.2525 | 0.0204 | 0.4794 | 0.8092 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0242 | 0.0349 | 0.0236 | 0.2460 | 0.3987 | 0.0009 | 0.6404 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4410 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1644 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0480 | 0.1995 | 0.3958 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### res_wcs_27_120

the step takes 3.3 to 3.5 µs at typical MOS.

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

### res_wcs_27_120 (`csn_oa_ianb20`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.489 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.094 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.161 µs | 0.3984 V | 0.3984 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.848 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.621 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.452 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5394 | 0.1101 | 0.1099 | 0.1077 | 0.2292 | -0.0205 | 0.4382 | 0.8110 | -0.0001 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0010 | 0.6544 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0008 | 0.4829 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.2418 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0915 | 0.2045 | 0.3850 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0154 | 0.3997 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_wcs_27_120 (`csn_oa_w1_ianb20`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.485 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.093 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.156 µs | 0.3981 V | 0.3981 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.843 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.616 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.445 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5397 | 0.1016 | 0.1015 | 0.0993 | 0.2293 | 0.0061 | 0.4461 | 0.8110 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0010 | 0.6524 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0008 | 0.4814 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.2408 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0910 | 0.2110 | 0.3819 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0153 | 0.3997 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### res_wcs_27_120 (`nmos_stage_ianb20`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.496 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.220 µs and 1.235 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.097 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.220 µs and 3.235 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.162 µs | 0.3984 V | 0.3984 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.850 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.458 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5399 | 0.1045 | 0.1040 | 0.1020 | 0.2293 | -0.0022 | 0.4435 | 0.8110 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3997 | 0.0010 | 0.6549 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0008 | 0.4833 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0004 | 0.2421 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0001 | 0.0915 | 0.2031 | 0.3855 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0000 | 0.0154 | 0.3997 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3997 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### ss_27_120

the step takes 3.9 to 4.4 µs.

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

### ss_27_120 (`csn_oa_ianb20`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.934 µs | 0.0248 V | 0.0248 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.532 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.258 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.062 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5251 | 0.0660 | 0.0655 | 0.0640 | 0.2674 | -0.0333 | 0.4520 | 0.8105 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3036 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0017 | 0.6387 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0012 | 0.4415 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.1727 | 0.0003 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0513 | 0.3955 | 0.0013 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0060 | 0.3999 | 0.0011 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### ss_27_120 (`csn_oa_w1_ianb20`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.424 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.927 µs | 0.0136 V | 0.0136 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.525 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.253 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.057 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5258 | 0.0598 | 0.0594 | 0.0579 | 0.2674 | 0.0020 | 0.4670 | 0.8106 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0017 | 0.6354 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0011 | 0.4392 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.1714 | 0.0004 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0509 | 0.3965 | 0.0012 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0060 | 0.3999 | 0.0011 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

### ss_27_120 (`nmos_stage_ianb20`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.427 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and 1.249 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and 3.249 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.935 µs | 0.0275 V | 0.0275 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.532 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.260 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.064 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5261 | 0.0617 | 0.0605 | 0.0595 | 0.2675 | 0.0075 | 0.4698 | 0.8106 | -0.0001 | 0.5480 |
| 0.5 µs | 0.4000 | 0.3037 | 0.0326 | 0.0639 | 0.0317 | 0.2568 | 0.3995 | 0.0017 | 0.6396 | -0.0000 | 0.4091 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.3999 | 0.0012 | 0.4420 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.3999 | 0.0005 | 0.1729 | 0.0003 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0514 | 0.3952 | 0.0013 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0060 | 0.3999 | 0.0011 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0011 |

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

### ss_m40_120 (`csn_oa_ianb20`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.885 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.962 µs | 0.0722 V | 0.0722 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.475 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5229 | 0.0302 | 0.0292 | 0.0293 | 0.3056 | -0.0806 | 0.4418 | 0.8096 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0280 | 0.0156 | 0.2961 | 0.3637 | 0.0041 | 0.6908 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4766 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1787 | -0.0018 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0529 | 0.0596 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0064 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`csn_oa_w1_ianb20`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.870 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.956 µs | 0.0508 V | 0.0508 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.469 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0243 | 0.0233 | 0.0235 | 0.3055 | -0.0472 | 0.4554 | 0.8097 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3238 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3789 | 0.0030 | 0.6831 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4709 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1757 | -0.0019 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0519 | 0.0632 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0063 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`nmos_stage_ianb20`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and 1.251 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.910 µs | 0.4004 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.969 µs | 0.0958 V | 0.0958 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.479 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.158 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5243 | 0.0258 | 0.0240 | 0.0247 | 0.3056 | -0.0296 | 0.4643 | 0.8098 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3330 | 0.0161 | 0.0276 | 0.0157 | 0.2961 | 0.3115 | 0.0190 | 0.7039 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.3999 | 0.0015 | 0.4862 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1835 | -0.0016 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0544 | 0.0542 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0066 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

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

### tt_27_120 (`csn_oa_ianb20`)

typical point.

- **dip**: `flt` minimum 0.431 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and 1.268 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.054 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.677 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.405 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.209 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.063 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5249 | 0.1027 | 0.1028 | 0.1002 | 0.2321 | -0.0093 | 0.4434 | 0.8093 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.6260 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4340 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1775 | 0.0004 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0001 | 0.0526 | 0.3982 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0062 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`csn_oa_w1_ianb20`)

typical point.

- **dip**: `flt` minimum 0.428 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.670 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.400 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.204 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.057 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0970 | 0.0943 | 0.2321 | 0.0258 | 0.4553 | 0.8094 | -0.0001 | 0.5242 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.6234 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4322 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1763 | 0.0005 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0522 | 0.3982 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0062 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`nmos_stage_ianb20`)

typical point.

- **dip**: `flt` minimum 0.436 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.201 µs and 1.234 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.201 µs and 3.234 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.678 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.407 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.212 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.068 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0992 | 0.0990 | 0.0966 | 0.2322 | 0.0112 | 0.4500 | 0.8094 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0011 | 0.6265 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0008 | 0.4344 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0003 | 0.1777 | 0.0004 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0001 | 0.0527 | 0.3982 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0000 | 0.0062 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3997 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_m40_120

the step takes 3.5 µs.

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

### tt_m40_120 (`csn_oa_ianb20`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.424 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.998 µs | 0.1935 V | 0.1935 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.525 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.219 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.004 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5222 | 0.0631 | 0.0627 | 0.0618 | 0.2704 | -0.0423 | 0.4389 | 0.8089 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0012 | 0.6394 | -0.0000 | 0.4058 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4413 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1681 | -0.0002 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0489 | 0.3597 | 0.0089 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### tt_m40_120 (`csn_oa_w1_ianb20`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.991 µs | 0.1742 V | 0.1742 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.520 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.214 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.000 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5232 | 0.0583 | 0.0579 | 0.0571 | 0.2704 | -0.0044 | 0.4534 | 0.8090 | -0.0001 | 0.5281 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0012 | 0.6359 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4388 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1669 | -0.0002 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0486 | 0.3659 | 0.0041 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### tt_m40_120 (`nmos_stage_ianb20`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and 1.245 µs from the fall; smallest pin margin above half-rail 0.291 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and 3.245 µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.002 µs | 0.2047 V | 0.2047 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.527 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.221 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.007 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5234 | 0.0598 | 0.0591 | 0.0585 | 0.2704 | -0.0043 | 0.4535 | 0.8090 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3036 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.3997 | 0.0012 | 0.6412 | -0.0000 | 0.4058 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4426 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1689 | -0.0002 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0491 | 0.3566 | 0.0139 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0057 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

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

### wcs_m40_120 (`csn_oa_ianb20`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.484 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and 1.273 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.477 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.457 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.902 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.535 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5372 | 0.0375 | 0.0365 | 0.0366 | 0.3039 | -0.0912 | 0.4365 | 0.8113 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0172 | 0.0284 | 0.0168 | 0.2940 | 0.3459 | 0.0056 | 0.7130 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5243 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2438 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0892 | 0.0048 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0156 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`csn_oa_w1_ianb20`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.465 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.450 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.897 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0268 | 0.0270 | 0.3037 | -0.0671 | 0.4448 | 0.8113 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3643 | 0.0037 | 0.7075 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5202 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2411 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0882 | 0.0054 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0154 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`nmos_stage_ianb20`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.485 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.190 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.082 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.506 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.464 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.907 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.539 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.0291 | 0.0275 | 0.0281 | 0.3037 | -0.0501 | 0.4520 | 0.8114 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0169 | 0.0281 | 0.0166 | 0.2940 | 0.2950 | 0.0600 | 0.7249 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.3999 | 0.0015 | 0.5337 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2500 | -0.0002 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0915 | 0.0036 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0160 | 0.3999 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
