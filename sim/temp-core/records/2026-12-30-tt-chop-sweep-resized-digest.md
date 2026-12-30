# Record 2026-12-30-tt-chop-sweep-resized-digest: ptat_ctat_core at half, nominal and twice the chop frequency

## Supersedes `2026-12-29-tt-chop-sweep-resized` (issue #147)

The older record's seven fleet values are marked unverified: the runner gave no stdout hash, and the transcript titles carried only the unit id, so nothing tied a transcript to the deck that ran. This record is a rerun with decks that carry their own digest in the title. It supersedes the older record as evidence; the older one is kept unchanged for comparison.

**Comparison with the older record: no difference.** All 11 accepted transcripts (nine units and two matched controls) give the same parsed measurements, 55 each, with exact equality, and each deck equals the older one apart from its title line. The same units needed retries (100 kHz at -40 C and 125 C, both finishing on solver setting 2). So there is no change in value to explain.

**What ties each value to its deck.** `selected.json.gz` holds each accepted deck and `stdout.json.gz` its transcript, under the same key. The `Circuit:` line of the transcript ends in the SHA-256 of the deck text after its first line, and the deck's first line is that title. The `deck_sha256` field is the hash of the whole deck, as the runner reports it. For the seven fleet units the runner still reports no stdout hash, so the tie is the title digest, not a runner-attested hash of the transcript. The four local runs (two retries, two controls) have runner-reported stdout hashes.

**Runs.** The nine units ran as fleet job `klt-sim-ae490766ba95` (`m6i.4xlarge`, runner klt 0.10.9, client klt 0.10.17.dev127+g6e1caf0e336e, ngspice 47). Earlier submissions did not launch: they were refused for fleet capacity, for an unconfirmed vCPU reservation, or by failures while this host's root disk was full. A first pass of the local retries also ran with the disk full; several runs stopped with `incomplete or empty netlist`, so that whole pass was discarded and the retries were repeated from a copy holding only the fleet job's output. No value here comes from the discarded pass.

The batch runner reported no stdout hash for 7 of these units (klayout-tools#11902). Each had a matching deck hash, a passing runner status and only the expected circuit title, which carries the deck digest. `selected.json.gz` marks each as `stdout_hash_reported: false` and gives the stdout hash taken at collection. Affected units are `full_fast10us_tt_125_120`, `full_fast10us_tt_125_120_400k`, `full_fast10us_tt_27_120`, `full_fast10us_tt_27_120_100k`, `full_fast10us_tt_27_120_400k`, `full_fast10us_tt_m40_120`, `full_fast10us_tt_m40_120_400k`.

A comparison, not a spec check: no unit is graded and no bound is applied.
Schematic level, `fast10us` ramp (0.12 V/us, 2 ms hold), `tt`, 1.20 V. **Junction (`pnpMPA`) mismatch is not modelled**, no device mismatch is sampled, and there are no layout parasitics.

- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba`
- Bias: `design/por_vref.spice`, sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`, simulated with the core in every unit
- Temperatures [-40, 27, 125] C; nominal is submitted in the same job as half and twice. The columns are not all of that one run: these values come from later retries on another solver setting: `full_fast10us_tt_125_120_100k`, `full_fast10us_tt_m40_120_100k`.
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

No unit is graded. Raw per-unit ngspice output is in `2026-12-30-tt-chop-sweep-resized-digest/stdout.json.gz`; the decks behind accepted results are in `2026-12-30-tt-chop-sweep-resized-digest/selected.json.gz`.
