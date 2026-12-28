# Record 2026-12-28-second-stage-ibp36: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 2 candidate(s) on the batch fleet: job `klt-sim-a2eba5280157`, c6i.4xlarge, pool of 8, 24 of 24 decks passed in 52 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows [2026-12-28-second-stage](2026-12-28-second-stage.md): the same eight points, with two candidates of that record whose output-inverter PMOS IBP is 36 um instead of 12 um.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `csn_oa_ianb20_ibp36`: SHA-256 `d4d4c07be72eca7eb5d66021b1b8e5952b8fcb9fe6f4e6d169f2f8c5b55a063b` (`csn_oa_ianb20_ibp36.spice`)
- `csn_oa_w1_ianb20_ibp36`: SHA-256 `1f6b4464d20e5c3471e2207f542d2ff7fe7f6c3a8ad2fa0a9bac9547fca6a233` (`csn_oa_w1_ianb20_ibp36.spice`)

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

### bcs_m40_108 (`csn_oa_ianb20_ibp36`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.327 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.157 µs and 1.287 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.157 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.691 µs | 0.3999 V | 0.3999 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.769 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.294 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.998 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4817 | 0.0937 | 0.0946 | 0.0921 | 0.2377 | 0.0506 | 0.4514 | 0.7375 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5389 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3407 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.1019 | -0.0005 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0242 | 0.1014 | 0.3995 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0024 | 0.3997 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0004 |

### bcs_m40_108 (`csn_oa_w1_ianb20_ibp36`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.683 µs | 0.3998 V | 0.3998 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.764 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.288 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.990 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1120 | 0.4820 | 0.7378 | -0.0001 | 0.4954 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5356 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3383 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.1010 | -0.0005 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0240 | 0.1033 | 0.3995 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0024 | 0.3997 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0004 |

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

### fs_m40_120 (`csn_oa_ianb20_ibp36`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.163 µs and 1.263 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.163 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 13.981 µs | 0.4000 V | 0.4000 V | 0.0005 V | 9.90 ns |
| 0.45 V | 5.719 µs | 0.4500 V | 0.4501 V | 0.0003 V | 9.90 ns |
| 0.50 V | 3.845 µs | 0.5001 V | 0.5001 V | 0.0002 V | 9.90 ns |
| 0.55 V | 3.049 µs | 0.3602 V | 0.3602 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5214 | 0.0392 | 0.0385 | 0.0382 | 0.2524 | -0.0204 | 0.4565 | 0.8051 | -0.0001 | 0.5405 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6407 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4432 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1681 | -0.0004 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0522 | -0.0038 | 0.4000 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0085 | 0.0183 | 0.4000 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0003 | 0.1652 | 0.3852 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3980 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3980 | 0.0005 |

### fs_m40_120 (`csn_oa_w1_ianb20_ibp36`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 13.968 µs | 0.4000 V | 0.4000 V | 0.0005 V | 9.90 ns |
| 0.45 V | 5.713 µs | 0.4500 V | 0.4501 V | 0.0003 V | 9.90 ns |
| 0.50 V | 3.840 µs | 0.5001 V | 0.5001 V | 0.0002 V | 9.90 ns |
| 0.55 V | 3.044 µs | 0.3459 V | 0.3459 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0290 | 0.4843 | 0.8053 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.6352 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4391 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1659 | -0.0004 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0516 | -0.0038 | 0.4000 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0084 | 0.0185 | 0.4000 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0003 | 0.1655 | 0.3850 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3980 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3980 | 0.0005 |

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

### res_wcs_27_120 (`csn_oa_ianb20_ibp36`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.490 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.102 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.805 µs | 0.3999 V | 0.3999 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.924 µs | 0.4499 V | 0.4499 V | 0.0003 V | 9.90 ns |
| 0.50 V | 3.394 µs | 0.4999 V | 0.4999 V | 0.0002 V | 9.90 ns |
| 0.55 V | 3.035 µs | 0.4092 V | 0.4092 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5393 | 0.1102 | 0.1100 | 0.1078 | 0.2292 | -0.0206 | 0.4380 | 0.8072 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0010 | 0.6528 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0008 | 0.4833 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.2443 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0002 | 0.0957 | 0.0016 | 0.3999 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0188 | 0.2651 | 0.0557 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0002 | 0.3984 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |

### res_wcs_27_120 (`csn_oa_w1_ianb20_ibp36`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.487 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.101 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.800 µs | 0.3999 V | 0.3999 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.920 µs | 0.4499 V | 0.4499 V | 0.0003 V | 9.90 ns |
| 0.50 V | 3.389 µs | 0.4999 V | 0.4999 V | 0.0002 V | 9.90 ns |
| 0.55 V | 3.028 µs | 0.3744 V | 0.3744 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5397 | 0.1016 | 0.1015 | 0.0993 | 0.2293 | 0.0062 | 0.4460 | 0.8072 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0010 | 0.6510 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0008 | 0.4819 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.2434 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0002 | 0.0953 | 0.0017 | 0.3999 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0187 | 0.2660 | 0.0510 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0002 | 0.3984 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |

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

### ss_27_120 (`csn_oa_ianb20_ibp36`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.428 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.167 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 5.824 µs | 0.4000 V | 0.4000 V | 0.0012 V | 9.90 ns |
| 0.45 V | 4.074 µs | 0.4501 V | 0.4501 V | 0.0005 V | 9.90 ns |
| 0.50 V | 3.255 µs | 0.4973 V | 0.4973 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.771 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5251 | 0.0660 | 0.0655 | 0.0640 | 0.2674 | -0.0334 | 0.4517 | 0.8065 | -0.0001 | 0.5480 |
| 0.5 µs | 0.4000 | 0.3036 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0017 | 0.6377 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0012 | 0.4427 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0005 | 0.1758 | -0.0004 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0563 | 0.0058 | 0.4000 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0082 | 0.1888 | 0.3927 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0001 | 0.3987 | 0.0012 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3987 | 0.0012 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3987 | 0.0012 |

### ss_27_120 (`csn_oa_w1_ianb20_ibp36`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.426 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 5.816 µs | 0.4000 V | 0.4000 V | 0.0012 V | 9.90 ns |
| 0.45 V | 4.068 µs | 0.4501 V | 0.4501 V | 0.0005 V | 9.90 ns |
| 0.50 V | 3.251 µs | 0.4969 V | 0.4969 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.766 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5258 | 0.0598 | 0.0593 | 0.0579 | 0.2674 | 0.0022 | 0.4667 | 0.8066 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0017 | 0.6341 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0012 | 0.4401 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0005 | 0.1744 | -0.0004 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0558 | 0.0060 | 0.4000 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0082 | 0.1900 | 0.3924 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0001 | 0.3987 | 0.0012 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3987 | 0.0012 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3987 | 0.0012 |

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

### ss_m40_120 (`csn_oa_ianb20_ibp36`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.422 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 36.385 µs | 0.4001 V | 0.4001 V | 0.0033 V | 9.90 ns |
| 0.45 V | 9.313 µs | 0.4500 V | 0.4503 V | 0.0010 V | 9.90 ns |
| 0.50 V | 4.772 µs | 0.5000 V | 0.5006 V | 0.0004 V | 9.90 ns |
| 0.55 V | 3.448 µs | 0.5504 V | 0.5506 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5229 | 0.0302 | 0.0292 | 0.0293 | 0.3056 | -0.0807 | 0.4416 | 0.8057 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0280 | 0.0156 | 0.2961 | 0.3637 | 0.0040 | 0.6884 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4768 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1815 | -0.0025 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0572 | -0.0144 | 0.4001 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0103 | -0.0108 | 0.4000 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0004 | 0.0465 | 0.4001 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0001 | 0.2850 | 0.3434 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0033 |

### ss_m40_120 (`csn_oa_w1_ianb20_ibp36`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 36.373 µs | 0.4001 V | 0.4001 V | 0.0033 V | 9.90 ns |
| 0.45 V | 9.305 µs | 0.4500 V | 0.4503 V | 0.0010 V | 9.90 ns |
| 0.50 V | 4.767 µs | 0.5000 V | 0.5006 V | 0.0004 V | 9.90 ns |
| 0.55 V | 3.443 µs | 0.5504 V | 0.5506 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0242 | 0.0232 | 0.0234 | 0.3055 | -0.0470 | 0.4552 | 0.8058 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3790 | 0.0030 | 0.6819 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4722 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1791 | -0.0027 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0565 | -0.0145 | 0.4001 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0102 | -0.0107 | 0.4000 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0004 | 0.0467 | 0.4001 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0001 | 0.2851 | 0.3432 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0033 |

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

### tt_27_120 (`csn_oa_ianb20_ibp36`)

typical point.

- **dip**: `flt` minimum 0.433 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and 1.268 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.059 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.133 µs | 0.3998 V | 0.3998 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.347 µs | 0.4491 V | 0.4491 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.880 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.566 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5249 | 0.1028 | 0.1029 | 0.1003 | 0.2321 | -0.0096 | 0.4430 | 0.8053 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.6247 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4350 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1804 | -0.0001 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0001 | 0.0580 | 0.0176 | 0.3998 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0084 | 0.3973 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |

### tt_27_120 (`csn_oa_w1_ianb20_ibp36`)

typical point.

- **dip**: `flt` minimum 0.430 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.059 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.128 µs | 0.3998 V | 0.3998 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.341 µs | 0.4491 V | 0.4491 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.875 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.560 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0967 | 0.0970 | 0.0943 | 0.2321 | 0.0260 | 0.4552 | 0.8054 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.6223 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4333 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1795 | -0.0001 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0577 | 0.0180 | 0.3998 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0084 | 0.3973 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3985 | 0.0005 |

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

### tt_m40_120 (`csn_oa_ianb20_ibp36`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.427 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 8.196 µs | 0.4000 V | 0.4001 V | 0.0009 V | 9.90 ns |
| 0.45 V | 4.580 µs | 0.4500 V | 0.4502 V | 0.0004 V | 9.90 ns |
| 0.50 V | 3.404 µs | 0.5003 V | 0.5003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.802 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5223 | 0.0631 | 0.0627 | 0.0619 | 0.2704 | -0.0425 | 0.4386 | 0.8049 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0290 | 0.0572 | 0.0284 | 0.2625 | 0.4000 | 0.0012 | 0.6383 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4425 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1714 | -0.0007 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0536 | -0.0041 | 0.4000 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0079 | 0.0645 | 0.4001 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0005 | 0.3609 | 0.0022 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0009 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0009 |

### tt_m40_120 (`csn_oa_w1_ianb20_ibp36`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 8.188 µs | 0.4000 V | 0.4001 V | 0.0009 V | 9.90 ns |
| 0.45 V | 4.575 µs | 0.4500 V | 0.4502 V | 0.0004 V | 9.90 ns |
| 0.50 V | 3.400 µs | 0.5003 V | 0.5003 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.798 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5232 | 0.0582 | 0.0579 | 0.0570 | 0.2704 | -0.0044 | 0.4531 | 0.8050 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0011 | 0.6347 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4398 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1700 | -0.0008 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0532 | -0.0040 | 0.4000 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0079 | 0.0651 | 0.4001 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0005 | 0.3614 | 0.0022 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0009 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0009 |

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

### wcs_m40_120 (`csn_oa_ianb20_ibp36`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.485 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and 1.273 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.087 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.183 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 37.155 µs | 0.4001 V | 0.4001 V | 0.0033 V | 9.90 ns |
| 0.45 V | 10.107 µs | 0.4500 V | 0.4503 V | 0.0010 V | 9.90 ns |
| 0.50 V | 5.452 µs | 0.5000 V | 0.5005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 4.007 µs | 0.5500 V | 0.5506 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5372 | 0.0375 | 0.0366 | 0.0366 | 0.3039 | -0.0913 | 0.4363 | 0.8077 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0172 | 0.0284 | 0.0168 | 0.2940 | 0.3458 | 0.0056 | 0.7109 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5244 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2466 | -0.0004 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0922 | -0.0099 | 0.4001 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0202 | -0.0135 | 0.4000 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0008 | 0.0370 | 0.4001 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.2790 | 0.3554 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0033 |

### wcs_m40_120 (`csn_oa_w1_ianb20_ibp36`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.484 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.087 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 37.143 µs | 0.4001 V | 0.4001 V | 0.0033 V | 9.90 ns |
| 0.45 V | 10.099 µs | 0.4500 V | 0.4503 V | 0.0010 V | 9.90 ns |
| 0.50 V | 5.447 µs | 0.5000 V | 0.5005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 4.002 µs | 0.5500 V | 0.5506 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0268 | 0.0270 | 0.3037 | -0.0672 | 0.4445 | 0.8077 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3643 | 0.0037 | 0.7056 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5204 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2439 | -0.0004 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0913 | -0.0100 | 0.4001 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0200 | -0.0134 | 0.4000 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0008 | 0.0372 | 0.4001 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.2791 | 0.3553 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0033 |
