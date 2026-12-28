# Record 2026-12-28-step-floor-retimed: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 2 candidate(s) on the batch fleet: job `klt-sim-410e16907d4d`, c7i.4xlarge, pool of 8, 24 of 24 decks passed in 48 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Supersedes [2026-12-28-step-floor](2026-12-28-step-floor.md) and [2026-12-28-step-floor-candidates](2026-12-28-step-floor-candidates.md): those timed every step from a crossing that did not depend on the step's level (43.75 ns into the fall), sampled the deadline pin and the hold maximum from that instant, and traced the dip's recovery finely for only 6 of its 10 µs.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `csp30_ianb10`: SHA-256 `24550eba9fa2740005aea45c139dfadba7587e61a2605b51312f04223cc00eed` (`csp30_ianb10.spice`)
- `csp60_ianb10`: SHA-256 `49cb9e5bf75ac44ae8df1a6d1f2e974ec69d70a5bcccc27c0c6006b62137e2ac` (`csp60_ianb10.spice`)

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

### bcs_m40_108 (`csp30_ianb10`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.508 µs and 1.383 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.504 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4813 | 0.0900 | 0.0913 | 0.0885 | 0.2389 | -0.0152 | 0.4293 | 0.7408 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3337 | 0.0669 | 0.0884 | 0.0658 | 0.2320 | 0.0082 | 0.4225 | 0.6386 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0083 | 0.4148 | 0.5479 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0083 | 0.4051 | 0.4474 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0083 | 0.3999 | 0.3991 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0084 | 0.3969 | 0.3735 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0084 | 0.3960 | 0.3660 | 0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0084 | 0.3960 | 0.3659 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0084 | 0.3960 | 0.3659 | 0.0000 | 0.4000 |

### bcs_m40_108 (`csp60_ianb10`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.662 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 1.187 µs and 1.392 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.572 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 3.187 µs and n/a µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4803 | 0.1171 | 0.1176 | 0.1152 | 0.2388 | -0.0249 | 0.4271 | 0.7408 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3336 | 0.0669 | 0.0884 | 0.0658 | 0.2320 | 0.0003 | 0.4206 | 0.6381 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.4134 | 0.5471 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.4046 | 0.4466 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.3999 | 0.3987 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.3973 | 0.3736 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.3965 | 0.3665 | 0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.3965 | 0.3663 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0668 | 0.0884 | 0.0657 | 0.2320 | 0.0004 | 0.3965 | 0.3663 | 0.0000 | 0.4000 |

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

### fs_m40_120 (`csp30_ianb10`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.713 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.163 µs and 1.352 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.163 µs and n/a µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5211 | 0.0360 | 0.0357 | 0.0351 | 0.2539 | -0.0185 | 0.4571 | 0.8090 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0269 | 0.0330 | 0.0263 | 0.2460 | 0.0022 | 0.4534 | 0.7115 | -0.0000 | 0.4146 |
| 1 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0022 | 0.4427 | 0.6203 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0022 | 0.4252 | 0.5057 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0022 | 0.4107 | 0.4376 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0022 | 0.3956 | 0.3870 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0023 | 0.3833 | 0.3567 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0023 | 0.3812 | 0.3522 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0023 | 0.3812 | 0.3522 | 0.0000 | 0.4000 |

### fs_m40_120 (`csp60_ianb10`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.713 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.201 µs and 1.336 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.201 µs and n/a µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.1101 | 0.1091 | 0.1083 | 0.2547 | -0.0288 | 0.4523 | 0.8089 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0269 | 0.0330 | 0.0263 | 0.2460 | 0.0000 | 0.4522 | 0.7111 | -0.0000 | 0.4146 |
| 1 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.4415 | 0.6197 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.4243 | 0.5049 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.4101 | 0.4369 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.3957 | 0.3867 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.3845 | 0.3576 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.3828 | 0.3537 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0268 | 0.0331 | 0.0262 | 0.2460 | 0.0001 | 0.3828 | 0.3537 | 0.0000 | 0.4000 |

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

### res_wcs_27_120 (`csp30_ianb10`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.551 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.476 µs and 1.376 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.114 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.477 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.3999 V | 0.3999 V | 0.3999 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4499 V | 0.4499 V | 0.4499 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | 3.601 µs | 0.5500 V | 0.5500 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5390 | 0.1038 | 0.1041 | 0.1016 | 0.2311 | -0.0222 | 0.4372 | 0.8110 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3344 | 0.0706 | 0.0938 | 0.0691 | 0.2200 | 0.0173 | 0.4350 | 0.7222 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.4275 | 0.6377 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.4157 | 0.5247 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.4070 | 0.4528 | -0.0000 | 0.3999 |
| 5 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.3994 | 0.3976 | -0.0000 | 0.3999 |
| 10 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.3947 | 0.3669 | 0.0000 | 0.3999 |
| 30 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.3942 | 0.3643 | 0.0000 | 0.3999 |
| 80 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0179 | 0.3942 | 0.3643 | 0.0000 | 0.3999 |

### res_wcs_27_120 (`csp60_ianb10`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.734 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.182 µs and 1.380 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.609 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.181 µs and n/a µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.3999 V | 0.3999 V | 0.3999 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4499 V | 0.4499 V | 0.4499 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5434 | 0.1730 | 0.1713 | 0.1692 | 0.2311 | -0.0355 | 0.4339 | 0.8109 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3344 | 0.0706 | 0.0938 | 0.0691 | 0.2200 | 0.0014 | 0.4301 | 0.7214 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0015 | 0.4232 | 0.6360 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0015 | 0.4129 | 0.5223 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0015 | 0.4056 | 0.4507 | -0.0000 | 0.3999 |
| 5 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0016 | 0.3995 | 0.3966 | -0.0000 | 0.3999 |
| 10 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0016 | 0.3960 | 0.3678 | 0.0000 | 0.3999 |
| 30 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0016 | 0.3957 | 0.3656 | 0.0000 | 0.3999 |
| 80 µs | 0.4000 | 0.3333 | 0.0701 | 0.0938 | 0.0687 | 0.2200 | 0.0016 | 0.3957 | 0.3656 | 0.0000 | 0.3999 |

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

### ss_27_120 (`csp30_ianb10`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.718 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.148 µs and 1.360 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.393 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 2.632 µs and n/a µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5248 | 0.0647 | 0.0648 | 0.0628 | 0.2696 | -0.0232 | 0.4552 | 0.8105 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0405 | 0.0595 | 0.0394 | 0.2568 | 0.0102 | 0.4538 | 0.7122 | -0.0000 | 0.4094 |
| 1 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0104 | 0.4424 | 0.6214 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0104 | 0.4241 | 0.5064 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0104 | 0.4098 | 0.4379 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0104 | 0.3963 | 0.3875 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0105 | 0.3870 | 0.3595 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0105 | 0.3859 | 0.3566 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0105 | 0.3859 | 0.3566 | 0.0000 | 0.4000 |

### ss_27_120 (`csp60_ianb10`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.715 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.188 µs and 1.361 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.593 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.188 µs and n/a µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5300 | 0.1507 | 0.1491 | 0.1469 | 0.2701 | -0.0368 | 0.4500 | 0.8104 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0405 | 0.0595 | 0.0394 | 0.2568 | 0.0008 | 0.4491 | 0.7111 | -0.0000 | 0.4094 |
| 1 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.4381 | 0.6194 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.4210 | 0.5037 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.4081 | 0.4355 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.3966 | 0.3866 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.3896 | 0.3615 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.3889 | 0.3594 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0403 | 0.0596 | 0.0392 | 0.2568 | 0.0009 | 0.3889 | 0.3594 | 0.0000 | 0.4000 |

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

### ss_m40_120 (`csp30_ianb10`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.714 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.157 µs and 1.356 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.157 µs and n/a µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4002 V | 0.4002 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5228 | 0.0341 | 0.0336 | 0.0333 | 0.3076 | -0.0224 | 0.4674 | 0.8098 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3341 | 0.0161 | 0.0272 | 0.0157 | 0.2961 | 0.0018 | 0.4677 | 0.7149 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.4562 | 0.6265 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.4366 | 0.5144 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.4185 | 0.4461 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.3952 | 0.3905 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.3593 | 0.3390 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.3188 | 0.2956 | -0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0019 | 0.3091 | 0.2857 | 0.0000 | 0.4000 |

### ss_m40_120 (`csp60_ianb10`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.714 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.191 µs and 1.358 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.191 µs and n/a µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4002 V | 0.4002 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5300 | 0.1427 | 0.1417 | 0.1404 | 0.3086 | -0.0328 | 0.4618 | 0.8097 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0161 | 0.0272 | 0.0157 | 0.2961 | -0.0001 | 0.4665 | 0.7143 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0000 | 0.4550 | 0.6257 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0000 | 0.4355 | 0.5135 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0001 | 0.4177 | 0.4452 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0001 | 0.3951 | 0.3900 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0001 | 0.3621 | 0.3411 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0001 | 0.3310 | 0.3066 | -0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0160 | 0.0273 | 0.0157 | 0.2961 | 0.0001 | 0.3247 | 0.3001 | 0.0000 | 0.4000 |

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

### tt_27_120 (`csp30_ianb10`)

typical point.

- **dip**: `flt` minimum 0.492 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.440 µs and 1.362 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.066 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.442 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.3999 V | 0.3999 V | 0.3999 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4499 V | 0.4499 V | 0.4499 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | 3.019 µs | 0.4383 V | 0.4383 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5244 | 0.0972 | 0.0979 | 0.0949 | 0.2340 | -0.0205 | 0.4395 | 0.8093 | -0.0001 | 0.5242 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0681 | 0.0917 | 0.0665 | 0.2230 | 0.0175 | 0.4362 | 0.7079 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.4270 | 0.6139 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.4135 | 0.4969 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.4043 | 0.4299 | -0.0000 | 0.3999 |
| 5 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.3972 | 0.3847 | -0.0000 | 0.3999 |
| 10 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.3939 | 0.3648 | 0.0000 | 0.3999 |
| 30 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.3937 | 0.3637 | 0.0000 | 0.3999 |
| 80 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0179 | 0.3937 | 0.3637 | 0.0000 | 0.3999 |

### tt_27_120 (`csp60_ianb10`)

typical point.

- **dip**: `flt` minimum 0.714 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.181 µs and 1.367 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.181 µs and n/a µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.3999 V | 0.3999 V | 0.3999 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4499 V | 0.4499 V | 0.4499 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5277 | 0.1599 | 0.1586 | 0.1561 | 0.2340 | -0.0344 | 0.4359 | 0.8093 | -0.0001 | 0.5242 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0681 | 0.0917 | 0.0665 | 0.2230 | 0.0014 | 0.4311 | 0.7069 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0015 | 0.4228 | 0.6119 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0015 | 0.4110 | 0.4944 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0016 | 0.4034 | 0.4280 | -0.0000 | 0.3999 |
| 5 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0016 | 0.3978 | 0.3843 | -0.0000 | 0.3999 |
| 10 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0016 | 0.3954 | 0.3661 | 0.0000 | 0.3999 |
| 30 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0016 | 0.3953 | 0.3652 | 0.0000 | 0.3999 |
| 80 µs | 0.4000 | 0.3333 | 0.0678 | 0.0917 | 0.0662 | 0.2230 | 0.0016 | 0.3953 | 0.3652 | 0.0000 | 0.3999 |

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

### tt_m40_120 (`csp30_ianb10`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.713 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.152 µs and 1.357 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.152 µs and n/a µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5220 | 0.0616 | 0.0616 | 0.0605 | 0.2719 | -0.0207 | 0.4459 | 0.8089 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0379 | 0.0533 | 0.0372 | 0.2625 | 0.0044 | 0.4423 | 0.7091 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.4326 | 0.6156 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.4176 | 0.4992 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.4064 | 0.4319 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.3967 | 0.3852 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.3912 | 0.3627 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.3907 | 0.3610 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0045 | 0.3907 | 0.3610 | 0.0000 | 0.4000 |

### tt_m40_120 (`csp60_ianb10`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.713 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.184 µs and 1.363 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.592 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.184 µs and n/a µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4000 V | 0.4000 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5273 | 0.1483 | 0.1473 | 0.1460 | 0.2722 | -0.0308 | 0.4421 | 0.8088 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3340 | 0.0380 | 0.0534 | 0.0372 | 0.2625 | 0.0001 | 0.4403 | 0.7085 | -0.0000 | 0.4061 |
| 1 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.4308 | 0.6147 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.4164 | 0.4981 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.4058 | 0.4310 | -0.0000 | 0.4000 |
| 5 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.3969 | 0.3849 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.3921 | 0.3634 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.3918 | 0.3620 | 0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0378 | 0.0534 | 0.0370 | 0.2625 | 0.0002 | 0.3918 | 0.3620 | 0.0000 | 0.4000 |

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

### wcs_m40_120 (`csp30_ianb10`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.734 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.158 µs and 1.369 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.609 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.158 µs and n/a µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4002 V | 0.4002 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5375 | 0.0440 | 0.0435 | 0.0432 | 0.3059 | -0.0235 | 0.4643 | 0.8114 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3345 | 0.0169 | 0.0278 | 0.0166 | 0.2940 | 0.0018 | 0.4665 | 0.7283 | -0.0000 | 0.4268 |
| 1 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.4570 | 0.6488 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.4402 | 0.5411 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.4245 | 0.4699 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.4037 | 0.4080 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.3707 | 0.3513 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.3376 | 0.3130 | -0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0020 | 0.3300 | 0.3051 | 0.0000 | 0.4000 |

### wcs_m40_120 (`csp60_ianb10`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.734 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 1.191 µs and 1.373 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.608 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 3.191 µs and n/a µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | n/a µs | 0.4002 V | 0.4002 V | 0.4000 V | 9.90 ns |
| 0.45 V | n/a µs | 0.4500 V | 0.4500 V | 0.4500 V | 9.90 ns |
| 0.50 V | n/a µs | 0.5000 V | 0.5000 V | 0.5000 V | 9.90 ns |
| 0.55 V | n/a µs | 0.5500 V | 0.5500 V | 0.5500 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5459 | 0.1563 | 0.1550 | 0.1540 | 0.3066 | -0.0337 | 0.4589 | 0.8114 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3344 | 0.0170 | 0.0279 | 0.0166 | 0.2940 | -0.0001 | 0.4652 | 0.7278 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0000 | 0.4557 | 0.6481 | -0.0000 | 0.4088 |
| 2 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0000 | 0.4391 | 0.5402 | -0.0000 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0001 | 0.4236 | 0.4689 | -0.0000 | 0.4002 |
| 5 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0001 | 0.4033 | 0.4073 | -0.0000 | 0.4000 |
| 10 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0001 | 0.3725 | 0.3524 | -0.0000 | 0.4000 |
| 30 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0001 | 0.3467 | 0.3211 | -0.0000 | 0.4000 |
| 80 µs | 0.4000 | 0.3333 | 0.0168 | 0.0280 | 0.0164 | 0.2940 | 0.0001 | 0.3425 | 0.3165 | 0.0000 | 0.4000 |
