# por-supply — spec §3 ramps and dips, checks P1–P4

Every result from this bench is a result **against a proposed target**
(`limits.json`), not a ratified pass or fail. The DUT here is the behavioral
`sim/decks/ideal_por_ptat.spice`: it exercises the bench and is no evidence
about a design.

```
python3 sim/por-supply/run.py submit sim/por-supply/_build/all     # klt sim --batch-set, 10 units a job
python3 sim/por-supply/run.py grade  sim/por-supply/_build/all     # P1-P4, results.json
```

`submit` and `grade` take a regular expression over unit names
(`<waveform>@<corner supply>`). Never run a set of units locally; `local` runs
exactly one. Both leave out the long units (below) unless `--long` is given.
Each artifact is named after the hash of its deck, so a waveform simulated with
other parameters, trips or stimulus is not graded.

`_build/` is git-ignored scratch. To record a run as evidence, copy its
`results.json` (deck parameters, sample trips, verdicts) to a new directory
`sim/por-supply/corners/<run-id>/` and commit it.

## Waveforms (`sim/harness/supply.py`)

| IDs | §3 waveform |
|---|---|
| `W-slow` … `W-fast` | the five ramps with a 2 ms hold |
| `qs-sweep` | row 3: `W-slow` up, 12 V/s down to 0.4 V |
| `4a-100ns`, `4a-10ns`, `4a-1ns` | rectangular immunity; `4a-1ns` is reported, not scored |
| `4b-{od,0p60}-{3us,100us}` | rectangular fault; `od` is the falling trip − 50 mV |
| `rr-{0p60,od,0p30}-{1us,3us,100us}-{12Vps,0p12Vpus}` | ramp recovery |
| `4c-cold-<ramp>`, `4c-step` | valid-low load |

Dips start from a `W-100us` power-up and a 2 ms hold. Edge times are 10–90 %.

The fine step (a tenth of the falling-edge time) holds only inside the dip
window, set by an unconnected `PULSE` source whose corners ngspice must step
on. A 12 V/s return stretches that window to tens of milliseconds, so those
units (`*-12Vps`, `4c-step`) produce about 2.5 × 10⁷ samples and 300 MB each.
These are the long units: time and size them before passing `--long` across a
PVT grid.

## Checks (`sim/harness/por_checks.py`)

The checks take the simulated `vdd` and `rst_n` and the **sample's** rising and
falling trips. A dip is classified from what the supply did, not from the
waveform's name. P4 takes named bias currents, `ptat` and `ctat`; without them
it reports `NOT_EVALUATED`. A trace too coarse or too short to decide a check
gives `UNRESOLVED`, as does
one that misses either boundary of the dip window. Non-finite samples, or time
that is not strictly increasing, give `ERROR`; `grade` records that unit and
goes on to the next.

For a design, replace `circuit()` in `run.py` with the models and DUT instance,
and pass each die's measured trips and bias operating points.

## Not covered yet

- The released-high check with the pull-up removed (spec row 4).
- P4's −40 °C startup and +125 °C reference report, which need a design.
- Temperature, process and mismatch coverage (spec §4).
