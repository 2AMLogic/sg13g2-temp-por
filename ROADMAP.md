# Roadmap

`sg13g2-temp-por` is an analog macro on the IHP SG13G2 open PDK that holds a
chip in reset through supply ramp-up and brown-out dips on the 1.2 V rail, with
no external clock, and provides a temperature-proportional output over `-40 °C`
to `125 °C` ([`README.md`](README.md)). It is driving toward **T1
(sim-validated)**: all 11 items of the klayout-tools
[design-evidence-tiers checklist](https://github.com/2AMLogic/klayout-tools/blob/main/docs/design-evidence-tiers.md)
graded `met` by `klt signoff --manifest signoff/block-manifest.json`, against a
ratified target specification (#4, [`signoff/README.md`](signoff/README.md)).
It is also a canary: every place the open-source flow is awkward, missing or
wrong is filed as a generic tool issue against klayout-tools
([`CLAUDE.md`](CLAUDE.md)).

Status as of 2026-12-21, `main` @ `a82338d`. This file orders the work. It is
not evidence: the claim of record is
[`signoff/block-manifest.json`](signoff/block-manifest.json), the stage of
record is the [README status fence](README.md#status), the bounds of record are
in [`spec/`](spec/README.md) once ratified, and the living T1 index is #4.
`WORK_PLAN.md` is a generated snapshot of the tracker, not direction.

## Where it stands

- **Stage: `spec`.** Nothing is designed, simulated against the design, laid
  out, taped out or measured. Area is "not yet measured"
  ([README status fence](README.md#status)).
- **T1: 0 of 11 items met.** The manifest's `evidence` map is deliberately
  empty, and no `tier-report.json` is committed
  ([`signoff/README.md`](signoff/README.md#current-verdict)).
- **The target specification on `main` is a draft.** The README table is marked
  `DRAFT`, and [`spec/`](spec/README.md) holds only its README. The spec and
  its decision record `DR-0001` exist on the open PR #7, not on `main`.
- **Done and merged, as scaffolding only:**
  - Signoff manifest, CI workflow and the repo-hygiene gate
    ([`sim/tools/repo_hygiene.py`](sim/tools/repo_hygiene.py)) (#2, PR #5, #6).
  - SG13G2 PDK wiring, waveform graders and four smoke testbenches (slow ramp,
    fast ramp, brown-out dip-and-recover, temperature transfer) (#3, PR #8;
    [`sim/README.md`](sim/README.md)). The smoke run exercises an **ideal
    behavioural stand-in** ([`sim/decks/ideal_por_ptat.spice`](sim/decks/ideal_por_ptat.spice)),
    not a design, and nothing under `sim/` has been recorded against the design.
  - The grader limits in [`sim/limits.json`](sim/limits.json) are
    **placeholders**, not the spec's values.
- [`design/`](design/README.md), [`layout/`](layout/README.md) and
  [`measurements/`](measurements/README.md) are empty apart from their READMEs
  and the bootstrap `layout/toolchain.json`.

## Now

- **Ratify the target spec** (#1, PR #7). The operator ruled on PR #7 for a
  partial ratification: the supply row and the verification conditions are
  ratified, and the performance and area rows stay proposed. The PR is approved
  by the code reviewer and waits on the two ratification reviews at its current
  head (see [Blocked and waiting](#blocked-and-waiting)). Everything else in
  the T1 checklist is recorded as blocked on this (#4).

## Next

No issue is filed for any of these yet. Each follows from a file on `main`, and
each waits on #1.

- **Replace the placeholder grader limits** in `sim/limits.json` with the
  ratified bounds. The file says issue #1 "replaces these numbers when its
  decision record merges".
- **Design sources** (T1 item 1): schematics in xschem under `design/`
  (#4, [`README.md`](README.md#repo-layout)).
- **Real testbenches against the design** (T1 items 5 and 9): retarget the
  multi-rate supply-ramp, brown-out-glitch and temperature-error benches named
  in [`CLAUDE.md` §Harness bootstrap](CLAUDE.md#harness-bootstrap), and verify
  transient startup across slow (`100 ms`), fast (`10 µs`) and
  brown-out-dip-and-recover waveforms over all PVT and mismatch corners. DC
  sweeps alone do not count ([`CLAUDE.md`](CLAUDE.md)).
- **Choose the `klt` pin.** `layout/toolchain.json` is still the bootstrap
  starter, and a verdict of record cannot be committed until the grader is
  pinned ([`signoff/README.md`](signoff/README.md#current-verdict)).

## Later

The remaining T1 items, in the order #4 lists them, all with no evidence today:

- Layout, reproducible GDS (item 2); DRC clean (item 3); LVS clean (item 4).
- Monte Carlo statistical evidence (item 6).
- Post-layout RC-extracted verification (item 7).
- Characterization report (item 8).
- Structural power delivery: PDN, power connectivity, ERC (item 11).
- Attested envelopes for the artifact-anchored items (1, 2, 9, 10), then a
  committed `signoff/tier-report.json` from the pinned grader
  ([`signoff/README.md`](signoff/README.md)).
- The README status ladder continues past T1 to `extracted-verified` and
  `silicon`; the repository does not say whether or when a tape-out is planned
  (see [Open direction questions](#open-direction-questions)).

## Blocked and waiting

- **#1 / PR #7** waits on an EE review and a market review recorded against the
  PR's current head, then operator ratification and a green `2am/ratification`
  status. A new push restarts the reviews ([`CLAUDE.md`](CLAUDE.md),
  [`README.md`](README.md)).
- **#4** (the T1 tracker) rests on `loom:blocked` until all 11 items pass. It
  is a status index, not a deliverable. Its table still lists #2 and #3 as in
  intake; both are closed.
- **T1 items 1 to 8 and 11** are recorded in #4 as blocked on #1.
- **A committed tier verdict** waits on the `klt` pin (above).
- **#11** is an automated digest of held PRs, not a work item.

## Not planned

- **A multi-channel remote diode scanner or an SPI register bank.** The
  supervisor and the core temperature-sensing macro come first
  ([`README.md`](README.md#status)).
- **Any external crystal or clock dependency.** Reset assertion and release
  must work with no external clock from `VDD = 0 V` upward
  ([`README.md`](README.md#status)).
- **RTL, synthesis or place-and-route.** The block is a single analog
  partition, and the reset output chain is hand-captured logic verified in
  SPICE ([`signoff/block-manifest.json`](signoff/block-manifest.json)).
- **Relaxing a ratified bound to make a result pass.** A spec change goes
  through `spec/` with a decision record ([`CLAUDE.md`](CLAUDE.md)).
- **Filling the manifest ahead of the work.** An item is `met` only when it
  cites a passing, fresh envelope, and re-attesting one is the repository
  owner's sign-off, not an agent's way to clear a red check
  ([`signoff/README.md`](signoff/README.md)).

## Open direction questions

1. Once PR #7 merges with its performance and area rows still proposed, should
   schematic design and sizing start against those proposed rows, or wait until
   they are ratified? And what evidence is expected to ratify them?
2. The README describes the output as "analog/threshold" and the macro as
   "output/trip", while PR #7 notes that `DR-0001` defers a trip output. Which
   description holds for the first deliverable?
3. Are the README's stretch targets (dual 1.2 V / 3.3 V rail supervision,
   `±1.5 °C`, `≤ 4 µA`, `≤ 0.02 mm²`, `≥ 80 mV` hysteresis) goals to pursue
   after the base targets are met, or reference points only?
4. Is T1 the end goal for this block, or is it expected to climb the README
   ladder to `extracted-verified` and `silicon`? `measurements/` says "empty
   until tape-out", and nothing in the repository says a tape-out is planned.
5. Which `klt` version should this repository pin, and is choosing it an agent
   task or an operator decision?
