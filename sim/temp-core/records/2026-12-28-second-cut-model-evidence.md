# Record 2026-12-28-second-cut-model-evidence: ptat_ctat_core characterization

> **PARTIAL RECORD: 32 of 302 units have results.** `n/a` means no result (not run, or the run did not finish), not a measured failure. All of them are listed under "Units that did not finish".

## Supersedes the second-cut reread

This record supersedes `2026-12-28-second-cut-reread-local`. It uses the
stdout and report archived in `2026-12-28-second-cut-local`. The 32 verified
results and 270 missing units come from the same runs. The selected decks
and their hashes are bundled here. The second-cut numbers use a diagnostic
reference model, and the first-cut rail lift measures a combined intervention.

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
  `selft=0`. The selected-result counts are listed by solver attempt below.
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
- **First cut, 1.08 V breakdown.** The planned experiments compare the
  reported supply-induced error [E(1.08 V) - E(1.20 V)] of about -1.65 K at
  +125 C to the variants in `breakdown.py`. The analysis also estimates
  the loop residual contribution from -11 x d(ab) over supply.
- **Current.** Proposed row 6 (10 uA, whole macro) against the measured
  reference + core total at 25, 27 and 125 C; the reset path (6.35 uA) and
  oscillator (1.0 uA budget) are quoted beside it. A miss is recorded as a
  miss.

Reported against **proposed** rows 5 and 6; no ratified pass or fail.
Schematic level. **Junction (`pnpMPA`) mismatch is not modelled** (spec section 5), no device mismatch is sampled, and there are no layout parasitics, so this record states no 3-sigma accuracy.

**Second-cut reference model:** 0 schematic-model results (S), 26 diagnostic results (D). D uses `selft=0` on all three reference junctions. A number tagged [D] uses at least one diagnostic input, including the trim where applicable. The diagnostic units remain open for schematic-model retries. First-cut decks run without the reference.

- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a`
- Bias: `design/por_vref.spice`, sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`, simulated with the core in every unit (`Xref` and `Xdut` share `nbias`); the first-cut units (`fc*`) simulate the frozen `a72ccdf` core alone, sha256 `0f9621e996aa9d3c383f77f1b9fae0cc4c117ac9607192eec49f00206f76d59c`
- Corner set `spec` (spec section 4 nine corners); temperatures [-40, 27, 125] C; supplies [1.08, 1.2, 1.32] V
- `klt sim` deck-list runs and backend: retry1/fast10us: `local-parallel`
- Start state: transient `uic` from 0 V; no `.ic`, `.nodeset` or forced bias. Selected results by solver attempt: 0: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear`, 0; 1: `rshunt=1e12 cshunt=1e-15 itl4=100 method=gear` + selft=0 where a reference is present, 32; 2: `rshunt=1e12 cshunt=1e-14 itl4=100`, 0; 3: `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear`, 0; 4: `rshunt=1e11 cshunt=2e-15 itl4=100 method=gear`, 0. With the reference in the deck a unit can stop on the reference's `npn13G2` startup junction ("The temperature limiting function received NaN", the VBIC self-heating limiter), as `sim/por-vref-startup` recorded; those units are listed below with the solver's message.
- Clocks: ideal, rail-referenced; chop 200 kHz, DEM sequence 15 us. **The on-die oscillator is budgeted in the design note and not simulated.**
- Ramps: `fast10us` (0.12 V/us) and `slow100ms` (12 V/s), 2 ms hold. **In `slow100ms` the clocks are held static (chop 0, DEM state 1) during the ramp and start when the supply arrives**; a clocked 100 ms ramp is not covered. `brownout`: released 300 us, 100 ns fall to 0.30 V, 100 us, return at 0.12 V/us, 2 ms hold. These are startup checks, not the spec section 3 dip grid (no dip-window step bound).
- Averages are over 4 whole cancellation sequences at the end of the hold (more than 1 ms after the ramp).
- **Gain trim: ideal continuous gain** (not a finite code), one per corner at 27 C / 1.20 V from the `fast10us` unit, held for every temperature and supply: `E(T) = 300.15 * V(T) / V(27 C, 1.20 V) - T`. Code quantisation and saturation are not included.

## Startup

Active: |I_E(Q1)| >= 0.2 uA and |V(a) - V(b)| <= 5 mV in the final window.

| waveform | units | S results | S bias active | D results | D bias active | bias inactive (model) |
|---|---|---|---|---|---|---|
| slow100ms | 81 | 0 | 0 | 0 | 0 | none |
| fast10us | 81 | 0 | 0 | 18 | 18 | none |
| brownout | 81 | 0 | 0 | 0 | 0 | none |

## Units that did not finish

270 of 302 units have no result. A unit that stopped is not a measured failure and is not a pass. Each is listed with the attempt status and solver diagnostic where one was recorded. An output is used only if its recorded deck and stdout hashes match.

- **not run** (260): `fc_fast10us_ff_125_108`, `fc_fast10us_ff_125_120`, `fc_fast10us_ff_125_132`, `fc_fast10us_ff_27_108`, `fc_fast10us_ff_27_120`, `fc_fast10us_ff_27_132`, `fc_fast10us_ff_m40_108`, `fc_fast10us_ff_m40_120`, `fc_fast10us_ff_m40_132`, `fc_fast10us_ss_125_108`, `fc_fast10us_ss_125_120`, `fc_fast10us_ss_125_132`, `fc_fast10us_ss_27_108`, `fc_fast10us_ss_27_120`, `fc_fast10us_ss_27_132`, `fc_fast10us_ss_m40_108`, `fc_fast10us_ss_m40_120`, `fc_fast10us_ss_m40_132`, `full_brownout_ff_125_108`, `full_brownout_ff_125_120`, `full_brownout_ff_125_132`, `full_brownout_ff_27_108`, `full_brownout_ff_27_120`, `full_brownout_ff_27_132`, `full_brownout_ff_m40_108`, `full_brownout_ff_m40_120`, `full_brownout_ff_m40_132`, `full_brownout_fs_125_108`, `full_brownout_fs_125_120`, `full_brownout_fs_125_132`, `full_brownout_fs_27_108`, `full_brownout_fs_27_120`, `full_brownout_fs_27_132`, `full_brownout_fs_m40_108`, `full_brownout_fs_m40_120`, `full_brownout_fs_m40_132`, `full_brownout_hbt_bcs_125_108`, `full_brownout_hbt_bcs_125_120`, `full_brownout_hbt_bcs_125_132`, `full_brownout_hbt_bcs_27_108`, `full_brownout_hbt_bcs_27_120`, `full_brownout_hbt_bcs_27_132`, `full_brownout_hbt_bcs_m40_108`, `full_brownout_hbt_bcs_m40_120`, `full_brownout_hbt_bcs_m40_132`, `full_brownout_hbt_wcs_125_108`, `full_brownout_hbt_wcs_125_120`, `full_brownout_hbt_wcs_125_132`, `full_brownout_hbt_wcs_27_108`, `full_brownout_hbt_wcs_27_120`, `full_brownout_hbt_wcs_27_132`, `full_brownout_hbt_wcs_m40_108`, `full_brownout_hbt_wcs_m40_120`, `full_brownout_hbt_wcs_m40_132`, `full_brownout_res_bcs_125_108`, `full_brownout_res_bcs_125_120`, `full_brownout_res_bcs_125_132`, `full_brownout_res_bcs_27_108`, `full_brownout_res_bcs_27_120`, `full_brownout_res_bcs_27_132`, `full_brownout_res_bcs_m40_108`, `full_brownout_res_bcs_m40_120`, `full_brownout_res_bcs_m40_132`, `full_brownout_res_wcs_125_108`, `full_brownout_res_wcs_125_120`, `full_brownout_res_wcs_125_132`, `full_brownout_res_wcs_27_108`, `full_brownout_res_wcs_27_120`, `full_brownout_res_wcs_27_132`, `full_brownout_res_wcs_m40_108`, `full_brownout_res_wcs_m40_120`, `full_brownout_res_wcs_m40_132`, `full_brownout_sf_125_108`, `full_brownout_sf_125_120`, `full_brownout_sf_125_132`, `full_brownout_sf_27_108`, `full_brownout_sf_27_120`, `full_brownout_sf_27_132`, `full_brownout_sf_m40_108`, `full_brownout_sf_m40_120`, `full_brownout_sf_m40_132`, `full_brownout_ss_125_108`, `full_brownout_ss_125_120`, `full_brownout_ss_125_132`, `full_brownout_ss_27_108`, `full_brownout_ss_27_120`, `full_brownout_ss_27_132`, `full_brownout_ss_m40_108`, `full_brownout_ss_m40_120`, `full_brownout_ss_m40_132`, `full_brownout_tt_125_108`, `full_brownout_tt_125_120`, `full_brownout_tt_125_132`, `full_brownout_tt_27_108`, `full_brownout_tt_27_120`, `full_brownout_tt_27_132`, `full_brownout_tt_m40_120`, `full_brownout_tt_m40_132`, `full_fast10us_ff_125_132`, `full_fast10us_ff_27_108`, `full_fast10us_ff_27_132`, `full_fast10us_ff_m40_132`, `full_fast10us_fs_125_108`, `full_fast10us_fs_125_120`, `full_fast10us_fs_125_132`, `full_fast10us_fs_27_108`, `full_fast10us_fs_27_120`, `full_fast10us_fs_27_132`, `full_fast10us_fs_m40_108`, `full_fast10us_fs_m40_120`, `full_fast10us_fs_m40_132`, `full_fast10us_hbt_bcs_125_108`, `full_fast10us_hbt_bcs_125_120`, `full_fast10us_hbt_bcs_125_132`, `full_fast10us_hbt_bcs_27_108`, `full_fast10us_hbt_bcs_27_120`, `full_fast10us_hbt_bcs_27_132`, `full_fast10us_hbt_bcs_m40_108`, `full_fast10us_hbt_bcs_m40_120`, `full_fast10us_hbt_bcs_m40_132`, `full_fast10us_hbt_wcs_125_108`, `full_fast10us_hbt_wcs_125_120`, `full_fast10us_hbt_wcs_125_132`, `full_fast10us_hbt_wcs_27_108`, `full_fast10us_hbt_wcs_27_120`, `full_fast10us_hbt_wcs_27_132`, `full_fast10us_hbt_wcs_m40_108`, `full_fast10us_hbt_wcs_m40_120`, `full_fast10us_hbt_wcs_m40_132`, `full_fast10us_res_bcs_125_108`, `full_fast10us_res_bcs_125_120`, `full_fast10us_res_bcs_125_132`, `full_fast10us_res_bcs_27_108`, `full_fast10us_res_bcs_27_120`, `full_fast10us_res_bcs_27_132`, `full_fast10us_res_bcs_m40_108`, `full_fast10us_res_bcs_m40_120`, `full_fast10us_res_bcs_m40_132`, `full_fast10us_res_wcs_125_108`, `full_fast10us_res_wcs_125_120`, `full_fast10us_res_wcs_125_132`, `full_fast10us_res_wcs_27_108`, `full_fast10us_res_wcs_27_120`, `full_fast10us_res_wcs_27_132`, `full_fast10us_res_wcs_m40_108`, `full_fast10us_res_wcs_m40_120`, `full_fast10us_res_wcs_m40_132`, `full_fast10us_sf_125_108`, `full_fast10us_sf_125_120`, `full_fast10us_sf_125_132`, `full_fast10us_sf_27_108`, `full_fast10us_sf_27_120`, `full_fast10us_sf_27_132`, `full_fast10us_sf_m40_108`, `full_fast10us_sf_m40_120`, `full_fast10us_sf_m40_132`, `full_fast10us_ss_125_132`, `full_fast10us_ss_27_108`, `full_fast10us_ss_27_132`, `full_fast10us_ss_m40_132`, `full_fast10us_tt_0_120`, `full_fast10us_tt_50_120`, `full_fast10us_tt_85_120`, `full_slow100ms_ff_125_108`, `full_slow100ms_ff_125_120`, `full_slow100ms_ff_125_132`, `full_slow100ms_ff_27_108`, `full_slow100ms_ff_27_120`, `full_slow100ms_ff_27_132`, `full_slow100ms_ff_m40_108`, `full_slow100ms_ff_m40_120`, `full_slow100ms_ff_m40_132`, `full_slow100ms_fs_125_108`, `full_slow100ms_fs_125_120`, `full_slow100ms_fs_125_132`, `full_slow100ms_fs_27_108`, `full_slow100ms_fs_27_120`, `full_slow100ms_fs_27_132`, `full_slow100ms_fs_m40_108`, `full_slow100ms_fs_m40_120`, `full_slow100ms_fs_m40_132`, `full_slow100ms_hbt_bcs_125_108`, `full_slow100ms_hbt_bcs_125_120`, `full_slow100ms_hbt_bcs_125_132`, `full_slow100ms_hbt_bcs_27_108`, `full_slow100ms_hbt_bcs_27_120`, `full_slow100ms_hbt_bcs_27_132`, `full_slow100ms_hbt_bcs_m40_108`, `full_slow100ms_hbt_bcs_m40_120`, `full_slow100ms_hbt_bcs_m40_132`, `full_slow100ms_hbt_wcs_125_108`, `full_slow100ms_hbt_wcs_125_120`, `full_slow100ms_hbt_wcs_125_132`, `full_slow100ms_hbt_wcs_27_108`, `full_slow100ms_hbt_wcs_27_120`, `full_slow100ms_hbt_wcs_27_132`, `full_slow100ms_hbt_wcs_m40_108`, `full_slow100ms_hbt_wcs_m40_120`, `full_slow100ms_hbt_wcs_m40_132`, `full_slow100ms_res_bcs_125_108`, `full_slow100ms_res_bcs_125_120`, `full_slow100ms_res_bcs_125_132`, `full_slow100ms_res_bcs_27_108`, `full_slow100ms_res_bcs_27_120`, `full_slow100ms_res_bcs_27_132`, `full_slow100ms_res_bcs_m40_108`, `full_slow100ms_res_bcs_m40_120`, `full_slow100ms_res_bcs_m40_132`, `full_slow100ms_res_wcs_125_108`, `full_slow100ms_res_wcs_125_120`, `full_slow100ms_res_wcs_125_132`, `full_slow100ms_res_wcs_27_108`, `full_slow100ms_res_wcs_27_120`, `full_slow100ms_res_wcs_27_132`, `full_slow100ms_res_wcs_m40_108`, `full_slow100ms_res_wcs_m40_120`, `full_slow100ms_res_wcs_m40_132`, `full_slow100ms_sf_125_108`, `full_slow100ms_sf_125_120`, `full_slow100ms_sf_125_132`, `full_slow100ms_sf_27_108`, `full_slow100ms_sf_27_120`, `full_slow100ms_sf_27_132`, `full_slow100ms_sf_m40_108`, `full_slow100ms_sf_m40_120`, `full_slow100ms_sf_m40_132`, `full_slow100ms_ss_125_108`, `full_slow100ms_ss_125_120`, `full_slow100ms_ss_125_132`, `full_slow100ms_ss_27_108`, `full_slow100ms_ss_27_120`, `full_slow100ms_ss_27_132`, `full_slow100ms_ss_m40_108`, `full_slow100ms_ss_m40_120`, `full_slow100ms_ss_m40_132`, `full_slow100ms_tt_125_108`, `full_slow100ms_tt_125_120`, `full_slow100ms_tt_125_132`, `full_slow100ms_tt_27_108`, `full_slow100ms_tt_27_132`, `full_slow100ms_tt_m40_120`, `full_slow100ms_tt_m40_132`, `off_bvos_ctrl_tt_125_120`, `off_bvos_ctrl_tt_27_120`, `off_bvos_ctrl_tt_m40_120`, `off_mm_ctrl_tt_125_120`, `off_mm_ctrl_tt_27_120`, `off_mm_ctrl_tt_m40_120`, `off_vos_ctrl_tt_125_120`, `off_vos_ctrl_tt_27_120`, `off_vos_ctrl_tt_m40_120`, `on_bvos_ctrl_tt_125_120`, `on_bvos_ctrl_tt_27_120`, `on_bvos_ctrl_tt_m40_120`, `on_mm_ctrl_tt_125_120`, `on_mm_ctrl_tt_27_120`, `on_mm_ctrl_tt_m40_120`, `on_vos_ctrl_tt_125_120`, `on_vos_ctrl_tt_27_120`, `on_vos_ctrl_tt_m40_120`
- **attempt status `interrupted`** (2): `full_brownout_tt_m40_108`, `full_slow100ms_tt_m40_108`
- **attempt status `interrupted`; output not accepted (attempt 1: no deck hash recorded)** (2): `fc_gain_fast10us_tt_125_120`, `fc_switch_fast10us_tt_125_120`
- **attempt status `manual`** (1): `full_slow100ms_tt_27_120`
- **attempt status `error`, timestep too small at 6.03e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `full_fast10us_ss_m40_120`
- **attempt status `error`, timestep too small at 0.00023 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `full_fast10us_tt_25_120`
- **attempt status `error`, timestep too small at 7.47e-06 s, trouble with node "ptat"; output not accepted (attempt 1: stdout differs from the reported hash)** (1): `off_ctrl_tt_m40_120`
- **attempt status `error`, timestep too small at 7.96e-05 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_gain_fast10us_tt_125_108`
- **attempt status `error`, timestep too small at 6.51e-06 s, trouble with xdut.xq1:pnpmpa_mod-instance q.xdut.xq1.qpnpmpa** (1): `fc_buffer_fast10us_tt_125_120`

Brown-out detail over the units that ran: I_E(Q1) before the dip n/a uA, at the 0.30 V bottom n/a uA.

## PTAT, CTAT and temperature error at every point

Values from `fast10us`. Slope is (V(125) - V(-40)) / 165 K at that supply. `curv` is PTAT at 27 C minus the straight line through the -40 and 125 C points (CTAT likewise). Headroom is min(V, VDD - V) less half the peak-to-peak ripple.

The first-cut table uses its own 27 C / 1.20 V trim (recorded tt values or reruns of the frozen netlist at ss and ff). At +125 C, the second-cut table gives the `pt`-branch cascode's drain-source voltage `sp - pt` (mV): below about 0.1 V at 125 C the cascode no longer pins the output mirror's drain to the other two.

Second cut:

| corner | VDD | PTAT -40/27/125 (V) | slope (mV/K) | PTAT curv (mV) | E -40 (K) | E 27 (K) | E 125 (K) | CTAT -40/27/125 (V) | CTAT slope (mV/K) | CTAT curv (mV) | PTAT headroom (V) | CTAT headroom (V) | cascode sp-pt at 125 C (mV) | model -40/27/125 (trim) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tt | 1.08 | 0.476/0.611/0.799 | 1.960 | 3.91 | 0.91 | 0.46 | -4.93 | 0.824/0.718/0.559 | -1.607 | 1.89 | 0.280 | 0.256 | 143 | D/D/D (D) |
| tt | 1.2 | 0.475/0.610/0.805 | 1.999 | 0.93 | 0.61 | 0.00 | -2.03 | 0.824/0.719/0.559 | -1.607 | 1.84 | 0.394 | 0.376 | 254 | D/D/D (D) |
| tt | 1.32 | 0.474/0.608/0.804 | 1.998 | 0.29 | 0.16 | -0.79 | -2.54 | 0.825/0.719/0.560 | -1.606 | 1.84 | 0.473 | 0.495 | 367 | D/D/D (D) |
| ss | 1.08 | 0.476/n/a/0.795 | n/a | n/a | 1.11 | n/a | -6.66 | 0.824/n/a/0.559 | n/a | n/a | n/a | n/a | 171 | D/—/D (D) |
| ss | 1.2 | n/a/0.610/0.803 | n/a | n/a | n/a | 0.00 | -2.91 | n/a/0.718/0.559 | n/a | n/a | n/a | n/a | 282 | —/D/D (D) |
| ss | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (D) |
| ff | 1.08 | 0.475/n/a/0.805 | n/a | n/a | 0.80 | n/a | -1.93 | 0.824/n/a/0.559 | n/a | n/a | n/a | n/a | 106 | D/—/D (D) |
| ff | 1.2 | 0.475/0.610/0.809 | 2.027 | -0.82 | 0.54 | 0.00 | 0.20 | 0.825/0.719/0.560 | -1.605 | 1.80 | 0.390 | 0.375 | 215 | D/D/D (D) |
| ff | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (D) |
| sf | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| sf | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| sf | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| fs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| fs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| fs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| res_bcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| res_bcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| res_bcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| res_wcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| res_wcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| res_wcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| hbt_bcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| hbt_bcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| hbt_bcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| hbt_wcs | 1.08 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| hbt_wcs | 1.2 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |
| hbt_wcs | 1.32 | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | n/a/n/a/n/a | n/a | n/a | n/a | n/a | n/a | —/—/— (—) |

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

- Error range: -6.660 at ss / 125 C / 1.08 V [D] to 1.105 at ss / -40 C / 1.08 V [D] (K)
- PTAT slope: 1.960 to 2.027 [D] mV/K (proposed row 5: >= 1)
- Smallest PTAT headroom: 0.274 at ff / 125 C / 1.08 V [D]; smallest CTAT headroom: 0.255 at ff / -40 C / 1.08 V [D]; values are volts (proposed: >= 0.1 V)
- Named points at 1.08 V, PTAT at +125 C: tt 0.799 [D], ss 0.795 [D], ff 0.805 [D], sf n/a, fs n/a, res_bcs n/a, res_wcs n/a, hbt_bcs n/a, hbt_wcs n/a
- Named points at 1.08 V, CTAT at -40 C: tt 0.824 [D], ss 0.824 [D], ff 0.824 [D], sf n/a, fs n/a, res_bcs n/a, res_wcs n/a, hbt_bcs n/a, hbt_wcs n/a

## Signed error at tt, 1.20 V

| T (C) | PTAT (V) | CTAT (V) | E (K) | model (trim) |
|---|---|---|---|---|
| -40 | 0.4749 | 0.8244 | 0.61 | D (D) |
| 0 | n/a | n/a | n/a | — (D) |
| 27 | 0.6098 | 0.7186 | 0.00 | D (D) |
| 50 | n/a | n/a | n/a | — (D) |
| 85 | n/a | n/a | n/a | — (D) |
| 125 | 0.8048 | 0.5593 | -2.03 | D (D) |

## Inserted-offset control: +2 mV (tt, 1.20 V)

`+2 mV` in series with the core amplifier input, inside the input chopper. Each die is trimmed at 27 C with the offset present. Hand calculation, written before the runs: the loop forces `I*R1 = dVBE + Vos`, so `E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = 181.9 uV/K`, which gives +2.37 K at -40 C and -3.46 K at +125 C. Offset-induced error = error with the offset minus error without it, same clock state. **Agreement tolerance, set before the runs: +/-0.35 K.**

| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) | within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |
|---|---|---|---|---|---|---|---|---|
| -40 | 2.37 | n/a | n/a | n/a | n/a | 0.61 [D] | n/a | n/a |
| 125 | -3.46 | -1.63 [D] | n/a | n/a | n/a | -2.03 [D] | n/a | n/a |

## Inserted-offset control: +5 mV (tt, 1.20 V)

`+5 mV` in series with the core amplifier input, inside the input chopper. Each die is trimmed at 27 C with the offset present. Hand calculation, written before the runs: the loop forces `I*R1 = dVBE + Vos`, so `E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = 181.9 uV/K`, which gives +5.62 K at -40 C and -8.22 K at +125 C. Offset-induced error = error with the offset minus error without it, same clock state. **Agreement tolerance, set before the runs: +/-0.5 K.**

| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) | within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |
|---|---|---|---|---|---|---|---|---|
| -40 | 5.62 | n/a | 6.16 [D] | n/a | n/a | 0.61 [D] | 0.52 [D] | -0.10 [D] |
| 125 | -8.22 | -1.63 [D] | -10.18 [D] | -8.54 [D] | yes [D] | -2.03 [D] | -1.92 [D] | 0.10 [D] |

## Buffer-offset and mirror-mismatch controls (tt, 1.20 V)

`bvos`: +2 mV at the PTAT buffer input. `mm`: output mirror `M3` 2% wider. A mirror error that is a pure current ratio is mostly removed by the 27 C gain trim, so the untrimmed shift of PTAT at 27 C is listed as well.

| case | untrimmed PTAT shift at 27 C (mV) | induced E at -40 C (K) | induced E at 125 C (K) |
|---|---|---|---|
| buffer offset, cancellation off | n/a | n/a | n/a |
| buffer offset, cancellation on | n/a | n/a | n/a |
| mirror mismatch, cancellation off | n/a | n/a | n/a |
| mirror mismatch, cancellation on | n/a | n/a | n/a |

## Supply current, ripple and settling

`IDD` includes the reference, core, buffers, startup and clock-driven switches, with the section 1 analog loads; it excludes the oscillator. Settling: time after the supply arrives until every later sequence mean of PTAT stays within +/-0.3 K of the final value (observed for 600 us).

| waveform | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) | settling (us) | units not settled | S/D results |
|---|---|---|---|---|---|---|---|
| slow100ms | -40 | n/a | n/a | n/a | n/a | 0 | 0/0 |
| slow100ms | 27 | n/a | n/a | n/a | n/a | 0 | 0/0 |
| slow100ms | 125 | n/a | n/a | n/a | n/a | 0 | 0/0 |
| fast10us | -40 | 9.96 to 10.78 | 1.23 to 1.62 | 0.12 to 0.18 | 30 to 30 | 0 | 0/6 |
| fast10us | 27 | 10.72 to 11.37 | 1.21 to 1.67 | 0.10 to 0.17 | 30 to 30 | 0 | 0/5 |
| fast10us | 125 | 11.65 to 12.74 | 1.36 to 2.30 | 0.08 to 0.15 | 45 to 45 | 0 | 0/7 |
| brownout | -40 | n/a | n/a | n/a | n/a | 0 | 0/0 |
| brownout | 27 | n/a | n/a | n/a | n/a | 0 | 0/0 |
| brownout | 125 | n/a | n/a | n/a | n/a | 0 | 0/0 |

Quoted row 6 point (`tt`, 25 C, 1.20 V; nearest run 27 C where 25 C is missing): **n/a uA** (27 C: 11.01 [D] uA) over 60 us. Largest change of a mean (PTAT or IDD) when the window is doubled, over all full-circuit units: 0.026% [D].

## Supply current against the budget

`IDD` is the total into the VDD pin of the reference (`por_vref`) and the core with both buffers, startup and the section 1 analog loads, averaged over 4 whole cancellation sequences; the oscillator is not in the deck. The first cut's core alone drew 6.49 uA at 27 C and 8.44 uA at 125 C (2026-12-25-tt-local). The reference alone drew 5.8 to 7.4 uA over its grid (2026-12-26-pvt-spec).

| T (C) | reference + core (uA) | vref (V) | proposed row 6 (uA) | model |
|---|---|---|---|---|
| 25 | n/a | n/a | 10 | — |
| 27 | 11.01 | 0.498 | 10 | D |
| 125 | 12.05 | 0.519 | 10 | D |

Other consumers of the proposed row 6 (recorded or budgeted elsewhere, not simulated here): reset path, released, ideal reference 6.35 uA; oscillator and phase divider, budget only 1.00 uA.

The 25 C quoted point is not available. Measured subtotal (reference + core, 27 C): 11.01 uA [D]. Macro estimate (that subtotal plus the figures above, not a measurement): 18.36 uA [D]. The diagnostic subtotal exceeds 10 uA and the estimate exceeds it. The schematic-model subtotal is still open at this point.


## First cut: the 1.08 V error at 125 C by term

The frozen first cut (`a72ccdf`, sha256 `0f9621e996aa`) at `tt`, 125 C, with the trim of its recorded 27 C / 1.20 V point (0.6032 V). The paired effect is [E(1.08 V) - E(1.20 V)] of the first cut minus the same difference of the variant. `fc_cascode` raises the mirror, cascodes, bias copy, startup and amplifier PMOS rail by 0.24 V. The paired effect of that intervention covers all of those changes. An individual cascode-headroom share remains unassigned.

| variant | experiment | E 125 C, 1.08 V (K) | E 125 C, 1.20 V (K) | supply-induced (K) | paired effect (K) |
|---|---|---|---|---|---|
| `fc` | none | -1.36 | 0.28 | -1.65 | n/a |
| `fc_cascode` | combined PMOS rail lift | -0.16 | 0.45 | -0.61 | -1.03 |
| `fc_gain` | gain | n/a | n/a | n/a | n/a |
| `fc_buffer` | buffer | -0.30 | n/a | n/a | n/a |
| `fc_switch` | switch | -1.26 | n/a | n/a | n/a |

At a single supply: `fc_buffer` changes E at 1.08 V by +1.06 K; `fc_switch` changes E at 1.08 V by +0.10 K.

No share is attributed to loop gain: `fc_gain` adds 10 V/V to the amplifier's transfer, and no run shows it cutting |V(a) - V(b)| to 0.2 of the unmodified value at both supplies.

Loop residual change, unmodified first cut: d(V(a) - V(b)) = -47.78 uV from 1.20 V to 1.08 V. Via -11 x d(ab), this contributes +0.26 K to the supply-induced error.

Loop residual change, combined rail lift: d(V(a) - V(b)) = -18.17 uV from 1.20 V to 1.08 V. Via -11 x d(ab), this contributes +0.10 K to the supply-induced error.

Total supply-induced error of the first cut at 125 C: -1.65 K (recorded: -1.65 K). Sum of isolated shares (0): +0.00 K. **Unassigned to individual terms: -1.65 K.**
The combined rail lift accounts for -1.03 K as one intervention, leaving -0.61 K after subtracting that effect alone.
Individual shares are also unavailable for `fc_gain`, `fc_buffer`, `fc_switch`.

## Area of the passive devices (not laid out)

| | MIM (um2) | resistor bodies (um2) | MIM capacitance (pF) |
|---|---|---|---|
| first cut | 18352 | 1660 | 27.5 |
| second cut | 12592 | 2125 | 18.9 |

The first cut's note put its MIM at about 18 000 um2, close to half of the proposed 0.04 mm2 for the whole macro (row 7). The MIM capacitance uses the row 7 density of 1.5 fF/um2; the resistor bodies are w x l before heads and spacing.


No unit is graded. `stdout.json.gz` has each unit's transcript in reversible UTF-8 (Python `surrogateescape`). `selected.json.gz` has each selected unit's solver attempt, deck text and reported SHA-256 hashes of the deck and stdout. A superseded diagnostic run is retained as `diagnostic_result` with its own transcript and hashes. Both files are in `2026-12-28-second-cut-model-evidence/`.
