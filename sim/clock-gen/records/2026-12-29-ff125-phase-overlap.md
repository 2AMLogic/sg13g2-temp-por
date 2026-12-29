# Phase overlap at `ff`/`bcs`, 125 C: 2026-12-29-ff125-phase-overlap

> **REPRODUCED, and it is in the circuit: at `ff`/`bcs`, 125 C, the one-hot counter's dynamic C2MOS latches lose their held state, so phases overlap for most of the chop period and the current rises to about 30 uA. The bench and the solver are not the cause.**

Schematic level, from a discharged rail (`uic`), with the core's switch-gate load, on the 10 us ramp. **Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded and nothing is changed: a fix is a design change and belongs to a new issue.

Source: `sim/clock-gen/records/2026-12-29-grid-99pt.md`, which lists five `fast10us` points with overlap. Their waveforms are the fleet runs that record graded, kept in the campaign's output directory; each was checked against a recorded SHA-256 before it was read (the reports, from runner klt 0.10.0, carry none, so the digest is the one the collecting runner wrote into the `unit.json` beside each raw, which also names the deck the archived report names).

## The five points, from the archived grid waveforms

| unit | fleet job | raw SHA-256 checked | periods | f_chop (kHz) | median overlap (us) | overlap min..max (us) | max dead (ns) | phases high at a chop rise | max phases high | periods with three high |
|---|---|---|---|---|---|---|---|---|---|---|
| `fast10us_max_ff_125_120` | klt-sim-ce99327282b7 | yes | 33 | 167.438 | 2.56 | 2.48..3.39 | 264.1 | 0 | 3 | 33 of 33 |
| `fast10us_max_ff_125_132` | klt-sim-ce99327282b7 | yes | 36 | 184.740 | 2.94 | 0.27..5.16 | 692.1 | 0, 1 | 2 | 0 of 36 |
| `fast10us_max_bcs_125_108` | klt-sim-dda5df4f390b | yes | 32 | 160.605 | 3.70 | 2.68..3.77 | 2867.6 | 0 | 3 | 32 of 32 |
| `fast10us_max_bcs_125_120` | klt-sim-dda5df4f390b | yes | 35 | 180.078 | 2.39 | 2.21..2.97 | 2071.8 | 0 | 3 | 19 of 35 |
| `fast10us_max_bcs_125_132` | klt-sim-dda5df4f390b | yes | 38 | 198.655 | 2.52 | 0.00..4.86 | 620.8 | 0, 1 | 2 | 0 of 38 |

Example: one chop period of `fast10us_max_ff_125_120`, 5.967 us long, overlap 2.484 us, dead 165 ns, 3 phases high at once, 0 above VDD/2 at the chop rise. Phase crossings of VDD/2 against the chop rise:

| at (us after the chop rise) | phase | edge |
|---|---|---|
| 0.003 | p3 | rise |
| 2.454 | p2 | rise |
| 2.462 | p1 | rise |
| 3.368 | p1 | fall |
| 4.938 | p2 | fall |
| 5.804 | p3 | fall |

## The latch nodes

`latches_fast10us_max_ff_125_120` and `latches_fast10us_max_tt_27_120` are the same bench with the counter's masters (`r1m` to `r3m`), slaves (`r1q` to `r3q`), NOR output (`r1d`), `chopb` and the C2MOS stack mid-nodes saved (`run.LATCH_SIGNALS`). Per chop half of the steady window, each hold node's change between the half's ends (interpolated), median over the window:

| unit | half | length (us) | node | change (V) | change when held high (V) | halves in which it crossed VDD/2 | of |
|---|---|---|---|---|---|---|---|
| `latches_fast10us_max_ff_125_120` | chop high | 2.99 | `r1m` | -0.7032 | -0.7036 | 17 | 33 |
| `latches_fast10us_max_ff_125_120` | chop high | 2.99 | `r2m` | -0.5426 | -0.5426 | 33 | 33 |
| `latches_fast10us_max_ff_125_120` | chop high | 2.99 | `r3m` | -0.3606 | -0.5559 | 16 | 33 |
| `latches_fast10us_max_ff_125_120` | chop low | 2.98 | `r1q` | -0.5746 | -0.5746 | 33 | 33 |
| `latches_fast10us_max_ff_125_120` | chop low | 2.98 | `r2q` | -0.5954 | -0.5954 | 33 | 33 |
| `latches_fast10us_max_ff_125_120` | chop low | 2.98 | `r3q` | -0.6460 | -0.6460 | 33 | 33 |
| `latches_fast10us_max_tt_27_120` | chop high | 2.63 | `r1m` | -0.1227 | -0.1880 | 0 | 38 |
| `latches_fast10us_max_tt_27_120` | chop high | 2.63 | `r2m` | -0.0778 | -0.0782 | 0 | 38 |
| `latches_fast10us_max_tt_27_120` | chop high | 2.63 | `r3m` | -0.0780 | -0.0781 | 0 | 38 |
| `latches_fast10us_max_tt_27_120` | chop low | 2.62 | `r1q` | -0.0293 | -0.1836 | 0 | 37 |
| `latches_fast10us_max_tt_27_120` | chop low | 2.62 | `r2q` | -0.0291 | -0.1832 | 0 | 37 |
| `latches_fast10us_max_tt_27_120` | chop low | 2.62 | `r3q` | -0.0429 | -0.1529 | 0 | 37 |

`chopb` stays between -0.005 and 1.200 V at `latches_fast10us_max_ff_125_120` and between -0.003 and 1.202 V at `latches_fast10us_max_tt_27_120` through the window, so the masters' and slaves' clock gates see clean levels.

## Mechanism

The counter is three master-slave pairs of C2MOS clocked inverters with 30 fF hold capacitors and no keeper. While `chop` is high a master is opaque, holding its output on that capacitor, and its slave is transparent; while `chop` is low the reverse.

At `ff`, 125 C, every hold node loses its state in every hold half. Held high, the masters `r1m`, `r2m`, `r3m` fall a median 0.704, 0.543 and 0.556 V between the ends of a 2.99 us chop-high half and cross VDD/2 in 17 of 17, 33 of 33 and 16 of 16 halves; held high, the slaves `r1q`, `r2q`, `r3q` fall 0.575, 0.595 and 0.646 V across a 2.98 us chop-low half and cross in 33, 33 and 33 of 33. At `tt`, 27 C, the same nodes move 0.188, 0.078, 0.078 V (masters) and 0.184, 0.183, 0.153 V (slaves) and cross in 0 and 0 halves.

Each transparent slave follows its master: when the master's output droops through the slave's trip point the slave output snaps to the other rail (an inverter's gain turns a droop over microseconds into an edge of about 100 ns), so the next phase rises early while the previous one is still high. The slaves then lose their own hold through the chop-low half, so the old phases fall late. For most of the period two phases are high, at the handover all three are, and the current is the crowbar current of C2MOS stacks whose inputs sit near mid-rail: I_gen 30.8 uA at `latches_fast10us_max_ff_125_120` against 1.106 uA at `latches_fast10us_max_tt_27_120`.


The droop has two parts. A step at the chop edge, as the hold node shares its charge with the C2MOS stack's mid-node through the device that is still on (a median 0.087 V on `r2m` at `ff`, 125 C and 0.047 V at `tt`), and then a steady fall: `r2m` falls 0.1565 V/us at `ff`, 125 C against 0.0103 V/us at `tt`, 27 C, and `r3m` 0.1633 against 0.0120 V/us. On about 45 fF per hold node (the 30 fF MIM capacitor, the deck's 10 fF `cshunt`, and junction and overlap capacitance) the steady falls are currents of 7.04 to 7.46 nA out of the masters and 7.01 to 10.41 nA out of the slaves at `ff`, 125 C, against 0.33 to 0.54 nA out of the masters at `tt`, a ratio of 14 to 22 times. The step is the same order at both points; the steady fall is what differs.

The charge leaves through the off devices of the stack, and the corners say which ones: the points that fail are the two with fast (low-threshold) NMOS and PMOS (`ff`, and `bcs`, whose MOS sections are `mos_ff`) at 125 C; `ss`/`wcs` at 125 C and `ff` at 27 C pass, and `fs` (fast NMOS, slow PMOS) at 125 C shows only a dead-time miss. That is the sub-threshold and junction leakage of a low-threshold device at 125 C, read through a C2MOS inverter whose trip point moves toward the drooping rail when its PMOS is fast.

It is in the circuit. The bench loads the generator with the core's switch gates only; `chopb` is clean (-0.005 to 1.200 V); the drooping nodes are the counter's own; the samples in the window are 0.005 to 0.25 ns apart; the same deck at `tt` counts; and the probe reproduces the grid's fleet run of the same conditions (run on the fleet as job `klt-sim-124401d7a65d`; 283173 points against the grid run's 283173; I_gen 30.791 against 30.791 uA; f_chop 167.438 against 167.438 kHz). The same two decks run on this host's ngspice (`run.run_local`, scratch only) gave the same medians to every digit printed.

## Ruled out

- A bench artefact: the overlap is on the generator's own output pins at full logic levels, and the typical-point probe with the same deck and solver does not show it.
- A solver artefact: the window is sampled far finer than the edges, `chop` and `chopb` are clean, and the result repeats on the brown-out waveforms of the same five points.
- `ff`, 125 C, 1.08 V (`fast10us_max_ff_125_108`) did not finish (`Timestep too small`, `xdut.ob1`); its failure is a solver abort and is **not** diagnosed here.

## Runs

| submission | fleet job | returned | instance | runner klt | state |
|---|---|---|---|---|---|
| overlap-job0 | - | 0 | - | - | batch_no_capacity |
| overlap-job1 | klt-sim-124401d7a65d | 2 | c6i.4xlarge | 0.10.0 | fleet report returned |

## Excerpts archived

| file | from (us) | to (us) | points | dropped | kept at least | SHA-256 |
|---|---|---|---|---|---|---|
| `fast10us_max_ff_125_120.excerpt.raw.gz` | 212.943 | 219.295 | 575 | 524 | 1 ns | `f89b14d44874b12c...` |
| `latches_fast10us_max_ff_125_120.excerpt.raw.gz` | 212.943 | 219.295 | 400 | 699 | 5 ns | `14d1a8ac381dc920...` |
| `latches_fast10us_max_tt_27_120.excerpt.raw.gz` | 209.909 | 215.544 | 411 | 642 | 5 ns | `76e9418cb1d2fefc...` |

An excerpt is a valid ngspice binary raw file (its header's `No. Points` is the kept count) holding the original samples of the named window; `dropped` counts the samples not kept so the file stays small. The full waveforms are not archived.

## Reproducing

```sh
python3 sim/clock-gen/overlap.py grid sim/clock-gen/_build/grid > sim/clock-gen/_build/overlap/grid.json
python3 sim/clock-gen/overlap.py submit sim/clock-gen/_build/overlap      # the probes on the fleet
python3 sim/clock-gen/overlap.py analyze sim/clock-gen/_build/overlap
python3 sim/clock-gen/overlap.py record sim/clock-gen/_build/overlap 2026-12-29-ff125-phase-overlap
```

`record` reads the probe tree it is given (a fleet tree with `job*/`, or a tree of local runs made with `run.run_local` on `run.OVERLAP_UNITS`) and `grid.json` beside it.

Decks, logs, the fleet report, the per-period readings (`grid.json.gz`, `probes.json.gz`) and the excerpts are in [`2026-12-29-ff125-phase-overlap/`](2026-12-29-ff125-phase-overlap/).
