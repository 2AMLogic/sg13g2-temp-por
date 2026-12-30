# Clock generator over the 99-point grid, 2026-12-30-9um-brownout-job1

> **Points meeting the counting conditions: `brownout` 22 of 99. No collected grades: `fast10us`, `slow100ms`.**

Schematic level, from a discharged rail (`uic`; no external clock, reset, `.ic`, `.nodeset` or forced bias), with the core's switch-gate load. **Mismatch was not sampled** and there are no layout parasitics. No spec row or bound is graded.

- Generator `design/clock_gen.spice` SHA-256 `7d50aeb8b729d33fe0c411dfd72606c22ac9e0f279de3033f877a9c71edc8268`.
- Core netlist `design/ptat_ctat_core.spice` SHA-256 (load sizes) `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba`.
- Switch-gate load SHA-256 `6b2adaa51346d2d81ab4e6bdf3fe9ef88d34e4ab50c76d4a759eedebf7b98fde`.
- Deck `.options` `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9`.

## Conditions, written down before the runs (`sim/clock-gen/run.py`)

- Corners tt, ss, ff, sf, fs, res_bcs, res_wcs, hbt_bcs, hbt_wcs, bcs, wcs x -40, 27, 125 C x 1.08, 1.20, 1.32 V = 99 points per waveform.
- Maximum step 20 ns only: **no half-step convergence run on the grid** (at `tt` the #88 record found dead time moving by more than its tolerance).
- Steady window 200 us (the #88 units used 1 ms).
- Logic thresholds scale with VDD/1.2. Ramps keep the 1.20 V slew rate (10 us x VDD/1.2). Brown-out: 100 ns fall to 0.30 V, 100 us there, return at 0.12 V/us, at every supply.
- Counting, startup and handover rules are those of record `2026-12-28-tt-three-waveforms`, unchanged, including the idle limits (two **nominal** periods) and overlap <= 1 ns, dead time <= 5 ns. Handovers are resolved at a 0.5 ns tick over the last 20 us of each window; `overlap` and `dead` are the worst of those and of what the whole window's samples show (a lower bound there).

The fine-tick stretch was not rescaled for slow corners; see the notes under each waveform.

## #89 range

`sim/temp-core/records/2026-12-28-tt-chop-sweep-pinned.md` drove the core at chop 100 to 400 kHz, `tt`, 1.20 V, -40/27/125 C, on the **first-cut** core netlist `0f9621e9...`. It is **not measured** on the netlist above, so lying inside that range does not show the current core works at that frequency.

## `fast10us`

Requested 99 of 99 points. No fleet unit returned.

## `brownout`

- Points: 99. With a result: 25. Reached the stop time: 25. **Met the counting conditions: 22.** Points with a timing-limit miss: 25.
- f_chop: 127.62 to 288.22 kHz. f_osc: 255.22 to 576.40 kHz.
- Startup after the rail (passing points): 4.70 to 18.19 us.
- I_gen over all finished points: 0.846 to 7.575 uA.
- **Current against the 1.0 uA budget** (27 C, 1.20 V, 3 of 11 corners measured): 1.151 to 1.173 uA; over at 3 (sf, fs, res_bcs).
- **Against the #89 range** (chop 100 to 400 kHz): 25 of 99 points are inside it, 0 outside, 74 have no frequency.
- Incomplete handover coverage accounts for 3 counting non-passes. The 20 us fine-sampled window did not resolve all three transitions at these frequencies (127.62 to 146.76 kHz). Of these points, 3 had observed dead time above 5 ns.
- Recovery after the dip: valid at 25 of 99 points, 0.08 to 16.92 us after VDD is back.

Points that are not a pass:

- `brownout_max_tt_m40_108`: requested, no fleet unit returned
- `brownout_max_tt_m40_120`: requested, no fleet unit returned
- `brownout_max_tt_m40_132`: requested, no fleet unit returned
- `brownout_max_tt_27_108`: requested, no fleet unit returned
- `brownout_max_tt_27_120`: requested, no fleet unit returned
- `brownout_max_tt_27_132`: requested, no fleet unit returned
- `brownout_max_tt_125_108`: requested, no fleet unit returned
- `brownout_max_tt_125_120`: requested, no fleet unit returned
- `brownout_max_tt_125_132`: requested, no fleet unit returned
- `brownout_max_ss_m40_108`: requested, no fleet unit returned
- `brownout_max_ss_m40_120`: requested, no fleet unit returned
- `brownout_max_ss_m40_132`: requested, no fleet unit returned
- `brownout_max_ss_27_108`: requested, no fleet unit returned
- `brownout_max_ss_27_120`: requested, no fleet unit returned
- `brownout_max_ss_27_132`: requested, no fleet unit returned
- `brownout_max_ss_125_108`: requested, no fleet unit returned
- `brownout_max_ss_125_120`: requested, no fleet unit returned
- `brownout_max_ss_125_132`: requested, no fleet unit returned
- `brownout_max_ff_m40_108`: requested, no fleet unit returned
- `brownout_max_ff_m40_120`: requested, no fleet unit returned
- `brownout_max_ff_m40_132`: requested, no fleet unit returned
- `brownout_max_ff_27_108`: requested, no fleet unit returned
- `brownout_max_ff_27_120`: requested, no fleet unit returned
- `brownout_max_ff_27_132`: requested, no fleet unit returned
- `brownout_max_ff_125_108`: requested, no fleet unit returned
- `brownout_max_sf_125_120`: no resolved handover for p3 -> p1; dead_time 7.90 ns
- `brownout_max_fs_125_108`: no resolved handover for p3 -> p1; dead_time 11.41 ns, dead_time 11.45 ns
- `brownout_max_fs_125_120`: no resolved handover for p3 -> p1; dead_time 9.17 ns, dead_time 9.19 ns
- `brownout_max_res_bcs_27_132`: requested, no fleet unit returned
- `brownout_max_res_bcs_125_108`: requested, no fleet unit returned
- `brownout_max_res_bcs_125_120`: requested, no fleet unit returned
- `brownout_max_res_bcs_125_132`: requested, no fleet unit returned
- `brownout_max_res_wcs_m40_108`: requested, no fleet unit returned
- `brownout_max_res_wcs_m40_120`: requested, no fleet unit returned
- `brownout_max_res_wcs_m40_132`: requested, no fleet unit returned
- `brownout_max_res_wcs_27_108`: requested, no fleet unit returned
- `brownout_max_res_wcs_27_120`: requested, no fleet unit returned
- `brownout_max_res_wcs_27_132`: requested, no fleet unit returned
- `brownout_max_res_wcs_125_108`: requested, no fleet unit returned
- `brownout_max_res_wcs_125_120`: requested, no fleet unit returned
- `brownout_max_res_wcs_125_132`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_m40_108`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_m40_120`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_m40_132`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_27_108`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_27_120`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_27_132`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_125_108`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_125_120`: requested, no fleet unit returned
- `brownout_max_hbt_bcs_125_132`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_m40_108`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_m40_120`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_m40_132`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_27_108`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_27_120`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_27_132`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_125_108`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_125_120`: requested, no fleet unit returned
- `brownout_max_hbt_wcs_125_132`: requested, no fleet unit returned
- `brownout_max_bcs_m40_108`: requested, no fleet unit returned
- `brownout_max_bcs_m40_120`: requested, no fleet unit returned
- `brownout_max_bcs_m40_132`: requested, no fleet unit returned
- `brownout_max_bcs_27_108`: requested, no fleet unit returned
- `brownout_max_bcs_27_120`: requested, no fleet unit returned
- `brownout_max_bcs_27_132`: requested, no fleet unit returned
- `brownout_max_bcs_125_108`: requested, no fleet unit returned
- `brownout_max_bcs_125_120`: requested, no fleet unit returned
- `brownout_max_bcs_125_132`: requested, no fleet unit returned
- `brownout_max_wcs_m40_108`: requested, no fleet unit returned
- `brownout_max_wcs_m40_120`: requested, no fleet unit returned
- `brownout_max_wcs_m40_132`: requested, no fleet unit returned
- `brownout_max_wcs_27_108`: requested, no fleet unit returned
- `brownout_max_wcs_27_120`: requested, no fleet unit returned
- `brownout_max_wcs_27_132`: requested, no fleet unit returned
- `brownout_max_wcs_125_108`: requested, no fleet unit returned
- `brownout_max_wcs_125_120`: requested, no fleet unit returned
- `brownout_max_wcs_125_132`: requested, no fleet unit returned

| corner | T (C) | VDD (V) | counting | f_osc (kHz) | f_chop (kHz) | startup (us) | recovery (us) | I_gen (uA) | overlap (ns) | dead (ns) | timing misses |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tt | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| tt | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| ss | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | 125 | 1.20 | yes | 335.04 | 167.50 | 6.25 | 7.12 | 6.731 | 0.00 | 10.01 | dead_time 10.00 ns, dead_time 10.01 ns |
| ff | 125 | 1.32 | yes | 369.48 | 184.79 | 4.70 | 14.22 | 7.575 | 0.00 | 8.42 | dead_time 8.41 ns, dead_time 8.42 ns |
| sf | -40 | 1.08 | yes | 399.60 | 199.84 | 11.30 | 10.66 | 0.971 | 0.00 | 7.98 | dead_time 7.97 ns, dead_time 7.98 ns |
| sf | -40 | 1.20 | yes | 466.62 | 233.32 | 8.74 | 2.64 | 1.318 | 0.00 | 6.58 | dead_time 6.58 ns |
| sf | -40 | 1.32 | yes | 528.92 | 264.45 | 6.76 | 1.00 | 1.729 | 0.00 | 5.64 | dead_time 5.64 ns |
| sf | 27 | 1.08 | yes | 327.12 | 163.55 | 14.13 | 5.56 | 0.846 | 0.00 | 8.80 | dead_time 8.79 ns, dead_time 8.80 ns |
| sf | 27 | 1.20 | yes | 379.20 | 189.58 | 11.24 | 3.87 | 1.151 | 0.00 | 7.33 | dead_time 7.32 ns, dead_time 7.33 ns |
| sf | 27 | 1.32 | yes | 427.96 | 214.00 | 9.01 | 2.26 | 1.518 | 0.00 | 6.31 | dead_time 6.31 ns |
| sf | 125 | 1.08 | yes | 257.59 | 128.80 | 18.19 | 16.92 | 0.926 | 0.00 | 9.43 | dead_time 9.42 ns, dead_time 9.43 ns |
| sf | 125 | 1.20 | **no** | 293.55 | 146.76 | 15.00 | 13.89 | 1.240 | 0.00 | 7.90 | dead_time 7.90 ns |
| sf | 125 | 1.32 | yes | 327.85 | 163.94 | 12.47 | 3.53 | 1.614 | 0.00 | 6.85 | dead_time 6.84 ns, dead_time 6.85 ns |
| fs | -40 | 1.08 | yes | 400.72 | 200.37 | 11.36 | 3.07 | 0.981 | 0.00 | 8.68 | dead_time 8.68 ns |
| fs | -40 | 1.20 | yes | 473.51 | 236.80 | 8.68 | 0.81 | 1.344 | 0.00 | 6.89 | dead_time 6.88 ns, dead_time 6.89 ns |
| fs | -40 | 1.32 | yes | 541.17 | 270.60 | 6.66 | 1.97 | 1.779 | 0.00 | 5.74 | dead_time 5.74 ns |
| fs | 27 | 1.08 | yes | 325.75 | 162.86 | 14.24 | 5.37 | 0.853 | 0.00 | 9.50 | dead_time 9.49 ns, dead_time 9.50 ns |
| fs | 27 | 1.20 | yes | 381.55 | 190.77 | 11.22 | 0.78 | 1.173 | 0.00 | 7.65 | dead_time 7.64 ns, dead_time 7.65 ns |
| fs | 27 | 1.32 | yes | 433.90 | 216.97 | 8.92 | 3.69 | 1.554 | 0.00 | 6.41 | dead_time 6.40 ns, dead_time 6.41 ns |
| fs | 125 | 1.08 | **no** | 255.22 | 127.62 | 18.43 | 7.69 | 1.051 | 0.00 | 11.45 | dead_time 11.41 ns, dead_time 11.45 ns |
| fs | 125 | 1.20 | **no** | 293.06 | 146.56 | 15.10 | 13.79 | 1.354 | 0.00 | 9.19 | dead_time 9.17 ns, dead_time 9.19 ns |
| fs | 125 | 1.32 | yes | 329.29 | 164.66 | 12.48 | 10.81 | 1.749 | 0.00 | 7.66 | dead_time 7.65 ns, dead_time 7.66 ns |
| res_bcs | -40 | 1.08 | yes | 431.93 | 215.96 | 10.33 | 3.40 | 0.986 | 0.00 | 7.92 | dead_time 7.92 ns |
| res_bcs | -40 | 1.20 | yes | 506.83 | 253.46 | 7.87 | 0.34 | 1.341 | 0.00 | 6.39 | dead_time 6.39 ns |
| res_bcs | -40 | 1.32 | yes | 576.40 | 288.22 | 5.97 | 0.08 | 1.767 | 0.00 | 5.41 | dead_time 5.41 ns |
| res_bcs | 27 | 1.08 | yes | 352.46 | 176.24 | 12.95 | 0.95 | 0.856 | 0.00 | 8.66 | dead_time 8.65 ns, dead_time 8.66 ns |
| res_bcs | 27 | 1.20 | yes | 410.29 | 205.19 | 10.19 | 2.85 | 1.170 | 0.00 | 7.10 | dead_time 7.09 ns, dead_time 7.10 ns |
| res_bcs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| res_wcs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_bcs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| hbt_wcs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| bcs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| wcs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |

## `slow100ms`

No grid units were requested.

In the separate `tt`, 27 C, 1.20 V record `2026-12-28-tt-three-waveforms`, the 100 ms transient aborted before reaching the rail at both steps: `Timestep too small` at 42.49 ms (100 ns step, node `xdut.ro2`) and at 50.80 ms (50 ns, node `xdut.oscb`).

## Runs

| submission | fleet job | returned | instance | runner klt | state |
|---|---|---|---|---|---|
| brownout-job0 | - | 0 | - | - | no fleet report |
| brownout-job1 | klt-sim-84a7513b8f11 | 25 | c7i.4xlarge | 0.10.9 | fleet report returned |
| brownout-job2 | - | 0 | - | - | no fleet report |
| brownout-job3 | - | 0 | - | - | no fleet report |
| fast10us-job0 | - | 0 | - | - | no fleet report |
| fast10us-job1 | - | 0 | - | - | no fleet report |
| fast10us-job2 | - | 0 | - | - | no fleet report |

## Reproducing

```sh
python3 sim/clock-gen/grid.py submit sim/clock-gen/_build/grid brownout
python3 sim/clock-gen/grid.py collect sim/clock-gen/_build/grid
```

Decks, logs, graded results and fleet reports are in [`2026-12-30-9um-brownout-job1/`](2026-12-30-9um-brownout-job1/).

## Counting against [`2026-12-29-grid-99pt`](2026-12-29-grid-99pt.md)

**`fast10us`** went from 84 of 99 to 0 of 99 meeting the counting conditions. Previously passing points without a new pass: 84.

- `fast10us_max_tt_m40_108`: no selected grade
- `fast10us_max_tt_m40_120`: no selected grade
- `fast10us_max_tt_m40_132`: no selected grade
- `fast10us_max_tt_27_108`: no selected grade
- `fast10us_max_tt_27_120`: no selected grade
- `fast10us_max_tt_27_132`: no selected grade
- `fast10us_max_tt_125_108`: no selected grade
- `fast10us_max_tt_125_120`: no selected grade
- `fast10us_max_tt_125_132`: no selected grade
- `fast10us_max_ss_m40_108`: no selected grade
- `fast10us_max_ss_m40_120`: no selected grade
- `fast10us_max_ss_m40_132`: no selected grade
- `fast10us_max_ss_27_120`: no selected grade
- `fast10us_max_ss_27_132`: no selected grade
- `fast10us_max_ss_125_132`: no selected grade
- `fast10us_max_ff_m40_108`: no selected grade
- `fast10us_max_ff_m40_120`: no selected grade
- `fast10us_max_ff_m40_132`: no selected grade
- `fast10us_max_ff_27_108`: no selected grade
- `fast10us_max_ff_27_120`: no selected grade
- `fast10us_max_ff_27_132`: no selected grade
- `fast10us_max_sf_m40_108`: no selected grade
- `fast10us_max_sf_m40_120`: no selected grade
- `fast10us_max_sf_m40_132`: no selected grade
- `fast10us_max_sf_27_108`: no selected grade
- `fast10us_max_sf_27_120`: no selected grade
- `fast10us_max_sf_27_132`: no selected grade
- `fast10us_max_sf_125_108`: no selected grade
- `fast10us_max_sf_125_120`: no selected grade
- `fast10us_max_sf_125_132`: no selected grade
- `fast10us_max_fs_m40_108`: no selected grade
- `fast10us_max_fs_m40_120`: no selected grade
- `fast10us_max_fs_m40_132`: no selected grade
- `fast10us_max_fs_27_108`: no selected grade
- `fast10us_max_fs_27_120`: no selected grade
- `fast10us_max_fs_27_132`: no selected grade
- `fast10us_max_fs_125_120`: no selected grade
- `fast10us_max_fs_125_132`: no selected grade
- `fast10us_max_res_bcs_m40_108`: no selected grade
- `fast10us_max_res_bcs_m40_120`: no selected grade
- `fast10us_max_res_bcs_m40_132`: no selected grade
- `fast10us_max_res_bcs_27_108`: no selected grade
- `fast10us_max_res_bcs_27_120`: no selected grade
- `fast10us_max_res_bcs_27_132`: no selected grade
- `fast10us_max_res_bcs_125_108`: no selected grade
- `fast10us_max_res_bcs_125_120`: no selected grade
- `fast10us_max_res_bcs_125_132`: no selected grade
- `fast10us_max_res_wcs_m40_108`: no selected grade
- `fast10us_max_res_wcs_m40_120`: no selected grade
- `fast10us_max_res_wcs_m40_132`: no selected grade
- `fast10us_max_res_wcs_27_108`: no selected grade
- `fast10us_max_res_wcs_27_120`: no selected grade
- `fast10us_max_res_wcs_27_132`: no selected grade
- `fast10us_max_res_wcs_125_132`: no selected grade
- `fast10us_max_hbt_bcs_m40_108`: no selected grade
- `fast10us_max_hbt_bcs_m40_120`: no selected grade
- `fast10us_max_hbt_bcs_m40_132`: no selected grade
- `fast10us_max_hbt_bcs_27_108`: no selected grade
- `fast10us_max_hbt_bcs_27_120`: no selected grade
- `fast10us_max_hbt_bcs_27_132`: no selected grade
- `fast10us_max_hbt_bcs_125_108`: no selected grade
- `fast10us_max_hbt_bcs_125_120`: no selected grade
- `fast10us_max_hbt_bcs_125_132`: no selected grade
- `fast10us_max_hbt_wcs_m40_108`: no selected grade
- `fast10us_max_hbt_wcs_m40_120`: no selected grade
- `fast10us_max_hbt_wcs_m40_132`: no selected grade
- `fast10us_max_hbt_wcs_27_108`: no selected grade
- `fast10us_max_hbt_wcs_27_120`: no selected grade
- `fast10us_max_hbt_wcs_27_132`: no selected grade
- `fast10us_max_hbt_wcs_125_108`: no selected grade
- `fast10us_max_hbt_wcs_125_120`: no selected grade
- `fast10us_max_hbt_wcs_125_132`: no selected grade
- `fast10us_max_bcs_m40_108`: no selected grade
- `fast10us_max_bcs_m40_120`: no selected grade
- `fast10us_max_bcs_m40_132`: no selected grade
- `fast10us_max_bcs_27_120`: no selected grade
- `fast10us_max_bcs_27_132`: no selected grade
- `fast10us_max_wcs_m40_108`: no selected grade
- `fast10us_max_wcs_m40_120`: no selected grade
- `fast10us_max_wcs_m40_132`: no selected grade
- `fast10us_max_wcs_27_120`: no selected grade
- `fast10us_max_wcs_27_132`: no selected grade
- `fast10us_max_wcs_125_120`: no selected grade
- `fast10us_max_wcs_125_132`: no selected grade

Points that reached their stop time before and fail in the solver now: 0.

Points that reached their stop time before with no finished run or solver failure now: 97.

- `fast10us_max_tt_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_tt_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ss_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ss_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ss_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ss_27_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 5.41 ns
- `fast10us_max_ss_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ss_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ss_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2; dead_time 5.65 ns
- `fast10us_max_ss_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1
- `fast10us_max_ss_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_ff_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 114.1737 us is beside no chop rise or is beside more than one; dead_time 262.17 ns, overlap 3387.46 ns
- `fast10us_max_ff_125_132`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 121.0847 us is beside no chop rise or is beside more than one; dead_time 696.49 ns, overlap 5157.05 ns
- `fast10us_max_sf_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_sf_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 7.81 ns
- `fast10us_max_fs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_fs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_bcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_res_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2; dead_time 6.00 ns
- `fast10us_max_res_wcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1
- `fast10us_max_res_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_bcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_hbt_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_bcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_bcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_bcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_bcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_bcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_bcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 117.9863 us is beside no chop rise or is beside more than one; dead_time 2636.07 ns, overlap 3772.68 ns
- `fast10us_max_bcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 295.5902 us is beside no chop rise or is beside more than one; dead_time 2034.14 ns, overlap 2973.78 ns
- `fast10us_max_bcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 294.1364 us is beside no chop rise or is beside more than one; dead_time 624.98 ns, overlap 4858.61 ns
- `fast10us_max_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 5.58 ns
- `fast10us_max_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2, p2 -> p3; dead_time 5.82 ns
- `fast10us_max_wcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `fast10us_max_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting

Of 0 points finished in both, 0 had a overlap miss before and 0 have one now.
Of 0 points finished in both, 0 had a dead-time miss before and 0 have one now.

**`brownout`** went from 77 of 99 to 22 of 99 meeting the counting conditions. Previously passing points without a new pass: 59.

- `brownout_max_tt_m40_108`: no selected grade
- `brownout_max_tt_m40_120`: no selected grade
- `brownout_max_tt_m40_132`: no selected grade
- `brownout_max_tt_27_108`: no selected grade
- `brownout_max_tt_27_120`: no selected grade
- `brownout_max_tt_27_132`: no selected grade
- `brownout_max_tt_125_108`: no selected grade
- `brownout_max_tt_125_120`: no selected grade
- `brownout_max_tt_125_132`: no selected grade
- `brownout_max_ss_m40_108`: no selected grade
- `brownout_max_ss_m40_120`: no selected grade
- `brownout_max_ss_m40_132`: no selected grade
- `brownout_max_ss_27_120`: no selected grade
- `brownout_max_ss_27_132`: no selected grade
- `brownout_max_ss_125_132`: no selected grade
- `brownout_max_ff_m40_108`: no selected grade
- `brownout_max_ff_m40_120`: no selected grade
- `brownout_max_ff_m40_132`: no selected grade
- `brownout_max_ff_27_108`: no selected grade
- `brownout_max_ff_27_120`: no selected grade
- `brownout_max_ff_27_132`: no selected grade
- `brownout_max_res_bcs_27_132`: no selected grade
- `brownout_max_res_bcs_125_108`: no selected grade
- `brownout_max_res_bcs_125_120`: no selected grade
- `brownout_max_res_bcs_125_132`: no selected grade
- `brownout_max_res_wcs_m40_108`: no selected grade
- `brownout_max_res_wcs_m40_120`: no selected grade
- `brownout_max_res_wcs_m40_132`: no selected grade
- `brownout_max_res_wcs_27_108`: no selected grade
- `brownout_max_res_wcs_27_120`: no selected grade
- `brownout_max_res_wcs_27_132`: no selected grade
- `brownout_max_res_wcs_125_132`: no selected grade
- `brownout_max_hbt_bcs_m40_108`: no selected grade
- `brownout_max_hbt_bcs_m40_120`: no selected grade
- `brownout_max_hbt_bcs_m40_132`: no selected grade
- `brownout_max_hbt_bcs_27_108`: no selected grade
- `brownout_max_hbt_bcs_27_120`: no selected grade
- `brownout_max_hbt_bcs_27_132`: no selected grade
- `brownout_max_hbt_bcs_125_108`: no selected grade
- `brownout_max_hbt_bcs_125_120`: no selected grade
- `brownout_max_hbt_bcs_125_132`: no selected grade
- `brownout_max_hbt_wcs_m40_108`: no selected grade
- `brownout_max_hbt_wcs_m40_120`: no selected grade
- `brownout_max_hbt_wcs_m40_132`: no selected grade
- `brownout_max_hbt_wcs_27_108`: no selected grade
- `brownout_max_hbt_wcs_27_120`: no selected grade
- `brownout_max_hbt_wcs_27_132`: no selected grade
- `brownout_max_hbt_wcs_125_108`: no selected grade
- `brownout_max_hbt_wcs_125_120`: no selected grade
- `brownout_max_hbt_wcs_125_132`: no selected grade
- `brownout_max_bcs_m40_108`: no selected grade
- `brownout_max_bcs_m40_120`: no selected grade
- `brownout_max_bcs_m40_132`: no selected grade
- `brownout_max_bcs_27_120`: no selected grade
- `brownout_max_bcs_27_132`: no selected grade
- `brownout_max_wcs_m40_120`: no selected grade
- `brownout_max_wcs_m40_132`: no selected grade
- `brownout_max_wcs_27_120`: no selected grade
- `brownout_max_wcs_27_132`: no selected grade

Points that reached their stop time before and fail in the solver now: 0.

Points that reached their stop time before with no finished run or solver failure now: 71.

- `brownout_max_tt_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_tt_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ss_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ss_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ss_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ss_27_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 5.41 ns, dead_time 5.44 ns
- `brownout_max_ss_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ss_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ss_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2; dead_time 5.62 ns, dead_time 5.65 ns
- `brownout_max_ss_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1
- `brownout_max_ss_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ff_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ff_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ff_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ff_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ff_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_ff_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2; dead_time 6.00 ns
- `brownout_max_res_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_bcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_hbt_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_bcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_bcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_bcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_bcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_bcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_bcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 117.9863 us is beside no chop rise or is beside more than one; dead_time 2636.07 ns, dead_time 2637.93 ns, overlap 3766.34 ns, overlap 3772.68 ns
- `brownout_max_bcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 295.5902 us is beside no chop rise or is beside more than one; dead_time 1914.00 ns, dead_time 2034.14 ns, overlap 2973.78 ns, overlap 2976.93 ns
- `brownout_max_bcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 294.1364 us is beside no chop rise or is beside more than one; dead_time 624.98 ns, overlap 4857.47 ns, overlap 4858.61 ns
- `brownout_max_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p2 -> p3; dead_time 5.14 ns, dead_time 5.15 ns
- `brownout_max_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 5.58 ns, dead_time 5.60 ns
- `brownout_max_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2, p2 -> p3; dead_time 5.82 ns
- `brownout_max_wcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1
- `brownout_max_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p2 -> p3

Of 23 points finished in both, 2 had a overlap miss before and 0 have one now.
Of 23 points finished in both, 5 had a dead-time miss before and 23 have one now.
