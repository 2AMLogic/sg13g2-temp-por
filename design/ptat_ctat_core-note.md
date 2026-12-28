# `ptat_ctat_core`: first-cut design note (issue #26)

An offset-cancelled PTAT/CTAT core on a `pnpMPA` pair. **First cut**: nothing
here is optimised or laid out, and no spec row is claimed. Simulated numbers
are in `sim/temp-core/records/`. Schematic: `ptat_ctat_core.sch`; netlist:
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
- **Cascodes.** MC1-MC3 hold all three mirror drains at about `VDD - I*RC`,
  whatever the branch voltage (`vc` from RC, MCB, MCS). Without them the PTAT
  gain moved by several per cent over temperature, because `pt` rises with
  temperature while the junction voltages fall.
- **PTAT buffer.** Chopped amplifier, PMOS output stage, Miller RZ-CM.
- **CTAT buffer.** The same amplifier without chopping, on the Q1 emitter.
- **Startup.** MSP copies the mirror current into a long NMOS stack. Until it
  flows, `su_on` is high and MSUSW / MSUSW2 pull `vg` low. There is no
  resistor path around the junctions, so zero current is the only state the
  detector has to exclude. The stack is 18 devices long so that the cold branch
  current (about 0.4 uA) stays well above the pull-down at every supply. An
  earlier 6-device stack left the switch partly on at -40 C and 1.2 V, fighting
  the loop (supply current about 14 uA; local debug probe, not a record). The
  margin has only been checked where the record has results.
- **Interface.** `chop`, `p1`, `p2`, `p3` are clock ports, driven by ideal
  rail-referenced sources in the bench. The oscillator and phase generator are
  not designed. The complements are made on chip.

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

| Item | Budget at 1.2 V, 27 C |
|---|---|
| This core with both buffers and startup (`tt`) | 6.5 uA measured; 8.4 to 8.5 uA at +125 C |
| On-die oscillator (400 kHz) and phase divider | **1.0 uA, budget only.** A first cut is drawn (`clock_gen-note.md`, issue #84); it has no recorded result and is likely to miss this budget |

The combined row 6 proposal is 10 uA for the whole macro, and the #24 reference
alone uses about 6.5 uA. **This first cut does not fit that budget together
with the reference and oscillator.** The first places to look are sharing the
reference's bias, the two output stages, and the startup and cascode-bias
branches.

## First results (`tt` only)

From `sim/temp-core/records/2026-12-25-tt-local.md`, which is partial (31 of
267 units; no other corner):

- Error after the ideal 27 C gain trim at 1.20 V: -0.16 K at -40 C and +0.28 K
  at +125 C. Slope 2.0 mV/K.
- At 1.08 V and +125 C the error is -1.36 K, so supply dependence is the
  largest term seen so far. A second cut should look there first.
- Startup at -40 C and 1.08 V did not finish in the simulator and is **not
  demonstrated**.

## Headroom at 1.08 V

The tight stacks are mirror, switch and cascode above Q1 at -40 C
(`VDD - V(a)` is about 0.25 V), and the NMOS tail under the PTAT buffer input
at -40 C (`pt` about 0.47 V). Raising the PTAT slope moves `pt` at +125 C toward
the top of the cascode; lowering it starves the buffer input when cold.

## Area (not laid out)

MIM capacitors: CC 82 um square, CF 70 um, two Miller caps 58 um, about
18 000 um2 in total. That is close to half of the proposed 0.04 mm2 for the
whole macro, and a second cut should reduce it.

## Known limits

- No mismatch sampling, no layout parasitics, no junction mismatch model.
- Switches, dummies and clock non-overlap are not optimised.
- Gain trim is assumed ideal and continuous; there is no trim network.
- Ideal clocks: oscillator start-up, frequency spread and phase skew are not
  covered.
- The `pnpMPA` model aborts ngspice ("timestep too small") in some cases even
  with the solver aids listed in the record; the record names every unit that
  did not finish.
