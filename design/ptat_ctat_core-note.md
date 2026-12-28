# `ptat_ctat_core`: design note (issues #26 and #85)

An offset-cancelled PTAT/CTAT core on a `pnpMPA` pair. **Second cut**: nothing
here is optimised or laid out, and no spec row is claimed. Simulated numbers
are in `sim/temp-core/records/`; the first cut (`a72ccdf`) is frozen in
`sim/temp-core/first-cut/` for comparison. Schematic: `ptat_ctat_core.sch`; netlist:
`ptat_ctat_core.spice` (regenerate, or add `--check` to test for drift, from
`design/`):

```
klt netlist ptat_ctat_core.sch -o ptat_ctat_core.spice --block --pdk ihp-sg13g2 \
    --rcfile xschemrc --relative-paths
```

## Topology

- **Junctions.** Q1 (`pnpMPA`, `m=1`) and Q2 (`m=8`), base and collector at
  `VSS`. Each carries about 0.4 to 0.7 uA.
- **PTAT loop.** Three PMOS mirrors M1-M3. The amplifier forces `a` (Q1) equal
  to `b` (R1 in series with Q2), so `I = dVBE / R1`. The third branch drops
  `I` across R2 (11 x R1): `V_pt = (R2/R1) dVBE`, about 2.0 mV/K. CF (about
  7 pF) filters `pt`.
- **Cascodes.** MC1-MC3 hold all three mirror drains at about `VDD - 0.12 V`,
  whatever the branch voltage (`vc` from RC, MCB, MCS). Without them the PTAT
  gain moved by several per cent over temperature, because `pt` rises with
  temperature while the junction voltages fall. **Second cut:** the first cut
  dropped 0.16 to 0.27 V across RC, so at +125 C and 1.08 V the cascode above
  `pt` had 20 to 40 mV to work with and let the output mirror's drain sag; MCS
  now takes a quarter of the reference bias through RC (1530 um), and the drop
  is nearly temperature-independent.
- **PTAT buffer.** Chopped amplifier, PMOS output stage, Miller RZ-CM.
- **CTAT buffer.** The same amplifier without chopping, on the Q1 emitter.
- **Startup.** MSP copies half the mirror current into a 36-device NMOS stack
  (18 in the first cut, with a full-current copy). Until current flows,
  `su_on` is high and MSUSW / MSUSW2 pull `vg` low. There is no resistor path
  around the junctions, so zero current is the only state the detector has to
  exclude. The 36-device stack sinks about 60 nA at -40 C and 1.08 V against
  a 0.2 uA copy (a DC probe of the stack, not a record). Known limit, shared
  with the reference's startup: once `su_s` has risen to within a threshold of
  the rail the top device of the stack loses gate drive, so the startup cannot
  re-engage if the core ever loses its current after release; nothing in the
  bench does that.
- **Bias.** `nbias` is an input port from `design/por_vref.spice` (its `nbias`
  output, about 0.6 uA through a 4u/2u diode). It feeds the cascode-bias sink
  MCS (a quarter), both buffer tails (a quarter each) and both buffer output
  sinks (a half). The core amplifier keeps its own tail bias, a copy of the
  mirror current (MPC, MND at half the current): with the reference's constant
  bias its load sat about 20 mV away from the diode, and the loop's residual
  did not improve, so the current-density match of the first cut was kept.
- **Interface.** `nbias` comes from the reference; `chop`, `p1`, `p2`, `p3` are
  clock ports, driven by ideal rail-referenced sources in the bench. The
  oscillator and phase generator are not designed. The complements are made on
  chip. The bench simulates the reference and the core together (`Xref`,
  `Xdut`), so the two start-ups are coupled as they would be on die.

## Cancellation method: chopping plus dynamic element matching

**Chosen.** The whole core amplifier is mirrored each half chop period (input
chopper, load-diode selector and output selector), and the three mirrors are
rotated through the three branches.

**Why.**

- Chopping the amplifier averages out its input-pair *and* load mismatch
  without a sampling capacitor and without a time slot in which the loop is
  open. The loop stays continuous, and there is no stored value to droop at
  +125 C.
- Auto-zeroing needs a hold capacitor whose switch leakage and charge
  injection appear directly at the input, and either a second amplifier or a
  duty-cycled output. Both cost current and headroom at 1.08 V.
- Chopping does nothing for the mirrors, because they are outside the
  amplifier. DEM does: every mirror spends one third of the time in every
  branch, so a current-ratio error averages to zero to first order, including
  the output branch that sets the PTAT gain.

**What it does not cancel.** Systematic terms that do not reverse when the
amplifier is mirrored (finite loop gain, leakage on `vg`), buffer output-stage
errors beyond loop gain, resistor mismatch (trimmed only as far as it is a
pure gain), and junction mismatch, for which the PDK has no model.

**Costs seen in this cut.** Ripple on both outputs, and charge injection. The
rotation switches sit between the mirror drain and the cascode, where all three
branches are at the same voltage. An earlier cut with the switches on the
branch side moved charge between `a`, `b` and `pt` at every rotation and put
tens of kelvin of error on PTAT (local debug probes, design history, not a
record).

**Clock.** Chop period 5 us (200 kHz). DEM advances once per chop period, so a
full cancellation sequence is 15 us.

## Current and oscillator budget

| Item | At 1.2 V |
|---|---|
| Reference plus this core, measured together (`tt`, second cut, record) | 11.0 uA at 27 C and 12.0 uA at +125 C; the 25 C unit did not finish |
| The core's share, by difference from the reference's 5.8 to 7.4 uA (not measured separately) | roughly 4.5 to 5 uA at 27 C and 5 uA at +125 C |
| First cut core alone, for comparison | 6.5 uA at 27 C; 8.4 to 8.5 uA at +125 C |
| On-die oscillator (400 kHz) and phase divider | **1.0 uA, budget only, not designed or simulated** |

The combined row 6 proposal is 10 uA for the whole macro. Reference plus core
alone draw 11.0 uA at 27 C (record), before the reset path (6.35 uA released,
`por_reset-sizing.md`) and the oscillator. **The macro does not fit
row 6**; the record says so against the proposed bound. No change confined to
this core is expected to make it fit, since the reference (5.8 uA at least,
recorded), the reset path and the oscillator budget already add to more than
10 uA. Where the core's current went: the first cut
spent 3 uA on five bias consumers at the full PTAT current and 0.6 to 0.9 uA
on the RC branch; the second cut runs the buffers at a quarter and a half of
the reference bias, the cascode sink at a quarter, the startup copy at a half,
and the amplifier on a half-current copy of the mirror current.

## Results (`tt` unless the record says otherwise)

First cut, `sim/temp-core/records/2026-12-25-tt-local.md` (31 of 267 units):

- Error after the ideal 27 C gain trim at 1.20 V: -0.16 K at -40 C and +0.28 K
  at +125 C. Slope 2.0 mV/K.
- At 1.08 V and +125 C the error is -1.36 K, so supply dependence is the
  largest term seen so far.
- Startup at -40 C and 1.08 V did not finish in the simulator and is **not
  demonstrated**.

Second cut, `sim/temp-core/records/2026-12-28-second-cut-reread-local.md`
(supersedes `2026-12-28-second-cut-local`, same simulator outputs; partial;
the fleet refused every job, `batch_no_capacity`, and the rest ran here two
units at a time):

- The cascode above `pt` keeps about 150 mV at +125 C and 1.08 V and `sp`
  tracks `sa` to 1 mV, so the mirror and cascode no longer move the PTAT
  output with supply: the core's `pt` differs by about 1 mV between 1.08 and
  1.20 V at +125 C.
- Error after the ideal 27 C gain trim (`tt`): +0.6 K at -40 C and -2.0 K at
  +125 C at 1.20 V; -4.9 K at +125 C and 1.08 V (`ss` -6.7 K, `ff` -1.9 K).
  **Against the first cut's -0.16 / +0.28 K at 1.20 V and -1.36 K at 1.08 V
  this is worse, and the proposed +/-3 K bound is not met at +125 C.** The
  core itself is right (its `pt` differs by 1 mV between 1.08 and 1.20 V at
  +125 C); the buffered pin reads low because the shrunk PTAT buffer's own
  error (pin minus `pt`) grows from -2 mV at 27 C to -4 mV at +125 C and
  -11 mV at +125 C and 1.08 V. The buffer is the first thing to redo (its
  output stage at the first cut's current, or a higher-gain first stage); the
  second is the loop residual V(a) - V(b), about -1 mV against the first cut's
  -0.25 mV, whose temperature change adds error at both ends.
- The first cut's 1.08 V error, by term (its frozen netlist, idealised one
  limit at a time at `tt`, +125 C): of the -1.65 K the supply induces, only the
  cascode headroom is measured at both supplies, -1.03 K, which leaves -0.61 K
  without a share. The ideal PTAT buffer changes the 1.08 V error by +1.06 K
  and the ideal switches by +0.10 K; neither has a usable 1.20 V run, so these
  are single-supply observations, not supply-induced shares. The loop residual
  read from `ab` opposes with +0.26 K. No share is put on loop gain: the
  `fc_gain` idealisation did not finish, and it adds 10 V/V to the amplifier
  rather than multiplying its gain.
- Startup at -40 C and 1.08 V finishes on the `fast10us` ramp with the
  reference in the deck; the 100 ms ramp and the brown-out are in the record
  where they finished.

## Headroom at 1.08 V

The tight stacks are mirror, switch and cascode above Q1 at -40 C
(`VDD - V(a)` is about 0.25 V), and the NMOS tail under the PTAT buffer input
at -40 C (`pt` about 0.47 V). Raising the PTAT slope moves `pt` at +125 C toward
the top of the cascode; lowering it starves the buffer input when cold.

## Area (not laid out)

MIM capacitors: CC 58 um square (5 pF), CF 50 um (3.8 pF), two Miller caps
58 um (5 pF each), about 12 600 um2 in total against the first cut's 18 350.
That is still close to a third of the proposed 0.04 mm2 for the whole macro.
The Miller capacitors did not shrink: with a 10 pF load the second pole of a
class-A output stage is set by its current, and a smaller capacitor would need
a larger output current, not a smaller one.

## Known limits

- No mismatch sampling, no layout parasitics, no junction mismatch model.
- Switches, dummies and clock non-overlap are not optimised.
- Gain trim is assumed ideal and continuous; there is no trim network.
- Ideal clocks: oscillator start-up, frequency spread and phase skew are not
  covered.
- The `pnpMPA` model aborts ngspice ("timestep too small") in some cases even
  with the solver aids listed in the record; with the reference in the deck its
  `npn13G2` junctions can stop the run on the VBIC self-heating limiter, and
  the second solver setting simulates them without self-heating (under 1 uA
  each). The record names every unit that did not finish.
- In this model set a PMOS wider than about 20 um carries far less current than
  its width predicts (a local `.op` probe at 125 C: 20u/1u 2.4 uA, 40u/1u
  0.35 uA at the same gate voltage). Every PMOS here is 20 um or narrower; a
  wider device must be made of parallel 20 um units.
