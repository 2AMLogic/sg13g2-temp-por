# Second fleet launch of the 9 µm brown-out grid: one job, not collected

Submitted on 2026-12-30 from about 07:00 UTC with `grid.py submit ... --submit-only`.
**This record holds no simulation result.**

Job `klt-sim-d40b7b783057` (25 brown-out decks) launched at 07:04:11 UTC. The decks are
drawn from the 71 brown-out points without a grade. The other submissions of that pass
(the remaining brown-out jobs, all three `fast10us` jobs and the `bcs`/125 °C/1.32 V
whole-window deck) did not launch. The launcher could not read the launch reservations,
a job status or the launch template, while this host's disk was full.

The launcher's serial bound for the job (82620 s) exceeds the 3600 s whole-job ceiling,
so it may stop before every deck finishes.

## Collecting it

[The request, deck sources, decks and receipt](2026-12-30-9um-brownout-second-launch.tar.gz)
are archived. Extract into an empty directory `OUT`, then, from `OUT/brownout/job1`:

```sh
klt sim request.json --backend batch --attach klt-sim-d40b7b783057 -o artifacts --report-out report.json
```

Then, from the repository root, `python3 sim/clock-gen/grid.py collect OUT`.
