# Work Plan

Backlog snapshot from current GitHub label state, maintained by the Guide role.

The body below is a snapshot of GitHub label state as of the last merged docs-maintenance PR — it may lag live labels until the next one merges. The `_Generated:` stamp at the top of the generated region dates the snapshot; `git log -1 -- WORK_PLAN.md` finds the merge that wrote it.

<!-- Maintained automatically by the Guide triage agent. Manual edits are fine but may be overwritten. -->

<!-- guide:plan-body:start -->
_Generated: 2026-12-25T14:27:00Z (snapshot; compare against live labels)_
## Operator Attention: Merge-Risk-Hold Pileup

Judge-approved PRs under a hold (`loom:blocked` or `loom:operator`) — a human merge decision, or the prerequisite shown, is missing.

_None._

## Very Important

`loom:very-important` (one counts per workspace); every stage takes these first.

_None._

## Important

`loom:important`; taken before unlabelled work.

- **#24**: Design a first-cut sub-1 V npn13G2 reference and test its startup from a discharged supply

## Ready

Human-approved issues (`loom:issue`) ready for implementation — excluding held (`loom:blocked`/`loom:operator`/`loom:frozen`), `loom:building`, and issues with an open linked PR (native admission `OPEN_PR`; listed under Issues with Open PRs).

- **#23**: Generate the spec section 3 supply ramps and dips and grade them with checks P1 to P4
- **#24**: Design a first-cut sub-1 V npn13G2 reference and test its startup from a discharged supply
- **#25**: Design a first-cut reset path: divider, hysteresis comparator, deglitch latch and RST_N driver

## Issues with Open PRs (Not Dispatchable)

`loom:issue` issues an open linked PR already holds — native admission would refuse them (`OPEN_PR`); listed with the PR and its stage, not counted above.

_None._

## In Progress

Issues currently being built (`loom:building`).

- **#26**: Design a first-cut offset-cancelled PTAT/CTAT core on the pnpMPA junction pair

## PRs Awaiting Review

PRs waiting on Judge (`loom:review-requested`).

_None._

## Approved (Awaiting Merge)

PRs that passed review (`loom:pr`); unmarked PRs are queued for Champion auto-merge, PRs marked `*(held …)*` are not (the hold decides).

_None._

## Proposed

Issues carrying `loom:curated`.

- **#23**: Generate the spec section 3 supply ramps and dips and grade them with checks P1 to P4 *(curated)*
- **#24**: Design a first-cut sub-1 V npn13G2 reference and test its startup from a discharged supply *(curated)*
- **#25**: Design a first-cut reset path: divider, hysteresis comparator, deglitch latch and RST_N driver *(curated)*
- **#26**: Design a first-cut offset-cancelled PTAT/CTAT core on the pnpMPA junction pair *(curated)*

## Proposed (Architect / Hermit)

- **#29**: Remove four never-passed optional parameters from the sim harness report and runner *(hermit)* *(held)*

## Epics

_None._

## Backlog Balance

| Bucket | Count |
|------|-------|
| Operator merge-risk holds | 0 |
| Very important | 0 |
| Important | 1 |
| Ready (`loom:issue`, net of holds/building/open-linked-PRs) | 3 |
| In Progress (`loom:building`) | 1 |
| Held, no other bucket | 2 |
| PRs awaiting review | 0 |
| Approved PRs awaiting merge | 0 |
| Curated | 4 |
| Architect / Hermit proposals | 1 |
| Active epics | 0 |
<!-- guide:plan-body:end -->
