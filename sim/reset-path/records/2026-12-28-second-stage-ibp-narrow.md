# Record 2026-12-28-second-stage-ibp-narrow: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 2 candidate(s) on the batch fleet: job `klt-sim-4b72392da71c`, c7i.4xlarge, pool of 8, 24 of 24 decks passed in 44 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows [2026-12-28-second-stage](2026-12-28-second-stage.md): the same eight points, with csn_oa_w1_ianb20 at an output-inverter PMOS IBP of 6 and 4 um instead of 12 um.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `csn_oa_w1_ianb20_ibp6`: SHA-256 `7c433963c786e4db7744f73fd52a80f898a98cf73e185e2fd7131f6b9a28db17` (`csn_oa_w1_ianb20_ibp6.spice`)
- `csn_oa_w1_ianb20_ibp4`: SHA-256 `c67a4bce68f2de2601394dfb0bf2e46097190ad7a6ed6bf41939ef5f31f95140` (`csn_oa_w1_ianb20_ibp4.spice`)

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

### bcs_m40_108 (`csn_oa_w1_ianb20_ibp4`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.319 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.273 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.977 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.780 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.646 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2377 | 0.1114 | 0.4823 | 0.7422 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5361 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3359 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0965 | 0.0373 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0202 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`csn_oa_w1_ianb20_ibp6`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.319 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.197 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.922 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.737 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.609 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2377 | 0.1118 | 0.4824 | 0.7420 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5360 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3359 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0963 | 0.0590 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0202 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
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

### fs_m40_120 (`csn_oa_w1_ianb20_ibp4`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.735 µs | 0.4002 V | 0.4002 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.958 µs | 0.0777 V | 0.0777 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.521 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.236 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0289 | 0.4847 | 0.8102 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6370 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4380 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1623 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0475 | 0.0682 | 0.4002 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0057 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### fs_m40_120 (`csn_oa_w1_ianb20_ibp6`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.541 µs | 0.4003 V | 0.4003 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.848 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.446 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.180 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0292 | 0.4848 | 0.8099 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6369 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4381 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1624 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0474 | 0.1040 | 0.4002 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0056 | 0.3999 | 0.0005 |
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

### res_wcs_27_120 (`csn_oa_w1_ianb20_ibp4`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.485 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.088 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.464 µs | 0.3998 V | 0.3998 V | 0.0005 V | 9.90 ns |
| 0.45 V | 3.080 µs | 0.4244 V | 0.4244 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.812 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.618 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5398 | 0.1016 | 0.1016 | 0.0993 | 0.2293 | 0.0060 | 0.4462 | 0.8119 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0010 | 0.6528 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0008 | 0.4813 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.2401 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0913 | 0.0406 | 0.3998 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0153 | 0.3992 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0001 | 0.3996 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3996 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3996 | 0.0005 |

### res_wcs_27_120 (`csn_oa_w1_ianb20_ibp6`)

the step takes 3.3 to 3.5 µs at typical MOS.

- **dip**: `flt` minimum 0.485 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.090 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.340 µs | 0.3998 V | 0.3998 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.985 µs | 0.1185 V | 0.1185 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.734 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.549 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5398 | 0.1016 | 0.1016 | 0.0993 | 0.2293 | 0.0060 | 0.4462 | 0.8117 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0575 | 0.2200 | 0.3999 | 0.0010 | 0.6527 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0008 | 0.4813 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0004 | 0.2403 | -0.0000 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0001 | 0.0910 | 0.0739 | 0.3995 |
| 5 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0153 | 0.3995 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0001 | 0.3997 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0588 | 0.0961 | 0.0574 | 0.2200 | 0.3999 | 0.0000 | 0.0000 | 0.3997 | 0.0005 |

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

### ss_27_120 (`csn_oa_w1_ianb20_ibp4`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.316 µs | 0.3994 V | 0.3994 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.788 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.451 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.213 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5258 | 0.0598 | 0.0594 | 0.0579 | 0.2674 | 0.0020 | 0.4671 | 0.8115 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0017 | 0.6357 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0011 | 0.4388 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.1706 | -0.0000 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0508 | 0.2064 | 0.3965 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0060 | 0.3998 | 0.0011 |
| 10 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0011 |
| 30 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0011 |
| 80 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0011 |

### ss_27_120 (`csn_oa_w1_ianb20_ibp6`)

the step takes 3.9 to 4.4 µs.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and 1.274 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.161 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.155 µs | 0.3862 V | 0.3862 V | 0.0011 V | 9.90 ns |
| 0.45 V | 2.681 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.50 V | 2.371 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.55 V | 2.151 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5258 | 0.0598 | 0.0594 | 0.0579 | 0.2674 | 0.0019 | 0.4670 | 0.8113 | -0.0001 | 0.5481 |
| 0.5 µs | 0.4000 | 0.3035 | 0.0326 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0017 | 0.6356 | -0.0000 | 0.4092 |
| 1 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0011 | 0.4389 | -0.0000 | 0.4009 |
| 2 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0004 | 0.1708 | 0.0001 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0001 | 0.0508 | 0.2961 | 0.3397 |
| 5 µs | 0.4000 | 0.3034 | 0.0325 | 0.0639 | 0.0316 | 0.2568 | 0.4000 | 0.0000 | 0.0059 | 0.3998 | 0.0011 |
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

### ss_m40_120 (`csn_oa_w1_ianb20_ibp4`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.623 µs | 0.4003 V | 0.4008 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.322 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.702 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.319 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0242 | 0.0232 | 0.0235 | 0.3055 | -0.0468 | 0.4556 | 0.8106 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3238 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3790 | 0.0030 | 0.6834 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4707 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1749 | -0.0017 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0524 | 0.0172 | 0.4003 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0066 | 0.3924 | 0.0046 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`csn_oa_w1_ianb20_ibp6`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.295 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.170 µs | 0.4467 V | 0.4467 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.608 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.250 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0242 | 0.0232 | 0.0235 | 0.3055 | -0.0469 | 0.4556 | 0.8104 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3790 | 0.0030 | 0.6832 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4707 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1751 | -0.0017 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0521 | 0.0291 | 0.4003 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0064 | 0.4000 | 0.0033 |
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

### tt_27_120 (`csn_oa_w1_ianb20_ibp4`)

typical point.

- **dip**: `flt` minimum 0.427 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.940 µs | 0.0224 V | 0.0224 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.605 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.373 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.205 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0970 | 0.0943 | 0.2321 | 0.0259 | 0.4555 | 0.8104 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.6237 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4319 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1757 | 0.0001 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0528 | 0.3808 | 0.0006 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0061 | 0.3995 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3996 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3996 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3996 | 0.0005 |

### tt_27_120 (`csn_oa_w1_ianb20_ibp6`)

typical point.

- **dip**: `flt` minimum 0.427 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.831 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.522 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.305 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.146 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0970 | 0.0943 | 0.2321 | 0.0259 | 0.4555 | 0.8101 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0011 | 0.6237 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4320 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1759 | 0.0002 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0524 | 0.3964 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0061 | 0.3997 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3997 | 0.0005 |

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

### tt_m40_120 (`csn_oa_w1_ianb20_ibp4`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.422 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.347 µs | 0.4004 V | 0.4004 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.746 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.378 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.127 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5232 | 0.0582 | 0.0579 | 0.0570 | 0.2704 | -0.0043 | 0.4535 | 0.8099 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0012 | 0.6361 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4384 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1660 | -0.0003 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0481 | 0.1877 | 0.3996 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### tt_m40_120 (`csn_oa_w1_ianb20_ibp6`)

the step takes 3.5 µs.

- **dip**: `flt` minimum 0.422 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and 1.269 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.160 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.201 µs | 0.3975 V | 0.3975 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.656 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 2.312 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.076 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5232 | 0.0582 | 0.0579 | 0.0570 | 0.2704 | -0.0043 | 0.4535 | 0.8097 | -0.0001 | 0.5280 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0012 | 0.6362 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0008 | 0.4387 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0003 | 0.1662 | -0.0003 | 0.4000 |
| 3.125 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0001 | 0.0483 | 0.2699 | 0.3809 |
| 5 µs | 0.4000 | 0.3033 | 0.0289 | 0.0572 | 0.0283 | 0.2625 | 0.4000 | 0.0000 | 0.0055 | 0.4000 | 0.0009 |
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

### wcs_m40_120 (`csn_oa_w1_ianb20_ibp4`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.077 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 5.285 µs | 0.4002 V | 0.4007 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.862 µs | 0.4501 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.162 µs | 0.4991 V | 0.4991 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.724 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0268 | 0.0270 | 0.3037 | -0.0672 | 0.4448 | 0.8122 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3642 | 0.0037 | 0.7077 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5200 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2402 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0878 | -0.0015 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0156 | 0.3045 | 0.3876 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`csn_oa_w1_ianb20_ibp6`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.079 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.931 µs | 0.4002 V | 0.4008 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.692 µs | 0.4502 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.054 µs | 0.3997 V | 0.3997 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.646 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0268 | 0.0270 | 0.3037 | -0.0671 | 0.4448 | 0.8120 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3643 | 0.0037 | 0.7073 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5197 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2402 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0878 | 0.0004 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0155 | 0.3646 | 0.1859 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
