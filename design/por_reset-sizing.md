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
  `CSN` (2 µm / 2 µm), a copy of `NB` on the same bias gate. The stage decides
  where `CSP` carries what `CSN` sinks, which by construction is at `oa = na`,
  the level the OTA output takes when the pair's currents are equal (issue
  #82, below). One CMOS inverter `IANB`/`IAPB` (1 µm NMOS, 3 µm PMOS, 0.5 µm
  gates) then gives `cmp` (high = released). Until issue #82 the first stage
  was an inverter with a 1 µm NMOS and a 9 µm PMOS; the narrower differential
  pair lowers its common source voltage for a given tail current.
- **Deglitch.** `RF` (330 kΩ) from `cmp` to `flt`, `CF` (MIM 58 µm square,
  5.06 pF) to `vss`, `RPD` (3.3 MΩ) to `vss`. `flt` above the inverter
  `IBN`/`IBP` threshold is released; `rst_i` (high = asserted) drives the
  output inverter `ON`/`OP` (100 µm / 0.15 µm NMOS, 20 µm / 0.5 µm PMOS).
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

## Supply current

About 6.35 µA released at 1.2 V at `tt` 27 °C, measured in the first
record and unchanged by issue #82: divider 1.0 µA, tail 2.7 µA, bias branch
1.4 µA, the `CSN`/`CSP` stage 1.4 µA, `RPD` 0.33 µA. Asserted, the divider
takes 1.5 µA. Against the proposed 10 µA combined, the #24 reference's 6.5 µA
leaves no room; the first saving is the divider (a 0.4 µA divider costs 2.5×
the resistor area).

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
recorded chatter. To reproduce either column, `python3
sim/reset-path/comparator_probe.py CORNER TEMP 0.9` at this revision, and at
`a72ccdf` for the first cut.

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
decks of this netlist). All 33 `full` points at 1.20 V are within row 2 and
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
