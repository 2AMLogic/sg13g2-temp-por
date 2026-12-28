# Record 2026-12-28-second-cut-reread-local: ptat_ctat_core characterization

> **PARTIAL RECORD: 32 of 302 units have results.** `n/a` means no result (not run, or the run did not finish), not a measured failure. All of them are listed under "Units that did not finish".

## Supersedes 2026-12-28-second-cut-local

No unit was simulated again. This record reads the archived outputs and report
of `2026-12-28-second-cut-local` with a corrected record writer (PR #94 review), because that record:

- did not check each output against the deck that produced it. An output is now
  used only if the reported deck and stdout hashes match. `fc_switch` at 1.20 V
  ran to its stop time but its run was interrupted before any hash was recorded,
  so it is no longer used and the switch term has no share.
- counted a buffer term (-1.06 K) from the 1.08 V unit alone, assuming its
  1.20 V value. It is now a single-supply observation, outside the sum.
- did not list every unit without a result.
- stated a row 6 conclusion that did not depend on the measured values.

Where the text below differs from `2026-12-28-second-cut-local`, this record holds.

## Why this record is partial, and how it was run

- **The batch fleet refused every job.** Two submissions (`firstcut`, `diag`)
  waited 600 s each for capacity and were refused `batch_no_capacity` (shared
  vCPU budget: "384 vCPU already running + 224 vCPU in flight ... exceeds
  BATCH_MAX_VCPU=640"), as the first cut's were (2AMLogic/klayout-tools#10665,
  open). The units below then ran on the dispatch worker through the same
  `klt sim` deck list, `--backend local-parallel --max-workers 2`, in the
  order the issue's checks need them. Every other unit is named under "Units
  that did not finish".
- **Solver.** Attempt 0 is the first cut's setting. With the reference in the
  deck a unit can stop on the reference's `npn13G2` junctions (VBIC
  self-heating limiter NaN); the units here that attempt 0 stopped were rerun
  with attempt 1, the same options and the three reference junctions at
  `selft=0`. The record's "finished per setting" line gives the count.
- **Mismatch is not sampled here** (out of scope, issue #85): no device
  mismatch, no junction mismatch model, no layout parasitics, so no 3-sigma
  accuracy is stated.
- **Duty-cycling was not used**: both buffers run continuously into the
  section 1 loads (10 pF, 10 MΩ), so no new clock phase is asked of #84.

## Written down before the runs

- **5 mV offset control.** With `VOS5_V = 5 mV` in series with the core
  amplifier input, `hand_error()` predicts **+5.62 K at -40 C and -8.22 K at
  +125 C** (chopping off, each die trimmed at 27 C with the offset present).
  **Agreement tolerance: +/-0.5 K**, the first cut's +/-0.35 K scaled by 2.5
  (the loop's other residuals scale with the offset). With chopping on, the
  remaining error is expected within the first cut's bounds (about 0.1 K).
- **First cut, 1.08 V breakdown.** The supply-induced error at +125 C is
  [E(1.08 V) - E(1.20 V)] = -1.64 K recorded. The shares are read from the
  idealisations in `breakdown.py`; the loop-gain share is also read from the
  recorded `ab` as -11 x d(ab) over supply, +0.26 K.
- **Current.** Proposed row 6 (10 uA, whole macro) against the measured
  reference + core total at 25, 27 and 125 C; the reset path (6.35 uA) and
  oscillator (1.0 uA budget) are quoted beside it. A miss is recorded as a
  miss.

Reported against **proposed** rows 5 and 6; no ratified pass or fail.
Schematic level. **Junction (`pnpMPA`) mismatch is not modelled** (spec section 5), no device mismatch is sampled, and there are no layout parasitics, so this record states no 3-sigma accuracy.

- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a`
- Bias: `design/por_vref.spice`, sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`, simulated with the core in every unit (`Xref` and `Xdut` share `nbias`); the first-cut units (`fc*`) simulate the frozen `a72ccdf` core alone, sha256 `0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c`
- Corner set `spec` (spec section 4 nine corners); temperatures [-40, 27, 125] C; supplies [1.08, 1.2, 1.32] V
- `klt sim` deck-list runs and backend: retry1/fast10us: `local-parallel`
- Start state: transient `uic` from 0 V; no `.ic`, `.nodeset` or forced bias. Solver options, tried in order until the transient finishes; units finished per setting: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`: 0; `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear` + reference junctions selft=0: 32; `rshunt=1e12 cshunt=1e-14 itl4=100`: 0; `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`: 0; `rshunt=1e11 cshunt=2e-15 itl4=100 method=gear`: 0. With the reference in the deck a unit can stop on the reference's `npn13G2` startup junction ("The temperature limiting function received NaN", the VBIC self-heating limiter), as `sim/por-vref-startup` recorded; those units are listed below with the solver's message.
- Clocks: ideal, rail-referenced; chop 200 kHz, DEM sequence 15 us. **The on-die oscillator is budgeted in the design note and not simulated.**
- Ramps: `fast10us` (0.12 V/us) and `slow100ms` (12 V/s), 2 ms hold. **In `slow100ms` the clocks are held static (chop 0, DEM state 1) during the ramp and start when the supply arrives**; a clocked 100 ms ramp is not covered. `brownout`: released 300 us, 100 ns fall to 0.30 V, 100 us, return at 0.12 V/us, 2 ms hold. These are startup checks, not the spec section 3 dip grid (no dip-window step bound).
- Averages are over 4 whole cancellation sequences at the end of the hold (more than 1 ms after the ramp).
- **Gain trim: ideal continuous gain** (not a finite code), one per corner at 27 C / 1.20 V from the `fast10us` unit, held for every temperature and supply: `E(T) = 300.15 * V(T) / V(27 C, 1.20 V) - T`. Code quantisation and saturation are not included.

## Startup

Active: |I_E(Q1)| >= 0.2 uA and |V(a) - V(b)| <= 5 mV in the final window.

| waveform | units | with a result | bias active at end | not active |
|---|---|---|---|---|
| slow100ms | 81 | 0 | 0 | none |
| fast10us | 81 | 18 | 18 | none |
| brownout | 81 | 0 | 0 | none |

## Units that did not finish

270 of 302 units have no result. A unit that stopped is not a measured failure and is not a pass. Each is listed with the attempt status and solver diagnostic where one was recorded. An output is used only if its recorded deck and stdout hashes match.

- **not run** (260): `fc_fast10us_ff_125_108`, `fc_fast10us_ff_125_120`, `fc_fast10us_ff_125_132`, `fc_fast10us_ff_27_108`, `fc_fast10us_ff_27_120`, `fc_fast10us_ff_27_132`, `fc_fast10us_ff_m40_108`, `fc_fast10us_ff_m40_120`, `fc_fast10us_ff_m40_132`, `fc_fast10us_ss_125_108`, `fc_fast10us_ss_125_120`, `fc_fast10us_ss_125_132`, `fc_fast10us_ss_27_108`, `fc_fast10us_ss_27_120`, `fc_fast10us_ss_27_132`, `fc_fast10us_ss_m40_108`, `fc_fast10us_ss_m40_120`, `fc_fast10us_ss_m40_132`, `full_brownout_ff_125_108`, `full_brownout_ff_125_120`, `full_brownout_ff_125_132`, `full_brownout_ff_27_108`, `full_brownout_ff_27_120`, `full_brownout_ff_27_132`, `full_brownout_ff_m40_108`, `full_brownout_ff_m40_120`, `full_brownout_ff_m40_132`, `full_brownout_fs_125_108`, `full_brownout_fs_125_120`, `full_brownout_fs_125_132`, `full_brownout_fs_27_108`, `full_brownout_fs_27_120`, `full_brownout_fs_27_132`, `full_brownout_fs_m40_108`, `full_brownout_fs_m40_120`, `full_brownout_fs_m40_132`, `full_brownout_hbt_bcs_125_108`, `full_brownout_hbt_bcs_125_120`, `full_brownout_hbt_bcs_125_132`, `full_brownout_hbt_bcs_27_108`, `full_brownout_hbt_bcs_27_120`, `full_brownout_hbt_bcs_27_132`, `full_brownout_hbt_bcs_m40_108`, `full_brownout_hbt_bcs_m40_120`, `full_brownout_hbt_bcs_m40_132`, `full_brownout_hbt_wcs_125_108`, `full_brownout_hbt_wcs_125_120`, `full_brownout_hbt_wcs_125_132`, `full_brownout_hbt_wcs_27_108`, `full_brownout_hbt_wcs_27_120`, `full_brownout_hbt_wcs_27_132`, `full_brownout_hbt_wcs_m40_108`, `full_brownout_hbt_wcs_m40_120`, `full_brownout_hbt_wcs_m40_132`, `full_brownout_res_bcs_125_108`, `full_brownout_res_bcs_125_120`, `full_brownout_res_bcs_125_132`, `full_brownout_res_bcs_27_108`, `full_brownout_res_bcs_27_120`, `full_brownout_res_bcs_27_132`, `full_brownout_res_bcs_m40_108`, `full_brownout_res_bcs_m40_120`, `full_brownout_res_bcs_m40_132`, `full_brownout_res_wcs_125_108`, `full_brownout_res_wcs_125_120`, `full_brownout_res_wcs_125_132`, `full_brownout_res_wcs_27_108`, `full_brownout_res_wcs_27_120`, `full_brownout_res_wcs_27_132`, `full_brownout_res_wcs_m40_108`, `full_brownout_res_wcs_m40_120`, `full_brownout_res_wcs_m40_132`, `full_brownout_sf_125_108`, `full_brownout_sf_125_120`, `full_brownout_sf_125_132`, `full_brownout_sf_27_108`, `full_brownout_sf_27_120`, `full_brownout_sf_27_132`, `full_brownout_sf_m40_108`, `full_brownout_sf_m40_120`, `full_brownout_sf_m40_132`, `full_brownout_ss_125_108`, `full_brownout_ss_125_120`, `full_brownout_ss_125_132`, `full_brownout_ss_27_108`, `full_brownout_ss_27_120`, `full_brownout_ss_27_132`, `full_brownout_ss_m40_108`, `full_brownout_ss_m40_120`, `full_brownout_ss_m40_132`, `full_brownout_tt_125_108`, `full_brownout_tt_125_120`, `full_brownout_tt_125_132`, `full_brownout_tt_27_108`, `full_brownout_tt_27_120`, `full_brownout_tt_27_132`, `full_brownout_tt_m40_120`, `full_brownout_tt_m40_132`, `full_fast10us_ff_125_132`, `full_fast10us_ff_27_108`, `full_fast10us_ff_27_132`, `full_fast10us_ff_m40_132`, `full_fast10us_fs_125_108`, `full_fast10us_fs_125_120`, `full_fast10us_fs_125_132`, `full_fast10us_fs_27_108`, `full_fast10us_fs_27_120`, `full_fast10us_fs_27_132`, `full_fast10us_fs_m40_108`, `full_fast10us_fs_m40_120`, `full_fast10us_fs_m40_132`, `full_fast10us_hbt_bcs_125_108`, `full_fast10us_hbt_bcs_125_120`, `full_fast10us_hbt_bcs_125_132`, `full_fast10us_hbt_bcs_27_108`, `full_fast10us_hbt_bcs_27_120`, `full_fast10us_hbt_bcs_27_132`, `full_fast10us_hbt_bcs_m40_108`, `full_fast10us_hbt_bcs_m40_120`, `full_fast10us_hbt_bcs_m40_132`, `full_fast10us_hbt_wcs_125_108`, `full_fast10us_hbt_wcs_125_120`, `full_fast10us_hbt_wcs_125_132`, `full_fast10us_hbt_wcs_27_108`, `full_fast10us_hbt_wcs_27_120`, `full_fast10us_hbt_wcs_27_132`, `full_fast10us_hbt_wcs_m40_108`, `full_fast10us_hbt_wcs_m40_120`, `full_fast10us_hbt_wcs_m40_132`, `full_fast10us_res_bcs_125_108`, `full_fast10us_res_bcs_125_120`, `full_fast10us_res_bcs_125_132`, `full_fast10us_res_bcs_27_108`, `full_fast10us_res_bcs_27_120`, `full_fast10us_res_bcs_27_132`, `full_fast10us_res_bcs_m40_108`, `full_fast10us_res_bcs_m40_120`, `full_fast10us_res_bcs_m40_132`, `full_fast10us_res_wcs_125_108`, `full_fast10us_res_wcs_125_120`, `full_fast10us_res_wcs_125_132`, `full_fast10us_res_wcs_27_108`, `full_fast10us_res_wcs_27_120`, `full_fast10us_res_wcs_27_132`, `full_fast10us_res_wcs_m40_108`, `full_fast10us_res_wcs_m40_120`, `full_fast10us_res_wcs_m40_132`, `full_fast10us_sf_125_108`, `full_fast10us_sf_125_120`, `full_fast10us_sf_125_132`, `full_fast10us_sf_27_108`, `full_fast10us_sf_27_120`, `full_fast10us_sf_27_132`, `full_fast10us_sf_m40_108`, `full_fast10us_sf_m40_120`, `full_fast10us_sf_m40_132`, `full_fast10us_ss_125_132`, `full_fast10us_ss_27_108`, `full_fast10us_ss_27_132`, `full_fast10us_ss_m40_132`, `full_fast10us_tt_0_120`, `full_fast10us_tt_50_120`, `full_fast10us_tt_85_120`, `full_slow100ms_ff_125_108`, `full_slow100ms_ff_125_120`, `full_slow100ms_ff_125_132`, `full_slow100ms_ff_27_108`, `full_slow100ms_ff_27_120`, `full_slow100ms_ff_27_132`, `full_slow100ms_ff_m40_108`, `full_slow100ms_ff_m40_120`, `full_slow100ms_ff_m40_132`, `full_slow100ms_fs_125_108`, `full_slow100ms_fs_125_120`, `full_slow100ms_fs_125_132`, `full_slow100ms_fs_27_108`, `full_slow100ms_fs_27_120`, `full_slow100ms_fs_27_132`, `full_slow100ms_fs_m40_108`, `full_slow100ms_fs_m40_120`, `full_slow100ms_fs_m40_132`, `full_slow100ms_hbt_bcs_125_108`, `full_slow100ms_hbt_bcs_125_120`, `full_slow100ms_hbt_bcs_125_132`, `full_slow100ms_hbt_bcs_27_108`, `full_slow100ms_hbt_bcs_27_120`, `full_slow100ms_hbt_bcs_27_132`, `full_slow100ms_hbt_bcs_m40_108`, `full_slow100ms_hbt_bcs_m40_120`, `full_slow100ms_hbt_bcs_m40_132`, `full_slow100ms_hbt_wcs_125_108`, `full_slow100ms_hbt_wcs_125_120`, `full_slow100ms_hbt_wcs_125_132`, `full_slow100ms_hbt_wcs_27_108`, `full_slow100ms_hbt_wcs_27_120`, `full_slow100ms_hbt_wcs_27_132`, `full_slow100ms_hbt_wcs_m40_108`, `full_slow100ms_hbt_wcs_m40_120`, `full_slow100ms_hbt_wcs_m40_132`, `full_slow100ms_res_bcs_125_108`, `full_slow100ms_res_bcs_125_120`, `full_slow100ms_res_bcs_125_132`, `full_slow100ms_res_bcs_27_108`, `full_slow100ms_res_bcs_27_120`, `full_slow100ms_res_bcs_27_132`, `full_slow100ms_res_bcs_m40_108`, `full_slow100ms_res_bcs_m40_120`, `full_slow100ms_res_bcs_m40_132`, `full_slow100ms_res_wcs_125_108`, `full_slow100ms_res_wcs_125_120`, `full_slow100ms_res_wcs_125_132`, `full_slow100ms_res_wcs_27_108`, `full_slow100ms_res_wcs_27_120`, `full_slow100ms_res_wcs_27_132`, `full_slow100ms_res_wcs_m40_108`, `full_slow100ms_res_wcs_m40_120`, `full_slow100ms_res_wcs_m40_132`, `full_slow100ms_sf_125_108`, `full_slow100ms_sf_125_120`, `full_slow100ms_sf_125_132`, `full_slow100ms_sf_27_108`, `full_slow100ms_sf_27_120`, `full_slow100ms_sf_27_132`, `full_slow100ms_sf_m40_108`, `full_slow100ms_sf_m40_120`, `full_slow100ms_sf_m40_132`, `full_slow100ms_ss_125_108`, `full_slow100ms_ss_125_120`, `full_slow100ms_ss_125_132`, `full_slow100ms_ss_27_108`, `full_slow100ms_ss_27_120`, `full_slow100ms_ss_27_132`, `full_slow100ms_ss_m40_108`, `full_slow100ms_ss_m40_120`, `full_slow100ms_ss_m40_132`, `full_slow100ms_tt_125_108`, `full_slow100ms_tt_125_120`, `full_slow100ms_tt_125_132`, `full_slow100ms_tt_27_108`, `full_slow100ms_tt_27_132`, `full_slow100ms_tt_m40_120`, `full_slow100ms_tt_m40_132`, `off_bvos_ctrl_tt_125_120`, `off_bvos_ctrl_tt_27_120`, `off_bvos_ctrl_tt_m40_120`, `off_mm_ctrl_tt_125_120`, `off_mm_ctrl_tt_27_120`, `off_mm_ctrl_tt_m40_120`, `off_vos_ctrl_tt_125_120`, `off_vos_ctrl_tt_27_120`, `off_vos_ctrl_tt_m40_120`, `on_bvos_ctrl_tt_125_120`, `on_bvos_ctrl_tt_27_120`, `on_bvos_ctrl_tt_m40_120`, `on_mm_ctrl_tt_125_120`, `on_mm_ctrl_tt_27_120`, `on_mm_ctrl_tt_m40_120`, `on_vos_ctrl_tt_125_120`, `on_vos_ctrl_tt_27_120`, `on_vos_ctrl_tt_m40_120`
- **attempt status `interrupted`** (2): `full_brownout_tt_m40_108`, `full_slow100ms_tt_m40_108`
- **attempt status `interrupted`; output not accepted (attempt 1: no deck hash recorded)** (2): `fc_gain_fast10us_tt_125_120`, `fc_switch_fast10us_tt_125_120`
- **attempt status `manual`** (1): `full_slow100ms_tt_27_120`
- **timestep too small at 6.03e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `full_fast10us_ss_m40_120`
- **timestep too small at 0.00023 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `full_fast10us_tt_25_120`
- **attempt status `error`, timestep too small at 7.47e-06 s, trouble with node "ptat"; output not accepted (attempt 1: stdout differs from the reported hash)** (1): `off_ctrl_tt_m40_120`
- **timestep too small at 7.96e-05 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_gain_fast10us_tt_125_108`
- **timestep too small at 6.51e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_buffer_fast10us_tt_125_120`

Brown-out detail over the units that ran: I_E(Q1) before the dip n/a uA, at the 0.30 V bottom n/a uA.

## PTAT, CTAT and temperature error at every point

Values from `fast10us`. Slope is (V(125) - V(-40)) / 165 K at that supply. `curv` is PTAT at 27 C minus the straight line through the -40 and 125 C points (CTAT likewise). Headroom is min(V, VDD - V) less half the peak-to-peak ripple.

The last two columns are the first cut's error after its own 27 C / 1.20 V trim (recorded tt values, or this campaign's reruns of the frozen netlist at `ss` and `ff`; `n/a` where neither exists) and, at +125 C, the `pt`-branch cascode's drain-source voltage `sp - pt` (mV): below about 0.1 V at 125 C the cascode no longer pins the output mirror's drain to the other two.

Second cut:

| corner | VDD | PTAT -40/27/125 (V) | slope (mV/K) | PTAT curv (mV) | E -40 (K) | E 27 (K) | E 125 (K) | CTAT -40/27/125 (V) | CTAT slope (mV/K) | CTAT curv (mV) | PTAT headroom (V) | CTAT headroom (V) | cascode sp-pt at 125 C (mV) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tt | 1.08 | 0.476/0.611/0.799 | 1.960 | 3.91 | 0.91 | 0.46 | -4.93 | 0.824/0.718/0.559 | -1.607 | 1.89 | 0.280 | 0.256 | 143 |
| tt | 1.2 | 0.475/0.610/0.805 | 1.999 | 0.93 | 0.61 | 0.00 | -2.03 | 0.824/0.719/0.559 | -1.607 | 1.84 | 0.394 | 0.376 | 254 |
| tt | 1.32 | 0.474/0.608/0.804 | 1.998 | 0.29 | 0.16 | -0.79 | -2.54 | 0.825/0.719/0.560 | -1.606 | 1.84 | 0.473 | 0.495 | 367 |
| ss | 1.08 | 0.476/n/a/0.795 | n/a | n/a | 1.11 | n/a | -6.66 | 0.824/n/a/0.559 | n/a | n/a | n/a | n/a | 171 |
| ss | 1.2 | n/a/0.610/0.803 | n/a | n/a | n/a | 0.00 | -2.91 | n/a/0.718/0.559 | n/a | n/a | n/a | n/a | 282 |
| ss | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| ff | 1.08 | 0.475/n/a/0.805 | n/a | n/a | 0.80 | n/a | -1.93 | 0.824/n/a/0.559 | n/a | n/a | n/a | n/a | 106 |
| ff | 1.2 | 0.475/0.610/0.809 | 2.027 | -0.82 | 0.54 | 0.00 | 0.20 | 0.825/0.719/0.560 | -1.605 | 1.80 | 0.390 | 0.375 | 215 |
| ff | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| sf | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| sf | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| sf | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| fs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| fs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| fs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| res_bcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| res_bcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| res_bcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| res_wcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| res_wcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| res_wcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| hbt_bcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| hbt_bcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| hbt_bcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| hbt_wcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| hbt_wcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |
| hbt_wcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a |

First cut beside it, error after its own 27 C / 1.20 V trim (K):

| corner | VDD | E -40 (K) | E 27 (K) | E 125 (K) | source |
|---|---|---|---|---|---|
| tt | 1.08 | n/a | n/a | -1.36 | recorded |
| tt | 1.2 | -0.16 | 0.00 | 0.28 | recorded |
| tt | 1.32 | n/a | n/a | n/a | recorded |
| ss | 1.08 | n/a | n/a | n/a | no 27 C / 1.20 V value |
| ss | 1.2 | n/a | n/a | n/a | no 27 C / 1.20 V value |
| ss | 1.32 | n/a | n/a | n/a | no 27 C / 1.20 V value |
| ff | 1.08 | n/a | n/a | n/a | no 27 C / 1.20 V value |
| ff | 1.2 | n/a | n/a | n/a | no 27 C / 1.20 V value |
| ff | 1.32 | n/a | n/a | n/a | no 27 C / 1.20 V value |

- Error range: -6.660 at ss / 125 C / 1.08 V to 1.105 at ss / -40 C / 1.08 V (K)
- PTAT slope: 1.960 to 2.027 mV/K (proposed row 5: >= 1)
- Smallest PTAT headroom: 0.274 at ff / 125 C / 1.08 V; smallest CTAT headroom: 0.255 at ff / -40 C / 1.08 V; values are volts (proposed: >= 0.1 V)
- Named points at 1.08 V, PTAT at +125 C: tt 0.799, ss 0.795, ff 0.805, sf n/a, fs n/a, res_bcs n/a, res_wcs n/a, hbt_bcs n/a, hbt_wcs n/a
- Named points at 1.08 V, CTAT at -40 C: tt 0.824, ss 0.824, ff 0.824, sf n/a, fs n/a, res_bcs n/a, res_wcs n/a, hbt_bcs n/a, hbt_wcs n/a

## Signed error at tt, 1.20 V

| T (C) | PTAT (V) | CTAT (V) | E (K) |
|---|---|---|---|
| -40 | 0.4749 | 0.8244 | 0.61 |
| 0 | n/a | n/a | n/a |
| 27 | 0.6098 | 0.7186 | 0.00 |
| 50 | n/a | n/a | n/a |
| 85 | n/a | n/a | n/a |
| 125 | 0.8048 | 0.5593 | -2.03 |

## Inserted-offset control: +2 mV (tt, 1.20 V)

`+2 mV` in series with the core amplifier input, inside the input chopper. Each die is trimmed at 27 C with the offset present. Hand calculation, written before the runs: the loop forces `I*R1 = dVBE + Vos`, so `E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = 181.9 uV/K`, which gives +2.37 K at -40 C and -3.46 K at +125 C. Offset-induced error = error with the offset minus error without it, same clock state. **Agreement tolerance, set before the runs: +/-0.35 K.**

| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) | within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |
|---|---|---|---|---|---|---|---|---|
| -40 | 2.37 | n/a | n/a | n/a | n/a | 0.61 | n/a | n/a |
| 125 | -3.46 | -1.63 | n/a | n/a | n/a | -2.03 | n/a | n/a |

## Inserted-offset control: +5 mV (tt, 1.20 V)

`+5 mV` in series with the core amplifier input, inside the input chopper. Each die is trimmed at 27 C with the offset present. Hand calculation, written before the runs: the loop forces `I*R1 = dVBE + Vos`, so `E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = 181.9 uV/K`, which gives +5.62 K at -40 C and -8.22 K at +125 C. Offset-induced error = error with the offset minus error without it, same clock state. **Agreement tolerance, set before the runs: +/-0.5 K.**

| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) | within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |
|---|---|---|---|---|---|---|---|---|
| -40 | 5.62 | n/a | 6.16 | n/a | n/a | 0.61 | 0.52 | -0.10 |
| 125 | -8.22 | -1.63 | -10.18 | -8.54 | yes | -2.03 | -1.92 | 0.10 |

## Buffer-offset and mirror-mismatch controls (tt, 1.20 V)

`bvos`: +2 mV at the PTAT buffer input. `mm`: output mirror `M3` 2% wider. A mirror error that is a pure current ratio is mostly removed by the 27 C gain trim, so the untrimmed shift of PTAT at 27 C is listed as well.

| case | untrimmed PTAT shift at 27 C (mV) | induced E at -40 C (K) | induced E at 125 C (K) |
|---|---|---|---|
| buffer offset, cancellation off | n/a | n/a | n/a |
| buffer offset, cancellation on | n/a | n/a | n/a |
| mirror mismatch, cancellation off | n/a | n/a | n/a |
| mirror mismatch, cancellation on | n/a | n/a | n/a |

## Supply current, ripple and settling

`IDD` includes core, buffers, startup and clock-driven switches, with the section 1 analog loads; it excludes the oscillator. Settling: time after the supply arrives until every later sequence mean of PTAT stays within +/-0.3 K of the final value (observed for 600 us).

| waveform | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) | settling (us) | units not settled |
|---|---|---|---|---|---|---|
| slow100ms | -40 | n/a | n/a | n/a | n/a | 0 |
| slow100ms | 27 | n/a | n/a | n/a | n/a | 0 |
| slow100ms | 125 | n/a | n/a | n/a | n/a | 0 |
| fast10us | -40 | 9.96 to 10.78 | 1.23 to 1.62 | 0.12 to 0.18 | 30 to 30 | 0 |
| fast10us | 27 | 10.72 to 11.37 | 1.21 to 1.67 | 0.10 to 0.17 | 30 to 30 | 0 |
| fast10us | 125 | 11.65 to 12.74 | 1.36 to 2.30 | 0.08 to 0.15 | 45 to 45 | 0 |
| brownout | -40 | n/a | n/a | n/a | n/a | 0 |
| brownout | 27 | n/a | n/a | n/a | n/a | 0 |
| brownout | 125 | n/a | n/a | n/a | n/a | 0 |

Quoted row 6 point (`tt`, 25 C, 1.20 V; nearest run 27 C where 25 C is missing): **n/a uA** (27 C: 11.01 uA) over 60 us. Largest change of a mean (PTAT or IDD) when the window is doubled, over all full-circuit units: 0.026%.

## Supply current against the budget

`IDD` is the total into the VDD pin of the reference (`por_vref`) and the core with both buffers, startup and the section 1 analog loads, averaged over 4 whole cancellation sequences; the oscillator is not in the deck. The first cut's core alone drew 6.49 uA at 27 C and 8.44 uA at 125 C (2026-12-25-tt-local). The reference alone drew 5.8 to 7.4 uA over its grid (2026-12-26-pvt-spec).

| T (C) | reference + core (uA) | vref (V) | proposed row 6 (uA) |
|---|---|---|---|
| 25 | n/a | n/a | 10 |
| 27 | 11.01 | 0.498 | 10 |
| 125 | 12.05 | 0.519 | 10 |

Other consumers of the proposed row 6 (recorded or budgeted elsewhere, not simulated here): reset path, released, ideal reference 6.35 uA; oscillator and phase divider, budget only 1.00 uA.

The 25 C quoted point is not available. Measured subtotal (reference + core, 27 C): 11.01 uA. Macro estimate (that subtotal plus the figures above, not a measurement): 18.36 uA. **The measured subtotal alone exceeds 10 uA: row 6 is not met by this design.**


## First cut: the 1.08 V error at 125 C by term

The frozen first cut (`a72ccdf`, sha256 `0f9621e996aa`) at `tt`, 125 C, with the trim of its recorded 27 C / 1.20 V point (0.6032 V). Each variant replaces one limit by an ideal element (breakdown.py); its share is the supply-induced error it removes: [E(1.08 V) - E(1.20 V)] of the first cut minus the same difference of the variant. The loop-gain term is also read directly from the recorded residual V(a) - V(b) (`ab`), which enters the PTAT as -R2/R1 * d(ab).

| variant | idealised | E 125 C, 1.08 V (K) | E 125 C, 1.20 V (K) | supply-induced (K) | share (K) |
|---|---|---|---|---|---|
| `fc` | none | -1.36 | 0.28 | -1.65 | 0.00 |
| `fc_cascode` | cascode | -0.16 | 0.45 | -0.61 | -1.03 |
| `fc_gain` | gain | n/a | n/a | n/a | n/a |
| `fc_buffer` | buffer | -0.30 | n/a | n/a | n/a |
| `fc_switch` | switch | -1.26 | n/a | n/a | n/a |

Single-supply observations (not supply-induced shares, and not in the sum below): `fc_buffer` changes E at 1.08 V by +1.06 K; `fc_switch` changes E at 1.08 V by +0.10 K.

No share is attributed to loop gain: `fc_gain` adds 10 V/V to the amplifier's transfer, and no run shows it cutting |V(a) - V(b)| to 0.2 of the unmodified value at both supplies.

Residual V(a) - V(b) of the first cut at 125 C: -0.581 mV at 1.08 V and -0.534 mV at 1.20 V; through -11 x d(ab) that is +0.526 mV of PTAT, or +0.26 K of supply-induced error (a positive value opposes the cascode term).

Total supply-induced error of the first cut at 125 C: -1.65 K (recorded: -1.65 K). Sum of the shares measured at both supplies (1): -1.03 K; remainder against the total: **-0.61 K**. The shares are each measured against the unmodified first cut and need not add to the total where two limits act on the same node. No share: `fc_gain`, `fc_buffer`, `fc_switch`.

## Area of the passive devices (not laid out)

| | MIM (um2) | resistor bodies (um2) | MIM capacitance (pF) |
|---|---|---|---|
| first cut | 18352 | 1660 | 27.5 |
| second cut | 12592 | 2125 | 18.9 |

The first cut's note put its MIM at about 18 000 um2, close to half of the proposed 0.04 mm2 for the whole macro (row 7). The MIM capacitance uses the row 7 density of 1.5 fF/um2; the resistor bodies are w x l before heads and spacing.


No unit is graded. Raw per-unit ngspice output is in `2026-12-28-second-cut-reread-local/stdout.json.gz`; decks are regenerated by `run.py`.
