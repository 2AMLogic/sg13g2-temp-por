# Work Plan

Backlog snapshot from current GitHub label state, maintained by the Guide role.

The body below is a snapshot of GitHub label state as of the last merged docs-maintenance PR — it may lag live labels until the next one merges. The `_Generated:` stamp at the top of the generated region dates the snapshot; `git log -1 -- WORK_PLAN.md` finds the merge that wrote it.

<!-- Maintained automatically by the Guide triage agent. Manual edits are fine but may be overwritten. -->

<!-- guide:plan-body:start -->
_Generated: 2026-12-26T16:56:43Z (snapshot; compare against live labels)_
## Operator Attention: Merge-Risk-Hold Pileup

Judge-approved PRs under a hold (`loom:blocked` or `loom:operator`) — a human merge decision, or the prerequisite shown, is missing.

_None._

## Very Important

`loom:very-important` (one counts per workspace); every stage takes these first.

_None._

## Important

`loom:important`; taken before unlabelled work.

_None._

## Ready

Human-approved issues (`loom:issue`) ready for implementation — excluding held (`loom:blocked`/`loom:operator`/`loom:frozen`), `loom:building`, and issues with an open linked PR (native admission `OPEN_PR`; listed under Issues with Open PRs).

- **#25**: Design a first-cut reset path: divider, hysteresis comparator, deglitch latch and RST_N driver

## Issues with Open PRs (Not Dispatchable)

`loom:issue` issues an open linked PR already holds — native admission would refuse them (`OPEN_PR`); listed with the PR and its stage, not counted above.

_None._

## In Progress

Issues currently being built (`loom:building`).

- **#45**: Use one netlist snapshot for each POR reference campaign operation

## PRs Awaiting Review

PRs waiting on Judge (`loom:review-requested`).

- **#50**: refactor(sim): read the POR reference netlist once per campaign operation (#45)

## Approved (Awaiting Merge)

PRs that passed review (`loom:pr`); unmarked PRs are queued for Champion auto-merge, PRs marked `*(held …)*` are not (the hold decides).

_None._

## Proposed

Issues carrying `loom:curated`.

- **#25**: Design a first-cut reset path: divider, hysteresis comparator, deglitch latch and RST_N driver *(curated)*

## Proposed (Architect / Hermit)

- **#29**: Remove four never-passed optional parameters from the sim harness report and runner *(hermit)*
- **#34**: Retire the first-generation POR graders now covered by the spec section 3 checks *(hermit)*
- **#36**: Drop unused Q1 crossing-time measurements from future temp-core decks *(hermit)*
- **#38**: Use the checked-in PDK library paths in both device campaign runners *(hermit)* *(held)*
- **#40**: Share ngspice stdout parsing between the two campaign recorders *(hermit)*
- **#51**: Remove the unused waveform category from POR supply stimulus objects *(hermit)*

## Epics

_None._

## Backlog Balance

| Bucket | Count |
|------|-------|
| Operator merge-risk holds | 0 |
| Very important | 0 |
| Important | 0 |
| Ready (`loom:issue`, net of holds/building/open-linked-PRs) | 1 |
| In Progress (`loom:building`) | 1 |
| Held, no other bucket | 2 |
| PRs awaiting review | 1 |
| Approved PRs awaiting merge | 0 |
| Curated | 1 |
| Architect / Hermit proposals | 6 |
| Active epics | 0 |
<!-- guide:plan-body:end -->
