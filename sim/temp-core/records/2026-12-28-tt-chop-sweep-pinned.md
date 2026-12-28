# Record 2026-12-28-tt-chop-sweep-pinned: ptat_ctat_core at half, nominal and twice the chop frequency

## Why this record supersedes `2026-12-28-tt-chop-sweep`

- **The seven timeouts in `2026-12-28-tt-chop-sweep` were simulator thread
  oversubscription on the fleet instance, not a property of the core.**
  `write_campaign` sent no `options`, and the fleet runner (`klt 0.10.0`,
  unchanged since) predates the one-thread-per-deck-worker pin that klt
  `0.10.8` writes for a deck list (2AMLogic/klayout-tools#9908). Its report
  shows `threads_per_worker`, `omp_num_threads` and `ngspice_init` all
  `null`, with `max_workers` 8 on an 8-physical-core `m6i.4xlarge`. ngspice
  47's default `num_threads` is not 1 (8 on the dispatch host, `set`
  listing), so each of the eight workers ran an OpenMP team on a host with
  one physical core per worker.
- **The only change between the two fleet jobs is
  `options.ngspice_init: ["set num_threads=1"]` in the request.** Same
  instance type, same runner version, and the `deck_sha256` of all nine
  decks is identical in both reports. Job `klt-sim-9bd8ad110d7a` (unpinned)
  elapsed 2475 s with seven units killed at 2400 s and one finished in
  2363.6 s; job `klt-sim-ac01ed376d6a` (pinned) elapsed **112 s**, each
  unit that reached its stop time in 25 s (100 kHz), 49 s (nominal) or
  95 s (400 kHz). The 400 kHz / 125 C unit finished in both jobs with the
  same PTAT to every printed digit (0.80065239537 V): the pin changed the
  runtime and nothing else.
- **The pin is in the request, not in the deck**, so deck hashes do not
  depend on it. The fleet runner `0.10.0` applies `options.ngspice_init` on
  a deck list but does not record it (`worker_environment.ngspice_init` is
  `null` in both reports), so the pin's presence on the fleet is shown by
  the runtimes above, not by a report field. The local retry reports do
  record it (`source: request`).
- **One unit needed another solver setting.**
  `full_fast10us_tt_m40_120_100k` aborted on the fleet at 5.83 us
  ("Timestep too small" on `pnpMPA`, first setting), at the same instant as
  in the unpinned job. It was rerun here as the single aborted unit under
  the dispatch-host rules: the second setting (`rshunt=1e12 cshunt=1e-15
  itl4=100`) aborted at 1.96 ms of the 2.01 ms stop time; the third
  (`rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`) finished in 30 s. Its row
  is therefore from that third setting; the other eight rows are from the
  first (the count per setting is listed below).
- **The -40 C half-frequency shifts are taken against a matched control.**
  The third setting puts 10 fF on every node where the first puts 1 fF, and
  that capacitance alone moves the 200 kHz unit at -40 C (PTAT 0.468186 V at
  1 fF, 0.468209 V at 10 fF). The 200 kHz, -40 C unit was therefore rerun on
  the third setting (`control2/chopsweep`, run on the dispatch host), and
  both -40 C half-frequency shifts are the difference of the two 10 fF runs
  (marked in the table). The voltages in the table are as measured; the
  nominal column, the trim and every other shift use the first setting.
- The nominal-clock rerun reproduces `2026-12-25-tt-local` (same netlist
  sha256) to every printed digit: PTAT and CTAT differ by 0.0000 mV at all
  three temperatures, fleet against dispatch host. The trim therefore comes
  from this run and the nominal column is not borrowed.

A comparison, not a spec check: no unit is graded and no bound is applied.
Schematic level, `fast10us` ramp (0.12 V/us, 2 ms hold), `tt`, 1.20 V. **Junction (`pnpMPA`) mismatch is not modelled**, no device mismatch is sampled, and there are no layout parasitics.

- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c`
- Temperatures [-40, 27, 125] C; nominal is rerun in the same job as half and twice, so all three columns describe one run.
- `klt sim` deck-list runs and backend: chopsweep: `batch`; control2/chopsweep: `local-parallel`; retry1/chopsweep: `local-parallel`; retry2/chopsweep: `local-parallel`
- Solver options, tried in order until the transient finishes; units finished per setting: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`: 8; `rshunt=1e12 cshunt=1e-15 itl4=100`: 0; `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`: 1; `rshunt=1e12 cshunt=1e-15 itl4=500 method=gear reltol=1e-4`: 0; `rshunt=1e11 cshunt=2e-15 itl4=100 method=gear`: 0.

| clock | chop frequency | chop period (us) | cancellation sequence (us) | step cap (ns) | averaging window (us) | settling observed for (us) |
|---|---|---|---|---|---|---|
| half | 100 kHz | 10 | 30 | 1000 | 120 | 1200 |
| nominal | 200 kHz | 5 | 15 | 500 | 60 | 600 |
| twice | 400 kHz | 2.5 | 7.5 | 250 | 30 | 300 |

Ideal, rail-referenced clocks; the three DEM rotation phases scale with the chop period, the 10 ns edges do not. Averages are over 4 whole cancellation sequences at each clock, at the end of the hold.

## PTAT error and CTAT at each temperature

**Gain trim: the nominal-clock (200 kHz) 27 C PTAT, `0.6032 V` from this run, held at every frequency**: `E(T) = 300.15 * V(T) / V_nom(27 C) - T`. Redoing the trim at each frequency would make the 27 C error zero by construction, so the nominal column's 27 C error is the reference. *E shift* is the error at that frequency less the nominal-clock error at the same temperature; *CTAT shift* is the same difference in mV. The spec defines no `CTAT` temperature error, so `CTAT` is given as a voltage.

| T (C) | PTAT half / nominal / twice (V) | E half / nominal / twice (K) | E shift half / twice (K) | CTAT half / nominal / twice (V) | CTAT shift half / twice (mV) |
|---|---|---|---|---|---|
| -40 | 0.4680/0.4682/0.4686 | -0.25/-0.16/0.05 | -0.10†/0.21 | 0.8251/0.8251/0.8250 | 0.02†/-0.03 |
| 27 | 0.6029/0.6032/0.6037 | -0.12/0.00/0.28 | -0.12/0.28 | 0.7196/0.7196/0.7196 | 0.01/0.00 |
| 125 | 0.8007/0.8007/0.8007 | 0.29/0.28/0.28 | 0.01/-0.00 | 0.5607/0.5607/0.5607 | 0.01/-0.01 |

† -40 C, half: the 100 kHz unit ran on `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`, the nominal column on `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`. Both shifts are taken against a matched control, the 200 kHz unit rerun on `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`, which gives PTAT `0.468209 V` and CTAT `0.825092 V`.

Nominal rerun against `2026-12-25-tt-local` (its record states this netlist sha256):

| T (C) | PTAT rerun (V) | PTAT baseline (V) | difference (mV) | CTAT rerun (V) | CTAT baseline (V) | difference (mV) |
|---|---|---|---|---|---|---|
| -40 | 0.4682 | 0.4682 | 0.00 | 0.8251 | 0.8251 | 0.00 |
| 27 | 0.6032 | 0.6032 | 0.00 | 0.7196 | 0.7196 | 0.00 |
| 125 | 0.8007 | 0.8007 | 0.00 | 0.5607 | 0.5607 | 0.00 |

## Units without a result

Every unit finished.


## Supply current, ripple and settling

| clock | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) | settling (us) |
|---|---|---|---|---|---|
| half | -40 | 5.12 | 0.97 | 0.30 | 60 |
| half | 27 | 6.46 | 1.14 | 0.30 | 60 |
| half | 125 | 8.40 | 1.16 | 0.17 | 60 |
| nominal | -40 | 5.15 | 1.17 | 0.37 | 60 |
| nominal | 27 | 6.49 | 1.28 | 0.30 | 60 |
| nominal | 125 | 8.44 | 1.18 | 0.20 | 75 |
| twice | -40 | 5.19 | 1.24 | 0.29 | 60 |
| twice | 27 | 6.55 | 1.30 | 0.23 | 60 |
| twice | 125 | 8.52 | 1.40 | 0.14 | 68 |

No unit is graded. Raw per-unit ngspice output is in `2026-12-28-tt-chop-sweep-pinned/stdout.json.gz`; decks are regenerated by `run.py`.
