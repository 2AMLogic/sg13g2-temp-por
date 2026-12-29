# Record 2026-12-28-cold-start: por_reset deglitch filter candidates (issue #83)

**14 of 14 units have verified results.** The CSN/CSP variants use the comparator of #82. Original combined SHA-256 `7ac64ee14c14a11be77d4cb3ad9c6be52982ad685746272944ad8cb7c592b99d`. Export SHA-256 `4f040017ed181ac837c777388b932e9d8e3a7ed548db47209e34fe527891f9b0`. Every unit runs the trips, dips and cold benches of `run.py`, but the dips transient does not trace the 12 V/s return at 10 ns or bracket its crossing, so row 4d is scored for the fast returns and the paused startups only. Scores compare with proposed rows 2 to 4; nothing is graded against a ratified bound.

## Candidates

- `combined`: the original #83 netlist: `split-wide`'s filter and output inverter with the CSN/CSP comparator of #82 (`combined.spice`).
- `export`: the current `design/por_reset.spice` export with reduced supply coupling (`design/por_reset.spice`).

## Points

- `tt_27_120`: typical point.
- `bcs_m40_108`: fastest filter and comparator at the lowest supply: the lowest held-node minimum of the grid.
- `res_wcs_27_120`: longest RC at typical MOS: the 0.60 V fault never reaches 0.20 V.
- `wcs_m40_120`: joint slow corner: the slowest 0.60 V fault and 0.4 V step.
- `ss_m40_120`: slow MOS at typical RC: the 0.4 V step takes 9.6 µs.
- `tt_m40_120`: cold startup at typical MOS and RC.
- `res_wcs_m40_120`: cold startup at typical MOS and slow RC.

## Jobs

- `2026-12-28-cold-start/00`: local ngspice 47.
- `2026-12-28-cold-start/01`: local ngspice 47.
- `2026-12-28-cold-start/02`: local ngspice 47.
- `2026-12-28-cold-start/03`: local ngspice 47.
- `2026-12-28-cold-start/04`: local ngspice 47.
- `2026-12-28-cold-start/05`: local ngspice 47.
- `2026-12-28-cold-start/06`: local ngspice 47.
- `2026-12-28-cold-start/07`: local ngspice 47.
- `2026-12-28-cold-start/08`: local ngspice 47.
- `2026-12-28-cold-start/09`: local ngspice 47.
- `2026-12-28-cold-start/10`: local ngspice 47.
- `2026-12-28-cold-start/11`: local ngspice 47.
- `2026-12-28-cold-start/12`: local ngspice 47.
- `2026-12-28-cold-start/13`: local ngspice 47.

## Proposed-target verdicts

### Tally across rows 4a–4c

Six checks per requested or borrowed unit. A dash marks a point outside that set. The checks include both cold starts.

| Candidate | Within | Outside | Unscored | No run |
|---|---:|---:|---:|---:|
| `combined` | 30 | 12 | 0 | 0 |
| `export` | 35 | 7 | 0 | 0 |

### 4a, high through the 1 µs dip and 10 µs recovery

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |
| `tt_-40_1.2` | within | within |
| `res_wcs_-40_1.2` | within | within |

### 4b, 3 µs fault at 0.60 V

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |
| `tt_-40_1.2` | within | within |
| `res_wcs_-40_1.2` | within | within |

### 4b, 3 µs fault at falling trip − 50 mV

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |
| `tt_-40_1.2` | within | within |
| `res_wcs_-40_1.2` | within | within |

### 4c, step to 0.4 V

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | outside | outside |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | outside | outside |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |
| `tt_-40_1.2` | outside | outside |
| `res_wcs_-40_1.2` | outside | outside |

### 4c, cold 100 µs ramp

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | outside | within |
| `ss_-40_1.2` | within | within |
| `tt_-40_1.2` | within | within |
| `res_wcs_-40_1.2` | within | within |

### 4c, cold 10 µs ramp

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | outside | within |
| `ss_-40_1.2` | outside | within |
| `tt_-40_1.2` | outside | within |
| `res_wcs_-40_1.2` | outside | within |

### 4d, return from 0.60 V

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | outside | outside |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | outside | outside |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |
| `tt_-40_1.2` | outside | outside |
| `res_wcs_-40_1.2` | outside | outside |

### 4d, return from trip − 50 mV

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | outside | outside |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | outside | outside |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |
| `tt_-40_1.2` | outside | outside |
| `res_wcs_-40_1.2` | outside | outside |

### 4d, 100 µs paused startup

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | unscored | unscored |
| `bcs_-40_1.08` | unscored | unscored |
| `res_wcs_27_1.2` | unscored | unscored |
| `wcs_-40_1.2` | unscored | unscored |
| `ss_-40_1.2` | unscored | unscored |
| `tt_-40_1.2` | unscored | unscored |
| `res_wcs_-40_1.2` | unscored | unscored |

### 4d, 10 µs paused startup

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | unscored | outside |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | within | outside |
| `wcs_-40_1.2` | within | unscored |
| `ss_-40_1.2` | unscored | outside |
| `tt_-40_1.2` | unscored | outside |
| `res_wcs_-40_1.2` | within | outside |

### Bisected rising trip, 0.92 to 1.06 V

| Point | `combined` | `export` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |
| `tt_-40_1.2` | within | within |
| `res_wcs_-40_1.2` | within | within |

## Measured margins

### 1 µs dip to 0.60 V

| Point | Candidate | Min filter node in the 1 µs dip (V) | Min pin − VDD/2 (V) | Held high |
|---|---|---|
| `tt_27_1.2` | `combined` | 0.4351 | 0.290 | within |
| `tt_27_1.2` | `export` | 0.4426 | 0.290 | within |
| `bcs_-40_1.08` | `combined` | 0.3366 | -0.540 | outside |
| `bcs_-40_1.08` | `export` | 0.3169 | -0.540 | outside |
| `res_wcs_27_1.2` | `combined` | 0.4897 | 0.290 | within |
| `res_wcs_27_1.2` | `export` | 0.5117 | 0.290 | within |
| `wcs_-40_1.2` | `combined` | 0.4935 | 0.287 | within |
| `wcs_-40_1.2` | `export` | 0.5144 | 0.288 | within |
| `ss_-40_1.2` | `combined` | 0.4387 | 0.287 | within |
| `ss_-40_1.2` | `export` | 0.4454 | 0.287 | within |
| `tt_-40_1.2` | `combined` | 0.4335 | 0.291 | within |
| `tt_-40_1.2` | `export` | 0.4407 | 0.290 | within |
| `res_wcs_-40_1.2` | `combined` | 0.4885 | 0.290 | within |
| `res_wcs_-40_1.2` | `export` | 0.5100 | 0.291 | within |

### 3 µs fault at 0.60 V

| Point | Candidate | Falling decision (V) | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---|---|
| `tt_27_1.2` | `combined` | 0.9022 | 1.929 | 0.0001 | within |
| `tt_27_1.2` | `export` | 0.9022 | 2.267 | 0.0001 | within |
| `bcs_-40_1.08` | `combined` | 0.9011 | 1.469 | 0.0001 | within |
| `bcs_-40_1.08` | `export` | 0.9011 | 1.685 | 0.0001 | within |
| `res_wcs_27_1.2` | `combined` | 0.9022 | 2.289 | 0.0001 | within |
| `res_wcs_27_1.2` | `export` | 0.9022 | 2.695 | 0.0001 | within |
| `wcs_-40_1.2` | `combined` | 0.9008 | 2.654 | 0.0002 | within |
| `wcs_-40_1.2` | `export` | 0.9008 | 2.772 | 0.0002 | within |
| `ss_-40_1.2` | `combined` | 0.9009 | 2.256 | 0.0002 | within |
| `ss_-40_1.2` | `export` | 0.9009 | 2.349 | 0.0002 | within |
| `tt_-40_1.2` | `combined` | 0.9010 | 2.002 | 0.0001 | within |
| `tt_-40_1.2` | `export` | 0.9009 | 2.197 | 0.0001 | within |
| `res_wcs_-40_1.2` | `combined` | 0.9009 | 2.365 | 0.0001 | within |
| `res_wcs_-40_1.2` | `export` | 0.9010 | 2.606 | 0.0001 | within |

### 3 µs fault at the falling trip − 50 mV

| Point | Candidate | Bottom (V) | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---|---|
| `tt_27_1.2` | `combined` | 0.8522 | 1.440 | 0.0001 | within |
| `tt_27_1.2` | `export` | 0.8522 | 1.750 | 0.0001 | within |
| `bcs_-40_1.08` | `combined` | 0.8511 | 1.068 | 0.0001 | within |
| `bcs_-40_1.08` | `export` | 0.8511 | 1.283 | 0.0001 | within |
| `res_wcs_27_1.2` | `combined` | 0.8522 | 1.717 | 0.0001 | within |
| `res_wcs_27_1.2` | `export` | 0.8522 | 2.087 | 0.0001 | within |
| `wcs_-40_1.2` | `combined` | 0.8508 | 1.694 | 0.0001 | within |
| `wcs_-40_1.2` | `export` | 0.8508 | 1.905 | 0.0001 | within |
| `ss_-40_1.2` | `combined` | 0.8509 | 1.424 | 0.0001 | within |
| `ss_-40_1.2` | `export` | 0.8509 | 1.597 | 0.0001 | within |
| `tt_-40_1.2` | `combined` | 0.8510 | 1.409 | 0.0001 | within |
| `tt_-40_1.2` | `export` | 0.8509 | 1.642 | 0.0001 | within |
| `res_wcs_-40_1.2` | `combined` | 0.8509 | 1.680 | 0.0001 | within |
| `res_wcs_-40_1.2` | `export` | 0.8510 | 1.960 | 0.0001 | within |

### Step from release to 0.4 V

| Point | Candidate | Assertion from overdrive entry (µs) | Max pin after the deadline (V) | Within 4c |
|---|---|---|
| `tt_27_1.2` | `combined` | 3.073 | 0.3350 | outside |
| `tt_27_1.2` | `export` | 3.474 | 0.3999 | outside |
| `bcs_-40_1.08` | `combined` | 2.489 | 0.0004 | within |
| `bcs_-40_1.08` | `export` | 2.651 | 0.0004 | within |
| `res_wcs_27_1.2` | `combined` | 3.584 | 0.3998 | outside |
| `res_wcs_27_1.2` | `export` | 4.071 | 0.3999 | outside |
| `wcs_-40_1.2` | `combined` | 43.846 | 0.4002 | outside |
| `wcs_-40_1.2` | `export` | 41.869 | 0.4002 | outside |
| `ss_-40_1.2` | `combined` | 36.934 | 0.4002 | outside |
| `ss_-40_1.2` | `export` | 35.203 | 0.4002 | outside |
| `tt_-40_1.2` | `combined` | 4.138 | 0.4004 | outside |
| `tt_-40_1.2` | `export` | 4.343 | 0.4005 | outside |
| `res_wcs_-40_1.2` | `combined` | 4.726 | 0.4004 | outside |
| `res_wcs_-40_1.2` | `export` | 4.962 | 0.4004 | outside |

### Cold start

| Point | Candidate | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) |
|---|---|---|
| `tt_27_1.2` | `combined` | 0.0005 | 0.0157 |
| `tt_27_1.2` | `export` | 0.0005 | 0.0005 |
| `bcs_-40_1.08` | `combined` | 0.0004 | 0.0022 |
| `bcs_-40_1.08` | `export` | 0.0004 | 0.0004 |
| `res_wcs_27_1.2` | `combined` | 0.0005 | 0.0741 |
| `res_wcs_27_1.2` | `export` | 0.0005 | 0.0005 |
| `wcs_-40_1.2` | `combined` | 0.2224 | 0.3795 |
| `wcs_-40_1.2` | `export` | 0.0033 | 0.1350 |
| `ss_-40_1.2` | `combined` | 0.1274 | 0.3777 |
| `ss_-40_1.2` | `export` | 0.0033 | 0.1371 |
| `tt_-40_1.2` | `combined` | 0.0009 | 0.2947 |
| `tt_-40_1.2` | `export` | 0.0009 | 0.0009 |
| `res_wcs_-40_1.2` | `combined` | 0.0009 | 0.2975 |
| `res_wcs_-40_1.2` | `export` | 0.0009 | 0.0009 |

### Trips and released current

| Point | Candidate | Rising bracket (V) | Rising − falling (mV) | Released current (µA) |
|---|---|---|
| `tt_27_1.2` | `combined` | 0.98828 to 0.99102 | 87.46 | 6.359 |
| `tt_27_1.2` | `export` | 0.98828 to 0.99102 | 87.45 | 6.362 |
| `bcs_-40_1.08` | `combined` | 0.98828 to 0.99102 | 88.51 | 6.242 |
| `bcs_-40_1.08` | `export` | 0.98828 to 0.99102 | 88.57 | 6.245 |
| `res_wcs_27_1.2` | `combined` | 0.98828 to 0.99102 | 87.46 | 5.850 |
| `res_wcs_27_1.2` | `export` | 0.98828 to 0.99102 | 87.45 | 5.853 |
| `wcs_-40_1.2` | `combined` | 0.98828 to 0.99102 | 88.83 | 5.612 |
| `wcs_-40_1.2` | `export` | 0.98828 to 0.99102 | 88.81 | 5.612 |
| `ss_-40_1.2` | `combined` | 0.98828 to 0.99102 | 88.75 | 6.105 |
| `ss_-40_1.2` | `export` | 0.98828 to 0.99102 | 88.79 | 6.106 |
| `tt_-40_1.2` | `combined` | 0.98828 to 0.99102 | 88.65 | 6.329 |
| `tt_-40_1.2` | `export` | 0.98828 to 0.99102 | 88.74 | 6.330 |
| `res_wcs_-40_1.2` | `combined` | 0.98828 to 0.99102 | 88.75 | 5.816 |
| `res_wcs_-40_1.2` | `export` | 0.98828 to 0.99102 | 88.65 | 5.817 |

### Release after the fast returns: from 0.60 V, then from the trip − 50 mV fault

| Point | Candidate | 0.60 V return: leaving 0.20 V (µs) | Within 4d | trip − 50 mV return: leaving 0.20 V (µs) | Within 4d |
|---|---|---|
| `tt_27_1.2` | `combined` | 0.672 | outside | 0.760 | outside |
| `tt_27_1.2` | `export` | 0.619 | outside | 0.589 | outside |
| `bcs_-40_1.08` | `combined` | 0.688 | outside | 0.764 | outside |
| `bcs_-40_1.08` | `export` | 0.610 | outside | 0.587 | outside |
| `res_wcs_27_1.2` | `combined` | 0.682 | outside | 0.791 | outside |
| `res_wcs_27_1.2` | `export` | 0.645 | outside | 0.611 | outside |
| `wcs_-40_1.2` | `combined` | 0.699 | outside | 0.812 | outside |
| `wcs_-40_1.2` | `export` | 0.722 | outside | 0.693 | outside |
| `ss_-40_1.2` | `combined` | 0.686 | outside | 0.776 | outside |
| `ss_-40_1.2` | `export` | 0.682 | outside | 0.655 | outside |
| `tt_-40_1.2` | `combined` | 0.669 | outside | 0.758 | outside |
| `tt_-40_1.2` | `export` | 0.645 | outside | 0.617 | outside |
| `res_wcs_-40_1.2` | `combined` | 0.681 | outside | 0.791 | outside |
| `res_wcs_-40_1.2` | `export` | 0.679 | outside | 0.646 | outside |


The requested and borrowed unit IDs are in `2026-12-28-cold-start/expected.json.gz`. Raw per-unit ngspice output is in `2026-12-28-cold-start/stdout.json.gz`; the `klt sim` reports in `2026-12-28-cold-start/*-report.json.gz`. Decks regenerate from `compare.py` at the revision that created this record.
