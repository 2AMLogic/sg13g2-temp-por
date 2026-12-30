# Record 2026-12-30-step-c2-large: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 18 candidate(s) on the batch fleet: job `klt-sim-cda8339e8c04`, c7i.4xlarge, pool of 8, 361 of 361 decks passed in 582 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows 2026-12-30-step-low-rf, where a larger C2 bought dip margin at little step delay. It probes C2 plate sides 66-90 µm at RF 500-600 µm, and IBN multipliers 9-12, at the binding points, and supersedes nothing.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `rf500_c2_66_cf45_n10`: SHA-256 `17359cc495a9d33d0f6de65ee457adb708c0e0b39f4d2113f451ce33c6a8d251` (`rf500_c2_66_cf45_n10.spice`)
- `rf500_c2_66_cf45_n12`: SHA-256 `8c803346d27c3dc9afb80225eef774ff16876bc6786f44f7252c6553a13eabb6` (`rf500_c2_66_cf45_n12.spice`)
- `rf500_c2_72_cf45_n8`: SHA-256 `0f0956c022362a852dea82af64843d660924732cb7323d83ce3cab886a90a062` (`rf500_c2_72_cf45_n8.spice`)
- `rf500_c2_80_cf45_n10`: SHA-256 `a9c45e810afe09b3c37a70a5b650b210dff736d06dfc5ac5b5ec1e6ac413eff3` (`rf500_c2_80_cf45_n10.spice`)
- `rf500_c2_80_cf45_n8`: SHA-256 `6bcf15e30a6ee03ac8cebafd86aab3c0eaeb1084d85b71990c9c0d441933e5e2` (`rf500_c2_80_cf45_n8.spice`)
- `rf500_c2_90_cf45_n8`: SHA-256 `20b11489ea5dc01409a49ced7aad44819333260dab315bb3954849bb392abbcd` (`rf500_c2_90_cf45_n8.spice`)
- `rf525_c2_72_cf45_n8`: SHA-256 `7900ee706fc1d67366827fbad1fcd2f4a0e7fe7e5584481f0df446b7c6fdfa61` (`rf525_c2_72_cf45_n8.spice`)
- `rf525_c2_80_cf45_n8`: SHA-256 `6d6bad693b37d8ad96c56d0cc2776c83aaa14e3e1d6511f658b09cda779e0722` (`rf525_c2_80_cf45_n8.spice`)
- `rf525_c2_90_cf45_n8`: SHA-256 `deff01790ae301fe7b7f28c1d55660b5d031b06e2793a0759cfb35b6195bbe2c` (`rf525_c2_90_cf45_n8.spice`)
- `rf550_c2_66_cf45_n10`: SHA-256 `83d8af933803b6dd7657121e7dec7dd7c3c52ab9813f37bf4f868ac7af7b8c24` (`rf550_c2_66_cf45_n10.spice`)
- `rf550_c2_66_cf45_n9`: SHA-256 `ee504def8aad378895dc6cdda63a985ef297178761f89eee33298ca3110c7d65` (`rf550_c2_66_cf45_n9.spice`)
- `rf550_c2_72_cf45_n8`: SHA-256 `277433e5d98124fbc5205d8990a1634f62ff7e6af7334229dcf4935fecc5290b` (`rf550_c2_72_cf45_n8.spice`)
- `rf550_c2_80_cf38_n8`: SHA-256 `6cf319e3c3df4012a0fb1f3987c472424d4715251fb96a7ae402164a54f90d66` (`rf550_c2_80_cf38_n8.spice`)
- `rf550_c2_80_cf45_n8`: SHA-256 `7008b04b4e0ed33328113b0f518771de26f837f7770dfe7f56db75a5af929a2a` (`rf550_c2_80_cf45_n8.spice`)
- `rf550_c2_90_cf38_n8`: SHA-256 `3ed48a11c79475a8de286fe0fdda5c955e97ee544024be38ae5ac7746ef0d648` (`rf550_c2_90_cf38_n8.spice`)
- `rf550_c2_90_cf45_n8`: SHA-256 `9de9b647fe536a4e7e4fe7da206303c77f4a100660cdc11e3bd9c82d80f77918` (`rf550_c2_90_cf45_n8.spice`)
- `rf600_c2_66_cf38_n8`: SHA-256 `c92ddc343efbb8e3ac2c905875207227a391bc31f2bb7072f05901ed1e9114cf` (`rf600_c2_66_cf38_n8.spice`)
- `rf600_c2_74_cf38_n8`: SHA-256 `935c40297b25f025549c176f11a18d4460f606357be46cd83a7f4e7df21aa299` (`rf600_c2_74_cf38_n8.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_m40_108` 0.9008 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `fs_m40_120` 0.9022 V, `fs_125_132` 0.9214 V, `ff_125_132` 0.9274 V, `bcs_125_132` 0.9258 V, `res_bcs_125_132` 0.9126 V, `res_bcs_m40_132` 0.9009 V, `tt_27_132` 0.9022 V, `res_wcs_125_132` 0.9136 V, `sf_125_132` 0.9081 V, `res_bcs_m40_108` 0.9010 V, `res_bcs_m40_120` 0.9009 V, `res_bcs_27_108` 0.9023 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

## Netlists over the probed points

| Netlist | Dip failures | 0.40 V step misses | 3 µs fault misses | Slowest 0.40 V step (µs) | Smallest dip margin (V) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|---:|---:|---:|
| `export` | 0 of 19 | 12 of 19 | 0 of 19 | 36.519 | 0.285 | 0.4003 |
| `rf500_c2_66_cf45_n10` | 3 of 19 | 0 of 19 | 0 of 19 | 2.884 | -0.600 | 0.0017 |
| `rf500_c2_66_cf45_n12` | 1 of 19 | 0 of 19 | 0 of 19 | 2.973 | -0.540 | 0.1173 |
| `rf500_c2_72_cf45_n8` | 3 of 19 | 0 of 19 | 0 of 19 | 2.826 | -0.600 | 0.0016 |
| `rf500_c2_80_cf45_n10` | 0 of 19 | 0 of 19 | 0 of 19 | 2.960 | 0.282 | 0.0759 |
| `rf500_c2_80_cf45_n8` | 1 of 19 | 0 of 19 | 0 of 19 | 2.863 | -0.540 | 0.0016 |
| `rf500_c2_90_cf45_n8` | 0 of 19 | 0 of 19 | 0 of 19 | 2.890 | 0.282 | 0.0017 |
| `rf525_c2_72_cf45_n8` | 1 of 19 | 0 of 19 | 0 of 19 | 2.927 | -0.540 | 0.0065 |
| `rf525_c2_80_cf45_n8` | 0 of 19 | 0 of 19 | 0 of 19 | 2.961 | 0.281 | 0.0795 |
| `rf525_c2_90_cf45_n8` | 0 of 19 | 0 of 19 | 0 of 19 | 2.987 | 0.282 | 0.1603 |
| `rf550_c2_66_cf45_n10` | 1 of 19 | 1 of 19 | 0 of 19 | 3.088 | -0.540 | 0.3793 |
| `rf550_c2_66_cf45_n9` | 1 of 19 | 1 of 19 | 0 of 19 | 3.040 | -0.540 | 0.3090 |
| `rf550_c2_72_cf45_n8` | 1 of 19 | 1 of 19 | 0 of 19 | 3.024 | -0.540 | 0.2684 |
| `rf550_c2_80_cf38_n8` | 2 of 19 | 0 of 19 | 0 of 19 | 2.584 | -0.600 | 0.0016 |
| `rf550_c2_80_cf45_n8` | 0 of 19 | 1 of 19 | 0 of 19 | 3.058 | 0.281 | 0.3453 |
| `rf550_c2_90_cf38_n8` | 0 of 19 | 0 of 19 | 0 of 19 | 2.592 | 0.282 | 0.0016 |
| `rf550_c2_90_cf45_n8` | 0 of 19 | 1 of 19 | 0 of 19 | 3.081 | 0.282 | 0.3750 |
| `rf600_c2_66_cf38_n8` | 4 of 19 | 0 of 19 | 0 of 19 | 2.692 | -0.600 | 0.0016 |
| `rf600_c2_74_cf38_n8` | 1 of 19 | 0 of 19 | 0 of 19 | 2.723 | -0.540 | 0.0016 |

Points: `bcs_m40_108`, `tt_27_120`, `wcs_m40_120`, `wcs_m40_132`, `wcs_m40_108`, `ss_m40_120`, `ss_m40_132`, `fs_m40_120`, `fs_125_132`, `ff_125_132`, `bcs_125_132`, `res_bcs_125_132`, `res_bcs_m40_132`, `tt_27_132`, `res_wcs_125_132`, `sf_125_132`, `res_bcs_m40_108`, `res_bcs_m40_120`, `res_bcs_27_108`. Per-unit values are in the transcripts in `stdout.json.gz`.
