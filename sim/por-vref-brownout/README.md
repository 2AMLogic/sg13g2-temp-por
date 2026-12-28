# por-vref-brownout — brown-out, restart and mismatch benches for `por_vref`

Issue #86. Every result is a characterization against **proposed** spec rows:
no pass or fail, no spec row or bound is claimed, and the section 4 coverage
ladder is not claimed. The DUT is `design/por_vref.spice` as exported; this
bench never edits it.

```
python3 sim/por-vref-brownout/run.py submit sim/por-vref-brownout/_build/OUT [REGEX] [--capacity on-demand] [--tag NAME]
python3 sim/por-vref-brownout/run.py retry   sim/por-vref-brownout/_build/OUT [REGEX] --attempt N [--tag NAME] [--from RECORD] [--again]
python3 sim/por-vref-brownout/run.py record  sim/por-vref-brownout/_build/OUT ID --part waves|mm|mm-point [--from RECORD] [--bisect REPORT]
python3 sim/por-vref-brownout/run.py local   OUT UNIT         # one-unit probe only
```

`--tag` appends `NAME` to each job directory: a second `submit` into the same
OUT (a waveform held back from the first launch) or an attempt rerun whose
earlier job directory is kept does not collide with it. `--bisect` attaches one
`klt sim` report as the fleet-timing probe of the record. `--from RECORD` reads
a committed record's bundle (`records/RECORD/*.json.gz`) as part of the
campaign, so `retry` can pick up the units that record left unfinished and
`record --part mm-point` can complete one point over it; `--again` also reruns,
as a cross-check at the given setting, every unit of the pattern that failed at
a schematic attempt and has since been classified (that is every rerun unit of
an earlier record too, not only the last retry). `--from` refuses a record with
Q3 model experiments (their streams are not replayed) and a fleet job that would
be read twice, and (as `record` does) two passing runs of one unit at one
attempt, whose streams a bundle cannot tell apart. `mm-point` needs reports for
both ramps and `--from` the record that drew the point, against whose unfinished
seeds it counts the recovered ones; it is titled *partial* until all 200 seeds
are classified.

## Units

- **`wave`**: one supply waveform at 1.20 V on the reference alone. The 37
  section 3 waveforms of `sim/harness/supply.py` (`vfall` = 0.90 V for the
  `od` bottoms) plus the ones the catalogue lacks: 0 V dips held 1 µs, 3 µs
  and 100 µs with a 100 ns return, 1 µs and 100 µs with a 0.12 V/µs return,
  10 ms with a 12 V/s return (`added_waveforms()`); and 0.40 V holds of 3 µs
  and 1 ms with a 0.12 V/µs return. Each runs on the `full` circuit at `tt` / `ss` / `ff` and -40 / 27 /
  125 C, and on the `nostartup` copy (every dip and restart, not the plain
  ramps). One deck prints scalars only: the released state 1 µs before the
  fall, the state at the bottom, the end state with every DUT node, the last
  instant `vref` is outside the ±2% full-circuit DC band, its largest and smallest values after
  the recovery, and the largest time step inside and outside the fine window.
  Timed decks first run the full-circuit DC sweep at the same corner and
  temperature. They reset before starting the transient with `uic`. The
  `nostartup` deck removes its startup devices at that reset. The sampled DC
  voltage at 1.20 V centres both the settling band and the end-state check.
- **`dc`**: a separate full-circuit sweep from 1.32 V down for the DC table
  and for classifying endpoints in earlier decks.
- **`mm`**: a mismatch draw under the PDK `*_mismatch` sections. `.options
  seed=<k>` sits on line 2, after the title: line 1 is the title, and a seed
  there is silently ignored. `full` draws k = 1..200 at `tt_mm`, `ss_mm`,
  `ff_mm` and three temperatures on two ramps; `mm_off` is the same deck with
  `mm_ok=0` on every instance (the mismatch-off control) at seeds 1..10;
  `plain` is the same transient under the plain sections.

## Time step

The reference has no comparator edge to resolve, so the fine step is spent
only where something is fast: a dip keeps its section 3 step (a tenth of the
falling edge) from 100 ns before the fall through the bottom hold and the
first 200 µs of the return; a fast ramp keeps its section 3 step over the
ramp and the first 50 µs of the hold. A bottom hold longer than 1 ms (`z-10ms-12Vps`)
keeps the fine step only for its first 100 µs and again around the return, and
runs at the ordinary step in between: at 10 ns over the whole 10 ms hold the deck
did not finish in the 600 s deck timeout in either earlier campaign (22 attempts).
Elsewhere the step is at most 1 µs, or 5 µs on a deck with a 12 V/s segment
(the mismatch `slow100ms` deck uses 20 µs, as the start-up bench does). An
unconnected `PULSE` source schedules each fine window (`harness.supply.tick_source`),
the deck prints the largest step it took in each region, and the record states both.

## Records

`record --part waves` writes the brown-out, restart and partly discharged
restart record; `--part mm` the mismatch record. Both read every job under
OUT (group directories, their numbered slices, and `retry*`), bind each
unit's deck hash to this generator, and refuse to overwrite. Records are
append-only. Attempt 4 (Q3 self-heating disabled) appears in its own section
and bundle file. Requests awaiting results, refused launches and units with
incomplete output are identified separately. `retry --dry-run` writes preview
decks only. Collect the outstanding reports or inspect the refused requests
before resubmitting them. `retry` refuses a campaign whose reported deck hashes
differ from this generator's, before writing or launching anything; the
December 28 archives predate the `nbias` port and cannot be retried with it.

The [correction to the December 28 records](records/2026-12-28-a1-correction.md)
gives the whole-window undershoots and the settling times supported by the
archived scalar measurements. It also corrects the fleet timing comparison.
The [model-range note](records/2026-12-28-a1-extrapolation.md) marks which of
those results put Q1 or Q2 below the model's 0.65 V VBE floor; new records
label them in their tables.

The [second brown-out and restart record](records/2026-12-28-brownout-restart-a2.md)
and its [mismatch record](records/2026-12-28-mismatch-tt-ss-ff-a2.md) are the
first run of the whole grid, on 2026-12-28. The
[correction to those two records](records/2026-12-28-a2-correction.md) lists
which solver attempts are evidenced, the unfinished units, the `nostartup`
counts and the mismatch draws finished at each point; read it with them.

One DC deck (SHA-256 `8c8cfe8c...`) took 41.8 s in the first campaign on
`c6i.4xlarge` on-demand and 0.45 s here on `m6i.4xlarge` Spot, so the two
probes do not isolate the cause. Spot capacity was exhausted for most of the
session, so all but the first seven jobs ran on-demand, which the records'
fleet lines state. Units ran at attempt 0 and aborted ones again at attempt 1,
except 15 brown-out waveforms with no attempt 1 report. The full circuit was
in the correct state before and after every one of the 262 dips that
finished. The `nostartup` copy never started below 125 C, and at FF/125 C it
was already out of band before the fall; neither is a failed restart, and no
failed restart was observed.

Each batch request pins `set num_threads=1` through `options.ngspice_init`, so
deck hashes do not change; the record states the setting. `retry
--missing-timing` also reruns units that have an endpoint but no complete
recovery measurement, and a unit is then read whole from that attempt.

The [third brown-out and restart record](records/2026-12-28-brownout-restart-a3.md)
and its [mismatch record](records/2026-12-28-mismatch-tt-ss-ff-a3.md) are the
whole grid on the exported four-port netlist (`nbias` open, SHA-256
`f756967f...`), run on 2026-12-28 after a fleet probe (the nine DC decks,
0.14 to 0.41 s each on `c7i.4xlarge` Spot, attached to the record). Every job
ran on Spot. Units ran at attempt 0, aborted ones at attempts 1 to 3, and the
15 waveforms no schematic rung finished were tried once more at attempt 4 (Q3
without self-heating, reported apart). 750 of 765 waveform units have a
schematic-model result: the full circuit was correct before and after all 303
finished dips; the `nostartup` copy was correct before and after 58, never
started before 204, was active but out of band before 34, and never ended
wrong after a correct pre-dip state. `fast10us` classified 200 of 200 seeds at
all nine mismatch points; `slow100ms` classified 200 at `ss` (all three
temperatures), `tt` / 125 C and `ff` / 125 C, and 186, 199, 177 and 151 at
`tt` / -40 C, `tt` / 27 C, `ff` / 27 C and `ff` / -40 C; the 87 unfinished
draws are listed with their engine lines. One 39-unit retry job was reclaimed
by Spot at attempt 2 (`batch_job_interrupted`); the record names it and reads
those units from the rerun under `retry2/full-b`.

The [`ff` / -40 C `slow100ms` record](records/2026-12-28-mismatch-ff-m40-slow100ms.md)
completes the one point the a3 mismatch record left short (151 of 200 seeds
classified). Its 49 unfinished draws aborted on Q3's self-heating limiter at
every schematic rung 0 to 3, and at the default step control so did gear
integration, 100 more Newton iterations, looser and tighter `reltol`, `gmin`
and 100x `cshunt` (a fleet probe of 17 variants on two seeds; `gmin=1e-6`
"finished" but left Q1 off, so it is not a setting). Two further schematic
rungs finish them: attempt 5, `trtol=1 itl4=100` at the default tolerances,
finished 41; attempt 6, the tolerances tightened 10- to 1000-fold, finished the
other 8. Both agree on every seed they both finished within 12 nV. The point
now has 200 distinct classified seeds, no seed above 200 drawn, `vref` mean
0.4902 V and sigma 18.25 mV against 0.4902 V and 18.26 mV for the 200-seed
`fast10us` result at the same point. The 49 aborted seeds were not a random
subset (their `fast10us` end voltages average 6.72 mV above the other 151);
including them raises the mean over the other 151 by 1.65 mV on either ramp. No
replacement seeds were drawn. Attempt 6 also reran 100 draws a3 had classified
at attempts 1 to 3 (8, 25 and 67), as a cross-check. The
record is written with `record --part mm-point --from
2026-12-28-mismatch-tt-ss-ff-a3`; the new rungs are numbered after the Q3 model
variant so that the attempts the archived records name keep their meaning.

`_build/` is git-ignored scratch. Run grids on the Spot fleet
(`--wait-for-capacity` is set); `--capacity on-demand` runs outside the Spot
vCPU budget at on-demand rates and is recorded in the record's fleet line.
