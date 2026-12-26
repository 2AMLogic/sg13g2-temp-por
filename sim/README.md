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
| `temp-core/` | PTAT/CTAT temperature, startup and inserted-offset benches for `design/ptat_ctat_core` (issue #26); run through `klt sim`, see `run.py` |
| `reset-path/` | Trip, dip, fault, 0.4 V and negative-control benches for `design/por_reset` (issue #25) with an ideal reference; run through `klt sim`, see `run.py` |
| `smoke-*/` | The four smoke testbenches (slow ramp, fast ramp, brown-out dip-and-recover, PTAT transfer) |

```
python3 -m harness.cli list
python3 -m harness.cli smoke                      # from sim/; SKIPs without a PDK or ngspice
python3 -m unittest discover -s sim/harness/tests  # from the repo root; hermetic
```

Records (`<slug>/records/`), evidence bundles (`<slug>/corners/`) and
netlist snapshots are append-only evidence; the only records against
a design so far are `por-vref-startup/records/`, `temp-core/records/` and
`reset-path/records/`. Scratch workspaces (`<slug>/_build/`,
`<slug>/_selftest/`) are git-ignored and never evidence.

For reset-path batch submissions, each job reserves 120 s for startup and
allows 1500 s per wave of up to eight decks. The sim fleet's 3600 s ceiling
fits two waves, or 16 decks. `submit` splits larger groups automatically.
`--units-per-job N` can request smaller slices, and `KLT_BATCH_MAX_JOB_SECONDS`
can lower the time budget. The archived `klt` reports also give a conservative
serial bound that adds all deck timeouts together.

When recording a partial reset-path campaign, pass a nonblank
`--subset-reason` to `sim/reset-path/run.py record`. This includes a campaign
with a fleet refusal and no completed units. Use the output directory of the
local or batch run so the recorder can find its reports or refusal logs.

The reset-path dip decks use ngspice's XSPICE `triangle` model to schedule
10 ns steps or finer across 100 ns edges and their holds. On the 12 V/s
return from 0.4 V, the limit is 200 ns through 100 ns after the return ends.
That is about one eighth of the nominal 1.52 µs deglitch discharge time
constant. The record gives the largest measured step for the falling edge
and hold and for the return separately. The return step bounds the timing
uncertainty of observed crossings and can miss excursions shorter than a
sample interval.

tools/ carries repo-level checks that CI runs on every push and pull request — `python3 sim/tools/repo_hygiene.py` keeps tracked files free of unfilled scaffold FILL placeholders, the flow's JSON parseable, and the README status fence on the five-rung ladder — and tests/ carries their unit tests: `python3 -m unittest discover -s sim/tests -t sim/tests`. Both are standard library only.
