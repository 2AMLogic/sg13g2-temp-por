# Clock generator over the 99-point grid, 2026-12-30-9um-brownout-job2

> **Points meeting the counting conditions: `brownout` 23 of 99. No collected grades: `fast10us`, `slow100ms`.**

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

No grid units were requested.

## `brownout`

- Points: 99. With a result: 25. Reached the stop time: 25. **Met the counting conditions: 23.** Points with a timing-limit miss: 25.
- f_chop: 119.75 to 267.60 kHz. f_osc: 239.48 to 535.13 kHz.
- Startup after the rail (passing points): 6.72 to 18.29 us.
- I_gen over all finished points: 0.838 to 1.750 uA.
- **Current against the 1.0 uA budget** (27 C, 1.20 V, 2 of 11 corners measured): 1.148 to 1.157 uA; over at 2 (res_wcs, hbt_bcs).
- **Against the #89 range** (chop 100 to 400 kHz): 25 of 99 points are inside it, 0 outside, 74 have no frequency.
- Incomplete handover coverage accounts for 2 counting non-passes. The 20 us fine-sampled window did not resolve all three transitions at these frequencies (119.75 to 136.99 kHz). Of these points, 2 had observed dead time above 5 ns.
- Recovery after the dip: valid at 25 of 99 points, 0.55 to 19.27 us after VDD is back.

Points that are not a pass:

- `brownout_max_tt_m40_108`: not requested
- `brownout_max_tt_m40_120`: not requested
- `brownout_max_tt_m40_132`: not requested
- `brownout_max_tt_27_108`: not requested
- `brownout_max_tt_27_120`: not requested
- `brownout_max_tt_27_132`: not requested
- `brownout_max_tt_125_108`: not requested
- `brownout_max_tt_125_120`: not requested
- `brownout_max_tt_125_132`: not requested
- `brownout_max_ss_m40_108`: not requested
- `brownout_max_ss_m40_120`: not requested
- `brownout_max_ss_m40_132`: not requested
- `brownout_max_ss_27_108`: not requested
- `brownout_max_ss_27_120`: not requested
- `brownout_max_ss_27_132`: not requested
- `brownout_max_ss_125_108`: not requested
- `brownout_max_ss_125_120`: not requested
- `brownout_max_ss_125_132`: not requested
- `brownout_max_ff_m40_108`: not requested
- `brownout_max_ff_m40_120`: not requested
- `brownout_max_ff_m40_132`: not requested
- `brownout_max_ff_27_108`: not requested
- `brownout_max_ff_27_120`: not requested
- `brownout_max_ff_27_132`: not requested
- `brownout_max_ff_125_108`: not requested
- `brownout_max_ff_125_120`: not requested
- `brownout_max_ff_125_132`: not requested
- `brownout_max_sf_m40_108`: not requested
- `brownout_max_sf_m40_120`: not requested
- `brownout_max_sf_m40_132`: not requested
- `brownout_max_sf_27_108`: not requested
- `brownout_max_sf_27_120`: not requested
- `brownout_max_sf_27_132`: not requested
- `brownout_max_sf_125_108`: not requested
- `brownout_max_sf_125_120`: not requested
- `brownout_max_sf_125_132`: not requested
- `brownout_max_fs_m40_108`: not requested
- `brownout_max_fs_m40_120`: not requested
- `brownout_max_fs_m40_132`: not requested
- `brownout_max_fs_27_108`: not requested
- `brownout_max_fs_27_120`: not requested
- `brownout_max_fs_27_132`: not requested
- `brownout_max_fs_125_108`: not requested
- `brownout_max_fs_125_120`: not requested
- `brownout_max_fs_125_132`: not requested
- `brownout_max_res_bcs_m40_108`: not requested
- `brownout_max_res_bcs_m40_120`: not requested
- `brownout_max_res_bcs_m40_132`: not requested
- `brownout_max_res_bcs_27_108`: not requested
- `brownout_max_res_bcs_27_120`: not requested
- `brownout_max_res_wcs_125_108`: no resolved handover for p1 -> p2; dead_time 10.92 ns
- `brownout_max_res_wcs_125_120`: no resolved handover for p3 -> p1; dead_time 8.96 ns, dead_time 8.97 ns
- `brownout_max_hbt_wcs_27_108`: not requested
- `brownout_max_hbt_wcs_27_120`: not requested
- `brownout_max_hbt_wcs_27_132`: not requested
- `brownout_max_hbt_wcs_125_108`: not requested
- `brownout_max_hbt_wcs_125_120`: not requested
- `brownout_max_hbt_wcs_125_132`: not requested
- `brownout_max_bcs_m40_108`: not requested
- `brownout_max_bcs_m40_120`: not requested
- `brownout_max_bcs_m40_132`: not requested
- `brownout_max_bcs_27_108`: not requested
- `brownout_max_bcs_27_120`: not requested
- `brownout_max_bcs_27_132`: not requested
- `brownout_max_bcs_125_108`: not requested
- `brownout_max_bcs_125_120`: not requested
- `brownout_max_bcs_125_132`: not requested
- `brownout_max_wcs_m40_108`: not requested
- `brownout_max_wcs_m40_120`: not requested
- `brownout_max_wcs_m40_132`: not requested
- `brownout_max_wcs_27_108`: not requested
- `brownout_max_wcs_27_120`: not requested
- `brownout_max_wcs_27_132`: not requested
- `brownout_max_wcs_125_108`: not requested
- `brownout_max_wcs_125_120`: not requested
- `brownout_max_wcs_125_132`: not requested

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
| ff | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| ff | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| sf | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | 27 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | 125 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | 125 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| fs | 125 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | -40 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | -40 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | -40 | 1.32 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | 27 | 1.08 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | 27 | 1.20 | NO RESULT | - | - | - | - | - | - | - | - |
| res_bcs | 27 | 1.32 | yes | 464.26 | 232.11 | 8.05 | 2.37 | 1.548 | 0.00 | 6.03 | dead_time 6.03 ns |
| res_bcs | 125 | 1.08 | yes | 276.65 | 138.34 | 16.73 | 6.66 | 0.939 | 0.00 | 9.63 | dead_time 9.61 ns, dead_time 9.63 ns |
| res_bcs | 125 | 1.20 | yes | 316.24 | 158.15 | 13.68 | 4.25 | 1.249 | 0.00 | 7.91 | dead_time 7.91 ns |
| res_bcs | 125 | 1.32 | yes | 354.06 | 177.04 | 11.26 | 4.02 | 1.631 | 0.00 | 6.73 | dead_time 6.73 ns |
| res_wcs | -40 | 1.08 | yes | 373.30 | 186.69 | 12.35 | 1.20 | 0.967 | 0.00 | 8.95 | dead_time 8.94 ns, dead_time 8.95 ns |
| res_wcs | -40 | 1.20 | yes | 438.64 | 219.37 | 9.57 | 9.24 | 1.320 | 0.00 | 7.24 | dead_time 7.23 ns, dead_time 7.24 ns |
| res_wcs | -40 | 1.32 | yes | 499.53 | 249.75 | 7.46 | 3.51 | 1.736 | 0.00 | 6.12 | dead_time 6.12 ns |
| res_wcs | 27 | 1.08 | yes | 304.67 | 152.35 | 15.42 | 6.81 | 0.838 | 0.00 | 9.81 | dead_time 9.80 ns, dead_time 9.81 ns |
| res_wcs | 27 | 1.20 | yes | 355.14 | 177.56 | 12.28 | 0.55 | 1.148 | 0.00 | 8.03 | dead_time 8.03 ns |
| res_wcs | 27 | 1.32 | yes | 402.62 | 201.35 | 9.88 | 3.09 | 1.515 | 0.00 | 6.82 | dead_time 6.81 ns, dead_time 6.82 ns |
| res_wcs | 125 | 1.08 | **no** | 239.48 | 119.75 | 19.85 | 19.27 | 0.909 | 0.00 | 10.92 | dead_time 10.92 ns |
| res_wcs | 125 | 1.20 | **no** | 273.96 | 136.99 | 16.39 | 6.24 | 1.212 | 0.00 | 8.97 | dead_time 8.96 ns, dead_time 8.97 ns |
| res_wcs | 125 | 1.32 | yes | 306.97 | 153.50 | 13.67 | 4.00 | 1.574 | 0.00 | 7.63 | dead_time 7.62 ns, dead_time 7.63 ns |
| hbt_bcs | -40 | 1.08 | yes | 400.50 | 200.26 | 11.34 | 2.97 | 0.975 | 0.00 | 8.43 | dead_time 8.42 ns, dead_time 8.43 ns |
| hbt_bcs | -40 | 1.20 | yes | 470.36 | 235.23 | 8.72 | 2.91 | 1.330 | 0.00 | 6.81 | dead_time 6.81 ns |
| hbt_bcs | -40 | 1.32 | yes | 535.13 | 267.60 | 6.72 | 1.53 | 1.750 | 0.00 | 5.77 | dead_time 5.77 ns |
| hbt_bcs | 27 | 1.08 | yes | 326.81 | 163.44 | 14.19 | 0.80 | 0.845 | 0.00 | 9.23 | dead_time 9.23 ns |
| hbt_bcs | 27 | 1.20 | yes | 380.74 | 190.42 | 11.24 | 0.75 | 1.157 | 0.00 | 7.57 | dead_time 7.56 ns, dead_time 7.57 ns |
| hbt_bcs | 27 | 1.32 | yes | 431.29 | 215.64 | 8.97 | 2.95 | 1.534 | 0.00 | 6.43 | dead_time 6.42 ns, dead_time 6.43 ns |
| hbt_bcs | 125 | 1.08 | yes | 256.71 | 128.37 | 18.29 | 8.26 | 0.921 | 0.00 | 10.27 | dead_time 10.26 ns, dead_time 10.27 ns |
| hbt_bcs | 125 | 1.20 | yes | 293.58 | 146.80 | 15.04 | 5.35 | 1.232 | 0.00 | 8.44 | dead_time 8.43 ns, dead_time 8.44 ns |
| hbt_bcs | 125 | 1.32 | yes | 328.88 | 164.46 | 12.46 | 3.75 | 1.603 | 0.00 | 7.18 | dead_time 7.17 ns, dead_time 7.18 ns |
| hbt_wcs | -40 | 1.08 | yes | 400.50 | 200.26 | 11.34 | 2.97 | 0.975 | 0.00 | 8.43 | dead_time 8.42 ns, dead_time 8.43 ns |
| hbt_wcs | -40 | 1.20 | yes | 470.36 | 235.23 | 8.72 | 2.91 | 1.330 | 0.00 | 6.81 | dead_time 6.81 ns |
| hbt_wcs | -40 | 1.32 | yes | 535.13 | 267.60 | 6.72 | 1.53 | 1.750 | 0.00 | 5.77 | dead_time 5.77 ns |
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
| brownout-job1 | klt-sim-d40b7b783057 | 25 | c6i.4xlarge | 0.10.9 | fleet report returned |

## Reproducing

```sh
python3 sim/clock-gen/grid.py submit sim/clock-gen/_build/grid brownout
python3 sim/clock-gen/grid.py collect sim/clock-gen/_build/grid
```

Decks, logs, graded results and fleet reports are in [`2026-12-30-9um-brownout-job2/`](2026-12-30-9um-brownout-job2/).

## Counting against [`2026-12-29-grid-99pt`](2026-12-29-grid-99pt.md)

**`fast10us`**: no point is graded on both sides, so no comparison is made. This run graded 0 of 99 points (0 passed counting) and the baseline 99 of 99 (84 passed).

**`brownout`**: partial coverage. This run graded 25 of 99 points (23 passed counting) and the baseline 99 of 99 (77 passed). Graded on both: 25. On those only, counting went from 23 to 23 of 25. Baseline passes not graded now: 54. New passes not graded on the baseline: 0. Previously passing points without a new pass: 0.

Points that reached their stop time before and fail in the solver now: 0.

Points that reached their stop time before with no finished run or solver failure now: 0.

Of 24 points finished in both, 0 had a overlap miss before and 0 have one now.
Of 24 points finished in both, 3 had a dead-time miss before and 24 have one now.

## Combined with the earlier 9 um brown-out records

Merged from `2026-12-30-9um-brownout-bcs125`, `2026-12-30-9um-brownout-job1`, `2026-12-30-9um-brownout-job2` (a finished run is preferred over an unfinished one).

**`fast10us`**: no point is graded on both sides, so no comparison is made. This run graded 0 of 99 points (0 passed counting) and the baseline 99 of 99 (84 passed).

**`brownout`**: partial coverage. This run graded 53 of 99 points (47 passed counting) and the baseline 99 of 99 (77 passed). Graded on both: 53. On those only, counting went from 41 to 47 of 53. Baseline passes not graded now: 36. New passes not graded on the baseline: 0. Previously passing points without a new pass: 0.

Points that reached their stop time before and fail in the solver now: 1.

- `brownout_max_bcs_125_132`: convergence loss. Now: did not finish: doAnalyses: TRAN:  Timestep too small; time = 1.75155e-05, timestep = 2.5e-20: trouble with node "xdut.ro2". Baseline finished and failed: phase edge p1 at 294.1364 us is beside no chop rise or is beside more than one; dead_time 624.98 ns, overlap 4857.47 ns, overlap 4858.61 ns

Points that reached their stop time before with no finished run or solver failure now: 0.

Of 49 points finished in both, 4 had a overlap miss before and 0 have one now.
Of 49 points finished in both, 10 had a dead-time miss before and 49 have one now.

