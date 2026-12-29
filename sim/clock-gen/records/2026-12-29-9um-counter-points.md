# Resized clock generator at selected hot and typical points

Generator netlist SHA-256 `7d50aeb8b729d33fe0c411dfd72606c22ac9e0f279de3033f877a9c71edc8268`. Local ngspice 47, IHP SG13G2 v0.3.0 (`5cccb161f7492697cfa52eb14dc03beb00bdca9e`), OpenVAF-Reloaded v24.0.1mob. The loaded design, supply waveforms, solver options and thresholds are those in `run.py`. Mismatch was not sampled. All measurements are schematic-level.

The previous grid measured the same switch-gate load (SHA-256 `6b2adaa51346d2d81ab4e6bdf3fe9ef88d34e4ab50c76d4a759eedebf7b98fde`). The nominal global 10 fF shunt is included in these transients.

The Spot client stopped before uploading a deck because this session lacked the `batch-runner-submit` profile. The tables cover local attempts at the six hot supply/corner combinations per waveform and the typical reference. The 99-point comparison remains open.

## Counting and phase handovers

Counting covers complete chop periods in every steady window. The 20 ns grid deck forces fine samples in the last 20 µs of each 200 µs window. Overlap and dead time below are the worst resolved-handover or observed durations across those windows. A timing miss can accompany a counting pass. Coarser samples earlier in the window can hide a short violation. The limits are 1 ns overlap and 5 ns dead time.

| wave | corner / °C / V | reached stop | counting | ring (kHz) | chop (kHz) | I_gen (µA) | overlap (ns) | dead (ns) |
|---|---|---|---|---:|---:|---:|---:|---:|
| brownout | bcs / 125 / 1.08 | unfinished | — | — | — | — | — | — |
| brownout | bcs / 125 / 1.20 | unfinished | — | — | — | — | — | — |
| brownout | bcs / 125 / 1.32 | unfinished | — | — | — | — | — | — |
| brownout | ff / 125 / 1.08 | unfinished | — | — | — | — | — | — |
| brownout | ff / 125 / 1.20 | unfinished | — | — | — | — | — | — |
| brownout | ff / 125 / 1.32 | unfinished | — | — | — | — | — | — |
| brownout | tt / 27 / 1.20 | unfinished | — | — | — | — | — | — |
| fast10us | bcs / 125 / 1.08 | yes | yes | 321.34 | 160.66 | 6.233 | 0.000 | 11.758 |
| fast10us | bcs / 125 / 1.20 | unfinished | — | — | — | — | — | — |
| fast10us | bcs / 125 / 1.32 | unfinished | — | — | — | — | — | — |
| fast10us | ff / 125 / 1.08 | yes | yes | 298.67 | 149.34 | 6.216 | 0.000 | 12.655 |
| fast10us | ff / 125 / 1.20 | unfinished | — | — | — | — | — | — |
| fast10us | ff / 125 / 1.32 | unfinished | — | — | — | — | — | — |
| fast10us | tt / 27 / 1.20 | yes | yes | 380.74 | 190.41 | 1.157 | 0.000 | 7.566 |

Observed timing-limit misses on the 20 ns grid decks

- `fast10us_max_bcs_125_108` — dead_time 11.76 ns.
- `fast10us_max_ff_125_108` — dead_time 12.65 ns.
- `fast10us_max_tt_27_120` — dead_time 7.57 ns.

## Typical reference and coverage

- `fast10us` at tt / 27 °C / 1.20 V previously measured 380.78 kHz ring, 3.976 ns dead time, 0.000 ns overlap and 1.106 µA generator current. The revised generator measured 380.74 kHz, 7.566 ns, 0.000 ns and 1.157 µA respectively, 0.157 µA above the 1.0 µA budget.
- Local grid outcomes on `fast10us` total 4 including solver failures. The counting conditions were met at 3 of these points. Of the former 84/99 passes, 83 have no new conclusive grade. Previously passing points with a measured loss: none among the rerun points.
- `brownout` at tt / 27 °C / 1.20 V previously measured 380.78 kHz ring, 3.983 ns dead time, 0.000 ns overlap and 1.106 µA generator current. The revised grid attempt has no graded current.
- Local grid outcomes on `brownout` total 1 including solver failures. The counting conditions were met at 0 of these points. Of the former 77/99 passes, 77 have no new conclusive grade. Previously passing points with a measured loss: none among the rerun points.

The separate fast-ramp probe at ff / 125 °C / 1.20 V measured 335.05 kHz ring, 167.51 kHz chop, 10.007 ns dead time, 0.000 ns overlap and 6.741 µA generator current.

The separate fast-ramp probe at tt / 27 °C / 1.20 V measured 380.74 kHz ring, 190.41 kHz chop, 7.566 ns dead time, 0.000 ns overlap and 1.157 µA generator current. This exceeds the 1.0 µA nominal budget by 0.157 µA.

## Incomplete runs and counting failures

- `brownout_max_bcs_125_108` — interrupted for the session time budget, last ngspice progress 169.79 µs of 715.60 µs.
- `brownout_max_bcs_125_120` — interrupted for the session time budget, last ngspice progress 166.88 µs of 717.60 µs.
- `brownout_max_bcs_125_132` — did not finish: doAnalyses: TRAN:  Timestep too small; time = 1.75155e-05, timestep = 2.5e-20: trouble with node "xdut.ro2".
- `brownout_max_ff_125_108` — interrupted for the session time budget, last ngspice progress 294.42 µs of 715.60 µs.
- `brownout_max_ff_125_120` — interrupted for the session time budget, last ngspice progress 294.41 µs of 717.60 µs.
- `brownout_max_ff_125_132` — interrupted for the session time budget, last ngspice progress 129.24 µs of 719.60 µs.
- `brownout_max_tt_27_120` — interrupted for the session time budget, last ngspice progress 126.18 µs of 717.60 µs.
- `fast10us_max_bcs_125_120` — interrupted for the session time budget, last ngspice progress 291.62 µs of 310.00 µs.
- `fast10us_max_bcs_125_132` — did not finish: doAnalyses: TRAN:  Timestep too small; time = 1.75155e-05, timestep = 2.5e-20: trouble with node "xdut.ro2".
- `fast10us_max_ff_125_120` — interrupted for the session time budget, last ngspice progress 251.80 µs of 310.00 µs.
- `fast10us_max_ff_125_132` — interrupted for the session time budget, last ngspice progress 291.75 µs of 311.00 µs.
- `fullwindow_brownout_max_bcs_125_132` — interrupted for the session time budget, last ngspice progress 7.34 µs of 719.60 µs.
- `fullwindow_fast10us_max_bcs_125_132` — interrupted for the session time budget, last ngspice progress 8.61 µs of 311.00 µs.

Of 12 hot-corner whole-window decks, 3 were launched locally and 1 reached the stop time. All remaining whole-window limits are unverified.

## Hot-corner timing across each steady window

These supplementary runs use a 0.5 ns maximum step. The grid totals use the original 20 ns decks. Overlap and dead time are the larger of the resolved-handover and whole-window observations. The limits are 1 ns and 5 ns respectively.

| unit | counting | window | fully resolved | max gap (ns) | overlap (ns) | dead (ns) | timing misses | wall (s) | raw bytes |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| `fullwindow_fast10us_max_ff_125_120` | yes | steady | yes | 0.500 | 0.000 | 10.027 | dead_time | 1333.2 | 45513758 |


## Reproduction and artifacts

[Decks, simulator logs, per-window grades, raw digests and handover samples](2026-12-29-9um-counter-points/). The excerpts preserve the original samples around the worst resolved dead-time handover in each graded steady window. The JSON index gives their times, hashes and source waveform hashes. Elapsed times include local scheduling and CPU contention. Each archived deck runs with `ngspice -b <deck>` and `PDK_ROOT` pointing to the parent of the model install.

```sh
python3 sim/clock-gen/run.py local OUT fast10us_max_tt_27_120
python3 sim/clock-gen/run.py local OUT fullwindow_fast10us_max_ff_125_120
```

[Original 99-point grid](2026-12-29-grid-99pt.md) · [Six hold-node measurements](2026-12-29-9um-hold-nodes.md)
