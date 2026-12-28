# Record 2026-12-28-step-clamp-off-leak: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 9 candidate(s) on the batch fleet: job `klt-sim-d4ce272a1d7e`, c7i.4xlarge, pool of 8, 160 of 160 decks passed in 364 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

The same clamp with a second leak, an NMOS with its gate at vss (XNKH). a, b, c: XPK 8, 20, 50 um; 1, 2, 3: XNKH 2, 10, 50 um.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `a1`: SHA-256 `465a45a1d3d0a5a92d7fed9fd59e3df0e1c996a78d943001197613842c4c06e6` (`a1.spice`)
- `a2`: SHA-256 `7abfbfe0eeb057f8f0e945314e4e5d555796a0a1ba0738c1b3f0cd1e66291386` (`a2.spice`)
- `a3`: SHA-256 `af7022c856a113ec58d59d7412174e102e5a344205b9f9791f6134c24b128e7f` (`a3.spice`)
- `b1`: SHA-256 `54109663186c7741922a3d746be86087684a2c09a53186f08d970283a5621512` (`b1.spice`)
- `b2`: SHA-256 `69dcf90076884061b8acc3d3355eb8eda15c61e842655341048453463c3b8500` (`b2.spice`)
- `b3`: SHA-256 `847d3e1cc3291686b91583496326540e4e9192a086170c5029fd2ffcef51913e` (`b3.spice`)
- `c1`: SHA-256 `a7c88cfb5abe56192d070a69751e442804458e2bd9d60e3e469843375b97e103` (`c1.spice`)
- `c2`: SHA-256 `7e0cf3369d44832d0a68d6b475a8cab1949511d4f847689b032038817ce0cf23` (`c2.spice`)
- `c3`: SHA-256 `89355ad442aad192f7edc0cd9ccc35031a200add5d5bffc6ffba9265072d5a87` (`c3.spice`)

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

### bcs_125_132 (`a1`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.233 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.702 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.589 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.506 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.442 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2084 | 0.2106 | 0.2007 | 0.1435 | 0.0123 | 0.3959 | 0.6154 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3263 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2028 | 0.0014 | 0.3920 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0619 | 0.3559 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0127 | 0.3915 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`a2`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.247 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.744 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.630 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.546 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.481 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2084 | 0.2106 | 0.2007 | 0.1435 | 0.0123 | 0.3964 | 0.6235 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3389 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2116 | 0.0010 | 0.3920 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0656 | 0.3484 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0134 | 0.3913 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`a3`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.288 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.884 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.774 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.694 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.632 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2083 | 0.2105 | 0.2006 | 0.1436 | 0.0126 | 0.3980 | 0.6521 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.3841 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2427 | 0.0004 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0791 | 0.2727 | 0.0007 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0164 | 0.3904 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0012 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`b1`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.208 V; pin minimum 0.594 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.647 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.525 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.434 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.361 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2085 | 0.2107 | 0.2007 | 0.1435 | 0.0122 | 0.3959 | 0.6142 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.3094 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0003 | 0.1913 | 0.0019 | 0.3919 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0575 | 0.3628 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0119 | 0.3917 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0010 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |

### bcs_125_132 (`b2`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.225 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.702 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.582 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.492 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.420 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2085 | 0.2107 | 0.2008 | 0.1435 | 0.0122 | 0.3963 | 0.6199 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0006 | 0.3253 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2024 | 0.0014 | 0.3920 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0620 | 0.3557 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0128 | 0.3914 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0011 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |

### bcs_125_132 (`b3`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.280 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.021 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.859 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.749 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.668 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.605 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2084 | 0.2106 | 0.2006 | 0.1435 | 0.0125 | 0.3973 | 0.6399 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.3745 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2365 | 0.0005 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0768 | 0.3042 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0160 | 0.3905 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0013 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |

### bcs_125_132 (`c1`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.135 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.009 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.509 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.334 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.186 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.049 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2080 | 0.2102 | 0.2002 | 0.1436 | 0.0132 | 0.4002 | 0.6965 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1355 | 0.2036 | 0.1310 | 0.1326 | 0.3914 | 0.0005 | 0.2702 | 0.0002 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0003 | 0.1649 | 0.0044 | 0.3913 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0478 | 0.3737 | 0.0002 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0102 | 0.3921 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0012 | 0.3940 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |

### bcs_125_132 (`c2`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.181 V; pin minimum 0.586 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.013 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.675 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.516 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.384 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.269 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2080 | 0.2102 | 0.2002 | 0.1436 | 0.0132 | 0.4004 | 0.6998 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1355 | 0.2036 | 0.1309 | 0.1327 | 0.3915 | 0.0005 | 0.3151 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0003 | 0.1958 | 0.0017 | 0.3919 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0600 | 0.3591 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0128 | 0.3914 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0014 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |

### bcs_125_132 (`c3`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.315 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.975 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.848 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.750 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.672 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2078 | 0.2101 | 0.2001 | 0.1437 | 0.0133 | 0.4012 | 0.7137 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.4109 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2622 | 0.0002 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0888 | 0.1100 | 0.3092 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0193 | 0.3895 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0018 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |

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

### bcs_m40_108 (`a1`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.535 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.517 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.289 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.554 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0915 | 0.0925 | 0.0899 | 0.2383 | 0.1168 | 0.4785 | 0.6761 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3121 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0002 | 0.1704 | 0.0003 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0444 | 0.3998 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0093 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`a2`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.381 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.200 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.578 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.551 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0914 | 0.0925 | 0.0899 | 0.2384 | 0.1171 | 0.4800 | 0.6876 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.2664 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0002 | 0.1431 | 0.0034 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0367 | 0.3999 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0077 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`a3`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.375 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.288 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.657 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0915 | 0.0925 | 0.0899 | 0.2386 | 0.1176 | 0.4835 | 0.7226 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0306 | 0.3999 | 0.0004 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0145 | 0.4000 | 0.0004 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0036 | 0.4000 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`b1`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.311 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.184 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.605 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.554 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0913 | 0.0924 | 0.0897 | 0.2385 | 0.1176 | 0.4806 | 0.6905 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0003 | 0.2430 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0002 | 0.1305 | 0.0091 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0334 | 0.3999 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0070 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0005 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`b2`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.130 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.185 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.627 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.554 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0913 | 0.0924 | 0.0897 | 0.2386 | 0.1176 | 0.4815 | 0.6986 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0535 | 0.0903 | 0.0525 | 0.2318 | 0.4000 | 0.0003 | 0.1914 | 0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.1025 | 0.0849 | 0.4003 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0260 | 0.3999 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0054 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`b3`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.339 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.359 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.667 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.554 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0913 | 0.0924 | 0.0897 | 0.2387 | 0.1172 | 0.4833 | 0.7232 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0119 | 0.3999 | 0.0004 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0046 | 0.4000 | 0.0004 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`c1`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.096 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.851 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.682 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.562 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0920 | 0.0930 | 0.0904 | 0.2384 | 0.1135 | 0.4828 | 0.7378 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5339 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3363 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0980 | 0.1219 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0211 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0016 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`c2`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.095 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.851 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.682 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.562 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0920 | 0.0930 | 0.0904 | 0.2383 | 0.1136 | 0.4828 | 0.7378 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5338 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3363 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0979 | 0.1224 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0211 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0016 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`c3`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.096 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.851 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.682 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.562 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0920 | 0.0931 | 0.0905 | 0.2382 | 0.1133 | 0.4827 | 0.7378 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5339 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0005 | 0.3364 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0981 | 0.1211 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0211 | 0.3999 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0016 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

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

### ff_125_132 (`a1`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.287 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.052 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.918 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.820 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.747 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2159 | 0.2168 | 0.2085 | 0.1389 | 0.0061 | 0.3989 | 0.6304 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3470 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2375 | 0.0005 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.0964 | 0.0618 | 0.3629 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0269 | 0.3867 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0030 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |

### ff_125_132 (`a2`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.299 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.036 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.106 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.972 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.874 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.799 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2159 | 0.2168 | 0.2085 | 0.1389 | 0.0062 | 0.3993 | 0.6381 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.3612 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2479 | 0.0003 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1021 | 0.0447 | 0.3752 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0287 | 0.3860 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0032 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |

### ff_125_132 (`a3`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.344 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.278 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.149 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.056 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.984 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2158 | 0.2167 | 0.2084 | 0.1389 | 0.0064 | 0.4006 | 0.6652 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.4094 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2830 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1210 | 0.0196 | 0.3870 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0351 | 0.3828 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0039 | 0.3935 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |

### ff_125_132 (`b1`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.263 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.986 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.844 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.736 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.651 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2158 | 0.2167 | 0.2084 | 0.1389 | 0.0064 | 0.3987 | 0.6288 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1349 | 0.1280 | 0.3904 | 0.0005 | 0.3297 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2247 | 0.0007 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0899 | 0.1010 | 0.3155 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0250 | 0.3875 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0029 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |

### ff_125_132 (`b2`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.281 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.056 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.916 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.811 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.730 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2158 | 0.2167 | 0.2084 | 0.1389 | 0.0063 | 0.3990 | 0.6342 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3471 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2377 | 0.0005 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.0969 | 0.0602 | 0.3643 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0272 | 0.3866 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0031 | 0.3936 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |

### ff_125_132 (`b3`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.335 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.248 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.119 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.025 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.952 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5464 | 0.2157 | 0.2166 | 0.2083 | 0.1389 | 0.0064 | 0.3999 | 0.6530 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.3992 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2758 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1174 | 0.0225 | 0.3860 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0340 | 0.3834 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0039 | 0.3935 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |

### ff_125_132 (`c1`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.175 V; pin minimum 0.581 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.019 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.842 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.636 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.464 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.304 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2153 | 0.2162 | 0.2079 | 0.1390 | 0.0070 | 0.4024 | 0.7071 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2071 | 0.1349 | 0.1279 | 0.3904 | 0.0005 | 0.2937 | 0.0001 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0003 | 0.1988 | 0.0015 | 0.3919 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0774 | 0.3008 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0216 | 0.3888 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0028 | 0.3937 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |

### ff_125_132 (`c2`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.236 V; pin minimum 0.595 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.043 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.858 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.707 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.573 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2153 | 0.2162 | 0.2079 | 0.1390 | 0.0069 | 0.4026 | 0.7103 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1393 | 0.2072 | 0.1350 | 0.1279 | 0.3904 | 0.0005 | 0.3412 | 0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2339 | 0.0005 | 0.3921 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.0955 | 0.0658 | 0.3594 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0272 | 0.3866 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0035 | 0.3935 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |

### ff_125_132 (`c3`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.369 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.394 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.246 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.133 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.040 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2152 | 0.2161 | 0.2077 | 0.1390 | 0.0071 | 0.4032 | 0.7228 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4395 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3056 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1343 | 0.0121 | 0.3893 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0406 | 0.3794 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0050 | 0.3932 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0006 | 0.3941 | 0.0002 |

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

### fs_125_132 (`a1`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.287 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.034 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.321 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.109 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.955 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.843 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1495 | 0.1491 | 0.1437 | 0.1556 | 0.0106 | 0.4150 | 0.6829 | -0.0003 | 0.5319 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3678 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2472 | 0.0001 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.0971 | 0.0185 | 0.3867 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0284 | 0.3824 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0033 | 0.3928 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |

### fs_125_132 (`a2`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.291 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.035 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.352 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.135 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.977 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.863 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1495 | 0.1491 | 0.1437 | 0.1556 | 0.0106 | 0.4156 | 0.6904 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3762 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2537 | 0.0001 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1001 | 0.0161 | 0.3875 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0295 | 0.3816 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0034 | 0.3928 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |

### fs_125_132 (`a3`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.336 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.043 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.512 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.300 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.146 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.034 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1493 | 0.1490 | 0.1435 | 0.1557 | 0.0110 | 0.4175 | 0.7163 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.4235 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.2897 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1173 | 0.0077 | 0.3900 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0354 | 0.3768 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0041 | 0.3926 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |

### fs_125_132 (`b1`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.252 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.233 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.007 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.837 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.710 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5510 | 0.1495 | 0.1491 | 0.1437 | 0.1556 | 0.0105 | 0.4150 | 0.6827 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1408 | 0.1013 | 0.1439 | 0.3939 | 0.0006 | 0.3428 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2283 | 0.0001 | 0.3917 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.0888 | 0.0279 | 0.3831 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0258 | 0.3840 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0031 | 0.3929 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0003 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |

### fs_125_132 (`b2`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.262 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.283 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.056 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.886 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.758 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5510 | 0.1495 | 0.1491 | 0.1437 | 0.1556 | 0.0106 | 0.4155 | 0.6879 | -0.0003 | 0.5321 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1407 | 0.1012 | 0.1439 | 0.3939 | 0.0006 | 0.3562 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2385 | 0.0001 | 0.3917 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.0934 | 0.0220 | 0.3854 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0274 | 0.3830 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0033 | 0.3928 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0003 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |

### fs_125_132 (`b3`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.323 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.041 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.481 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.265 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.109 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.994 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1494 | 0.1491 | 0.1436 | 0.1556 | 0.0108 | 0.4168 | 0.7060 | -0.0003 | 0.5321 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.4124 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.2815 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1136 | 0.0090 | 0.3896 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0343 | 0.3778 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0041 | 0.3926 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0003 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |

### fs_125_132 (`c1`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.262 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.191 µs and 1.257 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.032 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.191 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.856 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.534 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.258 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.016 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5508 | 0.1484 | 0.1481 | 0.1426 | 0.1560 | 0.0127 | 0.4207 | 0.7650 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0004 | 0.2460 | 0.0001 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1596 | 0.0015 | 0.3914 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0600 | 0.2785 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0172 | 0.3884 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0024 | 0.3930 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0006 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0005 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0005 | 0.3935 | 0.0002 |

### fs_125_132 (`c2`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.314 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.191 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.040 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.191 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.071 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.771 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.524 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.348 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5508 | 0.1484 | 0.1481 | 0.1426 | 0.1560 | 0.0126 | 0.4209 | 0.7679 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1407 | 0.1012 | 0.1439 | 0.3939 | 0.0005 | 0.2971 | 0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1960 | 0.0004 | 0.3917 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0750 | 0.0665 | 0.3600 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0218 | 0.3862 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0030 | 0.3929 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0006 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0005 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0005 | 0.3935 | 0.0002 |

### fs_125_132 (`c3`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.062 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.556 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.314 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.134 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.192 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5508 | 0.1485 | 0.1481 | 0.1426 | 0.1561 | 0.0124 | 0.4219 | 0.7792 | -0.0003 | 0.5319 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.4310 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.2963 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1216 | 0.0065 | 0.3903 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0376 | 0.3746 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0048 | 0.3924 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0006 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0005 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0005 | 0.3935 | 0.0002 |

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

### fs_m40_120 (`a1`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.287 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.673 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.029 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.089 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0356 | 0.0350 | 0.0346 | 0.2531 | 0.0335 | 0.4824 | 0.7413 | -0.0001 | 0.5403 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0004 | 0.2735 | -0.0000 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1642 | -0.0002 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0556 | 0.1246 | 0.4005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0157 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0018 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`a2`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.945 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.291 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.051 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.094 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0356 | 0.0350 | 0.0346 | 0.2532 | 0.0337 | 0.4836 | 0.7525 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0003 | 0.1838 | -0.0003 | 0.4142 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1132 | 0.0018 | 0.4027 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0382 | 0.2986 | 0.1987 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0106 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`a3`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.472 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.800 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.194 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.095 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0356 | 0.0350 | 0.0346 | 0.2534 | 0.0338 | 0.4863 | 0.7885 | -0.0001 | 0.5403 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0056 | 0.3101 | 0.3593 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`b1`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.664 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.988 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.097 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.099 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5225 | 0.0353 | 0.0348 | 0.0344 | 0.2533 | 0.0340 | 0.4840 | 0.7550 | -0.0001 | 0.5403 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1340 | -0.0011 | 0.4139 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0840 | 0.0191 | 0.4032 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0281 | 0.3996 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0077 | 0.4000 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0009 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`b2`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.909 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.634 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.127 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.098 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0354 | 0.0348 | 0.0344 | 0.2534 | 0.0339 | 0.4847 | 0.7629 | -0.0001 | 0.5403 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0576 | 0.0240 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0335 | 0.3119 | 0.1095 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0108 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0029 | 0.4000 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`b3`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.449 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.004 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.267 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.099 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5225 | 0.0354 | 0.0349 | 0.0345 | 0.2535 | 0.0339 | 0.4863 | 0.7885 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0029 | 0.3364 | 0.2225 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | -0.0000 | 0.4000 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`c1`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.286 µs | 0.3996 V | 0.3996 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.705 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.350 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.110 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0363 | 0.0357 | 0.0353 | 0.2532 | 0.0309 | 0.4855 | 0.8052 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.6329 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4369 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1640 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0485 | 0.1956 | 0.3964 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0058 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`c2`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.287 µs | 0.3996 V | 0.3996 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.705 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.349 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.110 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0363 | 0.0357 | 0.0353 | 0.2531 | 0.0307 | 0.4854 | 0.8052 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.6330 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4370 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1641 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0486 | 0.1949 | 0.3965 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0058 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`c3`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.049 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.287 µs | 0.3996 V | 0.3996 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.706 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.350 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.109 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5227 | 0.0363 | 0.0357 | 0.0353 | 0.2530 | 0.0312 | 0.4856 | 0.8053 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6330 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4370 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1642 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0486 | 0.1947 | 0.3965 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0059 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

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

### res_bcs_125_132 (`a1`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.219 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.708 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.569 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.464 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.385 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0164 | 0.4206 | 0.6643 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0007 | 0.3390 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0004 | 0.2072 | 0.0007 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0623 | 0.3727 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0134 | 0.3954 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0011 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`a2`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.213 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.706 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.561 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.451 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.366 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1673 | 0.1686 | 0.1606 | 0.1771 | 0.0163 | 0.4211 | 0.6718 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1010 | 0.1647 | 0.3973 | 0.0007 | 0.3385 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0004 | 0.2069 | 0.0007 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0621 | 0.3729 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0133 | 0.3954 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0011 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`a3`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.230 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.791 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.642 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.527 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.436 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5384 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0165 | 0.4229 | 0.6966 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0008 | 0.3655 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2261 | 0.0003 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0697 | 0.3616 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0150 | 0.3951 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0012 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`b1`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.193 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.641 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.489 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.372 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.279 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0165 | 0.4206 | 0.6641 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1050 | 0.1638 | 0.1011 | 0.1645 | 0.3973 | 0.0007 | 0.3175 | 0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0004 | 0.1925 | 0.0011 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0570 | 0.3781 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0124 | 0.3955 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0011 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`b2`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.190 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.648 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.493 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.370 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.272 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0165 | 0.4209 | 0.6693 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1050 | 0.1639 | 0.1011 | 0.1645 | 0.3973 | 0.0007 | 0.3197 | 0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0004 | 0.1940 | 0.0010 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0576 | 0.3776 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0125 | 0.3955 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0012 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`b3`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.218 V; pin minimum 0.598 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.761 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.608 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.488 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.392 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5384 | 0.1673 | 0.1685 | 0.1605 | 0.1771 | 0.0165 | 0.4222 | 0.6871 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1638 | 0.1010 | 0.1647 | 0.3973 | 0.0007 | 0.3547 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2186 | 0.0004 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0670 | 0.3663 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0145 | 0.3952 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0013 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`c1`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.006 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.316 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.077 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 0.854 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1666 | 0.1678 | 0.1597 | 0.1773 | 0.0185 | 0.4262 | 0.7457 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2299 | 0.0003 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0003 | 0.1328 | 0.0107 | 0.3957 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0370 | 0.3896 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0083 | 0.3961 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0011 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |

### res_bcs_125_132 (`c2`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.112 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.008 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.398 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.165 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 0.952 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.742 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1666 | 0.1678 | 0.1597 | 0.1773 | 0.0185 | 0.4264 | 0.7488 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2486 | 0.0001 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0003 | 0.1460 | 0.0063 | 0.3961 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0413 | 0.3879 | 0.0003 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0093 | 0.3959 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0012 | 0.3969 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |

### res_bcs_125_132 (`c3`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.286 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.756 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.566 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.409 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.291 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1665 | 0.1677 | 0.1597 | 0.1774 | 0.0184 | 0.4272 | 0.7599 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1050 | 0.1638 | 0.1011 | 0.1645 | 0.3973 | 0.0007 | 0.3502 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2162 | 0.0005 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0668 | 0.3667 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0149 | 0.3951 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0016 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0005 | 0.3969 | 0.0003 |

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

### res_bcs_m40_132 (`a1`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.185 V; pin minimum 0.571 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.012 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.651 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.199 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.881 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.621 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0562 | 0.0556 | 0.0548 | 0.2739 | -0.0218 | 0.4419 | 0.6931 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0277 | 0.0560 | 0.0271 | 0.2649 | 0.4000 | 0.0005 | 0.2392 | -0.0001 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0003 | 0.1283 | 0.0025 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0335 | 0.3999 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0069 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0005 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`a2`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.187 V; pin minimum 0.598 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.012 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.316 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 0.755 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.360 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.241 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0561 | 0.0556 | 0.0548 | 0.2739 | -0.0215 | 0.4427 | 0.7019 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0003 | 0.1523 | -0.0010 | 0.4057 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0823 | 0.0624 | 0.4011 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0209 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0043 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`a3`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.223 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.015 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.400 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 0.279 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.219 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.227 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0559 | 0.0554 | 0.0546 | 0.2740 | -0.0210 | 0.4451 | 0.7335 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0000 | 0.0049 | 0.3980 | 0.0010 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`b1`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.197 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.013 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.160 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.044 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 0.467 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.282 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.218 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5343 | 0.0561 | 0.0556 | 0.0548 | 0.2739 | -0.0209 | 0.4431 | 0.7038 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0002 | 0.1080 | 0.0031 | 0.4056 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0001 | 0.0570 | 0.2641 | 0.3910 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0143 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0030 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`b2`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.204 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.014 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.555 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 0.334 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.247 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.203 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5343 | 0.0560 | 0.0554 | 0.0547 | 0.2739 | -0.0205 | 0.4436 | 0.7097 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0001 | 0.0412 | 0.1353 | 0.4086 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0188 | 0.4000 | 0.0009 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0047 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0010 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`b3`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.247 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.382 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 0.269 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 0.213 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.233 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0558 | 0.0553 | 0.0545 | 0.2740 | -0.0203 | 0.4454 | 0.7327 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0000 | 0.0026 | 0.3999 | 0.0009 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0009 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`c1`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.334 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.578 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.932 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.750 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5340 | 0.0549 | 0.0544 | 0.0535 | 0.2754 | -0.0206 | 0.4532 | 0.8572 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0009 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | -0.0000 | -0.0002 | 0.4000 | 0.0009 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`c2`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.337 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.631 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.933 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.750 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0549 | 0.0544 | 0.0536 | 0.2754 | -0.0206 | 0.4532 | 0.8580 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0009 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | -0.0000 | -0.0002 | 0.4000 | 0.0009 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`c3`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.405 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.890 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.934 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.750 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0550 | 0.0546 | 0.0537 | 0.2754 | -0.0211 | 0.4530 | 0.8587 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | 0.0000 | 0.0026 | 0.3966 | 0.0013 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0009 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2650 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0009 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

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

### res_wcs_125_132 (`a1`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.059 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.439 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.249 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.105 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.999 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1814 | 0.1807 | 0.1751 | 0.1686 | 0.0001 | 0.4206 | 0.6892 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1115 | 0.1700 | 0.1080 | 0.1558 | 0.3966 | 0.0007 | 0.3771 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2749 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1319 | 0.0112 | 0.3956 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0484 | 0.3844 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0082 | 0.3961 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`a2`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.319 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.446 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.248 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.098 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.984 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1815 | 0.1808 | 0.1752 | 0.1686 | -0.0001 | 0.4210 | 0.6962 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1116 | 0.1700 | 0.1081 | 0.1557 | 0.3966 | 0.0007 | 0.3786 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2760 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1326 | 0.0109 | 0.3956 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0486 | 0.3842 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0082 | 0.3961 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`a3`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.345 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.065 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.585 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.383 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.230 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.112 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1812 | 0.1806 | 0.1749 | 0.1686 | 0.0004 | 0.4222 | 0.7183 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1115 | 0.1699 | 0.1080 | 0.1558 | 0.3966 | 0.0007 | 0.4120 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.3022 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1479 | 0.0058 | 0.3961 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0555 | 0.3795 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0094 | 0.3959 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`b1`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.290 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail -0.630 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.347 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.141 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.980 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.856 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5726 | 0.1815 | 0.1808 | 0.1752 | 0.1686 | -0.0001 | 0.4207 | 0.6891 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1080 | 0.1558 | 0.3966 | 0.0006 | 0.3549 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.2577 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1223 | 0.0170 | 0.3948 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0444 | 0.3865 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0076 | 0.3962 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`b2`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.290 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail -0.658 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.367 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.156 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.990 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.860 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1815 | 0.1808 | 0.1752 | 0.1686 | -0.0000 | 0.4209 | 0.6938 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1115 | 0.1699 | 0.1080 | 0.1558 | 0.3966 | 0.0006 | 0.3596 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2613 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1244 | 0.0155 | 0.3950 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0453 | 0.3861 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0078 | 0.3961 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`b3`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.331 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.545 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.339 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.179 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.055 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1813 | 0.1807 | 0.1751 | 0.1686 | 0.0002 | 0.4218 | 0.7095 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1116 | 0.1700 | 0.1080 | 0.1557 | 0.3966 | 0.0007 | 0.4009 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2937 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.1432 | 0.0070 | 0.3960 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0535 | 0.3810 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0092 | 0.3960 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0004 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`c1`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.135 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.965 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.650 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.376 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.111 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5723 | 0.1804 | 0.1798 | 0.1741 | 0.1689 | 0.0014 | 0.4245 | 0.7614 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1115 | 0.1699 | 0.1079 | 0.1558 | 0.3966 | 0.0005 | 0.2877 | 0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1947 | 0.0010 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.0883 | 0.1709 | 0.2866 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0314 | 0.3915 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0058 | 0.3964 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0007 | 0.3969 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0006 | 0.3969 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0006 | 0.3969 | 0.0003 |

### res_wcs_125_132 (`c2`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.168 V; pin minimum 0.482 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.092 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.786 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.519 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.277 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5723 | 0.1804 | 0.1798 | 0.1741 | 0.1689 | 0.0014 | 0.4247 | 0.7640 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1115 | 0.1699 | 0.1079 | 0.1558 | 0.3966 | 0.0005 | 0.3066 | 0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.2143 | 0.0005 | 0.3966 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.0986 | 0.0651 | 0.3842 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0353 | 0.3902 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0065 | 0.3963 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0007 | 0.3969 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0006 | 0.3969 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0006 | 0.3969 | 0.0003 |

### res_wcs_125_132 (`c3`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.367 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.196 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.581 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.331 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.127 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.958 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1804 | 0.1798 | 0.1741 | 0.1689 | 0.0013 | 0.4252 | 0.7733 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1116 | 0.1700 | 0.1080 | 0.1557 | 0.3966 | 0.0007 | 0.4065 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0005 | 0.2985 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1467 | 0.0061 | 0.3961 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0557 | 0.3793 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0099 | 0.3959 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0007 | 0.3969 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0006 | 0.3969 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0006 | 0.3969 | 0.0003 |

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

### sf_125_132 (`a1`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.275 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.033 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.831 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.701 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.600 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.519 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2008 | 0.2020 | 0.1934 | 0.1905 | 0.0021 | 0.4215 | 0.6740 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1038 | 0.1956 | 0.1002 | 0.1767 | 0.3989 | 0.0008 | 0.3554 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2429 | 0.0004 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0956 | 0.3595 | 0.0006 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0272 | 0.3968 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0034 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`a2`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.254 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.809 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.671 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.560 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.470 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2010 | 0.2021 | 0.1935 | 0.1905 | 0.0019 | 0.4219 | 0.6810 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1037 | 0.1955 | 0.1001 | 0.1768 | 0.3989 | 0.0007 | 0.3498 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2387 | 0.0005 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0934 | 0.3637 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0266 | 0.3969 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0033 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`a3`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.235 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.828 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.668 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.535 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.420 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2008 | 0.2019 | 0.1934 | 0.1906 | 0.0022 | 0.4230 | 0.7025 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0008 | 0.3546 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2423 | 0.0005 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0953 | 0.3602 | 0.0006 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0271 | 0.3968 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0034 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`b1`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.238 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.763 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.620 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.503 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.406 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2009 | 0.2020 | 0.1935 | 0.1905 | 0.0020 | 0.4215 | 0.6738 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0007 | 0.3371 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2294 | 0.0007 | 0.3988 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0887 | 0.3708 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0254 | 0.3970 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0033 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |

### sf_125_132 (`b2`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.226 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.746 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.594 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.469 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.362 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5600 | 0.2010 | 0.2021 | 0.1935 | 0.1905 | 0.0019 | 0.4218 | 0.6787 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0007 | 0.3333 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2263 | 0.0008 | 0.3988 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0871 | 0.3728 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0249 | 0.3970 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0033 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |

### sf_125_132 (`b3`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.220 V; pin minimum 0.599 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.788 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.623 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.478 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.353 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5601 | 0.2008 | 0.2019 | 0.1934 | 0.1905 | 0.0022 | 0.4226 | 0.6944 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0007 | 0.3440 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0005 | 0.2343 | 0.0006 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0913 | 0.3672 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0262 | 0.3969 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0034 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |

### sf_125_132 (`c1`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.104 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.012 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.457 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.212 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.994 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.752 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2001 | 0.2013 | 0.1927 | 0.1907 | 0.0033 | 0.4252 | 0.7450 | -0.0003 | 0.5141 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0006 | 0.2830 | 0.0001 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0004 | 0.1758 | 0.0051 | 0.3987 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0636 | 0.3891 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0186 | 0.3976 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0028 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |

### sf_125_132 (`c2`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.011 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.443 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.194 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.940 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.675 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2002 | 0.2014 | 0.1927 | 0.1907 | 0.0032 | 0.4254 | 0.7478 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0006 | 0.2822 | 0.0001 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0004 | 0.1736 | 0.0056 | 0.3987 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0626 | 0.3894 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0183 | 0.3976 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0028 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |

### sf_125_132 (`c3`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.140 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.016 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.672 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.432 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.207 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.989 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2001 | 0.2013 | 0.1927 | 0.1907 | 0.0032 | 0.4259 | 0.7574 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0007 | 0.3183 | 0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1769 | 0.3989 | 0.0005 | 0.2119 | 0.0013 | 0.3988 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0002 | 0.0805 | 0.3793 | 0.0004 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0235 | 0.3972 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0034 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0006 | 0.3986 | 0.0004 |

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

### ss_m40_120 (`a1`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.714 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.721 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.198 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0231 | 0.0221 | 0.0223 | 0.3064 | -0.0440 | 0.4550 | 0.7763 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3235 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3801 | 0.0005 | 0.1068 | -0.0141 | 0.4242 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0114 | 0.2961 | 0.4000 | 0.0001 | 0.0478 | 0.0536 | 0.4086 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0161 | 0.3985 | 0.0035 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0044 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0005 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`a2`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.934 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.551 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.251 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0231 | 0.0221 | 0.0224 | 0.3066 | -0.0442 | 0.4556 | 0.7872 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3800 | 0.0002 | 0.0499 | -0.0142 | 0.4227 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0068 | 0.3822 | 0.1766 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0022 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`a3`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.734 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.878 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.461 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0232 | 0.0222 | 0.0225 | 0.3064 | -0.0439 | 0.4564 | 0.8030 | -0.0001 | 0.5537 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3801 | 0.0001 | 0.0097 | 0.0442 | 0.4239 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`b1`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.849 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.596 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.338 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0229 | 0.0219 | 0.0221 | 0.3068 | -0.0437 | 0.4560 | 0.7900 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3235 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3802 | 0.0002 | 0.0346 | -0.0067 | 0.4225 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0024 | 0.3908 | 0.0244 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`b2`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.790 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.665 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.402 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0229 | 0.0220 | 0.0222 | 0.3068 | -0.0439 | 0.4562 | 0.7960 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3235 | 0.0152 | 0.0286 | 0.0148 | 0.2961 | 0.3802 | 0.0001 | 0.0219 | 0.0087 | 0.4228 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0004 | 0.3993 | 0.0035 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`b3`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.722 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.364 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.469 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.154 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5238 | 0.0231 | 0.0221 | 0.0223 | 0.3066 | -0.0443 | 0.4562 | 0.8017 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3236 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3801 | 0.0001 | 0.0075 | 0.0567 | 0.4243 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`c1`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.893 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.973 µs | 0.1101 V | 0.1101 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.485 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.163 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0239 | 0.0229 | 0.0232 | 0.3060 | -0.0456 | 0.4559 | 0.8058 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3233 | 0.0152 | 0.0287 | 0.0148 | 0.2961 | 0.3797 | 0.0030 | 0.6802 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4704 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1774 | -0.0018 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0532 | 0.0591 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0066 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`c2`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.420 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.170 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.893 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.973 µs | 0.1091 V | 0.1091 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.484 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.163 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0239 | 0.0230 | 0.0232 | 0.3060 | -0.0460 | 0.4556 | 0.8058 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3234 | 0.0152 | 0.0287 | 0.0148 | 0.2961 | 0.3796 | 0.0030 | 0.6805 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4706 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1775 | -0.0018 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0532 | 0.0590 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0066 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`c3`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.892 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.973 µs | 0.1113 V | 0.1113 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.485 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.162 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0232 | 0.3060 | -0.0459 | 0.4557 | 0.8058 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3233 | 0.0152 | 0.0287 | 0.0148 | 0.2961 | 0.3796 | 0.0030 | 0.6802 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4703 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1774 | -0.0018 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0532 | 0.0592 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0066 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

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

### ss_m40_132 (`a1`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.385 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.042 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.746 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.679 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.389 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.648 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0266 | 0.0255 | 0.0258 | 0.3070 | -0.0819 | 0.4402 | 0.7659 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3665 | 0.0006 | 0.1101 | -0.0137 | 0.4245 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0114 | 0.2961 | 0.4000 | 0.0002 | 0.0503 | 0.0451 | 0.4083 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0169 | 0.3944 | 0.0048 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0046 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0005 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`a2`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.044 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.931 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.475 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.327 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.742 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0265 | 0.0254 | 0.0257 | 0.3070 | -0.0816 | 0.4408 | 0.7748 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3666 | 0.0003 | 0.0509 | -0.0147 | 0.4228 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0071 | 0.3815 | 0.1890 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`a3`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.454 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.722 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.387 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.296 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.246 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0263 | 0.0251 | 0.0254 | 0.3072 | -0.0815 | 0.4425 | 0.8032 | -0.0001 | 0.5622 |
| 0.5 µs | 0.4000 | 0.3296 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3667 | 0.0001 | 0.0092 | 0.0481 | 0.4241 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`b1`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.424 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.047 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.842 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.444 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.311 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.975 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0261 | 0.0250 | 0.0253 | 0.3071 | -0.0810 | 0.4411 | 0.7763 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3671 | 0.0002 | 0.0349 | -0.0073 | 0.4225 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0024 | 0.3905 | 0.0267 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0007 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`b2`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.441 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.050 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.781 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.418 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.298 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.091 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0261 | 0.0250 | 0.0253 | 0.3071 | -0.0810 | 0.4414 | 0.7821 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3670 | 0.0002 | 0.0220 | 0.0083 | 0.4228 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0004 | 0.3993 | 0.0035 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`b3`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.456 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.706 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.377 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.306 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.523 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0262 | 0.0251 | 0.0254 | 0.3073 | -0.0812 | 0.4426 | 0.8023 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3296 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3669 | 0.0001 | 0.0065 | 0.0664 | 0.4246 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`c1`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.458 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.493 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.065 µs | 0.3809 V | 0.3809 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.580 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.257 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5518 | 0.0266 | 0.0255 | 0.0257 | 0.3092 | -0.0826 | 0.4454 | 0.8682 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3293 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3661 | 0.0019 | 0.3422 | -0.0001 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0383 | 0.0235 | 0.4081 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0084 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0023 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0003 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`c2`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.459 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.905 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.067 µs | 0.3851 V | 0.3851 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.580 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.256 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0266 | 0.0255 | 0.0258 | 0.3091 | -0.0827 | 0.4454 | 0.8683 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3293 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3661 | 0.0023 | 0.4087 | -0.0001 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0793 | -0.0080 | 0.4078 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0186 | 0.3762 | 0.1553 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0052 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0006 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`c3`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.459 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.290 µs | 0.3997 V | 0.3997 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.067 µs | 0.3844 V | 0.3844 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.580 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.257 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0268 | 0.0257 | 0.0260 | 0.3086 | -0.0829 | 0.4453 | 0.8683 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3291 | 0.0159 | 0.0280 | 0.0155 | 0.2961 | 0.3661 | 0.0033 | 0.5997 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0010 | 0.3043 | -0.0001 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0003 | 0.0945 | -0.0002 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0279 | 0.3003 | 0.3946 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0033 | 0.4000 | 0.0033 |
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

### tt_27_120 (`a1`)

typical point.

- **dip**: `flt` minimum 0.327 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.899 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.648 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.460 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.314 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0959 | 0.0962 | 0.0935 | 0.2325 | 0.0288 | 0.4480 | 0.6951 | -0.0002 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0554 | 0.2230 | 0.3999 | 0.0006 | 0.3493 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2215 | 0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0779 | 0.3283 | 0.0090 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0217 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0026 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`a2`)

typical point.

- **dip**: `flt` minimum 0.334 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.038 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.768 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.493 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.280 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.124 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0959 | 0.0962 | 0.0935 | 0.2325 | 0.0290 | 0.4488 | 0.7032 | -0.0002 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.3999 | 0.0005 | 0.3106 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1943 | 0.0001 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0674 | 0.3958 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0187 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0022 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`a3`)

typical point.

- **dip**: `flt` minimum 0.381 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.045 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.684 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.447 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.344 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.017 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0957 | 0.0959 | 0.0932 | 0.2327 | 0.0294 | 0.4509 | 0.7288 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1305 | 0.0060 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0540 | 0.3981 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0173 | 0.3997 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0048 | 0.3998 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0006 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`b1`)

typical point.

- **dip**: `flt` minimum 0.324 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.037 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.158 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.708 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.420 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.189 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.007 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0958 | 0.0961 | 0.0934 | 0.2325 | 0.0297 | 0.4488 | 0.7007 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.3999 | 0.0005 | 0.2917 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1823 | 0.0003 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0630 | 0.3968 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0175 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0021 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`b2`)

typical point.

- **dip**: `flt` minimum 0.333 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.038 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.552 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.226 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.939 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.767 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0958 | 0.0960 | 0.0933 | 0.2326 | 0.0297 | 0.4492 | 0.7062 | -0.0002 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2479 | -0.0000 | 0.4008 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1550 | 0.0019 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0528 | 0.3982 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0147 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0018 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`b3`)

typical point.

- **dip**: `flt` minimum 0.382 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.562 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.407 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.323 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.792 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0956 | 0.0959 | 0.0931 | 0.2327 | 0.0300 | 0.4509 | 0.7251 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.0997 | 0.0305 | 0.4011 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0262 | 0.3995 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0084 | 0.3998 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0023 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0003 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`c1`)

typical point.

- **dip**: `flt` minimum 0.429 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.443 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.012 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.209 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.067 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5254 | 0.0947 | 0.0951 | 0.0922 | 0.2340 | 0.0296 | 0.4561 | 0.8008 | -0.0001 | 0.5239 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0001 | 0.0401 | 0.3458 | 0.1633 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0064 | 0.3998 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0021 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0006 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`c2`)

typical point.

- **dip**: `flt` minimum 0.429 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.445 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.075 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.210 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.067 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5254 | 0.0947 | 0.0951 | 0.0923 | 0.2341 | 0.0295 | 0.4561 | 0.8008 | -0.0001 | 0.5239 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0001 | 0.0392 | 0.3435 | 0.1936 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0039 | 0.3998 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0013 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0004 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`c3`)

typical point.

- **dip**: `flt` minimum 0.429 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.583 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.291 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.211 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.067 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5254 | 0.0950 | 0.0954 | 0.0925 | 0.2342 | 0.0288 | 0.4558 | 0.8008 | -0.0001 | 0.5239 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1315 | 0.0040 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0087 | 0.3998 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0025 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0007 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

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

### tt_27_132 (`a1`)

typical at the highest supply.

- **dip**: `flt` minimum 0.207 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.023 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.896 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.643 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.455 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.306 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1001 | 0.0997 | 0.0976 | 0.2334 | -0.0091 | 0.4376 | 0.6951 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0554 | 0.2230 | 0.3999 | 0.0006 | 0.3512 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2229 | 0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0784 | 0.3200 | 0.0236 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0219 | 0.3996 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0026 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`a2`)

typical at the highest supply.

- **dip**: `flt` minimum 0.162 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.017 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.766 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.490 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.276 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.096 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1000 | 0.0997 | 0.0975 | 0.2335 | -0.0087 | 0.4382 | 0.7029 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0554 | 0.2230 | 0.3999 | 0.0005 | 0.3126 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1956 | 0.0001 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0680 | 0.3957 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0189 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0022 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`a3`)

typical at the highest supply.

- **dip**: `flt` minimum 0.007 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.001 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.683 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.439 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.332 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.269 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.0999 | 0.0995 | 0.0974 | 0.2335 | -0.0083 | 0.4401 | 0.7287 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1324 | 0.0054 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0551 | 0.3979 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0176 | 0.3997 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0049 | 0.3998 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0006 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`b1`)

typical at the highest supply.

- **dip**: `flt` minimum 0.143 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.015 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.706 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.417 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.187 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.986 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1000 | 0.0997 | 0.0975 | 0.2335 | -0.0086 | 0.4381 | 0.7002 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.3999 | 0.0005 | 0.2938 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1837 | 0.0003 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0636 | 0.3967 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0177 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0021 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`b2`)

typical at the highest supply.

- **dip**: `flt` minimum 0.084 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.009 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.552 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 1.222 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.938 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.660 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1000 | 0.0996 | 0.0975 | 0.2335 | -0.0085 | 0.4385 | 0.7054 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.3999 | 0.0004 | 0.2504 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1566 | 0.0017 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0533 | 0.3981 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0149 | 0.3997 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0018 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`b3`)

typical at the highest supply.

- **dip**: `flt` minimum 0.002 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and 1.255 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.000 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.164 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.556 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.398 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.311 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 0.256 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.0998 | 0.0994 | 0.0973 | 0.2335 | -0.0078 | 0.4399 | 0.7241 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1014 | 0.0279 | 0.4011 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0268 | 0.3995 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0086 | 0.3998 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0024 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0003 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`c1`)

typical at the highest supply.

- **dip**: `flt` minimum 0.460 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.411 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.324 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.372 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.878 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5540 | 0.0984 | 0.0981 | 0.0959 | 0.2343 | -0.0050 | 0.4463 | 0.8093 | -0.0002 | 0.5332 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0001 | 0.0307 | 0.3948 | 0.0005 |
| 1 µs | 0.4000 | 0.3032 | 0.0568 | 0.0942 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0046 | 0.3998 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0015 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0004 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0001 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`c2`)

typical at the highest supply.

- **dip**: `flt` minimum 0.461 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.396 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.315 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.407 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.920 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5540 | 0.0984 | 0.0981 | 0.0959 | 0.2344 | -0.0053 | 0.4464 | 0.8131 | -0.0002 | 0.5332 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0229 | 0.3994 | 0.0005 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0018 | 0.3999 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0006 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0002 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`c3`)

typical at the highest supply.

- **dip**: `flt` minimum 0.461 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.364 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 0.301 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 0.812 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.071 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5540 | 0.0985 | 0.0981 | 0.0959 | 0.2347 | -0.0056 | 0.4472 | 0.8280 | -0.0002 | 0.5332 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0000 | 0.0098 | 0.3997 | 0.0005 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | -0.0000 | -0.0001 | 0.3999 | 0.0005 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | -0.0000 | -0.0001 | 0.3999 | 0.0005 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | -0.0000 | -0.0000 | 0.3999 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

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

### wcs_m40_108 (`a1`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.624 µs | 0.4009 V | 0.4011 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.318 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.410 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0240 | 0.0232 | 0.0233 | 0.3035 | -0.0106 | 0.4658 | 0.7455 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3210 | 0.0156 | 0.0297 | 0.0152 | 0.2939 | 0.3834 | 0.0015 | 0.4159 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0343 | 0.0119 | 0.2939 | 0.4000 | 0.0008 | 0.2719 | -0.0001 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.1121 | -0.0023 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0398 | 0.1656 | 0.4010 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0068 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`a2`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.710 µs | 0.4008 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.410 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0240 | 0.0232 | 0.0233 | 0.3035 | -0.0100 | 0.4662 | 0.7455 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0017 | 0.4550 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0008 | 0.2932 | -0.0001 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.1210 | -0.0029 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0431 | 0.1345 | 0.4009 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0073 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`a3`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.075 µs | 0.4004 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.410 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0241 | 0.0234 | 0.0234 | 0.3034 | -0.0101 | 0.4661 | 0.7455 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0022 | 0.5886 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0011 | 0.3977 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1678 | -0.0020 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0607 | 0.0446 | 0.4004 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0104 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`b1`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.863 µs | 0.4006 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.326 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.777 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.413 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0240 | 0.0233 | 0.0233 | 0.3039 | -0.0104 | 0.4659 | 0.7448 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0018 | 0.4996 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0010 | 0.3337 | -0.0000 | 0.4085 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1386 | -0.0029 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0497 | 0.0891 | 0.4007 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0085 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`b2`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.936 µs | 0.4005 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.325 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.777 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.413 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0241 | 0.0233 | 0.0234 | 0.3038 | -0.0103 | 0.4660 | 0.7448 | -0.0001 | 0.5445 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0020 | 0.5299 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0010 | 0.3543 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0004 | 0.1479 | -0.0027 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0533 | 0.0715 | 0.4006 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0092 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`b3`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.285 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.326 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.777 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.413 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0242 | 0.0234 | 0.0234 | 0.3034 | -0.0104 | 0.4659 | 0.7448 | -0.0001 | 0.5445 |
| 0.5 µs | 0.4000 | 0.3208 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3835 | 0.0023 | 0.6307 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4572 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2018 | -0.0009 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0738 | 0.0186 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0128 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`c1`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.441 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.351 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.338 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.787 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.421 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0244 | 0.0237 | 0.0237 | 0.3028 | -0.0111 | 0.4654 | 0.7435 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3209 | 0.0156 | 0.0297 | 0.0152 | 0.2939 | 0.3833 | 0.0024 | 0.6430 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4724 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2123 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0782 | 0.0135 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0138 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`c2`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.351 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.339 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.787 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.421 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0244 | 0.0237 | 0.0237 | 0.3028 | -0.0111 | 0.4654 | 0.7435 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3209 | 0.0156 | 0.0298 | 0.0152 | 0.2939 | 0.3834 | 0.0024 | 0.6430 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4724 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2123 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0782 | 0.0135 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0138 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`c3`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.352 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.339 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.787 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.421 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0244 | 0.0236 | 0.0237 | 0.3029 | -0.0110 | 0.4655 | 0.7435 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3209 | 0.0156 | 0.0297 | 0.0152 | 0.2939 | 0.3834 | 0.0024 | 0.6432 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4726 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2124 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0782 | 0.0134 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0138 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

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

### wcs_m40_120 (`a1`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.001 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.794 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.500 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.530 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0264 | 0.0254 | 0.0256 | 0.3046 | -0.0648 | 0.4441 | 0.7781 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3658 | 0.0007 | 0.1337 | -0.0106 | 0.4251 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0343 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0619 | 0.0198 | 0.4075 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0250 | 0.3631 | 0.2700 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0085 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`a2`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.004 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.554 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.556 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0264 | 0.0255 | 0.0257 | 0.3047 | -0.0649 | 0.4446 | 0.7881 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3300 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3657 | 0.0004 | 0.0709 | -0.0165 | 0.4235 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0090 | 0.3720 | 0.3158 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0034 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`a3`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.766 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.774 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.861 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0266 | 0.0256 | 0.0258 | 0.3046 | -0.0648 | 0.4453 | 0.8047 | -0.0001 | 0.5537 |
| 0.5 µs | 0.4000 | 0.3301 | 0.0168 | 0.0285 | 0.0165 | 0.2940 | 0.3658 | 0.0001 | 0.0174 | 0.0143 | 0.4231 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.3998 | 0.0033 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`b1`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.082 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.900 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.561 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.658 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.534 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0262 | 0.0252 | 0.0254 | 0.3050 | -0.0645 | 0.4448 | 0.7907 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3660 | 0.0003 | 0.0514 | -0.0150 | 0.4230 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0032 | 0.3863 | 0.1081 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0011 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`b2`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.082 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.831 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.601 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.735 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.534 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0262 | 0.0253 | 0.0255 | 0.3050 | -0.0646 | 0.4451 | 0.7967 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3300 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3659 | 0.0002 | 0.0350 | -0.0082 | 0.4227 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0007 | 0.3947 | 0.0088 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0343 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`b3`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.082 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.750 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 1.015 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.895 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.534 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0264 | 0.0254 | 0.0256 | 0.3048 | -0.0650 | 0.4451 | 0.8035 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3301 | 0.0168 | 0.0285 | 0.0165 | 0.2940 | 0.3658 | 0.0001 | 0.0134 | 0.0259 | 0.4234 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0033 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`c1`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.083 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.488 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.470 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.913 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.545 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0274 | 0.0264 | 0.0266 | 0.3042 | -0.0663 | 0.4449 | 0.8077 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3296 | 0.0167 | 0.0286 | 0.0164 | 0.2940 | 0.3653 | 0.0036 | 0.7040 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5189 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2422 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0894 | 0.0048 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0159 | 0.3999 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`c2`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.083 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.488 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.469 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.913 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.544 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0274 | 0.0264 | 0.0266 | 0.3042 | -0.0662 | 0.4449 | 0.8077 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0167 | 0.0286 | 0.0164 | 0.2940 | 0.3654 | 0.0036 | 0.7040 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5188 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2421 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0894 | 0.0048 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0159 | 0.3999 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`c3`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.083 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.488 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.470 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.914 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.545 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5380 | 0.0274 | 0.0264 | 0.0266 | 0.3041 | -0.0662 | 0.4449 | 0.8077 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0167 | 0.0286 | 0.0164 | 0.2940 | 0.3654 | 0.0036 | 0.7040 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5187 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2421 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0003 | 0.0894 | 0.0048 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0159 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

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

### wcs_m40_132 (`a1`)

the export's slowest step.

- **dip**: `flt` minimum 0.430 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.070 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.029 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.782 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.428 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.412 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0315 | 0.0304 | 0.0306 | 0.3052 | -0.0948 | 0.4348 | 0.7726 | -0.0001 | 0.5625 |
| 0.5 µs | 0.4000 | 0.3330 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3492 | 0.0010 | 0.1367 | -0.0102 | 0.4253 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0343 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0641 | 0.0162 | 0.4074 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0259 | 0.3567 | 0.3117 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0088 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`a2`)

the export's slowest step.

- **dip**: `flt` minimum 0.446 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.073 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.000 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.513 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.352 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.466 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0314 | 0.0303 | 0.0306 | 0.3052 | -0.0947 | 0.4353 | 0.7808 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3330 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3492 | 0.0006 | 0.0721 | -0.0166 | 0.4237 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0093 | 0.3703 | 0.3262 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0035 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`a3`)

the export's slowest step.

- **dip**: `flt` minimum 0.515 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.089 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.755 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.412 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.307 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.018 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0311 | 0.0300 | 0.0302 | 0.3055 | -0.0945 | 0.4367 | 0.8073 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3332 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3494 | 0.0002 | 0.0169 | 0.0156 | 0.4232 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0033 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`b1`)

the export's slowest step.

- **dip**: `flt` minimum 0.469 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.078 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.894 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.477 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.334 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.601 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5682 | 0.0309 | 0.0298 | 0.0300 | 0.3053 | -0.0940 | 0.4355 | 0.7821 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3330 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3499 | 0.0004 | 0.0522 | -0.0153 | 0.4231 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0033 | 0.3861 | 0.1138 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0004 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`b2`)

the export's slowest step.

- **dip**: `flt` minimum 0.487 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.083 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.184 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.823 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.447 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.318 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 0.758 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5682 | 0.0310 | 0.0299 | 0.0301 | 0.3054 | -0.0941 | 0.4358 | 0.7877 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3331 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3498 | 0.0003 | 0.0353 | -0.0087 | 0.4228 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0007 | 0.3945 | 0.0092 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0343 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`b3`)

the export's slowest step.

- **dip**: `flt` minimum 0.520 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 0.738 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 0.401 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 0.309 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 1.418 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5682 | 0.0308 | 0.0297 | 0.0300 | 0.3055 | -0.0942 | 0.4367 | 0.8061 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3331 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3498 | 0.0001 | 0.0126 | 0.0294 | 0.4236 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0033 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0001 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | -0.0000 | -0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`c1`)

the export's slowest step.

- **dip**: `flt` minimum 0.522 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.093 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.133 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.557 µs | 0.4503 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.028 µs | 0.3296 V | 0.3296 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.657 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5682 | 0.0314 | 0.0304 | 0.0306 | 0.3075 | -0.0953 | 0.4392 | 0.8704 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3328 | 0.0172 | 0.0283 | 0.0168 | 0.2940 | 0.3490 | 0.0020 | 0.2767 | -0.0007 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0076 | 0.2169 | 0.4107 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0008 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0002 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`c2`)

the export's slowest step.

- **dip**: `flt` minimum 0.522 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.093 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.267 µs | 0.0033 V | 0.0033 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.575 µs | 0.4503 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.028 µs | 0.3291 V | 0.3291 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.658 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5682 | 0.0315 | 0.0305 | 0.0306 | 0.3075 | -0.0953 | 0.4392 | 0.8704 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3491 | 0.0025 | 0.3495 | -0.0001 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0187 | 0.0807 | 0.4090 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0016 | 0.4000 | 0.0033 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0005 | 0.4000 | 0.0033 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`c3`)

the export's slowest step.

- **dip**: `flt` minimum 0.522 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.093 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.902 µs | 0.0782 V | 0.0782 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.580 µs | 0.4503 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 3.028 µs | 0.3295 V | 0.3295 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.658 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0317 | 0.0307 | 0.0309 | 0.3070 | -0.0954 | 0.4392 | 0.8704 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3492 | 0.0041 | 0.5685 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2350 | -0.0008 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0586 | 0.0379 | 0.4015 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0001 | 0.0206 | 0.3850 | 0.0179 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0034 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
