# Record 2026-12-28-tt-feasibility: clock_gen at tt, a loaded generator whose transient completes and counts by two

> **FAIL: 2 of 3 units pass.** A unit passes only if its transient reached the stated stop time and every full chop period in its window met the counting conditions below. An aborted transient is a failure and its solver message is quoted.

`tt` feasibility results at 27 C and 1.20 V, schematic level, from a discharged rail (`uic`; no `.ic`, `.nodeset`, external clock, reset or forced bias). **Mismatch was not sampled**, no other corner or temperature was run, and there are no layout parasitics. No spec row or bound is graded here; the current is compared with the design note's budget as a number, not as a verdict.

## Circuit and load

- Generator: `design/clock_gen.spice` (`clock_gen`), sha256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`: a five-stage ring on 12.5 um MIM capacitors, buffered to `osc`; a divide-by-two of two C2MOS latches (dynamic, 30 fF hold capacitors, no feedback device) giving `chop`; a one-hot ring counter of three more on chop rising edges (`d1 = q1 nor q2`, `d2 = q1`, `d3 = q2`; every one of its eight states reaches the one-hot cycle within two clocks).
- Load: the core's switch-gate inputs, as sized in `design/ptat_ctat_core.spice`, sha256 `0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c`. Every gate of the issue's table is a real device of that size with drain, source and bulk on its rail (no channel current; the driver sees its gate capacitance): `chop` drives 8 PMOS 4/0.3 and 8 NMOS 2/0.3, each `pk` drives 3 NMOS 2/0.3. The four complement inverters (PMOS 2/0.13, NMOS 1/0.13) are the core's own and drive the complement gates (`chopb`: 8 PMOS 4/0.3 and 8 NMOS 2/0.3; each `pkb`: 3 PMOS 4/0.3) from `ldd`, a copy of the supply through a 0 V source, so **the reported generator current excludes the inverters' own supply current but includes the gate charge their inputs take from the generator's output drivers**.

## Conditions, written down before the runs (`sim/clock-gen/run.py`)

- Supply: a PWL ramp from 0 V to 1.20 V in 10 us (`fast10us`) or 100 ms (`slow100ms`), then flat. Stop time ramp + 100 us + 1 ms; the window is the last 1 ms, so it lies after VDD has reached 1.20 V: [0.11, 1.11] ms for the fast ramp and [100.10, 101.10] ms for the slow one.
- Counting: a signal is high after rising through 0.65 V and low after falling through 0.55 V (linear interpolation between samples); `osc`, `chop`, `p1`, `p2`, `p3` and `vdd` are saved. Over every full chop period in the window: exactly 2 oscillator rising crossings, one in each chop half; exactly 2 phase crossings, all within 100 ns before or 1 us after the chop rising crossing; exactly one phase high; and the high phase advancing p1 -> p2 -> p3 -> p1. The oscillator node is `xdut.osc`.
- Solver: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` in every deck. Second-order Gear (`method=gear` alone) and trapezoidal both abort this deck with "timestep too small" at a ring, buffer or latch node, in the quiet ramp as well as while the clock runs, at every cshunt, gmin, rshunt, reltol, vntol and itl setting tried; first-order Gear with 10 fF of `cshunt` completed every probe (160 us at 500 ns, 100 ns and 20 ns steps; 1.11 ms at 20 ns). The capacitors stand in for the junction and overlap capacitance of the latches' stack mid-nodes, which are near-floating while a latch is opaque, and they slow the ring by about 5 % (397.9 kHz without them on the ring alone). `abstol=1e-9` A relaxes the convergence floor for the same nodes.
- Step scheme: the fast ramp runs one plain cap, 20 ns (`max`) and 10 ns (`half`). The slow ramp keeps a 200 ns cap while the rail is too low for the ring to run, and an isolated XSPICE `triangle` source (the reset-path scheme: it drives a 1 k resistor and touches neither the DUT nor its supply) sets a breakpoint every 50 ns from 80 ms, where VDD = 0.96 V, to the end.

## Results

| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | I_VDD (uA) | I_load (uA) | I_gen (uA) | chop periods | max step in window (ns) | last phase edge after chop rise (ns) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `fast10us_max` | 1 | 174498 | 644 | 381.23 | 190.61 | 1.164 | 0.054 | 1.109 | 190 | 20.0 | 6 |
| `fast10us_half` | 1 | 207575 | 668 | 379.20 | 189.60 | 1.153 | 0.054 | 1.099 | 189 | 10.0 | 6 |
| `slow100ms_max` | 0 | 166564 | 246 | - | - | - | - | - | - | - | - |

I_VDD is the whole bench's supply current averaged over the window; I_load the four load inverters' share through `Vld`; I_gen = I_VDD - I_load. The count covers every full chop period in the window; the partial periods at the window edges are left out.

- **`slow100ms_max` did not pass:** did not reach the stop time 0.1011 s: last point 0.03116469; solver message `doAnalyses: TRAN:  Timestep too small; time = 0.0311647, timestep = 2.5e-19: trouble with node "xdut.ro2"`

The slow ramp's abort is in its quiet part, before the ring runs (VDD = 0.37 V). Three earlier attempts of this record's session aborted the same way at 29.0, 31.2 and 34.2 ms under the other Gear order and 1 us and 200 ns caps; `design/clock_gen-note.md` says what is known about it. The fast ramp crosses that voltage in one 20 ns step. **This is a failure of the third acceptance check of #97, not a result in either direction about the circuit at full rail.**

### fast10us: maximum step against half

| step | f_osc (kHz) | I_gen (uA) | points | wall (s) |
|---|---|---|---|---|
| 20 ns | 381.23 | 1.109 | 174498 | 644 |
| 10 ns | 379.20 | 1.099 | 207575 | 668 |

Halving the step moves the oscillator frequency by -0.53 % and the generator current by -0.96 %. The count itself is step-independent: both pass. The frequency is the count-derived value over the window, not a zero-crossing fit.

### Current against the design-note budget

The loaded generator draws 1.11 uA at 1.20 V and 27 C (`fast10us_max`), against the 1.0 uA budget of `design/ptat_ctat_core-note.md` for the oscillator and divider: over the budget by 109 nA. The load's gate charge is included, the load inverters' own current is not. A comparison, not a spec verdict.

## Reproducing

```sh
export PDK_ROOT=<open_pdks root>    # ihp-sg13g2 0.3.0
python3 sim/clock-gen/run.py generate
python3 sim/clock-gen/run.py local sim/clock-gen/_build/record fast10us max
python3 sim/clock-gen/run.py local sim/clock-gen/_build/record fast10us half
python3 sim/clock-gen/run.py local sim/clock-gen/_build/record slow100ms max
python3 sim/clock-gen/run.py record sim/clock-gen/_build/record 2026-12-28-tt-feasibility
```

Single decks run locally with `ngspice -b` (46 or later; this record: ngspice-47, IHP-Open-PDK 0.3.0, `tt`). `set num_threads=1` is in every deck: the OpenMP threads made a 3000-point probe 300 times slower on a loaded worker.

