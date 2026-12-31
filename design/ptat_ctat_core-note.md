# `ptat_ctat_core`: design note (issues #26, #85 and #136)

An offset-cancelled PTAT/CTAT core on a `pnpMPA` pair. **Second cut, PTAT
buffer resized** (issue #85), with a current-limited mirror copy
biasing the core amplifier tail (issue #136). Nothing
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
  **Resized** after the second cut: at +125 C and 1.08 V the input pair had
  only about 0.06 to 0.11 V of drain-source voltage, and the pin read 11 mV
  below `pt`. A smaller input pair (`BMN1/2` 16u to 4u, so its source sits
  lower) and a load and output device sized so the two first-stage drains sit
  at the same voltage (`BMP1/2` 5u to 2.5u, `BMPO` 10u to 20u) bring pin minus
  `pt` to within 0.5 mV in the finished `tt` runs, at the same current.
  The match of those drains was tuned on the PDK models; mismatch is not
  sampled.
- **CTAT buffer.** The same amplifier without chopping, on the Q1 emitter.
- **Startup.** MSP copies half the mirror current into a 36-device NMOS stack
  (18 in the first cut, with a full-current copy). Until current flows,
  `su_on` is high and MSUSW / MSUSW2 pull `vg` low. There is no resistor path
  around the junctions. The detector acts only at zero current (see
  **Second loop state** below). The 36-device stack sinks about 60 nA at
  -40 C and 1.08 V against
  a 0.2 uA copy (a DC probe of the stack, not a record). Known limit, shared
  with the reference's startup: once `su_s` has risen to within a threshold of
  the rail the top device of the stack loses gate drive, so the startup cannot
  re-engage if the core ever loses its current after release; nothing in the
  bench does that.
- **Bias.** `nbias` is an input port from `design/por_vref.spice` (its `nbias`
  output, about 0.6 uA through a 4u/2u diode). It feeds the cascode-bias sink
  MCS (a quarter), both buffer tails (a quarter each) and both buffer output
  sinks (a half). MPC copies half the PTAT branch current through RLIM into
  diode-connected MND. MND biases XAMT at twice the copy current while both
  NMOS devices have headroom.
- **Second loop state (issue #136).** The original tail copied the
  mirror current directly (MPC, MND), to keep the first stage's load at the mirror's
  current density. At low supply and cold that was positive feedback: with
  `vg` low the mirrors and so the tail ran high, the diode load pulled its node
  and the tail down until the NMOS pair was in triode, and the output followed
  the tail instead of the inputs. It held V(a) - V(b) at -173 mV at -40 C,
  1.08 V. The resize record reports that the `slow100ms` ramp ended there.
  Moving the tail to `nbias` in netlist `72b18554` removed that crossing
  at all three cold points swept but lost the tail's temperature tracking.
  RLIM (300 × 0.5 µm high-resistance poly, about 0.89 MΩ nominal) restores
  the copy path. As current rises, the voltage drop across RLIM raises MPC's
  drain toward its source and takes MPC out of saturation. The voltage
  available from VDD to the MND gate bounds the resistor current.
- **Interface.** `nbias` comes from the reference; `chop`, `p1`, `p2`, `p3` are
  clock ports, driven by ideal rail-referenced sources in this core's benches.
  The oscillator and phase generator that drive them on chip are
  `design/clock_gen.spice` ([note](clock_gen-note.md)), simulated with the
  core's switch-gate load and, at one point, with the core itself (see Known
  limits for what that does not cover). The complements are made on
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

**Clock.** The benches use a chop period of 5 us (200 kHz). DEM advances once
per chop period, so a full cancellation sequence is 15 us. The clock generator
runs at 190.44 kHz at `tt`, 27 C, 1.20 V and 102 to 323 kHz over the grid
points where it runs. Ideal clocks at half and twice the nominal chop
frequency (100 and 400 kHz, `tt`, 1.20 V, -40/27/125 C), on the resized buffer
before the tail change (`e084f255`), move the PTAT error, under the
nominal-clock trim, by -0.21 to +0.44 K and `CTAT` by at most 0.03 mV
([record](../sim/temp-core/records/2026-12-30-tt-chop-sweep-resized-digest.md)).

## Current and oscillator budget

| Item | At 1.2 V |
|---|---|
| Reference plus core with RLIM (`tt`, `877737e5`, [limited-tail record](../sim/temp-core/records/2026-12-31-limited-tail.md)) | 11.00 µA at 27 °C and 12.04 µA at +125 °C. |
| Reference plus the core with the tail on `nbias` (`tt`, `72b18554`, [lock-up record](../sim/temp-core/records/2026-12-29-slow-ramp-lockup.md)) | 10.73 uA at 27 C and 11.49 uA at +125 C. The 25 C point is open. |
| Reference plus the core before the tail change (`tt`, `e084f255`, [resize record](../sim/temp-core/records/2026-12-29-buffer-resize.md)) | **Provisional** values of 10.98 uA at 25 C (diagnostic `selft=0` only), 11.00 uA at 27 C and 12.05 uA at +125 C. |
| Provisional estimate of the earlier core's share, using the resize subtotal and the separate reference run | roughly 4.5 to 5 uA at 27 C and 5 uA at +125 C |
| First cut core alone, for comparison | 6.5 uA at 27 C; 8.4 to 8.5 uA at +125 C |
| On-die oscillator and phase divider, loaded with the core's switch gates (`tt`, 27 C, [two-step record](../sim/clock-gen/records/2026-12-29-tt-two-steps.md)) | **1.108 uA against a 1.0 uA budget: a miss** (1.098 uA at half the step) |
| The same over corners, 27 C ([grid record](../sim/clock-gen/records/2026-12-29-grid-99pt.md), `fast10us`) | 0.85 to 1.52 uA; over 1.0 uA at 9 of 11 corners |

The resize archive has no runner stdout hash for any of the three current
values. Its circuit titles identify the unit but omit the deck digest, so
the transcripts cannot be tied to the resized netlist and solver settings.

Proposed row 6 budgets 10 uA for the whole macro. At `tt`, 27 C, 1.20 V,
adding the RLIM design's 11.00 µA subtotal, 6.35 µA for the released reset
path (`por_reset-sizing.md`) and 1.108 µA for the clock generator gives an
**18.46 µA estimate** from separate runs. The reference-biased tail gave
18.19 µA. The provisional 11.00 uA subtotal
before the tail change gave an estimate of 18.46 uA. Even the separate
reference result (at least 5.8 uA), reset-path current and clock generator
alone already sum to more than 10 uA. The first cut
spent 3 uA on five bias consumers at the full PTAT current and 0.6 to 0.9 uA
on the RC branch; the second cut runs the buffers at a quarter and a half of
the reference bias, the cascode sink at a quarter, the startup copy at a half,
and the amplifier tail from the limited copy of the core mirror current.

## Results (`tt` unless the record says otherwise)

With RLIM in the copy branch, the signed error at +125 °C is −0.31 K at
1.08 V and −0.98 K at 1.20 V after a single gain trim at 27 °C / 1.20 V.
The rerun of the reference-biased tail on the same bench gives −3.46 K and
−3.73 K. At −40 °C / 1.08 V, the slow ramp, fast ramp and brown-out
finish active at `tt`, `ss` and `ff`. The slow-ramp measurements used backward
Euler, 100 fF of shunt capacitance per node and a 1 µs maximum step.
The fleet could not launch the other 78 slow points. [Limited-tail record](../sim/temp-core/records/2026-12-31-limited-tail.md)

With the tail on `nbias` (`72b18554`, [lock-up record](../sim/temp-core/records/2026-12-29-slow-ramp-lockup.md)):

- At -40 C and 1.08 V the `slow100ms` ramp ends active at `tt` on solver
  attempt 5 (`cshunt=1e-13`, self-heating kept). The `ss` and `ff` runs
  did not finish. The other 78 of 81 slow-ramp units were not run.
  `fast10us` and brown-out end active at all three corners at that point.
- **The tail change costs accuracy.** At `tt`, +125 C the error after trim is
  -3.46 K at 1.08 V and -3.73 K at 1.20 V, outside the proposed +/-3 K.

Resized buffer before the tail change (`e084f255`, [resize record](../sim/temp-core/records/2026-12-29-buffer-resize.md)).
The fleet transcripts for the comparison at +125 C and the slow-ramp
lock-up lack runner stdout hashes and deck digests in their titles.
These comparisons are provisional.

- Error after the ideal gain trim at +125 C: -0.31 K at 1.08 V and -0.99 K at
  1.20 V (second cut as merged: -4.93 and -2.03 K). Over the 24 of 27
  `tt`/`ss`/`ff` points that finished: -2.65 to +1.92 K. Three -40 C points
  have no result, so the proposed +/-3 K is not shown at them.
- The provisional 10.98 uA subtotal at 25 C (diagnostic model) exceeds the
  10 uA of proposed row 6 before adding the reset path and oscillator.
- The `slow100ms` ramp at -40 C and 1.08 V ended in the high-current state
  (issue #136). The second cut as merged did the same.

First cut, `sim/temp-core/records/2026-12-25-tt-local.md` (31 of 267 units):

- Error after the ideal 27 C gain trim at 1.20 V: -0.16 K at -40 C and +0.28 K
  at +125 C. Slope 2.0 mV/K.
- At 1.08 V and +125 C the error is -1.36 K, so supply dependence is the
  largest term seen so far.
- Startup at -40 C and 1.08 V did not finish in the simulator and is **not
  demonstrated**.

The partial second-cut record uses the same archived simulator outputs.
All 26 second-cut results used `selft=0` on the three reference junctions.
The conclusions below describe that diagnostic model. All 26 units remain
open for schematic-model retries. [Second-cut record](../sim/temp-core/records/2026-12-28-second-cut-model-evidence.md)

- The cascode above `pt` has about 150 mV at +125 C and 1.08 V, and `sp`
  tracks `sa` to 1 mV. The unbuffered `pt` differs by about 1 mV between
  1.08 and 1.20 V at +125 C.
- Error after the ideal 27 C gain trim (`tt`): +0.6 K at -40 C and -2.0 K at
  +125 C at 1.20 V; -4.9 K at +125 C and 1.08 V (`ss` -6.7 K, `ff` -1.9 K).
  The diagnostic error at `tt` and `ss` exceeds the proposed +/-3 K bound
  at +125 C and 1.08 V. At `tt` the first cut measured -0.16 / +0.28 K at
  1.20 V and -1.36 K at 1.08 V. The buffered pin reads low as the PTAT buffer's
  error (pin minus `pt`) grows from -2 mV at 27 C to -4 mV at +125 C and
  -11 mV at +125 C and 1.08 V. The buffer is the first thing to redo (its
  output stage at the first cut's current, or a higher-gain first stage); the
  second is the loop residual V(a) - V(b), about -1 mV against the first cut's
  -0.25 mV, whose temperature change adds error at both ends.
- Startup at -40 C and 1.08 V finished with active bias on the diagnostic
  `fast10us` ramp at `tt`, `ss` and `ff`. The schematic-model startup
  and the 100 ms ramp and brown-out at that point remain open.

The frozen first cut's paired experiment at `tt` and +125 C raises the
mirror, cascodes, bias copy, startup and amplifier PMOS rail by 0.24 V.
The combined effect is -1.03 K out of the -1.65 K supply-induced error.
Subtracting that combined effect leaves -0.61 K. The full -1.65 K remains
unassigned to individual terms. The loop residual contributes +0.26 K
before the lift and +0.10 K after it. At 1.08 V alone, the ideal buffer
changes the error by +1.06 K and ideal switches by +0.10 K. The gain
experiment adds 10 V/V and has no completed pair from which to estimate an
isolated loop-gain share.

## Headroom at 1.08 V

The tight stacks are mirror, switch and cascode above Q1 at -40 C
(`VDD - V(a)` is about 0.25 V), and the NMOS tail under the PTAT buffer input
at -40 C (`pt` about 0.47 V). Raising the PTAT slope moves `pt` at +125 C toward
the top of the cascode; lowering it starves the buffer input when cold.

## Area (not laid out)

MIM capacitors: CC 58 um square (5 pF), CF 50 um (3.8 pF), two Miller caps
58 um (5 pF each), about 12 600 um2 in total against the first cut's 18 350.
That is still close to a third of the proposed 0.04 mm2 for the whole macro.
The body of the new RLIM resistor adds 150 µm² before contacts and routing.
The Miller capacitors did not shrink: with a 10 pF load the second pole of a
class-A output stage is set by its current, and a smaller capacitor would need
a larger output current, not a smaller one.

## Known limits

- No mismatch sampling, no layout parasitics, no junction mismatch model.
- Switches, dummies and clock non-overlap are not optimised.
- Gain trim is assumed ideal and continuous; there is no trim network.
- The error and current results above use ideal clocks. The real generator
  is covered by its own records (`sim/clock-gen/records/`) and by one
  comparison with the core at `tt`, 27 C, 1.20 V
  ([record](../sim/temp-core/records/2026-12-29-tt-real-clock-fleet.md):
  -0.212 mV PTAT and -0.004 mV CTAT against matched ideal clocks, within
  1 mV). What those do not cover:
  - That comparison used the second-cut core netlist (`7f1d04b8`) only.
    The switch-gate load in the clock records is the same for that netlist,
    the resized buffer (`e084f255`), the reference-biased tail (`72b18554`)
    and the limited mirror copy (`877737e5`). The load SHA-256 starts with
    `6b2adaa5`.
  - The clock generator's 100 ms supply ramp has not completed at any point
    ([last attempt](../sim/clock-gen/records/2026-12-29-tt-slow-ramp-long-budget.md)).
  - At `ff` and `bcs`, +125 C the generator's phases overlap and it does not
    work (issue #135).
  - No mismatch sampling and no layout parasitics for the generator either.
- The `pnpMPA` model aborts ngspice ("timestep too small") in some cases even
  with the solver aids listed in the record; with the reference in the deck its
  `npn13G2` junctions can stop the run on the VBIC self-heating limiter, and
  the second solver setting simulates them without self-heating (under 1 uA
  each). The record names every unit that did not finish.
- In this model set a PMOS wider than about 20 um carries far less current than
  its width predicts (a local `.op` probe at 125 C: 20u/1u 2.4 uA, 40u/1u
  0.35 uA at the same gate voltage). Every PMOS here is 20 um or narrower; a
  wider device must be made of parallel 20 um units.
