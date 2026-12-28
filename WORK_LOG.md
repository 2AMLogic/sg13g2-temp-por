# Work Log

Chronological record of merged PRs and closed issues, maintained by the Guide role.

<!-- Maintained automatically by the Guide triage agent. Entries are grouped by date, newest first. -->

## Archives

_None yet._

## Entries

### 2026-12-27

- **PR #76**: sim(reset-path): record the 10 ns return in the last 24 full units and the 32 nocap controls, completing the grid (#25)
- **PR #79**: refactor(por-vref): select retries from one campaign load (#78)
- **PR #77**: refactor(reset-path): share release measurement formatting across tables
- **PR #73**: refactor(harness,reset-path): drop test-only Pdk.model_lib and unread streams arg (#72)
- **PR #74**: sim(harness): remove the unused VERDICTS tuple and Waveform.n property (#71)
- **PR #70**: sim(reset-path): record the 10 ns return in 52 more units at the other supplies (#25)
- **Issue #25** (closed): Design a first-cut reset path: divider, hysteresis comparator, deglitch latch and RST_N driver
- **Issue #78** (closed): Use one campaign load to select POR reference retries
- **Issue #75** (closed): Share release measurement formatting across reset-path tables
- **Issue #72** (closed): Remove the test-only Pdk.model_lib property and the unread streams argument of the reset record writer
- **Issue #71** (closed): Remove the unused VERDICTS tuple and Waveform.n property from the sim graders

### 2026-12-26

- **PR #68**: sim(reset-path): record the 10 ns return in eight HBT units and list what the fleet refused (#25)
- **PR #69**: sim(reset-path): read ngspice stdout through harness.measurements in the recorder (#66)
- **PR #67**: sim(reset-path): record the 10 ns return at ff, fs and tt (#25)
- **PR #64**: sim(reset-path): record the 10 ns return at bcs and wcs (#25)
- **PR #65**: sim(harness): drop the orphaned Waveform.max_sample_gap helper
- **PR #63**: sim(reset-path): record the remaining corners and the nohys controls (#25)
- **PR #62**: sim(reset-path): trace the 12 V/s return at 10 ns and bracket its crossing on the edge's own rail history (#53)
- **PR #60**: sim(harness): share the ngspice stdout reader between the campaign recorders (#40)
- **PR #55**: sim(reset-path): record the retry-ladder re-run and the res_wcs corner (#25)
- **PR #59**: sim(harness): retire the first-generation POR graders and their smoke benches (#34)
- **PR #58**: refactor(sim): remove four never-passed optional harness parameters (#29)
- **PR #57**: sim(temp-core): drop the unused Q1 crossing-time measurements (#36)
- **PR #54**: sim(reset-path): run the reset-path grid on the fleet in slices and record the corners (#25)
- **PR #50**: refactor(sim): read the POR reference netlist once per campaign operation (#45)
- **Issue #66** (closed): Use harness.measurements to parse ngspice stdout in the reset recorder
- **Issue #61** (closed): Remove the Waveform.max_sample_gap helper orphaned by the retired POR graders
- **Issue #53** (closed): Resolve the 12 V/s return from 0.4 V at 10 ns so its release-delay result can qualify
- **Issue #40** (closed): Share ngspice stdout parsing between the two campaign recorders
- **Issue #34** (closed): Retire the first-generation POR graders now covered by the spec section 3 checks
- **Issue #29** (closed): Remove four never-passed optional parameters from the sim harness report and runner
- **Issue #36** (closed): Drop unused Q1 crossing-time measurements from future temp-core decks
- **Issue #45** (closed): Use one netlist snapshot for each POR reference campaign operation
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
