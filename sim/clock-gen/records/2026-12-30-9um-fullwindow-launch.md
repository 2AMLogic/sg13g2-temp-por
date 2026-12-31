# Whole-window timing decks for the hot points: eight jobs launched, not collected

Submitted on 2026-12-30 from about 07:41 UTC with `grid.py timing ... --submit-only`
(0.5 ns maximum step, one deck per job). **This record holds no simulation result.**
All eight jobs reported `running` at 07:52 UTC.

`bcs` / 125 °C / 1.32 V brown-out uses the KLU solver control
(`CLOCK_GEN_SOLVER` with `klu` appended), because the standard deck aborts there. The
standard-deck abort stays on record in
[the earlier brown-out record](2026-12-30-9um-brownout-bcs125.md). The other seven use the
standard solver line.

The launcher for `klt-sim-af32c665adeb` was stopped by its local time limit, so its
archived receipt is an error. The job status showed it running afterwards.

| job | directory in the archive | unit |
|---|---|---|
| `klt-sim-264d04eeacde` | `std/fullwindow-brownout/job0` | `fullwindow_brownout_max_ff_125_120` |
| `klt-sim-3705370d397d` | `std/fullwindow-brownout/job1` | `fullwindow_brownout_max_ff_125_132` |
| `klt-sim-26d866b2fdf0` | `std/fullwindow-brownout/job2` | `fullwindow_brownout_max_bcs_125_108` |
| `klt-sim-af32c665adeb` | `std/fullwindow-brownout/job3` | `fullwindow_brownout_max_bcs_125_120` |
| `klt-sim-7f18daee585d` | `std/fullwindow-fast10us/job0` | `fullwindow_fast10us_max_ff_125_132` |
| `klt-sim-9681c167ceae` | `std/fullwindow-fast10us/job1` | `fullwindow_fast10us_max_bcs_125_108` |
| `klt-sim-06023234e717` | `std/fullwindow-fast10us/job2` | `fullwindow_fast10us_max_bcs_125_120` |
| `klt-sim-a417ccb27058` | `klu/fullwindow-brownout/job0` | `fullwindow_brownout_max_bcs_125_132` |

## Collecting

[Requests, deck sources, decks and receipts](2026-12-30-9um-fullwindow-launch.tar.gz)
are archived (bucket fields removed from the receipts). Extract into an empty directory
`OUT`. In each job directory of the table, run:

```sh
klt sim request.json --backend batch --attach JOB_ID -o artifacts --report-out report.json
```

Then, from the repository root, run `python3 sim/clock-gen/grid.py collect OUT/std` and
`python3 sim/clock-gen/grid.py collect OUT/klu`.
