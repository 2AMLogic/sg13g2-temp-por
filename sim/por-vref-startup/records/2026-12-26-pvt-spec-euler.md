# Record 2026-12-26-pvt-spec-euler: por_vref startup and DC characterization

Characterization against **proposed** spec rows; no pass/fail verdict.
Schematic-level, typical mismatch (none sampled), no layout parasitics.

- DUT netlist: `design/por_vref.spice`, sha256 `07bd87b0d88156d916cfb4cd5845b80a5695ec38739330d02a0094300b492071`
- Corner set: `spec` (the spec section 4 nine corners); temperatures [-40, 27, 125] C
- Simulator: ngspice, `klt sim` deck-list request, backend `batch` (one deck per unit)
- Initial transient solver setting: `.options cshunt=1e-14` (10 fF from each node to ground). The DC sweep decks carry none.
- Fleet job `klt-sim-ac046e0a183d` on `c6i.4xlarge` (on-demand), worker pool 2, job state `failed` after 226 s
- Retry 1: Fleet job `klt-sim-e785ef447472` on `c6i.4xlarge` (on-demand), worker pool 2, job state `failed` after 22 s
- Retry 2: Fleet job `klt-sim-a0dff0bec3a0` on `c6i.4xlarge` (on-demand), worker pool 2, job state `failed` after 41 s
- Retry 3: Fleet job `klt-sim-5c8f88c51a69` on `c6i.4xlarge` (on-demand), worker pool 2, job state `done` after 780 s
- Continued from record `2026-12-26-pvt-spec-cshunt`: its reports are this campaign's earlier attempts (`run.py resume`)
- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` or forced bias. Ramps: 0 V to 1.08 / 1.20 / 1.32 V in 100 ms (then held 100 ms) and in 10 us (then held 90 us).

## Criteria

- **Active current**: Q1 collector current >= 0.2 uA.
- **Nominal reference**: the DC `v(vref)` at VDD = 1.2 V, same corner and temperature.
- **DC sweep tolerance**: +/-2% of that nominal.
- **Started**: at the end of the hold, active current AND `v(vref)` within +/-2% of the DC value at the same supply.

## Startup, full circuit with the schematic Q3 model

- `slow100ms`: **81 of 81** points started.
- `fast10us`: **81 of 81** points started.

Ranges over the units that ran:

| ramp | T (C) | I_C(Q1) end (uA) | vref end (V) | vref peak (V) | supply at activation (V) | IDD end (uA) |
|---|---|---|---|---|---|---|
| slow100ms | -40 | 0.392 to 0.480 | 0.485 to 0.494 | 0.690 to 0.858 | 0.738 to 0.783 | 5.836 to 7.235 |
| slow100ms | 27 | 0.506 to 0.619 | 0.495 to 0.503 | 0.554 to 0.773 | 0.640 to 0.686 | 5.846 to 7.230 |
| slow100ms | 125 | 0.680 to 0.828 | 0.514 to 0.532 | 0.556 to 0.665 | 0.481 to 0.521 | 6.001 to 7.393 |
| fast10us | -40 | 0.392 to 0.480 | 0.485 to 0.494 | 0.820 to 0.927 | 0.722 to 0.733 | 5.836 to 7.235 |
| fast10us | 27 | 0.506 to 0.619 | 0.495 to 0.503 | 0.719 to 0.843 | 0.623 to 0.637 | 5.846 to 7.230 |
| fast10us | 125 | 0.680 to 0.828 | 0.514 to 0.532 | 0.580 to 0.715 | 0.473 to 0.494 | 6.001 to 7.393 |

At -40 C, per corner: I_C(Q1) at the end of the hold in uA, at VDD 1.08 / 1.2 / 1.32 V. `not started` marks a point that missed the startup criterion, and `undetermined` one that lacks an input to it. `n/a` marks a point with no result.

| corner | slow100ms | fast10us |
|---|---|---|
| tt | 0.432 / 0.432 / 0.432 | 0.432 / 0.432 / 0.432 |
| ss | 0.431 / 0.431 / 0.431 | 0.431 / 0.431 / 0.431 |
| ff | 0.433 / 0.433 / 0.432 | 0.433 / 0.433 / 0.432 |
| sf | 0.431 / 0.431 / 0.431 | 0.431 / 0.431 / 0.431 |
| fs | 0.433 / 0.433 / 0.432 | 0.433 / 0.433 / 0.432 |
| res_bcs | 0.480 / 0.480 / 0.480 | 0.480 / 0.480 / 0.480 |
| res_wcs | 0.393 / 0.393 / 0.392 | 0.393 / 0.393 / 0.392 |
| hbt_bcs | 0.432 / 0.432 / 0.432 | 0.432 / 0.432 / 0.432 |
| hbt_wcs | 0.432 / 0.431 / 0.431 | 0.432 / 0.431 / 0.431 |

`vref peak` is the largest value during the ramp and hold: the startup switch pulls the mirror gate low, so the output overshoots before the amplifier takes over.

## Negative controls (same discharged start)

`nostartup` removes `Q3`, `MSP1`, `MSP2`, `MSPD1`, `MSPD2`, `MSPD3`, `MSPD4`, `MSPD5`, `MSPD6`, `MSIP`, `MSIN`, `MSUSW`. `disabled` keeps every device and adds 1 ohm from the mirror gate `vg` to `vdd` (the startup switch then drives that short, so IDD is large).

| variant | ramp | points | points active | points started | startup undetermined | max I_C(Q1) end (uA) | max vref end (V) |
|---|---|---|---|---|---|---|---|
| nostartup | slow100ms | 81 | 29 | 26 | 0 | 0.819204 | 0.5192 |
| nostartup | fast10us | 81 | 3 | 0 | 0 | 0.739415 | 0.5153 |
| disabled | slow100ms | 81 | 0 | 0 | 0 | 0.000000 | 0.0034 |
| disabled | fast10us | 81 | 0 | 0 | 0 | 0.000000 | 0.0034 |

## DC: reference against supply and temperature

DC sweep 1.32 V down to 0.6 V in 5 mV steps. This is a continuation from a biased point, so it shows where an already-started reference holds, not whether it starts.

| corner | T (C) | vref 0.92 V | vref 1.08 V | vref 1.2 V (nominal) | vref 1.32 V | lowest VDD in tolerance (V) |
|---|---|---|---|---|---|---|
| tt | -40 | 0.4987 | 0.4907 | 0.4887 | 0.4874 | 0.925 |
| tt | 27 | 0.5012 | 0.4990 | 0.4982 | 0.4975 | 0.855 |
| tt | 125 | 0.5188 | 0.5190 | 0.5190 | 0.5191 | 0.750 |
| ss | -40 | 0.4973 | 0.4903 | 0.4883 | 0.4871 | 0.915 |
| ss | 27 | 0.5005 | 0.4984 | 0.4976 | 0.4971 | 0.845 |
| ss | 125 | 0.5147 | 0.5146 | 0.5145 | 0.5145 | 0.740 |
| ff | -40 | 0.4986 | 0.4910 | 0.4890 | 0.4876 | 0.920 |
| ff | 27 | 0.5018 | 0.4997 | 0.4988 | 0.4981 | 0.855 |
| ff | 125 | 0.5297 | 0.5306 | 0.5312 | 0.5318 | 0.750 |
| sf | -40 | 0.4959 | 0.4904 | 0.4884 | 0.4871 | 0.895 |
| sf | 27 | 0.5005 | 0.4986 | 0.4978 | 0.4972 | 0.815 |
| sf | 125 | 0.5161 | 0.5161 | 0.5161 | 0.5161 | 0.695 |
| fs | -40 | 0.5280 | 0.4910 | 0.4890 | 0.4876 | 0.960 |
| fs | 27 | 0.5040 | 0.4995 | 0.4986 | 0.4979 | 0.900 |
| fs | 125 | 0.5229 | 0.5232 | 0.5234 | 0.5237 | 0.800 |
| res_bcs | -40 | 0.5007 | 0.4919 | 0.4898 | 0.4885 | 0.930 |
| res_bcs | 27 | 0.5026 | 0.5003 | 0.4994 | 0.4988 | 0.860 |
| res_bcs | 125 | 0.5200 | 0.5201 | 0.5201 | 0.5202 | 0.755 |
| res_wcs | -40 | 0.4970 | 0.4896 | 0.4877 | 0.4864 | 0.920 |
| res_wcs | 27 | 0.4999 | 0.4979 | 0.4970 | 0.4964 | 0.850 |
| res_wcs | 125 | 0.5178 | 0.5180 | 0.5181 | 0.5182 | 0.745 |
| hbt_bcs | -40 | 0.4957 | 0.4885 | 0.4866 | 0.4853 | 0.920 |
| hbt_bcs | 27 | 0.4983 | 0.4963 | 0.4955 | 0.4949 | 0.850 |
| hbt_bcs | 125 | 0.5153 | 0.5155 | 0.5156 | 0.5157 | 0.740 |
| hbt_wcs | -40 | 0.5030 | 0.4936 | 0.4915 | 0.4901 | 0.930 |
| hbt_wcs | 27 | 0.5049 | 0.5025 | 0.5016 | 0.5009 | 0.865 |
| hbt_wcs | 125 | 0.5233 | 0.5234 | 0.5234 | 0.5234 | 0.765 |

## VBE and junction current at +125 C

Model card validity floor: VBE = 0.65 V. **A value marked EXTRAPOLATION lies below it, and every result that depends on that junction at that corner is an extrapolation of the model.** The decks request junction samples at 100 ms, the end of the 100 ms ramp to 1.20 V. The end-of-hold measurements use 199.8 ms.

| corner | VBE Q1 (V) | I_C Q1 (uA) | VBE Q2 (V) | I_C Q2 (uA) |
|---|---|---|---|---|
| tt | 0.512 EXTRAPOLATION | 0.747 | 0.437 EXTRAPOLATION | 0.746 |
| ss | 0.511 EXTRAPOLATION | 0.736 | 0.437 EXTRAPOLATION | 0.737 |
| ff | 0.513 EXTRAPOLATION | 0.776 | 0.439 EXTRAPOLATION | 0.773 |
| sf | 0.511 EXTRAPOLATION | 0.740 | 0.437 EXTRAPOLATION | 0.740 |
| fs | 0.512 EXTRAPOLATION | 0.757 | 0.438 EXTRAPOLATION | 0.756 |
| res_bcs | 0.515 EXTRAPOLATION | 0.828 | 0.441 EXTRAPOLATION | 0.828 |
| res_wcs | 0.508 EXTRAPOLATION | 0.680 | 0.434 EXTRAPOLATION | 0.679 |
| hbt_bcs | 0.504 EXTRAPOLATION | 0.748 | 0.429 EXTRAPOLATION | 0.747 |
| hbt_wcs | 0.522 EXTRAPOLATION | 0.744 | 0.448 EXTRAPOLATION | 0.744 |

## Supersedes `2026-12-26-pvt-spec-cshunt`

This record updates `2026-12-26-pvt-spec-cshunt` where the schematic model yielded measurements. The initial transient decks use `.options cshunt=1e-14` and request junction samples at ramp end.

Both records share one set of runs at the units they both measured, so the tables below show no difference there.

The earlier campaign recorded 9 aborted units.

- **Schematic-model results (9)** `full_slow100ms_ff_27_108`, `full_slow100ms_ff_27_120`, `full_slow100ms_ff_27_132`, `full_slow100ms_ff_m40_120`, `full_slow100ms_ff_m40_132`, `full_slow100ms_fs_m40_108`, `full_slow100ms_fs_m40_120`, `full_slow100ms_sf_m40_132`, `nostartup_slow100ms_ff_27_132`.

The tables give the largest measured differences from `2026-12-26-pvt-spec-cshunt` over matching schematic-model points. They exclude Q3 model variants.

**Full circuit, `slow100ms`** (72 units in both):

| measurement | units | largest absolute difference | largest relative difference |
|---|---|---|---|
| `ic1_end` | 72 | 0 | 0 % |
| `ic1_peak` | 72 | 0 | 0 % |
| `ic1_ramp` | 72 | 0 | 0 % |
| `ic2_end` | 72 | 0 | 0 % |
| `ic2_ramp` | 72 | 0 | 0 % |
| `idd_end` | 72 | 0 | 0 % |
| `t_active` | 72 | 0 | 0 % |
| `vbe_q1` | 72 | 0 | 0 % |
| `vbe_q1_ramp` | 72 | 0 | 0 % |
| `vbe_q2` | 72 | 0 | 0 % |
| `vbe_q2_ramp` | 72 | 0 | 0 % |
| `vg_end` | 72 | 0 | 0 % |
| `vref_end` | 72 | 0 | 0 % |
| `vref_peak` | 72 | 0 | 0 % |

**Full circuit, `fast10us`** (81 units in both):

| measurement | units | largest absolute difference | largest relative difference |
|---|---|---|---|
| `ic1_end` | 81 | 0 | 0 % |
| `ic1_peak` | 81 | 0 | 0 % |
| `ic1_ramp` | 81 | 0 | 0 % |
| `ic2_end` | 81 | 0 | 0 % |
| `ic2_ramp` | 81 | 0 | 0 % |
| `idd_end` | 81 | 0 | 0 % |
| `t_active` | 81 | 0 | 0 % |
| `vbe_q1` | 81 | 0 | 0 % |
| `vbe_q1_ramp` | 81 | 0 | 0 % |
| `vbe_q2` | 81 | 0 | 0 % |
| `vbe_q2_ramp` | 81 | 0 | 0 % |
| `vg_end` | 81 | 0 | 0 % |
| `vref_end` | 81 | 0 | 0 % |
| `vref_peak` | 81 | 0 | 0 % |

**DC sweep and negative controls** (350 units in both):

| measurement | units | largest absolute difference | largest relative difference |
|---|---|---|---|
| `ic1_120` | 27 | 0 | 0 % |
| `ic1_end` | 323 | 0 | 0 % |
| `ic1_peak` | 323 | 0 | 0 % |
| `ic1_ramp` | 323 | 0 | 0 % |
| `ic2_end` | 323 | 0 | 0 % |
| `ic2_ramp` | 323 | 0 | 0 % |
| `idd_120` | 27 | 0 | 0 % |
| `idd_end` | 323 | 0 | 0 % |
| `vbe_q1` | 323 | 0 | 0 % |
| `vbe_q1_ramp` | 323 | 0 | 0 % |
| `vbe_q2` | 323 | 0 | 0 % |
| `vbe_q2_ramp` | 323 | 0 | 0 % |
| `vdd_out_max` | 27 | 0 | 0 % |
| `vg_end` | 323 | 0 | 0 % |
| `vref_108` | 27 | 0 | 0 % |
| `vref_120` | 27 | 0 | 0 % |
| `vref_132` | 27 | 0 | 0 % |
| `vref_92` | 27 | 0 | 0 % |
| `vref_end` | 323 | 0 | 0 % |
| `vref_peak` | 323 | 0 | 0 % |

## Points `2026-12-26-pvt-spec-cshunt` left without a schematic-model result

End of the hold, from zero initial conditions with the schematic devices. `DC` is the full circuit's reference at the same corner, temperature and supply. A point this record did not measure keeps no verdict.

| unit | attempt | I_C(Q1) end (uA) | VREF end (V) | DC VREF (V) | startup |
|---|---|---|---|---|---|
| `full_slow100ms_ff_27_108` | 3 | 0.558 | 0.4997 | 0.4997 | started |
| `full_slow100ms_ff_27_120` | 3 | 0.558 | 0.4988 | 0.4988 | started |
| `full_slow100ms_ff_27_132` | 3 | 0.558 | 0.4981 | 0.4981 | started |
| `full_slow100ms_ff_m40_108` | 3 | 0.433 | 0.4910 | 0.4910 | started |
| `full_slow100ms_ff_m40_120` | 3 | 0.433 | 0.4890 | 0.4890 | started |
| `full_slow100ms_ff_m40_132` | 3 | 0.432 | 0.4876 | 0.4876 | started |
| `full_slow100ms_fs_m40_108` | 3 | 0.433 | 0.4910 | 0.4910 | started |
| `full_slow100ms_fs_m40_120` | 3 | 0.433 | 0.4890 | 0.4890 | started |
| `full_slow100ms_sf_m40_132` | 3 | 0.431 | 0.4871 | 0.4871 | started |
| `nostartup_slow100ms_ff_27_132` | 3 | 0.558 | 0.4979 | 0.4981 | started |

`2026-12-26-pvt-spec-cshunt` measured `full_slow100ms_ff_m40_108` only with Q3 self-heating off; any value here is from the schematic model.

## Schematic-model grid coverage

| variant | bench | units | units with a value missing |
|---|---|---|---|
| full | slow100ms | 81 | 0 |
| full | fast10us | 81 | 0 |
| nostartup | slow100ms | 81 | 0 |
| nostartup | fast10us | 81 | 0 |
| disabled | slow100ms | 81 | 0 |
| disabled | fast10us | 81 | 0 |
| full | dc | 27 | 0 |

## Solver attempts

A unit that did not finish was rerun at the next setting and is read from the first attempt at which it passed with the schematic model:

- Attempt 1: no `.options` line
- Attempt 2: no `.options` line and Q3 simulated without self-heating (`selft=0`)
- Attempt 3: `.options cshunt=1e-14 maxord=1`, the largest step cut to 1u on the 100 ms ramp and 2.5n on the 10 us one

13 of the 13 rerun units finished at a later attempt, so they ran with a different setting from the rest of the grid: `full_slow100ms_ff_125_108` (attempt 1), `full_slow100ms_ff_125_120` (attempt 1), `full_slow100ms_ff_27_108` (attempt 3), `full_slow100ms_ff_27_120` (attempt 3), `full_slow100ms_ff_27_132` (attempt 3), `full_slow100ms_ff_m40_108` (attempt 3), `full_slow100ms_ff_m40_120` (attempt 3), `full_slow100ms_ff_m40_132` (attempt 3), `full_slow100ms_fs_m40_108` (attempt 3), `full_slow100ms_fs_m40_120` (attempt 3), `full_slow100ms_fs_m40_132` (attempt 1), `full_slow100ms_sf_m40_132` (attempt 3), `nostartup_slow100ms_ff_27_132` (attempt 3). The other 0 finished at no attempt; they are listed under "Ran without finishing" with the engine line of each attempt.


## Units measured again at a later solver setting

A later attempt ran these units again although they already had a result, to show what the setting changes. The tables above keep each unit's first result. A difference below is the later measurement minus the first one.

- Attempt 3, `.options cshunt=1e-14 maxord=1`, the largest step cut to 1u on the 100 ms ramp and 2.5n on the 10 us one: 45 units ran again.

**Full circuit, `slow100ms`** (45 units measured again):

| measurement | units | largest absolute difference | largest relative difference |
|---|---|---|---|
| `ic1_end` | 45 | 4.22e-14 | 7.59e-06 % |
| `ic1_peak` | 45 | 1.2e-10 | 0.0162 % |
| `ic1_ramp` | 45 | 1.39e-11 | 0.00321 % |
| `ic2_end` | 45 | 3.82e-14 | 6.87e-06 % |
| `ic2_ramp` | 45 | 4.27e-12 | 0.00099 % |
| `idd_end` | 45 | 2.7e-13 | 4.19e-06 % |
| `t_active` | 45 | 3.66e-07 | 0.000616 % |
| `vbe_q1` | 45 | 2.01e-09 | 3.06e-07 % |
| `vbe_q1_ramp` | 45 | 6.53e-07 | 8.83e-05 % |
| `vbe_q2` | 45 | 1.82e-09 | 3.02e-07 % |
| `vbe_q2_ramp` | 45 | 2.01e-07 | 2.89e-05 % |
| `vg_end` | 45 | 1.6e-09 | 2.27e-07 % |
| `vref_end` | 45 | 1.75e-08 | 3.48e-06 % |
| `vref_peak` | 45 | 2.07e-05 | 0.00299 % |

## Failed attempts of units that later passed

- `full_slow100ms_ff_125_108`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.0633075, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_125_120`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.05697, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_27_108`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.07339, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.0734075, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.0734075, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_27_120`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.0660675, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.0660675, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.0660765, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_27_132`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.06005, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.06005, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.06005, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_m40_108`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.0806375, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.08063, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_m40_120`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725823, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725823, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.0725814, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_m40_132`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.06597, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.06597, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.0659823, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_fs_m40_108`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.08329, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.08329, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.08329, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_fs_m40_120`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.07499, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.07499, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.07499, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_fs_m40_132`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.06815, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_sf_m40_132`
  - attempt 0, schematic Q3 model: Timestep too small; time = 0.05511, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, schematic Q3 model: Timestep too small; time = 0.05507, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, Q3 `selft=0` model variant: Timestep too small; time = 0.05507, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_slow100ms_ff_27_132`
  - attempt 0, no Q3 in this variant: Timestep too small; time = 0.0928475, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 1, no Q3 in this variant: Timestep too small; time = 0.09297, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
  - attempt 2, no Q3 in this variant: Timestep too small; time = 0.09297, timestep = 2.5e-17: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first

No unit is graded. Raw per-unit ngspice output is in `2026-12-26-pvt-spec-euler/stdout.json.gz`, its stderr in `2026-12-26-pvt-spec-euler/stderr.json.gz`, the stderr of failed attempts in `2026-12-26-pvt-spec-euler/stderr-failed.json.gz`, and the `klt sim` reports (deck hashes, job id) in `2026-12-26-pvt-spec-euler/report*.json.gz`. Decks are regenerated from `run.py`.
