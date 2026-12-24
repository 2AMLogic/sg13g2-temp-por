# DR-0002: The §4 corner matrix in the sim harness, and the removal of its status note

- **Status**: proposed — set to `RATIFIED` in the ratifying pull request's
  head before review is requested, per `CLAUDE.md`. A process record: no
  spec row or bound changes, so it needs the EE review only. The
  ratification act is the EE review recorded on that pull request against
  that head and the merge commit; this line states the status that merges
  with them.
- **Date**: 2026-12-24
- **Decided by**: Builder agent, issue #16
- **Changes**: `sim/harness/corners.py` (the corners `res_bcs`, `res_wcs`,
  `hbt_bcs`, `hbt_wcs` and their `_mm` twins; the sets `spec` and
  `spec_mm`) and [`spec/target-spec.md`](../target-spec.md) §4 (the
  "Harness gap" status note removed; no corner, axis or point count changed)
- **Related**: [issue #16](https://github.com/2AMLogic/sg13g2-temp-por/issues/16)
  (this record is its deliverable),
  [DR-0001](DR-0001-target-spec.md) (the §4 conditions and their
  ratification), [issue #4](https://github.com/2AMLogic/sg13g2-temp-por/issues/4)
  (the T1 tracker), EE finding F4 on PR #7

## 1. Context

Spec §4 tabulates nine process corners, built from the PDK's own corner
files, with each device axis exercised on its own: five MOS corners at
typical passives, resistor and capacitor corners at typical MOS, and
junction corners on their own axis. DR-0001 §6 quotes the `.lib` sections
the pinned PDK ships for them.

EE finding F4 on PR #7, the pull request that added §4, recorded that the
sim harness could select only five of the nine. `sim/harness/corners.py`
registered the all-family `bcs` / `wcs` corners, which skew MOS, HBT,
resistor and capacitor together, and no `res_*` or `hbt_*` corner. §4
therefore carried a "Harness gap" note: a fact about the tooling, not a
condition on the block, stating that no record could yet claim the grid
until the harness matched the table.

This record closes that gap. It is the harness change and the note's
removal. It runs and records no simulation.

## 2. Decision

### 2a. The nine §4 corners are harness corners

`sim/harness/corners.py` registers four single-axis corners beside the five
MOS-named ones, under the names §4's table uses, each with one `.lib`
section per device family:

| Corner | `cornerMOSlv.lib` | `cornerMOShv.lib` | `cornerHBT.lib` | `cornerRES.lib` | `cornerCAP.lib` |
|---|---|---|---|---|---|
| `res_bcs` | `mos_tt` | `mos_tt` | `hbt_typ` | `res_bcs` | `cap_bcs` |
| `res_wcs` | `mos_tt` | `mos_tt` | `hbt_typ` | `res_wcs` | `cap_wcs` |
| `hbt_bcs` | `mos_tt` | `mos_tt` | `hbt_bcs` | `res_typ` | `cap_typ` |
| `hbt_wcs` | `mos_tt` | `mos_tt` | `hbt_wcs` | `res_typ` | `cap_typ` |

§4's table has one MOS column. The harness also reads the high-voltage MOS
library, which the spec does not tabulate; the four corners hold it at
`mos_tt` as the `tt` corner does, so "typical MOS" selects the same sections
in every corner. The table allows no other reading, and DR-0001 §5b keeps
`sg13_hv` devices out of the design, so those models are loaded and not
exercised.

**The set.** `spec` resolves, in §4's table order, to `tt`, `ss`, `ff`,
`sf`, `fs`, `res_bcs`, `res_wcs`, `hbt_bcs`, `hbt_wcs`. `spec_mm` resolves
to their mismatch twins: corners named `<name>_mm` whose sections are the
PDK's `*_mismatch` variants of the same skews. A run or a manifest names
either (`--corners spec`, or `"corners": ["spec"]` in `tb.json`), and the
harness's grid arithmetic at −40, 27 and 125 °C and 1.08, 1.20 and 1.32 V
gives the 81 points of §4.

**Unchanged.** `tt`/`ff`/`ss`/`fs`/`sf`, `bcs`/`wcs`, `tt_stat` and the sets
`mos` (still the default), `sg13g2`, `mos_mm` and `sg13g2_mm` select the
sections they did before. No corner is removed and no existing section tuple
is edited, so existing manifests and records are unaffected, and the
`sg13g2` set keeps the corner labels it shares with
`2AMLogic/sg13g2-bandgap` (`sim/harness/README.md`).

**Alternatives considered.**

- *Redefine `sg13g2`, or `bcs` / `wcs`, to be the §4 grid.* Rejected. It
  would change what existing manifests select and break the sibling pairing
  those names exist for.
- *Compose a corner from per-family arguments* (`--res bcs --hbt typ`).
  Rejected. A named corner is one tuple of sections that a record prints
  beside its result; a corner assembled at the command line is not
  self-describing.

### 2b. The §4 status note is removed

The "Harness gap" paragraph is deleted from §4. It said the harness did not
register the four corners and that no record could yet claim the grid. Both
stop being true when this record merges. Nothing replaces it in the spec:
how to select the grid is harness documentation
(`sim/harness/README.md`), not a condition on the block.

The harness change and the removal land in one pull request on purpose. The
note's sentence is in the present tense, so either order would leave a
commit on `main` where the spec and the harness disagree.

## 3. Classification: a process record

§9 makes a change to "a condition in §1, §3, §4 or §5" a spec change. This
record changes none:

- every corner tuple in the §4 table is unchanged;
- the temperature and supply axes, the 81-point count, the mismatch
  statistics paragraph and the coverage ladder are unchanged;
- the note carried no requirement of its own. That a record against this
  grid use the tabulated corners is the table's condition, which stays; the
  note reported that the tooling did not yet meet it.

A paragraph describing the harness's state is a status note, not a
condition. Under `CLAUDE.md` this is therefore a process record and needs
the EE review only. The technical content for that review is the mapping in
§2a, which can be checked against the §4 table and the PDK's libraries
directly.

## 4. Evidence

**The sections exist in the PDK (P).** Read on 2026-12-24 from the installed
IHP-Open-PDK that `sim/pdk.json` resolves, the `0.3.0` release that
`sim/toolchain.json` pins, under `ihp-sg13g2/libs.tech/ngspice/models/`:
`cornerRES.lib` defines `res_typ`, `res_bcs` and `res_wcs`; `cornerCAP.lib`
`cap_typ`, `cap_bcs` and `cap_wcs`; `cornerHBT.lib` `hbt_typ`, `hbt_bcs`
and `hbt_wcs`; and every one of them has a `_mismatch` twin. This agrees
with the corner-section row of DR-0001 §6, read at the pinned commit. This
record did not repeat DR-0001's hash comparison of the installed files
against that commit. `test_every_section_exists_in_the_installed_pdk`
checks every registered corner against these files on each test run; it
skips, naming the reason, only where no PDK is installed.

**Deck composition is tested at all 81 points.**
`test_spec_grid_decks_select_the_spec_section_table` builds the `spec` and
`spec_mm` grids at −40, 27 and 125 °C and 1.08, 1.20 and 1.32 V, asserts 81
unique points each, and compares every composed deck's five `.lib`
selections, its `.temp` and its supply with a literal transcription of the
§4 table in the test, not with the harness's own corner registry. The
transcription is what makes the test independent of the code it checks:
with a wrong section planted in any one of the four corners it fails at
that corner's nine points, and with a set member dropped or replaced it
fails on membership.

**One deck loads in the simulator (X).** A single operating point of the
`hbt_bcs` deck, composed by the harness, ran once under `ngspice-47` against
the installed PDK: all five sections and the four OSDI modules loaded
without error. It is a load check and not an evidence record. It has no
record id and no harness trail, no block netlist exists, and no number is
taken from it.

**Not done here.** No simulation is run or recorded against the grid. No
`mm_ok` setting, Monte Carlo draw count, or added temperature point is
chosen: row 6's 25 °C point and row 5's interior points belong to the
verification issues of #4.

## 5. Consequences, and what this record does not settle

**Consequences.**

- A record can now claim the §4 grid by naming `spec`, or `spec_mm` for a
  mismatch run, and the harness composes the tabulated sections at all 81
  points. What lifts the removed note's bar is the harness matching the
  table, not the note's deletion.
- `bcs`, `wcs` and the set `sg13g2` remain available and are not §4
  corners. They skew every family together and omit the single-axis
  corners, so a record naming them does not cover the §4 grid.
- The tests show section names and deck composition. That a bench scores
  correctly at the new corners is shown only by that bench's own run.
- No spec row, bound or condition moves. Rows 2–8 stay proposed under
  DR-0001.

**Not settled here.**

- Any result at any point of the grid, and the corner that binds any row.
- The staged coverage of §4's ladder: which points are promoted, and with
  what draws.
- [TBD-1], the sensing-junction mismatch model. A `pnpMPA` device has no
  mismatch term in the PDK (spec §5), so the `*_mismatch` sections of
  `spec_mm` add none for it.
