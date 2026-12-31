# Record 2026-12-30-step-csn-gate-removed: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 6 candidate(s) on the batch fleet: job `klt-sim-3745d363e78c`, c6i.4xlarge, pool of 8, 133 of 133 decks passed in 283 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `b`: SHA-256 `4a1c8759f506edd1659720e9dd268e311c54899b957f85a10b170cfb446ad12a` (`b.spice`)
- `b_c2s80`: SHA-256 `29f5914e39178fd1038decf20ff27250b6d513a40f7a948d0437ec1712db72b9` (`b_c2s80.spice`)
- `b_hy4`: SHA-256 `30207e04a0d9ab447c3f7c70e1a07fcf05747c87ad6682b72c6eb6e061841485` (`b_hy4.spice`)
- `b_inv2`: SHA-256 `2a0e0423edf6a32ce0bd2203d6d72af4770f390dc1a844f8db708860ef41fd8c` (`b_inv2.spice`)
- `b_inv4`: SHA-256 `1aacff929a164fc3b48d75406dea5ab23b05bc6d1fd46e4563b7fabca101a1f2` (`b_inv4.spice`)
- `b_psw`: SHA-256 `95815aaf141061103e459b0b81c2f380ff7b7b514a44bcaca6886517710267e2` (`b_psw.spice`)

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_m40_108` 0.9008 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `fs_m40_120` 0.9022 V, `fs_125_132` 0.9214 V, `ff_125_132` 0.9274 V, `bcs_125_132` 0.9258 V, `res_bcs_125_132` 0.9126 V, `res_bcs_m40_132` 0.9009 V, `tt_27_132` 0.9022 V, `res_wcs_125_132` 0.9136 V, `sf_125_132` 0.9081 V, `res_bcs_m40_108` 0.9010 V, `res_bcs_m40_120` 0.9009 V, `res_bcs_27_108` 0.9023 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

## Netlists over the probed points

| Netlist | Dip failures | 0.40 V step misses | 3 µs fault misses | Slowest 0.40 V step (µs) | Smallest dip margin (V) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|---:|---:|---:|
| `export` | 0 of 19 | 12 of 19 | 0 of 19 | 36.519 | 0.285 | 0.4003 |
| `b` | 0 of 19 | 6 of 19 | 0 of 19 | 39.067 | 0.282 | 0.4006 |
| `b_c2s80` | 1 of 19 | 6 of 19 | 0 of 19 | 36.084 | -0.540 | 0.4006 |
| `b_hy4` | 0 of 19 | 7 of 19 | 2 of 19 | 40.721 | 0.282 | 0.4006 |
| `b_inv2` | 2 of 19 | 6 of 19 | 0 of 19 | 33.914 | -0.600 | 0.4003 |
| `b_inv4` | 1 of 19 | 6 of 19 | 0 of 19 | 35.769 | -0.540 | 0.4006 |
| `b_psw` | 19 of 19 | 6 of 19 | 0 of 19 | 19.389 | -0.660 | 0.4006 |

Points: `bcs_m40_108`, `tt_27_120`, `wcs_m40_120`, `wcs_m40_132`, `wcs_m40_108`, `ss_m40_120`, `ss_m40_132`, `fs_m40_120`, `fs_125_132`, `ff_125_132`, `bcs_125_132`, `res_bcs_125_132`, `res_bcs_m40_132`, `tt_27_132`, `res_wcs_125_132`, `sf_125_132`, `res_bcs_m40_108`, `res_bcs_m40_120`, `res_bcs_27_108`. Per-unit values are in the transcripts in `stdout.json.gz`.
