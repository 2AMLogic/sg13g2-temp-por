# `clock_gen`: first-cut design note (issue #84)

A relaxation oscillator and phase divider for `ptat_ctat_core`: **first cut**,
drawn and netlisted, with a bench, but **no recorded result**: the transient of
this cut does not yet finish under any solver setting tried, see [Known
limits](#known-limits). Schematic: `clock_gen.sch`; netlist: `clock_gen.spice`
(regenerate, or add `--check` to test for drift, from `design/`):

```
klt netlist clock_gen.sch -o clock_gen.spice --block --pdk ihp-sg13g2 \
    --rcfile xschemrc --relative-paths
```

## Topology

- **Oscillator.** A self-biased inverter I1 (`x` to `y`, PMOS 1.35/2, NMOS
  0.15/2) with `rppd` R (1.2 MOhm) from `y` back to `x`, MIM `CX` (0.8 pF) at
  `x`, and a second inverter I2 (`y` to `z`) whose output is coupled to `x`
  through MIM `CC` (0.39 pF). `z` is the oscillator; `clk = not z` and
  `clkb = not clk` are buffered for the first flip-flop.
- **Divider.** `chop` is `z` through a divide-by-two (a transmission-gate
  master-slave D flip-flop with `D = not Q`). The three rotation phases come
  from two more flip-flops on `chop`: `Q1` toggles every chop and
  `Q2 = Q1 xor Q2`, so the count runs 00, 10, 01 and returns; `11` goes to
  `00` in one chop. Every one of the four states decodes to exactly one phase
  (`r1 = Q1 nor Q2`, `r2 = Q1 and not Q2`, `r3 = Q2`), so the divider has no
  illegal state by construction.
- **Overlap killer.** Each output is `rk and not rj and not rl` (NAND plus two
  inverters), so at most one phase is high whatever the decode skew: the
  handover is break-before-make by logic, not by matched delays.
- **Interface.** `vdd vss chop p1 p2 p3`, the four clock ports of
  `ptat_ctat_core`. 123 MOSFETs, two MIM capacitors and one resistor.

## Required relation between the phases (written down before any run)

A phase is **high** at `VDD / 2`. The core's DEM switches are transmission
gates on the mirror drains: two phases high at once cross-connects the three
switch nodes (each mirror drain to two branches), and no phase high leaves
every mirror drain open, which stops all three branch currents.

- **Overlap** (two or more phases high): **at most 1 ns per handover.** The
  element-matching average assumes each mirror spends exactly one third of a
  sequence in each branch; 1 ns is under 0.04 % of the fastest chop period the
  core is to be tested at (2.5 us). The cascodes hold the branch currents
  while two switches on one drain share it, so a brief overlap is not the
  damaging case.
- **Dead time** (no phase high): **at most 5 ns per handover.** During it the
  branch currents stop; at the largest branch current (about 0.7 uA, 125 C) a
  5 ns gap removes 3.5 fC from each emitter node. There is no lower bound: the
  ideal-clock reference of `sim/temp-core` has none (its phases cross at one
  instant). The divider's own dead time is a few gate delays.

Any time with no phase, or more than one, outside these limits is a miss.
`sim/clock-gen/run.py` measures the crossings of `p1` to `p3` and the fraction
of the window with none or two high (`dead`, `two`), and carries the limits as
constants.

## Start-up

- **Oscillator.** The only DC solution is `x = y = V_M(I1)`, with `z = I2(y)`
  and no current in R; it is **unstable**: a step at `z` reaches `x` through
  `CC` with the sign that reinforces it, and the loop gain around
  `x -> I1 -> y -> I2 -> z -> CC -> x` is `A1 * A2 * CC / (CC + CX)`, far above
  one for any CMOS inverter pair. Below the supply at which the inverters have
  gain the loop gain is below one and the circuit sits quiet; nothing is
  latched either way, and the ramp itself perturbs the equilibrium. So the
  oscillator has no state to start from and needs no start-up path. This is an
  argument, not a recorded result: every point still has to show `x` swinging
  about `V_M` and `z` reaching both rails.
- **Divider latches.** A two-inverter latch started with every node at 0 V
  rises symmetrically and settles exactly on its metastable point, where it
  stays in a deterministic simulator (in silicon noise resolves it in
  nanoseconds). Each latch's hold inverter is therefore 0.6 times the strength
  of its main inverter: at power-up the weaker-driven node lags, the other
  crosses first, and the latch leaves the metastable point on its own. The
  first cut of the divider without this sat mid-rail and drew 11 uA.

## Current and the 1.0 uA budget

Not recorded. In local probes at `tt`, 27 C, 1.20 V, over a 20 us window, the
total supply current of oscillator and divider (no load) came out between
1.0 and 2.1 uA depending on the solver setting (design history, not a record).
The inherent cost is the charge that `CC` takes from I2 each cycle and the
charge through R: about `2 f (CC VDD + (CC + CX) dV)` with `dV = VDD CC /
(CC + CX)`, which is 0.7 to 0.8 uA at 400 kHz for the values above. **This cut
is likely to miss the 1.0 uA budget once it is measured; a second cut should
start from a larger R and a smaller CC, which costs resistor area.**

## Frequency

Not recorded. Local probes gave `z` between 370 and 500 kHz for
`R = 1.2 MOhm` depending on solver setting (see below); the spread with supply
and corner has not been measured. The core's tolerance to chop frequency has
not been tested.

## Known limits

- **No result.** `python3 sim/clock-gen/run.py local OUT ''` writes the decks;
  every unit aborted with "timestep too small" in the attempts made, at `y`,
  `clk`, `clkb`, `d`, `chop` or `chopb`, under 15 solver settings (cshunt 1 fF
  to 100 fF, trapezoidal and Gear, `itl4` 20 to 100, `reltol` 1e-2, `gmin`
  1e-10, 50 ns to 500 ns maximum step). A transient that does not finish is not
  a result in either direction.
- **Spurious state changes.** In transients that ran for part of the hold, the
  flip-flops changed state at a few points with no clock edge (the step
  collapsed to about 2 ns and the solver landed in the other latch state), and
  the chop edges were irregular. 100 fF of `cshunt` removes the aborts but
  adds trapezoidal ringing on every gate and several uA of artificial supply
  current.
- **Step sensitivity.** The kick through `CC` lasts about 30 ns; at a 500 ns
  maximum step it is under-resolved and the frequency moves by 25 % between
  settings. The campaign needs a converged step before its frequencies mean
  anything.
- **Not yet done from the issue:** frequency, start-up, current and overlap at
  the 99 points; the core driven by the real phases against the ideal clocks
  (tolerance set at +/-1 mV on the PTAT and CTAT means over four whole
  sequences); the core at half and twice the nominal chop; the switch-gate load;
  the 100 ms ramp (an estimated 27 core-hours on this fleet image, as the
  oscillator runs from about 0.8 V up).
- No mismatch sampling, no layout parasitics. The resistor's own capacitance
  (included in the `rppd` model) is a large part of the capacitance at `x`.

## Alternatives tried before this one (design history, not a record)

Local probes at `tt`, 27 C, 1.20 V, all from a discharged rail:

1. **Schmitt trigger with parallel feedback** (feedback PMOS and NMOS across
   the output inverter's devices, gates at the inverted output). Proper
   hysteresis, but with `x` at a rail the feedback device fights the input
   device directly; at `VDD` near threshold the wrong output state exists and
   the circuit sat on the separatrix (the solver stopped at `z`).
2. **Schmitt trigger with series feedback** (the feedback devices at the rail
   side). No hysteresis: the rail-side devices sit in triode and cannot move
   the trip point. It behaved as a plain inverter and locked at `z = x`.
3. **"Cut and keep" Schmitt** (the input inverter's sources switched by the
   output, a weak device keeping a path). The output droops gradually near the
   trip, so with R from output to input the circuit finds a stable balance at
   `z = x` below the output inverter's threshold; the same in the other state,
   and a two-inverter version has a stable balance in the dead zone between the
   thresholds.
4. **Classic six-transistor Schmitt** (feedback devices from the chain midpoints
   to the output). Feedback devices at half the input strength gave no
   hysteresis; at equal strength the transfer curve was still single-valued,
   because at the trip the input device sits at its threshold where its
   transconductance is small. Every one of these stalls because R ties `x` to
   `z` at DC and any non-regenerative intermediate level is a stable balance.

The lesson for a second cut: the timing element's output must snap through a
regeneration that does not depend on a second threshold, or the RC must not be
closed through the output (for example a comparator with a current-source
ramp, which needs a bias and therefore a start-up path).
