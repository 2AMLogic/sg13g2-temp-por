# sim-harness-core

The generic ~40% of an analog canary's `sim/` harness — PDK resolution, the
classic five-corner MOS sweep and fragment-based ngspice deck composition. Scaffolded by `everyblock/scaffold.sh` into
`sim/harness/` for the `analog` and `mixed-signal` variants (block and chip
kind alike), so a new canary starts from working generic mechanics instead
of re-deriving the split between generic and block-specific by hand-reading
an existing canary's `sim/harness/` package end to end.

**Do not fork or vendor a sibling canary's harness wholesale.** Read one for
reference — `2AMLogic/gf180-sar-adc`'s `sim/harness/` is the implementation
this package was distilled from — but this package *is* the generic core
already extracted from that reading. Extend it in place per block; don't
re-derive it.

## What's here

| Module | Generic core covers |
|---|---|
| `pdk.py` | PDK discovery: env var / `PDK_ROOT` / `sim/pdk.local.json` / `sim/pdk.json` / built-in search-root resolution order. PDK name, variant scheme, and model-file paths come from `sim/pdk.json` (block-authored config, not part of this package) rather than being hardcoded: the default `model_lib`, optional per-family corner libraries (`family_libs`), OSDI modules (`osdi`) and the install's revision marker (`version_file`). A candidate directory counts as the PDK only when every configured library and module exists. |
| `corners.py` | The classic five MOS process corners (`tt`/`ff`/`ss`/`fs`/`sf`) as set `mos`, plus the PVT-grid arithmetic (`Corner`, `PvtPoint`, `build_grid`, `supply_points`, `resolve_corners`). Configured for IHP SG13G2: `FAMILIES` is `mos_lv`/`mos_hv`/`hbt`/`res`/`cap` and the built-in corners carry the PDK's own `.lib` section names; `bcs`/`wcs`, the target spec §4 single-axis corners `res_bcs`/`res_wcs`/`hbt_bcs`/`hbt_wcs`, the `<name>_mm` mismatch twins, `tt_stat` and the sets `sg13g2`/`mos_mm`/`sg13g2_mm`/`spec`/`spec_mm` are registered at import; `spec` is the default. |
| `toolchain.py` | Toolchain pin/drift checking against `sim/toolchain.json` (PDK version, ngspice floor, Python floor). Fully generic already — no block-specific content. |
| `testbench.py` | The `tb.json` manifest schema: netlist-fragment discipline (forbidden directives and reserved PVT parameter names the harness owns), `checks` validation, `netlist_provenance` semantics. Fully generic already. |
| `runner.py` | `compose_deck()` — assembles one complete ngspice deck from a testbench fragment, the resolved PDK's models (each family from its own corner library, OSDI modules loaded with `pre_osdi` ahead of the first analysis), and one PVT point's corner sections; a `waveform` testbench also gets a `wrdata` of its vectors. `run_point()` executes it, parses measurements and keeps the waveform file. |
| `measurements.py` | `read_measurements()` — one deck's stdout as a `{name: value}` dictionary: every `<name> = <number>` line, with or without the `at=` / `from= ... to=` fields `meas` prints after the number. A `names` set keeps only the listed results; a `prefix` is removed from the printed name to form the key (so `m_x` and `x` share a key and the later line wins). The campaign recorders bind it with their own naming policy: `sim/temp-core/record.py` strips `m_` and `sim/por-vref-startup/record.py` strips nothing (each with `functools.partial`); `sim/reset-path/record.py` takes the defaults as they are, unfiltered and unprefixed. Looser on purpose than `runner.parse_measurements()`, which wants a whole `m_<name> = <number>` line. |
| `graders.py` | **Block-specific.** The waveform graders (`grade_thresholds`, `grade_temperature`), the `Waveform` container and its `wrdata` loader, and the `Limits` loader — every bound comes from `sim/limits.json`, none is hardcoded. The `RST_N` checks of spec §3 (P1–P4) live in `por_checks.py`, not here. |
| `supply.py` | **Block-specific.** The spec §3 supply ramps and dips: generator, deck renderer (fine step inside the dip window only) and measurement of the simulated supply. See `sim/por-supply/`. |
| `por_checks.py` | **Block-specific.** Checks P1–P4 of spec §3 against each sample's own trips; bounds come from `sim/por-supply/limits.json` (proposed targets). |
| `por_vref.py` | **Block-specific.** The edits both `por_vref` campaigns (`sim/por-vref-startup/`, `sim/por-vref-brownout/`) make to the exported reference `design/por_vref.spice`: `export_lines()` drops the export's `**` comment and `*.` directive lines and, on request, simulates Q3 without self-heating (`selft=0`); `split_startup()` checks the circuit against the one `STARTUP` device list, refuses a netlist that lacks one of them and splits those devices out in their original order (the brown-out bench puts them back under `.if (dc_calibration)` for its DC calibration). Each runner keeps its own variant entry point around the two. For the two recorders, `abort_line()` picks the engine line that says why an analysis stopped and `status_label()` formats the status, diagnostic codes and exit code that unfinished units are grouped by. |
| `smoke.py` | **Block-specific.** The ideal-deck smoke run: the `sim/smoke-*/` testbenches through `run_point` once each, graded by `graders.py`. |
| `evidence.py` | `BaseExtensions` — an open, unstructured evidence-record extension slot (`extra` dict + `notes`), read from a manifest's `evidence` block before a block has ratified its own schema. |
| `strict_json.py` | The `object_pairs_hook` both file loaders (`tb.json`, `toolchain.json`) decode through, refusing an object that declares the same key twice — the stdlib decoder would otherwise silently keep only the last value. Fully generic already — no block-specific content. |
| `cli.py` | `list` / `smoke` subcommands wiring the above together. PVT campaigns have their own runners and recorders under `sim/<slug>/`. |
| `tests/` | Hermetic unit tests (`python3 -m unittest discover -s sim/harness/tests` from the repo root): synthetic passing waveforms and planted negative controls for every grader, the limits loader, PDK resolution, deck composition, the manifest `waveform` block, and the smoke run end to end (skipped, with the reason, where the PDK or ngspice is absent). |

Every module's docstring opens with a `GENERIC CORE` paragraph (what it is
safe to use unmodified) and, where one exists, an `EXTENSION POINT`
paragraph (what a block is expected to add, and how). Read those before
editing — they say which changes belong in *this* package versus which
belong in a block-specific replacement or subclass.

## Extension points — what a block layers on top

This core deliberately does not know:

- **This PDK's device model section names**, beyond the assumption that a
  `tt`/`ff`/`ss`/`fs`/`sf` sweep exists (set `mos`, `corners.py`; this block
  defaults to `spec`). Most
  open PDKs' ngspice model libraries use exactly these section names for the
  MOS family; if this PDK's do not, edit the `sections` tuples on
  `corners.CORNERS`' built-in entries — that is the one PDK-specific edit
  most blocks need before their first run.
- **Block-specific corners.** A capacitor-dominated block (e.g. a SAR ADC's
  CDAC) or a resistor/BJT-dominated one (e.g. a bandgap) needs corners this
  core does not define. Call `corners.register_corner()` /
  `register_corner_set()` to add them without editing the built-in set.
- **Block-specific evidence-schema fields.** Once a block has ratified its
  own evidence convention (which fields every record must carry — FFT
  metadata, linearity methodology, Monte Carlo convention, whatever this
  block's spec doc names), replace `evidence.BaseExtensions` with a subclass
  or a fresh dataclass carrying named, *validated* fields instead of routing
  everything through the generic `extra` bag. See
  `2AMLogic/gf180-sar-adc`'s `sim/harness/evidence.py` for a worked example:
  five named extension groups, each with its own required-field and
  allowed-value validation.
- **Block-specific netlist injection ahead of the testbench.** A block
  needing PDK-variant-bound subckt aliases (the SAR-ADC reference's MIM
  capacitor wrapper is the worked example) passes an `extra_subckts`
  callable to `runner.compose_deck()` / `run_point()` rather
  than editing `compose_deck()` itself.
## Configuration this core reads (block-authored, not shipped here)

- `sim/limits.json` — the graders' limits (`harness/graders.py`). Its values are
  **placeholders**, labelled so in the file: issue #1 owns the ratified
  bounds and replaces them. Every grader reads its thresholds from here.
  They grade the ideal smoke deck only; the spec §3 `RST_N` checks read
  `sim/por-supply/limits.json` (`harness/por_checks.py`).
- `sim/pdk.json` — required. `{"name": ..., "default_variant": ...,
  "model_lib": "path/relative/to/variant/dir", "design_include": "...",
  "search_roots": [...]}`. See `pdk.py`'s module docstring for the full
  shape. Discovered install dirs (env var, `PDK_ROOT`, `search_roots`) are
  anchored to an absolute, lexically normalized path (`os.path.abspath`; no
  symlink resolution) against the cwd at discovery time, so a relative root
  such as `PDK_ROOT=../pdks` keeps working when ngspice runs in its own
  workdir. The `.include`/`.lib` lines in the deck are always absolute.
- `sim/pdk.local.json` — optional, git-ignored, same shape, overrides
  `pdk.json` per-machine.
- `sim/toolchain.json` — optional. `{"pdk_version": "...",
  "ngspice_min_major": N, "python_min": "3.11"}`. Absent means "nothing
  pinned" (reported, not a failure), as does a file holding only
  `_`-prefixed commentary keys. Present keys are validated before any drift
  comparison: unknown non-`_` keys, a blank or non-string `pdk_version`, an
  `ngspice_min_major` that is not a positive integer (null, boolean,
  fractional all rejected) and a `python_min` that is not a dotted numeric
  version are a `PinsError` naming the file and field; `smoke` exits 1 with
  that diagnostic before simulating. Mappings passed
  to `toolchain.check()` are validated the same way. A file that
  declares the same key twice — `_` commentary keys included — is likewise
  rejected at parse time, naming the file and the duplicate key
  (see `strict_json.py`).
- `sim/<experiment-slug>/testbench/tb.json` — one per experiment. See
  `testbench.py`'s module docstring for the manifest schema.

  Numeric fields are validated when the manifest loads, with errors naming
  the field: `nominal_supply_v` must be a finite number > 0;
  `supply_tolerance` a finite fraction with 0 <= tol < 1; `temperatures_c` a
  non-empty array of finite numbers; every `checks` limit (`min`, `max`,
  `*_spread_pct`, `*_spread_pct_by_axis` values) a finite number. Booleans,
  strings, `NaN` and `Infinity` are rejected. A measurement that parses to a
  nonfinite value (e.g. `1e999`) fails its simulation point; the log is kept.
  A `tb.json` that declares the same key twice — at the top level, in a
  `checks` entry or inside a `*_by_axis` map, even when both values are
  identical — is rejected when the manifest is parsed, naming the file and
  the duplicate key (see `strict_json.py`); the decoder would otherwise
  silently keep only the last value.

  `analyses` (default `["op"]` when omitted) must be a non-empty array and
  `options` (default none) an array, each of non-blank strings; a bare
  string, object, `null`, non-string or blank entry is rejected at load,
  naming the manifest, field and entry index, before any simulator launch.
  Entries are full ngspice command / option text (e.g. `"tran 1n 100n"`);
  there is no command allowlist.

  Top-level keys are a closed set (`testbench.MANIFEST_KEYS`): an unknown
  key (`temperaturs_c`, `chekcs`, `corner`, ...) is rejected at load, naming
  the manifest, the unknown fields and the supported keys, so a typo cannot
  silently fall back to a default. Block-specific data goes in the `evidence`
  block (`evidence.from_manifest`); a block that deliberately reads extra
  top-level keys passes `testbench.load(dir, extra_keys=("my_key",))`.

  The netlist fragment keeps its own `.param` support under a **scope
  rule** (product#287): a *top-level* assignment to one of the three
  harness-owned names (`vdd_val` / `vdd_nom` / `temp_c` — any letter case,
  several assignments per directive, split across `+` continuation lines)
  is rejected when the manifest loads, before anything is frozen,
  reserved or launched — and again at deck composition, so a hand-built
  Testbench cannot bypass it — naming the fragment path and line, because
  it competes with the definition the harness emits ahead of the fragment
  include and would make the recorded PVT tuple ambiguous. Everything else
  stays supported: ordinary custom parameters, expression or comment
  *uses* of the reserved names (`.param ratio='vdd_val/2'` reads the
  harness's value), and subcircuit-local parameters — a `.param` inside a
  `.subckt` ... `.ends` body, or on the `.subckt` line itself. Move an
  intended supply/temperature choice to `nominal_supply_v` /
  `supply_tolerance` / `temperatures_c`, whose manifest `params` collision
  check this extends.

  A corner-matrix manifest must also carry at least one executable limit in
  `checks`; omitted, empty and description-only checks are rejected at load
  time (before any simulator launch). A
  measurement-only experiment declares `"evidence": {"record_kind":
  "characterization", "data_provenance": "..."}`.

## Running it

From `sim/`:

```
python3 -m harness.cli list
python3 -m harness.cli smoke          # ideal deck through ngspice + graders; SKIPs without a PDK
```

From the repository root, the hermetic unit tests (no PDK, no simulator):

```
python3 -m unittest discover -s sim/harness/tests
```

The tests and the smoke run need nothing beyond the standard library and,
for the smoke run only, `sim/pdk.json` resolving to an installed
IHP-Open-PDK and `ngspice` on `PATH`.

### Corner selection

A manifest's `corners` array (`tb.json`) names corners or corner sets, e.g.
`"corners": ["mos"]` or a set the block registered with
`register_corner_set()`; without the key it is
`corners.DEFAULT_CORNER_SET` (`spec`, the nine §4 corners).
`corners.resolve_corners()` turns the names into corners and refuses an empty
selection or an unregistered name.

### Toolchain preflight

`smoke` checks `sim/toolchain.json` after PDK resolution and before anything
is simulated. Malformed pins exit 1; drift (PDK revision mismatch or unknown
revision, ngspice below the floor or unparseable, Python below the floor)
exits 3. A missing or comment-only pin file keeps the unpinned semantics.
`--allow-toolchain-drift` overrides drift only, never malformed pins.

### Frozen inputs and scratch workspaces

`load()` reads `tb.json` and the netlist fragment once; parsing, validation
and the `netlist_sha256` / `manifest_sha256` hashes all derive from those
captured bytes. `freeze()` writes them to a `frozen/` directory (exclusive
create, verified, read-only best effort) and every deck composed afterwards
`.include`s that absolute path, so editing `testbench/` mid-run cannot mix
circuit revisions. Replaying a retained deck from a moved checkout needs that
path rewritten.

`smoke` creates its own scratch workspace for each scenario under
`sim/<slug>/_build/`, or under `--workdir` when given. Workspaces are never
deleted automatically and can be removed when no run is active.

`harness/` needs no third-party dependencies — everything above is Python
standard library, so it runs the same way in a fresh agent container as on a
developer box, once `sim/pdk.json` points it at an installed PDK and
`ngspice` is on `PATH`.

## SG13G2 layer (this block)

**PDK wiring.** `sim/pdk.json` names the PDK `sg13g2` (override
`SG13G2_PDK_PATH`), variant `ihp-sg13g2`, the default corner library
`cornerMOSlv.lib`, one corner library per device family, the four OSDI
compact-model modules and `.fetched-version` as the revision marker;
`sim/toolchain.json` pins PDK `0.3.0`, ngspice >= 46 (the floor for the PDK's
OSDI v0.4 models) and Python 3.10. The deck loads the OSDI modules with
`pre_osdi` at the top of the control block: on ngspice 47 a top-level
`pre_osdi` card is read as a device line and fails ("model name is not
found"), and inside `.control` *after* the first analysis the models are
already unresolved.

For an OSDI module path containing spaces, the runner gives `pre_osdi` a
relative path to a symlink in the simulator's working directory. The runner
keeps the symlinks beside any retained deck so it can be replayed from there.

**Corners.** IHP-Open-PDK splits its corners across per-family libraries
whose section names differ from the generic `tt`/`ff`/`ss`:
`cornerMOSlv.lib`/`cornerMOShv.lib` use `mos_<skew>`, `cornerHBT.lib`
`hbt_typ`/`hbt_bcs`/`hbt_wcs`, `cornerRES.lib`/`cornerCAP.lib`
`res_<case>`/`cap_<case>`. Each `Corner` carries one section per family in
`corners.FAMILIES` order. The built-in `tt`/`ff`/`ss`/`fs`/`sf` skew the two
MOS families and hold HBT, resistor and capacitor at typical; `bcs`/`wcs`
skew every family together (the pairing of `2AMLogic/sg13g2-bandgap`'s
`sim/harness/klt_corner_bundle.py`, whose `typ` is this repo's `tt`). Set
`sg13g2` = `tt`/`bcs`/`wcs`/`fs`/`sf` is that sibling's five PVT labels;
`mos` stays the classic five. The target spec's §4 matrix
([`spec/target-spec.md`](../../spec/target-spec.md)) exercises each axis on
its own, so `res_bcs`/`res_wcs` skew resistor and capacitor together at
typical MOS and HBT, and `hbt_bcs`/`hbt_wcs` the HBT alone. Set `spec` is
the spec table's nine corners in its order
(`tt`/`ss`/`ff`/`sf`/`fs`/`res_bcs`/`res_wcs`/`hbt_bcs`/`hbt_wcs`) and
`spec_mm` their mismatch twins. `spec` is the default. A unit test
requires every non-`smoke-*` experiment's manifest to resolve to one of them.

For Monte Carlo only: `<name>_mm` selects the PDK's `*_mismatch` sections
(per-instance `agauss` wrappers) and `tt_stat` its `*_stat` sections; a
deterministic sweep must not use them -- one run per point draws each random
variable once.

**Waveforms and graders.** A testbench declares `waveform` as an ordered
object of canonical signal -> ngspice vector (`vdd`, `por_raw`, `rst_n`,
`tset`, `ptat`); the deck writes them with `wrdata` (`set wr_singlescale`
`set wr_vecnames`, one header line then `scale col ...`) and
`graders.load_wrdata(path, names)` reads the columns back by position.
`graders.py` grades the whole transient, not end-point scalars, following
the sibling canaries' bench definitions retargeted to 1.2 V:

| Grader | Reads | Codes (failure) |
|---|---|---|
| `grade_thresholds` | `vdd`, `por_raw` | `no_release`, `no_assert`, `vpor_rise_below_min`/`_above_max`, `vpor_fall_*`, `hysteresis_below_min`, `comparator_chatter` |
| `grade_temperature` | `(T_C, V)` points | `nonpositive_gain`, `error_exceeds_limit` |

The `RST_N` pin is not graded here. Its behaviour on the spec §3 ramps and
dips (valid low, release timing, dip response; checks P1–P4) is
`por_checks.py`, with bounds from `sim/por-supply/limits.json` — a design
bench takes its POR verdict from those checks, never from
`sim/limits.json`.

Verdicts, highest first: `ERROR` (unreadable waveform) > `FAIL` (a detected
failure) > `UNRESOLVED` (no failure detected, but the evidence cannot support
a pass: a sample gap over the grader's `max_sample_gap_s`, or a transfer
curve that does not span `-40..125 C`) >
`PASS`. This is also the order `worst()` uses to aggregate grades. A detected failure
stays `FAIL` even when the resolution check also trips.

**Smoke run.** `python3 -m harness.cli smoke` runs `sim/smoke-por-slow`
(a `100 ms` `0 -> 1.2 V -> 0` triangle) and `sim/smoke-temp-transfer`
(a `-40..125 C` PTAT sweep) once each at `tt`/`27 C`/`1.2 V` through the same
deck composition and ngspice invocation a grid point uses, and grades them. The
DUT is `sim/decks/ideal_por_ptat.spice`, an ideal behavioral stand-in
(`V_POR,rise` `1.00 V`, `V_POR,fall` `0.90 V`, a `1 us` deglitch dwell, a
`10 us` release time constant, `4.3 mV/K` PTAT with `1 uV/C^2` curvature)
injected through `compose_deck`'s `extra_subckts`; its answers are known by
construction, so the run proves the harness and says nothing about the
design. It puts no fast ramp and no brown-out dip through ngspice; those
waveforms are exercised by `sim/por-supply/` through `klt sim`. Without a
PDK or ngspice it prints `SKIP: <reason>` and exits 0;
a broken `sim/limits.json`, a malformed `sim/pdk.json` or toolchain drift
exit nonzero. It writes no record (scratch under `sim/<slug>/_build/`).

## Why extend in place rather than fork this package per block

The five/eight-corner sweep, the deck-composition mechanics, the
and the toolchain-drift guard are identical work
across every open-PDK analog canary this scaffold produces. A block that
forks this package and diverges immediately loses the ability to pull a
future core fix (a `toolchain.py` bug fix, say) without a manual merge. Extending through the documented extension
points — subclassing, registration functions, injected callables — keeps
that path open.

## Migration: per-point artifact filenames (product#218)

Per-point deck/log names are `<process>_<temp>c_<supply>v.{spice,log}`. The
supply used to be fixed at two decimals, so 1.801 V and 1.804 V both wrote
`tt_27c_1.80v.*` and overwrote each other. The supply now keeps at least two
decimals and as many more (up to six) as the value needs: `1.80`, `1.62`,
`1.98` are unchanged (the default grid's names and order are identical),
while `1.801` becomes `tt_27c_1.801v.*`. Only grids with sub-0.01 V supply
resolution see new filenames. Consumers that rebuild names by hand should
read `corner_id` instead. Already recorded artifacts are not renamed or
rewritten. `corners.check_unique_artifact_ids()` rejects a grid in which two
points still share an id.
