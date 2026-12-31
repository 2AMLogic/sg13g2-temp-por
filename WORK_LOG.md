# Work Log

Chronological record of merged PRs and closed issues, maintained by the Guide role.

<!-- Maintained automatically by the Guide triage agent. Entries are grouped by date, newest first. -->

## Archives

_None yet._

## Entries

### 2026-12-31

- **PR #182**: Render reset-step records from verified transcripts
- **PR #186**: Reuse the grid record formatter in the slow-ramp recorder
- **PR #184**: refactor(reset-path): share PDK directive rendering across the deck generators
- **PR #183**: Reuse decoded phase transitions in the clock grader
- **PR #179**: fix(temp-core): archive the fleet report that graded the real-clock record
- **PR #178**: Reuse decoded archives in reset-path campaign reports
- **PR #181**: Read only the selected temperature-core netlist
- **PR #176**: Use one waveform snapshot for the slow-ramp probe
- **PR #177**: test(temp-core): keep transcript checks in one verifier test
- **PR #175**: chore(clock-gen): remove unread EXCERPT_PERIODS and unused tarfile import
- **PR #174**: fix(clock-grid): read each job's metadata once when recording
- **PR #173**: fix(temp-core): limit the mirror-copy tail current during startup
- **PR #143**: Remove the temperature core's slow-ramp lock-up (costs 125 C accuracy)
- **Issue #157** (closed): Render reset-step records from the transcripts already checked
- **Issue #160** (closed): Reuse the grid record formatter in the slow-ramp recorder
- **Issue #126** (closed): Share PDK directive rendering across the reset-path deck generators
- **Issue #146** (closed): Reuse decoded phase transitions in the clock grader
- **Issue #158** (closed): Archive the fleet report used to grade the real-clock comparison
- **Issue #164** (closed): Reuse decoded archives in reset-path campaign reports
- **Issue #155** (closed): Read only the selected temperature-core netlist when building decks
- **Issue #139** (closed): Use one waveform snapshot for the slow-ramp probe
- **Issue #151** (closed): Keep temperature-core transcript checks in one verifier test
- **Issue #153** (closed): Remove the unread EXCERPT_PERIODS setting and unused tarfile import from clock_gen scripts
- **Issue #131** (closed): Read clock-grid job metadata once when recording

### 2026-12-30

- **PR #168**: Retire the unused harness run/selftest path and its report writer
- **PR #166**: refactor(sim): remove the POR supply stimulus category
- **PR #171**: Remove the unused artifact reader from the POR brown-out runner
- **PR #170**: refactor(reset-path): use the unit variant as its batch group
- **PR #167**: sim: use the checked-in PDK library paths in both device campaign runners
- **PR #165**: Delay reset release after faults and reduce released current
- **PR #169**: Drop unreachable old-record fallbacks from the harness Markdown renderer
- **PR #163**: design(por_reset): adopt the clamp netlist that meets the 0.40 V step at all 99 units (#83)
- **Issue #95** (closed): Retire the unused harness run/selftest path and its report writer
- **Issue #51** (closed): Remove the unused waveform category from POR supply stimulus objects
- **Issue #99** (closed): Remove the unused artifact reader from the POR brown-out runner
- **Issue #56** (closed): Use the reset-path variant as the batch group
- **Issue #38** (closed): Use the checked-in PDK library paths in both device campaign runners
- **Issue #162** (closed): Reset path: released current above the proposed 10 µA and early release on fast returns
- **Issue #81** (closed): Drop the unreachable old-record fallbacks from the harness Markdown renderer
- **Issue #83** (closed): Make the reset filter reject a 1 µs dip and still catch a 3 µs one over resistor and capacitor spread
- **PR #159**: sim(reset-path): narrowed CSN clears the 125 °C regressions; full campaign on the candidate (#83)
- **PR #140**: Increase the six phase-counter hold capacitors and measure whole-window timing (#135)
- **PR #156**: sim(reset-path): campaign on the split-C2 candidate shows 125 °C regressions (#83)
- **PR #152**: Rerun the resized-core chop sweep with digest-titled decks
- **PR #150**: sim(reset-path): larger C2 passes the dip and 0.4 V step at all 99 probe points (#83)
- **PR #149**: sim(reset-path): probe RF/C2 at all campaign points for the 0.4 V step (#83)
- **PR #145**: Core clock design note, provisional chop sweep and 100 ms ramp attempt
- **Issue #84** (closed): Close out the temperature core's clock: design note, chop range on the current core, generator 100 ms ramp
- **Issue #135** (closed): Phase counter loses state at ff/bcs 125 °C: hold nodes leak and rotation phases overlap
- **Issue #147** (closed): Rerun the resized-core chop-frequency sweep with digest-titled decks

### 2026-12-29

- **PR #141**: sim(reset-path): sweep RF/C2 toward dip rejection with the 0.4 V step (#83)
- **PR #138**: Resize the PTAT buffer for 1.08 V and record the remaining temperature-core evidence
- **PR #137**: clock-gen: both steps of the 10 us ramp and the brown-out at tt, and the ring's rest state (issue #88)
- **PR #134**: sim(reset-path): probe RF/C2 between dip rejection and 0.4 V step delay (#83)
- **PR #133**: Resolve the three #90 follow-ups: fleet-proven real-clock record, ff/125 C phase-overlap mechanism, slow-ramp solver variants
- **Issue #90** (closed): Run the oscillator and divider over the 99-point grid and drive the temperature core with its phases
- **PR #130**: sim(reset-path): probe a stronger output stage for the 0.4 V step (#83)
- **PR #129**: sim: clock_gen 99-point grid and temperature core on the real clock
- **PR #128**: clock-gen: startup() no longer passes a waveform with the wrong phase order
- **PR #125**: sim(reset-path): probe a rail-referenced filter clamp for the 0.4 V step (#83)
- **PR #120**: por_checks: refuse truncated or non-finite traces, stop reading past the assertion deadline
- **PR #124**: sim: delete unused imports and parameters from the bench scripts
- **Issue #127** (closed): sim/clock-gen: startup() passes a waveform whose phases are in the wrong order throughout
- **Issue #119** (closed): por_checks: truncated or non-finite traces can pass, and fault classification reads past the deadline
- **Issue #117** (closed): Delete unused imports and parameters from the sim bench scripts

### 2026-12-28

- **PR #123**: sim(por-vref): share abort-line parsing and status labels across the two recorders
- **PR #121**: sim(brownout): read POR brown-out measurement names from the control commands
- **PR #122**: sim(reset-path): share the breakpoint clock renderer between campaign and probes
- **PR #113**: sim(reset-path): floor the fault bottom from a seven-digit-safe measurement, re-score the six units, probe a second stage gated by oa (#83)
- **PR #111**: sim(clock-gen): three-waveform tt campaign and record: the 10 us ramp counts, the 100 ms ramp aborts, brown-out times out (issue #88)
- **PR #112**: sim(por-vref): finish the ff/-40 C slow100ms mismatch point to 200 seeds (issue #86)
- **PR #114**: sim(harness): share the por_vref startup-device edits between both campaign runners (issue #108)
- **PR #109**: sim(por-vref): record the brown-out, mismatch and start-up campaign on the four-port export (issue #86)
- **PR #107**: sim(reset-path): complete the 99-unit grid and locate the 0.4 V step floor (issue #83)
- **PR #106**: refactor(reset-path): share the dip deck generators with the candidate comparisons
- **PR #105**: chore(sim): remove three unreferenced definitions from the bench scripts
- **PR #103**: design(por_reset): switched coupling capacitor holds the 1 µs dip at the fast corners and quickens the 0.60 V fault; grid record (issue #83)
- **PR #102**: design: clock_gen oscillator and phase divider with a loaded tt feasibility bench (#97)
- **PR #100**: sim(por-vref-brownout): second campaign records: brown-out restart and mismatch a2 (#86)
- **PR #94**: Second cut of the temperature core: bias from the reference, cascode fixed at 1.08 V, breakdown of the first cut's error (issue #85)
- **PR #98**: sim(temp-core): pin one simulator thread per deck worker; chop-frequency record 9 of 9 (issue #89)
- **PR #92**: design(por_reset): split the deglitch capacitor between VSS and VDD; reset-filter timing budget and candidate comparison (#83)
- **PR #96**: Measure the temperature core's error at half and twice the nominal chop frequency
- **PR #93**: sim(por-vref-brownout): brown-out, restart and mismatch benches with first partial records (#86)
- **PR #91**: Hold the reset comparator's threshold and hysteresis over temperature (#82)
- **Issue #118** (closed): Share abort-line parsing and status labels across the two POR reference recorders
- **Issue #115** (closed): Read POR brown-out measurement names from the control commands
- **Issue #116** (closed): Share the reset-path breakpoint clock renderer between the campaign and probes
- **Issue #110** (closed): Use the shared ngspice stdout reader in the clock bench
- **Issue #88** (closed): Second cut of the on-die oscillator and phase divider: a transient that completes and a tt record
- **Issue #86** (closed): Test the voltage reference on brown-outs, partial-discharge restarts and device mismatch
- **Issue #108** (closed): Share the POR reference startup-device edits across both campaign runners
- **Issue #101** (closed): Share reset-path dip deck generation across campaigns and candidate comparisons
- **Issue #104** (closed): Remove three unreferenced definitions from the sim bench scripts
- **Issue #97** (closed): Oscillator and phase divider: a loaded clock generator whose transient completes and counts by two
- **Issue #85** (closed): Second cut of the temperature core: fix the error at 1.08 V and fit the current budget
- **Issue #89** (closed): Measure the temperature core's error at half and twice the nominal chop frequency
- **Issue #82** (closed): Hold the reset comparator's threshold and hysteresis over temperature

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
