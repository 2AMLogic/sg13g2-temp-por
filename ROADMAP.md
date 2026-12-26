# Roadmap

`sg13g2-temp-por` is an analog macro on the IHP SG13G2 open PDK that holds a
chip in reset through supply ramp-up and brown-out dips on the 1.2 V rail, with
no external clock, and provides a temperature-proportional output over `-40 °C`
to `125 °C` ([`README.md`](README.md)). It is driving toward **T1
(sim-validated)**: all 11 items of the klayout-tools
[design-evidence-tiers checklist](https://github.com/2AMLogic/klayout-tools/blob/main/docs/design-evidence-tiers.md)
graded `met` by `klt signoff --manifest signoff/block-manifest.json`, against a
ratified target specification (#4, [`signoff/README.md`](signoff/README.md)).
File flow issues with the tool that owns the problem. For gaps in
klayout-tools, describe the tool behavior in its tracker and keep block-specific
details here ([README](README.md#built-agent-native), [`CLAUDE.md`](CLAUDE.md)).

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
    [`sim/README.md`](sim/README.md)). The fast-ramp and brown-out benches
    and the first-generation POR graders they fed were retired in #34; the
    smoke run keeps the slow ramp and the temperature transfer. The smoke run exercises an **ideal
    behavioural stand-in** ([`sim/decks/ideal_por_ptat.spice`](sim/decks/ideal_por_ptat.spice)),
    not a design, and nothing under `sim/` has been recorded against the design.
  - The grader limits in [`sim/limits.json`](sim/limits.json) are
    **placeholders**, not the spec's values.
- [`design/`](design/README.md), [`layout/`](layout/README.md) and
  [`measurements/`](measurements/README.md) are empty apart from their READMEs
  and the bootstrap `layout/toolchain.json`.

## Now

- **Complete partial ratification** (#1, [PR #7](https://github.com/2AMLogic/sg13g2-temp-por/pull/7)).
  If the current head clears review and merges with operator ratification,
  row 1 (supply) and the verification conditions become binding. Rows 2–8
  (performance and area) remain proposed. See [Blocked and waiting](#blocked-and-waiting).
- **Choose the `klt` pin** while #1 is open. The grader version can be selected
  independently of the spec. A committed tier verdict needs that pin because
  it records the build that graded the manifest
  ([`signoff/README.md`](signoff/README.md#current-verdict)).

## Next

If PR #7 merges at its current head, the following work can begin.

- **Capture and size the schematic** (T1 item 1) in xschem under `design/`.
  Use the binding supply row and the proposed performance targets. Simulations
  of the sized design and measurements from layout will supply evidence for
  later ratification of the performance and area rows. The first temperature
  interface provides two analog outputs, `PTAT` and `CTAT`. A programmable
  temperature trip is deferred to a separate decision record. Align the
  README's “output/trip” wording with that interface
  ([target spec](https://github.com/2AMLogic/sg13g2-temp-por/blob/45855b98110be1badbea7ba2f6b6bd8ea38c2ccd/spec/target-spec.md#L20-L23),
  [DR-0001 consequences](https://github.com/2AMLogic/sg13g2-temp-por/blob/45855b98110be1badbea7ba2f6b6bd8ea38c2ccd/spec/decision-records/DR-0001-target-spec.md#L416-L441)).
- **Port the benches to the ratified conditions** (T1 items 5 and 9). Use
  the supply, stimuli, corner grid and mismatch coverage from the spec. Once
  the design netlist is available, run the multi-rate supply-ramp,
  brown-out-glitch and temperature-error benches against it. Verify transient
  startup across slow (`100 ms`), fast (`10 µs`) and brown-out-dip-and-recover
  waveforms over all PVT and mismatch corners
  ([`CLAUDE.md` §Harness bootstrap](CLAUDE.md#harness-bootstrap)).
- **Record measurements against the proposed targets.** Keep the trip,
  hysteresis and temperature-accuracy limits in [`sim/limits.json`](sim/limits.json)
  as smoke-test placeholders. Use a performance bound for signoff pass/fail
  only after a later decision record ratifies that row using block evidence
  ([target spec change control](https://github.com/2AMLogic/sg13g2-temp-por/blob/45855b98110be1badbea7ba2f6b6bd8ea38c2ccd/spec/target-spec.md#L590-L596)).

## Later

The remaining T1 items, in the order #4 lists them, all with no evidence today:

- Layout, reproducible GDS (item 2); DRC clean (item 3); LVS clean (item 4).
- Monte Carlo statistical evidence (item 6).
- Post-layout RC-extracted verification (item 7), required to reach T1.
- Characterization report (item 8).
- Structural power delivery: PDN, power connectivity, ERC (item 11).
- Attested envelopes for the artifact-anchored items (1, 2, 9, 10), then a
  committed `signoff/tier-report.json` from the pinned grader
  ([`signoff/README.md`](signoff/README.md)).

## Blocked and waiting

- **#1 / PR #7** waits on an EE review and a market review recorded against the
  PR's current head, then operator ratification and a green `2am/ratification`
  status. A new push restarts the reviews ([`CLAUDE.md`](CLAUDE.md),
  [`README.md`](README.md)).
- **#4** (the T1 tracker) rests on `loom:blocked` until all 11 items pass. It
  is a status index, not a deliverable. Its table still lists #2 and #3 as in
  intake; both are closed.
- **T1 items 1–8 and 11** depend on #1 in the
  [tracker](https://github.com/2AMLogic/sg13g2-temp-por/issues/4). Items 5–7
  also use the harness from #3. The tracker assigns item 9 (reproducible
  benches) to #3 and item 10 (repo hygiene) to #2, so work on those items
  can proceed independently of #1.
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

1. Are the README's stretch targets (dual 1.2 V / 3.3 V rail supervision,
   `±1.5 °C`, `≤ 4 µA`, `≤ 0.02 mm²`, `≥ 80 mV` hysteresis) goals to pursue
   after the base targets are met, or reference points only?
2. After T1, will the block proceed to tape-out and silicon characterization?
   [`measurements/`](measurements/README.md) is reserved for that work.
3. Which `klt` version should this repository pin, and is choosing it an agent
   task or an operator decision?
