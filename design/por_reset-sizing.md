# `por_reset` — reset path (issues #25, #82, #83 and #162)

Divider, comparator with hysteresis, deglitch filter and push-pull `RST_N`
driver on `sg13_lv` devices, for the 1.2 V core rail. The schematic combines
the `CSN`/`CSP` comparator from #82 with the split-capacitor filter and wider
inverter of #83, and the switched coupling capacitor of #83's second
increment. The [single-corner probe](../sim/reset-path/dip_probe.py) holds
the 1 µs dip at eighteen fast resistor-and-capacitor points where the earlier
export asserted, asserts the 0.60 V fault 0.20 to 0.45 µs sooner at the seven
points of the cold-start record, and meets the step deadline at TT. The
earlier campaign covered all 99 `full` units. Its released-to-0.4 V step
missed the deadline at most points, as traced in *Complete grid and the
0.4 V step floor*. The fourth increment corrects the bench's
fault bottom, which had left six units unscored, and probes a second stage
gated by the pair output for the step (*Fault bottom at seven digits…*).
No spec row is claimed.

**The current circuit** adds a resistor and bypass switch to the comparator
buffer pull-up and resizes the bias resistor, buffer pull-down and pin
pull-down. The [fault-return sizing and measurements](#fault-return-delay-and-released-current-162)
compare it with the step-passing #83 export. Earlier sections use the device
values and export names from their respective campaigns.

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
  `vsense` to `rb2`; `RB2` (360 kΩ) from `rb2` to ground. `NSW` shunts `RB2`
  when the first buffer output `cmp_b` is high (asserted). With the switch
  closed, the ratio is approximately `RB / (RTP + RB)` = 0.758. On release
  the switch opens and the ratio rises to `(RB + RB2) / (RTP + RB + RB2)`
  = 0.833, reinforcing the decision. Both states have a DC return to ground.
  On a TT/27 °C DC sweep, the asserted node measured 0.45461 V at a 0.60 V
  rail (ratio 0.75769, switch gate 0.59967 V). Released, it measured 0.99994 V
  at 1.20 V (ratio 0.83328, switch gate below 1 µV).
- **Comparator.** NMOS pair `NL`/`NR` (2 µm / 2 µm) with `vsense` on the
  diode side and `vref` on the output side `oa`, PMOS mirror load `P1`/`P2`
  (10 µm / 1 µm), NMOS tail `NT` (4 µm / 2 µm) mirrored from the diode `NB`
  (2 µm / 2 µm) with `RBIAS` (670 kΩ) to `vdd`. `oa` high means `vsense > vref`
  (released). A second stage, `CSP`/`CSN`, turns `oa` into `cmp_b` (low =
  released): `CSP` (10 µm / 1 µm) is a copy of `P1` with its gate on `oa`, over
  `CSN` (0.5 µm / 2 µm), **gated by `oa` since #83**. Until then `CSN` was a
  copy of `NB` on the bias gate, and the stage decided at `oa = na` (issue
  #82, below); it no longer does. One CMOS inverter `IANB`/`IAPB` (20 µm
  NMOS, 3 µm PMOS, 0.5 µm gates; the NMOS was 1 µm before #83's last
  increment) then gives `cmp` (high = released). Until issue #82 the first stage
  was an inverter with a 1 µm NMOS and a 9 µm PMOS; the narrower differential
  pair lowers its common source voltage for a given tail current.
- **Deglitch (first cut).** `RF` (330 kΩ) from `cmp` to `flt`, `CF` (MIM
  58 µm square, 5.06 pF) to `vss`, `RPD` (3.3 MΩ) to `vss`. `flt` above the
  inverter `IBN`/`IBP` (1 µm / 0.5 µm NMOS, 3 µm / 0.5 µm PMOS) threshold is
  released; `rst_i` (high = asserted) drives the output inverter `ON`/`OP`
  (100 µm / 0.15 µm NMOS, 20 µm / 0.5 µm PMOS). **Revised in #83**: `RF`
  270 kΩ, `CF` 4.37 pF to `vss`, `CF2` 0.054 pF to `vdd`,
  `IBN`/`IBP` 20 µm / 12 µm at 0.5 µm. See *Cold-start revision*. **Revised
  again in #83**: `CF` 3.04 pF to `vss` and `C2` 2.0 pF to `vdd` through
  `PS` (4 µm / 0.5 µm PMOS, gate on `rst_i`: on when released). See *Switched
  coupling capacitor*. **As adopted**: `RF` 550 µm of 1 µm `rppd`, `CF`
  38 µm square to `vss`, `C2` two 70.71 µm square MIM devices through `PS`,
  `IBN` ×8, `IBP` ×12, `ON` ×2.
- **Rail-referenced clamp (#83).** `PK` (16 µm / 0.5 µm PMOS, gate `vdd`,
  source `flt`) turns on when `vdd` falls below the filter node and raises
  `kx`, the gate of `NK` (1 µm / 2 µm), which discharges `flt`. `NKV`
  (0.3 µm / 4 µm, gate `vdd`) holds `kx` low otherwise.
- **Low-voltage assertion path.** A low comparator output discharges `flt`
  through `RF`. If the comparator stops driving, `RPD` discharges `flt`
  with a longer time constant. Reaching valid low during a step depends
  on the comparator, filter and loaded driver together. The 4c bench checks
  the pin from the 4b deadline through the end of the hold.

**Why NMOS inputs and a 0.75 V reference.** An NMOS pair needs its inputs at
`Vgs + Vdsat` above ground, 0.6 to 0.75 V at the cold slow corner, so the
reference sits at 0.75 V and the divider ratio near 0.76. A PMOS pair would
take a lower reference but its sources must sit `|Vgs|` below `VDD`, which a
0.6 V dip removes, and by analysis its undriven output reads as released
at power-up (the "zero-current degenerate operating point" that
`CLAUDE.md` names); the PMOS-input alternative was not simulated. The consequence is for the reference: the #24 first cut
delivers 0.50 V, and a later cut of either block has to move that to 0.75 V
(`R3` in `por_vref`), with less headroom for its own amplifier at 0.92 V.

## Trip and hysteresis

| Item | Expression | Value |
|---|---|---|
| Rising trip (asserted ratio) | `vref / 0.758` | 0.990 V |
| Falling trip (released ratio) | `vref / 0.833` | 0.900 V |
| Hysteresis | `vref · (1/0.758 − 1/0.833)` | 90 mV |

The ratio calculation assumes an ideal comparator. Until issue #82 the input
pair's common mode and the first inverter's switching threshold also moved
the measured trips (next section); with the `CSP`/`CSN` stage the comparator
decides at the pair's balance, within 2 mV of the reference in every probed
corner. The switch is sized 20 µm / 0.15 µm to keep its estimated on-resistance
(about 0.5 kΩ) small compared with RB2 (360 kΩ); its subthreshold current at
125 °C in the fast corners shunts `RB2` and lowers the released ratio.

## Filter timing (first cut)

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

## Timing budget and the filter choice (#83)

`python3 sim/reset-path/budget.py` reads every `full` unit's latest verified
first-cut measurements and prints the budget below (`--corner-summary` for the table
here, the default for all 99 points, reproduced in the appendix). Three
measured quantities bound the filter at each point:

- **The comparator pulse to outlast.** The comparator output is low for the
  whole dip, and the loaded pin follows it within 0.26 to 0.39 µs of overdrive
  entry at 0.60 V when `CF` is removed (the `nocap` control at the same corner
  and temperature). With the capacitor present, the filter node's minimum in
  the 1 µs dip, read back through the unit's own discharge time constant
  `τ↓ = (RF ∥ RPD) · CF` scaled by the corner's resistor and capacitor skews
  (0.81 at `bcs`, 1.21 at `wcs`), is the rectangular comparator pulse that
  leaves it there: 0.97 to 1.10 µs over the grid, against the 1.05 µs the
  divider spends below the reference during the dip.
- **The latest allowable filter delay.** 3 µs minus that comparator and loaded
  output time: 2.61 to 2.74 µs at 0.60 V. On the step to 0.4 V the same
  control takes 0.34 to 1.72 µs (1.66 to 1.72 µs at `ss` and `wcs`, −40 °C),
  leaving 1.28 to 2.66 µs.
- **What a single RC can do with the delay.** The first cut's output responds
  at 0.545 V at the recovered 1.20 V rail (the records: `full_tt_27_120` held
  at a 0.545 V minimum, `full_ss_27_120` asserted at 0.5447 V) and at about
  0.24 V at a 0.60 V rail (a TT probe: the loaded pin reaches 0.20 V there).
  A single pole with typical-R·C time constant τ rejects the dip when
  τ · skew · ln(0.909 · VDD / 0.545 V) exceeds the pulse and asserts in time
  when τ · skew · ln(0.909 · VDD / 0.24 V) stays within the allowance.

| Corner | Points | Comparator pulse to outlast (µs) | Comparator and loaded output at 0.60 V without CF (µs) | Latest allowable filter delay at 0.60 V (µs) | Narrowest window (µs) | Typical-RC τ to reject, at least (µs) | Typical-RC τ to assert, at most (µs) | Comparator and loaded output at 0.4 V without CF (µs) | Latest allowable filter delay at 0.4 V (µs) |
|---|---:|---|---|---|---:|---:|---:|---|---|
| `tt` | 9 | 0.99 to 1.09 | 0.29 to 0.31 | 2.69 to 2.71 | 1.60 | 1.86 | 1.67 | 0.40 to 0.75 | 2.25 to 2.60 |
| `ss` | 9 | 1.01 to 1.09 | 0.29 to 0.36 | 2.64 to 2.71 | 1.55 | 1.85 | 1.64 | 0.47 to 1.66 | 1.34 to 2.53 |
| `ff` | 9 | 0.98 to 1.08 | 0.28 to 0.29 | 2.71 to 2.72 | 1.64 | 1.84 | 1.69 | 0.42 to 0.52 | 2.48 to 2.58 |
| `sf` | 9 | 1.00 to 1.09 | 0.27 to 0.30 | 2.70 to 2.73 | 1.61 | 1.86 | 1.68 | 0.38 to 0.69 | 2.31 to 2.62 |
| `fs` | 9 | 0.98 to 1.09 | 0.29 to 0.33 | 2.67 to 2.71 | 1.59 | 1.86 | 1.66 | 0.41 to 0.91 | 2.09 to 2.59 |
| `res_bcs` | 9 | 0.98 to 1.08 | 0.27 to 0.29 | 2.71 to 2.73 | 1.63 | 2.26 | 2.08 | 0.37 to 0.70 | 2.30 to 2.63 |
| `res_wcs` | 9 | 1.00 to 1.10 | 0.31 to 0.34 | 2.66 to 2.69 | 1.56 | 1.55 | 1.37 | 0.43 to 0.80 | 2.20 to 2.57 |
| `hbt_bcs` | 9 | 0.99 to 1.09 | 0.29 to 0.31 | 2.69 to 2.71 | 1.60 | 1.86 | 1.67 | 0.40 to 0.75 | 2.25 to 2.60 |
| `hbt_wcs` | 9 | 0.99 to 1.09 | 0.29 to 0.31 | 2.69 to 2.71 | 1.60 | 1.86 | 1.67 | 0.40 to 0.75 | 2.25 to 2.60 |
| `bcs` | 9 | 0.97 to 1.07 | 0.26 to 0.28 | 2.72 to 2.74 | 1.67 | 2.24 | 2.08 | 0.34 to 0.48 | 2.52 to 2.66 |
| `wcs` | 9 | 1.02 to 1.10 | 0.31 to 0.39 | 2.61 to 2.69 | 1.51 | 1.55 | 1.34 | 0.50 to 1.72 | 1.28 to 2.50 |

In this model every point but one has an open window of at least 1.51 µs
between the pulse it must outlast and the delay it may add, and the windows do
not overlap once the R·C spread is applied: rejecting the dip at `bcs` and
`res_bcs`, −40 °C and 1.08 V needs a typical time constant of at least 2.27 µs,
while asserting the 0.60 V fault in time at `wcs`, −40 °C, allows at most
1.34 µs. **These limits and the empty windows are model estimates, not bounds.**
The model applies one recovery response level (0.545 V) and one fault response
level (0.24 V) at every supply, temperature and MOS corner. Checked against the
first cut's own nominal τ↓ (1.51 µs), its rejection bound disagrees with the
recorded 4a verdict at 20 of the 99 points: in the appendix
`full_sf_125_132` needs only 1.27 µs by the model yet asserts (−659 mV), while
`full_fs_m40_108` needs 1.86 µs and holds (+291 mV). The estimate is that no
single-RC sizing satisfies rows 4a and 4b over this grid; it has not been shown.
What the first cut's records do show is that its own τ↓ sits inside its modelled
window at 28 of the 99 points, and 4a is within at 56, 4b at 0.60 V at 76 and 4c
at 5. `full_wcs_m40_108` has an empty modelled window on its
own. The three `ff`, 125 °C points are insufficient: without a falling
decision they have no overdrive entry for the control. The 0.4 V step is
bound before the filter at the cold slow corners, where the comparator and
loaded output alone take 1.66 to 1.72 µs of the 3 µs.

**Candidates** (`sim/reset-path/compare.py`, candidates under
`sim/reset-path/candidates/`, record
[`2026-12-28-filter-candidates`](../sim/reset-path/records/2026-12-28-filter-candidates.md)).
Each uses the first-cut comparator and changes only the filter and the output
inverter it drives. The points are TT and the four that bind the first cut:
`bcs`, −40 °C, 1.08 V (the
lowest held-node minimum of the grid, 0.410 V), `res_wcs`, 27 °C, 1.20 V (the
0.60 V fault never reaches 0.20 V at typical MOS and the longest R·C),
`wcs`, −40 °C, 1.20 V (the slowest 0.60 V fault and 0.4 V step) and `ss`,
−40 °C, 1.20 V (the 0.4 V step takes 9.6 µs at typical R·C).

- **First cut** (330 kΩ, 5.06 pF to `vss`, inverter 1 µm / 3 µm).
- **Two-pole RC** (two unbuffered sections of 270 kΩ and 2.52 pF, inverter
  10 µm / 30 µm at 0.15 µm), the conventional higher-order filter.
- **Split capacitor** (`RF` 270 kΩ, 3.04 pF to `vss` and 2.06 pF to `vdd`,
  inverter unchanged): the capacitor to `vdd` carries two fifths of a supply
  step into the node, so the node starts a dip or a step from nearer the
  level the output responds at.
- **Split capacitor, wide inverter** (the same filter, `IBN`/`IBP` 4 µm /
  12 µm at 0.5 µm): the inverter's drive at a low rail, not its threshold,
  sets how far the node must fall before `RST_N` moves.
- **Split capacitor, short-channel inverter** (10 µm / 30 µm at 0.15 µm).

**Measured margins at the five points** (from the candidates record; the
chosen candidate's five points there and its `full` units in the campaign
record below ran the same netlist):

| Point | Candidate | Node minimum in the dip (V) | 4a | 0.60 V fault, from overdrive entry (µs) | 4b | trip − 50 mV fault (µs) | 4b | Step to 0.4 V (µs) | 4c |
|---|---|---:|---|---:|---|---:|---|---:|---|
| `tt`, 27 °C, 1.20 V | first cut | 0.545 | within | 2.65 | within | 1.91 | within | 4.31 | outside |
| | two-pole | 0.604 | within | never | outside | 2.43 | within | 5.93 | outside |
| | split | 0.427 | within | 1.97 | within | 1.47 | within | 3.30 | outside |
| | split, short-channel | 0.430 | within | 2.31 | within | 1.62 | within | 4.32 | outside |
| | **split, wide** | 0.429 | within, +0.29 V | 1.91 | within | 1.48 | within | 2.96 | within |
| `bcs`, −40 °C, 1.08 V | first cut | 0.410 | outside | 2.01 | within | 1.38 | within | 3.50 | outside |
| | two-pole | 0.469 | within | 2.73 | within | 1.80 | within | 5.33 | outside |
| | split | 0.332 | **outside** | 1.52 | within | 1.09 | within | 2.70 | within |
| | split, short-channel | 0.334 | within, +14 mV | 1.86 | within | 1.21 | within | 3.97 | outside |
| | **split, wide** | 0.334 | **outside** | 1.46 | within | 1.10 | within | 2.40 | within |
| `res_wcs`, 27 °C, 1.20 V | first cut | 0.611 | within | never | outside | 2.29 | within | 5.05 | outside |
| | two-pole | 0.664 | within | never | outside | 2.91 | within | 6.88 | outside |
| | split | 0.482 | within | 2.33 | within | 1.76 | within | 3.85 | outside |
| | split, short-channel | 0.484 | within | 2.72 | within | 1.94 | within | 4.98 | outside |
| | **split, wide** | 0.484 | within, +0.29 V | 2.26 | within | 1.77 | within | 3.47 | outside |
| `wcs`, −40 °C, 1.20 V | first cut | 0.608 | within | never | outside | 2.22 | within | 10.84 | outside |
| | two-pole | 0.662 | within | never | outside | never | outside | 70.91 | outside |
| | split | 0.481 | within | 2.88 | within | 1.72 | within | 8.95 | outside |
| | split, short-channel | 0.483 | within | never | outside | 2.19 | within | 68.17 | outside |
| | **split, wide** | 0.483 | within, +0.29 V | 2.62 | within | 1.69 | within | 7.60 | outside |
| `ss`, −40 °C, 1.20 V | first cut | 0.542 | outside | never | outside | 1.87 | within | 9.61 | outside |
| | two-pole | 0.602 | within | never | outside | never | unscored | 69.32 | outside |
| | split | 0.426 | within | 2.45 | within | 1.45 | within | 7.99 | outside |
| | split, short-channel | n/a | no run | n/a | n/a | n/a | n/a | n/a | n/a |
| | **split, wide** | 0.428 | within, +0.29 V | 2.22 | within | 1.42 | within | 6.76 | outside |

- **Two-pole RC.** It rejects the dip everywhere (node minimum 0.469 to
  0.664 V) by slowing everything: the 0.60 V fault never reaches 0.20 V at
  four of the five points, the trip − 50 mV fault takes 2.43 to 2.91 µs, the
  step 5.3 to 70.9 µs, and the cold 10 µs ramp leaves the pin at 0.39 V at
  `ss` and `wcs`. A second pole adds delay without adding discrimination, as
  the budget predicts: every order of linear filter reaches its response level
  at the width of the pulse it just fails to reject.
- **Split capacitor, original inverter.** The node now starts the 0.60 V
  fault at 0.85 V instead of 1.09 V and the 0.60 V fault asserts within
  3 µs at all five points (1.52 to 2.88 µs), the trip − 50 mV fault in 1.09 to
  1.76 µs, where the first cut never asserts at three points. It rejects the
  dip at four points but **not at `bcs`, −40 °C, 1.08 V**, where the node
  falls to 0.332 V: the 1 µm / 3 µm inverter responds at a higher level in
  the fast corner, and its narrow devices carry a higher threshold.
- **Split capacitor, short-channel inverter.** Its lower threshold rescues
  `bcs` by 14 mV of pin margin, but it is the weaker inverter at a low rail:
  the 0.60 V fault never asserts at `wcs`, the step takes 68 µs there, and the
  cold 10 µs ramp leaves the pin at 0.23 to 0.39 V at four points. The
  `ss` point lacks a verified run.
- **Split capacitor, wide inverter.** Chosen. The 4 µm / 12 µm inverter keeps
  the original ratio and lowers the narrow-width threshold of the 1 µm / 3 µm
  pair; its fourfold drive at a low rail moves the level at which the loaded
  pin responds from about 0.13 V to 0.15 V at 0.4 V and from 0.24 V to 0.27 V
  at 0.60 V, which brings the TT and `bcs` steps under the deadline (2.96 and
  2.40 µs against 4.31 and 3.50) and every 0.60 V fault within it (1.46 to
  2.62 µs). It rejects the dip at four of the five points with the full
  +0.29 V pin margin, and **fails at `bcs`, −40 °C, 1.08 V**:
  there the node falls to 0.334 V
  in the dip, and on the 100 ns recovery edge the rail rises faster than the
  0.19 V the capacitor couples into the node, so the inverter's threshold at
  the recovering rail overtakes it and the pin asserts for about 100 ns before
  the node recharges. The [generated tally](../sim/reset-path/records/2026-12-28-filter-candidates.md#tally-across-rows-4a4c)
  counts 24 of 30 checks within for the wide inverter, 23 for the split
  capacitor alone, 18 for the first cut, 15 for the two-pole filter, and 14
  for the short-channel inverter.

**Choice with the first-cut comparator.** The split capacitor with the wide
output inverter matches the split capacitor's five 0.60 V fault passes and is the only candidate to meet
the step deadline at two points. It keeps the released level (0.92 · `VDD`),
the trips (the comparator and divider
are untouched) and the released current (within 0.01 µA of the first cut at
every point). It does not close the issue's title at the limiting point: 4a
is still outside at `bcs`, −40 °C, 1.08 V, for the recovery-edge reason above,
which the first cut also loses there (node 0.410 V). Two further consequences
are recorded with it. The release after a fast return comes 0.62 to 0.76 µs
after the edge against 0.95 to 1.16 µs for the first cut, because the
capacitor to `vdd` also couples the rising edge, so row 4d's 1 µs minimum is
outside after the fast returns where the first cut was marginal; and the step
to 0.4 V at `res_wcs`, `ss` and `wcs` stays outside the deadline (3.47 to
7.60 µs, against 5.05 to 10.84), which the budget places mostly on the
comparator and loaded output before the filter (1.7 µs at the cold slow
corners). Both the recovery-edge race and the fast-return release point at the
same next step: hysteresis in the output stage, so that it releases only once
the node has recharged well past the level it asserts at. That was not
designed or verified here.

**The combined circuit at the same five points.** The figures above, and the
choice between filters, were measured with the first-cut comparator. The
original combined candidate has the `CSN`/`CSP` comparator of #82, and on the same bench it does
not keep them
([`2026-12-28-combined-filter`](../sim/reset-path/records/2026-12-28-combined-filter.md);
`split-wide` is the chosen filter with the first-cut comparator). Rows 4a to 4c
and the cold starts are within in 22 of 30 checks, against 24.

| Point | Step to 0.4 V from overdrive entry (µs): first-cut comparator → combined | Loaded pin maximum after 3 µs (V) | 4c step | Cold 100 µs ramp max pin (V) | 0.60 V fault (µs) |
|---|---|---|---|---|---|
| `tt`, 27 °C, 1.20 V | 2.96 → 3.07 | 0.085 → 0.334 | within → **outside** | 0.001 → 0.001 | 1.91 → 1.93 |
| `bcs`, −40 °C, 1.08 V | 2.40 → 2.49 | 0.000 → 0.000 | within → within | 0.000 → 0.000 | 1.46 → 1.47 |
| `res_wcs`, 27 °C, 1.20 V | 3.47 → 3.58 | 0.400 → 0.400 | outside → outside | 0.001 → 0.001 | 2.26 → 2.29 |
| `wcs`, −40 °C, 1.20 V | 7.60 → **43.85** | 0.401 → 0.400 | outside → outside | 0.003 → **0.222** | 2.62 → 2.65 |
| `ss`, −40 °C, 1.20 V | 6.76 → **36.93** | 0.401 → 0.400 | outside → outside | 0.003 → 0.127 | 2.22 → 2.26 |

4a is unchanged (outside at `bcs` only), and every 3 µs fault to 0.60 V and to
trip − 50 mV still asserts in time, so the split capacitor still does what it
was chosen for on those faults. The step to 0.4 V does not carry over: the
combined circuit meets its deadline only at `bcs`, is just outside at TT, and
takes tens of microseconds at `wcs` and `ss`, −40 °C, where it also leaves the
pin at 0.22 V on the cold 100 µs ramp at `wcs`, above the 0.20 V limit. The
filter candidates were not re-compared with this comparator. The cold slow
corners are now a comparator-and-filter problem to solve together with the
output-stage hysteresis in #83, and the rest of the grid is unmeasured on the
combined circuit.

### Cold-start revision

The [paired comparison](../sim/reset-path/records/2026-12-28-cold-start.md)
runs the earlier combined candidate (`combined`) and the schematic netlist
(`export`) on the same host with ngspice 47 and IHP-Open-PDK 0.3.0. Both
use #82. Each runs the five points above and two more at −40 °C, 1.20 V.
The startup check measures the highest loaded `RST_N` during the entire
100 µs pause at 0.4 V. The proposed limit is 200 mV.

| Corner at −40 °C, 1.20 V | 10 µs ramp, original → export (mV) | 100 µs ramp, original → export (mV) |
|---|---:|---:|
| `tt` | 294.7 → 0.88 | 0.86 → 0.86 |
| `res_wcs` | 297.5 → 0.88 | 0.86 → 0.86 |
| `wcs` | 379.5 → 135.0 | 222.4 → 3.31 |
| `ss` | 377.7 → 137.1 | 127.4 → 3.32 |

On a rising supply, `CF2` charges `flt` even while the comparator requests
reset. The new plates reduce the share coupled from `vdd` from 40.3 % to
1.22 % by area. Ignoring parasitics and discharge through `RF`, that reduces
the contribution from a 0.4 V edge from 161 to 4.9 mV. The 54 µm square
`CF` keeps most of the charge storage on the ground side. With less coupling
on a falling edge as well, a short dip can still move the inverter through
its threshold on recovery. Increasing `IBN` from 4 to 20 µm lowers the switching
level so that the filter can ride through the dip. The 270 kΩ resistor and
4.43 pF nominal total give about 1.20 µs before loading.

The export passes 35 of 42 checks across 4a–4c, up from 30. All 14 cold
holds pass. Both 3 µs faults assert at every point. The 0.60 V fault takes
1.69–2.77 µs from overdrive entry, leaving 0.23 µs at `wcs`. At `res_wcs`,
27 °C, it takes 2.70 µs. The 1 µs dip still fails at `bcs`, −40 °C, 1.08 V.

On the step to 0.4 V at TT, the delay moves from 3.07 to 3.47 µs. Only `bcs` meets the 3 µs deadline. The cold
`wcs` and `ss` delays are still 41.87 and 35.20 µs. After fast returns the
pin leaves valid low in 0.59–0.72 µs, early at all seven points. The
comparison omits the slow-return search. The earlier full-deck slices below
used other circuits.

### Switched coupling capacitor (#83, second increment)

`python3 sim/reset-path/dip_probe.py CORNER TEMP VDD OUT [--netlist FILE]`
measures the highest loaded pin voltage on each cold pause and traces the
supply, comparator, filter node and pin through the released-state dip, fault
and step. The local comparison uses ngspice 47 and IHP-Open-PDK 0.3.0. Its
event times are relative to the start of the falling supply edge. The fleet
record uses overdrive entry for the assertion deadline. The earlier circuit
is `sim/reset-path/candidates/export.spice` (`4f040017…`). The revised
`design/por_reset.spice` has SHA-256
`975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b`.

**Why no single pole can be sized.** At `bcs`, −40 °C, 1.08 V the earlier
export (`4f040017`) discharges `flt` for 1.166 µs. Its comparator crosses
half the instantaneous rail at 0.153 µs on the way down and at 1.319 µs on
the way up, 0.069 µs after the recovery edge ends. The revised comparator
crosses at 0.152 and 1.319 µs.
In the earlier circuit `flt` falls from 0.996 V to 0.909 V at 0.2 µs,
0.556 V at 0.7 µs and 0.337 V at the end of the recovery edge (1.25 µs).
Its minimum is 0.316 V, consistent with a 1.0 µs discharge time constant. The output
inverter decides at a level that follows its supply: a DC sweep of `IBN`/`IBP`
(20 µm / 12 µm at 0.5 µm) puts it at 0.14 to 0.21 V on a 0.6 V rail and at
0.32 to 0.43 V on a 1.08 to 1.2 V rail, at every corner, and nearly the same
for a 10 µm / 24 µm pair. The node ends the dip above the 0.6 V threshold and
below the 1.08 V one, so the inverter flips as the rail recovers. The loaded
pin falls through 0.20 V at 1.237 µs and regains half-rail at 1.416 µs.
Its minimum margin above half-rail is −0.540 V on the earlier export and
+0.294 V on the revised export. The dip and the fault
share the same discharge, so a longer time constant buys the dip margin with
the fault's deadline: the dip needs the node above 0.35 V at 1.13 µs at the
fast resistor and capacitor corners, which takes a 1.3 µs discharge time
constant there (`CF` 61 µm square); the 0.60 V fault at `wcs`, −40 °C, 1.2 V
then needs the node below 0.15 V by 2.75 µs, which takes at most the 1.25 µs
it has. The window is empty by 4 % at zero margin and by 45 % for 50 mV.

| Change against the earlier export | `bcs`, −40 °C, 1.08 V: node minimum in the dip, pin | `wcs`, −40 °C, 1.2 V: 0.60 V fault (µs) |
|---|---|---|
| none | 0.316 V, low from 1.24 µs | 2.84 |
| `CF` 60 µm square (5.4 pF) | 0.378 V, held (+0.03 V) | 3.16, outside |
| `CF` 68 µm square, `IBP` 6 µm | 0.456 V, held (+0.11 V) | 3.19, outside |
| `IBP` 6 µm | 0.312 V, low from 1.27 µs | 2.96 |
| `IBN` 40 µm | `res_bcs`: 0.328 V, low from 1.30 µs | 2.95 |
| `CF` 60 µm square, `RPD` 5 MΩ, `IBP` 6 µm | 0.406 V, held (+0.06 V) | 3.17, outside |
| second output PMOS fed from a rail held by 1 to 2.5 MΩ and 2.4 to 3.5 pF, 12 to 96 µm wide | 0.42 to 0.46 V, held | 3.17 to 3.18 with `CF` 64 to 72 µm square, outside |
| `CF` 42 µm square, `C2` 30 µm square switched (share 0.31) | 0.226 V, low from 1.18 µs | 2.12 |

The held-rail row is where the earlier idea of a threshold that does not
follow a dip stopped: at −40 °C the PMOS carries almost nothing at 0.5 V of
gate drive, so a 96 µm device moved the fault by 20 ns.

**The change.** `CF` is 45 µm square (3.04 pF) to `vss`; `C2`, 36 µm square
(2.0 pF), joins `vdd` to the filter node through `PS`, a 4 µm / 0.5 µm PMOS
whose gate is `rst_i`, so it is on in the released state and off whenever
the output is asserted. In the released state a supply edge moves two fifths
of its step into the node, less 15 % across the switch. The falling edge of
a fault therefore starts the discharge 0.16 to 0.2 V lower, and the recovering
edge of a dip lifts the node by the same share before the inverter's
threshold rises with the rail. While the output is asserted the switch is
open: a cold ramp charges nothing into the node (the 40 % split of the first
candidate released the pin at 0.3 to 0.4 V on the 10 µs ramp), and `PS` is
off at a cold start because its source and gate both sit near 0 V. `CF2` is
gone.

| Point | Dip: node minimum, earlier → revised (V) | Pin through the dip | 0.60 V fault, earlier → revised (µs) | Step to 0.4 V, earlier → revised (µs) |
|---|---|---|---|---|
| `tt`, 27 °C, 1.20 V | 0.442 → 0.436 | held → held | 2.34 → 2.06 | 3.52 → 2.97 |
| `bcs`, −40 °C, 1.08 V | 0.316 → 0.326 | **low** → held | 1.74 → 1.54 | 2.69 → 2.27 |
| `res_wcs`, 27 °C, 1.20 V | 0.511 → 0.493 | held → held | 2.76 → 2.43 | 4.12 → 3.46 |
| `wcs`, −40 °C, 1.20 V | 0.514 → 0.495 | held → held | 2.84 → 2.40 | never → never |
| `ss`, −40 °C, 1.20 V | 0.445 → 0.432 | held → held | 2.42 → 2.05 | never → never |
| `tt`, −40 °C, 1.20 V | 0.440 → 0.433 | held → held | 2.27 → 1.96 | 4.39 → 3.59 |
| `res_wcs`, −40 °C, 1.20 V | 0.510 → 0.492 | held → held | 2.68 → 2.31 | 5.02 → 4.08 |

The earlier export asserted on the dip at every `bcs` and `res_bcs` point
probed (−40, 27 and 125 °C; 1.08, 1.20 and 1.32 V; the pin at 0.00 to
0.007 V) and held at `ff` and `hbt_bcs`. The revised export holds the pin at
the dip's rail at those eighteen points and at `tt`, `ss`, `wcs` and
`res_wcs`; the node minimum during the dip is 0.318 to 0.394 V at the fast
corners, against the 0.20 V the output inverter needs there, and the
recovering edge carries it above the 0.32 to 0.41 V full-rail threshold before
the inverter can flip. The 0.60 V fault asserts in 1.54 to 1.87 µs at the
fast corners and in 2.26 to 2.52 µs at the slow ones (`wcs`, −40 °C, 1.08,
1.20 and 1.32 V), against a 3.05 µs deadline; `res_wcs`, 27 °C, 1.32 V takes
2.55 µs.

**Cold pauses.** Each entry is the maximum loaded `RST_N` across the entire
100 µs plateau, from first reaching 0.400 V to the start of the resumed
ramp. The ramp labels are the times for a 0–1.2 V rise at the selected
rate. In all 28 pauses the measured VDD minimum and maximum were both
0.400 V, and the largest sample interval was 5.00 ns to the reported precision.

| Point | 100 µs ramp, earlier → revised (mV) | 10 µs ramp, earlier → revised (mV) |
|---|---:|---:|
| `tt`, 27 °C, 1.20 V | 0.47 → 0.47 | 0.47 → 0.47 |
| `bcs`, −40 °C, 1.08 V | 0.36 → 0.36 | 0.36 → 0.36 |
| `res_wcs`, 27 °C, 1.20 V | 0.47 → 0.47 | 0.47 → 0.47 |
| `wcs`, −40 °C, 1.20 V | 3.31 → 3.32 | 135.98 → 108.03 |
| `ss`, −40 °C, 1.20 V | 3.32 → 3.32 | 138.03 → 112.08 |
| `tt`, −40 °C, 1.20 V | 0.86 → 0.86 | 0.88 → 0.88 |
| `res_wcs`, −40 °C, 1.20 V | 0.86 → 0.86 | 0.88 → 0.88 |

Both exports hold below the proposed 200 mV limit at these seven points.
The highest revised pin voltage is 112.08 mV on the fast ramp at cold `ss`,
87.92 mV below the limit. The independent fleet run measured 111.16 mV at
the same point with its 50 ns ramp step and a maximum 3.25 ns pause step.

**Trade-offs.** The step to 0.4 V meets its deadline at `tt`, 27 °C (2.97 µs)
and at `bcs`, and still misses at `tt` and `res_wcs`, −40 °C, and at
`res_wcs`, 27 °C. At `ss` and `wcs`, −40 °C it never asserts within 12 µs:
the second comparator stage leaves `cmp_b` at 0.15 V on a 0.4 V rail there,
so `cmp` never falls and the node discharges through `RPD` alone (14.6 µs);
this revision does not touch that path. After a fast return the node, now
3.04 pF while the switch is open, recharges in 0.8 µs, so the release after a
fast return comes earlier than the earlier export's 0.59 to 0.72 µs; row 4d's
1 µs minimum stays outside, further so. The campaign record scores it.

**Fleet results.** The [switched-coupling record](../sim/reset-path/records/2026-12-28-switched-coupling.md)
covers 68 of 99 `full` units and all 33 `nocap` controls. The record lists
the 31 outstanding units; the [grid record](../sim/reset-path/records/2026-12-28-switched-coupling-grid.md)
below completes them on the same export.

- **4a.** All 68 loaded pins stayed above half-rail through the dip and
  recovery. The smallest margin was 0.285 V at `ss`, −40 °C, 1.32 V.
  Margins at the eleven completed `bcs` and `res_bcs` points ranged from
  0.287 to 0.294 V. All 33 `nocap` controls started about 0.60 V above
  half-rail and falsely asserted on the dip (minimum margin −0.60 V).
- **4b.** All 68 faults to 0.60 V met the 3 µs deadline from overdrive entry
  and held low until recovery. The latest assertion was 2.473 µs. For the
  trip − 50 mV fault, 65 met the same requirements, with a latest assertion
  of 2.075 µs. The three units below had a falling comparator decision and
  asserted the pin. Their measured bottoms were slightly above the required
  overdrive level, so the scorer could not establish a start time. All three
  are unscored.

| Unit | Falling trip (V) | Measured fault bottom (V) | Bottom above trip − 50 mV (nV) |
|---|---:|---:|---:|
| `full_bcs_m40_108` | 0.9010779856675 | 0.851078 | 14.33 |
| `full_fs_m40_108` | 0.9021769992423 | 0.852177 | 0.76 |
| `full_res_bcs_m40_120` | 0.9009259773925 | 0.850926 | 22.61 |

**4c.** Both cold pauses held at all 68 points. For the step, the pin started
released at the initial rail and the supply fell to 0.400 V for 100 µs.
The table gives the time in µs from overdrive entry to `RST_N ≤ 0.20 V`.
Within each cell the initial rails are **1.08 / 1.20 / 1.32 V**, in that
order. **Bold** marks the 29 points that asserted within 3 µs and held valid
low until the recovery edge. The other 39 measured points missed the deadline.
A dash marks a missing run.

| Corner | −40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 3.392 / 3.540 / 3.682 | **2.800** / **2.916** / 3.026 | **2.888** / 3.004 / 3.108 |
| `ss` | 29.936 / 30.284 / 30.568 | 3.950 / 4.156 / 4.352 | **2.957** / 3.081 / 3.193 |
| `ff` | **2.647** / **2.754** / **2.855** | **2.617** / **2.726** / **2.826** | **2.904** / 3.017 / 3.116 |
| `sf` | 3.412 / 3.603 / 3.786 | **2.649** / **2.778** / **2.901** | **2.685** / **2.804** / **2.911** |
| `fs` | 28.783 / 29.112 / 29.382 | 3.086 / 3.198 / 3.303 | 3.138 / 3.251 / 3.353 |
| `res_bcs` | **2.962** / 3.090 / 3.212 | **2.367** / **2.463** / **2.554** | **2.405** / **2.501** / **2.586** |
| `res_wcs` | 3.861 / 4.030 / 4.193 | 3.273 / 3.412 / 3.542 | — / — / — |
| `hbt_bcs` | — / — / — | — / — / — | — / — / — |
| `hbt_wcs` | — / — / — | **2.800** / **2.916** / 3.026 | **2.888** / 3.004 / 3.108 |
| `bcs` | **2.231** / **2.318** / — | — / — / — | — / — / — |
| `wcs` | — / — / — | — / — / — | — / — / — |

At the 29 passing points, 0.400 V is the lowest bottom tested. At every
point that missed, the separate 3 µs fault to 0.600 V reached valid low by
its deadline and held low until its recovery edge. The floor for the full 100 µs step hold at those 39
points is unestablished. For example, all three `ss`, 27 °C steps missed,
including 3.950 µs from the 1.08 V initial rail. No full `hbt_bcs` run
completed.

**Trips and release.** Rising trips on the ramp and both paused startups, and
paired hysteresis, were within the proposed limits at all 68 points. Fast
returns and the 10 µs paused startups released before the row 4d minimum
of 1 µs at all 68. The 12 V/s recovery from 0.4 V was within at 59 points
and inconclusive at nine.

**Headroom for mismatch.** Across the scored corners, the smallest assertion
margins were 0.527 µs at 0.60 V and 0.925 µs at trip − 50 mV, both at
`res_wcs`, 27 °C, 1.32 V. The smallest dip margin was 0.285 V above
half-rail. These are corner measurements with mismatch unsampled.

**Area, same basis** (resistor bodies `l × w`, MIM plates `w × l`, MOS gates
`w × l`, no spacing, contacts or dummies; pre-layout estimates). Earlier
export: `RF` 1,044 µm², `CF` 2,916 µm², `CF2` 36 µm², inverter 16 µm²:
4,012 µm². Revised: `RF` 1,044 µm², `CF` 2,025 µm², `C2` 1,296 µm², `PS` 2 µm²,
inverter 16 µm²: 4,383 µm², 9.3 % more. With `RPD` (3,211.05 µm², common):
7,223.05 → 7,594.05 µm², 5.1 % more; against the first cut (4,642.6 and
7,853.65 µm²) 5.6 % and 3.3 % less.

### Complete grid and the 0.4 V step floor (#83, third increment)

The export is unchanged in this increment (`975cc744…`): the grid is
completed on it, the released-to-0.4 V step is traced inside the
comparator at the points that miss it, and the candidate that follows from
the trace is measured and rejected. The [grid record](../sim/reset-path/records/2026-12-28-switched-coupling-grid.md)
holds the 31 units the previous record left outstanding and re-runs the
three whose 4b verdict was unscored; `python3 sim/reset-path/grid.py`
merges it with the [switched-coupling record](../sim/reset-path/records/2026-12-28-switched-coupling.md)
by the export's SHA-256 and prints every table below.

**Scoring.** Row 4b's clock starts when the rail crosses the measured
falling trip less 50 mV. The deck floors the fault bottom to the microvolt,
and at six units the measured bottom stayed 0.8 to 46 nV above that level
(`full_wcs_125_108`, `full_wcs_125_120`, `full_bcs_125_108`,
`full_bcs_m40_108`, `full_fs_m40_108`, `full_res_bcs_m40_120`). No crossing
was measured there, so their trip − 50 mV fault stays unscored: 93 within,
6 unscored. The grid record was written with a looser entry tolerance that
counted all six within;
[its rescoring](../sim/reset-path/records/2026-12-28-switched-coupling-grid-rescored.md)
supersedes those verdicts.

#### Counts against the proposed targets

| Proposed target | Within | Outside | Unscored | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 99 | 0 | 0 | 0 |
| Rising trip, 100 µs paused startup | 99 | 0 | 0 | 0 |
| Rising trip, 10 µs paused startup | 99 | 0 | 0 | 0 |
| Row 3, one release and one assertion on the quasi-static sweep | 99 | 0 | 0 | 0 |
| Paired hysteresis, 50 to 150 mV | 99 | 0 | 0 | 0 |
| 4a, high through the 1 µs dip and 10 µs recovery | 99 | 0 | 0 | 0 |
| 4b, 3 µs fault at 0.60 V | 99 | 0 | 0 | 0 |
| 4b, 3 µs fault at falling trip − 50 mV | 93 | 0 | 6 | 0 |
| 4c, step to 0.4 V | 39 | 60 | 0 | 0 |
| 4c, cold 100 µs ramp | 99 | 0 | 0 | 0 |
| 4c, cold 10 µs ramp | 99 | 0 | 0 | 0 |
| Released high without pull-up | 99 | 0 | 0 | 0 |
| 4d, 12 V/s startup | 0 | 0 | 99 | 0 |
| 4d, return from 0.60 V | 0 | 99 | 0 | 0 |
| 4d, return from trip − 50 mV | 0 | 99 | 0 | 0 |
| 4d, 12 V/s recovery from 0.4 V | 87 | 0 | 12 | 0 |
| 4d, 100 µs paused startup | 0 | 1 | 98 | 0 |
| 4d, 10 µs paused startup | 0 | 99 | 0 | 0 |

#### 4a: minimum loaded pin margin above half-rail through the 1 µs dip and recovery

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 292 mV / 290 mV / 289 mV | 292 mV / 290 mV / 288 mV | 291 mV / 289 mV / 287 mV |
| `ss` | 290 mV / 287 mV / 285 mV | 290 mV / 287 mV / 285 mV | 290 mV / 288 mV / 285 mV |
| `ff` | 294 mV / 293 mV / 291 mV | 293 mV / 292 mV / 290 mV | 290 mV / 288 mV / 287 mV |
| `sf` | 293 mV / 292 mV / 290 mV | 293 mV / 291 mV / 289 mV | 292 mV / 291 mV / 289 mV |
| `fs` | 291 mV / 289 mV / 287 mV | 291 mV / 289 mV / 287 mV | 289 mV / 286 mV / 285 mV |
| `res_bcs` | 292 mV / 290 mV / 289 mV | 292 mV / 290 mV / 288 mV | 291 mV / 289 mV / 287 mV |
| `res_wcs` | 292 mV / 291 mV / 289 mV | 292 mV / 290 mV / 288 mV | 291 mV / 289 mV / 287 mV |
| `hbt_bcs` | 292 mV / 290 mV / 289 mV | 292 mV / 290 mV / 288 mV | 291 mV / 289 mV / 287 mV |
| `hbt_wcs` | 292 mV / 290 mV / 289 mV | 292 mV / 290 mV / 288 mV | 291 mV / 289 mV / 287 mV |
| `bcs` | 294 mV / 293 mV / 291 mV | 293 mV / 292 mV / 290 mV | 290 mV / 288 mV / 287 mV |
| `wcs` | 290 mV / 287 mV / 285 mV | 290 mV / 287 mV / 285 mV | 290 mV / 288 mV / 285 mV |

#### 4b: 0.60 V fault, assertion from overdrive entry (µs); bold misses the 3 µs deadline

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 1.788 / 1.888 / 1.981 | 1.885 / 1.987 / 2.081 | 2.127 / 2.232 / 2.328 |
| `ss` | 1.875 / 1.976 / 2.070 | 1.867 / 1.969 / 2.064 | 2.055 / 2.161 / 2.258 |
| `ff` | 1.793 / 1.893 / 1.985 | 1.940 / 2.041 / 2.133 | 2.198 / 2.303 / 2.395 |
| `sf` | 1.699 / 1.800 / 1.894 | 1.788 / 1.891 / 1.986 | 2.005 / 2.110 / 2.208 |
| `fs` | 1.883 / 1.981 / 2.074 | 1.987 / 2.088 / 2.180 | 2.252 / 2.356 / 2.450 |
| `res_bcs` | 1.489 / 1.571 / 1.646 | 1.564 / 1.647 / 1.723 | 1.760 / 1.847 / 1.925 |
| `res_wcs` | 2.114 / 2.235 / 2.347 | 2.237 / 2.359 / 2.473 | 2.529 / 2.655 / 2.770 |
| `hbt_bcs` | 1.788 / 1.888 / 1.981 | 1.885 / 1.987 / 2.081 | 2.127 / 2.232 / 2.328 |
| `hbt_wcs` | 1.788 / 1.888 / 1.981 | 1.885 / 1.987 / 2.081 | 2.127 / 2.232 / 2.328 |
| `bcs` | 1.487 / 1.569 / 1.644 | 1.605 / 1.688 / 1.764 | 1.816 / 1.903 / 1.978 |
| `wcs` | 2.205 / 2.326 / 2.439 | 2.207 / 2.329 / 2.445 | 2.440 / 2.566 / 2.684 |

#### 4b: trip − 50 mV fault, assertion from overdrive entry (µs); bold misses the 3 µs deadline

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 1.416 / 1.525 / 1.621 | 1.535 / 1.644 / 1.741 | 1.713 / 1.824 / 1.923 |
| `ss` | 1.350 / 1.458 / 1.554 | 1.464 / 1.573 / 1.670 | 1.648 / 1.760 / 1.860 |
| `ff` | 1.489 / 1.597 / 1.692 | 1.606 / 1.715 / 1.810 | 1.761 / 1.870 / 1.965 |
| `sf` | 1.361 / 1.468 / 1.565 | 1.469 / 1.578 / 1.675 | 1.633 / 1.744 / 1.844 |
| `fs` | — (unscored) / 1.577 / 1.672 | 1.596 / 1.704 / 1.800 | 1.784 / 1.895 / 1.993 |
| `res_bcs` | 1.168 / — (unscored) / 1.336 | 1.266 / 1.356 / 1.436 | 1.414 / 1.507 / 1.587 |
| `res_wcs` | 1.689 / 1.817 / 1.932 | 1.829 / 1.960 / 2.075 | 2.042 / 2.174 / 2.291 |
| `hbt_bcs` | 1.416 / 1.525 / 1.621 | 1.535 / 1.644 / 1.741 | 1.713 / 1.824 / 1.923 |
| `hbt_wcs` | 1.416 / 1.525 / 1.621 | 1.535 / 1.644 / 1.741 | 1.713 / 1.824 / 1.923 |
| `bcs` | — (unscored) / 1.316 / 1.395 | 1.324 / 1.414 / 1.493 | — (unscored) / 1.545 / 1.624 |
| `wcs` | 1.608 / 1.736 / 1.851 | 1.744 / 1.874 / 1.989 | — (unscored) / — (unscored) / 2.215 |

#### 4c: released-to-0.4 V step, `RST_N` at 0.20 V from overdrive entry (µs); bold within 3 µs and held

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 3.392 / 3.540 / 3.682 | **2.800** / **2.916** / 3.026 | **2.888** / 3.004 / 3.108 |
| `ss` | 29.936 / 30.284 / 30.568 | 3.950 / 4.156 / 4.352 | **2.957** / 3.081 / 3.193 |
| `ff` | **2.647** / **2.754** / **2.855** | **2.617** / **2.726** / **2.826** | **2.904** / 3.017 / 3.116 |
| `sf` | 3.412 / 3.603 / 3.786 | **2.649** / **2.778** / **2.901** | **2.685** / **2.804** / **2.911** |
| `fs` | 28.783 / 29.112 / 29.382 | 3.086 / 3.198 / 3.303 | 3.138 / 3.251 / 3.353 |
| `res_bcs` | **2.962** / 3.090 / 3.212 | **2.367** / **2.463** / **2.554** | **2.405** / **2.501** / **2.586** |
| `res_wcs` | 3.861 / 4.030 / 4.193 | 3.273 / 3.412 / 3.542 | 3.416 / 3.555 / 3.679 |
| `hbt_bcs` | 3.392 / 3.540 / 3.682 | **2.800** / **2.916** / 3.026 | **2.888** / 3.004 / 3.108 |
| `hbt_wcs` | 3.392 / 3.540 / 3.682 | **2.800** / **2.916** / 3.026 | **2.888** / 3.004 / 3.108 |
| `bcs` | **2.231** / **2.318** / **2.400** | **2.184** / **2.273** / **2.355** | **2.407** / **2.502** / **2.583** |
| `wcs` | 35.668 / 36.141 / 36.519 | 4.401 / 4.635 / 4.856 | 3.470 / 3.617 / 3.750 |

#### 4c: cold start on the 100 µs ramp, highest loaded pin in the 0.4 V pause

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 0.86 mV / 0.86 mV / 0.86 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `ss` | 3.32 mV / 3.32 mV / 3.32 mV | 1.14 mV / 1.14 mV / 1.14 mV | 0.48 mV / 0.48 mV / 0.48 mV |
| `ff` | 0.36 mV / 0.36 mV / 0.36 mV | 0.25 mV / 0.25 mV / 0.25 mV | 0.19 mV / 0.19 mV / 0.19 mV |
| `sf` | 1.55 mV / 1.55 mV / 1.55 mV | 0.70 mV / 0.70 mV / 0.70 mV | 0.36 mV / 0.36 mV / 0.36 mV |
| `fs` | 0.54 mV / 0.54 mV / 0.54 mV | 0.33 mV / 0.33 mV / 0.33 mV | 0.23 mV / 0.23 mV / 0.23 mV |
| `res_bcs` | 0.86 mV / 0.86 mV / 0.86 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `res_wcs` | 0.86 mV / 0.86 mV / 0.86 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `hbt_bcs` | 0.86 mV / 0.86 mV / 0.86 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `hbt_wcs` | 0.86 mV / 0.86 mV / 0.86 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `bcs` | 0.36 mV / 0.36 mV / 0.36 mV | 0.25 mV / 0.25 mV / 0.25 mV | 0.19 mV / 0.19 mV / 0.19 mV |
| `wcs` | 3.32 mV / 3.32 mV / 3.32 mV | 1.14 mV / 1.14 mV / 1.14 mV | 0.48 mV / 0.48 mV / 0.48 mV |

#### 4c: cold start on the 10 µs ramp, highest loaded pin in the 0.4 V pause

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 0.88 mV / 0.88 mV / 0.88 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `ss` | 111.16 mV / 111.16 mV / 111.16 mV | 1.17 mV / 1.17 mV / 1.17 mV | 0.49 mV / 0.49 mV / 0.49 mV |
| `ff` | 0.36 mV / 0.36 mV / 0.36 mV | 0.25 mV / 0.25 mV / 0.25 mV | 0.20 mV / 0.20 mV / 0.20 mV |
| `sf` | 1.58 mV / 1.58 mV / 1.58 mV | 0.70 mV / 0.70 mV / 0.70 mV | 0.36 mV / 0.36 mV / 0.36 mV |
| `fs` | 0.54 mV / 0.54 mV / 0.54 mV | 0.34 mV / 0.34 mV / 0.34 mV | 0.24 mV / 0.24 mV / 0.24 mV |
| `res_bcs` | 0.88 mV / 0.88 mV / 0.88 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `res_wcs` | 0.88 mV / 0.88 mV / 0.88 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `hbt_bcs` | 0.88 mV / 0.88 mV / 0.88 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `hbt_wcs` | 0.88 mV / 0.88 mV / 0.88 mV | 0.47 mV / 0.47 mV / 0.47 mV | 0.29 mV / 0.29 mV / 0.29 mV |
| `bcs` | 0.36 mV / 0.36 mV / 0.36 mV | 0.25 mV / 0.25 mV / 0.25 mV | 0.20 mV / 0.20 mV / 0.20 mV |
| `wcs` | 107.11 mV / 107.11 mV / 107.11 mV | 1.17 mV / 1.17 mV / 1.17 mV | 0.49 mV / 0.49 mV / 0.49 mV |


#### 4d: fast return from 0.60 V, leaving of 0.20 V after the recovery edge starts (µs)

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 0.603 / 0.551 / 0.517 | 0.579 / 0.531 / 0.501 | 0.552 / 0.508 / 0.481 |
| `ss` | 0.636 / 0.581 / 0.545 | 0.609 / 0.559 / 0.527 | 0.579 / 0.533 / 0.506 |
| `ff` | 0.574 / 0.524 / 0.491 | 0.553 / 0.505 / 0.476 | 0.530 / 0.486 / 0.460 |
| `sf` | 0.641 / 0.584 / 0.546 | 0.617 / 0.564 / 0.530 | 0.592 / 0.542 / 0.512 |
| `fs` | 0.568 / 0.521 / 0.489 | 0.544 / 0.500 / 0.473 | 0.516 / 0.476 / 0.453 |
| `res_bcs` | 0.539 / 0.493 / 0.462 | 0.522 / 0.479 / 0.451 | 0.504 / 0.464 / 0.441 |
| `res_wcs` | 0.656 / 0.596 / 0.558 | 0.624 / 0.569 / 0.534 | 0.583 / 0.532 / 0.502 |
| `hbt_bcs` | 0.603 / 0.551 / 0.517 | 0.579 / 0.531 / 0.501 | 0.552 / 0.508 / 0.481 |
| `hbt_wcs` | 0.603 / 0.551 / 0.517 | 0.579 / 0.531 / 0.501 | 0.552 / 0.508 / 0.481 |
| `bcs` | 0.516 / 0.471 / 0.441 | 0.501 / 0.459 / 0.432 | 0.487 / 0.447 / 0.424 |
| `wcs` | 0.695 / 0.633 / 0.592 | 0.660 / 0.603 / 0.567 | 0.616 / 0.564 / 0.533 |

#### 4d: fast return from trip − 50 mV, leaving of 0.20 V after the recovery edge starts (µs)

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 0.576 / 0.524 / 0.490 | 0.551 / 0.503 / 0.474 | 0.523 / 0.480 / 0.454 |
| `ss` | 0.609 / 0.553 / 0.518 | 0.582 / 0.531 / 0.500 | 0.550 / 0.505 / 0.478 |
| `ff` | 0.547 / 0.497 / 0.465 | 0.526 / 0.479 / 0.450 | 0.500 / 0.457 / 0.432 |
| `sf` | 0.614 / 0.557 / 0.519 | 0.590 / 0.537 / 0.504 | 0.564 / 0.516 / 0.487 |
| `fs` | 0.542 / 0.493 / 0.463 | 0.516 / 0.472 / 0.445 | 0.485 / 0.446 / 0.423 |
| `res_bcs` | 0.516 / 0.468 / 0.439 | 0.498 / 0.454 / 0.427 | 0.479 / 0.439 / 0.416 |
| `res_wcs` | 0.623 / 0.565 / 0.527 | 0.590 / 0.537 / 0.503 | 0.547 / 0.500 / 0.471 |
| `hbt_bcs` | 0.576 / 0.524 / 0.490 | 0.551 / 0.503 / 0.474 | 0.523 / 0.480 / 0.454 |
| `hbt_wcs` | 0.576 / 0.524 / 0.490 | 0.551 / 0.503 / 0.474 | 0.523 / 0.480 / 0.454 |
| `bcs` | 0.493 / 0.447 / 0.418 | 0.478 / 0.435 / 0.409 | 0.460 / 0.421 / 0.398 |
| `wcs` | 0.663 / 0.601 / 0.561 | 0.627 / 0.571 / 0.535 | 0.581 / 0.532 / 0.502 |

#### Smallest signed margins (corner results; no mismatch sampled)

| Quantity | Smallest margin | Unit | Record |
|---|---:|---|---|
| 4a pin margin above half-rail (V) | 0.285 | `full_fs_125_132` | `2026-12-28-switched-coupling` |
| 4b at 0.60 V: 3 µs less assertion (µs) | 0.230 | `full_res_wcs_125_132` | `2026-12-28-switched-coupling-grid` |
| 4b at trip − 50 mV: 3 µs less assertion (µs) | 0.709 | `full_res_wcs_125_132` | `2026-12-28-switched-coupling-grid` |
| 4c step: 3 µs less assertion, signed (µs) | -33.519 | `full_wcs_m40_132` | `2026-12-28-switched-coupling-grid` |
| 4c step: 0.20 V less the highest pin after the deadline, signed (mV) | -200.791 | `full_sf_m40_120` | `2026-12-28-switched-coupling` |
| cold 100 µs ramp: 0.20 V less the highest pin (mV) | 196.681 | `full_ss_m40_108` | `2026-12-28-switched-coupling` |
| cold 10 µs ramp: 0.20 V less the highest pin (mV) | 88.836 | `full_ss_m40_108` | `2026-12-28-switched-coupling` |
| 4d fast return from 0.60 V: earliest leaving after the rising-trip crossing less the 1 µs floor (µs) | -0.711 | `full_bcs_125_132` | `2026-12-28-switched-coupling-grid` |
| 4d fast return from trip − 50 mV: earliest leaving after the rising-trip crossing less the 1 µs floor (µs) | -0.737 | `full_bcs_125_132` | `2026-12-28-switched-coupling-grid` |

#### Every miss, unscored result and missing run

- 4b, 3 µs fault at falling trip − 50 mV, unscored (6): `full_fs_m40_108`, `full_res_bcs_m40_120`, `full_bcs_m40_108`, `full_bcs_125_108`, `full_wcs_125_108`, `full_wcs_125_120`
- 4c, step to 0.4 V, outside (60): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_132`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`
- 4d, 12 V/s startup, unscored (99): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_27_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_108`, `full_hbt_bcs_27_120`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`
- 4d, return from 0.60 V, outside (99): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_27_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_108`, `full_hbt_bcs_27_120`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`
- 4d, return from trip − 50 mV, outside (99): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_27_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_108`, `full_hbt_bcs_27_120`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`
- 4d, 12 V/s recovery from 0.4 V, unscored (12): `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`
- 4d, 100 µs paused startup, outside (1): `full_res_bcs_27_132`
- 4d, 100 µs paused startup, unscored (98): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_108`, `full_hbt_bcs_27_120`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`
- 4d, 10 µs paused startup, outside (99): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_27_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_108`, `full_hbt_bcs_27_120`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`

**Where the step stops asserting in time.** `python3 sim/reset-path/step_probe.py`
([record](../sim/reset-path/records/2026-12-28-step-floor-retimed.md)) steps from release to 0.40, 0.45, 0.50 and
0.55 V for 100 µs at eight points, with the 1 µs dip and the 3 µs fault in
the same transient. Times run from overdrive entry (each sample's measured falling trip less
50 mV, on the generated edge) to `RST_N ≤ 0.20 V`;
**bold** marks a step that reached it within 3 µs and stayed there to the
recovery.

| Point | 0.40 V | 0.45 V | 0.50 V | 0.55 V | Lowest tested step within 3 µs and held |
|---|---:|---:|---:|---:|---|
| `bcs`, −40 °C, 1.08 V | **2.231** | **1.925** | **1.727** | **1.588** | 0.40 V |
| `tt`, 27 °C, 1.20 V | **2.916** | **2.531** | **2.290** | **2.118** | 0.40 V |
| `tt`, −40 °C, 1.20 V | 3.540 | **2.674** | **2.304** | **2.060** | 0.45 V |
| `ss`, 27 °C, 1.20 V | 4.156 | **2.774** | **2.382** | **2.141** | 0.45 V |
| `fs`, −40 °C, 1.20 V | 29.112 | **2.891** | **2.446** | **2.172** | 0.45 V |
| `res_wcs`, 27 °C, 1.20 V | 3.412 | **2.983** | **2.709** | **2.510** | 0.45 V |
| `ss`, −40 °C, 1.20 V | 30.284 | 3.537 | **2.620** | **2.234** | 0.50 V |
| `wcs`, −40 °C, 1.20 V | 36.140 | 4.017 | 3.056 | **2.620** | 0.55 V |

The campaign tests two low supplies against the deadline: the 3 µs fault at
0.60 V, within at all 99 units, and the 0.4 V step, within at 39 of them.
So 0.40 V is the lowest tested supply supporting valid low in time at those
39 units and 0.60 V at the other 60. At its eight points the probe places
the floor between 0.40 and 0.55 V, highest at the cold joint slow corner.
At `res_wcs`, 27 °C the 0.45 V step asserts in 2.983 µs with the pin at
0.09 V at the deadline.

**The mechanism, from the probe's node table.** At a 0.4 V rail in `ss`
and `fs`, −40 °C, the pair decides: `oa` falls to 0.016 and 0.027 V and
`na` to 0.027 and 0.033 V within 0.5 µs, while `nb` stays at 0.30 and
0.25 V. `cmp_b` rises only to 0.08 and 0.12 V: `CSN`, on that bias gate,
out-sinks `CSP`, whose gate drive is the 0.37 V the rail leaves it. The
buffer's 1 µm NMOS cannot sink `RF`'s current at that level, `cmp` never
falls, and `flt` discharges through `RPD` alone, 0.81 V at the end of the
fall, 0.72, 0.65, 0.56, 0.50, 0.44 and 0.33 V at 0.5, 1, 2, 3, 5 and
10 µs, until the output inverter flips near 0.2 V and the pin asserts 29
to 36 µs after the fall. In `bcs` at the same temperature `cmp_b` reaches
0.387 V, `cmp` falls in 0.5 µs, `flt` is at 0.03 V within 3 µs and the
pin asserts in 2.231 µs. Where the second stage does decide but the rail
is slow or the resistor long (`tt`, `res_wcs` and `ss` at 27 °C), `cmp_b`
sits at 0.37 to 0.38 V and the buffer takes 1.5 to 2 µs to pull `cmp`
down: 0.41 V at 0.5 µs, 0.31 at 1 µs and 0.14 at 2 µs at `ss`, 27 °C,
and the step asserts in 2.9 to 4.2 µs. The dip and the fault at 0.60 V are
untouched at all eight points: `flt` stays at 0.327 to 0.495 V in the dip
(pin margin +0.287 to +0.294 V) and the fault asserts with the pin at
0.00 V.

**Widening the second stage did not fix it.** The obvious candidate, `CSP`
at 30 or 60 µm with `IANB` at 10 µm (`candidates/csp30_ianb10.spice`,
`candidates/csp60_ianb10.spice`;
[record](../sim/reset-path/records/2026-12-28-step-floor-retimed.md)), was
probed at the same eight points. Neither asserts the 0.40 V step at any of
them. At 60 µm the 3 µs fault at 0.60 V is lost at all eight (pin minimum
0.60 V). At 30 µm it still asserts at `bcs`, −40 °C and at `tt` and
`res_wcs`, 27 °C (pin minimum 0.000 V) and is lost at the other five; a
0.55 V step reaches 0.20 V only at `tt` (3.019 µs) and `res_wcs` (3.601 µs),
both after the deadline. A likely reading is that `oa` is set by the pair's
own current balance and the stage only compares it with the level at which
`CSP` carries what `CSN` sinks, so widening `CSP` moves that level until the
stage reads released while the pair reads asserted. These two sizings are
all that was tested; they do not show that no sizing can work. A stage
whose current the pair sets from the NMOS side, or a reference-free
low-rail assertion path, are the directions to try next, each re-verified
for rows 2 and 3 over the whole grid; neither is designed here.

**Headroom for mismatch.** The smallest margins over the 99 units are in
the table above: 0.285 V of pin margin above half-rail in the dip
(`fs`, 125 °C, 1.32 V), 0.230 µs on the 0.60 V fault and 0.709 µs on the
trip − 50 mV fault (both `res_wcs`, 125 °C, 1.32 V), and 88.8 mV between
the 0.20 V limit and the highest cold-start pin (`ss`, −40 °C, on the
10 µs ramp, 111.16 mV). These are corner measurements with mismatch
unsampled. The step's smallest margin is −33.5 µs at `wcs`, −40 °C, 1.32 V,
and the hold after its deadline is missed by up to 200.8 mV, with the pin
at the 0.4 V rail at every unit that misses it.

**Area.** Unchanged from the second increment: the export is the same
netlist, 4,383 µm² for the filter and output inverter without `RPD` and
7,594.05 µm² with it, 5.6 % and 3.3 % below the first cut on the same
basis.

**Trade-offs, against the proposed 4d limits.** The fast returns release
0.40 to 0.70 µs after the recovery edge starts at all 99 units, against
0.56 to 0.83 µs at the eight units the earlier export ran and the 1 µs minimum: `C2` lifts the filter
node by two fifths of the recovering step, which is what rejects the dip,
and the same coupling releases the pin sooner. The 10 µs paused startup
releases before 1 µs at all 99 units and the 100 µs paused startup at one
(`res_bcs`, 27 °C, 1.32 V), with an inconclusive bracket at the other 98.
The 12 V/s recovery from 0.4 V is within both 4d limits at 87 units and
inconclusive at the twelve `ff`, `fs`, `res_bcs` and `bcs` points at 125 °C,
whose brackets straddle the 1 µs floor.

**What remains.** Rows 4a and 4b and both cold pauses are within at all 99
units on this export; the 1 µs dip and the 3 µs faults are settled. The
released-to-0.4 V step is within 3 µs at 39 units and outside at 60, with
no floor below 0.60 V established by the campaign and 0.40 to 0.55 V from
the probe; closing it needs a change to the way the comparator's second
stage is biased at a low rail, re-verified for rows 2 and 3 over the grid.
The fast returns release earlier than 4d's minimum everywhere. Both are
reported, not relaxed.

### Fault bottom at seven digits and a second stage gated by `oa` (#83, fourth increment)

The export is unchanged in this increment (`975cc744…`). The bench's fault
bottom is corrected and the six unscored units are re-run; the low-rail
assertion path is probed with the second stage's pull-down gated by the
pair output instead of the bias gate, and the result is reported without
changing the export.

**The six unscored units: the cause.** ngspice 47 hands a `meas` result to
the control script at seven significant digits, while the line it prints
keeps `measureprec`. `m_vfall` is printed as 0.9010779856675 at
`full_bcs_m40_108`, but `let const.fault_bottom = m_vfall - 0.05` read
0.9010780 there, and `floor(0.8510780 * 1e6) / 1e6` is 0.851078, the
microvolt above the overdrive level. Replaying all 99 recorded trips in
ngspice 47 with the old rule reproduces all 99 recorded bottoms. Six of
those bottoms land on the microvolt above the overdrive level, which is
within 50 nV of that boundary (`full_fs_m40_108` 0.76 nV, `full_bcs_m40_108` 14.33 nV,
`full_res_bcs_m40_120` 22.61 nV, `full_wcs_125_120` 22.67 nV,
`full_bcs_125_108` 27.32 nV, `full_wcs_125_108` 46.05 nV).

**The change** (`sim/reset-path/run.py`). The dated rerun measured the
crossing a second time with a fixed 0.9 V offset. Across the original 99
trips, that rule reproduces 93 original bottoms and lowers the six by
1 µV. Fresh campaign and comparison decks measure the residual from each
sample's own rounded `m_vfall`, so the second measurement retains
sub-picovolt precision across the grid's supply range. The deck subtracts
a 10 nV guard before flooring to the microvolt and clamps eligible faults
at 0.40 V. A trip of 0.450000000 V therefore produces a valid 0.40 V
fault, and a trip of 0.770000049 V produces a 0.720000 V fault.
The scoring tolerance is unchanged. Replaying the original 99 trips with
the current rule gives the same six corrections and raises the check
unit `full_ff_125_132` from 0.877394 V to 0.877395 V, still below its
0.8773950106692 V overdrive level. Archived campaign and comparison decks
are verified by matching each report's digest and transcript marker
against the deck version that generated it.

**The re-run** ([record](../sim/reset-path/records/2026-12-28-fault-floor.md),
`klt-sim-9c043bf2c4cf`, 7 of 7 decks passed in 1755 s). Every bottom is now
below trip − 50 mV by 0.95 to 1.01 µV, and every trip − 50 mV fault
asserts within the deadline and holds. Rows 2 and 3, 4a, the 0.60 V fault
and both cold ramps are within at all seven, with the same margins as
before (dip pin margin +0.287 to +0.294 V); the 0.4 V step is within at
`bcs_m40_108` and `bcs_125_108` and outside at the other five, as on the
earlier records, and 4d is unchanged.

| Unit | Falling trip (V) | Bottom, old → new (V) | New bottom below trip − 50 mV | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---:|---|---:|---:|---:|---|
| `full_bcs_125_108` | 0.9257799726786 | 0.875780 → 0.875779 | 972.68 nV | 1.454 | 0.00009 | yes |
| `full_bcs_m40_108` | 0.9010779856675 | 0.851078 → 0.851077 | 985.67 nV | 1.227 | 0.00007 | yes |
| `full_ff_125_132` | 0.9273950106692 | 0.877394 → 0.877394 | 1010.67 nV | 1.965 | 0.00009 | yes |
| `full_fs_m40_108` | 0.9021769992423 | 0.852177 → 0.852176 | 999.24 nV | 1.469 | 0.00007 | yes |
| `full_res_bcs_m40_120` | 0.9009259773925 | 0.850926 → 0.850925 | 977.39 nV | 1.258 | 0.00007 | yes |
| `full_wcs_125_108` | 0.9066409539531 | 0.856641 → 0.856640 | 953.95 nV | 1.963 | 0.00011 | yes |
| `full_wcs_125_120` | 0.9066419773273 | 0.856642 → 0.856641 | 977.33 nV | 2.096 | 0.00011 | yes |

Over the 99 `full` units, `python3 sim/reset-path/grid.py` now counts 4b
at trip − 50 mV as 99 within, 0 outside, 0 unscored; the smallest margin
is unchanged at 0.709 µs (`full_res_wcs_125_132`). The counts of every
other row are those of the third increment above.

**The 0.4 V step: a second stage whose pull-down is off when asserted.**
With `CSN` on the bias gate, the stage at a 0.4 V rail is a PMOS at 0.38 V
of gate drive against an NMOS at 0.25 to 0.30 V, both below threshold at
the cold slow corners, and `cmp_b` stays near 0.1 V. Three candidates
([record](../sim/reset-path/records/2026-12-28-second-stage.md),
`candidates/csn_oa_ianb20.spice`, `csn_oa_w1_ianb20.spice`,
`nmos_stage_ianb20.spice`) remove that contest by gating the pull-down from
the pair output, so it is off whenever the pair reads asserted:

- `csn_oa_ianb20`: `CSN`'s gate moves from `nb` to `oa`; the buffer NMOS
  `IANB` is 20 µm so `cmp` can sink `RF`'s current at a 0.4 V rail.
- `csn_oa_w1_ianb20`: the same with `CSN` at 1 µm (its released-state
  current is not measured here).
- `nmos_stage_ianb20`: `CSP`/`CSN` replaced by a PMOS copy of `P1` mirrored
  from `na` over an NMOS copy of `NR` gated by `oa`.

At all eight points `cmp_b` now reaches the rail and `cmp` falls within
0.5 to 1 µs, and the three candidates agree within 0.05 µs. Times run from
overdrive entry to `RST_N ≤ 0.20 V`; **bold** marks a step within 3 µs and
held to the recovery (the export in parentheses).

| Point | 0.40 V | 0.45 V | 0.50 V | 0.55 V | Lowest tested step within 3 µs and held |
|---|---:|---:|---:|---:|---:|
| `bcs`, −40 °C, 1.08 V | **2.085** (2.231) | **1.840** | **1.671** | **1.552** | 0.40 V (0.40 V) |
| `tt`, 27 °C, 1.20 V | **2.670** (2.916) | **2.400** | **2.204** | **2.057** | 0.40 V (0.40 V) |
| `tt`, −40 °C, 1.20 V | **2.991** (3.540) | **2.520** | **2.214** | **2.000** | 0.40 V (0.45 V) |
| `ss`, 27 °C, 1.20 V | **2.927** (4.156) | **2.525** | **2.253** | **2.057** | 0.40 V (0.45 V) |
| `res_wcs`, 27 °C, 1.20 V | 3.156 (3.412) | **2.843** | **2.616** | **2.445** | 0.45 V (0.45 V) |
| `fs`, −40 °C, 1.20 V | 3.271 (29.112) | **2.689** | **2.336** | **2.096** | 0.45 V (0.45 V) |
| `ss`, −40 °C, 1.20 V | 3.870 (30.284) | **2.956** | **2.469** | **2.150** | 0.45 V (0.50 V) |
| `wcs`, −40 °C, 1.20 V | 4.465 (36.140) | 3.450 | **2.897** | **2.530** | 0.50 V (0.55 V) |

The times are `csn_oa_w1_ianb20`'s; the other two are within 0.05 µs of them.
The 29 to 36 µs misses become 3.3 to 4.5 µs, and the lowest tested supply
within the deadline drops one 50 mV step at `tt` and `ss`, −40 °C and at
`wcs`, −40 °C. The dip and the 0.60 V fault are intact at all eight points
for all three: `flt` stays at 0.320 to 0.497 V in the dip (pin margin
+0.287 to +0.294 V; the export: 0.327 to 0.495 V and the same margins)
and the fault asserts with the pin at 0.000 V.

**What still bounds the step.** The trace at `wcs`, −40 °C with
`csn_oa_w1_ianb20`: `cmp_b` 0.364 V and `cmp` 0.004 V at 0.5 µs, then
`flt` 0.708, 0.520, 0.241, 0.088, 0.015 V at 0.5, 1, 2, 3.125, 5 µs, and
`rst_i` leaves ground only between 0.088 and 0.015 V of `flt`. At a 0.4 V
rail and −40 °C the output inverter's PMOS carries tens of nA at most, so
`rst_i` rises only when `flt` is within a few tens of millivolts of
ground, and the filter node must discharge through `RF` from 0.81 V to
there: 2.4 time constants, 1.63 µs each at the `wcs` resistor and
capacitor skews. Widening `IBP` to 36 µm was slower at every point (4.1
µs at `tt`, 27 °C; 36 to 37 µs at `ss` and `wcs`, −40 °C, where the
0.60 V fault is lost at `wcs`). Narrowing `IBP` to 6 µm or 4 µm increased
the step delay by 0.1 to 0.8 µs
([records](../sim/reset-path/records/2026-12-28-second-stage-ibp36.md),
[`…-ibp-narrow`](../sim/reset-path/records/2026-12-28-second-stage-ibp-narrow.md)).
The step is bound after the comparator now: by the `RF` discharge to the
output inverter's low-rail switching level. Closing it at the cold slow
corners needs either a faster discharge path that is off during a 1 µs
dip or an output stage that switches at a higher `flt` on a 0.4 V rail;
neither is designed here.

**Status of the candidate.** None of the three is the export. Changing the
second stage moves the comparator's decision from the pair's balance
(`oa = na`) to the level at which its pull-down carries the mirrored pair
current, a shift of a few millivolts in the trips that rows 2 and 3 must
be re-verified for over the whole grid, together with rows 4a to 4c, the
`nocap` controls and the supply current. The fleet was over-subscribed
through this increment (every launch waited on `--wait-for-capacity`, one
seven-unit rerun was reclaimed by Spot after 124 s), so that campaign was
not started; `csn_oa_w1_ianb20` is the candidate to carry into it.

### A clamp on the filter node, referenced to the rail (#83, fifth increment)

The export is unchanged (`975cc744…`). No candidate below both asserts the
0.40 V step in time and keeps the 1 µs dip at every probed point.

**The idea.** After the second-stage change the step is bound by the `RF`
discharge from about 0.8 V. After the fall the filter node sits above the
new rail, by more in a 0.4 V step than in a 0.6 V dip. A PMOS `XPK` (source
`flt`, gate `vdd`) conducts only in that condition and charges a node `kx`;
an NMOS `XNK` gated by `kx` discharges `flt`. It is off in the released
steady state. All variants but `x` sit on `csn_oa_w1_ianb20`. What differs
between them is how `kx` leaks.

**Records.** Three probes on the batch fleet, each at the same 16 points
(`step_probe.py --wide`): the joint slow corner from 1.08 V, the slow-step
points and the 1.32 V starting supply. A dip fails when the loaded pin
crosses half-rail; a step is missed when the pin is above 0.20 V at or after
the 3 µs deadline. The 3 µs fault at 0.60 V asserts at every point of every
variant.

| Netlist | `kx` leak | Dip failures | 0.40 V step misses | Slowest 0.40 V step (µs) | Smallest passing dip margin (V) |
|---|---|---:|---:|---:|---:|
| export | — | 0 | 11 | 36.519 | +0.285 |
| `f` (`candidates/clamp_bias_leak.spice`) | copy of the bias gate | 4 | 1 | 4.200 | +0.284 |
| `x`: `f` on the export's comparator | copy of the bias gate | 3 | 6 | 35.150 | +0.284 |
| `a1` | bias gate and an off NMOS | 5 | 1 | 3.624 | +0.284 |
| `c3` | bias gate and an off NMOS | 2 | 5 | 4.488 | +0.285 |
| `vd` (`candidates/clamp_rail_leak.spice`) | NMOS gated by `vdd` | 0 | 6 | 4.265 | +0.284 |

Records:
[bias leak](../sim/reset-path/records/2026-12-28-step-clamp-bias-leak.md)
(`f`, `n` to `r`, `x`),
[off leak](../sim/reset-path/records/2026-12-28-step-clamp-off-leak.md)
(`a1` to `c3`),
[rail leak](../sim/reset-path/records/2026-12-28-step-clamp-rail-leak.md)
(`va` to `vh`).

**What the three sets show.**

- With the leak gated by `vdd`, all eight sizings keep the dip at all 16
  points. The leak also takes most of the clamp's strength at −40 °C: `vd`
  misses at `fs` (3.042 µs, 1.20 V), `ss` (3.590 and 3.597 µs) and `wcs`
  (4.265, 4.140 and 4.145 µs at 1.08, 1.20 and 1.32 V). The lowest tested
  step at which every point reaches valid low by the deadline and stays low
  from the deadline onward is 0.50 V.
- With the bias-gate leak, `f` meets the 0.40 V step at 15 points
  (1.629 to 2.797 µs) and fails the dip at `bcs`, `res_bcs` and `sf`,
  125 °C, and `tt`, 27 °C, all from 1.32 V. There the coupled step leaves
  `flt` furthest above the 0.6 V rail.
- `wcs`, −40 °C from 1.08 V was missed by every variant (3.6 µs at best).
  The filter node starts about 0.3 V above the 0.4 V rail there, and no
  tested `XPK` width gave a useful current at that drive. Its lowest tested
  step at valid low from the deadline onward is 0.50 V.
- The comparator change is still needed: `x` misses at six points, up to
  35 µs.

**Not established.** The lowest step at which the pin stays low from its
first assertion, not only from the deadline, is unverified for every variant:
the probe times the first falling crossing and does not look for a later rise
before the deadline, as the full campaign's `relapse` measurement does. No variant was run on the 99-unit grid, so rows 2 and
3, both cold ramps, the trip − 50 mV fault, the `nocap` controls, row 4d and
supply current are unmeasured for all of them, and each step is timed with
the export's falling trip. The fleet refused the last launches with
`batch_no_capacity` after 600 s waits, including a re-probe of named
candidates together with `csn_oa_w1_ianb20` alone; how much of `vd`'s gain
over that netlist is the clamp's is therefore not measured at these points.
At the earlier record's `wcs`, −40 °C, 1.20 V point it reads 4.465 µs
without the clamp and 4.140 µs with `vd`'s.

**Area (pre-layout, gate `w × l`).** `vd`'s three clamp devices are
11.2 µm² and `f`'s 3.9 µm²; the second-stage change adds about 8 µm²
(`IANB` 0.5 to 10 µm², `CSN` 4 to 2 µm²).

**Next.** The drive available to a clamp referenced to the rail is the same
quantity that separates the step from the dip, so sizing alone did not open
a window at both the 1.08 V cold step and the 1.32 V hot dip. A stronger
start for the step (more coupling through `C2`, re-checking rows 4a and 4b)
or an output stage that switches at a higher `flt` on a 0.4 V rail remain
untried.

### Finger width of the output devices at a 0.4 V rail (#83, sixth increment)

The export is unchanged (`975cc744…`). The netlist draws every device with
`ng=1`, and at a 0.4 V rail and −40 °C the model's `sg13_lv_pmos` current
does not rise with single-finger width
([record](../sim/reset-path/records/2026-12-29-pmos-finger-width.md),
`sim/reset-path/width_probe.py`, one operating-point deck at `wcs`;
L = 0.5 µm, gate at ground, drain at half the rail):

| Total width, as drawn | Current at 0.4 V | Current at 1.2 V |
|---|---:|---:|
| 12 µm, one finger (`IBP` today) | 369 nA | 584 µA |
| 20 µm, one finger | 192 nA | 861 µA |
| 36 µm, one finger | 2.9 nA | 918 µA |
| 36 µm, `ng=6` | 1.14 µA | 1.78 mA |
| 12 µm × `m=12` | 4.43 µA | 7.01 mA |

Two consequences:

- The second-stage increment's `IBP` 36 µm trial widened a single finger. It
  removed most of the low-rail current instead of adding to it, so its slower
  step does not show that a stronger output inverter cannot help. Strength
  has to be added with `m`.
- `XIBN` (20 µm) and `XON` (100 µm) are also single fingers in the netlist. A
  fingered layout is a different device to the model at this rail: the
  extracted netlist has to be re-simulated for rows 4a to 4c, and the `XON`
  sink figure under "Output at 0.4 V" holds for the single-finger device only.

**Probe with multiplied output devices**
([record](../sim/reset-path/records/2026-12-29-step-inverter-strength.md),
the same 16 points as the fifth increment). `inv_*` candidates sit on
`csn_oa_w1_ianb20`, `clamp_inv_*` on the rail-leak clamp. A dip fails when the
loaded pin crosses half-rail; a step is missed when the pin is above 0.20 V at
or after the 3 µs deadline. The 3 µs fault at 0.60 V asserts at every point of
every netlist.

| Netlist (`IBP`/`IBN`/`ON` multipliers, `RF`) | Dip failures | 0.40 V step misses | Slowest 0.40 V step (µs) | Lowest tested step met at all 16 |
|---|---:|---:|---:|---:|
| export | 0 | 11 | 36.519 | 0.55 V |
| `csn_oa_w1_ianb20` (1/1/1, 1044 µm) | 0 | 8 | 4.585 | 0.55 V |
| `inv_p12n4` (12/4/1, 1044 µm) | 0 | 8 | 4.055 | 0.55 V |
| `inv_p12n8_rf700` (12/8/2, 700 µm) | 1 | 3 | 3.307 | 0.45 V |
| `clamp_inv_p12n6` (12/6/2, 1044 µm) | 0 | 5 | 3.823 | 0.50 V |
| `clamp_inv_p12n8_rf850` (12/8/2, 850 µm) | 0 | 3 | 3.346 | 0.45 V |
| `clamp_inv_p12n8_rf700` (12/8/2, 700 µm) | 4 | 0 | 2.902 | 0.40 V |

- `clamp_inv_p12n8_rf850` is the closest netlist that keeps the dip at all 16
  points. It misses only at `wcs`, −40 °C (3.326, 3.339 and 3.346 µs at 1.08,
  1.20 and 1.32 V).
- `clamp_inv_p12n8_rf700` meets the 0.40 V step at all 16 points, so the
  deadline is reachable at the 1.08 V cold corner. It fails the dip at
  `bcs_m40_108`, `bcs_125_132`, `res_bcs_125_132` and `res_bcs_m40_132`. The
  shorter `RF` also shortens the time constant that rejects the dip.
- The open trade is therefore dip rejection at the fast resistor and capacitor
  corners against step delay at the slow ones. Restoring the dip at `RF` =
  700 µm (more `CF` or `C2`), or a value between 700 and 850 µm, is untested.

"Met" reads the pin from the deadline to the recovery; a rise between first
assertion and the deadline is not checked. No candidate has a 99-unit result,
`nocap` controls, a row 4d or supply-current measurement, and each step is
timed with the export's falling trip. Gate area (`w × l × m`) of
`clamp_inv_p12n8_rf850` is about 170 µm² above the export (`IBP` +66, `IBN`
+70, `ON` +15, clamp 11, second stage 8), and `RF` is 194 µm² smaller.

### `RF` and `C2` between the two sides of the trade (#83, seventh increment)

The probe compares ten variants of the multiplied output stage with the
export (`975cc744…`) at the same 16 points.
[Probe record](../sim/reset-path/records/2026-12-29-step-filter-window.md)

During the 3 µs fault to 0.60 V, the loaded pin reached 0.20 V or below in all
176 decks. The highest recorded pin minimum was 0.186 mV. The probe reports
pin extrema from the start of the fall to the start of recovery and
comparator crossings. The candidates' assertion by the 3 µs deadline and
continuous low from first assertion until recovery begins remain unverified.

`RF` is in µm. `C2` and `CF` give the square plate sides (36 and 45 µm in
the export). The table gives the `IBP`/`IBN` multipliers. `ON` is at 2 in
the candidates. `k_*` carry the rail-leak clamp and `n_*` drop it.

| Netlist | `RF`, `C2`, `IBP`/`IBN` | Dip failures | 0.40 V step misses | Slowest 0.40 V step (µs) | Lowest tested step met at all 16 |
|---|---|---:|---:|---:|---:|
| export | 1044, 36, 1/1 (`ON` 1) | 0 | 11 | 36.519 | 0.55 V |
| `k_rf775` | 775, 36, 12/8 | 0 | 3 | 3.126 | 0.45 V |
| `k_rf700_c2_42` | 700, 42, 12/8 | 0 | 3 | 3.081 | 0.45 V |
| `k_rf700_cf50` | 700, 36 (`CF` 50), 12/8 | 3 | 3 | 3.243 | 0.45 V |
| `k_rf700_c2_30` | 700, 30, 12/8 | 10 | 0 | 2.808 | 0.40 V |
| `k_rf850_n4` | 850, 36, 12/4 | 5 | 3 | 3.168 | 0.45 V |
| `k_rf850_n2` | 850, 36, 12/2 | 11 | 3 | 3.117 | 0.45 V |
| `k_rf850_p24n4` | 850, 36, 24/4 | 5 | 3 | 3.221 | 0.45 V |
| `k_rf1044_p24n2` | 1044, 36, 24/2 | 6 | 5 | 3.704 | 0.50 V |
| `n_rf700_n2` | 700, 36, 12/2 | 14 | 0 | 2.965 | 0.40 V |
| `n_rf850_n2` | 850, 36, 12/2 | 8 | 3 | 3.422 | 0.45 V |

Step results use the export's falling trip and check the pin from the 3 µs
deadline until recovery begins. The interval from first assertion to the
deadline remains unchecked.

- `k_rf775` and `k_rf700_c2_42` keep the dip at all 16 points and miss the
  step only at `wcs`, −40 °C, by at most 0.126 and 0.081 µs.
- At `RF` = 700 µm, `C2` sets which side fails: 30 µm meets every step and
  loses the dip at ten points, 42 µm keeps every dip and misses three steps.
  A larger `C2` helps the dip much more than it costs the step, unlike a
  larger `CF`, which lost the dip at three points and was slower.
- A weaker pull-down in the first output inverter (`IBN` multiplier 4 or 2)
  raises its switching level but costs the dip at more points.

**Export baseline.** All 99 `full` units on `975cc744…` have verified results.
All 99 pass the dip and both 3 µs faults, and 39 pass the 0.40 V step.
All 33 `nocap` controls started released and falsely asserted on the dip.
[Grid replay](../sim/reset-path/grid.py) ·
[Control record](../sim/reset-path/records/2026-12-28-switched-coupling.md)

**Next.** The 700 µm `RF` / 42 µm `C2` pair was measured at all 16 points.
The other pairs in the proposed sweep (`RF` 600–725 µm, `C2` 39–48 µm) are
untested. The batch fleet refused the follow-up sweep for capacity. The ten
candidates still need the 99-unit grid and `nocap` controls. Open measurements
include each candidate's falling trip, rows 2 and 3, both cold ramps, the
trip − 50 mV fault, row 4d and supply current.

Relative to the export, `k_rf700_c2_42` adds about 468 µm² of MIM plate
area in `C2` (1296 to 1764 µm²) and removes 344 µm² of `RF` body;
`k_rf775` removes 269 µm² of `RF` body with the plates unchanged.

### `RF` 600-725 µm with `C2` 42-48 µm (#83, eighth increment)

The export is unchanged (`975cc744…`). Thirteen `clamp_inv_p12n8` variants and
the export ran at the same 16 points, 224 of 224 decks passed
([record](../sim/reset-path/records/2026-12-29-step-rf-c2-sweep.md)). This is
most of the sweep the seventh increment left untested; a `C2` side of 39 µm and the pair `RF` 725 µm, side 42 µm, were not run.
The smallest dip margin is the loaded pin above half-rail; a dip fails when it
is negative. Step results read the pin from the 3 µs deadline to the recovery,
with the export's falling trips.

| `RF`, `C2` side (µm) | Dip failures | 0.40 V step misses | Slowest 0.40 V step (µs) | Lowest tested step met at all 16 |
|---|---:|---:|---:|---:|
| export (1044, 36) | 0 | 11 | 36.519 | 0.55 V |
| 600, 42 | 4 | 0 | 2.737 | 0.40 V |
| 600, 45 | 3 | 0 | 2.817 | 0.40 V |
| 600, 48 | 1 | 0 | 2.839 | 0.40 V |
| 650, 42 | 2 | 0 | 2.909 | 0.40 V |
| 650, 45 | 1 | 0 | 2.984 | 0.40 V |
| 650, 48 | 0 | 1 | 3.008 | 0.45 V |
| 675, 42 | 1 | 0 | 2.996 | 0.40 V |
| 675, 45 | 0 | 1 | 3.067 | 0.45 V |
| 675, 48 | 0 | 3 | 3.091 | 0.45 V |
| 700, 45 | 0 | 3 | 3.151 | 0.45 V |
| 700, 48 | 0 | 3 | 3.174 | 0.45 V |
| 725, 45 | 0 | 3 | 3.232 | 0.45 V |
| 725, 48 | 0 | 3 | 3.254 | 0.45 V |

- `k_rf650_c2_48` keeps the dip at all 16 points (smallest margin +0.281 V,
  export +0.285 V) and misses the step at one, `wcs`, −40 °C, 1.08 V, by
  0.008 µs. No tested netlist passes both at all 16.
- The loaded pin reaches 0.20 V or below during the 3 µs fault to 0.60 V in all
  224 decks. As in the earlier probes, assertion by the deadline and a low pin
  from first assertion to recovery are not checked.
- Relative to the export, `k_rf650_c2_48` adds about 1008 µm² of `C2` plate
  (1296 to 2304 µm²) and removes 394 µm² of `RF` body. With the roughly
  170 µm² of added devices estimated for `clamp_inv_p12n8_rf850` above, the net
  is about 780 µm².

**Next (untested).** From the trend in the table, `RF` 600-640 µm with a `C2`
side of 50-54 µm may pass both at all 16 points: at 600 µm the slowest step has
0.16 µs of slack and the dip failures fall from four to one as the side grows
from 42 to 48 µm. A passing netlist then needs the 99-unit grid, the `nocap`
controls, its own falling trips, rows 2 and 3, both cold ramps, row 4d, supply
current, and a re-simulation with the multiplied devices drawn as laid out.

### `RF` 600-640 µm with `C2` 50-54 µm (#83, ninth increment)

The export is unchanged (`975cc744…`). Nine `clamp_inv_p12n8` variants and the
export ran at the same 16 points, 160 of 160 decks passed
([record](../sim/reset-path/records/2026-12-30-step-c2-wide.md)). This is the
sweep the eighth increment proposed. Columns are read as in the table above.

| `RF`, `C2` side (µm) | Dip failures | 0.40 V step misses | Slowest 0.40 V step (µs) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|---:|
| export (1044, 36) | 0 | 11 | 36.519 | 0.4003 |
| 600, 50 | 1 | 0 | 2.863 | 0.0016 |
| 600, 52 | 1 | 0 | 2.947 | 0.0483 |
| 600, 54 | 0 | 0 | 2.990 | 0.1707 |
| 620, 50 | 1 | 0 | 2.938 | 0.0292 |
| 620, 52 | 0 | 1 | 3.022 | 0.2598 |
| 620, 54 | 0 | 1 | 3.061 | 0.3447 |
| 640, 50 | 0 | 1 | 3.012 | 0.2325 |
| 640, 52 | 0 | 3 | 3.097 | 0.3811 |
| 640, 54 | 0 | 3 | 3.133 | 0.3960 |

- `k_rf600_c2_54` (`sim/reset-path/candidates/clamp_inv_p12n8_rf600_c2_54.spice`)
  is the first probed netlist that keeps the dip and meets the 0.40 V step at
  all 16 points.
- Its margins are small. The slowest step is 2.990 µs against 3 µs
  (`wcs`, −40 °C, 1.20 V), with the pin at up to 171 mV from the deadline
  against 200 mV. The dip fails at `bcs`, −40 °C, 1.08 V with a side of 52 µm
  and `RF` 600 µm, so the passing netlist is also close to that edge. No
  mismatch or layout parasitic is included in either margin.
- Relative to the export it adds 1620 µm² of `C2` plate (1296 to 2916 µm²) and
  removes 444 µm² of `RF` body. With the roughly 170 µm² of added devices
  estimated for `clamp_inv_p12n8_rf850`, the net is about 1350 µm².

**At the points of all 99 `full` units.** The export and `k_rf600_c2_54` then
ran on the same decks at every campaign point, 198 of 198 decks passed
([record](../sim/reset-path/records/2026-12-30-step-all-points.md), made with
`step_probe.py --all`).

| Netlist | Dip failures | 0.40 V step misses | Slowest 0.40 V step (µs) | Smallest dip margin (V) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|---:|---:|
| export | 0 of 99 | 60 of 99 | 36.519 | +0.285 | 0.4008 |
| `k_rf600_c2_54` | 3 of 99 | 0 of 99 | 2.990 | −0.600 | 0.1707 |

- The export's 60 step misses are the same number the full campaign counts.
- `k_rf600_c2_54` meets the 0.40 V step at all 99 points but **fails the 1 µs
  dip** at `res_bcs_m40_108`, `res_bcs_m40_120` and `res_bcs_27_108`. None of
  the three is among the 16 probed points, so that set does not bound the dip.
  Add them to it before the next sweep.
- So no probed netlist meets both targets over the grid, and the export is
  unchanged.

**Next (untested).** The dip fails where resistor and capacitor are both low and
the step is slowest at `wcs`, where both are high. The dip improves and the step
slows as the `C2` side grows, and at `RF` 600 µm the step has only 0.010 µs
left, so `RF` below 600 µm with a side of 56 µm or more is the direction to
probe. If that closes no window, the delay needs to depend less on R·C.

### Larger `C2` with smaller `CF` and `RF` (#83, tenth increment)

The export is unchanged (`975cc744…`). `clamp_inv_p12n8` variants were probed
at the 16 `--wide` points plus the three `res_bcs` points that failed the dip
above (`step_probe.py --binding`), in two sweeps: `RF` 450-600 µm with `C2`
sides of 52-66 µm
([record](../sim/reset-path/records/2026-12-30-step-low-rf.md), 342 of 342
decks passed), then `C2` sides of 66-90 µm and `IBN` multipliers 9-12
([record](../sim/reset-path/records/2026-12-30-step-c2-large.md), 361 of 361).

- Lowering `RF` at a `C2` side of 52-66 µm closes no window: every step meets
  3 µs at `RF` 450 µm, but the dip fails at 4 to 11 of 19 points.
- A larger `C2` raises the filter node's dip minimum at little cost in step
  delay. Several netlists with a side of 80-90 µm pass both at all 19.
- A smaller `CF` beside the large `C2` shortens the step further.

Four of them then ran at the points of all 99 `full` units, 495 of 495 decks
passed
([record](../sim/reset-path/records/2026-12-30-step-c2-large-all-points.md)).
Each has no dip failure, no 0.40 V step miss and no 3 µs fault that stayed
above 0.20 V.

| `RF`, `C2` side, `CF` side (µm) | Slowest 0.40 V step (µs) | Lowest filter-node voltage in the dip (V) | Highest pin from the deadline, 0.40 V (V) |
|---|---:|---:|---:|
| export (1044, 36, 45), 60 step misses | 36.519 | 0.319 | 0.4008 |
| 500, 90, 45 | 2.890 | 0.289 | 0.0017 |
| 550, 90, 38 | 2.592 | 0.267 | 0.0016 |
| 550, 90, 40 | 2.726 | 0.284 | 0.0016 |
| 550, 100, 38 | 2.711 | 0.299 | 0.0016 |

- The leading netlist is 550, 100, 38
  (`sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_100_cf38.spice`). Its
  slowest step has 0.289 µs of slack (`res_wcs`, 125 °C, 1.32 V). Its weakest
  dip is at `res_bcs`, −40 °C, 1.08 V.
- The filter-node column is the dip's analog margin. In the second sweep,
  550, 80, 38 failed the dip at minima of 0.233 and 0.265 V, so the dip
  flips near 0.27 V at those points. That level moves with corner and supply.
  The leading netlist's 0.299 V is about 0.03 V above it, and the export's
  0.319 V is higher still.
- Against the export it adds 8704 µm² of `C2` plate (1296 to 10,000 µm²),
  removes 581 µm² of `CF` plate and 494 µm² of `RF` body, and with the roughly
  170 µm² of added devices estimated above is about 7800 µm² larger. That is
  about a fifth of the proposed 0.04 mm² macro, on top of the current cut. A
  100 µm MIM plate has not been checked against the PDK's size limits.

**Not measured, so the export stays.** The probe times each candidate with the
export's falling trips, reads the step from the 3 µs deadline on, and does not
grade rows 2 and 3, either cold ramp, the trip − 50 mV fault, row 4d, supply
current or the `nocap` controls. Row 4d needs particular care: `C2` also
couples the recovering supply into the filter node. No mismatch or layout
parasitic is included.

**Next.** Make the leading netlist the export (schematic and SPICE), check the
MIM limits, and run the full campaign on it.

### The 125 °C regressions come from the gated `CSN` (#83, eleventh increment)

The export is unchanged (`975cc744…`). The split-C2 candidate's campaign
showed hysteresis under 50 mV and a chattering pin at `ff`/`fs`, 125 °C.
`sweep_probe.py` runs the campaign's `trips` bench alone, which reproduces
both (about ten seconds a deck). The chatter is marginal: it appeared with the
campaign's saved vectors and breakpoint clocks, and not in a deck without them.

- Returning `CSN` to the export's device (2 µm, gate `nb`) removes both
  ([sweep](../sim/reset-path/records/2026-12-30-sweep-csn-gate-removed-rescored.md)),
  but the 0.40 V step then misses at 6 of 19 points
  ([step](../sim/reset-path/records/2026-12-30-step-csn-gate-removed.md)). The
  `oa` gating is what makes the step.
- Keeping the gate on `oa` and narrowing the device to 0.7 or 0.5 µm removes
  both and keeps the step, dip and fault
  ([sweep](../sim/reset-path/records/2026-12-30-sweep-csn-resize-rescored.md),
  [step](../sim/reset-path/records/2026-12-30-step-csn-resize.md)). Lengthening
  `XRB2` instead widens the hysteresis but leaves the chatter. With the campaign's
  interval scoring, hysteresis at `fs`, 125 °C is inconclusive at three
  points of the `rb_hy4` variant and one of `rb_inv4`'s (its other three
  chatter), not outside the 50 mV limit.

At the points of all 99 `full` units, with the 0.5 µm device:

| Check | Export | Candidate |
|---|---|---|
| 0.40 V step misses | 60 | 0 (slowest 2.705 µs) |
| 1 µs dip / 3 µs fault misses | 0 / 0 | 0 / 0 |
| Not one release and one assertion | 0 | 0 |
| Paired hysteresis, midpoint (mV) | 62.25 to 88.87 | 57.40 to 92.77 |
| Largest released current (µA) | 13.20 | 22.14 |

([step](../sim/reset-path/records/2026-12-30-step-csn05-all-points.md),
[sweep](../sim/reset-path/records/2026-12-30-sweep-csn05-all-points-rescored.md).) The
candidate is `sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38_csn05`
(`_export.sch` and `_export.spice`, netlisted with `klt netlist`; the plain
`.spice` is the device-identical file the probes read). Pre-layout area is
about 7,800 µm² above the export's.

**Full campaign on the candidate**
([record](../sim/reset-path/records/2026-12-30-csn05-campaign.md), all 99
`full`, 33 `nocap` and 33 `nohys` units):

| Proposed target, within / outside / unscored of 99 | Export | Candidate |
|---|---|---|
| Rising trips (three), row 3, paired hysteresis, released high | 99 / 0 / 0 | 99 / 0 / 0 |
| 1 µs dip; both 3 µs faults; both cold ramps | 99 / 0 / 0 | 99 / 0 / 0 |
| 0.40 V step | 39 / 60 / 0 | 99 / 0 / 0 |
| 4d, 12 V/s recovery from 0.4 V | 87 / 0 / 12 | 99 / 0 / 0 |
| 4d, 12 V/s startup | 0 / 0 / 99 | 0 / 0 / 99 |
| 4d, each fast return (0.60 V, trip − 50 mV) | 0 / 99 / 0 | 0 / 99 / 0 |
| 4d, 100 µs paused startup | 0 / 1 / 98 | 0 / 61 / 38 |
| 4d, 10 µs paused startup | 0 / 99 / 0 | 0 / 99 / 0 |

All 33 `nocap` controls start released and falsely assert on the dip. The
candidate's falling decision spans 0.894 to 0.924 V (export 0.901 to 0.927 V)
and its paired hysteresis midpoints 57.40 to 92.77 mV (export 62.25 to 88.87 mV). Its
released current spans 4.84 to 22.14 µA (export 4.83 to 13.20 µA), above
10 µA at 18 units (export 6). The fast returns release early with either
netlist. The 100 µs paused startup is mostly unscored on the export: 60 of the
candidate's 61 misses were unscored there, so they are newly resolved units,
not shown to be a regression, and the other one already missed on the export.

**Next.** Adopt the candidate as `design/por_reset.sch` / `.spice`, update the
bench tests that pin the old devices (`CSN` on `nb`, the capacitor sizes), and
rerun the campaign on the adopted export. Show the comparator, filter and pin
waveforms through the step and dip.

**Cost and open points.** The released current rises by about 9 µA, mostly
the multiplied `IBN`/`IBP` pair (the `b_inv2` variant of the gate-removed sweep
reads 15 µA, and fails the dip at 2 points). The proposed 10 µA bound, which
the export also exceeds, gets further away. `CSN` no longer copies `NB`, so
the comparator's decision no longer rests on the mirror balance that issue #82
relied on; the trips over temperature must be read from the full campaign.


## Output at 0.4 V

`ON` is 100 µm / 0.15 µm (W / L = 667) so that it can hold `RST_N` low at
`VDD = 0.4 V`, where its gate is at most 0.4 V.

**Steady-state sink.** A DC operating point of `XON` alone at `mos_ss`,
−40 °C, `Vgs` = 0.4 V and `Vds` = 0.2 V gives 43.18 µA, against the 2 µA the
100 kΩ pull-up supplies at 0.4 V / 0.20 V. An earlier estimate here of about
10 nA at that point was wrong, and it does not support a low-threshold device
or a change to row 4c.

**Startup transient.** Sink capability once the gate has followed the rail is
not the whole of row 4c. With the DUT and specified load in isolated
cold-pause transients at `mos_ss` with `res_typ`/`cap_typ`, as in the `ss`
corner, −40 °C, both ramps were at about 3.3 mV by the end of the 0.4 V pause.
The 10 µs ramp was at 0.278 V on entering the pause, above the 0.20 V limit:
a transient miss. The fleet record agrees: `full_ss_m40_120` holds 3.3 mV on
the 100 µs ramp and 0.278 V on the 10 µs ramp (first fleet record, below).

Released, `OP` charges 10 pF in well under a microsecond and `RST_N` sits at
`VDD` with no pull-up; the benches report that level (`m_npu`) beside the
loaded one.

**The step from release (#83).** The step spends its time in the filter, not
the driver: at TT the first cut's node starts at 1.09 V, above the new rail,
and the loaded pin reaches 0.20 V only once it has fallen to 0.13 V, 4.3 µs
after the fall. In `ss` and `wcs` at −40 °C the second buffer inverter cannot
pull `cmp` low against `RF` at a 0.4 V rail and the node discharges through
`RPD` alone; the step takes 9.6 to 11.2 µs there. The comparator and the
loaded driver without any filter capacitor take 0.34 to 1.72 µs on the same
step (the `nocap` control), so no filter can meet the deadline at the cold
slow corners; the record below reports the lowest supply at which the revised
path does.

## Supply current

**The #83 circuit drew 4.84 to 22.14 µA released over its campaign,
above the proposed 10 µA at 18 of 99 units** (earlier export: 4.83 to
13.20 µA, 6 units). The breakdown below is the first cut's.

About 6.35 µA released at 1.2 V at `tt` 27 °C, measured in the first
record and unchanged by issue #82: divider 1.0 µA, tail 2.7 µA, bias branch
1.4 µA, the `CSN`/`CSP` stage 1.4 µA, `RPD` 0.33 µA. Asserted, the divider
takes 1.5 µA. `C2` and `PS` add no DC current: the switch carries charge only
while the output changes state. Against the proposed 10 µA combined, the #24 reference's 6.5 µA
leaves no room; the first saving is the divider (a 0.4 µA divider costs 2.5×
the resistor area).

## Area (not laid out)

**The adopted circuit is 20,584 µm²** on the basis of resistor bodies, MOS and
MIM plates without spacing (resistor bodies 8,868, MOS 272, MIM 11,444),
7,799 µm² above the earlier export. The estimate below is the first cut's.

Resistor bodies about 10,200 µm² (divider 4.5 mm of 1 µm `rppd`, `RPD` 6.4 mm
and `RBIAS` 1.3 mm of 0.5 µm), the MIM 2,952 µm², MOS about 1,500 µm²: near 15,000 µm² before
spacing, about 38 % of the proposed 0.04 mm² for the whole macro. The #83
revision compares the old and new filter on the same basis (resistor bodies
`l × w`, MIM plates `w × l`, no spacing, contacts or dummies) under *What the
split-capacitor record shows*.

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

## Corrected typical-point characterization

With the ideal 0.75 V reference at TT, 27 °C and 1.20 V, the rising
bracket was 0.97734–0.98008 V. Its midpoint and the 0.88012 V falling
decision give 98.59 mV hysteresis. Disabling the switched leg reduced
the paired difference to −0.28 mV, within the 5 mV measurement resolution.
The released circuit drew 6.35 µA.

The full circuit held high through the 1 µs dip and its recovery with a
minimum half-rail margin of +0.290 V. Removing CF produced a false assertion.
The 3 µs faults reached valid low 2.648 µs after entering overdrive for the
0.60 V bottom and 1.909 µs for the measured 0.83012 V bottom. Without the
pull-up, the 10 pF pin released to 1.19999 V, asserted below 1 µV on a
sustained dip to 0.60 V and recovered to 1.19999 V.

One proposed timing condition was missed at this point. Cold-start pins
stayed below 0.48 mV during both 0.4 V holds, but the step from release to
0.4 V took 4.312 µs from overdrive entry to valid low (3 µs allowed).
Release timing after the two 100 ns returns is unresolved: neither has a
rising-trip bracket at its own rate, and bounded by the recovery edge the
pin left valid low 0.931–1.076 µs and 0.889–1.034 µs after the crossing,
both straddling the 1 µs minimum. The sampled trace showed the pin high by
1 ms at or above 1.06 V. The other PVT points are in the fleet records below.
[Typical-point record and raw results](../sim/reset-path/records/2026-12-26-shared-crossing-tt.md).

The 12 V/s return from 0.4 V is resolved since issue #53
([record](../sim/reset-path/records/2026-12-26-fine-return-tt.md)). The dip
transient traces its whole window at the section 3 limit: the largest step
from the start of the return to 100 ns after it ends is 9.901 ns, at 6.76
million points per unit. The crossing has its own bracket, 0.978764 to
0.978775 V (10.7 µV, 0.89 µs at 12 V/s), found by replaying the dips through
the 0.4 V hold and then rising at 12 V/s to a search level through sixteen
halvings; the cold 12 V/s ramp and the paused 100 µs startup land on the same
levels, as does the search at a 10 µs or 40 µs time step. The pin left valid
low 1.850 to 2.760 µs after the crossing and reached half-rail 1.874 to
2.784 µs after it, at 0.9788 V: within both 4d limits. A unit now runs for
about 43 minutes on a loaded dispatch worker, so the deck timeout is 3300 s.
The other PVT points remain open under issue #25.

Replay all three variants at this point with a fresh output directory:

```sh
python3 sim/reset-path/run.py local OUT '^(full|nocap|nohys)_tt_27_120$'
```

## Comparator decision level over temperature (issue #82)

At 125 °C in `ff`, `fs` and `bcs` the first cut released below row 2's floor
and lost its hysteresis. The cause is in the stage after the OTA, not in the
pair. `sim/reset-path/comparator_probe.py` drives `vsense` from a source in
place of the divider and sweeps it across the reference at one corner,
temperature and supply; it keeps every committed device and adds 0 V sense
sources in the pair's branches.

| Point at VDD 0.9 V, first cut | Decision level `vsense` (mV) | Pair balance, `i(NL) = i(NR)` (mV) | `NR` `Vds` / `Vdss` at the decision (V) | `oa` at the decision, the inverter threshold (V) | `na` (V) | Tail current (µA) |
|---|---:|---:|---|---:|---:|---:|
| `ss`, −40 °C | 748.7 | 750.0 | 0.098 / 0.109 | 0.435 | 0.455 | 2.16 |
| `tt`, 27 °C | 728.8 | 750.0 | 0.059 / 0.145 | 0.443 | 0.534 | 2.37 |
| `tt`, 125 °C | 700.2 | 750.0 | 0.059 / 0.199 | 0.464 | 0.606 | 2.48 |
| `wcs`, 125 °C | 717.8 | 750.0 | 0.070 / 0.187 | 0.458 | 0.566 | 2.17 |
| `sf`, 125 °C | 723.2 | 750.0 | 0.083 / 0.187 | 0.491 | 0.632 | 2.43 |
| `bcs`, 125 °C | 683.1 | 750.0 | 0.053 / 0.211 | 0.473 | 0.648 | 2.85 |
| `ff`, 125 °C | 680.4 | 750.0 | 0.050 / 0.209 | 0.473 | 0.653 | 2.62 |
| `fs`, 125 °C | 669.4 | 750.0 | 0.044 / 0.215 | 0.438 | 0.581 | 2.53 |

Measured on the first-cut netlist at `a72ccdf`. The pair balances at the
reference in every corner. The OTA output takes `na = VDD − |Vgs|` of `P1`
(0.45 to 0.65 V) when its two currents are equal, and the inverter switched at
0.44 to 0.49 V, so the decision was made with `NR` in triode: at 50 mV of
`Vds` against a 0.21 V `Vdss` in `ff` it needed about 70 mV more gate drive at
`vref` than `NL` had at `vsense`. Hot and fast corners have the lowest `Vth`,
so the tail node sits highest (0.42 V at the decision against 0.34 V in `ss`
at −40 °C) and the output has the least room; at VDD 1.2 V the same probes
decide at 736.6 to 741.9 mV (−8 to −13 mV). Around the threshold the output
moved 1.4 V per volt of input, and the whole transition spanned about 90 mV
at `vsense`, more than the 67 mV the switch adds, so the loop had no bistable
region: a DC sweep of the first cut rises and falls at the same voltage in
`ff` (0.894 V), `fs` (0.842 V) and `bcs` (0.904 V) at 125 °C, and on the 12 V/s
ramp the comparator re-crossed while the switch node settled, which is the
recorded chatter. The #82 probe is `python3
sim/reset-path/comparator_probe.py CORNER TEMP 0.9`. To reproduce the
comparator-only circuit, use revision `6d3e6c1`; the first-cut netlist is at
`a72ccdf`.

**The change.** The first inverter `IANA`/`IAPA` became the second stage
`CSN`/`CSP`. `CSP` (10 µm / 1 µm) copies `P1`, so it sources exactly the
pair's current when `oa` is at `na`; `CSN` (2 µm / 2 µm) copies `NB` on the
`nb` gate, so it sinks the current each side of the pair carries at balance.
The stage therefore switches at `oa = na` across PVT, where `NL` and `NR` are
at the edge of saturation, and its own gain (about 150) makes the decision
sharp. No other device changed. The stage costs its standing current (`CSN`,
0.8 to 1.5 µA over PVT) and removes the inverter's crowbar current.

With the new netlist the same probe decides at 750.1 to 751.6 mV at VDD 0.9 V
in fifteen corner and temperature points (`ff` 125 °C: 750.6 mV, `oa` 0.658 V
against `na` 0.651 V, `NR` `Vds` 0.177 V against `Vdss` 0.179 V). A DC sweep
of the whole circuit rises at 990.0 to 990.1 mV in every corner probed and
falls at 900.8 mV (`tt`, 27 °C) to 927.4 mV (`ff`, 125 °C). The 12 V/s
transient at 1.20 V on a 10 µs trace: `tt` 27 °C rises at 0.9902 V and falls at
0.9022 V, `ff` 125 °C at 0.9904 V and 0.9274 V, with two comparator and two pin
transitions each. A 3 µs fault from 1.20 V reaches 0.20 V 2.56 µs after
overdrive entry at the 0.60 V bottom and 1.97 µs at trip − 50 mV at `tt` 27 °C.

**The fleet record** ([record](../sim/reset-path/records/2026-12-28-comparator-second-stage.md),
decks with the #82 comparator and first-cut filter). All 33 `full` points at 1.20 V are within row 2 and
row 3 with one release and one assertion each: the rising bracket is 0.98828
to 0.99102 V at every corner and temperature (row 2: 0.92 to 1.06 V), the
paired hysteresis 62.3 to 88.8 mV (row 3: 50 to 150 mV), and `m_cmp_edges` and
`m_pin_edges` are both 2 everywhere. No point misses and none is unmeasured.
The `nohys` control releases at the same 0.98828 to 0.99102 V at all 33 points
with paired differences of −0.59 to −0.86 mV, within the 5 mV resolution, so
it shows less hysteresis than the circuit at every point. The released
current is unchanged from the first cut's latest records (5.61 to 11.95 µA;
the largest values are still the 125 °C points in `bcs` and `ff`), so the
second stage's standing current replaced the first inverter's, and the
current above 10 µA at 125 °C in the fast corners is not the buffer's.


| Corner | T (°C) | Rising bracket (V) | Falling decision (V) | Paired hysteresis (mV) | Comparator / pin transitions | Released current (µA) |
|---|---:|---|---:|---:|---|---:|
| `tt` | -40 | 0.98828 to 0.99102 | 0.9009 | 88.7 | 2 / 2 | 6.323 |
| `tt` | 27 | 0.98828 to 0.99102 | 0.9022 | 87.5 | 2 / 2 | 6.353 |
| `tt` | 125 | 0.98828 to 0.99102 | 0.9131 | 76.5 | 2 / 2 | 7.720 |
| `ss` | -40 | 0.98828 to 0.99102 | 0.9008 | 88.8 | 2 / 2 | 6.100 |
| `ss` | 27 | 0.98828 to 0.99102 | 0.9016 | 88.0 | 2 / 2 | 6.102 |
| `ss` | 125 | 0.98828 to 0.99102 | 0.9067 | 83.0 | 2 / 2 | 6.394 |
| `ff` | -40 | 0.98828 to 0.99102 | 0.9011 | 88.5 | 2 / 2 | 6.533 |
| `ff` | 27 | 0.98828 to 0.99102 | 0.9035 | 86.2 | 2 / 2 | 6.687 |
| `ff` | 125 | 0.98828 to 0.99102 | 0.9274 | 62.3 | 2 / 2 | 11.316 |
| `sf` | -40 | 0.98828 to 0.99102 | 0.9009 | 88.8 | 2 / 2 | 6.215 |
| `sf` | 27 | 0.98828 to 0.99102 | 0.9015 | 88.2 | 2 / 2 | 6.225 |
| `sf` | 125 | 0.98828 to 0.99102 | 0.9081 | 81.6 | 2 / 2 | 6.871 |
| `fs` | -40 | 0.98828 to 0.99102 | 0.9022 | 87.5 | 2 / 2 | 6.423 |
| `fs` | 27 | 0.98828 to 0.99102 | 0.9053 | 84.3 | 2 / 2 | 6.491 |
| `fs` | 125 | 0.98828 to 0.99102 | 0.9214 | 68.2 | 2 / 2 | 8.988 |
| `res_bcs` | -40 | 0.98828 to 0.99102 | 0.9009 | 88.7 | 2 / 2 | 6.942 |
| `res_bcs` | 27 | 0.98828 to 0.99102 | 0.9022 | 87.4 | 2 / 2 | 6.967 |
| `res_bcs` | 125 | 0.98828 to 0.99102 | 0.9126 | 77.1 | 2 / 2 | 8.329 |
| `res_wcs` | -40 | 0.98828 to 0.99102 | 0.9009 | 88.7 | 2 / 2 | 5.811 |
| `res_wcs` | 27 | 0.98828 to 0.99102 | 0.9022 | 87.5 | 2 / 2 | 5.844 |
| `res_wcs` | 125 | 0.98828 to 0.99102 | 0.9135 | 76.2 | 2 / 2 | 7.214 |
| `hbt_bcs` | -40 | 0.98828 to 0.99102 | 0.9009 | 88.7 | 2 / 2 | 6.323 |
| `hbt_bcs` | 27 | 0.98828 to 0.99102 | 0.9022 | 87.5 | 2 / 2 | 6.353 |
| `hbt_bcs` | 125 | 0.98828 to 0.99102 | 0.9131 | 76.5 | 2 / 2 | 7.720 |
| `hbt_wcs` | -40 | 0.98828 to 0.99102 | 0.9009 | 88.7 | 2 / 2 | 6.323 |
| `hbt_wcs` | 27 | 0.98828 to 0.99102 | 0.9022 | 87.5 | 2 / 2 | 6.353 |
| `hbt_wcs` | 125 | 0.98828 to 0.99102 | 0.9131 | 76.5 | 2 / 2 | 7.720 |
| `bcs` | -40 | 0.98828 to 0.99102 | 0.9011 | 88.6 | 2 / 2 | 7.174 |
| `bcs` | 27 | 0.98828 to 0.99102 | 0.9035 | 86.2 | 2 / 2 | 7.323 |
| `bcs` | 125 | 0.98828 to 0.99102 | 0.9258 | 63.8 | 2 / 2 | 11.947 |
| `wcs` | -40 | 0.98828 to 0.99102 | 0.9008 | 88.8 | 2 / 2 | 5.607 |
| `wcs` | 27 | 0.98828 to 0.99102 | 0.9016 | 88.0 | 2 / 2 | 5.612 |
| `wcs` | 125 | 0.98828 to 0.99102 | 0.9066 | 83.0 | 2 / 2 | 5.907 |

The five points with the smallest margin to either row, misses first and the
`hbt_*` copies of `tt` counted once, are `ff`, `bcs`, `fs`, `res_wcs` and
`tt` at 125 °C (62.3, 63.8, 68.2, 76.2 and 76.5 mV; every row 2 margin is at
least 68 mV). At 1.08 and 1.32 V two of the ten ran, `bcs` from the one slice
the fleet admitted: the same 0.98828 to 0.99102 V bracket, a 0.9258 V falling decision,
63.8 mV and two transitions each. The other eight are listed as unmeasured:
six slices carrying them were refused `batch_no_capacity`
through 600 s capacity waits each (five to six launch attempts; diagnostics
in the record), and this host does not run grids locally.

| Corner | T (°C) | VDD (V) | Rising bracket (V) | Falling decision (V) | Paired hysteresis (mV) | Comparator / pin transitions | Released current (µA) |
|---|---:|---:|---|---:|---:|---|---:|
| `ff` | 125 | 1.08 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `ff` | 125 | 1.32 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `bcs` | 125 | 1.08 | 0.98828 to 0.99102 | 0.9258 | 63.8 | 2 / 2 | 10.837 |
| `bcs` | 125 | 1.32 | 0.98828 to 0.99102 | 0.9258 | 63.8 | 2 / 2 | 13.072 |
| `fs` | 125 | 1.08 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `fs` | 125 | 1.32 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `res_wcs` | 125 | 1.08 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `res_wcs` | 125 | 1.32 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `tt` | 125 | 1.08 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| `tt` | 125 | 1.32 | unmeasured (fleet refusal) | unmeasured | unmeasured | unmeasured | unmeasured |
| — | — | — | *also run, from the same admitted slice* | | | | |
| `bcs` | 27 | 1.08 | 0.98828 to 0.99102 | 0.9035 | 86.2 | 2 / 2 | 6.425 |
| `bcs` | 27 | 1.32 | 0.98828 to 0.99102 | 0.9035 | 86.1 | 2 / 2 | 8.239 |
| `res_bcs` | 125 | 1.32 | 0.98828 to 0.99102 | 0.9126 | 77.1 | 2 / 2 | 9.249 |
| `wcs` | 125 | 1.08 | 0.98828 to 0.99102 | 0.9068 | 82.9 | 2 / 2 | 5.206 |
| `wcs` | 125 | 1.32 | 0.98828 to 0.99102 | 0.9068 | 82.9 | 2 / 2 | 6.624 |

**What else moved, at the same 33 points against the first cut's latest
records.** Rows 2 and 3 go from 30 and 30 units within to 33 and 33, the
paused startups from 30 to 33, and the 12 V/s recovery from 0.4 V (row 4d)
from 18 within to 32 (`wcs` at −40 °C is unscored: its bracket search lost a
trial): `ff`, `fs` and `bcs` at 125 °C no longer release below 0.92 V on the
return. The 3 µs faults keep their delays (at 0.60 V 2.09 to
3.02 µs from overdrive entry, at trip − 50 mV 1.47 to 2.23 µs): 25 within at
0.60 V against 24, and 32 at trip − 50 mV against 28, the rest unscored. The
1 µs dip moves the other way: row 4a goes from 19 within to 9, and the ten
units that newly assert are `ff` and the two HBT corners at every
temperature except −40 °C, `tt` at 27 and 125 °C and `ss` at 125 °C. The
sharper comparator hands the filter a wider raw pulse, so the rejection that
row 4a leaves to the filter alone is lost in every short-filter corner except
`fs`, `wcs` and `res_wcs`. That is the deglitch filter's problem (#83), which
now starts from this comparator. The step to 0.4 V is within 4c in one unit
(`bcs`, 125 °C) against none, and the cold ramps and the no-pull-up bench are
unchanged.

## What the fleet records show (2026-12-26)

`sim/reset-path/records/2026-12-26-first-fleet-slices.md`: the `ss`, `sf`
and `res_bcs` corners (25 completed units) and the `nocap` control at every
corner, with the decks before the retry ladder.

- **Trips follow temperature more than corner.** Rising midpoints 0.950 to
  0.987 V and falling decisions 0.881 to 0.899 V, all inside rows 2 and 3.
  At 125 °C the rising trip falls to 0.9705 V (`ss`, `sf`) and 0.9514 V
  (`res_bcs`), and the paired hysteresis narrows to 74 mV (`sf`) and 60 mV
  (`res_bcs`) against 87 to 97 mV at −40 °C and 27 °C. The supply, 1.08 to
  1.32 V, moves neither trip by more than 0.1 mV.
- **The 1 µs dip is not rejected in the slow corners**: 21 of 25 units are
  outside 4a. The comparator output falls to a few millivolts in every unit
  during the dip (0.60 V × 0.833 = 0.50 V is below the 0.75 V reference), so
  the rejection rests on the deglitch filter alone, and the pin asserted in
  `sf` at every temperature and supply, in `ss` at 1.08 V and in `res_bcs`.
  Only `ss` at 1.32 V and at 125 °C held, with +0.07 to +0.29 V of margin.
  This is the narrow window the hand estimate predicted, now measured: the
  raw pulse plus the slow comparator at a 0.60 V rail outruns the filter.
- **3 µs faults**: at trip − 50 mV, 24 of 25 units are within 4b (1.37 to
  2.27 µs after overdrive entry); at 0.60 V, 21 are within (2.01 to
  3.01 µs), three are late and one never asserted inside the window.
- **The step from released to 0.4 V is late everywhere**: 2.87 to 9.94 µs
  from overdrive entry to valid low against the proposed 3 µs, 24 of 25
  outside; at the deadline the pin still sits at the 0.4 V rail.
- **Cold start**: the 100 µs ramp holds in all 25 (at most 3.3 mV); the
  10 µs ramp reaches 0.278 V at −40 °C in `ss` (three outside) and under
  2 mV everywhere else.
- **Without the pull-up** the pin released to `VDD` and asserted below 1 µV
  in all 25 units (within).
- **Release timing**: the 10 µs paused startup is within 4d in all 25
  (1.10 to 1.67 µs). The 12 V/s startup and recovery and the 100 µs paused
  startup stay inconclusive: the trip bracket is worth ±225 µs at 12 V/s
  and the recoveries have no bracket of their own (#53).
- **`nocap`** gives a false assertion in 33 of 33 corners (margin −0.60 V),
  so the control discriminates at every corner.
- **Solver.** At −40 °C ngspice now and then stops with "Timestep too
  small" at `xdut.vsense` on a crossing of the comparator; it cost two units
  their deck and three their bisected rising trip. The decks now retry an
  aborted analysis on a tolerance ladder (`run.RECOVERY`).

The [retry-ladder record](../sim/reset-path/records/2026-12-26-retry-ladder-rerun-and-res-wcs.md)
covers the five re-runs and nine units at the `res_wcs` corner (14 units
in total).

- **The ladder recovers the crossings.** `full_ss_m40_108` aborted five
  analyses and recovered all five at `reltol=1.2e-3`; both `sf` units
  aborted one and recovered it; `full_res_bcs_m40_120` aborted six that
  only `method=gear` completed. All four now carry a bisected rising trip,
  0.98281 to 0.98828 V, and their other measurements match the first fleet
  record where it had them. In `full_ss_m40_132` no rung completed the
  1.30 V endpoint: that record leaves its rising trip unmeasured; the
  [return record](../sim/reset-path/records/2026-12-27-return-ss-res-wcs-bcs-wcs.md)
  below measures it at 0.98555 to 0.98828 V.
- **Resistor and capacitor skew swings the filter the other way.** In
  `res_wcs` (τ +21 %) the 1 µs dip is held in all nine units (margin
  +0.29 V) where `res_bcs` (τ −17 %) asserted in all nine. On the step to
  0.4 V, all nine `res_wcs` units assert late, in 4.1 to 6.7 µs. The
  paired hysteresis narrows to 54 mV at 125 °C, still inside 50 to
  150 mV, with the rising trip at 0.9459 V.

| 3 µs fault at `res_wcs` | Within proposed 4b | Outside | Unscored | Assertion delay from overdrive entry (µs) |
|---|---:|---:|---:|---:|
| 0.60 V | 2 | 7 | 0 | 2.900 to 2.947 |
| trip − 50 mV | 6 | 0 | 3 | 1.980 to 2.539 |

At 0.60 V the pin stayed above 0.20 V throughout the fault in every unit
outside 4b. For the trip-relative fault, the unscored units reached valid
low, but their measured supply minima were just above the overdrive
threshold. Only the six units with a verified entry contribute to that
delay range.

## What the remaining corners show (2026-12-26)

[`sim/reset-path/records/2026-12-26-remaining-corners-and-nohys.md`](../sim/reset-path/records/2026-12-26-remaining-corners-and-nohys.md)
holds the 63 `full` units at `tt`, `ff`, `fs`, `hbt_bcs`, `hbt_wcs`, `bcs`
and `wcs` and all 33 `nohys` controls, which completes the 165-unit grid:
every unit now has a verified result in a committed record. Every number
below is from that record. Its decks predate issue #53's change: the 12 V/s
return from 0.4 V is traced at 198 ns and counts no 4d pass, so that
coverage stays open at every point but TT, 27 °C and 1.20 V and the 14
units at the end of this section.

- **The HBT corners are the TT corner.** `hbt_bcs` and `hbt_wcs` reproduce
  every TT measurement to the printed digit. The netlist has no bipolar
  device, so those 18 units carry no independent information about this
  block.
- **The fast MOS corners lose the hysteresis at 125 °C, and the rising trip
  leaves row 2.** The rising midpoint falls below the 0.92 V floor in `ff`,
  `fs` and `bcs`, while the falling decision stays within 2 to 8 mV of it
  in `fs` and `bcs`. In `ff` the comparator crossed half-rail 6 to 10 times
  on the 12 V/s sweep, so no falling decision qualifies; `bcs` at 1.20 V did
  the same with 4 crossings. At `tt` and `wcs` the 125 °C units stay inside
  both rows. The `nohys` control releases at the same voltage as the full
  circuit in every corner (`0.91035 V` in `ff` at 125 °C too), so the low
  rising trip is the comparator's decision level, not the switch's. Through
  the 0.758 asserted ratio that level is 0.742 V at TT and 27 °C, 0.719 V
  at TT and 125 °C and 0.663 V in `fs` at 125 °C, against the 0.75 V
  reference. The offset is systematic (no mismatch is sampled); whether it
  comes from the pair's common mode or from the buffer is not established
  here.

| 125 °C, 1.20 V | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | Within row 2 | Within 50 to 150 mV |
|---|---:|---:|---:|---|---|
| `tt` | 0.94863 | 0.89173 | 56.90 | yes | yes |
| `ff` | 0.91035 | n/a | n/a | no | n/a |
| `fs` | 0.87480 | 0.86695 | 7.86 | no | no |
| `bcs` | 0.91855 | n/a | n/a | no | n/a |
| `wcs` | 0.96777 | 0.87964 | 88.13 | yes | yes |

The `bcs` row above, and the 4 crossings reported for `bcs` at 1.20 V, are
superseded by the later
[10 ns return record](../sim/reset-path/records/2026-12-26-fine-return-bcs-wcs.md):
on its changed deck the comparator crosses twice, the falling decision is
0.91663 V and the paired difference 1.92 mV (outside 50 to 150 mV). That unit
therefore also loses the hysteresis; see the end of this section.

- **The 1 µs dip asserts in every `bcs` unit** (nine of nine outside 4a,
  margins −0.54 to −0.66 V). `tt` and both HBT corners assert at −40 °C at
  1.08 and 1.20 V and at 27 °C and 1.08 V (six of nine within), `ff` at −40 °C
  and at 125 °C, both at 1.08 V (seven of nine; the 125 °C miss is 3 mV).
  `fs` and `wcs` hold in all nine. With `res_bcs` (nine of nine asserted)
  every short-filter corner is now outside 4a.
- **3 µs faults.** At trip − 50 mV, 59 of 63 are within 4b (1.384 to
  2.528 µs after overdrive entry); the four without a falling decision are
  unscored. At 0.60 V the pin never reaches 0.20 V inside the window in
  eight `wcs` units (every temperature) and in `fs` at −40 °C and 1.32 V:
  minima 0.542 to 0.600 V.
- **The step to 0.4 V is within 4c only in `bcs`**, at 27 °C and 1.08 V and
  at 125 °C and 1.08 V and 1.32 V (2.725 to 2.983 µs from overdrive entry).
  The other 56 take 3.110 to 11.231 µs, longest in `wcs` at −40 °C (10.4 to
  11.2 µs), with the pin at the 0.4 V rail at the deadline.
- **Cold start**: the 100 µs ramp holds in all 63 (at most 3.3 mV); the
  10 µs ramp reaches 0.2776 V at −40 °C in `wcs`, as it does in `ss`.
- **Release timing**: the 10 µs paused startup is within 4d in all 63 (the
  pin leaves valid low 1.014 to 1.879 µs after the crossing). After the
  return from trip − 50 mV the pin leaves valid low 0.762 to 0.994 µs after
  the edge starts in every `fs` unit, eight `bcs` and two `ff`, below the
  1 µs minimum, so those 19 are outside; it is within in three `wcs` units
  at 1.08 V. The 100 µs paused startup is within in the six `wcs` units at
  27 and 125 °C.
- **Without the pull-up** all 63 release and recover (within).
- **`nohys`** gives a paired difference within 5 mV in 33 of 33 (−1.25 to
  +1.12 mV), so the control discriminates at every corner.
- **Current**: 4.82 to 9.90 µA released, except at 125 °C in `ff` and
  `bcs`, where the circuit draws 10.28 to 13.08 µA against the proposed
  10 µA for the whole macro.
- **Solver**: at −40 °C in `wcs`, "Timestep too small" at `xdut.vsense`
  stopped 5 and 6 analyses; every one completed at `reltol=1.2e-3`, as did
  the one in `wcs` at 27 °C and 1.08 V.

**The 12 V/s return at 10 ns in `bcs` and `wcs` at 1.20 V**
([record](../sim/reset-path/records/2026-12-26-fine-return-bcs-wcs.md)).
Six units on the decks of issue #53, about 30 minutes each on the fleet: the
largest step over the return window is 9.901 ns and each crossing has its own
10.7 µV bracket. The pin leaves valid low 1.46 to 2.38 µs after the crossing
in `bcs` at −40 °C, 1.87 to 2.78 µs at 27 °C, and 3.00 to 4.24 µs in `wcs` at
every temperature: within both 4d limits. In `bcs` at 125 °C it leaves at
1.31 to 2.22 µs and is still released 2 ms after the return (0.598 V above
half-rail), but it reaches half-rail with VDD at 0.917 V, below the 0.92 V
floor, so it is outside: the same low trip that puts the unit outside row 2.
Measurements before the return differ from the earlier record. In `bcs` at
125 °C the comparator now yields a falling decision, which also scores its
0.60 V fault (within 4b) and runs the trip − 50 mV fault (unscored), the step
(within 4c, 2.859 µs) and that fault's return (leaves at 0.820 to 0.965 µs,
outside 4d). The other five units move slightly and keep every verdict; the
record lists the differences.

**The same return in `ff`, `fs` and `tt` at 1.20 V**
([record](../sim/reset-path/records/2026-12-26-fine-return-ff-fs-tt.md)).
Eight more units on the same decks, 1876 s for the job: largest step 9.901 ns,
brackets of about 10.7 µV. The pin leaves valid low 1.37 to 2.28 µs after the
crossing in `ff` at −40 °C, 2.00 to 2.91 µs at 27 °C, 1.66 to 2.57 µs in `fs`
at −40 °C, 2.29 to 3.20 µs at 27 °C, 2.94 to 3.85 µs in `tt` at −40 °C and
2.14 to 3.05 µs at 125 °C: within both 4d limits. In `ff` and `fs` at 125 °C
it leaves on time and stays released, but reaches half-rail with VDD at
0.910 V and 0.874 V, below the 0.92 V floor: outside, as in `bcs`, the same
low trip that puts these units outside row 2. With that record the
10 ns return is measured at 15 of the 99 `full` units. Measurements before
the return again differ slightly: `full_tt_125_120` loses its verdict on the
3 µs fault at trip − 50 mV (the falling decision moved 52 µV and the fault
bottom now sits 22 nV above the recomputed overdrive threshold), and the
other seven keep every verdict.

**The same return in the HBT corners**
([record](../sim/reset-path/records/2026-12-26-return-hbt-bcs-wcs.md)). Eight
of the 18 HBT units, `hbt_bcs` at 27 and 125 °C at every supply and at −40 °C
and 1.32 V and `hbt_wcs` at −40 °C and 1.08 V, in a 1644 s job on a
`c7i.4xlarge`: largest step 9.901 ns, brackets of about 10.7 µV, and the
return within both 4d limits in all eight (the pin leaves valid low 1.85 to
3.85 µs after the crossing, the span of the per-unit brackets). As a netlist without a bipolar device predicts,
each return at 1.20 V equals the TT return at the same temperature, and
`full_hbt_bcs_125_120` loses the same 4b verdict as `full_tt_125_120`; the
other seven keep every verdict. That job is the only one of eleven slices the
fleet admitted; the other 76 `full` units were refused `batch_no_capacity`,
stay unmeasured on these decks and are listed in the record with their
diagnostics. With that record the 10 ns return is measured at 23 of the 99
`full` units.

**The same return in `sf`, `res_bcs` and `wcs` at the other supplies**
([record](../sim/reset-path/records/2026-12-27-return-sf-res-bcs-wcs.md)).
Twenty-two more units in three jobs of about 1650 s each on `c7i.4xlarge`:
`sf` at −40 °C and 1.20 and 1.32 V and at 27 and 125 °C at every supply,
`res_bcs` at 27 and 125 °C at every supply and at −40 °C and 1.32 V, `wcs`
at 27 and 125 °C at 1.08 and 1.32 V and at −40 °C and 1.32 V, and `hbt_bcs`
at −40 °C and 1.08 and 1.20 V. Largest step 9.901 ns, brackets of about
10.7 µV, and the return within both 4d limits in all 22: the per-unit
brackets for leaving valid low span 1.62 to 4.24 µs after the crossing.
`full_wcs_27_132` loses its 4b verdict at trip − 50 mV the way `full_tt_125_120` did (the falling
decision moved 110 µV and the fault bottom sits 0.4 nV above the recomputed
overdrive threshold); the other 21 keep every verdict.

**The same return in `tt`, `ss`, `ff` and `sf` at 1.08 and 1.32 V**
([record](../sim/reset-path/records/2026-12-27-return-tt-ss-ff.md)).
Fourteen more units in two jobs: `tt` at every temperature at 1.08 and
1.32 V, `ff` at every temperature at 1.08 and 1.32 V, `ss` at −40 °C and
1.08 V and `sf` at −40 °C and 1.08 V. Largest step 9.901 ns, brackets of
about 10.7 µV, and the return within both 4d limits in 12; the per-unit
brackets for leaving valid low span 1.27 to 3.85 µs after the crossing. In
`ff` at 125 °C, at 1.08 V as at 1.32 V, the return is outside as at 1.20 V:
half-rail is reached with VDD at 0.910 V, below the 0.92 V floor. The 12
`tt` and `ff` returns and the −40 °C `sf` return match their 1.20 V
counterparts to 1 µV in the crossing bracket and 1 ns in leaving-low time.
The −40 °C `ss` point at 1.20 V still needs a 10 ns run.
All 14 units keep every verdict before the return.

**The same return in the other `hbt_wcs` units**
([record](../sim/reset-path/records/2026-12-27-return-hbt-wcs.md)). The last
eight HBT units, `hbt_wcs` at −40 °C and 1.20 and 1.32 V and at 27 and 125 °C
at every supply, in a 2122 s job on an `m6i.4xlarge`: largest step 9.901 ns,
brackets of about 10.7 µV, and the return within both 4d limits in all eight,
each equal to the `tt` return at the same temperature and supply.
`full_hbt_wcs_125_120` loses the same 4b verdict as `full_tt_125_120`; the
other seven keep every verdict. All 18 HBT units now carry the 10 ns return.

**The same return in `fs` and `res_bcs` at the other supplies**
([record](../sim/reset-path/records/2026-12-27-return-fs-res-bcs.md)). The
last eight units the fleet admitted, `fs` at every temperature at 1.08 and
1.32 V and `res_bcs` at −40 °C and 1.08 and 1.20 V, in a 2105 s job on an
`m6i.4xlarge`: largest step 9.901 ns, brackets of about 10.7 µV, and the
return within both 4d limits in six; in `fs` at 125 °C it is outside as at
1.20 V, reaching half-rail at 0.874 V. Each `fs` return equals the same
temperature's return at 1.20 V. `full_res_bcs_m40_120` gains a 4b verdict
(the fault at trip − 50 mV goes from unscored to within: the falling
decision moved 18 µV and the fault bottom now sits 1 µV below the recomputed
overdrive threshold); the other seven keep every verdict. With that record
the 10 ns return is measured at 75 of the 99 `full` units; the other 24, at
`ss`, `res_wcs`, `bcs` and `wcs`, were refused `batch_no_capacity` through
ten waves of capacity waits and are listed with their diagnostics in the
records.

**The same return in `ss`, `res_wcs`, `bcs` and `wcs`: the grid is complete**
([record](../sim/reset-path/records/2026-12-27-return-ss-res-wcs-bcs-wcs.md)).
The last 24 units in three jobs of 2111 to 2133 s on `m6i.4xlarge`: `ss` at
27 and 125 °C at every supply and at −40 °C and 1.20 and 1.32 V, `res_wcs`
at every temperature and supply, `bcs` at −40, 27 and 125 °C at 1.08 and
1.32 V, and `wcs` at −40 °C and 1.08 V. The fleet admitted one slice on the
first launch wave and the other two on the next. Largest step 9.901 ns,
brackets of about 10.7 µV, and the return within both 4d limits in 22; the
per-unit brackets for leaving valid low span 1.31 to 4.39 µs after the
crossing. In `bcs` at 125 °C, at 1.08 V as at 1.32 V, the return is outside
as the 198 ns record scored it: the pin leaves valid low on time and stays
released, but reaches half-rail at 0.917 V, below the 0.92 V floor. At −40 °C
the two `ss` returns differ by one bracket width (3.48 to 4.39 µs after the
crossing at 1.20 V, 2.59 to 3.50 µs at 1.32 V); every other corner's returns
match across supplies to 1 µV. Four units took the retry ladder at
`xdut.vsense`, two of them six rungs on `reltol=1.2e-3`. Two verdicts before
the return change: `full_ss_m40_132` gains a bisected rising trip and its
paired hysteresis (86.1 to 89.1 mV), and `full_res_wcs_125_108` gains its
verdict on the fault at trip − 50 mV (unscored to within); the other 22 keep
every verdict. **The 10 ns return is measured at 99 of the 99 `full` units.**
Misses before the return are reported as misses in the record's counts: the
step to 0.4 V is within 4c in 3 of the 24, the 1 µs dip asserts in `bcs` and
in `ss` at 27 °C and at −40 °C and 1.20 V, and the late 3 µs faults and the
125 °C trips stay as the earlier records show them.

**The same return in the `nocap` control**
([record](../sim/reset-path/records/2026-12-27-return-nocap.md)). The 12 V/s
return of the `nocap` deck, which removes the deglitch capacitor and runs the
dip bench alone, is traced at 10 ns in all 33 units, the other 32 here in four
jobs of about 1780 s on `m6i.4xlarge` beside `nocap_tt_27_120` in the TT
record: largest step 9.901 ns and a 10.7 µV bracket in each. Every crossing
bracket equals the `full` bracket at the same corner and supply to below
1 µV: the rising crossing is the comparator's, and the capacitor delays the
release without moving the trip. Without the capacitor the pin follows the
comparator: the per-unit brackets for leaving valid low span −0.90 to 3.26 µs
after the crossing, so the return is outside row 4d in 13 units (it leaves
valid low less than 1 µs after the crossing), within in 11 and unscored in 8
where the bracket straddles the 1 µs floor. The 1 µs dip asserts in every
unit from the released state (4a margin −599.94 to −599.91 mV). `nohys` runs
no dip bench and measures no return. With these two records every unit of
the 165-unit grid carries its result, and nothing on the grid is left
unmeasured on the #53 decks.

## What the first record shows (2026-12-26)

`sim/reset-path/records/2026-12-26-partial-nocap-on-fleet.md`: the batch fleet
admitted one of the three jobs. The 33 `nocap` units (every corner, 1.20 V)
ran; `full` and `nohys` were refused (`batch_no_capacity`, 8 launch attempts
each) and were not run locally.

**The comparator did not assert.** In all 33 units `cmp` stayed within 15 mV
of `VDD` through the 1 µs dip to 0.60 V, the 3 µs faults and the 0.4 V step,
so `RST_N` followed `VDD` up and down. The deglitch capacitor's absence
changed nothing because nothing asked for an assertion. The trips were not
measured (the bisection sits in the refused `full` group). That run predates the
inverter pin and switched-divider corrections. Its measurements apply only to
the netlist hash in the dated record.

## What the split-capacitor record shows (2026-12-28)

[`sim/reset-path/records/2026-12-28-split-capacitor-filter.md`](../sim/reset-path/records/2026-12-28-split-capacitor-filter.md)
is a **partial record** of the revised filter with the first-cut comparator:
one fleet slice with `full_bcs_125_132`, the six `res_wcs` units at −40 and
27 °C, and `full_res_wcs_125_108`, plus
eight `nocap` controls (`wcs`, `ss` and `res_bcs` at every temperature,
`wcs_125`, `tt_m40`), on the full decks. The fleet refused the other slices
(`batch_no_capacity`, `batch_concurrency_cap`) for the whole session; the
record lists the units still unmeasured on that circuit.

| Proposed target (8 units) | Within | Outside | Unscored |
|---|---:|---:|---:|
| 4a, high through the 1 µs dip and 10 µs recovery | 8 | 0 | 0 |
| 4b, 3 µs fault at 0.60 V | 8 | 0 | 0 |
| 4b, 3 µs fault at falling trip − 50 mV | 7 | 0 | 1 |
| 4c, step to 0.4 V | 2 | 6 | 0 |
| 4c, cold 100 µs ramp | 8 | 0 | 0 |
| 4c, cold 10 µs ramp | 5 | 3 | 0 |
| Released high without pull-up | 8 | 0 | 0 |
| 4d, return from 0.60 V or from trip − 50 mV | 0 | 8 | 0 |
| 4d, 12 V/s recovery from 0.4 V | 7 | 1 | 0 |

- **4a.** The loaded pin never moves: its minimum margin above half-rail
  through the dip and the 10 µs recovery is +0.286 V (`bcs`, 125 °C,
  1.32 V) to +0.292 V. The filter node's minimum runs 0.414 V (`bcs`,
  125 °C, 1.32 V) to 0.523 V (`res_wcs`, 27 °C, 1.32 V). The limiting
  point of the grid is not in this slice: `bcs`, −40 °C, 1.08 V asserts
  (candidates record, node 0.334 V) for the recovery-edge reason given above.
- **4b.** The 0.60 V fault reaches 0.20 V 1.66 to 2.45 µs after overdrive
  entry and stays low to the recovery in all eight units, where the first cut
  never reached it at seven of the nine `res_wcs` units. The trip − 50 mV
  fault takes 1.35 to 1.88 µs; `full_res_wcs_27_120` is unscored there because
  its fault bottom sits just above the recomputed overdrive threshold, as
  `full_tt_125_120` did in the first cut.
- **4c.** The step asserts in 2.18 µs at `bcs`, 125 °C, 1.32 V and 2.97 µs at
  `res_wcs`, 125 °C, 1.08 V (within), and in 3.32 to 4.54 µs at `res_wcs`,
  −40 and 27 °C (outside; the first cut took 4.08 to 6.66 µs there), with the
  pin at the 0.4 V rail at the deadline. The cold 100 µs ramp holds in all
  eight (at most 0.86 mV); the cold 10 µs ramp reaches 0.280 V at `res_wcs`,
  −40 °C, as it does in the first cut at `ss` and `wcs`, −40 °C: the
  comparator releases for a moment on that ramp before the filter matters.
  Without the pull-up all eight release and recover. **Step deadline:** all
  eight steps bottom at 0.4 V, and the 1.08, 1.20 and 1.32 V of the unit names
  are the supplies before the step. The deadline is met in the two 125 °C units
  (from 1.08 V at `res_wcs` and from 1.32 V at `bcs`) and missed in the six
  −40 and 27 °C units. At the corners that miss, this test establishes no other
  valid-low floor.
- **4d.** After the fast returns the pin leaves valid low 0.42 to 0.85 µs
  after the edge, outside the 1 µs minimum in all eight (the first cut:
  0.98 to 1.16 µs at `res_wcs`). The 12 V/s recovery from 0.4 V is within in
  seven (2.0 to 3.1 µs after the crossing); at `bcs`, 125 °C it reaches
  half-rail at 0.917 V, below the row 2 floor, as in the first cut.
- **Trips and current** are the first cut's: rising 0.945 to 0.985 V and
  paired hysteresis 54 to 100 mV at `res_wcs` (within rows 2 and 3), and the
  same lost hysteresis at `bcs`, 125 °C (1.94 mV). Released current 5.10 to
  6.47 µA at `res_wcs` and 13.16 µA at `bcs`, 125 °C, against 5.85 to 6.46
  and 13.08 µA for the first cut.
- **`nocap` control.** With both capacitors removed the pin starts released
  and asserts on the 1 µs dip at all eight points (margin −0.60 V), so the
  control still discriminates with the split capacitor.

**Headroom for mismatch** (a corner result over the measured points; no
mismatch is sampled). Timing: the smallest 4b margin on the 0.60 V fault is
0.55 µs (`res_wcs`, −40 °C, 1.32 V, 2.45 µs) and on the trip − 50 mV fault
1.12 µs; the smallest 4c step margin is 0.03 µs (`res_wcs`, 125 °C, 1.08 V).
Pin voltage: the smallest 4a margin is 0.286 V. From the step deadline to the
end of the 0.4 V hold, against the 200 mV limit, the two passing units reach at
most 99.80 mV (`full_res_wcs_125_108`, 100 mV of headroom) and 0.19 mV
(`full_bcs_125_132`); the six that miss reach up to 400.37 mV and have none. The
grid's limiting point for 4a, `bcs`, −40 °C, 1.08 V, is outside and carries no
headroom.

**Area, same basis as above** (resistor bodies `l × w`, MIM plates `w × l`,
MOS gates `w × l`, no spacing, contacts or dummies; pre-layout estimates).
`RF`, the MIM plates and the output-inverter gates of the first cut: `RF`
1,276.6 µm², `CF` 3,364 µm², inverter 2 µm², 4,642.6 µm². Revised: `RF`
1,044 µm², `CF` 2,025 µm², `CF2` 1,369 µm², inverter 8 µm², 4,446.0 µm², 4.23 %
less. Including `RPD` (3,211.05 µm², common to both): 7,853.65 to 7,657.05 µm²,
2.50 % less.

The cold-start export uses 1,044 µm² for `RF`, 2,916 µm² for `CF`, 36 µm²
for `CF2` and 16 µm² for the inverter. That totals 4,012 µm² (13.58 % below
the first cut), or 7,223.05 µm² with `RPD` (8.03 % below the first cut).

## Appendix: timing budget of the first cut at every point (#83)

`python3 sim/reset-path/budget.py` at `a72ccdf`'s records. Times in µs from the start of the fall unless stated; the comparator and loaded output times are measured at 1.20 V by the `nocap` control and read from overdrive entry. *Window* is whether the model puts a typical-R·C time constant between *τ to reject* and *τ to assert* at that point. Its response levels are fixed across the grid, so these three columns are estimates (see *Timing budget and the filter choice*).

| Unit | R·C skew | τ↓ (µs) | Comparator pulse to outlast (µs) | 0.60 V: comparator and loaded output without CF (µs) | 0.60 V: latest allowable filter delay (µs) | 0.60 V: window (µs) | τ typical to reject at least (µs) | τ typical to assert at most (µs) | Filter node minimum in the dip (V) | Min pin − VDD/2 (V) | 4a | 0.60 V fault: assertion from overdrive entry (µs) | 4b | trip − 50 mV fault: assertion (µs) | 4b | 0.4 V: comparator and loaded output without CF (µs) | 0.4 V: latest allowable filter delay (µs) | 0.4 V step: assertion (µs) | 4c | Window |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---|---:|---:|---:|---|---|
| `full_tt_m40_108` | 1.00 | 1.51 | 1.09 | 0.31 | 2.69 | 1.60 | 1.86 | 1.91 | 0.477 | -0.540 | outside | 2.65 | within | 1.66 | within | 0.75 | 2.25 | 5.35 | outside | open |
| `full_tt_m40_120` | 1.00 | 1.51 | 1.06 | 0.31 | 2.69 | 1.62 | 1.53 | 1.78 | 0.540 | -0.390 | outside | 2.82 | within | 1.84 | within | 0.75 | 2.25 | 5.55 | outside | open |
| `full_tt_m40_132` | 1.00 | 1.51 | 1.05 | 0.31 | 2.69 | 1.64 | 1.33 | 1.67 | 0.599 | 0.289 | within | 2.97 | within | 1.99 | within | 0.75 | 2.25 | 5.74 | outside | open |
| `full_tt_27_108` | 1.00 | 1.51 | 1.08 | 0.29 | 2.71 | 1.64 | 1.83 | 1.92 | 0.483 | -0.459 | outside | 2.49 | within | 1.73 | within | 0.53 | 2.47 | 4.14 | outside | open |
| `full_tt_27_120` | 1.00 | 1.51 | 1.05 | 0.29 | 2.71 | 1.66 | 1.51 | 1.79 | 0.545 | 0.290 | within | 2.65 | within | 1.91 | within | 0.53 | 2.47 | 4.31 | outside | open |
| `full_tt_27_132` | 1.00 | 1.51 | 1.04 | 0.29 | 2.71 | 1.67 | 1.32 | 1.68 | 0.604 | 0.288 | within | 2.80 | within | 2.07 | within | 0.53 | 2.47 | 4.47 | outside | open |
| `full_tt_125_108` | 1.00 | 1.51 | 1.02 | 0.30 | 2.70 | 1.68 | 1.74 | 1.92 | 0.499 | 0.098 | within | 2.44 | within | 1.80 | within | 0.40 | 2.60 | 3.45 | outside | open |
| `full_tt_125_120` | 1.00 | 1.51 | 1.00 | 0.30 | 2.70 | 1.70 | 1.45 | 1.78 | 0.562 | 0.286 | within | 2.60 | within | n/a | unscored | 0.40 | 2.60 | 3.62 | outside | open |
| `full_tt_125_132` | 1.00 | 1.51 | 0.99 | 0.30 | 2.70 | 1.71 | 1.26 | 1.68 | 0.623 | 0.287 | within | 2.76 | within | 2.13 | within | 0.40 | 2.60 | 3.77 | outside | open |
| `full_ss_m40_108` | 1.00 | 1.51 | 1.09 | 0.36 | 2.64 | 1.55 | 1.85 | 1.87 | 0.478 | -0.540 | outside | 3.03 | outside | 1.69 | within | 1.66 | 1.34 | 9.23 | outside | open |
| `full_ss_m40_120` | 1.00 | 1.51 | 1.06 | 0.36 | 2.64 | 1.58 | 1.52 | 1.74 | 0.542 | -0.593 | outside | n/a | outside | 1.87 | within | 1.66 | 1.34 | 9.61 | outside | open |
| `full_ss_m40_132` | 1.00 | 1.51 | 1.04 | 0.36 | 2.64 | 1.60 | 1.32 | 1.64 | 0.602 | 0.102 | within | n/a | outside | 2.02 | within | 1.66 | 1.34 | 9.94 | outside | open |
| `full_ss_27_108` | 1.00 | 1.51 | 1.08 | 0.32 | 2.68 | 1.59 | 1.84 | 1.90 | 0.481 | -0.539 | outside | 2.69 | within | 1.70 | within | 0.77 | 2.23 | 5.37 | outside | open |
| `full_ss_27_120` | 1.00 | 1.51 | 1.05 | 0.32 | 2.68 | 1.62 | 1.51 | 1.77 | 0.545 | -0.039 | outside | 2.86 | within | 1.88 | within | 0.77 | 2.23 | 5.61 | outside | open |
| `full_ss_27_132` | 1.00 | 1.51 | 1.04 | 0.32 | 2.68 | 1.64 | 1.31 | 1.66 | 0.605 | 0.285 | within | 3.01 | unscored | 2.04 | within | 0.77 | 2.23 | 5.84 | outside | open |
| `full_ss_125_108` | 1.00 | 1.51 | 1.04 | 0.29 | 2.71 | 1.67 | 1.77 | 1.92 | 0.493 | -0.391 | outside | 2.48 | within | 1.77 | within | 0.47 | 2.53 | 3.74 | outside | open |
| `full_ss_125_120` | 1.00 | 1.51 | 1.02 | 0.29 | 2.71 | 1.69 | 1.47 | 1.79 | 0.556 | 0.065 | within | 2.64 | within | 1.95 | within | 0.47 | 2.53 | 3.92 | outside | open |
| `full_ss_125_132` | 1.00 | 1.51 | 1.01 | 0.29 | 2.71 | 1.70 | 1.28 | 1.68 | 0.616 | 0.285 | within | 2.80 | within | 2.11 | within | 0.47 | 2.53 | 4.09 | outside | open |
| `full_ff_m40_108` | 1.00 | 1.51 | 1.08 | 0.28 | 2.72 | 1.64 | 1.84 | 1.93 | 0.480 | -0.534 | outside | 2.42 | within | 1.69 | within | 0.52 | 2.48 | 4.17 | outside | open |
| `full_ff_m40_120` | 1.00 | 1.51 | 1.06 | 0.28 | 2.72 | 1.66 | 1.53 | 1.80 | 0.541 | 0.293 | within | 2.58 | within | 1.86 | within | 0.52 | 2.48 | 4.33 | outside | open |
| `full_ff_m40_132` | 1.00 | 1.51 | 1.05 | 0.28 | 2.72 | 1.67 | 1.33 | 1.69 | 0.600 | 0.291 | within | 2.73 | within | 2.02 | within | 0.52 | 2.48 | 4.48 | outside | open |
| `full_ff_27_108` | 1.00 | 1.51 | 1.05 | 0.29 | 2.71 | 1.66 | 1.79 | 1.93 | 0.489 | 0.294 | within | 2.40 | within | 1.82 | within | 0.42 | 2.58 | 3.56 | outside | open |
| `full_ff_27_120` | 1.00 | 1.51 | 1.03 | 0.29 | 2.71 | 1.68 | 1.49 | 1.79 | 0.551 | 0.292 | within | 2.56 | within | 1.99 | within | 0.42 | 2.58 | 3.73 | outside | open |
| `full_ff_27_132` | 1.00 | 1.51 | 1.02 | 0.29 | 2.71 | 1.69 | 1.29 | 1.69 | 0.611 | 0.290 | within | 2.71 | within | 2.14 | within | 0.42 | 2.58 | 3.88 | outside | open |
| `full_ff_125_108` | 1.00 | 1.51 | 1.01 | n/a | n/a | n/a | 1.71 | n/a | 0.505 | -0.004 | outside | n/a | unscored | n/a | unscored | n/a | n/a | n/a | unscored | insufficient |
| `full_ff_125_120` | 1.00 | 1.51 | 0.99 | n/a | n/a | n/a | 1.43 | n/a | 0.567 | 0.071 | within | n/a | unscored | n/a | unscored | n/a | n/a | n/a | unscored | insufficient |
| `full_ff_125_132` | 1.00 | 1.51 | 0.98 | n/a | n/a | n/a | 1.24 | n/a | 0.628 | 0.054 | within | n/a | unscored | n/a | unscored | n/a | n/a | n/a | unscored | insufficient |
| `full_sf_m40_108` | 1.00 | 1.51 | 1.09 | 0.30 | 2.70 | 1.61 | 1.86 | 1.92 | 0.477 | -0.540 | outside | 2.50 | within | 1.55 | within | 0.69 | 2.31 | 5.32 | outside | open |
| `full_sf_m40_120` | 1.00 | 1.51 | 1.06 | 0.30 | 2.70 | 1.64 | 1.53 | 1.78 | 0.541 | -0.600 | outside | 2.67 | within | 1.72 | within | 0.69 | 2.31 | 5.58 | outside | open |
| `full_sf_m40_132` | 1.00 | 1.51 | 1.05 | 0.30 | 2.70 | 1.65 | 1.33 | 1.68 | 0.600 | -0.660 | outside | 2.81 | within | 1.88 | within | 0.69 | 2.31 | 5.83 | outside | open |
| `full_sf_27_108` | 1.00 | 1.51 | 1.08 | 0.28 | 2.72 | 1.64 | 1.83 | 1.93 | 0.481 | -0.540 | outside | 2.33 | within | 1.58 | within | 0.50 | 2.50 | 3.93 | outside | open |
| `full_sf_27_120` | 1.00 | 1.51 | 1.05 | 0.28 | 2.72 | 1.67 | 1.52 | 1.80 | 0.544 | -0.600 | outside | 2.50 | within | 1.76 | within | 0.50 | 2.50 | 4.11 | outside | open |
| `full_sf_27_132` | 1.00 | 1.51 | 1.04 | 0.28 | 2.72 | 1.68 | 1.32 | 1.69 | 0.604 | -0.660 | outside | 2.65 | within | 1.91 | within | 0.50 | 2.50 | 4.29 | outside | open |
| `full_sf_125_108` | 1.00 | 1.51 | 1.04 | 0.27 | 2.73 | 1.69 | 1.77 | 1.94 | 0.494 | -0.540 | outside | 2.27 | within | 1.61 | within | 0.38 | 2.62 | 3.23 | outside | open |
| `full_sf_125_120` | 1.00 | 1.51 | 1.02 | 0.27 | 2.73 | 1.71 | 1.46 | 1.80 | 0.557 | -0.600 | outside | 2.44 | within | 1.79 | within | 0.38 | 2.62 | 3.40 | outside | open |
| `full_sf_125_132` | 1.00 | 1.51 | 1.00 | 0.27 | 2.73 | 1.73 | 1.27 | 1.70 | 0.618 | -0.659 | outside | 2.59 | within | 1.95 | within | 0.38 | 2.62 | 3.56 | outside | open |
| `full_fs_m40_108` | 1.00 | 1.51 | 1.09 | 0.32 | 2.68 | 1.59 | 1.86 | 1.90 | 0.477 | 0.291 | within | 2.81 | within | 1.84 | within | 0.91 | 2.09 | 5.83 | outside | open |
| `full_fs_m40_120` | 1.00 | 1.51 | 1.07 | 0.32 | 2.68 | 1.61 | 1.53 | 1.77 | 0.540 | 0.289 | within | 2.97 | within | 2.01 | within | 0.91 | 2.09 | 6.01 | outside | open |
| `full_fs_m40_132` | 1.00 | 1.51 | 1.05 | 0.32 | 2.68 | 1.63 | 1.33 | 1.66 | 0.599 | 0.287 | within | n/a | outside | 2.17 | within | 0.91 | 2.09 | 6.17 | outside | open |
| `full_fs_27_108` | 1.00 | 1.51 | 1.07 | 0.29 | 2.71 | 1.64 | 1.82 | 1.92 | 0.484 | 0.291 | within | 2.63 | within | 2.01 | within | 0.58 | 2.42 | 4.42 | outside | open |
| `full_fs_27_120` | 1.00 | 1.51 | 1.05 | 0.29 | 2.71 | 1.66 | 1.51 | 1.79 | 0.546 | 0.289 | within | 2.80 | within | 2.18 | within | 0.58 | 2.42 | 4.59 | outside | open |
| `full_fs_27_132` | 1.00 | 1.51 | 1.04 | 0.29 | 2.71 | 1.67 | 1.32 | 1.68 | 0.604 | 0.287 | within | 2.95 | within | 2.34 | within | 0.58 | 2.42 | 4.74 | outside | open |
| `full_fs_125_108` | 1.00 | 1.51 | 1.00 | 0.33 | 2.67 | 1.66 | 1.70 | 1.89 | 0.507 | 0.288 | within | 2.61 | within | 2.10 | within | 0.41 | 2.59 | 3.68 | outside | open |
| `full_fs_125_120` | 1.00 | 1.51 | 0.98 | 0.33 | 2.67 | 1.68 | 1.42 | 1.76 | 0.569 | 0.286 | within | 2.78 | within | 2.27 | within | 0.41 | 2.59 | 3.85 | outside | open |
| `full_fs_125_132` | 1.00 | 1.51 | 0.98 | 0.33 | 2.67 | 1.69 | 1.24 | 1.66 | 0.630 | 0.284 | within | 2.93 | within | 2.41 | within | 0.41 | 2.59 | 4.00 | outside | open |
| `full_res_bcs_m40_108` | 0.81 | 1.23 | 1.08 | 0.29 | 2.71 | 1.63 | 2.26 | 2.38 | 0.407 | -0.540 | outside | 2.21 | within | 1.37 | within | 0.70 | 2.30 | 4.54 | outside | open |
| `full_res_bcs_m40_120` | 0.81 | 1.23 | 1.05 | 0.29 | 2.71 | 1.66 | 1.87 | 2.21 | 0.463 | -0.600 | outside | 2.34 | within | 1.51 | within | 0.70 | 2.30 | 4.72 | outside | open |
| `full_res_bcs_m40_132` | 0.81 | 1.23 | 1.04 | 0.29 | 2.71 | 1.68 | 1.62 | 2.08 | 0.515 | -0.660 | outside | 2.46 | within | 1.64 | within | 0.70 | 2.30 | 4.88 | outside | open |
| `full_res_bcs_27_108` | 0.81 | 1.23 | 1.06 | 0.27 | 2.73 | 1.67 | 2.22 | 2.40 | 0.413 | -0.540 | outside | 2.06 | within | 1.42 | within | 0.49 | 2.51 | 3.48 | outside | open |
| `full_res_bcs_27_120` | 0.81 | 1.23 | 1.04 | 0.27 | 2.73 | 1.70 | 1.84 | 2.23 | 0.468 | -0.600 | outside | 2.20 | within | 1.57 | within | 0.49 | 2.51 | 3.63 | outside | open |
| `full_res_bcs_27_132` | 0.81 | 1.23 | 1.03 | 0.27 | 2.73 | 1.71 | 1.60 | 2.10 | 0.520 | -0.660 | outside | 2.32 | within | 1.70 | within | 0.49 | 2.51 | 3.76 | outside | open |
| `full_res_bcs_125_108` | 0.81 | 1.23 | 1.01 | 0.27 | 2.73 | 1.72 | 2.13 | 2.39 | 0.429 | -0.540 | outside | 2.01 | within | 1.48 | within | 0.37 | 2.63 | 2.87 | within | open |
| `full_res_bcs_125_120` | 0.81 | 1.23 | 1.00 | 0.27 | 2.73 | 1.73 | 1.77 | 2.23 | 0.484 | -0.600 | outside | 2.15 | within | 1.62 | within | 0.37 | 2.63 | 3.01 | outside | open |
| `full_res_bcs_125_132` | 0.81 | 1.23 | 0.98 | 0.27 | 2.73 | 1.75 | 1.54 | 2.09 | 0.538 | -0.660 | outside | 2.27 | within | 1.75 | within | 0.37 | 2.63 | 3.13 | outside | open |
| `full_res_wcs_m40_108` | 1.21 | 1.83 | 1.10 | 0.34 | 2.66 | 1.56 | 1.55 | 1.56 | 0.537 | 0.292 | within | n/a | outside | 1.98 | within | 0.80 | 2.20 | 6.22 | outside | open |
| `full_res_wcs_m40_120` | 1.21 | 1.83 | 1.08 | 0.34 | 2.66 | 1.59 | 1.28 | 1.45 | 0.606 | 0.290 | within | n/a | outside | 2.19 | within | 0.80 | 2.20 | 6.45 | outside | open |
| `full_res_wcs_m40_132` | 1.21 | 1.83 | 1.06 | 0.34 | 2.66 | 1.60 | 1.11 | 1.37 | 0.672 | 0.289 | within | n/a | outside | n/a | unscored | 0.80 | 2.20 | 6.66 | outside | open |
| `full_res_wcs_27_108` | 1.21 | 1.83 | 1.09 | 0.31 | 2.69 | 1.60 | 1.53 | 1.58 | 0.542 | 0.292 | within | 2.95 | within | 2.07 | within | 0.57 | 2.43 | 4.84 | outside | open |
| `full_res_wcs_27_120` | 1.21 | 1.83 | 1.06 | 0.31 | 2.69 | 1.63 | 1.26 | 1.47 | 0.611 | 0.290 | within | n/a | outside | 2.29 | within | 0.57 | 2.43 | 5.05 | outside | open |
| `full_res_wcs_27_132` | 1.21 | 1.83 | 1.05 | 0.31 | 2.69 | 1.64 | 1.10 | 1.38 | 0.677 | 0.288 | within | n/a | outside | 2.47 | within | 0.57 | 2.43 | 5.24 | outside | open |
| `full_res_wcs_125_108` | 1.21 | 1.83 | 1.03 | 0.33 | 2.67 | 1.64 | 1.45 | 1.57 | 0.559 | 0.291 | within | 2.90 | within | 2.14 | within | 0.43 | 2.57 | 4.08 | outside | open |
| `full_res_wcs_125_120` | 1.21 | 1.83 | 1.01 | 0.33 | 2.67 | 1.66 | 1.20 | 1.46 | 0.629 | 0.289 | within | n/a | outside | n/a | unscored | 0.43 | 2.57 | 4.28 | outside | open |
| `full_res_wcs_125_132` | 1.21 | 1.83 | 1.00 | 0.33 | 2.67 | 1.67 | 1.05 | 1.37 | 0.696 | 0.287 | within | n/a | outside | 2.54 | within | 0.43 | 2.57 | 4.47 | outside | open |
| `full_hbt_bcs_m40_108` | 1.00 | 1.51 | 1.09 | 0.31 | 2.69 | 1.60 | 1.86 | 1.91 | 0.477 | -0.540 | outside | 2.65 | within | 1.66 | within | 0.75 | 2.25 | 5.35 | outside | open |
| `full_hbt_bcs_m40_120` | 1.00 | 1.51 | 1.06 | 0.31 | 2.69 | 1.62 | 1.53 | 1.78 | 0.540 | -0.390 | outside | 2.82 | within | 1.84 | within | 0.75 | 2.25 | 5.55 | outside | open |
| `full_hbt_bcs_m40_132` | 1.00 | 1.51 | 1.05 | 0.31 | 2.69 | 1.64 | 1.33 | 1.67 | 0.599 | 0.289 | within | 2.97 | within | 1.99 | within | 0.75 | 2.25 | 5.74 | outside | open |
| `full_hbt_bcs_27_108` | 1.00 | 1.51 | 1.08 | 0.29 | 2.71 | 1.64 | 1.83 | 1.92 | 0.483 | -0.459 | outside | 2.49 | within | 1.73 | within | 0.53 | 2.47 | 4.14 | outside | open |
| `full_hbt_bcs_27_120` | 1.00 | 1.51 | 1.05 | 0.29 | 2.71 | 1.66 | 1.51 | 1.79 | 0.545 | 0.290 | within | 2.65 | within | 1.91 | within | 0.53 | 2.47 | 4.31 | outside | open |
| `full_hbt_bcs_27_132` | 1.00 | 1.51 | 1.04 | 0.29 | 2.71 | 1.67 | 1.32 | 1.68 | 0.604 | 0.288 | within | 2.80 | within | 2.07 | within | 0.53 | 2.47 | 4.47 | outside | open |
| `full_hbt_bcs_125_108` | 1.00 | 1.51 | 1.02 | 0.30 | 2.70 | 1.68 | 1.74 | 1.92 | 0.499 | 0.098 | within | 2.44 | within | 1.80 | within | 0.40 | 2.60 | 3.45 | outside | open |
| `full_hbt_bcs_125_120` | 1.00 | 1.51 | 1.00 | 0.30 | 2.70 | 1.70 | 1.45 | 1.78 | 0.562 | 0.286 | within | 2.60 | within | n/a | unscored | 0.40 | 2.60 | 3.62 | outside | open |
| `full_hbt_bcs_125_132` | 1.00 | 1.51 | 0.99 | 0.30 | 2.70 | 1.71 | 1.26 | 1.68 | 0.623 | 0.287 | within | 2.76 | within | 2.13 | within | 0.40 | 2.60 | 3.77 | outside | open |
| `full_hbt_wcs_m40_108` | 1.00 | 1.51 | 1.09 | 0.31 | 2.69 | 1.60 | 1.86 | 1.91 | 0.477 | -0.540 | outside | 2.65 | within | 1.66 | within | 0.75 | 2.25 | 5.35 | outside | open |
| `full_hbt_wcs_m40_120` | 1.00 | 1.51 | 1.06 | 0.31 | 2.69 | 1.62 | 1.53 | 1.78 | 0.540 | -0.390 | outside | 2.82 | within | 1.84 | within | 0.75 | 2.25 | 5.55 | outside | open |
| `full_hbt_wcs_m40_132` | 1.00 | 1.51 | 1.05 | 0.31 | 2.69 | 1.64 | 1.33 | 1.67 | 0.599 | 0.289 | within | 2.97 | within | 1.99 | within | 0.75 | 2.25 | 5.74 | outside | open |
| `full_hbt_wcs_27_108` | 1.00 | 1.51 | 1.08 | 0.29 | 2.71 | 1.64 | 1.83 | 1.92 | 0.483 | -0.459 | outside | 2.49 | within | 1.73 | within | 0.53 | 2.47 | 4.14 | outside | open |
| `full_hbt_wcs_27_120` | 1.00 | 1.51 | 1.05 | 0.29 | 2.71 | 1.66 | 1.51 | 1.79 | 0.545 | 0.290 | within | 2.65 | within | 1.91 | within | 0.53 | 2.47 | 4.31 | outside | open |
| `full_hbt_wcs_27_132` | 1.00 | 1.51 | 1.04 | 0.29 | 2.71 | 1.67 | 1.32 | 1.68 | 0.604 | 0.288 | within | 2.80 | within | 2.07 | within | 0.53 | 2.47 | 4.47 | outside | open |
| `full_hbt_wcs_125_108` | 1.00 | 1.51 | 1.02 | 0.30 | 2.70 | 1.68 | 1.74 | 1.92 | 0.499 | 0.098 | within | 2.44 | within | 1.80 | within | 0.40 | 2.60 | 3.45 | outside | open |
| `full_hbt_wcs_125_120` | 1.00 | 1.51 | 1.00 | 0.30 | 2.70 | 1.70 | 1.45 | 1.78 | 0.562 | 0.286 | within | 2.60 | within | n/a | unscored | 0.40 | 2.60 | 3.62 | outside | open |
| `full_hbt_wcs_125_132` | 1.00 | 1.51 | 0.99 | 0.30 | 2.70 | 1.71 | 1.26 | 1.68 | 0.623 | 0.287 | within | 2.76 | within | 2.13 | within | 0.40 | 2.60 | 3.77 | outside | open |
| `full_bcs_m40_108` | 0.81 | 1.23 | 1.07 | 0.26 | 2.74 | 1.67 | 2.24 | 2.40 | 0.410 | -0.540 | outside | 2.01 | within | 1.38 | within | 0.48 | 2.52 | 3.50 | outside | open |
| `full_bcs_m40_120` | 0.81 | 1.23 | 1.05 | 0.26 | 2.74 | 1.70 | 1.86 | 2.24 | 0.464 | -0.600 | outside | 2.14 | within | 1.53 | within | 0.48 | 2.52 | 3.63 | outside | open |
| `full_bcs_m40_132` | 0.81 | 1.23 | 1.04 | 0.26 | 2.74 | 1.71 | 1.62 | 2.10 | 0.515 | -0.660 | outside | 2.25 | within | 1.66 | within | 0.48 | 2.52 | 3.76 | outside | open |
| `full_bcs_27_108` | 0.81 | 1.23 | 1.04 | 0.26 | 2.74 | 1.70 | 2.19 | 2.40 | 0.419 | -0.540 | outside | 1.98 | within | 1.49 | within | 0.39 | 2.61 | 2.98 | within | open |
| `full_bcs_27_120` | 0.81 | 1.23 | 1.02 | 0.26 | 2.74 | 1.72 | 1.82 | 2.24 | 0.473 | -0.600 | outside | 2.11 | within | 1.63 | within | 0.39 | 2.61 | 3.11 | outside | open |
| `full_bcs_27_132` | 0.81 | 1.23 | 1.01 | 0.26 | 2.74 | 1.73 | 1.59 | 2.10 | 0.525 | -0.660 | outside | 2.23 | within | 1.75 | within | 0.39 | 2.61 | 3.23 | outside | open |
| `full_bcs_125_108` | 0.81 | 1.23 | 1.00 | 0.28 | 2.72 | 1.72 | 2.09 | 2.38 | 0.435 | -0.540 | outside | 1.99 | within | 1.43 | within | 0.34 | 2.66 | 2.72 | within | open |
| `full_bcs_125_120` | 0.81 | 1.23 | 0.98 | 0.28 | 2.72 | 1.74 | 1.75 | 2.22 | 0.490 | -0.600 | outside | 2.12 | within | n/a | unscored | 0.34 | 2.66 | 2.86 | within | open |
| `full_bcs_125_132` | 0.81 | 1.23 | 0.97 | 0.28 | 2.72 | 1.74 | 1.52 | 2.08 | 0.542 | -0.660 | outside | 2.24 | within | 1.70 | within | 0.34 | 2.66 | 2.98 | within | open |
| `full_wcs_m40_108` | 1.21 | 1.83 | 1.10 | 0.39 | 2.61 | 1.51 | 1.55 | 1.53 | 0.538 | 0.290 | within | n/a | outside | 2.01 | within | 1.72 | 1.28 | 10.42 | outside | empty |
| `full_wcs_m40_120` | 1.21 | 1.83 | 1.07 | 0.39 | 2.61 | 1.54 | 1.27 | 1.43 | 0.608 | 0.287 | within | n/a | outside | 2.22 | within | 1.72 | 1.28 | 10.84 | outside | open |
| `full_wcs_m40_132` | 1.21 | 1.83 | 1.05 | 0.39 | 2.61 | 1.56 | 1.10 | 1.34 | 0.675 | 0.285 | within | n/a | outside | 2.41 | within | 1.72 | 1.28 | 11.23 | outside | open |
| `full_wcs_27_108` | 1.21 | 1.83 | 1.09 | 0.35 | 2.65 | 1.56 | 1.54 | 1.56 | 0.540 | 0.290 | within | n/a | outside | 2.03 | within | 0.82 | 2.18 | 6.18 | outside | open |
| `full_wcs_27_120` | 1.21 | 1.83 | 1.06 | 0.35 | 2.65 | 1.59 | 1.27 | 1.45 | 0.611 | 0.287 | within | n/a | outside | 2.24 | within | 0.82 | 2.18 | 6.46 | outside | open |
| `full_wcs_27_132` | 1.21 | 1.83 | 1.05 | 0.35 | 2.65 | 1.60 | 1.10 | 1.36 | 0.677 | 0.285 | within | n/a | outside | n/a | unscored | 0.82 | 2.18 | 6.71 | outside | open |
| `full_wcs_125_108` | 1.21 | 1.83 | 1.06 | 0.31 | 2.69 | 1.63 | 1.48 | 1.58 | 0.552 | 0.290 | within | 2.94 | within | 2.12 | within | 0.50 | 2.50 | 4.40 | outside | open |
| `full_wcs_125_120` | 1.21 | 1.83 | 1.03 | 0.31 | 2.69 | 1.65 | 1.23 | 1.47 | 0.621 | 0.287 | within | n/a | outside | 2.34 | within | 0.50 | 2.50 | 4.61 | outside | open |
| `full_wcs_125_132` | 1.21 | 1.83 | 1.02 | 0.31 | 2.69 | 1.67 | 1.07 | 1.38 | 0.688 | 0.285 | within | n/a | outside | 2.53 | within | 0.50 | 2.50 | 4.81 | outside | open |

## The leading candidate in the campaign (2026-12-30)

[Record](../sim/reset-path/records/2026-12-30-split-c2-campaign.md),
netlist `sim/reset-path/candidates/clamp_inv_p12n8_rf550_c2_2x70p7_cf38.spice`
(SHA-256 `d0525c2d…`). **The export is unchanged** (`975cc744…`): the
candidate meets the step in the units scored, and regresses other rows at
125 °C.

**MIM size.** The probe's leading netlist drew `C2` as one 100 µm plate
(10,000 µm²). DRC rule MIM.g allows 5625 µm² per MIM device, so it could not
be laid out as drawn; the same holds for every probe candidate with a `C2`
side above 75 µm. The campaign candidate uses `m=2` of 70.71 µm.

**Coverage.** 48 of 165 units ran: every supply and temperature of `tt`,
`ss`, `ff`, `sf` and `fs`, and `res_bcs` at −40 °C. The other 51 `full`
units (the rest of `res_bcs`, `res_wcs`, `hbt_*`, `bcs`, `wcs`) and all
`nocap` and `nohys` controls have no result; the fleet refused or did not
launch them in time. The cold `wcs` step from 1.08 V, the point that
motivates the change, is therefore **not** in this record.

Within / outside / unscored on the same 48 units:

| Proposed target | Export | Candidate |
|---|---|---|
| Rows 2: the three rising trips, each | 48 / 0 / 0 | 48 / 0 / 0 |
| Row 3, one release and one assertion | 48 / 0 / 0 | 45 / 3 / 0 |
| Paired hysteresis | 48 / 0 / 0 | 44 / 1 / 3 |
| 4a, 1 µs dip | 48 / 0 / 0 | 48 / 0 / 0 |
| 4b, each 3 µs fault | 48 / 0 / 0 | 45 / 0 / 3 |
| 4c, 0.40 V step | 18 / 30 / 0 | 45 / 0 / 3 |
| 4c, each cold ramp; released high without pull-up | 48 / 0 / 0 | 48 / 0 / 0 |
| 4d, 12 V/s startup | 0 / 0 / 48 | 0 / 3 / 45 |
| 4d, return from 0.60 V | 0 / 48 / 0 | 0 / 48 / 0 |
| 4d, return from trip − 50 mV | 0 / 48 / 0 | 0 / 45 / 3 |
| 4d, 12 V/s recovery from 0.4 V | 42 / 0 / 6 | 42 / 6 / 0 |
| 4d, 100 µs paused startup | 0 / 0 / 48 | 0 / 21 / 27 |
| 4d, 10 µs paused startup | 0 / 48 / 0 | 0 / 48 / 0 |

Over the units each quantity could be scored on: slowest 0.40 V step 2.385 µs
from overdrive entry (export 30.6 µs), slowest 3 µs fault 2.355 µs, smallest
dip margin +0.282 V, earliest fast return 0.84 µs short of the 1 µs floor.

**Misses that block the export change.**

- At `ff` 125 °C and 1.32 V and `fs` 125 °C at 1.20 and 1.32 V the loaded pin
  makes four transitions on the quasi-static sweep instead of two. No falling
  trip qualifies, so hysteresis, both faults and the step are unscored there.
- `fs` 125 °C at 1.08 V has 45.8 mV of paired hysteresis, below 50 mV.
- The 12 V/s recovery from 0.4 V releases about 4 to 5 µs **before** the
  rising trip in all six `ff` and `fs` units at 125 °C.
- Supply current reaches 21.6 µA (`ff`, 125 °C, 1.32 V; export 12.5 µA on the
  same units), and eight units exceed 10 µA against the export's three.

The cause was not diagnosed. None of these quantities is measured by the step
probe, so its clean result at all 99 points did not show them.

**Area (pre-layout, this note's basis).** Export 12,785 µm² (resistor bodies
9,362, MOS 102, MIM 3,321); candidate 20,584 µm² (8,868, 272, 11,444):
+7,799 µm².

**Next.** Diagnose the 125 °C chatter and early release in `ff` and `fs`,
starting from which of the candidate's changes (gated `CSN`, the 20 µm
`IANB`, the `PK`/`NK` clamp, the larger `C2`) causes each, and add the
quasi-static sweep and supply current to the probe before another full
campaign. The lowest step voltage the export meets with deadline and hold is
unchanged from the probes above; for this candidate it is unverified at the
unrun points.

## Adopted clamp netlist (#83, twelfth increment)

`design/por_reset.sch` / `.spice` are now the candidate of the two sections
above. `klt netlist` of the adopted schematic gives SHA-256
`b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f`, the same
bytes the
[candidate campaign](../sim/reset-path/records/2026-12-30-csn05-campaign.md)
ran on (99 `full`, 33 `nocap`, 33 `nohys` units), so that record is the
export's campaign; it was not rerun. `python3 sim/reset-path/grid.py` replays
it against the committed netlist and bench. The earlier export is pinned as
`sim/reset-path/candidates/export_975cc744.spice`.

| Smallest signed margin over the 99 units | Value | Unit |
|---|---:|---|
| 4a, pin above half-rail through the 1 µs dip | 0.282 V | `full_fs_125_132` |
| 4b at 0.60 V, inside 3 µs | 0.356 µs | `full_res_wcs_125_132` |
| 4b at trip − 50 mV, inside 3 µs | 0.254 µs | `full_res_wcs_125_132` |
| 4c step, inside 3 µs | 0.295 µs | `full_res_wcs_125_132` |
| 4c step, highest pin after the deadline, under 0.20 V | 198.4 mV | `full_wcs_m40_132` |
| 4d fast return from 0.60 V, against the 1 µs floor | −0.841 µs | `full_bcs_m40_132` |
| 4d fast return from trip − 50 mV, against the 1 µs floor | −0.848 µs | `full_res_wcs_125_132` |

Because every unit meets the 0.40 V step, deadline and hold, no lower
"lowest tested step" needs stating.

**Every miss and unscored result** (no run missing), all against the proposed
row 4d:

- Both fast returns release early at all 99 units, as on the earlier export:
  the pin leaves 0.20 V 0.29 to 0.48 µs after the recovery edge starts.
- 10 µs paused startup: outside at all 99. 100 µs paused startup: outside at
  61, unscored at 38.
- 12 V/s startup: unscored at all 99.

The unit lists are those of `grid.py`; causes are in the campaign record.

**Waveforms.** [Comparator, filter and loaded pin](../sim/reset-path/records/2026-12-30-adopted-waveforms.md)
through the cold `wcs` step from 1.08 V and the dip at 1.32 V, for both
netlists, each against its own measured falling trip. The step asserts in
2.293 µs from overdrive entry (earlier export 35.664 µs).

**Open.** The released current over the proposed 10 µA, the early fast
returns, mismatch and layout parasitics.

## Fault-return delay and released current (#162)

When a fault asserts reset, `rst_i` goes high and turns off the PMOS bypass
`PBYP`. On recovery the pull-up current for `IAPB` must pass through
`RCHG` before it can charge `flt` through `RF`. As the filter releases reset,
`rst_i` falls and `PBYP` reconnects the pull-up to VDD. The bypass is already
on at the start of an immunity dip. The comparator pull-down can discharge
the filter through `RF` on a sustained fault.

| Device | #83 export | #162 export | Role |
|---|---:|---:|---|
| `RCHG`, W/L (µm) | — | 0.5/3800 | Limits filter charging while asserted |
| `PBYP`, W/L (µm) | — | 6/0.5 | Bypasses `RCHG` while released |
| `RBIAS`, W/L (µm) | 0.5/1303.2 | 0.5/2050 | Reduces bias-branch and mirrored tail current |
| `IANB`, W/L (µm) | 20/0.5 | 7/0.5 | Reduces off-state current at the comparator buffer |
| `ON`, W/L (µm) | 100/0.15 × 2 | 12/2 × 1 | Reduces released pin-driver leakage while retaining the 0.4 V sink |

Both exports use the same `m_idd` measurement in the quasi-static trip bench.
The supply rises at 12 V/s and holds at the corner voltage for 2 ms. The
reported current is the average current drawn from the supply between 0.5
and 1.5 ms into that hold. The 10 µA screen here covers the reset path alone. Proposed row 6
applies to the combined macro at `tt`, 25 °C and 1.20 V, with a separate
proposed extension to 81 points.

The baseline export at `f768649` hashes to
`b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f`.
Regenerating its 165 decks reproduced every archived deck hash and completion
marker. The #162 export hashes to
`4491616d446fee1ee442415dd9dd973a821b40eaf0405d7673bb3aea081cb6e8`.
The campaign used ngspice 47, IHP Open PDK 0.3.0 at `5cccb161`, an ideal
0.75 V reference and a 10 pF pin load with a 100 kΩ pull-up. It used
`run.py local` across hosted runners. The no-pull-up bench removes the
resistor for its startup and recovery measurements.
[Baseline campaign](../sim/reset-path/records/2026-12-30-csn05-campaign.md) ·
[Simulation run](https://github.com/2AMLogic/sg13g2-temp-por/actions/runs/52787640072)

| Released reset-path current | #83 export | #162 export |
|---|---:|---:|
| Range across 99 full units (µA) | 4.840–22.144 | 3.661–9.123 |
| Worst unit in both exports | `full_bcs_125_132` | `full_bcs_125_132` |
| Units above 10 µA | 18 | 0 |
| `tt`, 27 °C, 1.20 V (µA) | 6.454 | 4.814 |

Every paired unit drew less current. The reduction ranged from 1.179 µA at
`full_wcs_m40_108` to 13.020 µA at `full_bcs_125_132`. The worst unit has
0.877 µA of headroom against the reset-path screen.
[All 99 paired current readings](../sim/reset-path/records/2026-12-30-reset-release-current.csv)

For each fast return, the 100 ns 10–90% rise takes 125 ns from the fault
bottom to the held rail. The release scorer allows the sample's rising-trip
crossing anywhere on that edge. It also widens each pin-event interval by a
measured time step on either side. The early limit uses the earliest possible
departure from 0.20 V, and the late limit uses the latest possible arrival at
half-rail. A second release or a relapse fails the timing check.

The quasi-static rising brackets lay at least 104.980 mV above both fault
bottoms and at least 91.718 mV below the held supply on every unit. The
largest measured step in either fast-return window was 9.901 ns. The two
fast returns passed at all 99 points, each with a single release. The table
rounds the extreme interval endpoints outward to 0.001 µs.

| Return | Leaving 0.20 V after crossing (µs) | Reaching half-rail after crossing (µs) |
|---|---:|---:|
| 0.60 V fault, 100 ns | 2.480–7.627 | 2.485–7.636 |
| Falling trip − 50 mV fault, 100 ns | 1.948–8.036 | 1.961–8.049 |
| 0.40 V step, 12 V/s | 7.532–18.748 | 7.537–18.755 |

The trip-relative fault was the limiting fast return at both ends.
`full_res_wcs_125_132` had 0.949 µs of headroom above the 1 µs floor.
`full_ff_125_108` reached half-rail with 991.951 µs to spare. On the #83
export even the latest possible departures from 0.20 V were 0.487 µs for
the 0.60 V fault and 0.474 µs for the trip-relative fault.

All 99 units retained the three rising-trip checks, one release and one
assertion on the quasi-static sweep, and 54.86–99.72 mV of paired
hysteresis. All 99 stayed high through the 1 µs dip and 10 µs recovery.
On every unit the trip-relative fault reached its own falling trip minus
50 mV. The measured bottoms were 0.010–1.004 µV below that level, consistent
with the deck's guarded microvolt rounding. Including one time step of
uncertainty, the smallest margins against the 3 µs assertion deadline were
0.220 µs for the 0.60 V fault, 0.130 µs for the trip-relative fault and
0.140 µs for the 0.40 V step. Each pin stayed low until recovery. Both cold
low holds and released high without a pull-up passed at every point.
At 1.20 V, all 33 capacitor-removed controls started the 1 µs dip released
and falsely asserted. The archive also contains all 33 hysteresis-disabled
controls. Deck hashes and completion markers matched all 165 final units.
Four units used the campaign's existing solver retry settings.
[Per-unit measurements and transcripts](../sim/reset-path/records/2026-12-30-reset-release.md) ·
[Grid, limiting margins and exceptions](../sim/reset-path/records/2026-12-30-reset-release-grid.md)

The separate row 4d startup checks still leave two gaps. The 12 V/s startup
timing was unscored on all 99 units. The 100 µs paused startup passed on 93
and released early on six, at `res_wcs` and `wcs`, −40 °C, across all three
rails. All 99 passed the 10 µs paused startup timing. These are schematic
corner results with an ideal reference. Mismatch and extracted parasitics
remain open.
