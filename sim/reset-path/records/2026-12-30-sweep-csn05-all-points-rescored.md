# Record 2026-12-30-sweep-csn05-all-points-rescored: rescoring of 2026-12-30-sweep-csn05-all-points (issue #83)

Supersedes the table of [2026-12-30-sweep-csn05-all-points](2026-12-30-sweep-csn05-all-points.md). That table subtracted the falling trip from the comparator's upward sweep crossing and graded the single number. The campaign pairs the falling trip with the bisected loaded-pin rising trip and grades the whole interval; this table applies the campaign's scorers (`sweep_probe.scores`) to the same transcripts. No new simulation.

Transcripts: `2026-12-30-sweep-csn05-all-points/stdout.json.gz`, SHA-256 `793c34b0d1bf2e9ad5d444b2e32e3c802ef9ec7d36cf59cbdc9475d68277d92b`. Limitation: their completion lines carry the unit key only and the report has no stdout digest, so nothing in the bundle proves that each transcript came from the deck whose digest the report lists. A rerun with the current probe would bind them.

## Netlists

- `export`: SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b` (`design/por_reset.spice`)
- `w05`: SHA-256 `b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f` (`sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38_csn05.spice`)

## Netlists over the 99 probed points

| Netlist | Points | Missing | Not one release and one assertion | Release and assertion unscored | Hysteresis outside 50-150 mV | Hysteresis inconclusive or unmeasured | Hysteresis midpoint min / max (mV) | Largest released current (µA) | Largest peak current (µA) |
|---|---:|---:|---|---|---|---|---:|---:|---:|
| `export` | 99 | 0 | 0 | 0 | 0 | 0 | 62.25 / 88.87 | 13.20 | 644.58 |
| `w05` | 99 | 0 | 0 | 0 | 0 | 0 | 57.40 / 92.77 | 22.14 | 1806.80 |

Points: as in the superseded record. An inconclusive hysteresis interval straddles a limit; a point without one release and one assertion has no falling trip and so no hysteresis. Characterization only: nothing here is graded against a ratified bound.
