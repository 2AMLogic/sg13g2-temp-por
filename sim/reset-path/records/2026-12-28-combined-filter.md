# Record 2026-12-28-combined-filter: por_reset deglitch filter candidates (issue #83)

**10 of 10 units have verified results.** `combined.spice` (SHA-256 `7ac64ee14c14a11be77d4cb3ad9c6be52982ad685746272944ad8cb7c592b99d`) is the exported `design/por_reset.spice` with the CSN/CSP comparator; `split-wide` has the same filter and output inverter with the first-cut comparator. Every unit runs the trips, dips and cold benches of `run.py`, but the dips transient does not trace the 12 V/s return at 10 ns or bracket its crossing, so row 4d is scored for the fast returns and the paused startups only. Scores compare with proposed rows 2 to 4; nothing is graded against a ratified bound.

## Candidates

- `split-wide`: `split` with the output inverter widened to 4 µm / 12 µm at 0.5 µm (`split-wide.spice`).
- `combined`: the exported design netlist: `split-wide`'s filter and output inverter with the CSN/CSP comparator of #82 (`combined.spice`).

## Points

- `tt_27_120`: typical point.
- `bcs_m40_108`: fastest filter and comparator at the lowest supply: the lowest held-node minimum of the grid.
- `res_wcs_27_120`: longest RC at typical MOS: the 0.60 V fault never reaches 0.20 V.
- `wcs_m40_120`: joint slow corner: the slowest 0.60 V fault and 0.4 V step.
- `ss_m40_120`: slow MOS at typical RC: the 0.4 V step takes 9.6 µs.

The 5 `split-wide` units are the verified runs of the [`2026-12-28-filter-candidates`](2026-12-28-filter-candidates.md) record, on the same bench; they are not rerun here.

## Jobs

- `2026-12-28-combined-filter/00`: klt-sim-619a489d3697, m6i.4xlarge, pool of 8, 87 s.

## Proposed-target verdicts

### Tally across rows 4a–4c

Six checks at each of the five points give 30 possible verdicts per candidate. The checks include both cold starts.

| Candidate | Within | Outside | Unscored | No run |
|---|---:|---:|---:|---:|
| `split-wide` | 24 | 6 | 0 | 0 |
| `combined` | 22 | 8 | 0 | 0 |

### 4a, high through the 1 µs dip and 10 µs recovery

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |

### 4b, 3 µs fault at 0.60 V

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |

### 4b, 3 µs fault at falling trip − 50 mV

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |

### 4c, step to 0.4 V

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | outside |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | outside | outside |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |

### 4c, cold 100 µs ramp

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | outside |
| `ss_-40_1.2` | within | within |

### 4c, cold 10 µs ramp

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |

### 4d, return from 0.60 V

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | outside | outside |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | outside | outside |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |

### 4d, return from trip − 50 mV

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | outside | outside |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | outside | outside |
| `wcs_-40_1.2` | outside | outside |
| `ss_-40_1.2` | outside | outside |

### 4d, 100 µs paused startup

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | unscored | unscored |
| `bcs_-40_1.08` | unscored | unscored |
| `res_wcs_27_1.2` | unscored | unscored |
| `wcs_-40_1.2` | unscored | unscored |
| `ss_-40_1.2` | unscored | unscored |

### 4d, 10 µs paused startup

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | outside | unscored |
| `bcs_-40_1.08` | outside | outside |
| `res_wcs_27_1.2` | unscored | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | unscored | unscored |

### Bisected rising trip, 0.92 to 1.06 V

| Point | `split-wide` | `combined` |
|---|---|---|
| `tt_27_1.2` | within | within |
| `bcs_-40_1.08` | within | within |
| `res_wcs_27_1.2` | within | within |
| `wcs_-40_1.2` | within | within |
| `ss_-40_1.2` | within | within |

## Measured margins

### 1 µs dip to 0.60 V

| Point | Candidate | Min filter node in the 1 µs dip (V) | Min pin − VDD/2 (V) | Held high |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 0.4293 | 0.290 | within |
| `tt_27_1.2` | `combined` | 0.4351 | 0.290 | within |
| `bcs_-40_1.08` | `split-wide` | 0.3339 | -0.540 | outside |
| `bcs_-40_1.08` | `combined` | 0.3367 | -0.540 | outside |
| `res_wcs_27_1.2` | `split-wide` | 0.4838 | 0.290 | within |
| `res_wcs_27_1.2` | `combined` | 0.4896 | 0.290 | within |
| `wcs_-40_1.2` | `split-wide` | 0.4826 | 0.288 | within |
| `wcs_-40_1.2` | `combined` | 0.4935 | 0.287 | within |
| `ss_-40_1.2` | `split-wide` | 0.4278 | 0.287 | within |
| `ss_-40_1.2` | `combined` | 0.4385 | 0.287 | within |

### 3 µs fault at 0.60 V

| Point | Candidate | Falling decision (V) | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 0.8801 | 1.906 | 0.0001 | within |
| `tt_27_1.2` | `combined` | 0.9022 | 1.930 | 0.0001 | within |
| `bcs_-40_1.08` | `split-wide` | 0.8819 | 1.455 | 0.0001 | within |
| `bcs_-40_1.08` | `combined` | 0.9011 | 1.469 | 0.0001 | within |
| `res_wcs_27_1.2` | `split-wide` | 0.8786 | 2.263 | 0.0001 | within |
| `res_wcs_27_1.2` | `combined` | 0.9022 | 2.288 | 0.0001 | within |
| `wcs_-40_1.2` | `split-wide` | 0.8991 | 2.615 | 0.0002 | within |
| `wcs_-40_1.2` | `combined` | 0.9009 | 2.653 | 0.0002 | within |
| `ss_-40_1.2` | `split-wide` | 0.8993 | 2.219 | 0.0002 | within |
| `ss_-40_1.2` | `combined` | 0.9009 | 2.256 | 0.0002 | within |

### 3 µs fault at the falling trip − 50 mV

| Point | Candidate | Bottom (V) | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 0.8301 | 1.480 | 0.0001 | within |
| `tt_27_1.2` | `combined` | 0.8522 | 1.440 | 0.0001 | within |
| `bcs_-40_1.08` | `split-wide` | 0.8319 | 1.095 | 0.0001 | within |
| `bcs_-40_1.08` | `combined` | 0.8511 | 1.068 | 0.0001 | within |
| `res_wcs_27_1.2` | `split-wide` | 0.8286 | 1.770 | 0.0001 | within |
| `res_wcs_27_1.2` | `combined` | 0.8522 | 1.717 | 0.0001 | within |
| `wcs_-40_1.2` | `split-wide` | 0.8491 | 1.686 | 0.0001 | within |
| `wcs_-40_1.2` | `combined` | 0.8509 | 1.694 | 0.0001 | within |
| `ss_-40_1.2` | `split-wide` | 0.8493 | 1.415 | 0.0001 | within |
| `ss_-40_1.2` | `combined` | 0.8509 | 1.423 | 0.0001 | within |

### Step from release to 0.4 V

| Point | Candidate | Assertion from overdrive entry (µs) | Max pin after the deadline (V) | Within 4c |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 2.956 | 0.0853 | within |
| `tt_27_1.2` | `combined` | 3.072 | 0.3344 | outside |
| `bcs_-40_1.08` | `split-wide` | 2.402 | 0.0004 | within |
| `bcs_-40_1.08` | `combined` | 2.488 | 0.0004 | within |
| `res_wcs_27_1.2` | `split-wide` | 3.466 | 0.3997 | outside |
| `res_wcs_27_1.2` | `combined` | 3.584 | 0.3998 | outside |
| `wcs_-40_1.2` | `split-wide` | 7.595 | 0.4006 | outside |
| `wcs_-40_1.2` | `combined` | 43.845 | 0.4002 | outside |
| `ss_-40_1.2` | `split-wide` | 6.755 | 0.4007 | outside |
| `ss_-40_1.2` | `combined` | 36.934 | 0.4002 | outside |

### Cold start

| Point | Candidate | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 0.0005 | 0.0005 |
| `tt_27_1.2` | `combined` | 0.0005 | 0.0157 |
| `bcs_-40_1.08` | `split-wide` | 0.0004 | 0.0004 |
| `bcs_-40_1.08` | `combined` | 0.0004 | 0.0022 |
| `res_wcs_27_1.2` | `split-wide` | 0.0005 | 0.0005 |
| `res_wcs_27_1.2` | `combined` | 0.0005 | 0.0741 |
| `wcs_-40_1.2` | `split-wide` | 0.0033 | 0.3535 |
| `wcs_-40_1.2` | `combined` | 0.2224 | 0.3795 |
| `ss_-40_1.2` | `split-wide` | 0.0033 | 0.3489 |
| `ss_-40_1.2` | `combined` | 0.1274 | 0.3777 |

### Trips and released current

| Point | Candidate | Rising bracket (V) | Rising − falling (mV) | Released current (µA) |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 0.97734 to 0.98008 | 98.59 | 6.360 |
| `tt_27_1.2` | `combined` | 0.98828 to 0.99102 | 87.45 | 6.359 |
| `bcs_-40_1.08` | `split-wide` | 0.98008 to 0.98281 | 99.51 | 6.243 |
| `bcs_-40_1.08` | `combined` | 0.98828 to 0.99102 | 88.53 | 6.242 |
| `res_wcs_27_1.2` | `split-wide` | 0.97734 to 0.98008 | 100.13 | 5.850 |
| `res_wcs_27_1.2` | `combined` | 0.98828 to 0.99102 | 87.46 | 5.850 |
| `wcs_-40_1.2` | `split-wide` | 0.98555 to 0.98828 | 87.85 | 5.612 |
| `wcs_-40_1.2` | `combined` | 0.98828 to 0.99102 | 88.77 | 5.612 |
| `ss_-40_1.2` | `split-wide` | 0.98555 to 0.98828 | 87.64 | 6.105 |
| `ss_-40_1.2` | `combined` | 0.98828 to 0.99102 | 88.77 | 6.105 |

### Release after the fast returns: from 0.60 V, then from the trip − 50 mV fault

| Point | Candidate | 0.60 V return: leaving 0.20 V (µs) | Within 4d | trip − 50 mV return: leaving 0.20 V (µs) | Within 4d |
|---|---|---|
| `tt_27_1.2` | `split-wide` | 0.615 | outside | 0.698 | outside |
| `tt_27_1.2` | `combined` | 0.672 | outside | 0.761 | outside |
| `bcs_-40_1.08` | `split-wide` | 0.631 | outside | 0.705 | outside |
| `bcs_-40_1.08` | `combined` | 0.688 | outside | 0.764 | outside |
| `res_wcs_27_1.2` | `split-wide` | 0.617 | outside | 0.716 | outside |
| `res_wcs_27_1.2` | `combined` | 0.682 | outside | 0.791 | outside |
| `wcs_-40_1.2` | `split-wide` | 0.641 | outside | 0.756 | outside |
| `wcs_-40_1.2` | `combined` | 0.699 | outside | 0.812 | outside |
| `ss_-40_1.2` | `split-wide` | 0.634 | outside | 0.727 | outside |
| `ss_-40_1.2` | `combined` | 0.686 | outside | 0.776 | outside |


Raw per-unit ngspice output is in `2026-12-28-combined-filter/stdout.json.gz`; the `klt sim` reports in `2026-12-28-combined-filter/*-report.json.gz`. Decks regenerate from `compare.py` at the revision that created this record.
