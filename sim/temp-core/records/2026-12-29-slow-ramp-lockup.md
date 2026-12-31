# Record 2026-12-29-slow-ramp-lockup: second loop state of the temperature core (issue #136)

Schematic level: no mismatch sampling, no parasitics, ideal clocks, ideal gain trim. No unit is graded against a ratified bound; no spec row changes. This supersedes the current-netlist numbers of `2026-12-29-buffer-resize` for the points listed here only.

## Read this first

- The lock-up point is gone in the DC sweeps run (`tt`, `ss`, `ff` at -40 C / 1.08 V), and `full_slow100ms_tt_m40_108` ends active.
- **The fix costs accuracy.** At `tt`, 125 C the error after trim is about -3.5 K (1.08 V) and -3.7 K (1.20 V), against -0.31 and -0.99 K before. Both are outside the proposed +/-3 K.
- **The 81-unit slow grid is not covered.** The fleet refused every submission. Only the named units below were run, one at a time on the dispatch worker. `ss` and `ff` slow ramps did not finish.
- **Verdict: measured FAIL (operator ruling on PR #143, 2026-12-31).** 125 C error after trim: FAIL against the proposed, unratified +/-3 K (`tt`, -3.46 K at 1.08 V, -3.73 K at 1.20 V). `ss` and `ff` slow ramps: FAIL, not shown to pass; the units attempted gave no end state (solver stopped) and the rest were not run. No target changes.

## The state before the fix

From `2026-12-29-buffer-resize` (netlist `e084f255`, unit `full_slow100ms_tt_m40_108`, attempt 0, schematic model): I_E(Q1) 5.922 uA, V(a) - V(b) -173.09 mV, `pt` 1.070 V. It was not rerun here. The same netlist is frozen as `sim/temp-core/lockup/ptat_ctat_core-e084f25.spice`.

## Mechanism

The DC sweep of `vg` (table at the end) has three operating points at `tt`, -40 C, 1.08 V on the old netlist: stable at `vg` 0.305 V (the lock-up, V(a) - V(b) -173 mV), unstable at 0.565 V, stable at 0.695 V (intended). `ss` and `ff` show the same pattern.

Node voltages of the old netlist near the lock-up point (`vg` forced to 0.30 V): `a` 0.881 V, `b` 1.055 V, amplifier tail 0.297 V, load diode node 0.302 V, output-side drain 0.305 V.

- The inputs differ by 174 mV in the direction that should raise `vg`.
- All three amplifier drain/source nodes are within 8 mV of each other: the NMOS pair has no drain-source voltage, so the output follows the tail and not the inputs.
- The tail current was a copy of the mirror current (MPC, MND). Low `vg` makes that current large, which keeps the diode node and the tail low, which keeps `vg` low.
- The startup detector sees current flowing and stays off.

The fix below removes the lock-up point, which supports the current-copying tail as the cause. How the slow ramp chooses this state over the intended one (the startup pulling `vg` low while the supply is low) was **not** verified by a separate experiment.

## Fix

The gate of the amplifier tail device XAMT moves from the mirror copy to `nbias` (the reference bias). MPC and MND, which drove only that gate, are removed. Device sizes are unchanged.

Rejected: an over-current limiter in the startup block. It removed the state in the DC sweep, but it also clamped the core at low supply (its sense device does not copy the mirror while the mirror is in triode) and its transient stopped as the reference turned on.

## Solver

With the core in the intended state at the end of the ramp, `full_slow100ms_tt_m40_108` stopped on the reference's `npn13G2` junctions as the clocks started, on solver attempts 0 to 4. The old netlist had not met this because its core sat locked while the clocks ran. Attempt 5 (added here to `run.SOLVERS`: `cshunt=1e-13`, 20 us maximum step on the slow ramp, self-heating kept) finishes it. `cshunt` puts 100 fF on every node; it is a solver aid, and results that need it carry it as a condition.

## Cost: the first stage's current no longer tracks temperature

The old tail was a copy of the mirror current, which rises with temperature. The reference bias does not rise the same way. Same units, `tt`, before (`2026-12-29-buffer-resize`, netlist `e084f255`) and after:

| point | V(a) - V(b) before (mV) | after (mV) | `ptat` before (V) | after (V) |
|---|---|---|---|---|
| -40 C, 1.08 V | -0.91 | -1.25 | 0.47667 | 0.48066 |
| 27 C, 1.20 V (trim point) | -0.99 | -1.07 | 0.61169 | 0.61258 |
| 125 C, 1.08 V | -1.41 | -0.93 | 0.81078 | 0.80553 |
| 125 C, 1.20 V | -1.25 | -0.85 | 0.80939 | 0.80497 |

The `ptat` changes have the sign and about the size of -11 (R2/R1) times the change in V(a) - V(b). That is an arithmetic check, not an isolating experiment. Changing only XAMT's width would not give the tail the old temperature slope (an estimate, not simulated). Recovering the accuracy needs a tail that follows the mirror current in normal operation and is bounded away from it; none is designed or tested here.

The error table below has only the points that were run. The other 27-point entries of `2026-12-29-buffer-resize`, its 5 mV offset control and the first-cut comparisons are **not** re-established for this netlist.

## Fleet

Submissions on 2026-12-29 between about 18:45 and 20:57 UTC were refused `batch_no_capacity` or `batch_concurrency_cap`, after capacity waits of up to 3600 s; a client that gave up reported `batch_launch_unknown`. The queued jobs were cancelled. To complete the grid: `lockup.py submit OUT 5`, then `lockup.py dc OUT`.

## Netlists

| netlist | sha256 |
|---|---|
| `sim/temp-core/lockup/ptat_ctat_core-e084f25.spice` | `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba` |
| `design/ptat_ctat_core.spice` | `72b18554576faf35932486cfed5ba02c08f49f1ff87428dad63481b326d23733` |
| `design/por_vref.spice` | `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62` |

## Transients

10 of 111 units have results (10 active). S is the schematic model, D diagnostic (`selft=0` on the reference junctions). Active: |I_E(Q1)| >= 0.2 uA and |V(a) - V(b)| <= 5 mV in the final window.

### `slow100ms`, 81 units

| unit | result | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | pt (V) | note |
|---|---|---|---|---|---|---|
| `full_slow100ms_tt_m40_108` | active | S | 0.415 | -1.34 | 0.482 |  |
| `full_slow100ms_tt_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_tt_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_m40_108` | did not finish | n/a | n/a | n/a | n/a | attempt status `error`, timestep too small at 0.0902 s, trouble with xref.xq3:npn13g2_nx_vbic-instance q.xref.xq3.qnpn13g2 |
| `full_slow100ms_ss_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ss_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_m40_108` | did not finish | n/a | n/a | n/a | n/a | attempt status `error`, timestep too small at 0.0726 s, trouble with xref.xq3:npn13g2_nx_vbic-instance q.xref.xq3.qnpn13g2 |
| `full_slow100ms_ff_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_ff_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_m40_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_sf_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_m40_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_fs_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_m40_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_bcs_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_m40_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_res_wcs_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_m40_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_bcs_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_m40_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_slow100ms_hbt_wcs_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |

### `fast10us` and brown-out

| unit | result | model | I_E(Q1) (uA) | V(a) - V(b) (mV) | pt (V) | note |
|---|---|---|---|---|---|---|
| `full_fast10us_tt_m40_108` | active | S | 0.414 | -1.25 | 0.481 |  |
| `full_fast10us_tt_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_tt_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_tt_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_tt_27_120` | active | S | 0.523 | -1.07 | 0.613 |  |
| `full_fast10us_tt_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_tt_125_108` | active | S | 0.674 | -0.93 | 0.805 |  |
| `full_fast10us_tt_125_120` | active | S | 0.674 | -0.85 | 0.805 |  |
| `full_fast10us_tt_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_m40_108` | active | S | 0.413 | -1.17 | 0.480 |  |
| `full_fast10us_ss_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ss_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_m40_108` | active | S | 0.415 | -1.28 | 0.481 |  |
| `full_fast10us_ff_m40_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_m40_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_27_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_27_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_27_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_125_108` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_125_120` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_fast10us_ff_125_132` | did not finish | n/a | n/a | n/a | n/a | not run: batch submission refused (`batch_launch_unknown`) |
| `full_brownout_tt_m40_108` | active | S | 0.415 | -1.35 | 0.482 |  |
| `full_brownout_ss_m40_108` | active | S | 0.413 | -1.17 | 0.480 |  |
| `full_brownout_ff_m40_108` | active | S | 0.415 | -1.28 | 0.481 |  |

## Error after trim (K), `fast10us`, fixed netlist

One ideal gain trim per corner at its 27 C / 1.20 V point.

| corner | T (C) | VDD | fixed netlist |
|---|---|---|---|
| tt | -40 | 1.08 | +2.36 S |
| tt | -40 | 1.20 | n/a |
| tt | -40 | 1.32 | n/a |
| tt | 27 | 1.08 | n/a |
| tt | 27 | 1.20 | +0.00 S |
| tt | 27 | 1.32 | n/a |
| tt | 125 | 1.08 | -3.46 S |
| tt | 125 | 1.20 | -3.73 S |
| tt | 125 | 1.32 | n/a |
| ss | -40 | 1.08 | n/a |
| ss | -40 | 1.20 | n/a |
| ss | -40 | 1.32 | n/a |
| ss | 27 | 1.08 | n/a |
| ss | 27 | 1.20 | n/a |
| ss | 27 | 1.32 | n/a |
| ss | 125 | 1.08 | n/a |
| ss | 125 | 1.20 | n/a |
| ss | 125 | 1.32 | n/a |
| ff | -40 | 1.08 | n/a |
| ff | -40 | 1.20 | n/a |
| ff | -40 | 1.32 | n/a |
| ff | 27 | 1.08 | n/a |
| ff | 27 | 1.20 | n/a |
| ff | 27 | 1.32 | n/a |
| ff | 125 | 1.08 | n/a |
| ff | 125 | 1.20 | n/a |
| ff | 125 | 1.32 | n/a |

Supply current, `tt`, 1.20 V (reference + core + buffers): 27 C 10.73 uA, 125 C 11.49 uA.

## Operating points of the loop (`vg` swept, DC, diagnostic)

Each entry is one sign change of the current driven into `vg`.

| point | before: vg (V), a-b (mV) of each operating point | after |
|---|---|---|
| ff -40 C 1.08 V | 0.330, -169.4; 0.605 (unstable), -164.7; 0.740, -0.4 | 0.740, -0.4 |
| ss -40 C 1.08 V | 0.285, -173.9; 0.515 (unstable), -156.6; 0.645, +0.0 | 0.645, +0.0 |
| tt -40 C 1.08 V | 0.305, -173.3; 0.565 (unstable), -162.6; 0.695, +3.7 | 0.695, +3.7 |

78 of 81 points have no sweep on either netlist: batch submission refused (`batch_launch_unknown`).
