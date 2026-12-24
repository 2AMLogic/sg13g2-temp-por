# sg13g2-temp-por

A Temperature sensor and power-on reset on the [IHP SG13G2](https://github.com/IHP-GmbH/IHP-Open-PDK) open PDK,
designed by AI agents driving
[klayout-tools](https://github.com/2AMLogic/klayout-tools) and the open-source
flow — xschem + ngspice, with layout, DRC, and LVS through klayout-tools.

It holds a chip in reset during supply ramp-up and brown-out dips on IHP SG13G2's 1.2 V rail while providing a calibrated temperature-proportional analog/threshold output over `-40 °C` to `125 °C`.

## Status

```
Area (measured, post-layout): not yet measured
Design stage: spec
```

<!-- The two fields above are correct as they stand for a repo where nothing is
     built yet, so there is nothing to fill in here — only to keep current. They
     are a fixed-location summary a chip-level integrator reads without parsing
     the prose below, so the keys, their spelling, and their order do not change.

     Area (measured, post-layout): the as-built area of a DRC-clean,
     LVS-matched layout, as a number with units (e.g. 1.059 mm²), taken from
     this repo's own committed measurement. Never a target, a plan, or an
     estimate — the proposed bound is the AREA row of the target-specification
     table below. Until a layout exists, the literal "not yet measured".

     Design stage: exactly one token, from this ladder, in order —
     spec | schematic-sim | layout-DRC-LVS-clean | extracted-verified | silicon
     — describing what this repo has produced and recorded evidence for, never
     what it is aiming at. One token; not a range, not a hedge, not prose. -->

**Specification phase.** The target specification is partially ratified (row 1 and the conditions); nothing is
designed yet, nothing has been taped out, and nothing has been measured.

**Not being built yet:**
- **Multi-channel remote diode scanner or SPI register bank.** Delivers the clean-reset POR/brown-out supervisor and core temperature-sensing output/trip macro first.
- **External crystal clock dependency.** POR assertion and de-assertion must operate autonomously with zero external clock from `VDD = 0 V` upward.

## Built agent-native

Every specification, decision record, testbench, and line of documentation in
this repo is produced by AI agents working from a ratified spec and an
append-only evidence trail — not human-authored work that agents merely
assisted with. Verification is the product: every claim traces to a recorded
result. Where the agents hit friction with the open-source tooling — most often
[klayout-tools](https://github.com/2AMLogic/klayout-tools) — that friction gets
filed as a public issue against the tool itself, so the fix benefits everyone
using IHP SG13G2, not just this repo.

## Target specification (PARTIALLY RATIFIED, see DR-0001)

Row 1 (supply, as a design input) and the verification stimulus and grid are
ratified. The junction-device choice, rows 2–8, and the pass limits taken from
them, are **proposed** targets pending block-level evidence; none is claimed as met.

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

This target spec is partially ratified (row 1 and the conditions) through
[`DR-0001`](spec/decision-records/DR-0001-target-spec.md), on the pull request
of issue #1; [`spec/target-spec.md`](spec/target-spec.md) holds each row's
definition, test condition, load model and corner matrix. A separate EE
reviewer and a separate market reviewer, neither the author of the PR or of
the design, read centrally pinned instructions and record their reviews
against the PR's current head; the operator then ratifies, and the
`2am/ratification` status turns green. The review instructions are not stored
in this repo, and a new push to the PR starts the reviews over.

## Repo layout

```
design/        schematics (xschem)
layout/        physical verification (DRC/LVS) + its tooling; artifact locations set by the adopted flow
measurements/  silicon characterization (empty until tape-out)
sim/           analog testbenches + PVT corner results
spec/          target spec (partially ratified) + decision records
WORK_LOG.md    merged PRs and closed issues (maintained by the Guide role)
WORK_PLAN.md   backlog snapshot from label state (maintained by the Guide role)
```

## License

Apache License 2.0 — see [LICENSE](LICENSE).
