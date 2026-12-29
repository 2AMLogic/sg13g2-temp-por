# Record 2026-12-29-tt-chop-sweep-resized: ptat_ctat_core at half, nominal and twice the chop frequency

> **Correction: the seven fleet values in this record are UNVERIFIED.** Their transcripts came back without a stdout hash, and their titles carry only the unit id, which every netlist revision and solver setting reuses. Nothing in the fleet report ties a transcript to the deck that ran: in a replay, the same-titled 27 C nominal transcript of the first-cut sweep was accepted in place of this one and changed the trim and the 400 kHz shift. No such substitution is known to have happened, but it cannot be ruled out from the evidence. This covers the gain trim, so every value in the error table and every fleet row in the current table. Only the two half-chop retries (-40 C, 125 C) and their two matched controls have runner-reported stdout hashes. Decks now carry their own digest in the title, and the recorder refuses a hashless transcript without it, so these seven are not accepted by the current code. The sweep has not been rerun: the fleet refused the resubmission for capacity (`klt-sim-a996559ecaf8`).

This record repeats `2026-12-28-tt-chop-sweep-pinned`, which used the first-cut
core netlist `0f9621e9`, on the current core netlist (issue #84). The older
record stands for its own netlist. Its nine units ran as one fleet job
(`klt-sim-1886c603ad4f`, `c6i.4xlarge`, runner klt 0.10.9, ngspice 47). Three
earlier submissions were refused for fleet capacity (`klt-sim-1985b6c09ced`,
`klt-sim-808ef9d130a3`, `klt-sim-b2561ecd957f`); none launched, and each was
cancelled. Two half-chop units aborted on the fleet with `Timestep too small`
on the reference's `npn13G2` (`xref.xq3`), at 7.66 us (-40 C) and 2.41 us
(125 C). Each was then retried here, one unit at a time, on the settings
listed below. The averages cover whole cancellation sequences at each clock.

The batch runner reported no stdout hash for 7 of these units (klayout-tools#11902). Each was accepted at collection, under the rule then in force (see the correction above), on its deck hash, a successful runner status and the transcript's circuit title, and `selected.json.gz` marks it `stdout_hash_reported: false` with the hash taken at collection, which is not evidence from the runner: `full_fast10us_tt_125_120`, `full_fast10us_tt_125_120_400k`, `full_fast10us_tt_27_120`, `full_fast10us_tt_27_120_100k`, `full_fast10us_tt_27_120_400k`, `full_fast10us_tt_m40_120`, `full_fast10us_tt_m40_120_400k`.

A comparison, not a spec check: no unit is graded and no bound is applied.
Schematic level, `fast10us` ramp (0.12 V/us, 2 ms hold), `tt`, 1.20 V. **Junction (`pnpMPA`) mismatch is not modelled**, no device mismatch is sampled, and there are no layout parasitics.

- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba`
- Bias: `design/por_vref.spice`, sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`, simulated with the core in every unit
- Temperatures [-40, 27, 125] C; nominal was submitted in the same job as half and twice. The columns are not all of one run: the -40 C and 125 C half-frequency values (and their matched 200 kHz controls) come from local retries on another solver setting; the other seven selected values come from the fleet job.
- `klt sim` deck-list runs and backend: chopsweep: `batch`; control2/chopsweep: `local-parallel`; control2/resume1/chopsweep: `local-parallel`; retry1/chopsweep: `local-parallel`; retry1/resume1/chopsweep: `local-parallel`; retry2/chopsweep: `local-parallel`; retry2/resume1/chopsweep: `local-parallel`
- Solver options, tried in order until the transient finishes; units finished per setting: 0: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`, coarse step, 7; 1: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`, coarse step + selft=0, 0; 2: `rshunt=1e12 cshunt=1e-14 itl4=100`, fine step, 2; 3: `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`, fine step, 0; 4: `rshunt=1e11 cshunt=2e-15 itl4=100 method=gear`, coarse step, 0. The step cap below is the coarse one; a fine-step attempt uses a tenth of it.

| clock | chop frequency | chop period (us) | cancellation sequence (us) | step cap (ns) | averaging window (us) | settling observed for (us) |
|---|---|---|---|---|---|---|
| half | 100 kHz | 10 | 30 | 1000 | 120 | 1200 |
| nominal | 200 kHz | 5 | 15 | 500 | 60 | 600 |
| twice | 400 kHz | 2.5 | 7.5 | 250 | 30 | 300 |

Ideal, rail-referenced clocks; the three DEM rotation phases scale with the chop period, the 10 ns edges do not. Averages are over 4 whole cancellation sequences at each clock, at the end of the hold.

## PTAT error and CTAT at each temperature

**Gain trim: the nominal-clock (200 kHz) 27 C PTAT, `0.6117 V` from this run, held at every frequency**: `E(T) = 300.15 * V(T) / V_nom(27 C) - T`. Redoing the trim at each frequency would make the 27 C error zero by construction, so the nominal column's 27 C error is the reference. *E shift* is the error at that frequency less the nominal-clock error at the same temperature; *CTAT shift* is the same difference in mV. The spec defines no `CTAT` temperature error, so `CTAT` is given as a voltage.

| T (C) | PTAT half / nominal / twice (V) | E half / nominal / twice (K) | E shift half / twice (K) | CTAT half / nominal / twice (V) | CTAT shift half / twice (mV) | model half / nominal / twice |
|---|---|---|---|---|---|---|
| -40 | 0.4757/0.4759/0.4766 | 0.25/0.37/0.70 | -0.17†/0.34 | 0.8245/0.8244/0.8244 | -0.01†/-0.01 | S/S/S |
| 27 | 0.6113/0.6117/0.6126 | -0.21/0.00/0.44 | -0.21/0.44 | 0.7186/0.7186/0.7187 | -0.01/0.03 | S/S/S |
| 125 | 0.8092/0.8094/0.8099 | -1.06/-0.99/-0.73 | -0.19††/0.26 | 0.5593/0.5593/0.5594 | -0.02††/0.03 | S/S/S |

† -40 C, half: the 100 kHz unit ran on `('rshunt=1e12 cshunt=1e-14 itl4=100', 'fine', False)`, the nominal column on `('rshunt=1e12 cshunt=1e-15 itl4=100 method=gear', 'coarse', False)`. Both shifts are taken against a matched control, the 200 kHz unit rerun on `('rshunt=1e12 cshunt=1e-14 itl4=100', 'fine', False)`, which gives PTAT `0.476017 V` and CTAT `0.824462 V`.

†† 125 C, half: the 100 kHz unit ran on `('rshunt=1e12 cshunt=1e-14 itl4=100', 'fine', False)`, the nominal column on `('rshunt=1e12 cshunt=1e-15 itl4=100 method=gear', 'coarse', False)`. Both shifts are taken against a matched control, the 200 kHz unit rerun on `('rshunt=1e12 cshunt=1e-14 itl4=100', 'fine', False)`, which gives PTAT `0.809622 V` and CTAT `0.559346 V`.

No nominal-clock comparison with an earlier run: `2026-12-25-tt-local` is of another netlist.

## Units without a result

Every unit finished.


## Supply current, ripple and settling

| clock | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) | settling (us) | model |
|---|---|---|---|---|---|---|
| half | -40 | 10.38 | 0.90 | 0.08 | 30 | S |
| half | 27 | 10.97 | 1.36 | 0.12 | 30 | S |
| half | 125 | 12.01 | 1.37 | 0.08 | 60 | S |
| nominal | -40 | 10.40 | 1.36 | 0.14 | 30 | S |
| nominal | 27 | 11.00 | 1.55 | 0.14 | 30 | S |
| nominal | 125 | 12.05 | 1.70 | 0.10 | 45 | S |
| twice | -40 | 10.44 | 1.17 | 0.13 | 30 | S |
| twice | 27 | 11.06 | 1.24 | 0.09 | 38 | S |
| twice | 125 | 12.13 | 1.42 | 0.06 | 38 | S |

No unit is graded. Raw per-unit ngspice output is in `2026-12-29-tt-chop-sweep-resized/stdout.json.gz`; the decks behind accepted results are in `2026-12-29-tt-chop-sweep-resized/selected.json.gz`.
