# Work Log

Chronological record of merged PRs and closed issues, maintained by the Guide role.

<!-- Maintained automatically by the Guide triage agent. Entries are grouped by date, newest first. -->

## Archives

_None yet._

## Entries

### 2026-12-26

- **PR #39**: design: characterize the first-cut POR reset path with an ideal reference (#25)
- **PR #49**: sim(por-vref): read a failed attempt's stderr once for its diagnostic and the selected result (#46)
- **Issue #46** (closed): Reuse the captured stderr for selected POR reference failures
- **PR #48**: refactor(sim): build the POR supply catalogue once per command (#44)
- **Issue #44** (closed): Build the POR supply waveform catalogue once per command
- **PR #47**: sim(por-vref): resolve the ten open discharged-start points with backward Euler, continue an archived campaign (#24)
- **Issue #24** (closed): Design a first-cut sub-1 V npn13G2 reference and test its startup from a discharged supply
- **PR #43**: fix(sim): read each temp-core stdout once when selecting retries (#42)
- **Issue #42** (closed): Read each temp-core stdout once when selecting retries
- **PR #41**: sim(por-vref): retry aborted units at the next solver setting, sample the junctions at ramp end (#24)
- **PR #37**: sim(por-vref): record the PVT campaign from the batch fleet, add --capacity (#24)

### 2026-12-25

- **PR #35**: sim(por-vref): read only units that passed, add attach and the -40 C table (#24)
- **Issue #23** (closed): Generate the spec section 3 supply ramps and dips and grade them with checks P1 to P4
- **PR #33**: feat(sim): generate the spec section 3 ramps and dips and grade them with P1-P4
- **Issue #26** (closed): Design a first-cut offset-cancelled PTAT/CTAT core on the pnpMPA junction pair
- **PR #32**: design: first-cut offset-cancelled PTAT/CTAT core with partial tt record (#26)

- **PR #30**: Add first-cut npn13G2 sub-1 V reference and startup benches (PVT grid still pending)
- **PR #19**: feat(sim): register the spec §4 nine-corner set; add DR-0002
- **Issue #16** (closed): Register the spec §4 nine-corner process set in the sim harness

### 2026-12-24

- **PR #21**: refactor(sim): drop unused _is_valid_variant_dir and test-only Pdk.required_files
- **Issue #20** (closed): Remove unused _is_valid_variant_dir wrapper and test-only Pdk.required_files from sim/harness/pdk.py
- **PR #7**: docs: add target spec and ratifying decision record DR-0001
- **Issue #1** (closed): Draft and ratify the target spec

### 2026-12-21

- **PR #14**: docs: write the roadmap

### 2026-12-17

- **PR #12**: Bump Repo Skills 0.29.15 -> 0.29.20

### 2026-12-16

- **PR #9**: fix: README Status scan skips fenced examples; clearer area hint
- **Issue #6** (closed): repo_hygiene: area fence rejects ASCII unit spellings; Status scan counts headings inside code fences
- **PR #8**: feat: add SG13G2 PDK wiring, waveform graders and ideal-deck smoke run
- **Issue #3** (closed): Bootstrap block-specific simulation and verification harness extensions

### 2026-12-15

- **PR #5**: feat: add T1 signoff manifest, CI workflow and repo-hygiene gate
- **Issue #2** (closed): Bootstrap T1 item 10 signoff manifest and CI workflow
