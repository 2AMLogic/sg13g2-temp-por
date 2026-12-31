# Record 2026-12-30-sweep-csn-gate-removed: por_reset quasi-static sweep probe (issue #83)

Batch job `klt-sim-7d363bacbd62`, c6i.4xlarge, pool of 8, 72 of 72 decks passed in 109 s. Each deck runs the paired 12 V/s ramp and sweep of campaign's `full` deck with only its `trips` bench (ideal 0.75 V reference, section 1 load). Characterization only: nothing here is graded against a ratified bound.

Netlists `b*` are `cand` (the split-C2 candidate) with CSN returned to the export's device (w=2u, gate nb); the suffix names the further change.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `b`: SHA-256 `4a1c8759f506edd1659720e9dd268e311c54899b957f85a10b170cfb446ad12a` (`b.spice`)
- `b_c2s80`: SHA-256 `29f5914e39178fd1038decf20ff27250b6d513a40f7a948d0437ec1712db72b9` (`b_c2s80.spice`)
- `b_hy4`: SHA-256 `30207e04a0d9ab447c3f7c70e1a07fcf05747c87ad6682b72c6eb6e061841485` (`b_hy4.spice`)
- `b_inv2`: SHA-256 `2a0e0423edf6a32ce0bd2203d6d72af4770f390dc1a844f8db708860ef41fd8c` (`b_inv2.spice`)
- `b_inv4`: SHA-256 `1aacff929a164fc3b48d75406dea5ab23b05bc6d1fd46e4563b7fabca101a1f2` (`b_inv4.spice`)
- `b_psw`: SHA-256 `95815aaf141061103e459b0b81c2f380ff7b7b514a44bcaca6886517710267e2` (`b_psw.spice`)
- `cand`: SHA-256 `d0525c2d22e4d7b93027541fe7fc7015d01819b49c8a28d9f9cc790a53541d88` (`sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38.spice`)

## Netlists over the probed points

| Netlist | Points | Missing | Not one release and one assertion | Hysteresis outside 50-150 mV | Hysteresis min / max (mV) | Largest released current (µA) | Largest peak current (µA) |
|---|---:|---:|---|---|---:|---:|---:|
| `export` | 9 | 0 | 0 | 0 | 62.97 / 87.98 | 12.49 | 534.58 |
| `b` | 9 | 0 | 0 | 0 | 63.08 / 88.00 | 21.58 | 1805.39 |
| `b_c2s80` | 9 | 0 | 0 | 0 | 63.11 / 87.93 | 21.58 | 1804.78 |
| `b_hy4` | 9 | 0 | 0 | 0 | 63.13 / 87.91 | 20.40 | 1805.61 |
| `b_inv2` | 9 | 0 | 0 | 0 | 63.04 / 87.97 | 15.02 | 473.41 |
| `b_inv4` | 9 | 0 | 0 | 0 | 63.10 / 87.95 | 20.26 | 813.96 |
| `b_psw` | 9 | 0 | 0 | 0 | 63.06 / 88.01 | 21.57 | 1716.28 |
| `cand` | 9 | 0 | 3 (ff_125_132, fs_125_120, fs_125_132) | 1 (fs_125_108) | 45.00 / 92.30 | 21.57 | 1725.83 |

Points: `ff_125_108`, `ff_125_120`, `ff_125_132`, `fs_125_108`, `fs_125_120`, `fs_125_132`, `tt_125_120`, `tt_125_132`, `tt_27_120`. Released current is the average 0.5 to 1.5 ms before the downward sweep; peak current is the largest over ramp, hold, sweep and bottom hold. Per-unit values are in `stdout.json.gz`.
