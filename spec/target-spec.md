# Target specification — sg13g2-temp-por

- **Status**: PARTIALLY RATIFIED — by
  [DR-0001](decision-records/DR-0001-target-spec.md), on the pull request
  that carries both files (operator ruling, PR #7, 2026-12-16). **Ratified:**
  row 1 (supply) as a design input (the rail and stimulus range, with no
  monitoring behaviour claimed), the global conditions (§1), the startup and
  brown-out stimulus and coverage (§3), the corner matrix (§4) and the mismatch
  coverage statement (§5). **Proposed, not ratified:** the junction-device
  selection (DR-0001 §3, named in §1 `flavor`), rows 2–6 (performance)
  and rows 7–8 (area); their numbers are targets under review until block-level
  evidence exists and a later decision record ratifies them. Any pass/fail
  limit taken from a proposed row, including P1–P4 in §3 and the timing and
  error limits quoted in §4, is proposed with that row, wherever it appears.
  No row is ratified as *met*. No schematic, testbench or layout exists as of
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

Row status: row 1 **RATIFIED** as a design input; rows 2–8 **PROPOSED** (see Status above).

This table is the one [`README.md`](../README.md) reproduces row for row.
Every cell below is identical to its `README.md` counterpart; edit both
together.

| Parameter | Target | Stretch |
|---|---|---|
| Supply (`VDD`, `sg13_lv` / `sg13_hv` option settled in DR-0001) | 1.2 V nominal (0 V to 1.32 V design and stimulus range; monitoring over it not yet evidenced) | Dual 1.2 V / 3.3 V rail supervisor |
| Rising trip threshold (`V_POR,rise`) | 0.92 V – 1.06 V across all PVT corners and ramp rates (`10 µs` to `100 ms`) | — |
| Hysteresis (`V_POR,rise - V_POR,fall`) | ≥ 50 mV (glitch-free across slow ramps, zero false chatter) | ≥ 80 mV |
| Minimum reset hold / glitch rejection | After release, rejects rectangular dips with bottom ≥ 0.60 V and width ≤ 1 µs (both edges ≤ 100 ns, 10–90 %). Asserted `RST_N` is valid down to `VDD = 0.4 V` | — |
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

**Statistical basis.** The row detail uses these verification criteria:

- **[3σ]** — scalar metrics use the worst lower and upper mean ± 3σ limits
  found across the grid (§4). A deterministic extremum alone cannot identify
  the corner with the largest mismatch spread.
- **[CWC]** — the worst single point of the deterministic 81-point grid.
- **[Transient]** — every scored waveform (all but the 1 ns stress point) must pass the applicable P1–P4
  checks on every draw at every grid point (§3). A failed startup or a
  spurious reset is a failure even when the scalar statistics pass. The P1–P4
  limits are provisional (§3).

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
| `supply-range` | Operating supply, steady state | **1.08 – 1.32 V** (1.2 V ± 10 %) | Every row except the POR rows is specified only in this window. The POR rows are exercised from 0 V, per row 1; pin requirements start at 0.4 V (row 4). [DR-1] |
| `temp-range` | Operating temperature | **−40 … +125 °C** | Simulated die temperature; the axis every accuracy row is judged across. The PDK models are characterised over exactly this range. |
| `flavor` | Device flavors | **LV core only**: `sg13_lv_nmos`, `sg13_lv_pmos`, `rppd`, `cap_cmim`, and two junction devices (DR-0001's selection is **proposed**) | No `sg13_hv` device in the target variant. LV-only is ratified [DR-1]; which junction device does which job is not. |
| `pinout` | Interface | `VDD`, `VSS`, `RST_N`, `PTAT`, `CTAT` (5 pins) | No clock, trim or programming pin. [DR-1] |
| `clock` | Clocking | **Zero external clock** | Every row holds with nothing but the five pins connected. Any internal clock is generated on die. |
| `corner-grid` | PVT grid for every recorded claim | **9 process corners × 3 temperatures × 3 supplies = 81 points** | Defined in §4. [DR-1] |
| `vdd-source` | External component model, supply | Ideal voltage source, 0 Ω source impedance, no external decoupling capacitor | [P]. If a design needs an external capacitor to meet a row, that is a spec change through a decision record. |
| `rst-load` | External load model, `RST_N` | Push-pull output loaded with **10 pF to `VSS` in parallel with 100 kΩ to `VDD`** | [P]. The pull-up loads the low-side driver. The push-pull output must also release high with the 10 pF load alone. |
| `analog-load` | External load model, `PTAT` and `CTAT` | Buffered outputs, each loaded with **10 pF to `VSS` in parallel with 10 MΩ to `VSS`** | [P]. No DC load beyond the 10 MΩ. |

## 2. Rows

### Row 1 — `supply` (RATIFIED as a design input)

**Target:** 1.2 V nominal, 0 V to 1.32 V design and stimulus range. **Stretch:**
dual 1.2 V / 3.3 V rail supervisor.

- **What is ratified.** The supply rail and the 0 V to 1.32 V stimulus range,
  as inputs to design and verification. No netlist or bench of this macro
  exists, so ratifying this row is no evidence that it monitors over that
  range. Monitoring behaviour is bounded by rows 2–4, which are proposed; the
  `sim/` smoke decks set their own trip points and are not evidence for it.
- The macro is supplied from, and supervises, the 1.2 V core rail. It is
  specified for every VDD in [0 V, 1.32 V]: below 1.08 V only the POR rows
  apply, because the released-state rows presuppose a valid rail.
- The `sg13_lv` / `sg13_hv` question is settled **LV** in DR-0001 §2: the
  SG13G2 process offers exactly two MOS flavors (1.2 V core, 3.3 V I/O) and
  no 1.8 V flavor, and this block is specified for the core domain.
- The dual-rail stretch is **not opened**. Opening it adds a second
  supervised rail, HV devices, and its own threshold and hysteresis rows; per
  `CLAUDE.md` that needs its own decision record.

### Row 2 — `por-vth-rise` (PROPOSED)

**Target:** `V_POR,rise` = 0.92 V – 1.06 V across all PVT corners and ramp
rates (10 µs to 100 ms).

**Definition.** `V_POR,rise` is the lowest steady VDD level above which
`RST_N` is released. It is measured without dependence on release delay:
raise VDD from 0 V at ramp rate *r* to a hold level *L*, hold *L*, and record
whether `RST_N` deasserts within `t_rel,max` (row 4). `V_POR,rise`(*r*) is
the lowest *L* that releases, found by bisection to 5 mV. For release-delay
measurements, refine the threshold bracket and transient time step until
the crossing-time uncertainty resolves the 1 µs and 1 ms limits. At
12 V/s, even a 5 mV bracket spans 417 µs. Record an inconclusive timing
measurement if the bracket straddles a pass boundary. [P]

| Quantity | Min | Max | Basis | Predicted binding corner |
|---|---|---|---|---|
| `V_POR,rise`, every PVT point, every ramp rate of §3 | **0.92 V** | **1.06 V** | [3σ] | Max at `ss` / −40 °C (slowest reference start-up); min at `ff` / +125 °C |

- **Startup and re-release.** On power-up, and after an assertion, reset
  starts low and must never release below 0.92 V. Timing begins at the
  upward crossing of the sample's `V_POR,rise`. Release after 1 µs to 1 ms
  continuously at or above that level (row 4d). Falling below it before release restarts the
  timer. Holding at or above 1.06 V for 1 ms must produce one release.
- **Already released.** Crossing 0.92 V or the sample's rising trip on the
  way down does not itself change the output. The released state persists
  above the *falling* trip. At or below that trip, apply row 4. All pin-level requirements start at VDD = 0.4 V.
- **Protected logic.** On release the receiver must operate from 0.92 V and
  finish any required startup within the minimum 1 µs hold, or provide its
  own sequencing. Its falling-rail requirement is given in row 3. [P]

### Row 3 — `por-hysteresis` (PROPOSED)

**Target:** `V_hys` = `V_POR,rise` − `V_POR,fall` ≥ 50 mV, glitch-free across
slow ramps, zero false chatter. **Stretch:** ≥ 80 mV.

**Definition.** From the released state, sweep VDD downward quasi-statically
and record the falling threshold at the comparator decision ahead of the
deglitch timer. Record the loaded pin assertion separately (row 4b). Pair
this measurement with the quasi-static rising threshold on the **same die,
at the same PVT point** to calculate `V_hys`. Use the sample's falling trip
for the overdrive and dwell measurements in §3.

| Quantity | Min | Max | Basis | Predicted binding corner |
|---|---|---|---|---|
| `V_hys` | **50 mV** (stretch 80 mV) | **150 mV** [P] | [3σ] | Min at `ff` / +125 °C; max at `ss` / −40 °C |
| `V_POR,fall` — derived, not independently specified | **0.77 V** | **1.01 V** | [3σ] | Constructed: max = 1.06 − 0.05, min = 0.92 − 0.15 |

- **Hysteresis cap.** 150 mV limits the lowest falling trip to 0.77 V.
  The near-rail TPS3839A09 has 54 mV typical hysteresis at a 0.9 V falling
  threshold. The TPS3840's 1.6–3.0 V options specify 75–125 mV. This
  design's proposed cap is 25 mV above that maximum. [P]
- **Paired trips and ramp rates.** Measure the rising and falling trips on
  every die, score their paired difference per die against the 50 mV minimum
  and 150 mV cap, and check for chatter. The hysteresis claim is qualified to
  the five §3 ramp rates plus the quasi-static sweep; intermediate rates are
  not claimed until a record bounds them. [P]
- **Chatter.** A monotonic sweep from 0 V to the corner supply and back to
  0.4 V with a hold at each endpoint must produce one release and one
  reassertion. A released part with trips at 0.95 V and 0.85 V stays
  released at 0.90 V.
- **Falling-rail integration requirement [P].** Protected logic must keep
  operating, or independently inhibit unsafe operations, for as long as
  reset can be released. That includes the hysteresis band, rejected pulses
  down to 0.60 V and the assertion latency. At the lowest falling trip,
  guaranteed deep-fault timing starts at 0.77 − 0.05 = 0.72 V. For a
  sustained linear fall of magnitude `r` V/s, the rail can reach
  `0.72 V − r × 3 µs` before reset is valid low. For a fast step it can
  already be at the dip bottom throughout that delay. Check the receiver's
  voltage/time tolerance over the actual waveform, including the unspecified
  dip region in row 4. Below 0.4 V the receiver needs its own safe power-down
  behavior. A core qualified only to 0.92 V needs separate protection.

### Row 4 — `por-reset-hold` (PROPOSED)

**Target:** a released macro rejects rectangular dips to 0.60 V or higher
with a bottom hold of at most 1 µs. An asserted output is valid down to 0.4 V.

Use the §1 reset load. Valid low is `RST_N ≤ 0.20 V`. Score a released high
at `RST_N ≥ 0.5 × VDD(t)` (strictly above 0.20 V where the two levels
coincide). For transition counting use the half-rail crossing in the valid
supply range. Verify the released high also with the pull-up removed. [P]

| ID | Prior state | Supply stimulus | Required response |
|---|---|---|---|
| 4a `por-glitch-reject` | Released | Rectangular dip with bottom ≥ 0.60 V, bottom hold ≤ 1 µs, both edges ≤ 100 ns (10–90 %) | Stay high throughout the dip and for 10 µs at the recovered corner supply. |
| 4b `por-brownout-reassert` | Released, dip qualifying | VDD continuously ≤ the sample's `V_POR,fall` − 50 mV for 3 µs | Reach valid low within 3 µs of entering that overdrive, when the rail stays at or above 0.4 V. Latch the assertion and apply 4d on recovery. |
| 4c `por-rst-valid` | In reset at startup or following reassertion | VDD ≥ 0.4 V during the asserted state | Hold valid low into 10 pF and 100 kΩ to VDD. At 0.4 V and 0.20 V output the pull-up supplies 2 µA. |
| 4d `por-reset-hold-min` | Startup or reasserted | VDD rises through the sample's `V_POR,rise` and remains there or higher | Begin one release after at least 1 µs, reaching high within 1 ms of crossing. Hold low until release. |

**Joint-extreme timing [P].** The 81-point grid varies MOS, resistor and
capacitor extremes on separate axes. Before row 4 timing is claimed, either
bound the combined worst-case delay (slowest comparator with the longest RC
filter, and the reverse) analytically from the sized netlist, or simulate
those joint extremes as additional points, and report both 1 µs rejection and
3 µs assertion at them.

**Priority and boundaries [P].** Below 0.4 V the pin is unspecified. On an
upward return through 0.4 V, including after a 0.30 V dip, apply startup
rules 4c–4d. Otherwise, a released output holds its state at or above the falling
trip. Below that trip, apply 4a to the specified fast-return pulse and 4b
to a sustained deep fault. Count only continuous time at the 4b overdrive
and restart its timer if VDD rises above that level before qualification.
Between the guarantees, either retaining high or asserting once is allowed.
Examples include a 2 µs deep pulse and a long shallow excursion within
50 mV below the falling trip.
An actual assertion always latches and follows 4c–4d. Score 4a–4d on each
applicable [Transient] waveform (§3) and evaluate the timing statistics in §4.

**Continuous-time requirement [P].** Output validity at 0.4 V excludes a
detector that depends on a sampled or clocked decision, because a default-assert
path can hold reset with its internal clock stopped. Any design must justify,
with timing and current from its own netlist, how it keeps the 4b deadline and
Iq (row 6) without a clock that may not run below its start voltage.

**Integration.** The 0.60 V immunity floor is below even the lowest 0.77 V
falling trip, so the test exercises the filter. The 1 µs minimum release
hold accommodates logic ready within 1 µs of the rising trip. A receiver
needing a longer oscillator, clock or memory startup delay must extend
reset locally. See DR-0001 §7a for vendor timing, overdrive and sink loads.

### Row 5 — `temp-accuracy` (PROPOSED)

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
| Trim | **1 point, at 27 °C and 1.20 V, on the PTAT gain** [DR-1] | — | — |
| Trim range | ≥ ±10 % of `S_P` [P] | — | Must cover the untrimmed 3σ spread once measured |
| Trim quantisation error | ≤ 0.25 °C, half-LSB at 300 K [P] | — | Inside the ±3.0 °C budget, not additional to it |
| `S_P` | ≥ 1.0 mV/K [P], and `V_PTAT` within the headroom below at every corner | [CWC] | — |
| Output headroom, `PTAT` and `CTAT` | **0.10 V ≤ V_out ≤ VDD − 0.10 V** at every PVT point [P] | [CWC] | `PTAT` max at +125 °C / 1.08 V; `CTAT` max at −40 °C / 1.08 V |

- **27 °C** is the PDK's reference temperature (`TNOM` of the device models
  and `T0` of every published temperature coefficient), so the trim point
  coincides with the models' nominal.
- **One calibration per die [P].** At 27 °C (`T₀ = 300.15 K`) and 1.20 V,
  select the available PTAT gain code that minimizes the absolute error.
  Freeze that code and that die's device mismatch draws for the entire
  temperature and supply sweep, including both extremes. Report code
  saturation, quantisation and the signed errors at each endpoint.
- **Residual offset.** For an actual transfer `V(T) = S·T + b`, ideal
  one-point gain calibration indicates `T₀·V(T)/V(T₀)`. The remaining
  error is `b·(T₀ − T)/(S·T₀ + b)`. At 1 mV/K and +1 mV offset it is
  +0.222 °C at −40 °C and −0.325 °C at +125 °C. Include the residual,
  curvature, supply dependence and finite code steps in the ±3 °C budget.
- **`CTAT` is a companion output, not a second thermometer.** It is the
  sensing junction's forward voltage at the published bias current, buffered.
  Its transfer is published by the design and characterised, but this row
  does not bound a temperature derived from it: a gain-only trim cannot
  correct its offset spread.
- **Conditional on a junction-mismatch model.** The pinned PDK ships no
  mismatch model for the sensing junction (§5). Until a decision record
  ratifies one, the 3σ verdict for this row cannot be evidenced and the row
  is conditional in the same way the gf180 sibling's statistical rows were
  before their mismatch data existed. The ±3 °C design target remains in force.
- **Architecture requirement carried from the siblings.** Both
  `gf180-temp-por` and `sky130-temp-por` measured a static-amplifier ΔVBE
  core at 5 – 25 times their ±3 °C-class budgets, dominated by amplifier
  offset and mirror mismatch. DR-0001 §4 therefore makes offset cancellation
  in the PTAT gain loop a requirement of this row, not a design option.

### Row 6 — `iq` (PROPOSED)

**Target:** ≤ 10 µA combined at `tt`, 25 °C, 1.2 V. **Stretch:** ≤ 4 µA.

| Quantity | Condition | Bound | Basis |
|---|---|---|---|
| `Iq`, quoted point | `tt`, 25 °C, 1.20 V, reset released, both functions enabled and §1 loads connected | **≤ 10 µA** (stretch ≤ 4 µA) | Nominal design target |
| `Iq`, corner extension [P] | Same operating state at every one of the 81 PVT points | **Proposed ≤ 10 µA** | Record [CWC] pending [TBD-3] |

Measure total current into the macro's VDD pin, including bias, buffers,
clock generation and switching. Begin after the rail and outputs settle and
at least 1 ms after release. Integrate over an integer number of complete
chop/auto-zero/DEM sequences with the same start and end phase. Divide the
charge by elapsed time. Double the number of whole sequences until
successive averages agree within 1 % [P]. Report the periods, window and
mean, and confirm the internal clock is running. Measure with both `PTAT` and
`CTAT` loaded per §1 and total VDD charge integrated over whole cancellation
cycles at `tt`, 25 °C, 1.20 V for the quoted point. Use that measurement at
nominal and at every corner, keeping the corner ceiling separate from the
quoted nominal target. The corner ceiling remains a proposal until
the nominal and corner totals are recorded and reviewed.

For context, TMP235 draws 9 µA typical as a sensor alone, and TPS3839 draws
0.15 µA typical as a supervisor alone on its supported rail. DR-0001 §7a
compares these single-function currents with the combined target.

### Row 7 — `area` (PROPOSED)

**Target:** ≤ 0.04 mm². **Stretch:** ≤ 0.02 mm².

- **Definition.** The bounding-box area of the top-level cell of a
  DRC-clean, LVS-matched layout, as reported by `klt stats`, pads excluded,
  guard rings, decoupling and trim straps included. This is the number that
  goes into the `README.md` status block when a layout exists.
- **Risk class: aggressive.** The nearest public evidence is the
  cross-process `gf180-temp-por` layout, whose post-compaction footprint
  measured 0.575 mm² against its own 0.05 mm² budget. SG13G2's 0.13 µm gate
  pitch helps the MOS parts, but a block of this kind is sized by its
  resistors, capacitors and junction arrays, whose densities (260 Ω/sq poly,
  1.5 fF/µm² MIM) do not scale with lithography. A layout at 0.04 mm² would
  be about 14 times smaller than that sibling's. The bound is kept unchanged
  from the draft. A measured miss will be recorded as `not met`, not
  absorbed.

### Row 8 — `area-eff` (PROPOSED)

**Target:** `bbox_tightness` = 1.0, `dead_margins_um` ≤ 15 µm on every edge,
largest empty region ≤ 30 % of the bbox; `utilization` floor set from this
block's first `economy-review`. **Stretch:** `utilization` ≥ 0.35 with an
`economy-review` pass.

- **What the row is.** The companion to row 7 required by the fleet's
  [AREA-EFF convention](https://github.com/2AMLogic/klayout-tools/blob/main/docs/design-evidence-tiers.md#area-efficiency-spec-convention-area-eff):
  row 7 bounds how much area the block takes, this row bounds how much it
  wastes. Every metric is a field `klt economy` already reports, checked in
  one command with its `--area-eff-*` flags.
- **Hard bounds (proposed).** Three metrics are unambiguous waste with no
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
- **Row 7 governs.** The `area` budget of row 7 always overrides a utilization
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
| `W-100us` | 100 µs | 0.012 V/µs | Rate ladder; rows 2, 4 |
| `W-fast` | 10 µs | 0.12 V/µs | Required by `CLAUDE.md`; rows 2, 3, 4 |

For each generated ramp, measure ΔV/Δt between its 10 % and 90 % crossings
on each uninterrupted linear segment of the stimulus trace. Check agreement
with the declared rate to the trace's time resolution. Record the measured
slope, endpoints and duration. Run the quasi-static downward sweep of row 3
at 12 V/s to 0.4 V and hold for 2 ms.

**Brown-out tests.** Start each dip released at the steady corner supply.
Use linear edges. Record both edge times, bottom hold, total continuous
time below the sample's falling trip, and continuous time at or below its
4b overdrive level. Keep applying P1–P4 through recovery and a 2 ms hold.

| Waveform | Falling edge and bottom | Return to corner supply | Expected result |
|---|---|---|---|
| Rectangular immunity (4a) | 100 ns and 10 ns falling edge (10–90 %), 1 µs bottom hold at 0.60 V; 1 ns as an unscored stress point | Rising edge equal to the falling edge (10–90 %) | Stay high at 100 ns and 10 ns; record the response at 1 ns. Include the 1.20 V starting rail and repeat at each corner supply. |
| Rectangular fault (4b) | 100 ns falling edge, 3 µs and 100 µs holds at the sample's falling trip − 50 mV and at 0.60 V | 100 ns rising edge | Valid low by the 4b deadline, then one timed release under 4d. |
| Ramp recovery | 100 ns falling edge to 0.60 V, the falling trip − 50 mV, or 0.30 V. At each bottom hold for 1, 3 and 100 µs. | Return at 12 V/s and, separately, 0.12 V/µs | Apply 4b to measured overdrive dwell. If it qualifies, reassert and then release under 4d. If VDD drops below 0.4 V, restart under 4c–4d. Otherwise apply the row 4 boundaries. |
| Valid-low load (4c) | At cold start, pause at 0.4 V for 100 µs. Separately, from released, step to 0.4 V with a 100 ns falling edge and hold for 100 µs. | Resume the startup ramp or recover at 12 V/s | Check 4c at startup and by the 4b deadline on the dip, then verify one release. |

**Edge-rate coverage [P].** A faster supply edge injects more capacitive
current (`I = C·dV/dt`) and can disturb the latch despite a shorter dwell, so
the rectangular immunity test runs at all three edge times and records the
measured edges. A 4a result is qualified to the scored 100 ns and 10 ns edges:
behaviour between them is sampled rather than bounded, and edges faster than
10 ns are not evidenced.

**The 1 ns edge is a stress point, outside pass/fail [P].** It is about
0.5 V/ns at the pin, driven by the §1 ideal 0 Ω source with no decoupling or
package model, so a disturbance there cannot be told apart from a stimulus
artifact. Run it and report the outputs; no P1–P4 pass or fail is taken from
it. Scoring it needs a stated source and package model, through a decision
record. The row 4 target text is unchanged.

**Time step [P].** The fine step applies only inside the **dip window**, from
100 ns before the falling edge starts to 100 ns after the return edge ends:
there, use a transient time step no larger than one tenth of that waveform's
edge time. Outside the window, including the 2 ms hold, the simulator's
normal step control applies. At a 1 ns edge and 1 µs hold the window is about
1.2 µs, or about 12,000 steps; the same 0.1 ns bound over the 2 ms hold would
be 2 × 10⁷. Record the largest step achieved inside the window.

For example, with a 0.77 V falling trip, the slow return from 0.60 V takes
10 ms to reach the 0.72 V deep-fault boundary and 14.2 ms to reach the
falling trip. Even a 1 µs bottom hold qualifies for 4b on that return. The
rectangular pulse with the same bottom hold must stay released.

**Ratified procedure, provisional limits.** Ratified here are the waveforms,
the grid and draw coverage, the quantities recorded and the failure of a
zero-current bias solution on any scored waveform. P1–P3, the "Expected result" column above and P4's
±5 % bias tolerance, 1 ms settling time and row 5 headroom take their limits
from, or serve, rows that are **proposed**. Apply and record them on every
draw, but report each as a result against a proposed target, not as a ratified
pass or fail. The decision record that ratifies those rows ratifies the limits.

**Per-waveform checks.** Run every §3 waveform at each of the 81 PVT points,
from discharged initial conditions for each independent startup, without
forcing the active bias solution. Run first with nominal local devices,
then with mismatch draws **at every point**, in the two stages of §4
"Coverage ladder": N ≥ 10 draws per waveform at each point, then N ≥ 100 at
the promoted points, using the libraries and seeds in §4. Apply all applicable
checks on **each draw**, including the intermediate ramps and brown-out
recoveries. Save the point, seed and waveform for each failure. [P]

- **P1 — valid low.** While startup or reasserted, check row 4c from 0.4 V
  until the permitted release edge. During a qualifying dip check its
  3 µs deadline. Mask observations below 0.4 V.
- **P2 — releases and chatter.** Check the number and timing of transitions
  from the prior state. One timed release is required per startup or
  latched assertion upon sustained recovery. A release below 0.92 V fails.
  A rejected dip permits zero transitions. An excursion in the unspecified
  region permits at most one
  assertion followed by the timed release. Any extra transition fails.
- **P3 — dip response.** Score the loaded pin against rows 4a–4d using the
  actual edges, depth and dwell. In particular a slow return is a separate
  stimulus from 4a.
- **P4 — bias startup and recovery.** At 1 ms after reaching the corner
  supply on startup or recovery, require each bias current within ±5 % of
  its intended active operating-point value for that die and both analog
  pins within row 5 headroom. Check reference startup at −40 °C and report
  reference bias and junction voltage at +125 °C against the model window
  (DR-0001 §3b). A zero-current solution fails. [P]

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
- The count and the single-axis passive and junction corners follow
  `gf180-temp-por`, but the coverage differs. There `ff` and `ss` skew every
  device family together; here they skew MOS only, so no point in this grid
  combines a MOS extreme with a resistor, capacitor or junction extreme. The
  all-family `bcs` / `wcs` harness corners are outside it. A sibling bench
  ported here needs its corner names and its reading of `ff` / `ss` remapped.

**Axes.**

| Axis | Values | Applies to |
|---|---|---|
| Temperature | −40, 27, 125 °C | Electrical rows, with 25 °C added for row 6's quoted point |
| Temperature, curvature check | 0, 50, 85 °C (interior) | Row 5 only, at `tt` and 1.20 V per trimmed die: the signed error at each interior point is reported against the ±3 °C budget, so curvature between the grid points is measured, not assumed |
| Supply, steady state | 1.08, 1.20, 1.32 V | Electrical rows |
| Supply, ramp | §3 waveforms, from 0 V | Rows 2, 3, 4, and P4 |
| Supply, dip | §3 dip grid | Row 4 |

The electrical grid has **81 points**. Rows 7–8 use the same signed-off layout.

**Scalar mismatch statistics [P].** Use the PDK's `<corner>_mismatch` sections
and enable `mm_ok = 1` on devices that support it. Sample rows 2, 3 and 5 at
every grid point and promote points to full depth by the ladder below. Keep die
identities paired across measurements (rows 3 and 5). Commit the seeds and a
mismatch-off control showing zero spread. For each metric report the points
that minimize `mean − 3σ` and maximize `mean + 3σ`, with their means, spreads,
bounds and N. These are the measured binding points. Selecting on
deterministic extrema and nominal-process temperatures alone can miss a larger
spread elsewhere. A scalar pass needs both statistical extremes inside the
bound, with the sensing-junction contribution included for row 5 (§5).

For the row 4 filter, measure two timing margins on transient draws. At the
0.60 V floor, vary rectangular bottom width to find the rejection limit on each
die (lower 3σ limit ≥ 1 µs). On a sustained fault 50 mV below that die's
falling trip, measure time from entering the overdrive to valid low (upper 3σ
limit ≤ 3 µs). Include modeled R and C mismatch alongside active-device
mismatch. Report binding points from these statistical limits as above. Every
scored startup/dip trace in the §3 test matrix must also pass P1–P4.

### Coverage ladder [P]

Full depth at all 81 points is not runnable: rows 2, 3 and 5 at N = 300 with
five ramp rates is already 121,500 die-and-rate measurements for the rising
trip, each a bisection of several transients. Coverage is therefore staged.
Every grid point sees mismatch; only promoted points get full depth. The
screen is 4,860 die-and-rate rising-trip measurements (81 × 30 × 2) against
121,500, and a tenth of the full-depth §3 transient count.

| Stage | Points | What runs | Draws per point |
|---|---|---|---|
| A — deterministic | All 81 | Every §3 waveform; rising trip at all five ramp rates | 1 (nominal local devices) |
| B — screen | All 81 | Every §3 waveform, P1–P4 per draw | N ≥ 10 per waveform |
| B — screen | All 81 | Rising trip at `W-slow` and `W-fast`, paired falling trip, row 5 error, both row 4 timing margins | N ≥ 30 |
| C — full depth | Promoted | Every §3 waveform, P1–P4 per draw | N ≥ 100 per waveform |
| C — full depth | Promoted | Rows 2 (all five ramp rates), 3 and 5 | N ≥ 300 |
| C — full depth | Promoted | Row 4 timing margins | N ≥ 100 |

**Promotion.** Apply each rule to the stage A and B results; promoted points are
their union.

1. For each scalar metric and ramp rate, the three points with the lowest
   screened `mean − 3s` and the three with the highest `mean + 3s`.
2. Any further point whose bound with the spread inflated to `1.5·s` falls
   outside the limit. This allows for the uncertainty of a 30-draw spread.
3. Every point with a P1–P4 failure in stage A or B, and for each of P4's
   settling and the 4b deadline the three points with the least margin.
4. For row 2 at intermediate ramp rates, which stage B does not sample, any
   point that stage A places among the three lowest or three highest trips.

Stage C uses new seeds; screen draws are not pooled into its statistics. A
row 5 die keeps its one calibration and runs its sweep at whichever points it
is needed.

**What this does not show.** Zero failures in 10 draws bounds a point's failure
rate only below about 26 % (95 % confidence); 100 draws bound it below about
3 %. Unpromoted points carry the weaker bound, and mismatch spread at
intermediate ramp rates is measured only at promoted points. State both with
any result.

**Budget before launch.** No netlist exists, so the time per run is unknown.
Before stage B, time each waveform class on the sized netlist and record the
run count and projected compute for stages B and C. If it does not fit, a
decision record narrows the coverage (§9); a bench does not narrow it on its
own.

## 5. Mismatch coverage and known model gaps

Read from the pinned commit's model files and from the public PDK audit
([`2AMLogic/pdks`](https://github.com/2AMLogic/pdks)). A gap here is a fact
about the evidence, not about the silicon.

| Device | Mismatch model in the PDK | Status | Consequence for evidence |
|---|---|---|---|
| `sg13_lv_nmos`, `sg13_lv_pmos` | Per instance, scaled 1/√(m·L·W): `delvto` 3.9 and 2.2 mV·µm, `factuo` 0.5 % and 0.33 %·µm, `dw` 4 nm, `dl` 2 nm | Usable | Amplifier, mirror and comparator mismatch are evidenced by Monte Carlo |
| `rppd` | Sheet resistance 1.5 %·µm plus width and length terms; the process spec's matching coefficient (15 nm) is the same number | Usable, with a known deviation: at this release the draw is `gauss(1, 1, s)`, whose mean is 1, so a `_mismatch` section raises R slightly even with the spread off. Fixed upstream after the pinned release | Records from a `_mismatch` section cite the deviation; plain sections are unaffected |
| `cap_cmim` | Area law, 1 %·µm | Usable | Filter timing rows |
| `npn13G2` | One term, `agauss(1, 0.1, s)`, on the VBIC area: a 10 % 1σ spread of every current with no emitter-multiplicity scaling | Not a Pelgrom model | It does not scale with area, and no matched-device data shows whether it over- or understates silicon; a Monte Carlo verdict that depends on it must say so |
| `pnpMPA` | **None** — the mismatch deck carries the nominal subcircuit unchanged | Gap | The PDK supplies no local sensing-pair mismatch term: [TBD-1] |

**Closing the PNP gap.** Independently bound local pair mismatch using
SG13G2 matched-device data, or a separately reviewed conservative bound
with a documented basis for this geometry, bias and temperature range.
State the differential ΔVBE spread and its correlation across temperature.
Propagate it through the same fixed-code trim and report its contribution
at both temperature extremes and supply limits. Include this term in the
row 5 statistical limits or add its justified worst-case envelope to them.
Global HBT process corners and a zero spread from the nominal PNP deck
cannot establish this bound. Keep the row 5 verdict open until [TBD-1].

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
| [TBD-3] | Whether row 6 binds corner-worst-case | Source-linked nominal and full-grid current measurements followed by EE review. |
| [TBD-4] | Receiver-specific compatibility | The macro-side voltage/time envelope is specified in rows 2–4. Each integrator must check its receiver against it, including the time to valid low. |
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

A change to the ratified parts — row 1, or a condition in §1, §3, §4 or §5
other than a limit taken from a proposed row or the junction-device selection — is a spec change and needs a decision record with the reviews that
`CLAUDE.md` requires for a spec row. Rows 2–8 are proposed: refining their
numbers with block-level evidence is what they await, and is done by a
decision record that ratifies them (EE and market review), not by amending a
ratified row. Until then no result is scored as passing or failing a
proposed row's number as if it were binding. A corrected
binding-corner prediction is not a spec change. Evidence that a row is not
met does not move the row; it is recorded, and the remedy is routed to the
design.
