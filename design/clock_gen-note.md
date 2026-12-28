# `clock_gen`: oscillator and phase divider (issue #97)

A loaded clock generator for `ptat_ctat_core` whose transient completes in
ngspice and counts by two: `osc` near 400 kHz, `chop` at half of it, and the
one-hot phases `p1 -> p2 -> p3` advancing once per chop period. **tt
feasibility only** (27 C, 1.20 V): the results are in `sim/clock-gen/records/`,
nothing here is optimised or laid out, no spec row is claimed, and mismatch
was not sampled. The ring alone runs at 397.9 kHz; in the bench deck, whose
solver adds 10 fF to every node, it runs at 381 kHz (20 ns step) and 379 kHz
(10 ns step). Schematic: `clock_gen.sch`; netlist: `clock_gen.sp`
(regenerate, or add `--check` to test for drift, from `design/`):

```
klt netlist clock_gen.sch -o clock_gen.spice --block --pdk ihp-sg13g2 \
    --rcfile xschemrc --relative-paths
```

The schematic is written from a device list (every device drawn with its pins
labelled, no wires), so the netlist is one device per line in a fixed order.

## Topology

- **Oscillator.** Five capacitor-loaded inverters (PMOS 0.30/12, NMOS
  0.15/12, a 12.5 um square `cap_cmim` at every node, about 235 fF). The
  first stage's NMOS is 0.18 um wide: a ring started from the discharged rail
  rises through its symmetric metastable state, and the asymmetry is what
  breaks it. Three inverters (0.3/2, then 1/0.5, then 3/0.13) buffer the first
  node to `osc`; an inverter gives `oscb`. The long channels make the ring's
  edges slow (hundreds of ns), which is what keeps its crowbar current small
  and its period well resolved at a 20 ns step.
- **Divider: C2MOS latches only.** A latch is a clocked inverter of four
  devices (PMOS 0.6/1, NMOS 0.3/1) with a 30 fF MIM capacitor at its output.
  While its clock is high it inverts its input; while the clock is low every
  device is off and the output holds on the capacitor. There is **no
  cross-coupled pair and no transmission gate anywhere**: a latch has one
  driven node, its state is a capacitor voltage, and the Newton iteration at a
  clock edge has one solution, not two basins to fall into. The two earlier
  cuts (`b55cb7b`, the Builder report on #88) both failed on regenerative
  latches. `chop` comes from a master-slave pair on `osc` with its output
  inverted back to its input: it toggles at every `osc` falling edge. The
  phases come from three master-slave pairs on `chop` (`chopb` from an
  inverter) that sample at the rising edge, wired as a one-hot ring counter:
  `d1 = q1 nor q2`, `d2 = q1`, `d3 = q2`. Every one of the eight states
  reaches the one-hot cycle within two clocks (`000 -> 100`; `110 -> 011 ->
  001`; `101 -> 010`; `111 -> 011`), so the counter needs no reset and the
  all-zero state it starts from is one of them.
- **Outputs.** `chop` through a 4/0.13 + 2/0.13 inverter (it drives the
  counter's six clock gates, `chopb` and the core's sixteen switch gates);
  each `pk` through two inverters (1/0.13, then 2/0.13 + 1/0.13) because the
  latch output inverts. 85 devices: 66 MOSFETs (10 ring, 8 buffer, 32 latch,
  4 NOR, 10 output, 2 `chopb`) and 19 MIM capacitors.

## Start-up

The ring's only DC solution is every node at the one input that equals its
own output, which is unstable once the stage gain exceeds 1.238
(`1 / cos(pi / 5)`), and the ramp itself lifts the ring through it; the
first-stage asymmetry decides which way it leaves. On the 10 us ramp the first
full oscillator period ends about 1 us after the rail is reached. The
divider latches are dynamic, so they hold no state to start from: `chop`
toggles from its first clock and the counter leaves its all-zero state on
the first chop rising edge. This is an argument plus the recorded waveforms,
not a stuck-state proof (that is #88's).

## Why this cut simulates and the earlier ones did not

- **No regenerative element.** A cross-coupled latch at a clock edge has two
  consistent solutions for almost the same capacitor voltages, and at a step
  much longer than its transition the Newton iteration lands in either.
- **Hold capacitors.** 30 fF at every latch output makes the state a
  capacitor voltage that a 20 ns step cannot flip: the devices drive about
  3 to 10 uA, so the node moves about 0.2 to 0.7 V per step at most, and the
  solver has to follow it.
- **Solver.** The deck needs first-order Gear (`method=gear maxord=1`), 10 fF
  of `cshunt` and `abstol=1e-9`. The stack mid-nodes of a C2MOS latch (the
  node between its two series devices) are near-floating while the latch is
  opaque, and ngspice-47's second-order Gear and trapezoidal both abort on
  them with "timestep too small" at a ring, buffer or latch node, in the
  quiet ramp as well as while the clock runs, at every other setting tried
  (`sim/clock-gen/record.py` lists them). The `cshunt` stands in for those
  nodes' junction and overlap capacitance and costs about 5 % of frequency
  (the ring alone runs at 397.9 kHz without it). The bench states the solver
  and the step scheme before the run.

## Current

Measured in the bench at 1.20 V and 27 C over the 1 ms window (fast ramp):
the whole bench draws 1.16 uA (`fast10us_max`) and 1.15 uA (`fast10us_half`);
the four load inverters take 0.05 uA of that, so the loaded generator draws
**1.11 and 1.10 uA**, gate charge of the core's switch inputs included. The
ring is most of it: five 235 fF nodes charged to 1.2 V at 380 kHz is
0.54 uA, and the rest is crowbar current in the slow edges and the output
drivers. The 1.0 uA budget of `ptat_ctat_core-note.md` is for the oscillator
and divider alone; this cut is **over it by about 0.1 uA** before the core
load's own current. The first places to look are three stages with larger
capacitors, and a weaker `chop` driver.

## The 100 ms ramp does not complete

The slow ramp aborts in its quiet part, before the ring runs: "timestep too
small" at a ring node (`ro2`) at VDD = 0.37 to 0.41 V (29 to 34 ms), under
first-order and second-order Gear, at 1 us and at 200 ns steps, with the
same 10 fF `cshunt`. The fast ramp crosses that voltage in one 20 ns step
and never sees it; the ring alone passes it at 200 ns steps (a 30 ms ramp
probe, 80 000 points), so it is the divider's analog state at a low rail
(its latches partly transparent, their nodes at pA balance points) that the
solver cannot carry through a long stretch of coarse steps. At 20 ns the
quiet part would be about 4 million points, which was not run. The record
quotes the abort; #88 should start from it.

## Known limits

- `tt`, 27 C, 1.20 V only; no mismatch, no other corner, no layout
  parasitics. The frequency's supply and corner spread is not measured.
- The latches hold on 30 fF with no keeper: the low level drifts about
  0.1 V/s at 27 C (pA leakage), which the 2.5 us half periods do not see,
  but 125 C is not shown. A keeper is regenerative and was left out on
  purpose; #88 measures the dead time and overlap this cut hands over.
- The ramp's low part is simulated at a 200 ns step (the ring does not run
  below about 0.9 V); the fine step starts at 0.96 V.
- `chop` changes at `osc` falling edges and the phases at `chop` rising
  edges, a few ns after the crossing; the core's ideal clocks change all four
  at one instant.
