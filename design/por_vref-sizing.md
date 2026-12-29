# `por_vref` — first-cut sizing note (issue #24)

A current-mode (Banba-type) reference on an `npn13G2` core, for the POR
threshold. **First cut**: nothing here is optimised, mismatch-checked or laid
out, and no spec row is claimed. Since issue #85 the block has a fourth port,
`nbias` (the `MND` diode, about 0.6 uA), which biases the temperature core
`ptat_ctat_core`; the device list is unchanged. Schematic: `por_vref.sch`; netlist:
`por_vref.spice` (regenerate or check from `design/`):

```
klt netlist por_vref.sch -o por_vref.spice --block --pdk ihp-sg13g2 \
    --rcfile xschemrc --relative-paths        # add --check to test for drift
```

## Topology

- **Core.** M1–M3 (PMOS 20u/2u, common gate `vg`). Q1 (`Nx=1`) with R2A to
  `VSS` on `na`; R1 in series with Q2 (`Nx=8`), with R2B to `VSS`, on `nb`.
  M3 drives R3 to make `vref`.
- **Amplifier.** NMOS pair MNA/MNB (8u/1u), PMOS mirror load MP1/MP2 (5u/2u),
  tail MT (4u/2u). CC (MIM 30u × 30u, about 1.4 pF) holds `vg` to `VDD`.
- **Tail bias.** MPC copies half the M1 current into the diode MND.
- **Startup.** Q3 shares Q1's base, so it conducts only when Q1 does.
  MSP1/MSP2 (1:2) copy its current into `su_s` against a weak pull-down
  (MSPD1–6, a long NMOS stack with gates at `VDD`). Until Q3 conducts, `su_s`
  is low, the inverter MSIP/MSIN drives `su_on` high and MSUSW pulls `vg` low.

**Why the startup senses the junction and not the total current.** The core
has a second degenerate state: current flows only in R2A/R2B, both junctions
are off, and the two amplifier inputs are equal. An earlier cut that released
the startup switch on total mirror current settled there on the 100 ms ramp
in a local probe. Sensing Q1's own current cannot be satisfied by resistor
current. That probe is design history, not a committed record.

## Bias and resistors (typical, 27 °C)

| Item | Value |
|---|---|
| ΔVBE (`Nx` 8:1) | ≈ 54 mV |
| R1 (`rppd`, w 0.5u, l 195u) | ≈ 100 kΩ |
| R2A, R2B (l 1850u) | ≈ 950 kΩ each |
| R3 (l 780u) | ≈ 401 kΩ |
| Junction current ΔVBE/R1 | ≈ 0.54 µA |
| Resistor current VBE/R2 | ≈ 0.68 µA |
| Branch current (M1 = M2 = M3) | ≈ 1.22 µA |
| `vref` ≈ (R3/R2)·(VBE + (R2/R1)·ΔVBE) | ≈ 0.50 V |

The unit resistances come from the PDK symbol's own expression.

## Expected headroom at VDD = 0.92 V, −40 °C (typical, DC operating point)

| Node | Volts | Headroom it leaves |
|---|---|---|
| `na` (= VBE of Q1) | 0.740 | M1 \|Vds\| = 0.18 V |
| `vref` | 0.499 | M3 \|Vds\| = 0.42 V |
| `vg` | 0.509 | M1–M3 \|Vgs\| = 0.41 V |
| `tail` | 0.455 | MNA/MNB Vgs = 0.29 V; MT Vds = 0.46 V |
| `vg` − `tail` | 0.054 | **MNA Vds: the tightest device** |

MNA is the limit: with `vg` set by the PMOS gate voltage and `tail` set by the
junction voltage, it has only about 54 mV at the release minimum when cold.
This shows up as the reference rising by about 2 % at 0.92 V in the DC sweep.
A second cut should buy this back (lower-threshold input arrangement, a
folded or level-shifted stage, or less PMOS overdrive).

## At +125 °C (typical, local debug probe)

VBE is about **0.512 V (Q1)** and **0.438 V (Q2)**, both below the model
card's 0.65 V floor, at about 0.75 µA each. **Every +125 °C result is an
extrapolation of the model.** These two values come from a typical-corner
operating-point probe; the other corners have not been run.

## Current budget

About 6.5 µA total at 1.2 V, 27 °C, typical: **about 65 % of the proposed
10 µA combined target**, which also has to cover the comparator, deglitch,
output stage and temperature sensor. Rough split: three core branches
3.7 µA; tail 0.6 µA; MPC 0.6 µA; Q3 0.54 µA; startup copy into the pull-down
and amplifier load account for the rest. Reducing it means longer resistors.

## Area (not laid out)

Resistor bodies total about 4.7 mm of 0.5 µm `rppd` (≈ 2300 µm² before
spacing); the MIM cap is 900 µm². Both are small against the proposed
0.04 mm² for the whole macro.

## Known limits of this cut

- No mismatch analysis: amplifier offset multiplies into `vref`, and the
  startup release threshold has not been checked against mismatch.
- The startup switch overshoots `vref` during the ramp; a comparator using
  this reference must not trust it until the loop has settled.
- Only monotonic ramps from a discharged start are benched. Brown-out dips and
  partial-discharge restarts are not covered.
- At +125 °C both junctions are below the model card's 0.65 V floor.
