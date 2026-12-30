# Record 2026-12-30-step-low-rf: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 17 candidate(s) on the batch fleet: job `klt-sim-2c34c3b25e9d`, c7i.4xlarge, pool of 8, 342 of 342 decks passed in 534 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

Follows 2026-12-30-step-all-points, whose k_rf600_c2_54 failed the dip at three res_bcs points. It probes RF 450-600 µm with C2 plate sides 52-66 µm and CF sides 38, 45 and 52 µm at the binding points, and supersedes nothing.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `rf450_c2_56_cf45`: SHA-256 `acaf4b839b344f89adb4d52bbfd22c3005efdea4bbc21ade1ba4e94b93afe735` (`rf450_c2_56_cf45.spice`)
- `rf450_c2_60_cf45`: SHA-256 `9d44b6778770be6a23b95aa4d5144db19a2218a0131946d5ff25e53adede127c` (`rf450_c2_60_cf45.spice`)
- `rf450_c2_66_cf45`: SHA-256 `6db92182e9fbdd1dccc5ec70e6e56572b7f8d90da3bb769337237c31ab1fa1c0` (`rf450_c2_66_cf45.spice`)
- `rf450_c2_66_cf52`: SHA-256 `026a475a786e476b28a0c3e069a337c05d27a889f5b0d766fe9fd3296da88e37` (`rf450_c2_66_cf52.spice`)
- `rf500_c2_52_cf38`: SHA-256 `cf3ee3a537cd816695272301fda603ccad5df5da02275deb814cb787fe8f112c` (`rf500_c2_52_cf38.spice`)
- `rf500_c2_56_cf45`: SHA-256 `488c5a0c7726a78bab1cc6b4dad747359ad363d32eac70d0067953ba2e22f668` (`rf500_c2_56_cf45.spice`)
- `rf500_c2_58_cf38`: SHA-256 `2d2122b55fb864f45fc267c6c46302d4cd8529e4242a9389058ca5ec11d69a5b` (`rf500_c2_58_cf38.spice`)
- `rf500_c2_60_cf45`: SHA-256 `e421d5ffa7728638eeb8bce51396253aa29e6117abf265dac6bb7d75bb9334c6` (`rf500_c2_60_cf45.spice`)
- `rf500_c2_62_cf52`: SHA-256 `5099e2cf4ef42c0ff76e1a39ae279072bc52d0d28871fa1d32eeeb3d4778fc18` (`rf500_c2_62_cf52.spice`)
- `rf500_c2_66_cf45`: SHA-256 `fb558c9f83f5a0878a66bd0d16829f19bbf8e2a88a96f6ab5d9971ae3377c875` (`rf500_c2_66_cf45.spice`)
- `rf550_c2_52_cf38`: SHA-256 `e7f0bfb5e9ede33cd93721e7f79ea71c83f597e0673ec07073c40ed281a14b51` (`rf550_c2_52_cf38.spice`)
- `rf550_c2_56_cf45`: SHA-256 `495312b1bda5dda83be96c169fbe6ce7dfb3dd2a1571d2e8731a33c4f9d2e247` (`rf550_c2_56_cf45.spice`)
- `rf550_c2_58_cf38`: SHA-256 `9570a64c6a6663fd6469f22f1b404c30a33122a1d796a416c97ce9bf976091ad` (`rf550_c2_58_cf38.spice`)
- `rf550_c2_60_cf45`: SHA-256 `95ab08358c756df8b0f6886140fccd2af5e399b01d0c3cf7249ddff0670590db` (`rf550_c2_60_cf45.spice`)
- `rf550_c2_66_cf45`: SHA-256 `8b46aa537f3a0d7dd128b7d3e31704320ff2e39551f58f63628309749fc3bebf` (`rf550_c2_66_cf45.spice`)
- `rf600_c2_52_cf38`: SHA-256 `5570ec61686ecc0fd076d4e6aa5533f8389c70beb5c817add651b2d39d860aa4` (`rf600_c2_52_cf38.spice`)
- `rf600_c2_58_cf38`: SHA-256 `02d67bd12d3ab0409907f86875ca3cdbf92bd8b87eddd79ef8607ec78651a84e` (`rf600_c2_58_cf38.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_m40_108` 0.9008 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `fs_m40_120` 0.9022 V, `fs_125_132` 0.9214 V, `ff_125_132` 0.9274 V, `bcs_125_132` 0.9258 V, `res_bcs_125_132` 0.9126 V, `res_bcs_m40_132` 0.9009 V, `tt_27_132` 0.9022 V, `res_wcs_125_132` 0.9136 V, `sf_125_132` 0.9081 V, `res_bcs_m40_108` 0.9010 V, `res_bcs_m40_120` 0.9009 V, `res_bcs_27_108` 0.9023 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

## Netlists over the probed points

| Netlist | Dip failures | 0.40 V step misses | 3 µs fault misses | Slowest 0.40 V step (µs) | Smallest dip margin (V) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|---:|---:|---:|
| `export` | 0 of 19 | 12 of 19 | 0 of 19 | 36.519 | 0.285 | 0.4003 |
| `rf450_c2_56_cf45` | 11 of 19 | 0 of 19 | 0 of 19 | 2.448 | -0.660 | 0.0016 |
| `rf450_c2_60_cf45` | 11 of 19 | 0 of 19 | 0 of 19 | 2.507 | -0.660 | 0.0016 |
| `rf450_c2_66_cf45` | 6 of 19 | 0 of 19 | 0 of 19 | 2.592 | -0.660 | 0.0016 |
| `rf450_c2_66_cf52` | 4 of 19 | 0 of 19 | 0 of 19 | 2.919 | -0.600 | 0.0033 |
| `rf500_c2_52_cf38` | 15 of 19 | 0 of 19 | 0 of 19 | 2.254 | -0.660 | 0.0016 |
| `rf500_c2_56_cf45` | 7 of 19 | 0 of 19 | 0 of 19 | 2.637 | -0.660 | 0.0016 |
| `rf500_c2_58_cf38` | 12 of 19 | 0 of 19 | 0 of 19 | 2.337 | -0.660 | 0.0016 |
| `rf500_c2_60_cf45` | 6 of 19 | 0 of 19 | 0 of 19 | 2.714 | -0.660 | 0.0016 |
| `rf500_c2_62_cf52` | 1 of 19 | 3 of 19 | 0 of 19 | 3.122 | -0.540 | 0.3946 |
| `rf500_c2_66_cf45` | 5 of 19 | 0 of 19 | 0 of 19 | 2.794 | -0.660 | 0.0016 |
| `rf550_c2_52_cf38` | 11 of 19 | 0 of 19 | 0 of 19 | 2.416 | -0.660 | 0.0016 |
| `rf550_c2_56_cf45` | 5 of 19 | 0 of 19 | 0 of 19 | 2.824 | -0.660 | 0.0016 |
| `rf550_c2_58_cf38` | 8 of 19 | 0 of 19 | 0 of 19 | 2.495 | -0.660 | 0.0016 |
| `rf550_c2_60_cf45` | 4 of 19 | 0 of 19 | 0 of 19 | 2.918 | -0.600 | 0.0034 |
| `rf550_c2_66_cf45` | 1 of 19 | 0 of 19 | 0 of 19 | 2.989 | -0.540 | 0.1667 |
| `rf600_c2_52_cf38` | 6 of 19 | 0 of 19 | 0 of 19 | 2.578 | -0.660 | 0.0016 |
| `rf600_c2_58_cf38` | 6 of 19 | 0 of 19 | 0 of 19 | 2.649 | -0.660 | 0.0016 |

Points: `bcs_m40_108`, `tt_27_120`, `wcs_m40_120`, `wcs_m40_132`, `wcs_m40_108`, `ss_m40_120`, `ss_m40_132`, `fs_m40_120`, `fs_125_132`, `ff_125_132`, `bcs_125_132`, `res_bcs_125_132`, `res_bcs_m40_132`, `tt_27_132`, `res_wcs_125_132`, `sf_125_132`, `res_bcs_m40_108`, `res_bcs_m40_120`, `res_bcs_27_108`. Per-unit values are in the transcripts in `stdout.json.gz`.
