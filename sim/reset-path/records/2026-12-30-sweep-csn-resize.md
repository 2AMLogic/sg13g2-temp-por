# Record 2026-12-30-sweep-csn-resize: por_reset quasi-static sweep probe (issue #83)

Batch job `klt-sim-cb07f26667e6`, c7i.4xlarge, pool of 8, 81 of 81 decks passed in 102 s. Each deck runs the paired 12 V/s ramp and sweep of campaign's `full` deck with only its `trips` bench (ideal 0.75 V reference, section 1 load). Characterization only: nothing here is graded against a ratified bound.

`w07`/`w05` narrow the split-C2 candidate's oa-gated CSN to 0.7/0.5 µm; `mix` splits it between oa and nb; `rb*` lengthen XRB2 to 1530 µm, alone or with one more change.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `mix`: SHA-256 `46a8926b59231257ec3ecdad8724ce6ecdeaf781af794cac068b15ec94306905` (`mix.spice`)
- `rb`: SHA-256 `3b8730c4f2530cc0eee66bbcb6bcb967383922c1ffa592dc4905120be6e389e0` (`rb.spice`)
- `rb_c2s80`: SHA-256 `3ead7bd383f310566e98beda16da13e7049d8acfd00eef507c41ca05b151bf49` (`rb_c2s80.spice`)
- `rb_hy4`: SHA-256 `5b0d4fe4bd372d4dbd18027aa48d985e24a6d81039981896aa5c360c9739f659` (`rb_hy4.spice`)
- `rb_inv4`: SHA-256 `1651b44357b15d31277f98bb065268edc0485b6089849b4e156040efa75018c4` (`rb_inv4.spice`)
- `rb_psw1`: SHA-256 `49c4d1989ffcbf8b82a021e7d9ea0a2cc8ce072b7d04dac545a85b9d0c96c927` (`rb_psw1.spice`)
- `w05`: SHA-256 `b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f` (`w05.spice`)
- `w07`: SHA-256 `2823a8d3935be03830668bfe36487f8ef70bc10a1f985dabfbd918b15e4fc704` (`w07.spice`)

## Netlists over the probed points

| Netlist | Points | Missing | Not one release and one assertion | Hysteresis outside 50-150 mV | Hysteresis min / max (mV) | Largest released current (µA) | Largest peak current (µA) |
|---|---:|---:|---|---|---:|---:|---:|
| `export` | 9 | 0 | 0 | 0 | 62.97 / 87.98 | 12.49 | 534.58 |
| `mix` | 9 | 0 | 0 | 0 | 55.08 / 88.65 | 21.57 | 1544.57 |
| `rb` | 9 | 0 | 4 (ff_125_132, fs_125_108, fs_125_120, fs_125_132) | 0 | 55.02 / 98.80 | 21.55 | 1725.75 |
| `rb_c2s80` | 9 | 0 | 5 (ff_125_120, ff_125_132, fs_125_108, fs_125_120, fs_125_132) | 0 | 55.02 / 98.83 | 21.55 | 1725.84 |
| `rb_hy4` | 9 | 0 | 0 | 3 (fs_125_108, fs_125_120, fs_125_132) | 48.96 / 98.70 | 20.38 | 1392.47 |
| `rb_inv4` | 9 | 0 | 3 (ff_125_132, fs_125_108, fs_125_120) | 1 (fs_125_132) | 49.07 / 98.77 | 20.24 | 1036.45 |
| `rb_psw1` | 9 | 0 | 3 (fs_125_108, fs_125_120, fs_125_132) | 0 | 55.02 / 98.85 | 21.55 | 1618.20 |
| `w05` | 9 | 0 | 0 | 0 | 57.69 / 87.00 | 21.57 | 1742.68 |
| `w07` | 9 | 0 | 0 | 0 | 54.04 / 88.64 | 21.57 | 1404.34 |

Points: `ff_125_108`, `ff_125_120`, `ff_125_132`, `fs_125_108`, `fs_125_120`, `fs_125_132`, `tt_125_120`, `tt_125_132`, `tt_27_120`. Released current is the average 0.5 to 1.5 ms before the downward sweep; peak current is the largest over ramp, hold, sweep and bottom hold. Per-unit values are in `stdout.json.gz`.
