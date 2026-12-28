# Record 2026-12-28-tt-chop-sweep: ptat_ctat_core at half, nominal and twice the chop frequency

> **PARTIAL RECORD: 1 of 9 units have results.** `n/a` means no result (not run, or the run did not finish), not a measured failure. Units without a result are listed below.

## Why this record is partial

- **Two batch submissions were refused for fleet capacity before the third
  launched**: `klt-sim-51866bef2870` (`batch_no_capacity`, "capacity wait
  budget of 600s exhausted after 5 launch attempt(s)") and
  `klt-sim-ef325235da95` (`batch_no_capacity`, "1800s exhausted after 9 launch
  attempt(s)"), both while the shared vCPU budget ran 100 to 700 vCPU over.
  `klt-sim-9bd8ad110d7a` launched with a 2400 s capacity wait on an
  `m6i.4xlarge` spot instance. Under the dispatch-host rules the nine units
  were not run locally.
- **Seven units were killed at the 2400 s per-unit time limit.** On that
  instance the transient advanced about 0.42 ms of the 2.01 ms stop time in
  2400 s, roughly fifty times slower than the same deck on the dispatch host
  (see the probe below). Their `stdout.bin` holds only progress lines and no
  `meas` result, and ngspice wrote nothing to stderr, so the solver message
  column quotes the `klt sim` diagnostic. **These are not results in either
  direction.** A rerun needs a longer `timeout_s` in `write_campaign` or a
  faster fleet instance; it is not a property of the core.
- **One unit aborted, `full_fast10us_tt_m40_120_100k`:** "Timestep too small"
  on `pnpMPA` at 5.8 us, the same abort the nominal-clock `tt` / -40 C / 1.08 V
  units show in `2026-12-25-tt-local`, here with the first solver setting only
  (no retry was run). Not a result.
- **One unit finished, `full_fast10us_tt_125_120_400k`** (2364 s, under the
  limit), so the only measured point is twice the nominal chop frequency at
  125 C. **No 100 kHz unit has a result**, and neither has any nominal-clock
  rerun unit, so the trim is the baseline's nominal-clock 27 C PTAT, which the
  record states.
- **Still open under #89:** the other eight units (100 kHz at -40 / 27 /
  125 C, nominal-clock rerun at -40 / 27 / 125 C, 400 kHz at -40 / 27 C). #89
  stays open until they are run, with a longer `timeout_s` or on a faster
  instance.

## Local single-unit probe (not part of this record)

Before the fleet job, `full_fast10us_tt_27_120_400k` ran once on the dispatch
host as a check of the fastest-clock deck (`--backend local-parallel`, first
solver setting, 200 s, same deck sha256 as the fleet copy): PTAT 0.60372 V,
CTAT 0.71959 V, IDD 6.55 uA, PTAT ripple 1.30 mV p-p, settled in 60 us.
Against the baseline nominal-clock 27 C PTAT (0.60315 V) that is +0.57 mV,
or +0.28 K with the nominal trim. It is quoted here, not recorded as a unit,
because it did not come from the batch job this record bundles.

A comparison, not a spec check: no unit is graded and no bound is applied.
Schematic level, `fast10us` ramp (0.12 V/us, 2 ms hold), `tt`, 1.20 V. **Junction (`pnpMPA`) mismatch is not modelled**, no device mismatch is sampled, and there are no layout parasitics.

- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c`
- Temperatures [-40, 27, 125] C; nominal is submitted in the same job as half and twice, but not every nominal unit has a result: a nominal cell marked `*` is borrowed from `2026-12-25-tt-local` and is not from this run.
- `klt sim` deck-list runs and backend: chopsweep: `batch`
- Solver options, tried in order until the transient finishes; units finished per setting: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`: 1; `rshunt=1e12 cshunt=1e-15 itl4=100`: 0; `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`: 0; `rshunt=1e12 cshunt=1e-15 itl4=500 method=gear reltol=1e-4`: 0; `rshunt=1e11 cshunt=2e-15 itl4=100 method=gear`: 0.

| clock | chop frequency | chop period (us) | cancellation sequence (us) | step cap (ns) | averaging window (us) | settling observed for (us) |
|---|---|---|---|---|---|---|
| half | 100 kHz | 10 | 30 | 1000 | 120 | 1200 |
| nominal | 200 kHz | 5 | 15 | 500 | 60 | 600 |
| twice | 400 kHz | 2.5 | 7.5 | 250 | 30 | 300 |

Ideal, rail-referenced clocks; the three DEM rotation phases scale with the chop period, the 10 ns edges do not. Averages are over 4 whole cancellation sequences at each clock, at the end of the hold.

## PTAT error and CTAT at each temperature

**Gain trim: the nominal-clock (200 kHz) 27 C PTAT, `0.6032 V` from `2026-12-25-tt-local`, whose record states this netlist sha256 (the rerun's nominal-clock 27 C unit has no result), held at every frequency**: `E(T) = 300.15 * V(T) / V_nom(27 C) - T`. Redoing the trim at each frequency would make the 27 C error zero by construction, so the nominal column's 27 C error is the reference. *E shift* is the error at that frequency less the nominal-clock error at the same temperature; *CTAT shift* is the same difference in mV. The spec defines no `CTAT` temperature error, so `CTAT` is given as a voltage.

| T (C) | PTAT half / nominal / twice (V) | E half / nominal / twice (K) | E shift half / twice (K) | CTAT half / nominal / twice (V) | CTAT shift half / twice (mV) |
|---|---|---|---|---|---|
| -40 | n/a/0.4682*/n/a | n/a/-0.16*/n/a | n/a/n/a | n/a/0.8251*/n/a | n/a/n/a |
| 27 | n/a/0.6032*/n/a | n/a/0.00*/n/a | n/a/n/a | n/a/0.7196*/n/a | n/a/n/a |
| 125 | n/a/0.8007*/0.8007 | n/a/0.28*/0.28 | n/a/-0.00 | n/a/0.5607*/0.5607 | n/a/-0.01 |

`*` nominal-clock value from `2026-12-25-tt-local`, the rerun having none.

Nominal rerun against `2026-12-25-tt-local` (its record states this netlist sha256):

| T (C) | PTAT rerun (V) | PTAT baseline (V) | difference (mV) | CTAT rerun (V) | CTAT baseline (V) | difference (mV) |
|---|---|---|---|---|---|---|
| -40 | n/a | 0.4682 | n/a | n/a | 0.8251 | n/a |
| 27 | n/a | 0.6032 | n/a | n/a | 0.7196 | n/a |
| 125 | n/a | 0.8007 | n/a | n/a | 0.5607 | n/a |

## Units without a result

A unit that did not finish is named with its solver message and is not a pass.

| unit | state | solver message |
|---|---|---|
| `full_fast10us_tt_m40_120_100k` | ran, did not finish | `doAnalyses: TRAN:  Timestep too small; time = 5.83491e-06, timestep = 1.25e-18: trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa` |
| `full_fast10us_tt_27_120_100k` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |
| `full_fast10us_tt_125_120_100k` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |
| `full_fast10us_tt_m40_120` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |
| `full_fast10us_tt_27_120` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |
| `full_fast10us_tt_125_120` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |
| `full_fast10us_tt_m40_120_400k` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |
| `full_fast10us_tt_27_120_400k` | ran, did not finish | `ngspice did not complete within 2400s, killed -- partial streams preserved` |

## Supply current, ripple and settling

| clock | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) | settling (us) |
|---|---|---|---|---|---|
| half | -40 | n/a | n/a | n/a | n/a |
| half | 27 | n/a | n/a | n/a | n/a |
| half | 125 | n/a | n/a | n/a | n/a |
| nominal | -40 | n/a | n/a | n/a | n/a |
| nominal | 27 | n/a | n/a | n/a | n/a |
| nominal | 125 | n/a | n/a | n/a | n/a |
| twice | -40 | n/a | n/a | n/a | n/a |
| twice | 27 | n/a | n/a | n/a | n/a |
| twice | 125 | 8.52 | 1.40 | 0.14 | 68 |

No unit is graded. Raw per-unit ngspice output is in `2026-12-28-tt-chop-sweep/stdout.json.gz`; decks are regenerated by `run.py`.
