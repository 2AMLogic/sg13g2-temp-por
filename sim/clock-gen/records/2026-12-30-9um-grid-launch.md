# Fleet launch of the 9 µm counter grid: partial, no grades yet

Submitted on 2026-12-30 from 04:14 UTC with `grid.py submit OUT WAVE --submit-only`
and `--wait-for-capacity 600`, on generator netlist SHA-256
`7d50aeb8b729d33fe0c411dfd72606c22ac9e0f279de3033f877a9c71edc8268`.
The submit profile was present on this host. **This record holds no simulation result.**

| Request | Decks | Job | Outcome at submit |
|---|---:|---|---|
| `fast10us/job0` | 33 | `klt-sim-2c3d78d6dc08` | refused, `batch_no_capacity` |
| `fast10us/job1` | 33 | `klt-sim-4b813638569c` | refused, `batch_concurrency_cap` |
| `fast10us/job2` | 33 | `klt-sim-ab6dcafbda1d` | refused, `batch_concurrency_cap` |
| `brownout/job0` | 25 | `klt-sim-ccbef03966a3` | refused, `batch_no_capacity` |
| `brownout/job1` | 25 | `klt-sim-84a7513b8f11` | **launched** 04:25 UTC; `running` when last checked (04:34) |
| `brownout/job2` | 25 | `klt-sim-5ce6023b068b` | refused, `batch_no_capacity` |
| `brownout/job3` | 24 | `klt-sim-511cf30f90d0` | refused, `batch_concurrency_cap` |

The launched job includes `brownout_max_ff_125_120` and `brownout_max_ff_125_132`.
The other 173 grid decks have not run on the fleet, so both 99-point comparisons remain open.

The launcher also warned that the job's serial upper bound (82620 s) exceeds the
fleet's 3600 s whole-job ceiling. A bound is not a measured run time, but the job
may be stopped before every deck finishes.

A later retry of the hot-corner brown-out points alone (8 decks, including the
resistor and HBT corner variants): job `klt-sim-3963e3752918` did not launch.
It was waiting on `batch_no_capacity` when the session's own wrapper timeout stopped
the client. The job then read `pending` and was withdrawn with `klt sim --cancel`.

## Capacitor size sweep

The sweep between 4.5 and 9 µm was not run. The fleet refused most of the
9 µm grid itself, and a size sweep is a further multi-deck request that the host
rules send to the same fleet. **Nothing here shows that a smaller capacitor fails
to hold.** The 9 µm side remains an unsized first choice.

## Collecting the launched job

[The requests, deck sources, decks and launch reports](2026-12-30-9um-grid-launch.tar.gz)
are archived. Extract into an empty directory `OUT`, then, from `OUT/brownout/job1`:

```sh
klt sim request.json --backend batch --attach klt-sim-84a7513b8f11 -o artifacts --report-out report.json
```

Then, from the repository root, `python3 sim/clock-gen/grid.py collect OUT` and
`grid.py record OUT ID 2026-12-29-grid-99pt`.

## Later: the launched job was collected

`klt-sim-84a7513b8f11` finished (`done`, 2116 s elapsed, not stopped by the ceiling).
All 25 decks were attached and graded. See the
[brown-out record](2026-12-30-9um-brownout-job1.md). The "no grades" statements above
describe the state at launch.
