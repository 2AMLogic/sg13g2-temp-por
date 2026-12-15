# Target specification — sg13g2-temp-por

- **Status**: RATIFIED — by
  [DR-0001](decision-records/DR-0001-target-spec.md), on the pull request
  that carries both files. Ratified **as binding targets**:
  no row is ratified as *met*. No schematic, testbench or layout exists as of
  this file, so no row has evidence of compliance yet; that is the work of
  the later verification issues, which measure against this table.
- **Date**: 2026-12-15
- **Assembled by**: Builder agent, issue #1
- **Block kind**: `analog` (the Analog column of the
  [`klayout-tools` evidence tiers](https://github.com/2AMLogic/klayout-tools/blob/main/docs/design-evidence-tiers.md)).
- **Process**: IHP SG13G2 open PDK ([`IHP-GmbH/IHP-Open-PDK`](https://github.com/IHP-GmbH/IHP-Open-PDK)),
  release v0.3.0, commit `5cccb161f7492697cfa52eb14dc03beb00bdca9e`.
- **Scope**: one macro that holds a chip in reset while the 1.2 V core rail
  ramps or dips, and reports die temperature on two analog outputs. A
  dual-rail supervisor and a programmable over-temperature trip are named
  and deliberately **not opened** (§6).

**Ratification is a separate event from drafting.** The EE key and the market
key are recorded on the pull request by reviewers who did not author it, and
the merge commit is the ratification record. This file does not ratify
itself. A later value change, rescope or open-row closure requires its own
decision record, and no later result may relax a row here to make itself
pass.

---

## Target table

This table is the one [`README.md`](../README.md) reproduces row for row.
Every cell below is identical to its `README.md` counterpart; edit both
together.

| Parameter | Target | Stretch |
|---|---|---|
| Supply (`VDD`, `sg13_lv` / `sg13_hv` option settled in DR-0001) | 1.2 V nominal (monitored from 0 V to 1.32 V) | Dual 1.2 V / 3.3 V rail supervisor |
| Rising trip threshold (`V_POR,rise`) | 0.92 V – 1.06 V across all PVT corners and ramp rates (`10 µs` to `100 ms`) | — |
| Hysteresis (`V_POR,rise - V_POR,fall`) | ≥ 50 mV (glitch-free across slow ramps, zero false chatter) | ≥ 80 mV |
| Minimum reset hold / glitch rejection | Rejects ≤ 1 µs brown-out dips; guaranteed valid `RST_N = 0` down to `VDD = 0.4 V` | — |
| Temperature sensor range & accuracy (1-point trim) | `-40 °C` to `125 °C`, `±3.0 °C` (3σ mismatch + corners) | `±1.5 °C` |
| Quiescent current (`tt`, 25 °C, 1.2 V) | ≤ 10 µA combined | ≤ 4 µA |
| Area | ≤ 0.04 mm² | ≤ 0.02 mm² |
| Area efficiency (`AREA-EFF`) | `bbox_tightness` = 1.0, `dead_margins_um` ≤ 15 µm on every edge, largest empty region ≤ 30 % of the bbox; `utilization` floor set from this block's first `economy-review` | `utilization` ≥ 0.35 with an `economy-review` pass |

## How to read the row detail

Each row below restates the table cell, then defines how it is measured.

**Value tags.** Every quantity that is not carried from the draft table is
tagged, so a reviewer can tell a carried decision from a new proposal:

| Tag | Meaning |
|---|---|
| **[DR-1]** | Decided by [DR-0001](decision-records/DR-0001-target-spec.md). |
| **[P]** | Proposed by DR-0001: a number or condition that existed nowhere before and needs the EE key's ruling. All of them are listed in DR-0001 §9. |
| **[TBD-n]** | Deliberately unset; open item *n* in §7 owns it. |

**Statistical basis.** Each row carries one of:

- **[3σ]** — process corners plus local mismatch, Monte Carlo, N ≥ 300 draws
  per binding point (N ≥ 100 for transient benches), reported as mean ± 3σ.
  Passes when mean ± 3σ is inside the bound at every binding point.
- **[CWC]** — corner worst case: the worst single point of the deterministic
  81-point grid, mismatch not modelled.

A **binding corner** is where a row's hard edge is expected to be set. It is
a prediction from the topology's generic behaviour until a `sim/` record
measures it; a measured binding corner supersedes the prediction, and a wrong
prediction is not a spec failure.

**Terms.** *Corner supply* is the steady-state VDD of the PVT point under
test (1.08, 1.20 or 1.32 V). *Quasi-static* means the 100 ms ramp of §3.

---

## 1. Global conditions

These are the condition columns for every row. They are not performance
targets, and they do not appear in the `README.md` table.

| ID | Condition | Value | Notes |
|---|---|---|---|
| `supply-range` | Operating supply, steady state | **1.08 – 1.32 V** (1.2 V ± 10 %) | Every row except the POR rows is specified only in this window. The POR rows are specified from 0 V, per row 1. [DR-1] |
| `temp-range` | Operating temperature | **−40 … +125 °C** | Simulated die temperature; the axis every accuracy row is judged across. The PDK models are characterised over exactly this range. |
| `flavor` | Device flavors | **LV core only**: `sg13_lv_nmos`, `sg13_lv_pmos`, `rppd`, `cap_cmim`, and the two junction devices DR-0001 selects | No `sg13_hv` device in the target variant. [DR-1] |
| `pinout` | Interface | `VDD`, `VSS`, `RST_N`, `PTAT`, `CTAT` (5 pins) | No clock, trim or programming pin. [DR-1] |
| `clock` | Clocking | **Zero external clock** | Every row holds with nothing but the five pins connected. Any internal clock is generated on die. |
| `corner-grid` | PVT grid for every recorded claim | **9 process corners × 3 temperatures × 3 supplies = 81 points** | Defined in §4. [DR-1] |
| `vdd-source` | External component model, supply | Ideal voltage source, 0 Ω source impedance, no external decoupling capacitor | [P]. If a design needs an external capacitor to meet a row, that is a spec change through a decision record. |
| `rst-load` | External load model, `RST_N` | Push-pull output loaded with **10 pF to `VSS` in parallel with 100 kΩ to `VDD`** | [P]. The resistor is the weakest pull-up an integrator is likely to add; it loads exactly the asserted state that row 4 requires down to 0.4 V. |
| `analog-load` | External load model, `PTAT` and `CTAT` | Buffered outputs, each loaded with **10 pF to `VSS` in parallel with 10 MΩ to `VSS`** | [P]. No DC load beyond the 10 MΩ. |

## 2. Rows

### Row 1 — `supply`

**Target:** 1.2 V nominal, monitored from 0 V to 1.32 V. **Stretch:** dual
1.2 V / 3.3 V rail supervisor.

- The macro is supplied from, and supervises, the 1.2 V core rail. It is
  specified for every VDD in [0 V, 1.32 V]: below 1.08 V only the POR rows
  apply, because the released-state rows presuppose a valid rail.
- The `sg13_lv` / `sg13_hv` question is settled **LV** in DR-0001 §2: the
  SG13G2 process offers exactly two MOS flavors (1.2 V core, 3.3 V I/O) and
  no 1.8 V flavor, and this block is specified for the core domain.
- The dual-rail stretch is **not opened**. Opening it adds a second
  supervised rail, HV devices, and its own threshold and hysteresis rows; per
  `CLAUDE.md` that needs its own decision record.

### Row 2 — `por-vth-rise`

**Target:** `V_POR,rise` = 0.92 V – 1.06 V across all PVT corners and ramp
rates (10 µs to 100 ms).

**Definition.** `V_POR,rise` is the lowest steady VDD level above which
`RST_N` is released. It is measured without dependence on release delay:
raise VDD from 0 V at ramp rate *r* to a hold level *L*, hold *L*, and record
whether `RST_N` deasserts within `t_rel,max` (row 4). `V_POR,rise`(*r*) is
the lowest *L* that releases, found by bisection to 5 mV. [P]

| Quantity | Min | Max | Basis | Predicted binding corner |
|---|---|---|---|---|
| `V_POR,rise`, every PVT point, every ramp rate of §3 | **0.92 V** | **1.06 V** | [3σ] | Max at `ss` / −40 °C (slowest reference start-up); min at `ff` / +125 °C |

- **No early release.** `RST_N` is asserted at every instant with
  VDD < 0.92 V, on any waveform in the §3 envelope. This is the half of the
  bound a fast ramp can violate.
- **Guaranteed release.** On every §3 ramp, `RST_N` releases once and only
  once, and it has released by the time VDD has been above 1.06 V for
  `t_rel,max`.
- **Integrator constraint.** Because release may occur at 0.92 V, the logic
  that `RST_N` gates must be valid at VDD ≥ 0.92 V. If the integrating
  design needs more, row 2 must be re-ratified, not silently violated. [P]

### Row 3 — `por-hysteresis`

**Target:** `V_hys` = `V_POR,rise` − `V_POR,fall` ≥ 50 mV, glitch-free across
slow ramps, zero false chatter. **Stretch:** ≥ 80 mV.

**Definition.** `V_POR,fall` is the highest steady VDD level below which
`RST_N` is asserted: from the corner supply, lower VDD quasi-statically to a
hold level *L*, hold, and record whether `RST_N` asserts within
`t_assert,max` (row 4). `V_hys` is the difference of the two thresholds taken
**at the same PVT point on the same die** (the same Monte Carlo sample), so
comparator offset largely cancels in it.

| Quantity | Min | Max | Basis | Predicted binding corner |
|---|---|---|---|---|
| `V_hys` | **50 mV** (stretch 80 mV) | **150 mV** [P] | [3σ] | Min at `ff` / +125 °C; max at `ss` / −40 °C |
| `V_POR,fall` — derived, not independently specified | **0.77 V** | **1.01 V** | [3σ] | Constructed: max = 1.06 − 0.05, min = 0.92 − 0.15 |

- **Why the upper bound.** An unbounded "≥ 50 mV" drags the re-assert level
  toward the logic's floor without saying so. 150 mV is proposed as the
  largest hysteresis that keeps `V_POR,fall` at or above 0.77 V. A hysteresis
  cap of the same kind is standard on commercial supervisors (TPS3840:
  75 – 125 mV specified band for thresholds up to 3.0 V). [P]
- **Chatter.** On the quasi-static ramp in either direction, `RST_N` makes
  exactly one transition. It does not re-assert while VDD stays above
  `V_POR,fall`, including anywhere inside the hysteresis band.
- **Brown-out consequence to record.** `V_POR,fall` is at most 1.01 V, so
  this macro does not protect the core logic from a dip that stays above
  `V_POR,fall`. It guarantees reset only for dips that cross below it, per
  row 4.

### Row 4 — `por-reset-hold`

**Target:** rejects ≤ 1 µs brown-out dips; guaranteed valid `RST_N = 0` down
to VDD = 0.4 V.

The cell states two guarantees. A brown-out **dip** is a rectangular
excursion of VDD from the corner supply down to a depth `V_dip` and back,
with 10 %–90 % edges of 100 ns or less, of width `t_dip` measured at the
bottom. [P]

| ID | Guarantee | Condition | Passes when | Basis |
|---|---|---|---|---|
| 4a `por-glitch-reject` | **Rejects ≤ 1 µs dips** | `t_dip` ≤ 1 µs and `V_dip` ≥ 0.6 V [P] | `RST_N` never asserts: it stays at or above 0.5 · VDD(*t*) throughout the dip and for 10 µs after recovery | [3σ] on the filter's R and C; every PVT point |
| 4b `por-brownout-reassert` | **Deep dips re-assert** | `V_dip` ≤ `V_POR,fall` − 50 mV and `t_dip` ≥ 3 µs [P] | `RST_N` asserts (≤ 0.2 V into the `rst-load` of §1) before VDD recovers, and stays asserted until the release condition of row 2 is met again | [3σ] on the filter's R and C; every PVT point |
| 4c `por-rst-valid` | **Valid `RST_N = 0` to 0.4 V** | VDD at or above 0.4 V and below `V_POR,fall`, after `t_assert,max` = 3 µs [P] | `RST_N` ≤ 0.2 V into the `rst-load` of §1 (a sink current of about 2 – 11 µA) | [CWC] |
| 4d `por-reset-hold-min` | **Minimum reset hold** | Any §3 waveform | `RST_N` is asserted for the whole time VDD is below `V_POR,rise`, and the delay from crossing `V_POR,rise` to release is 1 µs ≤ `t_rel` ≤ 1 ms [P] | [CWC] |

- **Why a depth floor on 4a.** "Rejects ≤ 1 µs dips" at any depth cannot
  pass on any topology powered from the dipped rail: a dip to 0.1 V removes
  the output stage's supply, and no filter recovers it. `gf180-temp-por`
  learned this by recording a 0-of-81 result against an any-depth reading
  (its DR-014 and DR-017). 0.6 V is proposed as the floor because it is
  below every possible `V_POR,fall` (0.77 V minimum), so the filter, not the
  hysteresis band, is what rejects the dip. [P]
- **The gap is deliberate.** Dips between 1 µs and 3 µs wide, or into the
  50 mV above `V_POR,fall`, are unspecified: either behaviour is acceptable.
  A commercial supervisor draws the same line (STM809: a transient 100 mV
  below threshold and 20 µs or shorter does not cause a reset pulse).
- **Below 0.4 V** `RST_N` is unspecified. TPS3840's open-drain variant
  guarantees a controlled output from 0.3 V at 200 nA; TPS3839 from 0.6 V at
  1 µA. 0.4 V at 2 – 11 µA sits between them.
- **Why bound `t_rel`.** The lower bound gives the release path the same
  1 µs glitch rejection as the assertion path, so a 1 µs upward excursion
  through `V_POR,rise` does not release. The upper bound makes row 2's
  measurement and the "once" criterion decidable and gives an integrator a
  bounded start-up time. [P]

### Row 5 — `temp-accuracy`

**Target:** −40 °C to 125 °C, ±3.0 °C (3σ mismatch + corners) after a 1-point
trim. **Stretch:** ±1.5 °C.

**Definition.** The thermometer is the `PTAT` output. The design publishes
its nominal transfer `V_PTAT = S_P · T` through the origin, with `S_P` the
published nominal slope. The indicated temperature is
`T_ind = V_PTAT / S_P` with the trim applied, and the temperature error is
`E(T) = T_ind − T`. `T` is absolute temperature.

| Quantity | Bound | Basis | Predicted binding corner |
|---|---|---|---|
| `E(T)`, T from −40 °C to +125 °C, 1-point trimmed | **±3.0 °C** (stretch ±1.5 °C) | [3σ] | The temperature extremes, at both rail extremes |
| Trim | **1 point, at 27 °C, on the PTAT gain** [DR-1] | — | — |
| Trim range | ≥ ±10 % of `S_P` [P] | — | Must cover the untrimmed 3σ spread once measured |
| Trim quantisation error | ≤ 0.25 °C, half-LSB at 300 K [P] | — | Inside the ±3.0 °C budget, not additional to it |
| `S_P` | ≥ 1.0 mV/K [P], and `V_PTAT` within the headroom below at every corner | [CWC] | — |
| Output headroom, `PTAT` and `CTAT` | **0.10 V ≤ V_out ≤ VDD − 0.10 V** at every PVT point [P] | [CWC] | `PTAT` max at +125 °C / 1.08 V; `CTAT` max at −40 °C / 1.08 V |

- **27 °C** is the PDK's reference temperature (`TNOM` of the device models
  and `T0` of every published temperature coefficient), so the trim point
  coincides with the models' nominal.
- **No second trim.** The trim corrects gain only; no curvature or
  second-temperature trim is in the target. With a through-origin transfer a
  constant error in the PTAT loop (a residual offset, a junction mismatch)
  is a pure gain error, which the single gain trim removes. What the trim
  cannot remove is the temperature dependence of that error, and that is
  what this row's 3σ evidence has to measure.
- **`CTAT` is a companion output, not a second thermometer.** It is the
  sensing junction's forward voltage at the published bias current, buffered.
  Its transfer is published by the design and characterised, but this row
  does not bound a temperature derived from it: a gain-only trim cannot
  correct its offset spread.
- **Conditional on a junction-mismatch model.** The pinned PDK ships no
  mismatch model for the sensing junction (§5). Until a decision record
  ratifies one, the 3σ verdict for this row cannot be evidenced and the row
  is conditional in the same way the gf180 sibling's statistical rows were
  before their mismatch data existed. The bound itself is not in doubt.
- **Architecture requirement carried from the siblings.** Both
  `gf180-temp-por` and `sky130-temp-por` measured a static-amplifier ΔVBE
  core at 5 – 25 times their ±3 °C-class budgets, dominated by amplifier
  offset and mirror mismatch. DR-0001 §4 therefore makes offset cancellation
  in the PTAT gain loop a requirement of this row, not a design option.

### Row 6 — `iq`

**Target:** ≤ 10 µA combined at `tt`, 25 °C, 1.2 V. **Stretch:** ≤ 4 µA.

| Quantity | Condition | Bound | Basis |
|---|---|---|---|
| `Iq`, quoted point | `tt`, 25 °C, 1.20 V, `RST_N` released, sensor enabled, internal clocks running, loads per §1, measured ≥ 1 ms after release | **≤ 10 µA** (stretch ≤ 4 µA) | Nominal, as the draft row is quoted |
| `Iq`, corner worst case [P] | Same, at every one of the 81 PVT points | **≤ 10 µA** | [CWC]; predicted binding corner `ff` / +125 °C / 1.32 V |

- **Combined** means the total current into `VDD` for the whole macro: POR
  supervisor and temperature sensor together. The two are not budgeted
  separately in this table; a split is a design decision.
- **Why propose the corner-worst-case half.** A bound at one nominal point
  does not stop a design that passes at 9.9 µA nominal from drawing several
  times that at a fast, hot corner. The `sg13g2-opamp` spec binds Iq
  corner-worst-case, as does `gf180-temp-por`, and commercial parts quote a
  maximum over temperature. The EE key may strike it and leave the
  nominal-only reading. [P]
- **Context.** The quoted point is consistent with commercial analog-output
  sensors (TMP235: 9 µA typical; MCP9700: 6 µA typical; LM19: 4.5 µA
  typical) and far above nano-power supervisors (TPS3840: 0.3 µA; TPS3839:
  0.15 µA), so the stretch is reachable for the supervisor share.

### Row 7 — `area`

**Target:** ≤ 0.04 mm². **Stretch:** ≤ 0.02 mm².

- **Definition.** The bounding-box area of the top-level cell of a
  DRC-clean, LVS-matched layout, as reported by `klt stats`, pads excluded,
  guard rings, decoupling and trim straps included. This is the number that
  goes into the `README.md` status block when a layout exists.
- **Risk class: aggressive.** The nearest public evidence is the
  functionally equivalent `gf180-temp-por`, whose post-compaction footprint
  measured 0.575 mm² against its own 0.05 mm² budget. SG13G2's 0.13 µm gate
  pitch helps the MOS parts, but a block of this kind is sized by its
  resistors, capacitors and junction arrays, whose densities (260 Ω/sq poly,
  1.5 fF/µm² MIM) do not scale with lithography. A layout at 0.04 mm² would
  be about 14 times smaller than that sibling's. The bound is kept unchanged
  from the draft. A measured miss will be recorded as `not met`, not
  absorbed.

### Row 8 — `area-eff`

**Target:** `bbox_tightness` = 1.0, `dead_margins_um` ≤ 15 µm on every edge,
largest empty region ≤ 30 % of the bbox; `utilization` floor set from this
block's first `economy-review`. **Stretch:** `utilization` ≥ 0.35 with an
`economy-review` pass.

- **What the row is.** The companion to row 7 required by the fleet's
  [AREA-EFF convention](https://github.com/2AMLogic/klayout-tools/blob/main/docs/design-evidence-tiers.md#area-efficiency-spec-convention-area-eff):
  row 7 bounds how much area the block takes, this row bounds how much it
  wastes. Every metric is a field `klt economy` already reports, checked in
  one command with its `--area-eff-*` flags.
- **Hard bounds, ratified now.** Three metrics are unambiguous waste with no
  analog-legitimacy defence, so they are one-size-fits-all bounds:

  | `klt economy` field | Flag | Bound |
  |---|---|---|
  | `bbox_tightness` | `--area-eff-require-bbox-tightness` | **= 1.0** exactly |
  | `dead_margins_um` (largest of the four edges) | `--area-eff-max-dead-margin-um` | **≤ 15 µm** |
  | `largest_empty_regions` (largest entry over bbox area) | `--area-eff-max-empty-region-fraction` | **≤ 0.30** |

  15 µm and 0.30 are the convention document's own worked values and the only
  published ones. On a 200 × 200 µm block (row 7 at its bound) a 15 µm margin
  is 7.5 % of an edge. [DR-1]
- **Calibrated bound, deferred.** `utilization` is a per-block-kind floor
  that the convention says must come from the block's own evidence, because a
  floor that pressures cramming trades against matching and DRC margin. For
  analog blocks the convention names no floor (typical 0.30 – 0.55; below
  about 0.25 is a flag, not a fail). No `economy-review` of this block exists,
  so the floor is **not set here**: it is [TBD-2]. Until it is set, the
  judgment layer is a required `economy-review` verdict of `pass` at every
  layout sign-off. The stretch names the low end of the analog typical range
  and becomes a bound only through [TBD-2].
- **Row 7 governs.** A ratified `area` budget always overrides a utilization
  range when the two disagree.

---

## 3. Startup and brown-out verification conditions

`CLAUDE.md` requires transient startup verification because DC sweeps miss
zero-current degenerate operating points and dynamic feedthrough glitches.
This section defines the stimulus. **It specifies test conditions only:**
running them belongs to the verification issues, and no result in this file
depends on them.

**Ramps** are linear (constant `dVDD/dt`), from 0 V to the corner supply,
followed by a 2 ms hold. A constant-rate stimulus is required so that the
supply axis and the rate axis are not confounded, a lesson the gf180 sibling
recorded after its first threshold records turned out to depend on the ramp
duration. Rates are quoted for the 1.2 V nominal rail; at another corner
supply the same rate is kept and the ramp ends at that supply.

| ID | Ramp time | Rate | Used for |
|---|---|---|---|
| `W-slow` | 100 ms | 12 V/s | Required by `CLAUDE.md`; rows 2, 3, 4 |
| `W-10ms` | 10 ms | 120 V/s | Rate ladder; rows 2, 4 |
| `W-1ms` | 1 ms | 1.2 V/ms | Rate ladder; rows 2, 4 |
| `W-100us` | 100 µs | 12 V/µs | Rate ladder; rows 2, 4 |
| `W-fast` | 10 µs | 0.12 V/µs | Required by `CLAUDE.md`; rows 2, 3, 4 |

**Brown-out dips** start from the steady corner supply, fall to `V_dip` with
a 100 ns edge, hold for `t_dip`, and recover along `W-slow` or `W-fast`.

| Axis | Values | Used for |
|---|---|---|
| `V_dip` | 0.6 V, `V_POR,fall` − 50 mV, 0.3 V | Row 4 |
| `t_dip` | 1 µs, 3 µs, 100 µs | Row 4 |

**Pass criteria** over every point of §4's grid, and over the mismatch
samples below:

- **P1 — asserted low.** `RST_N` is at or below 0.5 · VDD(*t*) whenever
  VDD(*t*) < 0.92 V, and meets row 4c whenever VDD(*t*) ≥ 0.4 V.
- **P2 — one release.** Each power-up produces exactly one `RST_N` release,
  inside the `t_rel` window of row 4, and no assertion after it while VDD
  stays above `V_POR,fall`. "Zero false chatter" means no `RST_N` pulse
  narrower than 1 µs at any time. [P]
- **P3 — row 4** holds for every dip.
- **P4 — sensor start-up.** At 1 ms after VDD reaches the corner supply,
  every internal bias current is within ±5 % of its DC operating-point value
  at that PVT point and sample, and both analog outputs are inside row 5's
  headroom window. No sample may rest in a zero-current state. [P]

**Mismatch samples for transient rows.** Monte Carlo over the mismatch
models of §5 at the binding points named in §4, N ≥ 100 per binding point,
every sample passing P1–P4. [P]

## 4. PVT and statistical corner matrix

**Process corners**, built from the PDK's own corner files at the pinned
commit. MOS extremes are taken at typical passives, passive extremes at
typical MOS, so each axis is exercised on its own.

| Corner | MOS (`cornerMOSlv.lib`) | Resistor (`cornerRES.lib`) | Capacitor (`cornerCAP.lib`) | Junction (`cornerHBT.lib`) |
|---|---|---|---|---|
| `tt` | `mos_tt` | `res_typ` | `cap_typ` | `hbt_typ` |
| `ss` | `mos_ss` | `res_typ` | `cap_typ` | `hbt_typ` |
| `ff` | `mos_ff` | `res_typ` | `cap_typ` | `hbt_typ` |
| `sf` | `mos_sf` | `res_typ` | `cap_typ` | `hbt_typ` |
| `fs` | `mos_fs` | `res_typ` | `cap_typ` | `hbt_typ` |
| `res_bcs` | `mos_tt` | `res_bcs` | `cap_bcs` | `hbt_typ` |
| `res_wcs` | `mos_tt` | `res_wcs` | `cap_wcs` | `hbt_typ` |
| `hbt_bcs` | `mos_tt` | `res_typ` | `cap_typ` | `hbt_bcs` |
| `hbt_wcs` | `mos_tt` | `res_typ` | `cap_typ` | `hbt_wcs` |

- Resistor and capacitor extremes are paired same-sign because MIM
  capacitance matters only in the resistor–capacitor timing rows.
- The junction corners carry the sensing device's parameters on their own
  axis (`sgp_mpa_is` 0.87 – 1.13 and `sgp_mpa_bf` 0.76 – 1.24 across
  `hbt_wcs` … `hbt_bcs`).
- This is the same nine-corner shape as `gf180-temp-por`, so the sibling
  benches port without re-indexing.

**Axes.**

| Axis | Values | Applies to |
|---|---|---|
| Temperature | −40, 27, 125 °C | Every row; 25 °C added for row 6's quoted point |
| Supply, steady state | 1.08, 1.20, 1.32 V | Every row |
| Supply, ramp | §3 waveforms, from 0 V | Rows 2, 3, 4, and P4 |
| Supply, dip | §3 dip grid | Row 4 |

The full steady-state grid is **81 points**, and every row is swept over it.

**Mismatch.** Rows with basis [3σ] additionally run Monte Carlo with the
PDK's `<corner>_mismatch` library sections and `mm_ok = 1` on every
instance, N ≥ 300 draws per binding point (N ≥ 100 for the transient rows,
per §3), a committed seed, and a mismatch-off negative control showing
exactly zero spread. The binding set is five points: the deterministic
grid's minimum and maximum for the row, and `tt` at −40, 27 and +125 °C on
1.20 V. A row passes when mean ± 3σ is inside its bound at every binding
point. [DR-1]

## 5. Mismatch coverage and known model gaps

Read from the pinned commit's model files and from the public PDK audit
([`2AMLogic/pdks`](https://github.com/2AMLogic/pdks)). A gap here is a fact
about the evidence, not about the silicon.

| Device | Mismatch model in the PDK | Status | Consequence for evidence |
|---|---|---|---|
| `sg13_lv_nmos`, `sg13_lv_pmos` | Per instance, scaled 1/√(m·L·W): `delvto` 3.9 and 2.2 mV·µm, `factuo` 0.5 % and 0.33 %·µm, `dw` 4 nm, `dl` 2 nm | Usable | Amplifier, mirror and comparator mismatch are evidenced by Monte Carlo |
| `rppd` | Sheet resistance 1.5 %·µm plus width and length terms; the process spec's matching coefficient (15 nm) is the same number | Usable, with a known deviation: at this release the draw is `gauss(1, 1, s)`, whose mean is 1, so a `_mismatch` section raises R slightly even with the spread off. Fixed upstream after the pinned release | Records from a `_mismatch` section cite the deviation; plain sections are unaffected |
| `cap_cmim` | Area law, 1 %·µm | Usable | Filter timing rows |
| `npn13G2` | One term, `agauss(1, 0.1, s)`, on the VBIC area: a 10 % 1σ spread of every current with no emitter-multiplicity scaling | Not a Pelgrom model | A Monte Carlo verdict that depends on it is pessimistic and does not scale with area; it must say so |
| `pnpMPA` | **None** — the mismatch deck carries the nominal subcircuit unchanged | Gap | The sensing junction's mismatch term is in no PDK model: [TBD-1] |

**Known deviation, process and temperature.** Against one measured die of
the 1.2 V MOS devices, 18 of 24 model-versus-silicon shifts over temperature
match; at 398 K the model's threshold drops 11 – 18 mV more than silicon's.
Recorded, not corrected.

**Known gap, bipolar temperature data.** The `npn13G2` model header records
a single measurement temperature (27 °C); the `pnpMPA` header records DC
measurements at −40, 27 and 125 °C. DR-0001 §3 turns this into the
sensing-device decision.

## 6. What this table is not

- **Not a claim that any row is met.** Every status here is a target.
- **Not opening the dual-rail supervisor.** Row 1's stretch is named, not
  scoped.
- **Not opening a programmable over-temperature trip.** The target interface
  is analog. A trip output needs three rows that do not exist: threshold
  range, trip accuracy, and trip hysteresis. The public precedent for the
  accuracy to expect is TMP300 (trip total accuracy ±4 to ±6 °C maximum over
  −40 to +125 °C, against ±3 to ±5 °C for its analog output). DR-0001 §5
  records the decision. [DR-1]
- **Not a remote-diode scanner.** The sensor measures its own die
  temperature. No external sensing device is in the load model.
- **Not a trim-mechanism decision.** Row 5 fixes one trim point and one knob.
  Whether it is a metal option, a fuse or OTP is a design decision; the only
  constraint from this table is that it needs no external component.

## 7. Open items

| Item | What is unset | What closes it |
|---|---|---|
| [TBD-1] | A mismatch model for the sensing junction, `pnpMPA` | A decision record that ratifies one on stated grounds. Until then row 5's 3σ verdict is conditional. |
| [TBD-2] | The `utilization` floor of row 8 | This block's first `economy-review` verdict. |
| [TBD-3] | Whether row 6 binds corner-worst-case | The EE key's ruling on the proposed half. |
| [TBD-4] | The minimum VDD of the logic that `RST_N` gates | The integrator. Row 2's constraint (≤ 0.92 V) and row 3's brown-out consequence are judged against it. |
| [TBD-5] | Row 5's trim range | The measured untrimmed 3σ spread; the proposed ±10 % is a floor until then. |

## 8. Where the numbers come from

Six source classes, cited per row. **None of them is silicon, and none is a
simulation of this block.**

- **(P) — the PDK, read directly.** IHP-Open-PDK v0.3.0 `5cccb161`:
  `ihp-sg13g2/libs.doc/doc/SG13G2_os_process_spec.pdf` (Rev. 1.2, 2023-12-20)
  and the ngspice model files under `ihp-sg13g2/libs.tech/ngspice/models/`.
  Local copies of every cited model file were hash-compared with that commit
  on 2026-12-15 and match. DR-0001 §6 quotes them.
- **(A) — the public PDK audit.** [`2AMLogic/pdks`](https://github.com/2AMLogic/pdks)
  pins the same commit and documents what its mismatch decks do and do not
  model.
- **(D) — public datasheets,** fetched 2026-12-15, quoted in DR-0001 §7 and
  in the rows above.
- **(S) — sibling repos' recorded evidence,** each cited by file.
- **(L) — literature,** bibliographic data verified through Crossref on
  2026-12-15. Where a paper's full text was not readable in this environment
  it is cited for its stated result only, and DR-0001 §7 says so.
- **(X) — an exploratory device-model probe,** reproduced in full in
  DR-0001 §8 so the number can be re-derived. It is not an evidence record
  and no row rests on it alone.

## 9. Change control

A change to any value in the target table, to a bound in §2, or to a
condition in §1, §3 or §4 is a spec change and needs a decision record with
the reviews that `CLAUDE.md` requires for a spec row. A corrected
binding-corner prediction is not a spec change. Evidence that a row is not
met does not move the row; it is recorded, and the remedy is routed to the
design.
