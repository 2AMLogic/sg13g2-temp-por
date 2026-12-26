# `por_reset` — first-cut reset path (issue #25)

Divider, comparator with hysteresis, deglitch filter and push-pull `RST_N`
driver on `sg13_lv` devices, for the 1.2 V core rail. **First cut**: nothing
here is optimised, mismatch-checked or laid out, and no spec row is claimed.
Schematic: `por_reset.sch`; netlist: `por_reset.spice` (regenerate or check
from `design/`):

```
klt netlist por_reset.sch -o por_reset.spice --block --pdk ihp-sg13g2 \
    --rcfile xschemrc --relative-paths        # add --check to test for drift
```

Benches and the record: `sim/reset-path/` (`run.py`, `records/`). Every number
quoted below is a hand estimate at `tt`, 27 °C, 1.2 V unless a record is cited.

## Topology

- **Divider.** `RTP` (192 kΩ) from `vdd` to `vsense`; `RB` (600 kΩ) from
  `vsense` to `rb2`; `RB2` (360 kΩ) from `rb2` to the switch `NSW` to `vss`.
  Asserted (switch open) the ratio is `RB / (RTP + RB)` = 0.758; released
  (switch closed) `(RB + RB2) / (RTP + RB + RB2)` = 0.833. `NSW`'s gate is the
  comparator output, so the divider changes the moment the comparator decides.
- **Comparator.** NMOS pair `NL`/`NR` (10 µm / 2 µm) with `vsense` on the
  diode side and `vref` on the output side `oa`, PMOS mirror load `P1`/`P2`
  (10 µm / 1 µm), NMOS tail `NT` (4 µm / 2 µm) mirrored from the diode `NB`
  (2 µm / 2 µm) with `RBIAS` (670 kΩ) to `vdd`. `oa` high means `vsense > vref`
  (released). Two CMOS inverters (`IANA`/`IAPA`, `IANB`/`IAPB`, 1 µm / 3 µm on
  0.5 µm) buffer `oa` to `cmp` (high = released) so the filter does not load
  the gain node.
- **Deglitch.** `RF` (330 kΩ) from `cmp` to `flt`, `CF` (MIM 58 µm square,
  5.06 pF) to `vss`, `RPD` (3.3 MΩ) to `vss`. `flt` above the inverter
  `IBN`/`IBP` threshold is released; `rst_i` (high = asserted) drives the
  output inverter `ON`/`OP` (100 µm / 0.15 µm NMOS, 20 µm / 0.5 µm PMOS).
- **Low-voltage assertion path.** Two properties, not a third comparator:
  (1) an undriven `oa` sits low, which is the asserted state, so a comparator
  that has lost its bias cannot read as released; (2) `RPD` pulls `flt` to
  the asserted state whenever `cmp` is not driven. The input pair's common
  mode is set by `vref` (0.75 V), not by `VDD`, so the pair keeps deciding
  down to about 0.45 V: at a 0.60 V bottom the normal path, not the backstop,
  meets the 3 µs deadline.

**Why NMOS inputs and a 0.75 V reference.** An NMOS pair needs its inputs at
`Vgs + Vdsat` above ground, 0.6 to 0.75 V at the cold slow corner, so the
reference sits at 0.75 V and the divider ratio near 0.76. A PMOS pair would
take a lower reference but its sources must sit `|Vgs|` below `VDD`, which a
0.6 V dip removes, and by analysis its undriven output reads as released
at power-up (the "zero-current degenerate operating point" that
`CLAUDE.md` names); neither was simulated. The consequence is for the reference: the #24 first cut
delivers 0.50 V, and a later cut of either block has to move that to 0.75 V
(`R3` in `por_vref`), with less headroom for its own amplifier at 0.92 V.

## Trip and hysteresis

| Item | Expression | Value |
|---|---|---|
| Rising trip (asserted ratio) | `vref / 0.758` | 0.990 V |
| Falling trip (released ratio) | `vref / 0.833` | 0.900 V |
| Hysteresis | `vref · (1/0.758 − 1/0.833)` | 90 mV |

Hysteresis is a resistor ratio times the reference: no transistor parameter
enters except `NSW`'s on-resistance (about 0.5 kΩ against 360 kΩ). The
switch is sized 20 µm / 0.15 µm for that, not for current.

## Filter timing

`flt` charges through `RF` (τ = 1.67 µs) to 0.909 · `VDD` and discharges
through `RF ∥ RPD` (τ = 1.52 µs); the inverter threshold is near `VDD / 2`,
so the fraction of swing it must cross is the same at every `VDD` except for
the NMOS / PMOS threshold mismatch.

| Event | Hand estimate |
|---|---|
| Release after the rising crossing (`flt` 0 → `VDD / 2`) | 1.3 µs |
| Assertion, fault at trip − 50 mV from 1.2 V (`flt` 1.09 V → 0.425 V) | 1.4 µs |
| Assertion, fault at 0.60 V from 1.2 V (`flt` 1.09 V → 0.30 V) | 2.0 µs |
| `flt` after a 1 µs dip to 0.60 V (raw assert pulse about 1.3 µs) | 0.48 V, against a 0.30 V threshold |

**Joint extremes.** The harness corners `bcs` and `wcs` skew resistor,
capacitor and MOS together, so they carry both ends: `wcs` is the slowest
comparator (bias `(VDD − Vgs) / RBIAS` falls as `Vgs` rises) with the
longest filter (τ +21 % at R and C both +10 %), giving about 1.7 µs of filter
plus a slower comparator; `bcs` is the fastest pair with the shortest filter
(τ −17 %), where the 1 µs dip is closest to asserting. The nine section 4
corners exercise neither combination on its own. The benches cover all eleven.

The timing window is narrow by construction: between a 1 µs pulse plus the
edge and comparator time (about 1.3 µs) and the 3 µs deadline, a single RC
with a `VDD`-ratiometric threshold has room for about ±35 %, which the R and
C corners (±10 % each) and the inverter threshold mismatch (±25 % in time)
use up. A second cut should either shorten the raw pulse (decide the dip on
the reference side rather than the divider) or time the assertion on a second,
faster path for deep faults.

## Output at 0.4 V

`ON` is 100 µm / 0.15 µm (W / L = 667) for one reason: at `VDD = 0.4 V` its
gate is at most 0.4 V, below `Vth`, and it conducts only in sub-threshold.

| Corner (estimate) | `I_D` at `Vgs` = 0.4 V, `Vds` = 0.2 V | Against the 2 µA the 100 kΩ pull-up supplies at 0.4 V / 0.20 V |
|---|---|---|
| `tt`, 27 °C | 2 to 3 µA | met, `RST_N` near 0.15 V |
| `ff`, 125 °C | tens of µA | met |
| `ss` / `sf`, −40 °C (`Vth` ≈ 0.6 V) | about 10 nA | **missed**: `RST_N` follows the pull-up |

With LV-only devices the valid-low bound at 0.4 V is reached where the NMOS
threshold allows it and not elsewhere; widening `ON` cannot buy seven decades
of sub-threshold current. If 4c is to hold at the cold slow corner it needs a
low-threshold device or a change to the row through a decision record. The
benches report `RST_N` at 0.4 V per corner (`m_cold1_lo`, `m_4c_lo`), both at
cold start and after the step from released.

Released, `OP` charges 10 pF in well under a microsecond and `RST_N` sits at
`VDD` with no pull-up; the benches report that level (`m_npu`) beside the
loaded one.

## Supply current

About 4.6 µA released at 1.2 V: divider 1.0 µA, tail 2.2 µA, bias branch
1.1 µA, `RPD` 0.33 µA. Asserted, the divider takes 1.5 µA. Against the
proposed 10 µA combined, the #24 reference's 6.5 µA leaves no room; the
first saving is the divider (a 0.4 µA divider costs 2.5× the resistor area).

## Area (not laid out)

Resistor bodies about 10,200 µm² (divider 4.5 mm of 1 µm `rppd`, `RPD` 6.4 mm
and `RBIAS` 1.3 mm of 0.5 µm), the MIM 3,400 µm², MOS about 1,500 µm²: near 15,000 µm² before
spacing, about 38 % of the proposed 0.04 mm² for the whole macro.

## Known limits of this cut

- **The reference is ideal in every bench**: 0.75 V, present from t = 0,
  immune to `VDD`. A reference that collapses or starts late at a 0.6 V
  bottom turns the comparator towards "released", and nothing here detects
  that; the backstop in DR-0001 §4b for that case is not exercised.
- No mismatch analysis: the comparator offset multiplies into the trip by
  1 / 0.76, the divider ratio and `RB2` set the trips and hysteresis, and
  none of their spreads is sampled.
- The input pair's tail is in triode below about 0.7 V; the decision survives
  but slows, which the 0.60 V fault delay bench shows.
- Only the section 3 waveforms the issue names are benched: the five ramp
  rates for row 2, the 10 ns and 1 ns edges and the ramp-recovery set are not.
- The divider resistors are 1 µm wide, below the 2 µm the process
  specification recommends for precision resistors (DR-0001 §5b), to keep
  this cut's area down.

## What the first record shows (2026-12-26)

`sim/reset-path/records/2026-12-26-partial-nocap-on-fleet.md`: the batch fleet
admitted one of the three jobs. The 33 `nocap` units (every corner, 1.20 V)
ran; `full` and `nohys` were refused (`batch_no_capacity`, 8 launch attempts
each) and were not run locally.

**The comparator did not assert.** In all 33 units `cmp` stayed within 15 mV
of `VDD` through the 1 µs dip to 0.60 V, the 3 µs faults and the 0.4 V step,
so `RST_N` followed `VDD` up and down. The deglitch capacitor's absence
changed nothing because nothing asked for an assertion. The trips were not
measured (the bisection sits in the refused `full` group). The cause was not
resolved in this step: a diagnostic deck (node voltages at 1.2, 0.85, 0.60 and
0.40 V) was submitted and waited for a fleet slot. Until it is found, every
estimate above that assumes the comparator flips — the trips, the filter
timing, the output at 0.4 V — is unconfirmed, and the bench itself is the
only part shown to work (it ran, measured, and reported the non-assertion
at every point).
