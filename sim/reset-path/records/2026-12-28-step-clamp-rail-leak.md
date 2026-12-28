# Record 2026-12-28-step-clamp-rail-leak: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 8 candidate(s) on the batch fleet: job `klt-sim-1b7642b28e65`, c6i.4xlarge, pool of 8, 144 of 144 decks passed in 289 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

The same clamp with kx leaking only through an NMOS gated by vdd (XNKV), on csn_oa_w1_ianb20. W/L in um of XPK and XNKV: va 4, 0.3/4; vb 4, 1/2; vc 4, 4/1; vd 16, 0.3/4; ve 16, 1/2; vf 16, 4/1; vg 8, 0.5/3; vh 8, 2/1.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `va`: SHA-256 `54fc89cb1e3a48748677e6dfae13dfd1c2d64001a2f858f040e560b1e27c57e2` (`va.spice`)
- `vb`: SHA-256 `44f72e1cad1b7e0756d998af4bf2ea8200ca0b66a4cafd456ff5338c8dceaad0` (`vb.spice`)
- `vc`: SHA-256 `e2a065fe4376adefaeaf2857cbb821c2733d3b3d85b6cbf24f5ff8d7cd1c6c1a` (`vc.spice`)
- `vd`: SHA-256 `a3cf552e5b4e8a504b77a5f7df75b01e4479fe99d0049030d3c7d953ccb164a9` (`vd.spice`)
- `ve`: SHA-256 `084639c2372518ca0d87a29f5621ec6c9fd3f73c84619c4e814166a3e6fac805` (`ve.spice`)
- `vf`: SHA-256 `89c7106fdb026def62a72c7f59350e686f7fbdf11d3b91b1f343ba35412f87e8` (`vf.spice`)
- `vg`: SHA-256 `ba751c4808a85c31c16e924b2693e6fb53f1fba8830c0dec4811a0e2bbf4caa5` (`vg.spice`)
- `vh`: SHA-256 `300236df6e1af289297a632a0c538bc8da67dc65689116e0e0ce8dfbd4adeeae` (`vh.spice`)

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

### bcs_125_132 (`va`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.338 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.986 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.897 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.835 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.788 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2088 | 0.2110 | 0.2011 | 0.1432 | 0.0121 | 0.4001 | 0.6833 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.4207 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2677 | 0.0002 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0900 | 0.0986 | 0.3269 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0189 | 0.3897 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0013 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`vb`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.356 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.088 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.994 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.925 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.864 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2087 | 0.2109 | 0.2010 | 0.1432 | 0.0124 | 0.4032 | 0.7393 | -0.0003 | 0.5020 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.4608 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2945 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.1026 | 0.0435 | 0.3768 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0219 | 0.3887 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0015 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`vc`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.357 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.123 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.016 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.933 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.866 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0122 | 0.4052 | 0.7746 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.4752 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.3040 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.1070 | 0.0350 | 0.3812 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0230 | 0.3883 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0016 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`vd`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.314 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.024 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.889 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.803 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.746 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.703 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5296 | 0.2088 | 0.2110 | 0.2011 | 0.1432 | 0.0120 | 0.3973 | 0.6354 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.3849 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0004 | 0.2435 | 0.0004 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0001 | 0.0796 | 0.2613 | 0.0008 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0166 | 0.3904 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0013 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |

### bcs_125_132 (`ve`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.333 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.975 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.888 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.823 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.774 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2088 | 0.2110 | 0.2011 | 0.1432 | 0.0121 | 0.3993 | 0.6689 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.4159 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2644 | 0.0002 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0888 | 0.1093 | 0.3108 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0188 | 0.3897 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0015 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |

### bcs_125_132 (`vf`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.333 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.005 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.909 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.838 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.782 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2089 | 0.2111 | 0.2012 | 0.1432 | 0.0119 | 0.4012 | 0.7002 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.4267 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2717 | 0.0002 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0922 | 0.0823 | 0.3464 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0196 | 0.3894 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0015 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |

### bcs_125_132 (`vg`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.336 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.027 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.177 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.980 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.892 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.829 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.781 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2088 | 0.2110 | 0.2011 | 0.1432 | 0.0120 | 0.3996 | 0.6742 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0007 | 0.4182 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2660 | 0.0002 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0893 | 0.1044 | 0.3184 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0188 | 0.3897 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0014 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### bcs_125_132 (`vh`)

fast, hot, highest supply.

- **dip**: `flt` minimum 0.344 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.286 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.057 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 1.958 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.882 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 1.822 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5295 | 0.2087 | 0.2109 | 0.2010 | 0.1432 | 0.0124 | 0.4030 | 0.7361 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0008 | 0.4477 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0005 | 0.2857 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0002 | 0.0985 | 0.0540 | 0.3706 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0210 | 0.3890 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0015 | 0.3939 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1354 | 0.2035 | 0.1308 | 0.1328 | 0.3915 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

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

### bcs_m40_108 (`va`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.984 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.827 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.669 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1121 | 0.4817 | 0.7323 | -0.0001 | 0.4954 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.4888 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3015 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0846 | 0.2795 | 0.3133 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0177 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`vb`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.049 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.827 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.668 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2377 | 0.1116 | 0.4817 | 0.7357 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5183 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3235 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0921 | 0.1867 | 0.3975 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0194 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`vc`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.049 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.827 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.669 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2377 | 0.1116 | 0.4818 | 0.7357 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5182 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3236 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0921 | 0.1864 | 0.3976 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0194 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`vd`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.920 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.777 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.663 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0923 | 0.0934 | 0.0908 | 0.2378 | 0.1114 | 0.4780 | 0.6916 | -0.0001 | 0.4953 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0006 | 0.4600 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.2797 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0776 | 0.3266 | 0.0105 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0163 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`ve`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.009 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.809 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.663 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1114 | 0.4805 | 0.7251 | -0.0001 | 0.4954 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.4985 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3091 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0874 | 0.2501 | 0.3723 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0184 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`vf`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.016 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.809 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.663 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.553 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2377 | 0.1110 | 0.4804 | 0.7251 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5013 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3114 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0882 | 0.2393 | 0.3811 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0186 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`vg`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.990 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.818 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.666 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0908 | 0.2378 | 0.1119 | 0.4812 | 0.7261 | -0.0001 | 0.4954 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.4908 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3031 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0853 | 0.2736 | 0.3316 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0179 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0004 |
| 10 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 30 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |
| 80 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0004 |

### bcs_m40_108 (`vh`)

fastest filter and comparator at the lowest supply: the 1 µs dip's limiting point.

- **dip**: `flt` minimum 0.321 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and 1.292 µs from the fall; smallest pin margin above half-rail 0.294 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.022 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.146 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.032 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.818 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.666 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.552 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.4825 | 0.0924 | 0.0934 | 0.0909 | 0.2377 | 0.1110 | 0.4811 | 0.7312 | -0.0001 | 0.4955 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0007 | 0.5098 | -0.0000 | 0.4002 |
| 1 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0004 | 0.3175 | -0.0000 | 0.4000 |
| 2 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0001 | 0.0901 | 0.2135 | 0.3928 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0190 | 0.4000 | 0.0004 |
| 5 µs | 0.4000 | 0.3032 | 0.0534 | 0.0902 | 0.0524 | 0.2320 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0004 |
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

### ff_125_132 (`va`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.398 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.397 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.293 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.218 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.164 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2161 | 0.2170 | 0.2087 | 0.1385 | 0.0062 | 0.4021 | 0.6938 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4465 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3096 | 0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1354 | 0.0117 | 0.3895 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0402 | 0.3797 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0044 | 0.3934 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`vb`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.515 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.403 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.320 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.250 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2161 | 0.2170 | 0.2087 | 0.1385 | 0.0063 | 0.4047 | 0.7459 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.4870 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3381 | 0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1509 | 0.0069 | 0.3907 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0461 | 0.3752 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0050 | 0.3932 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`vc`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.554 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.427 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.330 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.252 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2162 | 0.2171 | 0.2088 | 0.1385 | 0.0063 | 0.4063 | 0.7800 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0008 | 0.5012 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3479 | 0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1563 | 0.0058 | 0.3910 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0483 | 0.3733 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0053 | 0.3932 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0001 | 0.3942 | 0.0002 |

### ff_125_132 (`vd`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.370 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and 1.259 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.189 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.279 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.179 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.112 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.061 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2162 | 0.2171 | 0.2088 | 0.1385 | 0.0061 | 0.3998 | 0.6476 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0006 | 0.4090 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0004 | 0.2826 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1210 | 0.0196 | 0.3870 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0352 | 0.3827 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0040 | 0.3934 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |

### ff_125_132 (`ve`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.389 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.380 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.273 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.197 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.139 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2162 | 0.2170 | 0.2088 | 0.1385 | 0.0061 | 0.4014 | 0.6776 | -0.0003 | 0.5022 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4403 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3049 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1331 | 0.0126 | 0.3892 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0396 | 0.3801 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0045 | 0.3933 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |

### ff_125_132 (`vf`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.390 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.410 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.298 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.214 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.149 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2163 | 0.2171 | 0.2089 | 0.1385 | 0.0061 | 0.4029 | 0.7060 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4503 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3119 | 0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1369 | 0.0111 | 0.3896 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0410 | 0.3791 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0046 | 0.3933 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0003 | 0.3941 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3941 | 0.0002 |

### ff_125_132 (`vg`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.394 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.387 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.283 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.209 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.152 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2163 | 0.2172 | 0.2089 | 0.1385 | 0.0060 | 0.4018 | 0.6847 | -0.0003 | 0.5023 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4434 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3072 | 0.0001 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1342 | 0.0121 | 0.3893 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0398 | 0.3799 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0044 | 0.3934 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |

### ff_125_132 (`vh`)

fast MOS, hot, highest supply.

- **dip**: `flt` minimum 0.403 V; pin minimum 0.596 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.058 V; pin minimum 0.000 V, maximum 1.318 V; `cmp` crosses half-rail at 0.190 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.474 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.357 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.268 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |
| 0.55 V | 2.197 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5463 | 0.2161 | 0.2170 | 0.2087 | 0.1385 | 0.0063 | 0.4045 | 0.7409 | -0.0003 | 0.5021 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1392 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0007 | 0.4726 | -0.0000 | 0.3922 |
| 1 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0005 | 0.3277 | 0.0000 | 0.3922 |
| 2 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0002 | 0.1453 | 0.0083 | 0.3903 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0001 | 0.0441 | 0.3769 | 0.0002 |
| 5 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0049 | 0.3933 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1391 | 0.2070 | 0.1348 | 0.1280 | 0.3904 | 0.0000 | 0.0002 | 0.3942 | 0.0002 |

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

### fs_125_132 (`va`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.428 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.698 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.520 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.401 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.318 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0101 | 0.4197 | 0.7404 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0008 | 0.4852 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3355 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1403 | 0.0032 | 0.3911 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0437 | 0.3668 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0050 | 0.3924 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`vb`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.441 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.823 µs | 0.0004 V | 0.0004 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.638 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.509 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.398 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1499 | 0.1496 | 0.1442 | 0.1552 | 0.0104 | 0.4233 | 0.7889 | -0.0003 | 0.5319 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.5313 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3688 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1580 | 0.0016 | 0.3914 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0504 | 0.3538 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0058 | 0.3922 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`vc`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.441 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.064 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.863 µs | 0.0004 V | 0.0004 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.660 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.511 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.398 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0106 | 0.4250 | 0.8170 | -0.0002 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.5472 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0007 | 0.3801 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1640 | 0.0013 | 0.3915 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0527 | 0.3470 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0061 | 0.3921 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3936 | 0.0002 |

### fs_125_132 (`vd`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.396 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.191 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.191 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.591 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.416 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.300 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.222 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5510 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0098 | 0.4164 | 0.6965 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0008 | 0.4473 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0005 | 0.3076 | 0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1264 | 0.0054 | 0.3906 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0388 | 0.3733 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0046 | 0.3925 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |

### fs_125_132 (`ve`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.059 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.701 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.520 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.396 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.309 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1496 | 0.1442 | 0.1552 | 0.0100 | 0.4187 | 0.7265 | -0.0003 | 0.5320 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0008 | 0.4847 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3351 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1404 | 0.0031 | 0.3911 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0439 | 0.3664 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0052 | 0.3923 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |

### fs_125_132 (`vf`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.060 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.737 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.548 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.414 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.315 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1501 | 0.1497 | 0.1443 | 0.1552 | 0.0101 | 0.4211 | 0.7580 | -0.0003 | 0.5321 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.4976 | -0.0000 | 0.3920 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3443 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1453 | 0.0026 | 0.3912 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0458 | 0.3634 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0054 | 0.3923 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0002 | 0.3935 | 0.0002 |

### fs_125_132 (`vg`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.061 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.697 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.520 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.399 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.313 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1500 | 0.1497 | 0.1443 | 0.1552 | 0.0099 | 0.4191 | 0.7313 | -0.0003 | 0.5321 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0008 | 0.4844 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3349 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0002 | 0.1401 | 0.0032 | 0.3911 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0437 | 0.3668 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0051 | 0.3924 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |

### fs_125_132 (`vh`)

the export's smallest dip margin.

- **dip**: `flt` minimum 0.430 V; pin minimum 0.597 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and 1.257 µs from the fall; smallest pin margin above half-rail 0.284 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.062 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.192 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.793 µs | 0.0004 V | 0.0004 V | 0.0002 V | 9.90 ns |
| 0.45 V | 2.600 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.460 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.355 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5509 | 0.1499 | 0.1496 | 0.1441 | 0.1552 | 0.0105 | 0.4231 | 0.7881 | -0.0003 | 0.5319 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0009 | 0.5197 | -0.0000 | 0.3921 |
| 1 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0006 | 0.3603 | -0.0000 | 0.3918 |
| 2 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0003 | 0.1534 | 0.0019 | 0.3914 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0001 | 0.0487 | 0.3576 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0057 | 0.3922 | 0.0002 |
| 10 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 30 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |
| 80 µs | 0.4000 | 0.3031 | 0.1048 | 0.1407 | 0.1012 | 0.1440 | 0.3939 | 0.0000 | 0.0001 | 0.3935 | 0.0002 |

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

### fs_m40_120 (`va`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.108 µs | 0.3589 V | 0.3589 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.665 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.330 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0356 | 0.2524 | 0.0297 | 0.4841 | 0.7931 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0008 | 0.5639 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3825 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1368 | 0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0399 | 0.2884 | 0.2701 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0047 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`vb`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.216 µs | 0.3966 V | 0.3966 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.669 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.330 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0366 | 0.0360 | 0.0356 | 0.2524 | 0.0293 | 0.4843 | 0.8034 | -0.0001 | 0.5405 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0009 | 0.6106 | -0.0000 | 0.4144 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4190 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1536 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0449 | 0.2385 | 0.3814 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0053 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`vc`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.216 µs | 0.3966 V | 0.3966 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.669 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.331 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0367 | 0.0361 | 0.0357 | 0.2524 | 0.0293 | 0.4844 | 0.8033 | -0.0001 | 0.5406 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.6106 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4190 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1536 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0449 | 0.2385 | 0.3814 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0053 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`vd`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.419 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.042 µs | 0.2775 V | 0.2775 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.563 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.322 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0355 | 0.2524 | 0.0291 | 0.4806 | 0.7503 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0008 | 0.5349 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0005 | 0.3590 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1272 | 0.0004 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0371 | 0.3052 | 0.1391 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0043 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`ve`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.150 µs | 0.3833 V | 0.3833 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.644 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.321 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0356 | 0.2524 | 0.0295 | 0.4834 | 0.7862 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.3999 | 0.0008 | 0.5796 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3954 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1429 | -0.0001 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0418 | 0.2732 | 0.3317 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0049 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`vf`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.173 µs | 0.3901 V | 0.3901 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.644 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.322 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0366 | 0.0360 | 0.0357 | 0.2524 | 0.0293 | 0.4835 | 0.7920 | -0.0001 | 0.5405 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.5896 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4031 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1464 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0429 | 0.2625 | 0.3545 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0050 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`vg`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.127 µs | 0.3724 V | 0.3724 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.655 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.326 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0365 | 0.0359 | 0.0355 | 0.2524 | 0.0296 | 0.4835 | 0.7828 | -0.0001 | 0.5404 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0008 | 0.5715 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.3887 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1396 | -0.0000 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0408 | 0.2821 | 0.3013 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0048 | 0.4000 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0005 |

### fs_m40_120 (`vh`)

the step takes 29 µs on the fleet.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and 1.266 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.048 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.156 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.193 µs | 0.3938 V | 0.3938 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.656 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.326 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.096 µs | 0.0001 V | 0.0001 V | 0.0001 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5226 | 0.0366 | 0.0361 | 0.0357 | 0.2524 | 0.0294 | 0.4841 | 0.7986 | -0.0001 | 0.5405 |
| 0.5 µs | 0.4000 | 0.3033 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0009 | 0.5994 | -0.0000 | 0.4143 |
| 1 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0006 | 0.4105 | -0.0000 | 0.4028 |
| 2 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0002 | 0.1497 | -0.0002 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0001 | 0.0438 | 0.2522 | 0.3689 |
| 5 µs | 0.4000 | 0.3032 | 0.0241 | 0.0349 | 0.0236 | 0.2460 | 0.4000 | 0.0000 | 0.0051 | 0.4000 | 0.0005 |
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

### res_bcs_125_132 (`va`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.351 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.006 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.898 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.825 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.774 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1609 | 0.1768 | 0.0159 | 0.4248 | 0.7222 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.4429 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2806 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0918 | 0.1131 | 0.3680 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0200 | 0.3942 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0016 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`vb`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.370 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.115 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.003 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.923 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.856 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1676 | 0.1688 | 0.1609 | 0.1768 | 0.0164 | 0.4282 | 0.7706 | -0.0003 | 0.5231 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.4876 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0007 | 0.3114 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.1054 | 0.0403 | 0.3916 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0233 | 0.3935 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0018 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`vc`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.371 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.031 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.157 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.029 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.932 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.857 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1689 | 0.1610 | 0.1768 | 0.0164 | 0.4304 | 0.8045 | -0.0002 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0011 | 0.5060 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0007 | 0.3238 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.1110 | 0.0294 | 0.3934 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0001 | 0.0247 | 0.3932 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0019 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`vd`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.325 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.026 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 1.916 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.811 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.741 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.692 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1690 | 0.1610 | 0.1768 | 0.0156 | 0.4217 | 0.6787 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.4080 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0005 | 0.2564 | 0.0001 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0820 | 0.2441 | 0.0684 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0179 | 0.3946 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0015 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`ve`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.348 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.013 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.903 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.827 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.772 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1609 | 0.1768 | 0.0160 | 0.4238 | 0.7078 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.4442 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2817 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0926 | 0.1048 | 0.3722 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0204 | 0.3941 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0017 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`vf`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.349 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.047 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.930 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.846 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.782 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1609 | 0.1768 | 0.0161 | 0.4259 | 0.7374 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.4579 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2911 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0967 | 0.0729 | 0.3841 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0214 | 0.3939 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0018 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`vg`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.350 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.028 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.007 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.900 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.826 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.773 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1678 | 0.1689 | 0.1610 | 0.1768 | 0.0158 | 0.4242 | 0.7133 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0009 | 0.4429 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.2807 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.0919 | 0.1115 | 0.3689 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0201 | 0.3942 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0016 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_bcs_125_132 (`vh`)

short filter, hot, highest supply.

- **dip**: `flt` minimum 0.359 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and 1.256 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.029 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.172 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.091 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.45 V | 1.976 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.50 V | 1.887 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.818 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5383 | 0.1677 | 0.1689 | 0.1609 | 0.1768 | 0.0163 | 0.4280 | 0.7662 | -0.0003 | 0.5231 |
| 0.5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0010 | 0.4777 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0006 | 0.3044 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0002 | 0.1024 | 0.0486 | 0.3900 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0226 | 0.3937 | 0.0003 |
| 5 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0018 | 0.3968 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1049 | 0.1637 | 0.1009 | 0.1647 | 0.3973 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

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

### res_bcs_m40_132 (`va`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.344 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.007 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.809 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.713 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0567 | 0.0562 | 0.0554 | 0.2736 | -0.0249 | 0.4450 | 0.7520 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0010 | 0.5139 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.3109 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0855 | 0.0504 | 0.4003 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0183 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0013 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`vb`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.441 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.099 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.877 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.717 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0244 | 0.4490 | 0.8064 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0011 | 0.5609 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3477 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0976 | 0.0237 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0209 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`vc`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.376 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.478 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.109 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.877 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.716 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0239 | 0.4510 | 0.8430 | -0.0001 | 0.5364 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0012 | 0.5796 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3619 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.1025 | 0.0173 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0220 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0016 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`vd`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.370 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.286 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 1.954 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.755 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.638 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0562 | 0.0555 | 0.2736 | -0.0256 | 0.4421 | 0.7145 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0010 | 0.4862 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.2893 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0790 | 0.0751 | 0.4004 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0169 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0012 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`ve`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.370 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.390 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.042 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.838 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.692 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0250 | 0.4452 | 0.7538 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0011 | 0.5336 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3269 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0910 | 0.0361 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0196 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`vf`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.370 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.424 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.064 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.841 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.692 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5342 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0246 | 0.4485 | 0.8063 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0011 | 0.5505 | -0.0000 | 0.4059 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3399 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0953 | 0.0275 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0205 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`vg`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.373 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.365 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.025 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.822 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.703 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0568 | 0.0562 | 0.0554 | 0.2736 | -0.0250 | 0.4446 | 0.7468 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0011 | 0.5233 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0006 | 0.3185 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0879 | 0.0435 | 0.4002 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0188 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0014 | 0.4000 | 0.0009 |
| 10 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 30 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |
| 80 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0009 |

### res_bcs_m40_132 (`vh`)

short filter, cold, highest supply.

- **dip**: `flt` minimum 0.373 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 1.248 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.025 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.161 µs and 3.248 µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.439 µs | 0.0009 V | 0.0009 V | 0.0009 V | 9.90 ns |
| 0.45 V | 2.084 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.50 V | 1.858 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.704 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5341 | 0.0568 | 0.0563 | 0.0555 | 0.2736 | -0.0241 | 0.4496 | 0.8166 | -0.0001 | 0.5363 |
| 0.5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0559 | 0.0270 | 0.2651 | 0.4000 | 0.0011 | 0.5594 | -0.0000 | 0.4060 |
| 1 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0007 | 0.3466 | -0.0000 | 0.4004 |
| 2 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0002 | 0.0972 | 0.0242 | 0.4001 |
| 3.125 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0209 | 0.4000 | 0.0009 |
| 5 µs | 0.4000 | 0.3034 | 0.0276 | 0.0560 | 0.0270 | 0.2651 | 0.4000 | 0.0000 | 0.0015 | 0.4000 | 0.0009 |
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

### res_wcs_125_132 (`va`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.468 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.102 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.876 µs | 0.0005 V | 0.0005 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.728 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.629 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.559 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5725 | 0.1819 | 0.1812 | 0.1757 | 0.1682 | -0.0003 | 0.4235 | 0.7409 | -0.0003 | 0.5231 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0009 | 0.4916 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3630 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1848 | 0.0015 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0729 | 0.3552 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0123 | 0.3955 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`vb`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.490 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.110 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.022 µs | 0.2738 V | 0.2738 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.866 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.754 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.665 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1819 | 0.1812 | 0.1756 | 0.1682 | -0.0001 | 0.4257 | 0.7827 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0009 | 0.5372 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3969 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.2058 | 0.0007 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0831 | 0.2512 | 0.0155 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0141 | 0.3953 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`vc`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.490 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.110 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.076 µs | 0.3577 V | 0.3577 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.899 µs | 0.0004 V | 0.0004 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.767 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.667 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1758 | 0.1682 | -0.0001 | 0.4273 | 0.8138 | -0.0002 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0010 | 0.5554 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.4101 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0004 | 0.2140 | 0.0005 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0002 | 0.0871 | 0.1875 | 0.2465 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0149 | 0.3951 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`vd`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.436 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.092 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.747 µs | 0.0004 V | 0.0004 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.603 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.507 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.444 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | -0.0005 | 0.4213 | 0.7009 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1115 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0008 | 0.4538 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3343 | 0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1675 | 0.0028 | 0.3964 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0647 | 0.3699 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0110 | 0.3957 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`ve`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.461 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.100 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.873 µs | 0.0005 V | 0.0005 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.723 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.617 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.540 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | -0.0004 | 0.4227 | 0.7247 | -0.0003 | 0.5233 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0008 | 0.4900 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3614 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1841 | 0.0015 | 0.3965 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0728 | 0.3555 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0124 | 0.3955 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`vf`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.461 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.101 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.914 µs | 0.0006 V | 0.0006 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.756 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.640 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.554 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5724 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | -0.0004 | 0.4239 | 0.7480 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0009 | 0.5026 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3706 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1898 | 0.0012 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0756 | 0.3479 | 0.0005 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0129 | 0.3954 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`vg`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.465 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.101 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.873 µs | 0.0005 V | 0.0005 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.725 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.624 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.552 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5723 | 0.1820 | 0.1813 | 0.1757 | 0.1682 | -0.0003 | 0.4230 | 0.7319 | -0.0003 | 0.5232 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0008 | 0.4905 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0006 | 0.3620 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1843 | 0.0015 | 0.3965 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0727 | 0.3557 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0123 | 0.3955 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0002 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

### res_wcs_125_132 (`vh`)

long filter, hot, highest supply.

- **dip**: `flt` minimum 0.475 V; pin minimum 0.599 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and 1.264 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.105 V; pin minimum 0.000 V, maximum 1.319 V; `cmp` crosses half-rail at 0.197 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.981 µs | 0.1156 V | 0.1156 V | 0.0003 V | 9.90 ns |
| 0.45 V | 2.823 µs | 0.0003 V | 0.0003 V | 0.0002 V | 9.90 ns |
| 0.50 V | 2.700 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.608 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5723 | 0.1819 | 0.1812 | 0.1756 | 0.1682 | -0.0001 | 0.4254 | 0.7746 | -0.0003 | 0.5231 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0009 | 0.5243 | -0.0000 | 0.3967 |
| 1 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0007 | 0.3869 | -0.0000 | 0.3967 |
| 2 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0003 | 0.1997 | 0.0009 | 0.3966 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0001 | 0.0804 | 0.3208 | 0.0007 |
| 5 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3966 | 0.0000 | 0.0137 | 0.3953 | 0.0003 |
| 10 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0003 | 0.3970 | 0.0003 |
| 30 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |
| 80 µs | 0.4000 | 0.3031 | 0.1114 | 0.1699 | 0.1079 | 0.1559 | 0.3967 | 0.0000 | 0.0001 | 0.3970 | 0.0003 |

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

### sf_125_132 (`va`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.402 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.172 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.080 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.018 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.975 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0016 | 0.4241 | 0.7254 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0010 | 0.4554 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3163 | 0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1362 | 0.0287 | 0.3978 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0398 | 0.3952 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0049 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`vb`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.427 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.062 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.298 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.202 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.133 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.081 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2012 | 0.2023 | 0.1937 | 0.1902 | 0.0022 | 0.4263 | 0.7661 | -0.0003 | 0.5142 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.4988 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3472 | 0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1535 | 0.0127 | 0.3985 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0459 | 0.3941 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0056 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`vc`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.427 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.062 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.352 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.240 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.155 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.085 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2013 | 0.2024 | 0.1939 | 0.1902 | 0.0020 | 0.4278 | 0.7991 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0011 | 0.5189 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0008 | 0.3612 | -0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1613 | 0.0091 | 0.3986 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0487 | 0.3935 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0060 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`vd`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.375 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.172 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.051 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.066 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 1.976 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 1.916 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.877 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0016 | 0.4221 | 0.6859 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0009 | 0.4210 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0006 | 0.2914 | 0.0001 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1224 | 0.0685 | 0.3948 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0356 | 0.3958 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0045 | 0.3985 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |

### sf_125_132 (`ve`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.398 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.172 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.081 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.017 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.968 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0016 | 0.4233 | 0.7081 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0010 | 0.4548 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3157 | 0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1362 | 0.0288 | 0.3977 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0400 | 0.3951 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0051 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |

### sf_125_132 (`vf`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.400 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.209 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.112 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.040 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.983 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2012 | 0.2023 | 0.1938 | 0.1902 | 0.0019 | 0.4243 | 0.7258 | -0.0003 | 0.5141 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0010 | 0.4670 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3243 | 0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1410 | 0.0225 | 0.3981 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0417 | 0.3949 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0053 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0003 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |

### sf_125_132 (`vg`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.401 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.172 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.080 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.018 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.974 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5599 | 0.2014 | 0.2025 | 0.1940 | 0.1902 | 0.0016 | 0.4237 | 0.7165 | -0.0003 | 0.5143 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0010 | 0.4551 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3160 | 0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1362 | 0.0288 | 0.3977 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0399 | 0.3952 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0049 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

### sf_125_132 (`vh`)

slow NMOS, fast PMOS, hot.

- **dip**: `flt` minimum 0.413 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and 1.262 µs from the fall; smallest pin margin above half-rail 0.289 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.059 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.173 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.267 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.45 V | 2.170 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.093 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.031 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5598 | 0.2011 | 0.2022 | 0.1937 | 0.1902 | 0.0022 | 0.4257 | 0.7533 | -0.0003 | 0.5141 |
| 0.5 µs | 0.4000 | 0.3032 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0010 | 0.4879 | -0.0000 | 0.3989 |
| 1 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0007 | 0.3392 | 0.0000 | 0.3989 |
| 2 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0003 | 0.1492 | 0.0154 | 0.3984 |
| 3.125 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0001 | 0.0444 | 0.3944 | 0.0004 |
| 5 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0055 | 0.3984 | 0.0004 |
| 10 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0002 | 0.3987 | 0.0004 |
| 30 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |
| 80 µs | 0.4000 | 0.3031 | 0.1036 | 0.1954 | 0.1000 | 0.1770 | 0.3989 | 0.0000 | 0.0001 | 0.3987 | 0.0004 |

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

### ss_m40_120 (`va`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.663 µs | 0.4008 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.929 µs | 0.0031 V | 0.0031 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.467 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0233 | 0.3055 | -0.0466 | 0.4552 | 0.8014 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3792 | 0.0026 | 0.5854 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0012 | 0.3961 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1407 | -0.0033 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0412 | 0.1252 | 0.4009 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0050 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`vb`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.820 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.943 µs | 0.0176 V | 0.0176 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.468 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.150 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0233 | 0.3055 | -0.0466 | 0.4554 | 0.8062 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3791 | 0.0029 | 0.6574 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4521 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1664 | -0.0023 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0491 | 0.0757 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0060 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`vc`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.831 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.942 µs | 0.0159 V | 0.0159 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.467 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.151 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0242 | 0.0232 | 0.0235 | 0.3055 | -0.0470 | 0.4553 | 0.8061 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3238 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3790 | 0.0029 | 0.6625 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4559 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1683 | -0.0022 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0497 | 0.0729 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0060 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`vd`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.590 µs | 0.4009 V | 0.4011 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.811 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.464 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.152 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0232 | 0.3055 | -0.0468 | 0.4537 | 0.7751 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3792 | 0.0024 | 0.5523 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0012 | 0.3688 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1298 | -0.0035 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0381 | 0.1537 | 0.4010 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0046 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`ve`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.752 µs | 0.4006 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.926 µs | 0.0026 V | 0.0026 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.464 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.152 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0233 | 0.3055 | -0.0467 | 0.4547 | 0.7932 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3791 | 0.0027 | 0.6222 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.4258 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1542 | -0.0028 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0455 | 0.0956 | 0.4007 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0055 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`vf`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.798 µs | 0.4006 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.926 µs | 0.0025 V | 0.0025 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.464 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.152 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0241 | 0.0231 | 0.0233 | 0.3055 | -0.0468 | 0.4548 | 0.7987 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3791 | 0.0028 | 0.6438 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4422 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1620 | -0.0025 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0479 | 0.0820 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0058 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`vg`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.418 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.710 µs | 0.4007 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.928 µs | 0.0030 V | 0.0030 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.466 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.151 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0240 | 0.0230 | 0.0233 | 0.3055 | -0.0468 | 0.4548 | 0.7938 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3791 | 0.0027 | 0.6055 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.4123 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1478 | -0.0030 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0435 | 0.1086 | 0.4008 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0053 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_120 (`vh`)

the step never asserts within 12 µs.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and 1.271 µs from the fall; smallest pin margin above half-rail 0.287 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.046 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.171 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.814 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.934 µs | 0.0059 V | 0.0059 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.465 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.151 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5239 | 0.0241 | 0.0231 | 0.0233 | 0.3055 | -0.0469 | 0.4550 | 0.8031 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3237 | 0.0152 | 0.0286 | 0.0149 | 0.2961 | 0.3790 | 0.0029 | 0.6533 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4491 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1651 | -0.0023 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0488 | 0.0775 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0059 | 0.4000 | 0.0033 |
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

### ss_m40_132 (`va`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.456 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.671 µs | 0.4008 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.848 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.477 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.234 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0275 | 0.0264 | 0.0267 | 0.3065 | -0.0845 | 0.4413 | 0.8000 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0034 | 0.5928 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.4021 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1432 | -0.0032 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0420 | 0.1190 | 0.4008 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0051 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`vb`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.456 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.811 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.978 µs | 0.1248 V | 0.1248 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.536 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.233 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0275 | 0.0264 | 0.0267 | 0.3065 | -0.0840 | 0.4435 | 0.8344 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0038 | 0.6574 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4522 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1665 | -0.0023 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0492 | 0.0756 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0060 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`vc`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.456 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.864 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.990 µs | 0.1668 V | 0.1668 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.535 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.234 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0276 | 0.0265 | 0.0268 | 0.3065 | -0.0839 | 0.4445 | 0.8599 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3650 | 0.0039 | 0.6836 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0015 | 0.4715 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0006 | 0.1761 | -0.0019 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0522 | 0.0625 | 0.4005 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0063 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`vd`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.454 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.597 µs | 0.4009 V | 0.4011 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.783 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.384 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.196 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0275 | 0.0264 | 0.0267 | 0.3065 | -0.0847 | 0.4395 | 0.7705 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3295 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3652 | 0.0032 | 0.5591 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0012 | 0.3744 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0004 | 0.1321 | -0.0035 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0387 | 0.1471 | 0.4010 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0047 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`ve`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.454 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.759 µs | 0.4006 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.915 µs | 0.0015 V | 0.0015 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.504 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.218 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0275 | 0.0263 | 0.0266 | 0.3065 | -0.0843 | 0.4411 | 0.7945 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0159 | 0.0279 | 0.0156 | 0.2961 | 0.3652 | 0.0036 | 0.6299 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4317 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1570 | -0.0027 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0464 | 0.0905 | 0.4007 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0056 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`vf`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.454 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.812 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.948 µs | 0.0278 V | 0.0278 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.506 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.219 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5520 | 0.0275 | 0.0264 | 0.0267 | 0.3065 | -0.0840 | 0.4433 | 0.8342 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0037 | 0.6546 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4504 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1660 | -0.0023 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0492 | 0.0758 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0060 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`vg`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.455 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.717 µs | 0.4007 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.884 µs | 0.0010 V | 0.0010 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.487 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.226 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0276 | 0.0265 | 0.0268 | 0.3066 | -0.0845 | 0.4409 | 0.7926 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3651 | 0.0035 | 0.6126 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0013 | 0.4180 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1504 | -0.0029 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0001 | 0.0442 | 0.1034 | 0.4008 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0054 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### ss_m40_132 (`vh`)

slow MOS, cold, highest supply.

- **dip**: `flt` minimum 0.455 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and 1.254 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.179 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 3.820 µs | 0.4005 V | 0.4010 V | 0.0033 V | 9.90 ns |
| 0.45 V | 2.966 µs | 0.0866 V | 0.0866 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.520 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.226 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5521 | 0.0275 | 0.0264 | 0.0267 | 0.3065 | -0.0841 | 0.4435 | 0.8356 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3294 | 0.0160 | 0.0279 | 0.0156 | 0.2961 | 0.3650 | 0.0038 | 0.6605 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0014 | 0.4545 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0005 | 0.1678 | -0.0022 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0002 | 0.0496 | 0.0735 | 0.4006 |
| 5 µs | 0.4000 | 0.3047 | 0.0116 | 0.0336 | 0.0113 | 0.2961 | 0.4000 | 0.0000 | 0.0060 | 0.4000 | 0.0033 |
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

### tt_27_120 (`va`)

typical point.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.405 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.225 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.129 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.039 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0966 | 0.0969 | 0.0942 | 0.2321 | 0.0253 | 0.4507 | 0.7430 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5132 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3514 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1343 | 0.0069 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0386 | 0.3991 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0046 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`vb`)

typical point.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.522 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.328 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.165 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.039 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0966 | 0.0969 | 0.0942 | 0.2322 | 0.0262 | 0.4541 | 0.7864 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5589 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3856 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1516 | 0.0023 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0441 | 0.3989 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0052 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`vc`)

typical point.

- **dip**: `flt` minimum 0.425 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.551 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.328 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.165 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.039 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0970 | 0.0943 | 0.2321 | 0.0257 | 0.4542 | 0.7926 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5709 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3944 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1562 | 0.0017 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0456 | 0.3988 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0054 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`vd`)

typical point.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.324 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.146 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.032 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.984 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0966 | 0.0969 | 0.0942 | 0.2321 | 0.0250 | 0.4476 | 0.7068 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0008 | 0.4822 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3277 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.1234 | 0.0144 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0353 | 0.3993 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0042 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`ve`)

typical point.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.437 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.248 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.122 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.014 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0966 | 0.0968 | 0.0942 | 0.2322 | 0.0255 | 0.4502 | 0.7368 | -0.0002 | 0.5239 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5238 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3597 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1387 | 0.0052 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0401 | 0.3991 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0048 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`vf`)

typical point.

- **dip**: `flt` minimum 0.421 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.475 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.267 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.122 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.014 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5255 | 0.0967 | 0.0970 | 0.0943 | 0.2321 | 0.0250 | 0.4521 | 0.7657 | -0.0001 | 0.5241 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5386 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3708 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1443 | 0.0036 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0419 | 0.3990 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0050 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`vg`)

typical point.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.419 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.235 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.128 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.027 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0966 | 0.0969 | 0.0942 | 0.2321 | 0.0253 | 0.4501 | 0.7353 | -0.0002 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5178 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3550 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1362 | 0.0061 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0392 | 0.3991 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0046 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_120 (`vh`)

typical point.

- **dip**: `flt` minimum 0.423 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and 1.272 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.053 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.159 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.511 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.296 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.144 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.027 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5256 | 0.0967 | 0.0969 | 0.0943 | 0.2321 | 0.0258 | 0.4533 | 0.7810 | -0.0001 | 0.5240 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5539 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3820 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1498 | 0.0026 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0436 | 0.3989 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0052 | 0.3998 | 0.0005 |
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

### tt_27_132 (`va`)

typical at the highest supply.

- **dip**: `flt` minimum 0.449 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.402 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.220 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.101 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.026 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1007 | 0.1003 | 0.0982 | 0.2331 | -0.0106 | 0.4409 | 0.7514 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5156 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3533 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1353 | 0.0065 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0389 | 0.3991 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0046 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`vb`)

typical at the highest supply.

- **dip**: `flt` minimum 0.449 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.520 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.328 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.199 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.087 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1006 | 0.1002 | 0.0981 | 0.2332 | -0.0098 | 0.4442 | 0.8011 | -0.0002 | 0.5332 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5619 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3878 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1527 | 0.0021 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0445 | 0.3988 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0053 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`vc`)

typical at the highest supply.

- **dip**: `flt` minimum 0.449 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.057 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.565 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.350 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.199 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.088 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0097 | 0.4462 | 0.8363 | -0.0001 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5811 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.4018 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1599 | 0.0014 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0468 | 0.3987 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0055 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`vd`)

typical at the highest supply.

- **dip**: `flt` minimum 0.417 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.052 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.322 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.141 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.026 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 1.950 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1008 | 0.1004 | 0.0983 | 0.2331 | -0.0114 | 0.4381 | 0.7120 | -0.0002 | 0.5335 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.4847 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3296 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0002 | 0.1242 | 0.0135 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0356 | 0.3993 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0042 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`ve`)

typical at the highest supply.

- **dip**: `flt` minimum 0.436 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.434 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.242 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.116 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.034 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1007 | 0.1003 | 0.0982 | 0.2331 | -0.0107 | 0.4406 | 0.7464 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5261 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3615 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1397 | 0.0049 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0404 | 0.3991 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0048 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`vf`)

typical at the highest supply.

- **dip**: `flt` minimum 0.436 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.055 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.476 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.270 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.131 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.034 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1007 | 0.1003 | 0.0982 | 0.2332 | -0.0099 | 0.4433 | 0.7893 | -0.0002 | 0.5333 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5423 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3736 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1458 | 0.0033 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0424 | 0.3990 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0050 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`vg`)

typical at the highest supply.

- **dip**: `flt` minimum 0.443 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.416 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.231 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.110 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.030 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1007 | 0.1004 | 0.0983 | 0.2331 | -0.0108 | 0.4404 | 0.7448 | -0.0002 | 0.5334 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0009 | 0.5202 | -0.0000 | 0.4010 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0006 | 0.3568 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0002 | 0.1371 | 0.0058 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0395 | 0.3991 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0047 | 0.3998 | 0.0005 |
| 10 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 30 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |
| 80 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0000 | 0.3999 | 0.0005 |

### tt_27_132 (`vh`)

typical at the highest supply.

- **dip**: `flt` minimum 0.443 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and 1.255 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.056 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.166 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 2.508 µs | 0.0005 V | 0.0005 V | 0.0005 V | 9.90 ns |
| 0.45 V | 2.307 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |
| 0.50 V | 2.163 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |
| 0.55 V | 2.059 µs | 0.0002 V | 0.0002 V | 0.0002 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5541 | 0.1007 | 0.1003 | 0.0982 | 0.2332 | -0.0098 | 0.4445 | 0.8059 | -0.0002 | 0.5333 |
| 0.5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0010 | 0.5564 | -0.0000 | 0.4009 |
| 1 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0007 | 0.3838 | -0.0000 | 0.3999 |
| 2 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.3999 | 0.0003 | 0.1508 | 0.0024 | 0.3999 |
| 3.125 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0001 | 0.0439 | 0.3989 | 0.0005 |
| 5 µs | 0.4000 | 0.3032 | 0.0567 | 0.0941 | 0.0553 | 0.2230 | 0.4000 | 0.0000 | 0.0052 | 0.3998 | 0.0005 |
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

### wcs_m40_108 (`va`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.323 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.321 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.772 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.409 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0247 | 0.0239 | 0.0240 | 0.3026 | -0.0127 | 0.4647 | 0.7460 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3214 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3826 | 0.0024 | 0.6425 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4710 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2098 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0765 | 0.0151 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0133 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`vb`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.323 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.320 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.773 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.409 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0247 | 0.0239 | 0.0240 | 0.3026 | -0.0124 | 0.4649 | 0.7460 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3213 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3827 | 0.0024 | 0.6425 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4709 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2098 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0765 | 0.0151 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0133 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`vc`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.071 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.322 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.321 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.773 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.409 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0245 | 0.0237 | 0.0238 | 0.3026 | -0.0122 | 0.4650 | 0.7460 | -0.0001 | 0.5445 |
| 0.5 µs | 0.4000 | 0.3213 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3828 | 0.0024 | 0.6423 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4708 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2097 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0765 | 0.0151 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0133 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`vd`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.265 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.322 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.776 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.412 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0245 | 0.0237 | 0.0238 | 0.3026 | -0.0115 | 0.4653 | 0.7446 | -0.0001 | 0.5445 |
| 0.5 µs | 0.4000 | 0.3212 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3830 | 0.0023 | 0.6174 | -0.0000 | 0.4261 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4517 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1985 | -0.0010 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0725 | 0.0204 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0126 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`ve`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.316 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.322 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.776 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.412 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0246 | 0.0238 | 0.0239 | 0.3026 | -0.0124 | 0.4648 | 0.7446 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3213 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3827 | 0.0024 | 0.6369 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4668 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2077 | -0.0008 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0759 | 0.0158 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0132 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`vf`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.440 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.315 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.322 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.776 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.412 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5077 | 0.0247 | 0.0239 | 0.0239 | 0.3026 | -0.0125 | 0.4648 | 0.7446 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3214 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3827 | 0.0024 | 0.6365 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4666 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2075 | -0.0008 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0759 | 0.0159 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0132 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`vg`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.538 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.318 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.321 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.774 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.410 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0246 | 0.0239 | 0.0239 | 0.3026 | -0.0124 | 0.4649 | 0.7455 | -0.0001 | 0.5447 |
| 0.5 µs | 0.4000 | 0.3214 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3827 | 0.0024 | 0.6396 | -0.0000 | 0.4262 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4687 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2085 | -0.0008 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0761 | 0.0156 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0132 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_108 (`vh`)

joint slow corner at the lowest supply: least filter voltage above the 0.4 V rail.

- **dip**: `flt` minimum 0.439 V; pin minimum 0.600 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and 1.313 µs from the fall; smallest pin margin above half-rail 0.290 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.072 V; pin minimum 0.000 V, maximum 1.080 V; `cmp` crosses half-rail at 0.165 µs and n/a µs from the fall; smallest pin margin above half-rail -0.536 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.318 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.321 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.773 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.410 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5078 | 0.0246 | 0.0238 | 0.0239 | 0.3026 | -0.0119 | 0.4652 | 0.7455 | -0.0001 | 0.5446 |
| 0.5 µs | 0.4000 | 0.3213 | 0.0156 | 0.0297 | 0.0153 | 0.2939 | 0.3828 | 0.0024 | 0.6396 | -0.0000 | 0.4263 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4687 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2085 | -0.0008 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0761 | 0.0156 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0132 | 0.4000 | 0.0033 |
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

### wcs_m40_120 (`va`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.221 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.412 µs | 0.4506 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.894 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5378 | 0.0275 | 0.0266 | 0.0268 | 0.3037 | -0.0670 | 0.4444 | 0.8025 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0032 | 0.6083 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4440 | -0.0000 | 0.4086 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1936 | -0.0011 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0704 | 0.0234 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0122 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`vb`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.398 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.434 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.894 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0266 | 0.0268 | 0.3036 | -0.0669 | 0.4446 | 0.8079 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0036 | 0.6777 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4978 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2267 | -0.0004 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0829 | 0.0090 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0144 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`vc`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.414 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.433 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.894 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0277 | 0.0268 | 0.0270 | 0.3037 | -0.0671 | 0.4446 | 0.8078 | -0.0001 | 0.5540 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3643 | 0.0036 | 0.6847 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.5030 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2300 | -0.0004 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0841 | 0.0080 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0147 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`vd`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.483 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.082 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.140 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.268 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.889 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0274 | 0.0265 | 0.0267 | 0.3037 | -0.0669 | 0.4432 | 0.7770 | -0.0001 | 0.5537 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3647 | 0.0030 | 0.5761 | -0.0000 | 0.4264 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0012 | 0.4182 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1795 | -0.0016 | 0.4012 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0652 | 0.0334 | 0.4004 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0113 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`ve`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.082 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.320 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.411 µs | 0.4506 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.888 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.532 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0265 | 0.0267 | 0.3036 | -0.0668 | 0.4441 | 0.7942 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0034 | 0.6437 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4721 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2109 | -0.0007 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0771 | 0.0144 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0134 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`vf`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.373 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.411 µs | 0.4506 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.888 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.532 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0266 | 0.0268 | 0.3037 | -0.0669 | 0.4442 | 0.8006 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0035 | 0.6649 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4883 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2210 | -0.0005 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0809 | 0.0107 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0141 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`vg`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.275 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.412 µs | 0.4506 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.891 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0275 | 0.0265 | 0.0267 | 0.3037 | -0.0668 | 0.4442 | 0.7946 | -0.0001 | 0.5538 |
| 0.5 µs | 0.4000 | 0.3299 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3646 | 0.0033 | 0.6276 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4594 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2029 | -0.0009 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0740 | 0.0182 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0128 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_120 (`vh`)

joint slow corner: the step never asserts.

- **dip**: `flt` minimum 0.482 V; pin minimum 0.600 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and 1.276 µs from the fall; smallest pin margin above half-rail 0.288 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.081 V; pin minimum 0.000 V, maximum 1.200 V; `cmp` crosses half-rail at 0.178 µs and n/a µs from the fall; smallest pin margin above half-rail -0.600 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.391 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.423 µs | 0.4506 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.891 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.531 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5379 | 0.0276 | 0.0266 | 0.0268 | 0.3036 | -0.0670 | 0.4444 | 0.8049 | -0.0001 | 0.5539 |
| 0.5 µs | 0.4000 | 0.3298 | 0.0168 | 0.0286 | 0.0164 | 0.2940 | 0.3645 | 0.0035 | 0.6742 | -0.0000 | 0.4265 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4951 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2251 | -0.0005 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0823 | 0.0094 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0144 | 0.4000 | 0.0033 |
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

### wcs_m40_132 (`va`)

the export's slowest step.

- **dip**: `flt` minimum 0.520 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.228 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.327 µs | 0.4508 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.900 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.630 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0327 | 0.0317 | 0.0319 | 0.3048 | -0.0969 | 0.4359 | 0.8048 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0046 | 0.6142 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4488 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.1964 | -0.0010 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0715 | 0.0217 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0124 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`vb`)

the export's slowest step.

- **dip**: `flt` minimum 0.520 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.389 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.471 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.974 µs | 0.0688 V | 0.0688 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.630 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0326 | 0.0316 | 0.0318 | 0.3048 | -0.0966 | 0.4376 | 0.8367 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3477 | 0.0051 | 0.6779 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4979 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2268 | -0.0004 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0829 | 0.0090 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0144 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`vc`)

the export's slowest step.

- **dip**: `flt` minimum 0.520 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.450 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.487 µs | 0.4504 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.974 µs | 0.0670 V | 0.0670 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.630 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0328 | 0.0317 | 0.0319 | 0.3048 | -0.0963 | 0.4385 | 0.8622 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3475 | 0.0053 | 0.7040 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0015 | 0.5175 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0007 | 0.2395 | -0.0003 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0877 | 0.0057 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0153 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`vd`)

the export's slowest step.

- **dip**: `flt` minimum 0.518 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.090 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.145 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.250 µs | 0.4509 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.802 µs | 0.0004 V | 0.0004 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.579 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0327 | 0.0317 | 0.0319 | 0.3048 | -0.0971 | 0.4344 | 0.7767 | -0.0001 | 0.5624 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0044 | 0.5812 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0012 | 0.4225 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0005 | 0.1818 | -0.0015 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0661 | 0.0315 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0114 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`ve`)

the export's slowest step.

- **dip**: `flt` minimum 0.518 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.090 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.327 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.399 µs | 0.4506 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.934 µs | 0.0008 V | 0.0008 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.611 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5684 | 0.0326 | 0.0316 | 0.0318 | 0.3048 | -0.0968 | 0.4356 | 0.7990 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3478 | 0.0049 | 0.6499 | -0.0000 | 0.4266 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4769 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2139 | -0.0006 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0783 | 0.0132 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0136 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`vf`)

the export's slowest step.

- **dip**: `flt` minimum 0.518 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.090 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.384 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.435 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.937 µs | 0.0008 V | 0.0008 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.611 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0327 | 0.0316 | 0.0318 | 0.3048 | -0.0966 | 0.4374 | 0.8361 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0051 | 0.6732 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4946 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2251 | -0.0005 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0825 | 0.0094 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0144 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`vg`)

the export's slowest step.

- **dip**: `flt` minimum 0.519 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.280 µs | 0.4003 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.366 µs | 0.4507 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.913 µs | 0.0005 V | 0.0005 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.620 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0328 | 0.0317 | 0.0319 | 0.3048 | -0.0970 | 0.4355 | 0.7975 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3327 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0048 | 0.6334 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0013 | 0.4639 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2056 | -0.0008 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0750 | 0.0169 | 0.4003 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0130 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |

### wcs_m40_132 (`vh`)

the export's slowest step.

- **dip**: `flt` minimum 0.519 V; pin minimum 0.600 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and 1.258 µs from the fall; smallest pin margin above half-rail 0.285 V; largest step 9.90 ns.
- **fault**: `flt` minimum 0.091 V; pin minimum 0.000 V, maximum 1.320 V; `cmp` crosses half-rail at 0.185 µs and n/a µs from the fall; smallest pin margin above half-rail -0.660 V; largest step 9.90 ns.

| Step to | `RST_N` at 0.20 V, from overdrive entry | Pin at the deadline | Highest pin after it | Lowest pin | Largest step |
|---|---:|---:|---:|---:|---:|
| 0.40 V | 4.396 µs | 0.4002 V | 0.4009 V | 0.0033 V | 9.90 ns |
| 0.45 V | 3.459 µs | 0.4505 V | 0.4509 V | 0.0010 V | 9.90 ns |
| 0.50 V | 2.955 µs | 0.0037 V | 0.0037 V | 0.0004 V | 9.90 ns |
| 0.55 V | 2.620 µs | 0.0003 V | 0.0003 V | 0.0003 V | 9.90 ns |

| Delay after the 0.40 V fall | VDD | `vsense` | `oa` | `na` | `tail` | `nb` | `cmp_b` | `cmp` | `flt` | `rst_i` | pin |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.125 µs | 0.4000 | 0.5683 | 0.0327 | 0.0316 | 0.0319 | 0.3048 | -0.0966 | 0.4376 | 0.8377 | -0.0001 | 0.5623 |
| 0.5 µs | 0.4000 | 0.3326 | 0.0171 | 0.0283 | 0.0168 | 0.2940 | 0.3476 | 0.0052 | 0.6799 | -0.0000 | 0.4267 |
| 1 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0014 | 0.4995 | -0.0000 | 0.4087 |
| 2 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0006 | 0.2279 | -0.0004 | 0.4013 |
| 3.125 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0002 | 0.0834 | 0.0086 | 0.4002 |
| 5 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0145 | 0.4000 | 0.0033 |
| 10 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0001 | 0.4000 | 0.0033 |
| 30 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
| 80 µs | 0.4000 | 0.3045 | 0.0122 | 0.0342 | 0.0119 | 0.2940 | 0.4000 | 0.0000 | 0.0000 | 0.4000 | 0.0033 |
