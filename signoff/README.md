# signoff

This block's **machine-readable claim about its own T1 evidence**, and the
verdict the `klt signoff` grader renders from it. Verification is the product:
this directory is where "the block is done" stops being prose and becomes a
claim a tool re-grades on every run.

| File | What it is |
|---|---|
| [`block-manifest.json`](block-manifest.json) | The claim. Declares the block (`sg13g2-temp-por`, IHP SG13G2), its `kind`, and per T1 checklist item the evidence envelope that backs it. This is the file `klt signoff --manifest` and the fleet roll-up (`klt signoff --fleet`) consume. |

Checklist: [`klayout-tools/docs/design-evidence-tiers.md`](https://github.com/2AMLogic/klayout-tools/blob/main/docs/design-evidence-tiers.md).
Grader contract: [`klayout-tools/docs/cli/signoff.md`](https://github.com/2AMLogic/klayout-tools/blob/main/docs/cli/signoff.md), "Tier-verdict report".

## Current verdict

`tier: none` — **0 of 11 T1 items met.** Every item grades `unmet` /
`no_evidence`, which is the honest reading of a repo at the `spec` stage of its
[README status fence](../README.md#status): nothing is designed, simulated or
laid out, so there is no passing, fresh envelope to cite.

The manifest's `evidence` map is deliberately empty. An item is `met` only
when it cites a passing `klt`-native envelope whose provenance is fresh, so an
entry lands in that map when the work that backs it lands — never ahead of it.
Items 1, 2, 9 and 10 additionally accept only an artifact-anchored envelope that
`klt signoff --attest <item> --inventory <file>` produces; re-attesting one is
the repo owner's sign-off action, not a way to clear a red check.

No `tier-report.json` is committed yet. A verdict of record is stamped with the
build that graded it, and the grader is not pinned until this repo chooses its
`klt` pin (`layout/toolchain.json` is still the bootstrap starter); until then
the report is re-rendered, not banked.

## Re-grading

Needs only `klt`; no PDK, xschem or ngspice — `--manifest` reads committed JSON
and nothing else. Exit `0` means T1, exit `3` means below T1; both are verdicts,
and any other exit is an error.

```bash
klt signoff --manifest signoff/block-manifest.json
```

On a shared host, grade through a throwaway environment rather than a host-wide
install:

```bash
uvx --from "klayout-tools==<pin>" klt signoff --manifest signoff/block-manifest.json
```

The repository-side gate that *does* run in CI today is
[`sim/tools/repo_hygiene.py`](../sim/tools/repo_hygiene.py), which keeps this
manifest syntactically valid JSON on every push and pull request.
