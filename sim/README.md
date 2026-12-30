# sim

Testbenches and PVT corner results (ngspice) for the IHP SG13G2
temperature-sensor + POR block. Everything runs through `harness/` (the
generic sim-harness-core, extended in place for this block -- see
`harness/README.md`, section "SG13G2 layer").

| Path | What |
|---|---|
| `harness/` | Deck composition, PVT grid, evidence records; `graders.py` (waveform graders), `smoke.py` (ideal-deck smoke run), `tests/` (hermetic unit tests) |
| `pdk.json` | IHP-Open-PDK wiring: variant, per-family corner libraries, OSDI modules |
| `toolchain.json` | Pins: PDK `0.3.0`, ngspice >= 46, Python 3.10 |
| `limits.json` | Grader limits -- **placeholders** until issue #1's spec is ratified |
| `decks/ideal_por_ptat.spice` | Ideal behavioral stand-in used by the smoke run only |
| `por-vref-startup/` | Startup, negative-control and DC benches for `design/por_vref` (issue #24); run through `klt sim` on the batch fleet, see `run.py` |
| `por-vref-brownout/` | Brown-out, restart and mismatch benches for `design/por_vref` (issue #86): the section 3 waveforms plus 0 V dips and partly discharged restarts on the reference alone, the `nostartup` copy, and 200 seeded `*_mismatch` draws at `tt` / `ss` / `ff`; run through `klt sim`, see `run.py` |
| `temp-core/` | PTAT/CTAT temperature, startup and inserted-offset benches for `design/ptat_ctat_core` with `design/por_vref` supplying its bias (issues #26, #85); `first-cut/` freezes the `a72ccdf` core and `breakdown.py` its 1.08 V error breakdown; run through `klt sim`, see `run.py` |
| `clock-gen/` | bench of `design/clock_gen` at `tt` (issues #97, #88): a loaded generator on the 10 us ramp, the 100 ms ramp and a brown-out dip, counted period by period over 1 ms steady windows at two steps, with startup, handover overlap and dead time; run through `klt sim`, see `run.py` |
| `reset-path/` | Trip, dip, fault, 0.4 V and negative-control benches for `design/por_reset` (issue #25) with an ideal reference; run through `klt sim`, see `run.py` |
| `smoke-*/` | The two smoke testbenches (slow ramp, PTAT transfer) |

```
python3 -m harness.cli list
python3 -m harness.cli smoke                      # from sim/; SKIPs without a PDK or ngspice
python3 -m unittest discover -s sim/harness/tests  # from the repo root; hermetic
```

Records (`<slug>/records/`), evidence bundles (`<slug>/corners/`) and
netlist snapshots are append-only evidence; the only records against
a design so far are `por-vref-startup/records/`, `por-vref-brownout/records/`,
`temp-core/records/`, `reset-path/records/` and `clock-gen/records/`. Scratch workspaces (`<slug>/_build/`,
`<slug>/_selftest/`) are git-ignored and never evidence.

Each reset-path batch job reserves 120 s for startup and allows 3300 s per
deck. The 3600 s fleet ceiling fits one wave of up to eight decks in parallel
(3420 s including startup). `submit` splits larger groups automatically.
`--units-per-job N` can request smaller slices, and `KLT_BATCH_MAX_JOB_SECONDS`
can lower the time budget. Below 3420 s, batch submission refuses the job.
The archived `klt` reports also give a conservative serial bound that adds
all deck timeouts together.

The first cut's filter budget is `python3 sim/reset-path/budget.py`
(`--corner-summary` for one row per corner): per point, the comparator pulse
the filter must outlast, read from the filter node's minimum in the 1 µs dip,
the comparator and loaded output time from the `nocap` control, and the
single-pole time constant range that would satisfy rows 4a and 4b. Deglitch
candidates are compared with `python3 sim/reset-path/compare.py submit OUT ID`
and `record OUT ID`. The five original candidates run at TT and the four
limiting points. `combined` (the original #83 filter with the #82 comparator)
and `export` (the schematic netlist in `design/por_reset.spice`) also run
`tt` and `res_wcs` at −40 °C and 1.20 V. To repeat the
[cold comparison](reset-path/records/2026-12-28-cold-start.md) locally with
the pinned PDK and ngspice, use a fresh ID and a scratch output directory:

```sh
python3 sim/reset-path/compare.py submit OUT ID --only combined,export --local
python3 sim/reset-path/compare.py record OUT ID
```

The comparison benches omit the 10 ns return. Each distinct requested unit
and each verified point borrowed from another record contributes six checks
to the rows 4a–4c tally. Retries count once. A missing report or a failed
unit contributes six **No run** entries unless a verified run supplies that
unit. The archive lists the expected IDs in `expected.json.gz`.

`python3 sim/reset-path/waveforms.py OUT RECORD_ID` runs `dip_probe.py`'s deck
locally for the earlier export and the current one (the cold `wcs` step from
1.08 V and the dip at 1.32 V) and records their comparator, filter and pin
waveforms.

When recording a partial reset-path campaign, pass a nonblank
`--subset-reason` to `sim/reset-path/run.py record`. This includes a campaign
with a fleet refusal and no completed units. Use the output directory of the
local or batch run so the recorder can find its reports or refusal logs.

`python3 sim/reset-path/comparator_probe.py CORNER TEMP [VDD] [OUT]` is a
one-corner local DC probe of the reset comparator (issue #82): it drives
`vsense` from a source in place of the divider and prints the level at which
`cmp_b` switches beside the level at which the pair's branch currents are
equal, with the device operating points at the decision. A debug probe, never
a grid; its measurements are quoted in `design/por_reset-sizing.md`.

`python3 sim/reset-path/width_probe.py OUT [RECORD_ID]` is a one-corner local
operating-point probe of the output PMOS current against finger width at a 0.4 V
and a 1.2 V rail; with `RECORD_ID` it appends the table under `records/`. It
needs `PDK_ROOT` set.

`python3 sim/reset-path/sweep_probe.py submit OUT/ID --netlist NAME=FILE ...`
covers what the step probe does not: each deck is the campaign's `full` deck
with only its `trips` bench, so it grades one release and one assertion on the
12 V/s sweep, paired hysteresis and supply current. `table OUT/ID` prints one
row per netlist and `record OUT/ID` appends it under `records/`. The default
points are the 125 °C ones where the split-C2 candidate regressed;
`--binding` and `--all` select the step probe's sets. Pass the same
`--netlist` and point options to all three commands.

`python3 sim/reset-path/step_probe.py submit OUT/ID [--netlist NAME=FILE ...]`
sends one small deck per point to the batch fleet (about ten seconds each on
a `c7i.4xlarge`): the 1 µs dip, the 3 µs fault at 0.60 V and four
released-to-step holds of 100 µs, to 0.40, 0.45, 0.50 and 0.55 V, with the
comparator, filter and output nodes read through the 0.40 V step. It reads
the committed export and, with `--netlist`, each named candidate subcircuit
beside it; `summary OUT/ID` prints the tables and `record OUT/ID` appends
them under `records/` with the transcripts and the probed netlists, after
checking each deck's digest and transcript against the report. Each step is
timed with the point's measured falling trip.
`--wide` probes the 1.08 V slow-corner and 1.32 V dip set (`WIDE_POINTS`) instead;
pass it to all three commands. `--all` probes the points of all 99 `full`
campaign units the same way. The
full campaign scores rows 4a to 4c; the probe locates the lowest step that
still supports valid low and shows why a point misses.

`--binding` probes the sixteen `--wide` points and the three `res_bcs` points
where a candidate that passed those sixteen failed the dip. `table OUT/ID
--netlist NAME=FILE ...` prints one row per netlist over the chosen points, and
`record --compact` records that table in place of a block per unit.

`python3 sim/reset-path/grid.py [--dut SHA]` merges the latest verified
result of every `full` unit from all records measured on one export and
prints the counts against the proposed rows, the released reset-path current range
and count above 10 µA, the per-corner grids of 4a to 4d
with the deadline misses in bold, the smallest signed margins with their
units, and every miss, unscored result and missing run. Scoring is
`record.py`'s: a fault bottom that stays above the overdrive level is
unscored.

A record's campaign coverage comes from
`python3 sim/reset-path/differences.py RECORD_ID [EARLIER_ID ...]`. It lists
the 12 V/s return per unit, changes in proposed-target verdicts, and the
largest movements before the return. The optional `EARLIER_ID` arguments
select the comparison records in commit order. By default, the tool compares
against the three fleet records whose decks predate the 10 ns return.

Coverage totals automatically include existing campaign bundles with the
same recorded DUT SHA-256. Use `--prior-coverage` to limit a replay to the
comparison records and the named bundles. This command reproduces the first
December 27 record's historical total of 45 units, including 23 from earlier
records.

```sh
python3 sim/reset-path/differences.py 2026-12-27-return-sf-res-bcs-wcs \
  --prior-coverage 2026-12-26-fine-return-tt \
  2026-12-26-fine-return-bcs-wcs 2026-12-26-fine-return-ff-fs-tt \
  2026-12-26-return-hbt-bcs-wcs
```

Slices submitted one at a time with `klt sim --submit-only --wait-for-capacity 600`
and collected with `klt sim <request> --backend batch --attach <job-id>
-o <out>/<group>/<NN>/artifacts --report-out <out>/<group>/<NN>/report.json`
are recorded the same way; a slice the fleet refused is listed with its
units and diagnostic. Keep the requests and job ids outside a worktree.

The reset-path dip decks use ngspice's XSPICE `triangle` model to schedule
10 ns steps or finer across 100 ns edges and their holds, and across the
whole 12 V/s return from 0.4 V to 100 ns after it ends, the section 3 dip
window. That return is about 6.7 million points per unit and runs for about
40 minutes on a dispatch worker, so the deck timeout is 3300 s. The return's
crossing has its own trip bracket: the deck replays the dips through the
0.4 V hold and then rises at 12 V/s to a search level, through sixteen
halvings (10.7 µV, 0.9 µs at 12 V/s); the other searches keep eight. The
record gives the largest measured step for each window. It bounds the timing
uncertainty of observed crossings and can miss excursions shorter than a
sample interval.

tools/ carries repo-level checks that CI runs on every push and pull request — `python3 sim/tools/repo_hygiene.py` keeps tracked files free of unfilled scaffold FILL placeholders, the flow's JSON parseable, and the README status fence on the five-rung ladder — and tests/ carries their unit tests: `python3 -m unittest discover -s sim/tests -t sim/tests`. Both are standard library only.

The clock-gen bench saves the whole transient as an ngspice binary raw
file and grades the steady windows in Python. It bounds the sample spacing
and interpolates state transitions at the two hysteresis thresholds. The
last 20 us of every steady window carries a breakpoint every 0.5 ns (0.25 ns
at the half step) by an isolated PULSE tick that touches neither the DUT
nor its supply, which is what resolves the handover overlap and dead time
at VDD/2. The grader requires a resolved measurement of p1 → p2, p2 → p3,
and p3 → p1 in each steady window. A clock is idle after more than two
nominal periods without a rising crossing (5 µs for the oscillator, 10 µs
for chop). An idle interval fails the steady window and moves the
startup or recovery search past the pause. To report a time, the search
must find a run of at least three consecutive full chop periods in phase
order (one full phase cycle). Every full period from the start of that run
must count in phase order, and both clocks must remain active through the
next dip or the end of the run.

`python3 sim/clock-gen/run.py submit OUT [REGEX]` reserves a fresh campaign
directory, runs the decks through `klt sim` with `--wait-for-capacity 600`
by default, and grades the results into `OUT/<uid>/latest`. Pass `--local`
for the local backend. Local runs save the launch-time version from
`$PDK_ROOT/ihp-sg13g2/.fetched-version` and the SHA-256 of each OSDI model
the deck loads. The same PDK release can have different compiled models. `collect OUT`
grades that report again, `check OUT` regrades the latest attempt of each
unit and exits with a failure status if any unit fails, `record OUT ID`
appends `records/ID*`, and `local OUT WAVE STEP` runs one deck here.

For a clock grid that will outlive the submitting session, use a persistent
output directory and run `python3 sim/clock-gen/grid.py submit OUT WAVE --submit-only`.
The same flag works with `timing` for the hot-corner whole-window decks.
Each successful launch saves its job ID in `OUT/*/job*/receipt.json`.
Keep the campaign directory with its original requests, decks and source hashes.
After a job finishes, attach from that job's directory to retrieve its results.

```sh
job_id=$(jq -er 'select(.status == "submitted") | .job_id' receipt.json) &&
  klt sim request.json --backend batch --attach "$job_id" -o artifacts --report-out report.json
```

After retrieving the reports, run `python3 sim/clock-gen/grid.py collect OUT`
from the repository root, then `grid.py record OUT ID 2026-12-29-grid-99pt`
using the same script path. Check each launch's exit code and stderr log. A
capacity refusal or missing submit profile leaves that job without grades.

`python3 sim/clock-gen/slowramp.py long OUT UID BUDGET_S` runs one of the
100 ms ramp's solver-variant units (or its `fast10us` control) here with its
own wall-time budget, sampling its progress while it runs; `long-record OUT
ID` records the `tight` slow-ramp attempt beside its two controls (issue #84).
A unit killed at its budget is not a completion.
