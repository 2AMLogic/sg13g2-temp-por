# Record 2026-12-29-buffer-resize: PTAT buffer resize and remaining evidence (issue #85)

**93 of 105 units have results** (81 S, 12 D). Units ran on the Spot batch fleet, except these, run on the dispatch worker one single unit at a time: `sc_slow100ms_tt_m40_108` (attempt 1), `fc_fast10us_ss_27_120` (attempt 2), `fc_buffer_fast10us_tt_125_120` (attempt 2), `fc_gain_fast10us_tt_125_108` (attempt 2), `fc_gain_fast10us_tt_125_120` (attempt 2), `full_slow100ms_tt_m40_108` (attempt 3). No unit is graded against a ratified bound. Schematic level: no mismatch sampling, no junction mismatch model, no parasitics, ideal clocks, ideal gain trim.

This adds to `2026-12-28-second-cut-model-evidence`. For the current core it supersedes that record's numbers. The real-clock comparisons of issue #90 (`2026-12-29-tt-real-clock*`) used netlist `7f1d04b8` and apply to it only.

| netlist | role | sha256 |
|---|---|---|
| `design/ptat_ctat_core.spice` | resized buffer | `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba` |
| `second-cut/ptat_ctat_core-7f1d04b.spice` | second cut as merged | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` |
| `first-cut/ptat_ctat_core-a72ccdf.spice` | first cut, simulated without the reference | `0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c` |
| `design/por_vref.spice` | bias | `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62` |

Solver attempt N is `run.SOLVERS[N]`; attempt 1 sets `selft=0` on the three reference junctions (D). An output whose stdout hash the batch runner did not report (klayout-tools#11902) was accepted on its deck hash; `selected.json.gz` marks it `stdout_hash_reported: false` and gives the hash taken at collection, which is not evidence from the runner. Change to the buffer: `BMP1/2` 5u to 2.5u, `BMN1/2` 16u to 4u, `BMPO` 10u to 20u; ports unchanged.

## PTAT buffer error and error after trim (`tt`, 125 C)

Buffer error is the window mean of `ptat` minus that of `pt`.

| netlist | VDD | pin - pt (mV) | E after trim (K) | within +/-3 K (proposed) | PTAT ripple p-p (mV) |
|---|---|---|---|---|---|
| second cut as merged | 1.08 | -11.15 S | -4.93 S | **no** | 1.36 S |
| second cut as merged | 1.20 | -4.22 S | -2.03 S | yes | 1.48 S |
| resized buffer | 1.08 | 0.24 S | -0.31 S | yes | 1.62 S |
| resized buffer | 1.20 | 0.11 S | -0.99 S | yes | 1.70 S |

- second cut as merged: supply-induced error E(1.08) - E(1.20) = -2.91 K, **not smaller** than the first cut's 1.65 K in magnitude.
- resized buffer: supply-induced error E(1.08) - E(1.20) = +0.69 K, smaller than the first cut's 1.65 K in magnitude.

Buffer error (mV) at the other temperatures, `tt`:

| netlist | T (C) | 1.08 V | 1.20 V | 1.32 V |
|---|---|---|---|---|
| second cut as merged | -40 | -1.26 D | -1.17 S | -1.10 S |
| second cut as merged | 27 | -2.18 S | -1.97 S | -1.83 S |
| second cut as merged | 125 | -11.15 S | -4.22 S | -3.85 D |
| resized buffer | -40 | -0.28 S | -0.36 S | -0.44 S |
| resized buffer | 27 | -0.21 S | -0.30 S | -0.41 D |
| resized buffer | 125 | 0.24 S | 0.11 S | -0.07 S |

## First cut: the 1.08 V error at 125 C by term

The frozen first cut (`a72ccdf`, sha256 `0f9621e996aa`) at `tt`, 125 C, with the trim of its recorded 27 C / 1.20 V point (0.6032 V). The paired effect is [E(1.08 V) - E(1.20 V)] of the first cut minus the same difference of the variant. `fc_cascode` raises the mirror, cascodes, bias copy, startup and amplifier PMOS rail by 0.24 V. The paired effect of that intervention covers all of those changes and is not counted as a share; `fc_hr` is the isolated cascode-headroom control.

| variant | experiment | E 125 C, 1.08 V (K) | E 125 C, 1.20 V (K) | supply-induced (K) | paired effect (K) |
|---|---|---|---|---|---|
| `fc` | none | -1.36 | 0.28 | -1.65 | n/a |
| `fc_cascode` | combined PMOS rail lift | -0.16 | 0.45 | -0.61 | -1.03 |
| `fc_hr` | pt cascode headroom alone | 0.30 | 0.67 | -0.37 | -1.28 |
| `fc_gain` | gain | -3.41 | -0.50 | -2.91 | 1.26 |
| `fc_buffer` | buffer | -0.30 | 0.69 | -0.99 | -0.66 |
| `fc_switch` | switch | -1.26 | 0.30 | -1.56 | -0.09 |

No share is attributed to loop gain: `fc_gain` adds 10 V/V to the amplifier's transfer, and no run shows it cutting |V(a) - V(b)| to 0.2 of the unmodified value at both supplies.

Loop residual change, unmodified first cut: d(V(a) - V(b)) = -47.78 uV from 1.20 V to 1.08 V. Via -11 x d(ab), this contributes +0.26 K to the supply-induced error.

Loop residual change, combined rail lift: d(V(a) - V(b)) = -18.17 uV from 1.20 V to 1.08 V. Via -11 x d(ab), this contributes +0.10 K to the supply-induced error.

Total supply-induced error of the first cut at 125 C: -1.65 K (recorded: -1.65 K). Sum of isolated shares (3): -2.02 K. **Unassigned to individual terms: +0.38 K.**
The combined rail lift accounts for -1.03 K as one intervention, leaving -0.61 K after subtracting that effect alone.
Individual shares are also unavailable for `fc_gain`.

Residual V(a) - V(b), `fc` against `fc_gain`: 1.08 V: -581 uV unmodified, -223 uV boosted; 1.20 V: -534 uV unmodified, -436 uV boosted.

Shares come from separate single interventions and need not add. `fc_hr` puts the drain of the `pt` cascode 0.24 V below `pt` and changes nothing else. Breakdown unit results:

| unit | result |
|---|---|
| `fc_fast10us_tt_125_108` | finished, S, attempt 0 |
| `fc_fast10us_tt_125_120` | finished, S, attempt 0 |
| `fc_fast10us_tt_125_132` | finished, S, attempt 0 |
| `fc_cascode_fast10us_tt_125_108` | finished, S, attempt 0 |
| `fc_cascode_fast10us_tt_125_120` | finished, S, attempt 0 |
| `fc_hr_fast10us_tt_125_108` | finished, S, attempt 0 |
| `fc_hr_fast10us_tt_125_120` | finished, S, attempt 0 |
| `fc_gain_fast10us_tt_125_108` | finished, S, attempt 2 |
| `fc_gain_fast10us_tt_125_120` | finished, S, attempt 2 |
| `fc_buffer_fast10us_tt_125_108` | finished, S, attempt 0 |
| `fc_buffer_fast10us_tt_125_120` | finished, S, attempt 2 |
| `fc_switch_fast10us_tt_125_108` | finished, S, attempt 0 |
| `fc_switch_fast10us_tt_125_120` | finished, S, attempt 0 |

## The 27 points: error after trim (K)

S is a schematic-model result, D a diagnostic one. Each netlist and corner has one ideal gain trim at its own 27 C / 1.20 V point. The first-cut decks hold no reference, so they are all schematic-model.

| corner | T (C) | VDD | first cut | second cut as merged | resized buffer |
|---|---|---|---|---|---|
| tt | -40 | 1.08 | -0.13 S | +0.91 D | +0.75 S |
| tt | -40 | 1.20 | n/a (1) | +0.61 S | +0.37 S |
| tt | -40 | 1.32 | n/a (2) | +0.16 S | -0.15 S |
| tt | 27 | 1.08 | +0.04 S | +0.46 S | +0.59 S |
| tt | 27 | 1.20 | +0.00 S | +0.00 S | +0.00 S |
| tt | 27 | 1.32 | -0.28 S | -0.79 S | -0.90 D |
| tt | 125 | 1.08 | -1.36 S | -4.93 S | -0.31 S |
| tt | 125 | 1.20 | +0.28 S | -2.03 S | -0.99 S |
| tt | 125 | 1.32 | +0.08 S | -2.54 D | -1.77 S |
| ss | -40 | 1.08 | -0.11 S | +1.11 S | +0.95 S |
| ss | -40 | 1.20 | n/a (3) | n/a (4) | n/a (5) |
| ss | -40 | 1.32 | n/a (6) | +0.10 D | n/a (7) |
| ss | 27 | 1.08 | -0.06 S | +0.39 S | +0.55 S |
| ss | 27 | 1.20 | +0.00 S | +0.00 S | +0.00 S |
| ss | 27 | 1.32 | -0.07 S | -0.72 S | -0.81 S |
| ss | 125 | 1.08 | -1.76 S | -6.66 S | -1.34 S |
| ss | 125 | 1.20 | -0.20 S | -2.91 S | -1.90 S |
| ss | 125 | 1.32 | -0.33 S | -3.37 S | -2.65 S |
| ff | -40 | 1.08 | n/a (8) | +0.80 S | n/a (9) |
| ff | -40 | 1.20 | -0.16 S | +0.54 D | +0.28 D |
| ff | -40 | 1.32 | n/a (6) | +0.06 D | -0.26 D |
| ff | 27 | 1.08 | +0.18 S | +0.53 S | +0.65 S |
| ff | 27 | 1.20 | +0.00 S | +0.00 S | +0.00 S |
| ff | 27 | 1.32 | -0.38 S | -0.73 S | -0.84 S |
| ff | 125 | 1.08 | +0.21 S | -1.93 S | +1.92 S |
| ff | 125 | 1.20 | +2.45 S | +0.20 S | +1.25 S |
| ff | 125 | 1.32 | +2.33 S | -0.34 S | +0.54 S |

- first cut: 21 of 27 points, -1.76 to +2.45 K, 0 outside +/-3 K.
- second cut as merged: 26 of 27 points, -6.66 to +1.11 K, 3 outside +/-3 K.
- resized buffer: 24 of 27 points, -2.65 to +1.92 K, 0 outside +/-3 K.

## Supply current, reference + core + buffers (`tt`, 1.20 V)

| T (C) | second cut as merged (uA) | resized buffer (uA) | earlier record (uA) | proposed row 6, whole macro (uA) |
|---|---|---|---|---|
| 25 | n/a (10) | 10.98 D | n/a | 10 |
| 27 | 11.01 S | 11.00 S | 11.0 | 10 |
| 125 | 12.05 S | 12.05 S | 12.0 | 10 |

**The subtotal alone exceeds the budget: a miss.** With the reset path (6.35 uA) and the oscillator budget (1.0 uA) the estimate at 25 C is 18.33 uA, not a measurement.

## 5 mV offset control (`tt`, 1.20 V, resized buffer)

Predicted value and tolerance are in `2026-12-29-buffer-resize-predictions.md`, committed before the runs. Induced = error with the offset (own 27 C trim) minus error without it, same clock state.

| T (C) | predicted (K) | tolerance (K) | chop off: no offset E | chop off: offset E | chop off: induced (K) | within | chop on: remaining (K) |
|---|---|---|---|---|---|---|---|
| -40 | +5.62 | +/-0.5 | +0.38 S | +5.91 S | +5.53 S | yes | n/a |
| 125 | -8.22 | +/-0.5 | -0.73 S | -9.03 D | -8.30 D | yes | +0.12 S |

## Start-up at -40 C / 1.08 V (`tt`, reference in the deck, resized buffer)

Active: |I_E(Q1)| >= 0.2 uA and |V(a) - V(b)| <= 5 mV in the final window.

| waveform | result | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | solver attempt |
|---|---|---|---|---|---|
| fast10us | active | S | 0.411 | -0.91 | 0 |
| slow100ms | **inactive** | S | 5.922 | -173.09 | 0 |
| brownout | active | D | 0.411 | -0.90 | 1 |

Brown-out: I_E(Q1) before the dip 0.411 uA, at the 0.30 V bottom 0.000 uA.


## Slow ramp at -40 C / 1.08 V on each solver setting that finished

| netlist | solver attempt | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | pt (V) |
|---|---|---|---|---|---|
| resized buffer | 0 | S | 5.922 | -173.09 | 1.070 |
| resized buffer | 1 | D | 5.922 | -173.09 | 1.070 |
| resized buffer | 3 | S | 5.922 | -173.09 | 1.070 |
| second cut as merged | 1 | D | 5.922 | -173.09 | 1.070 |

## Notes on missing values

1. attempt status `error`, timestep too small at 5.77e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
2. attempt status `error`, timestep too small at 0.00029 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
3. attempt status `error`, timestep too small at 6.37e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
4. attempt status `error`, timestep too small at 6.03e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
5. attempt status `error`, timestep too small at 0.00198 s, trouble with xref.xq1:npn13g2_nx_vbic-instance q.xref.xq1.qnpn13g2
6. attempt status `error`, timestep too small at 0.00017 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
7. attempt status `error`, timestep too small at 8.41e-06 s, trouble with xref.xq1:npn13g2_nx_vbic-instance q.xref.xq1.qnpn13g2
8. attempt status `error`, timestep too small at 5.45e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
9. attempt status `error`, timestep too small at 5.76e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa
10. attempt status `error`, timestep too small at 0.00023 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa

## Units that did not finish

12 of 105 units have no result. A unit that stopped is not a measured failure and is not a pass. Each is listed with the attempt status and solver diagnostic where one was recorded. An output is used as described under the netlist table.

- **attempt status `error`, timestep too small at 0.00017 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (2): `fc_fast10us_ff_m40_132`, `fc_fast10us_ss_m40_132`
- **attempt status `error`, timestep too small at 0.00198 s, trouble with xref.xq1:npn13g2_nx_vbic-instance q.xref.xq1.qnpn13g2** (1): `full_fast10us_ss_m40_120`
- **attempt status `error`, timestep too small at 8.41e-06 s, trouble with xref.xq1:npn13g2_nx_vbic-instance q.xref.xq1.qnpn13g2** (1): `full_fast10us_ss_m40_132`
- **attempt status `error`, timestep too small at 5.76e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `full_fast10us_ff_m40_108`
- **attempt status `error`, timestep too small at 6.03e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `sc_fast10us_ss_m40_120`
- **attempt status `error`, timestep too small at 5.77e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_fast10us_tt_m40_120`
- **attempt status `error`, timestep too small at 0.00029 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_fast10us_tt_m40_132`
- **attempt status `error`, timestep too small at 6.37e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_fast10us_ss_m40_120`
- **attempt status `error`, timestep too small at 5.45e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_fast10us_ff_m40_108`
- **attempt status `error`, timestep too small at 0.000155 s, trouble with xref.xq1:npn13g2_nx_vbic-instance q.xref.xq1.qnpn13g2** (1): `on_vos5_ctrl_tt_m40_120`
- **attempt status `error`, timestep too small at 0.00023 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `sc_fast10us_tt_25_120`

The grid was submitted at solver attempts 0 and 1. A resubmission of the unfinished units at attempts 2 and 4 was refused `batch_no_capacity`; only the single units named at the top were then run. Earlier submissions of this campaign that the fleet refused or did not launch are archived as `2026-12-29-buffer-resize/submissions-*.report.json.gz`.

Raw ngspice output is in `2026-12-29-buffer-resize/stdout.json.gz`; the decks behind accepted results are in `2026-12-29-buffer-resize/selected.json.gz`.
