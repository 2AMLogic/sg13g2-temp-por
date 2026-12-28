# Work Plan

Backlog snapshot from current GitHub label state, maintained by the Guide role.

The body below is a snapshot of GitHub label state as of the last merged docs-maintenance PR — it may lag live labels until the next one merges. The `_Generated:` stamp at the top of the generated region dates the snapshot; `git log -1 -- WORK_PLAN.md` finds the merge that wrote it.

<!-- Maintained automatically by the Guide triage agent. Manual edits are fine but may be overwritten. -->

<!-- guide:plan-body:start -->
_Generated: 2026-12-28T01:23:50Z (snapshot; compare against live labels)_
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

_None._

## Issues with Open PRs (Not Dispatchable)

`loom:issue` issues an open linked PR already holds — native admission would refuse them (`OPEN_PR`); listed with the PR and its stage, not counted above.

_None._

## In Progress

Issues currently being built (`loom:building`).

- **#82**: Hold the reset comparator's threshold and hysteresis over temperature
- **#83**: Make the reset filter reject a 1 µs dip and still catch a 3 µs one over resistor and capacitor spread
- **#84**: Design the 400 kHz oscillator and phase divider for the temperature core's chopping
- **#85**: Second cut of the temperature core: fix the error at 1.08 V and fit the current budget
- **#86**: Test the voltage reference on brown-outs, partial-discharge restarts and device mismatch

## PRs Awaiting Review

PRs waiting on Judge (`loom:review-requested`).

_None._

## Approved (Awaiting Merge)

PRs that passed review (`loom:pr`); unmarked PRs are queued for Champion auto-merge, PRs marked `*(held …)*` are not (the hold decides), and PRs marked `*(draft: not queued)*` are drafts the Champion queue skips.

_None._

## Proposed

Issues carrying `loom:curated`.

- **#82**: Hold the reset comparator's threshold and hysteresis over temperature *(curated)*
- **#83**: Make the reset filter reject a 1 µs dip and still catch a 3 µs one over resistor and capacitor spread *(curated)*
- **#84**: Design the 400 kHz oscillator and phase divider for the temperature core's chopping *(curated)*
- **#85**: Second cut of the temperature core: fix the error at 1.08 V and fit the current budget *(curated)*
- **#86**: Test the voltage reference on brown-outs, partial-discharge restarts and device mismatch *(curated)*

## Proposed (Architect / Hermit)

- **#38**: Use the checked-in PDK library paths in both device campaign runners *(hermit)* *(held)*
- **#51**: Remove the unused waveform category from POR supply stimulus objects *(hermit)* *(held)*
- **#56**: Use the reset-path variant as the batch group *(hermit)* *(held)*
- **#81**: Drop the unreachable old-record fallbacks from the harness Markdown renderer *(hermit)* *(held)*

## Epics

_None._

## Backlog Balance

| Bucket | Count |
|------|-------|
| Operator merge-risk holds | 0 |
| Very important | 0 |
| Important | 0 |
| Ready (`loom:issue`, net of holds/building/open-linked-PRs) | 0 |
| In Progress (`loom:building`) | 5 |
| Held, no other bucket | 2 |
| PRs awaiting review | 0 |
| Approved PRs awaiting merge | 0 |
| Curated | 5 |
| Architect / Hermit proposals | 4 |
| Active epics | 0 |
<!-- guide:plan-body:end -->
