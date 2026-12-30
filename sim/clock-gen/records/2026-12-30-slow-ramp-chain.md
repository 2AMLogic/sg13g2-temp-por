# The 100 ms ramp at tt as a chain of resumed segments, 2026-12-30-slow-ramp-chain

> **NOT COMPLETED at tt: the chain reaches 44 ms of 101.1 ms. No slow-ramp startup, frequency, counting, overlap, dead-time or current result exists, and nothing here is graded as a pass or an electrical miss on that ramp. All 99 `slow100ms` grid points stay not run.**

Schematic level, from a discharged rail (`uic`), `tt`, 27 C, 1.20 V, with the core's switch-gate load. **Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded. Circuit, load and grading limits are unchanged.

## Method (`sim/clock-gen/chain.py`)

One transient is run as consecutive segments, each a separate ngspice process or `klt sim` job. `wrnodev` writes every node voltage at a segment's last time point; the next segment starts from them (`.ic`, `uic`) with the unit's supply PWL cut at the boundary and shifted. `chain.py grade` refuses a chain whose boundaries, checkpoint hashes or input hashes do not line up, joins the waveforms and calls `run.check_result`, the grader of an unsplit run. A segment may not cut a steady window. The only `.ic` values are the previous segment's state; the first segment has none.

Two limits of the method:

- A resumed segment's driven nodes start off their checkpoint values and are back within 10 ns (table below). This puts a false `chop` rise at the boundary, so the first 10 ns of a resumed segment are not joined.
- The resumed run is not sample-for-sample the unsplit one (the step control restarts). The `fast10us` table gives the size of the difference in the graded numbers.

## Inputs

- Generator `design/clock_gen.spice` SHA-256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`.
- Core netlist `design/ptat_ctat_core.spice` SHA-256 (load sizes) `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba`.
- Switch-gate load SHA-256 `6b2adaa51346d2d81ab4e6bdf3fe9ef88d34e4ab50c76d4a759eedebf7b98fde`.
- ngspice `47`, IHP-Open-PDK `0.3.0`. Deck hashes are in each `segment.json` and in `validation.json`.
- `baseline` options: `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9`
- `tight` options: `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 reltol=1e-4 vntol=1e-7 abstol=1e-11`

## `fast10us` control: split against unsplit

Unit `fast10us_max_tt_27_120`, boundaries at 5 us (mid-ramp), 60 us and 105 us, against the unsplit `baseline` run on the same inputs. All ran here, one process at a time. Limits: f_osc 1%, I_gen 2%, overlap and dead time 0.2 ns.

| run | counting | f_osc (kHz) | f_chop (kHz) | I_gen (uA) | overlap (ns) | dead (ns) | df/f | dI/I | d overlap (ns) | d dead (ns) | within limits |
|---|---|---|---|---|---|---|---|---|---|---|---|
| unsplit `baseline` | pass | 380.78 | 190.44 | 1.1057 | 0.000 | 3.976 | 0.000% | 0.00% | 0.000 | 0.000 | yes |
| split `baseline` | pass | 380.78 | 190.38 | 1.1091 | 0.000 | 3.976 | 0.001% | 0.32% | 0.000 | 0.001 | yes |
| split `tight` | pass | 377.42 | 188.71 | 1.0842 | 0.000 | 3.981 | -0.882% | -1.94% | 0.000 | 0.006 | yes |

The `baseline` split row was run with the final `chain.py`. The `tight` split row was run before the 10 ns drop was added; its boundaries are all before the graded window, but its joined startup search included the restart samples.

I_gen is over the 1.0 uA budget in every row: an electrical miss, separate from completion, already recorded.

## The slow ramp, segment by segment (fleet)

| segment (ms) | setting | outcome | wall (s) | points | fleet job | instance |
|---|---|---|---|---|---|---|
| 0 to 40 | `baseline` | complete | 368 | 428771 | `klt-sim-1425d5821a84` | c7i.4xlarge |
| 40 to 48 | `baseline` | **aborted** at 41.49 ms, `Timestep too small`, node `xdut.ob0` | 54 | 25281 | `klt-sim-e90404b76743` | c6i.4xlarge |
| 40 to 44 | `tight` | complete | 652 | 259145 | `klt-sim-3d46e1f2a863` | c6i.4xlarge |

Each is inside the 3300 s deck timeout and the 3600 s job ceiling. A restart does not by itself avoid the `baseline` abort (the unsplit run aborted at 42.49 ms). The `tight` segment passes both times.

### The 40 ms boundary (`boundary.json`)

| node | checkpoint (V) | first resumed sample (V) | at 10 ns (V) |
|---|---|---|---|
| `osc` | 0.480 | 0.451 | 0.480 |
| `chop` | 0.480 | 0.142 | 0.479 |
| `p1` | 0.000 | 0.007 | 0.000 |
| `p2` | 0.000 | 0.007 | 0.000 |
| `p3` | 0.480 | 0.357 | 0.480 |

- Supply: 0.48 V on both sides, on the same 12 V/s ramp.
- 40 to 44 ms, after the 10 ns drop: 110 chop periods, none failing the period grader, no order problem. With the samples kept: 111, the one failure being the false rise.
- 42.0 to 42.49 ms against the unsplit `baseline` run's saved tail (41.99 to 42.49 ms, `2026-12-29-tt-slow-ramp-solver-variants`): f_osc 56.51 against 56.79 kHz (-0.49%), f_chop 28.22 against 28.44 kHz (-0.79%), 13 periods each, all good. The settings differ and `tight` moves f_osc by -0.88% on `fast10us`, so this is a consistency check, not an identity.

## What it would take to finish

From 44 ms, 57.1 ms remain. The measured `tight` rate is 163 s of fleet time per ms at 0.48 to 0.53 V, and 2640 s per ms on the recorded `fast10us` control at 1.2 V (20 ns step, so not the same conditions). Between those, the rest is 2.6 to 42 h of runtime that cannot be parallelised, in at least 3 jobs and probably many more. That is an extrapolation, not a measurement.

## Fleet refusals and other interruptions

Several submissions were refused at the fleet's instance cap or vCPU budget after the 600 s capacity wait (`refused-*.report.json`, two solver-speed probe jobs among them, which returned nothing). The root disk of the launching host filled during the session: one launch never started, and the `tight` segment's results were collected afterwards with `klt sim --attach`.

## The 99 `slow100ms` grid points

All 99 are **not run**, for one reason: the nominal run has not completed, and the issue conditions the grid on it. None was submitted; none counts as a pass.

<details><summary>The 99 point IDs</summary>

| | | |
|---|---|---|
| `slow100ms_max_tt_m40_108` | `slow100ms_max_tt_m40_120` | `slow100ms_max_tt_m40_132` |
| `slow100ms_max_tt_27_108` | `slow100ms_max_tt_27_120` | `slow100ms_max_tt_27_132` |
| `slow100ms_max_tt_125_108` | `slow100ms_max_tt_125_120` | `slow100ms_max_tt_125_132` |
| `slow100ms_max_ss_m40_108` | `slow100ms_max_ss_m40_120` | `slow100ms_max_ss_m40_132` |
| `slow100ms_max_ss_27_108` | `slow100ms_max_ss_27_120` | `slow100ms_max_ss_27_132` |
| `slow100ms_max_ss_125_108` | `slow100ms_max_ss_125_120` | `slow100ms_max_ss_125_132` |
| `slow100ms_max_ff_m40_108` | `slow100ms_max_ff_m40_120` | `slow100ms_max_ff_m40_132` |
| `slow100ms_max_ff_27_108` | `slow100ms_max_ff_27_120` | `slow100ms_max_ff_27_132` |
| `slow100ms_max_ff_125_108` | `slow100ms_max_ff_125_120` | `slow100ms_max_ff_125_132` |
| `slow100ms_max_sf_m40_108` | `slow100ms_max_sf_m40_120` | `slow100ms_max_sf_m40_132` |
| `slow100ms_max_sf_27_108` | `slow100ms_max_sf_27_120` | `slow100ms_max_sf_27_132` |
| `slow100ms_max_sf_125_108` | `slow100ms_max_sf_125_120` | `slow100ms_max_sf_125_132` |
| `slow100ms_max_fs_m40_108` | `slow100ms_max_fs_m40_120` | `slow100ms_max_fs_m40_132` |
| `slow100ms_max_fs_27_108` | `slow100ms_max_fs_27_120` | `slow100ms_max_fs_27_132` |
| `slow100ms_max_fs_125_108` | `slow100ms_max_fs_125_120` | `slow100ms_max_fs_125_132` |
| `slow100ms_max_res_bcs_m40_108` | `slow100ms_max_res_bcs_m40_120` | `slow100ms_max_res_bcs_m40_132` |
| `slow100ms_max_res_bcs_27_108` | `slow100ms_max_res_bcs_27_120` | `slow100ms_max_res_bcs_27_132` |
| `slow100ms_max_res_bcs_125_108` | `slow100ms_max_res_bcs_125_120` | `slow100ms_max_res_bcs_125_132` |
| `slow100ms_max_res_wcs_m40_108` | `slow100ms_max_res_wcs_m40_120` | `slow100ms_max_res_wcs_m40_132` |
| `slow100ms_max_res_wcs_27_108` | `slow100ms_max_res_wcs_27_120` | `slow100ms_max_res_wcs_27_132` |
| `slow100ms_max_res_wcs_125_108` | `slow100ms_max_res_wcs_125_120` | `slow100ms_max_res_wcs_125_132` |
| `slow100ms_max_hbt_bcs_m40_108` | `slow100ms_max_hbt_bcs_m40_120` | `slow100ms_max_hbt_bcs_m40_132` |
| `slow100ms_max_hbt_bcs_27_108` | `slow100ms_max_hbt_bcs_27_120` | `slow100ms_max_hbt_bcs_27_132` |
| `slow100ms_max_hbt_bcs_125_108` | `slow100ms_max_hbt_bcs_125_120` | `slow100ms_max_hbt_bcs_125_132` |
| `slow100ms_max_hbt_wcs_m40_108` | `slow100ms_max_hbt_wcs_m40_120` | `slow100ms_max_hbt_wcs_m40_132` |
| `slow100ms_max_hbt_wcs_27_108` | `slow100ms_max_hbt_wcs_27_120` | `slow100ms_max_hbt_wcs_27_132` |
| `slow100ms_max_hbt_wcs_125_108` | `slow100ms_max_hbt_wcs_125_120` | `slow100ms_max_hbt_wcs_125_132` |
| `slow100ms_max_bcs_m40_108` | `slow100ms_max_bcs_m40_120` | `slow100ms_max_bcs_m40_132` |
| `slow100ms_max_bcs_27_108` | `slow100ms_max_bcs_27_120` | `slow100ms_max_bcs_27_132` |
| `slow100ms_max_bcs_125_108` | `slow100ms_max_bcs_125_120` | `slow100ms_max_bcs_125_132` |
| `slow100ms_max_wcs_m40_108` | `slow100ms_max_wcs_m40_120` | `slow100ms_max_wcs_m40_132` |
| `slow100ms_max_wcs_27_108` | `slow100ms_max_wcs_27_120` | `slow100ms_max_wcs_27_132` |
| `slow100ms_max_wcs_125_108` | `slow100ms_max_wcs_125_120` | `slow100ms_max_wcs_125_132` |

</details>

## Reproducing

```sh
C=sim/clock-gen/_build/chain
export PDK_ROOT=...   # for --backend local
U=baseline_fast10us_max_tt_27_120   # and tight_fast10us_max_tt_27_120
for t in 5e-6 6e-5 1.05e-4 3.1e-4; do python3 sim/clock-gen/chain.py next $C $U $t --backend local; done
python3 sim/clock-gen/chain.py grade $C $U
U=baseline_slow100ms_max
python3 sim/clock-gen/chain.py next $C $U 0.04
python3 sim/clock-gen/chain.py next $C $U 0.044 --variant tight
python3 sim/clock-gen/records/2026-12-30-slow-ramp-chain/boundary.py . $C
```

The unsplit control is `run.run_local` of the same unit. Decks, logs, checkpoints, segment records and reports are in [`2026-12-30-slow-ramp-chain/`](2026-12-30-slow-ramp-chain/). Waveforms are not committed (19 to 31 MB each); their SHA-256 is in `segment.json`.
