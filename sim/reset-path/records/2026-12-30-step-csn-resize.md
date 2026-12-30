# Record 2026-12-30-step-csn-resize: por_reset released-to-step probe (issue #83)

Probe of `design/por_reset.spice` and 8 candidate(s) on the batch fleet: job `klt-sim-d05402b6d3a8`, c6i.4xlarge, pool of 8, 171 of 171 decks passed in 354 s. Each deck starts released and runs the 1 µs dip, the 3 µs fault at 0.60 V and four released-to-step holds of 100 µs, with the committed export or a candidate subcircuit. Characterization only: nothing here is graded against a ratified bound, and the full campaign (`run.py`) scores rows 4a to 4c with its own deadlines.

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

## Method

- Each step's time runs from overdrive entry, the crossing of the sample's measured falling trip less 50 mV, interpolated on the generated falling edge, to `RST_N <= 0.20 V`; the deadline column reads the pin 3 µs after that entry, and the next column the highest pin from there to the recovery. The trips are the committed export's campaign values (`bcs_m40_108` 0.9011 V, `tt_27_120` 0.9022 V, `wcs_m40_120` 0.9009 V, `wcs_m40_132` 0.9008 V, `wcs_m40_108` 0.9008 V, `ss_m40_120` 0.9009 V, `ss_m40_132` 0.9009 V, `fs_m40_120` 0.9022 V, `fs_125_132` 0.9214 V, `ff_125_132` 0.9274 V, `bcs_125_132` 0.9258 V, `res_bcs_125_132` 0.9126 V, `res_bcs_m40_132` 0.9009 V, `tt_27_132` 0.9022 V, `res_wcs_125_132` 0.9136 V, `sf_125_132` 0.9081 V, `res_bcs_m40_108` 0.9010 V, `res_bcs_m40_120` 0.9009 V, `res_bcs_27_108` 0.9023 V); a candidate has no trip of its own and is timed with the export's.
- The node table reads the supply, the divider, the comparator's internal nodes, the filter node, the output inverter and the loaded pin at fixed delays after the 0.40 V fall.
- Dip edges are 100 ns (10–90 %); the load is 10 pF and 100 kΩ to the ideal supply; the reference is ideal at 0.75 V. Every traced window, including the dip's whole 10 µs recovery, holds a largest step of 10 ns.

## Netlists over the probed points

| Netlist | Dip failures | 0.40 V step misses | 3 µs fault misses | Slowest 0.40 V step (µs) | Smallest dip margin (V) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|---:|---:|---:|
| `export` | 0 of 19 | 12 of 19 | 0 of 19 | 36.519 | 0.285 | 0.4003 |
| `mix` | 0 of 19 | 0 of 19 | 0 of 19 | 2.713 | 0.281 | 0.0016 |
| `rb` | 0 of 19 | 0 of 19 | 0 of 19 | 2.711 | 0.282 | 0.0016 |
| `rb_c2s80` | 2 of 19 | 0 of 19 | 0 of 19 | 2.589 | -0.600 | 0.0016 |
| `rb_hy4` | 0 of 19 | 1 of 19 | 2 of 19 | 3.101 | 0.282 | 0.3745 |
| `rb_inv4` | 1 of 19 | 0 of 19 | 0 of 19 | 2.483 | -0.540 | 0.0016 |
| `rb_psw1` | 9 of 19 | 0 of 19 | 0 of 19 | 1.990 | -0.660 | 0.0016 |
| `w05` | 0 of 19 | 0 of 19 | 0 of 19 | 2.705 | 0.282 | 0.0016 |
| `w07` | 0 of 19 | 0 of 19 | 0 of 19 | 2.707 | 0.282 | 0.0016 |

Points: `bcs_m40_108`, `tt_27_120`, `wcs_m40_120`, `wcs_m40_132`, `wcs_m40_108`, `ss_m40_120`, `ss_m40_132`, `fs_m40_120`, `fs_125_132`, `ff_125_132`, `bcs_125_132`, `res_bcs_125_132`, `res_bcs_m40_132`, `tt_27_132`, `res_wcs_125_132`, `sf_125_132`, `res_bcs_m40_108`, `res_bcs_m40_120`, `res_bcs_27_108`. Per-unit values are in the transcripts in `stdout.json.gz`.
