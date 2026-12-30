# Clock generator over the 99-point grid, 2026-12-30-9um-brownout-bcs125

> **Points meeting the counting conditions: `brownout` 2 of 99. No collected grades: `fast10us`, `slow100ms`.**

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

- Points: 99. With a result: 3. Reached the stop time: 2. **Met the counting conditions: 2.** Points with a timing-limit miss: 2.
- f_chop: 160.70 to 180.21 kHz. f_osc: 321.33 to 360.34 kHz.
- Startup after the rail (passing points): 1.03 to 5.50 us.
- I_gen over all finished points: 6.145 to 6.699 uA.
- **Current against the 1.0 uA budget** (27 C, 1.20 V, 0 of 11 corners measured): - uA; over at 0 (none).
- **Against the #89 range** (chop 100 to 400 kHz): 2 of 99 points are inside it, 0 outside, 97 have no frequency.
- Recovery after the dip: valid at 2 of 99 points, 2.14 to 17.20 us after VDD is back.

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
- `brownout_max_res_bcs_27_132`: not requested
- `brownout_max_res_bcs_125_108`: not requested
- `brownout_max_res_bcs_125_120`: not requested
- `brownout_max_res_bcs_125_132`: not requested
- `brownout_max_res_wcs_m40_108`: not requested
- `brownout_max_res_wcs_m40_120`: not requested
- `brownout_max_res_wcs_m40_132`: not requested
- `brownout_max_res_wcs_27_108`: not requested
- `brownout_max_res_wcs_27_120`: not requested
- `brownout_max_res_wcs_27_132`: not requested
- `brownout_max_res_wcs_125_108`: not requested
- `brownout_max_res_wcs_125_120`: not requested
- `brownout_max_res_wcs_125_132`: not requested
- `brownout_max_hbt_bcs_m40_108`: not requested
- `brownout_max_hbt_bcs_m40_120`: not requested
- `brownout_max_hbt_bcs_m40_132`: not requested
- `brownout_max_hbt_bcs_27_108`: not requested
- `brownout_max_hbt_bcs_27_120`: not requested
- `brownout_max_hbt_bcs_27_132`: not requested
- `brownout_max_hbt_bcs_125_108`: not requested
- `brownout_max_hbt_bcs_125_120`: not requested
- `brownout_max_hbt_bcs_125_132`: not requested
- `brownout_max_hbt_wcs_m40_108`: not requested
- `brownout_max_hbt_wcs_m40_120`: not requested
- `brownout_max_hbt_wcs_m40_132`: not requested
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
- `brownout_max_bcs_125_132`: did not finish: doAnalyses: TRAN:  Timestep too small; time = 1.75155e-05, timestep = 2.5e-20: trouble with node "xdut.ro2"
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
| bcs | 125 | 1.08 | yes | 321.33 | 160.70 | 1.03 | 2.14 | 6.145 | 0.00 | 11.76 | dead_time 11.75 ns, dead_time 11.76 ns |
| bcs | 125 | 1.20 | yes | 360.34 | 180.21 | 5.50 | 17.20 | 6.699 | 0.00 | 9.34 | dead_time 9.34 ns |
| bcs | 125 | 1.32 | **no** | - | - | not valid | not valid | - | - | - | - |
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
| brownout-job0 | klt-sim-9293652d210b | 3 | c7i.4xlarge | 0.10.9 | fleet report returned |

## Reproducing

```sh
python3 sim/clock-gen/grid.py submit sim/clock-gen/_build/grid brownout
python3 sim/clock-gen/grid.py collect sim/clock-gen/_build/grid
```

Decks, logs, graded results and fleet reports are in [`2026-12-30-9um-brownout-bcs125/`](2026-12-30-9um-brownout-bcs125/).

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

**`brownout`** went from 77 of 99 to 2 of 99 meeting the counting conditions. Previously passing points without a new pass: 77.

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
- `brownout_max_sf_m40_108`: no selected grade
- `brownout_max_sf_m40_120`: no selected grade
- `brownout_max_sf_m40_132`: no selected grade
- `brownout_max_sf_27_108`: no selected grade
- `brownout_max_sf_27_120`: no selected grade
- `brownout_max_sf_27_132`: no selected grade
- `brownout_max_sf_125_108`: no selected grade
- `brownout_max_sf_125_132`: no selected grade
- `brownout_max_fs_m40_108`: no selected grade
- `brownout_max_fs_m40_120`: no selected grade
- `brownout_max_fs_m40_132`: no selected grade
- `brownout_max_fs_27_132`: no selected grade
- `brownout_max_fs_125_132`: no selected grade
- `brownout_max_res_bcs_m40_108`: no selected grade
- `brownout_max_res_bcs_m40_120`: no selected grade
- `brownout_max_res_bcs_m40_132`: no selected grade
- `brownout_max_res_bcs_27_108`: no selected grade
- `brownout_max_res_bcs_27_120`: no selected grade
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

Points that reached their stop time before and fail in the solver now: 1.

- `brownout_max_bcs_125_132`: convergence loss. Now: did not finish: doAnalyses: TRAN:  Timestep too small; time = 1.75155e-05, timestep = 2.5e-20: trouble with node "xdut.ro2". Baseline finished and failed: phase edge p1 at 294.1364 us is beside no chop rise or is beside more than one; dead_time 624.98 ns, overlap 4857.47 ns, overlap 4858.61 ns

Points that reached their stop time before with no finished run or solver failure now: 91.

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
- `brownout_max_ff_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 114.1737 us is beside no chop rise or is beside more than one; dead_time 262.17 ns, dead_time 264.28 ns, overlap 3371.16 ns, overlap 3387.46 ns
- `brownout_max_ff_125_132`: coverage gap. Now: no selected grade. Baseline finished and failed: phase edge p1 at 121.0847 us is beside no chop rise or is beside more than one; dead_time 695.08 ns, dead_time 696.49 ns, overlap 5125.70 ns, overlap 5157.05 ns
- `brownout_max_sf_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_125_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_sf_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1
- `brownout_max_sf_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_fs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_fs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_fs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_fs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_fs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 7.81 ns, dead_time 7.89 ns
- `brownout_max_fs_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p2 -> p3; dead_time 5.58 ns
- `brownout_max_fs_125_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_res_bcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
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
- `brownout_max_wcs_m40_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p2 -> p3; dead_time 5.14 ns, dead_time 5.15 ns
- `brownout_max_wcs_m40_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_m40_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_27_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1; dead_time 5.58 ns, dead_time 5.60 ns
- `brownout_max_wcs_27_120`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_27_132`: coverage gap. Now: no selected grade. Baseline finished and passed counting
- `brownout_max_wcs_125_108`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p1 -> p2, p2 -> p3; dead_time 5.82 ns
- `brownout_max_wcs_125_120`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p3 -> p1
- `brownout_max_wcs_125_132`: coverage gap. Now: no selected grade. Baseline finished and failed: no resolved handover for p2 -> p3

Of 2 points finished in both, 2 had a overlap miss before and 0 have one now.
Of 2 points finished in both, 2 had a dead-time miss before and 2 have one now.
