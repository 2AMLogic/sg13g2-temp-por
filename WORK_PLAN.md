# Work Plan

Backlog snapshot from current GitHub label state, maintained by the Guide role.

The body below is a snapshot of GitHub label state as of the last merged docs-maintenance PR — it may lag live labels until the next one merges. The `_Generated:` stamp at the top of the generated region dates the snapshot; `git log -1 -- WORK_PLAN.md` finds the merge that wrote it.

<!-- Maintained automatically by the Guide triage agent. Manual edits are fine but may be overwritten. -->

<!-- guide:plan-body:start -->
_Generated: 2026-12-30T12:29:44Z (snapshot; compare against live labels)_
## Operator Attention: Merge-Risk-Hold Pileup

Judge-approved PRs under a hold (`loom:blocked` or `loom:operator`) — a human merge decision, or the prerequisite shown, is missing.

- **#143**: Remove the temperature core's slow-ramp lock-up (costs 125 C accuracy) *(held: champion merge-risk hold)*

## Very Important

`loom:very-important` (one counts per workspace); every stage takes these first.

_None._

## Important

`loom:important`; taken before unlabelled work.

_None._

## Ready

Human-approved issues (`loom:issue`) ready for implementation — excluding held (`loom:blocked`/`loom:operator`/`loom:frozen`), `loom:building`, and issues with an open linked PR (native admission `OPEN_PR`; listed under Issues with Open PRs).

_None._

## Issues with Open PRs (Not Dispatchable)

`loom:issue` issues an open linked PR already holds — native admission would refuse them (`OPEN_PR`); listed with the PR and its stage, not counted above.

_None._

## In Progress

Issues currently being built (`loom:building`).

- **#83**: Make the reset filter reject a 1 µs dip and still catch a 3 µs one over resistor and capacitor spread
- **#136**: Temperature core locks into a high-current state on the slow supply ramp at -40 C / 1.08 V

## PRs Awaiting Review

PRs waiting on Judge (`loom:review-requested`).

_None._

## Approved (Awaiting Merge)

PRs that passed review (`loom:pr`); unmarked PRs are queued for Champion auto-merge, PRs marked `*(held …)*` are not (the hold decides), and PRs marked `*(draft: not queued)*` are drafts the Champion queue skips.

- **#143**: Remove the temperature core's slow-ramp lock-up (costs 125 C accuracy) — closes #136 *(held: champion merge-risk hold)*

## Proposed

Issues carrying `loom:curated`.

- **#83**: Make the reset filter reject a 1 µs dip and still catch a 3 µs one over resistor and capacitor spread *(curated)*
- **#136**: Temperature core locks into a high-current state on the slow supply ramp at -40 C / 1.08 V *(curated)*
- **#144**: clock_gen: the 100 ms supply ramp has no completed simulation *(curated)* *(held)*

## Proposed (Architect / Hermit)

- **#38**: Use the checked-in PDK library paths in both device campaign runners *(hermit)* *(held)*
- **#51**: Remove the unused waveform category from POR supply stimulus objects *(hermit)* *(held)*
- **#56**: Use the reset-path variant as the batch group *(hermit)* *(held)*
- **#81**: Drop the unreachable old-record fallbacks from the harness Markdown renderer *(hermit)* *(held)*
- **#95**: Retire the unused harness run/selftest path and its report writer *(hermit)* *(held)*
- **#99**: Remove the unused artifact reader from the POR brown-out runner *(hermit)* *(held)*
- **#126**: Share PDK directive rendering across the reset-path deck generators *(hermit)*
- **#131**: Read clock-grid job metadata once when recording *(hermit)*
- **#139**: Use one waveform snapshot for the slow-ramp probe *(hermit)*
- **#146**: Reuse decoded phase transitions in the clock grader *(hermit)*
- **#151**: Keep temperature-core transcript checks in one verifier test *(hermit)*
- **#153**: Remove the unread EXCERPT_PERIODS setting and unused tarfile import from clock_gen scripts *(hermit)*
- **#154**: Use the shared measurement reader directly in both POR reference recorders *(hermit)*
- **#155**: Read only the selected temperature-core netlist when building decks *(hermit)*
- **#157**: Render reset-step records from the transcripts already checked *(hermit)*
- **#158**: Archive the fleet report used to grade the real-clock comparison *(hermit)*
- **#160**: Reuse the grid record formatter in the slow-ramp recorder *(hermit)*

## Epics

_None._

## Backlog Balance

| Bucket | Count |
|------|-------|
| Operator merge-risk holds | 1 |
| Very important | 0 |
| Important | 0 |
| Ready (`loom:issue`, net of holds/building/open-linked-PRs) | 0 |
| In Progress (`loom:building`) | 2 |
| Held, no other bucket | 3 |
| PRs awaiting review | 0 |
| Approved PRs awaiting merge | 1 |
| Curated | 3 |
| Architect / Hermit proposals | 17 |
| Active epics | 0 |
<!-- guide:plan-body:end -->
