# Record 2026-12-28-filter-candidates: por_reset deglitch filter candidates (issue #83)

**24 of 25 units have verified results.** Each candidate is the first cut with only its deglitch filter and output inverter changed (`candidates/*.spice`); the comparator, divider and reference bench are those of `design/por_reset.spice` at `a72ccdf`. Every unit runs the trips, dips and cold benches of `run.py`, but the dips transient does not trace the 12 V/s return at 10 ns or bracket its crossing, so row 4d is scored for the fast returns and the paused startups only. Scores compare with proposed rows 2 to 4; nothing is graded against a ratified bound.

## Candidates

- `first-cut`: the committed first cut: `RF` 330 kΩ, `CF` 5.06 pF to `vss`, output inverter 1 µm / 3 µm (`first-cut.spice`).
- `two-pole`: two unbuffered RC sections of 270 kΩ and 2.52 pF each to `vss`, output inverter 10 µm / 30 µm at 0.15 µm (`two-pole.spice`).
- `split`: `RF` 270 kΩ, the capacitor split into 3.04 pF to `vss` and 2.06 pF to `vdd`, output inverter 1 µm / 3 µm (`split.spice`).
- `split-wide`: `split` with the output inverter widened to 4 µm / 12 µm at 0.5 µm (`split-wide.spice`).
- `split-sc`: `split` with the output inverter widened to 10 µm / 30 µm at 0.15 µm (`split-sc.spice`).

## Points

- `tt_27_120`: typical point.
- `bcs_m40_108`: fastest filter and comparator at the lowest supply: the lowest held-node minimum of the grid.
- `res_wcs_27_120`: longest RC at typical MOS: the 0.60 V fault never reaches 0.20 V.
- `wcs_m40_120`: joint slow corner: the slowest 0.60 V fault and 0.4 V step.
- `ss_m40_120`: slow MOS at typical RC: the 0.4 V step takes 9.6 µs.

## Jobs

- `2026-12-28-filter-candidates/00`: klt-sim-617ac097b04f, m6i.4xlarge, pool of 8, 93 s.
- `2026-12-28-filter-candidates/06`: klt-sim-5c299a298d92, m6i.4xlarge, pool of 8, 81 s.
- `2026-12-28-filter-candidates/07`: klt-sim-6b3179d4d2a4, m6i.4xlarge, pool of 8, 86 s.
- `2026-12-28-filter-candidates/08`: klt-sim-50a8a3a29499, m6i.4xlarge, pool of 8, 81 s.
- `2026-12-28-filter-candidates/09`: klt-sim-320017b54858, m6i.4xlarge, pool of 8, 89 s.

## Proposed-target verdicts

### Tally across rows 4a–4c

Six checks at each of the five points give 30 possible verdicts per candidate. The checks include both cold starts.

| Candidate | Within | Outside | Unscored | No run |
|---|---:|---:|---:|---:|
| `first-cut` | 18 | 12 | 0 | 0 |
| `two-pole` | 15 | 14 | 1 | 0 |
| `split` | 23 | 7 | 0 | 0 |
| `split-wide` | 24 | 6 | 0 | 0 |
| `split-sc` | 14 | 10 | 0 | 6 |

### 4a, high through the 1 µs dip and 10 µs recovery

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | within | within | within | within |
| `bcs_-40_1.08` | outside | within | outside | outside | within |
| `res_wcs_27_1.2` | within | within | within | within | within |
| `wcs_-40_1.2` | within | within | within | within | within |
| `ss_-40_1.2` | outside | within | within | within | no run |

### 4b, 3 µs fault at 0.60 V

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | outside | within | within | within |
| `bcs_-40_1.08` | within | within | within | within | within |
| `res_wcs_27_1.2` | outside | outside | within | within | within |
| `wcs_-40_1.2` | outside | outside | within | within | outside |
| `ss_-40_1.2` | outside | outside | within | within | no run |

### 4b, 3 µs fault at falling trip − 50 mV

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | within | within | within | within |
| `bcs_-40_1.08` | within | within | within | within | within |
| `res_wcs_27_1.2` | within | within | within | within | within |
| `wcs_-40_1.2` | within | outside | within | within | within |
| `ss_-40_1.2` | within | unscored | within | within | no run |

### 4c, step to 0.4 V

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | outside | outside | outside | within | outside |
| `bcs_-40_1.08` | outside | outside | within | within | outside |
| `res_wcs_27_1.2` | outside | outside | outside | outside | outside |
| `wcs_-40_1.2` | outside | outside | outside | outside | outside |
| `ss_-40_1.2` | outside | outside | outside | outside | no run |

### 4c, cold 100 µs ramp

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | within | within | within | within |
| `bcs_-40_1.08` | within | within | within | within | within |
| `res_wcs_27_1.2` | within | within | within | within | within |
| `wcs_-40_1.2` | within | outside | within | within | outside |
| `ss_-40_1.2` | within | outside | within | within | no run |

### 4c, cold 10 µs ramp

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | within | within | within | outside |
| `bcs_-40_1.08` | within | within | within | within | outside |
| `res_wcs_27_1.2` | within | within | within | within | outside |
| `wcs_-40_1.2` | outside | outside | outside | outside | outside |
| `ss_-40_1.2` | outside | outside | outside | outside | no run |

### 4d, return from 0.60 V

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | unscored | unscored | outside | outside | outside |
| `bcs_-40_1.08` | outside | within | outside | outside | outside |
| `res_wcs_27_1.2` | unscored | unscored | outside | outside | outside |
| `wcs_-40_1.2` | unscored | unscored | outside | outside | unscored |
| `ss_-40_1.2` | unscored | unscored | outside | outside | no run |

### 4d, return from trip − 50 mV

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | unscored | within | outside | outside | outside |
| `bcs_-40_1.08` | outside | within | outside | outside | outside |
| `res_wcs_27_1.2` | unscored | within | outside | outside | outside |
| `wcs_-40_1.2` | unscored | unscored | outside | outside | outside |
| `ss_-40_1.2` | unscored | within | outside | outside | no run |

### 4d, 100 µs paused startup

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | unscored | within | unscored | unscored | unscored |
| `bcs_-40_1.08` | unscored | unscored | unscored | unscored | unscored |
| `res_wcs_27_1.2` | unscored | within | unscored | unscored | unscored |
| `wcs_-40_1.2` | unscored | within | unscored | unscored | unscored |
| `ss_-40_1.2` | unscored | unscored | unscored | unscored | no run |

### 4d, 10 µs paused startup

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | within | unscored | outside | outside |
| `bcs_-40_1.08` | within | within | outside | outside | outside |
| `res_wcs_27_1.2` | within | within | within | unscored | unscored |
| `wcs_-40_1.2` | within | within | within | within | unscored |
| `ss_-40_1.2` | within | within | unscored | unscored | no run |

### Bisected rising trip, 0.92 to 1.06 V

| Point | `first-cut` | `two-pole` | `split` | `split-wide` | `split-sc` |
|---|---|---|---|---|---|
| `tt_27_1.2` | within | within | within | within | within |
| `bcs_-40_1.08` | within | within | within | within | within |
| `res_wcs_27_1.2` | within | within | within | within | within |
| `wcs_-40_1.2` | within | within | within | within | within |
| `ss_-40_1.2` | within | within | within | within | no run |

## Measured margins

### 1 µs dip to 0.60 V

| Point | Candidate | Min filter node in the 1 µs dip (V) | Min pin − VDD/2 (V) | Held high |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 0.5450 | 0.290 | within |
| `tt_27_1.2` | `two-pole` | 0.6044 | 0.290 | within |
| `tt_27_1.2` | `split` | 0.4272 | 0.290 | within |
| `tt_27_1.2` | `split-wide` | 0.4293 | 0.290 | within |
| `tt_27_1.2` | `split-sc` | 0.4296 | 0.290 | within |
| `bcs_-40_1.08` | `first-cut` | 0.4103 | -0.540 | outside |
| `bcs_-40_1.08` | `two-pole` | 0.4694 | 0.294 | within |
| `bcs_-40_1.08` | `split` | 0.3317 | -0.540 | outside |
| `bcs_-40_1.08` | `split-wide` | 0.3339 | -0.540 | outside |
| `bcs_-40_1.08` | `split-sc` | 0.3345 | 0.014 | within |
| `res_wcs_27_1.2` | `first-cut` | 0.6110 | 0.290 | within |
| `res_wcs_27_1.2` | `two-pole` | 0.6644 | 0.290 | within |
| `res_wcs_27_1.2` | `split` | 0.4824 | 0.290 | within |
| `res_wcs_27_1.2` | `split-wide` | 0.4838 | 0.290 | within |
| `res_wcs_27_1.2` | `split-sc` | 0.4843 | 0.290 | within |
| `wcs_-40_1.2` | `first-cut` | 0.6084 | 0.287 | within |
| `wcs_-40_1.2` | `two-pole` | 0.6620 | 0.288 | within |
| `wcs_-40_1.2` | `split` | 0.4810 | 0.287 | within |
| `wcs_-40_1.2` | `split-wide` | 0.4826 | 0.288 | within |
| `wcs_-40_1.2` | `split-sc` | 0.4830 | 0.287 | within |
| `ss_-40_1.2` | `first-cut` | 0.5422 | -0.593 | outside |
| `ss_-40_1.2` | `two-pole` | 0.6015 | 0.288 | within |
| `ss_-40_1.2` | `split` | 0.4259 | 0.287 | within |
| `ss_-40_1.2` | `split-wide` | 0.4278 | 0.287 | within |

### 3 µs fault at 0.60 V

| Point | Candidate | Falling decision (V) | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 0.8801 | 2.648 | 0.0001 | within |
| `tt_27_1.2` | `two-pole` | 0.8801 | n/a | 0.6000 | outside |
| `tt_27_1.2` | `split` | 0.8801 | 1.968 | 0.0001 | within |
| `tt_27_1.2` | `split-wide` | 0.8801 | 1.906 | 0.0001 | within |
| `tt_27_1.2` | `split-sc` | 0.8801 | 2.309 | 0.0001 | within |
| `bcs_-40_1.08` | `first-cut` | 0.8819 | 2.008 | 0.0001 | within |
| `bcs_-40_1.08` | `two-pole` | 0.8818 | 2.732 | 0.0001 | within |
| `bcs_-40_1.08` | `split` | 0.8819 | 1.515 | 0.0001 | within |
| `bcs_-40_1.08` | `split-wide` | 0.8819 | 1.455 | 0.0001 | within |
| `bcs_-40_1.08` | `split-sc` | 0.8819 | 1.862 | 0.0001 | within |
| `res_wcs_27_1.2` | `first-cut` | 0.8786 | n/a | 0.5808 | outside |
| `res_wcs_27_1.2` | `two-pole` | 0.8785 | n/a | 0.6000 | outside |
| `res_wcs_27_1.2` | `split` | 0.8786 | 2.327 | 0.0001 | within |
| `res_wcs_27_1.2` | `split-wide` | 0.8786 | 2.263 | 0.0001 | within |
| `res_wcs_27_1.2` | `split-sc` | 0.8785 | 2.723 | 0.0001 | within |
| `wcs_-40_1.2` | `first-cut` | 0.8991 | n/a | 0.6000 | outside |
| `wcs_-40_1.2` | `two-pole` | 0.8991 | n/a | 0.6000 | outside |
| `wcs_-40_1.2` | `split` | 0.8991 | 2.880 | 0.0002 | within |
| `wcs_-40_1.2` | `split-wide` | 0.8991 | 2.615 | 0.0002 | within |
| `wcs_-40_1.2` | `split-sc` | 0.8991 | n/a | 0.6000 | outside |
| `ss_-40_1.2` | `first-cut` | 0.8993 | n/a | 0.5983 | outside |
| `ss_-40_1.2` | `two-pole` | 0.8993 | n/a | 0.6000 | outside |
| `ss_-40_1.2` | `split` | 0.8993 | 2.449 | 0.0002 | within |
| `ss_-40_1.2` | `split-wide` | 0.8993 | 2.219 | 0.0002 | within |

### 3 µs fault at the falling trip − 50 mV

| Point | Candidate | Bottom (V) | Assertion from overdrive entry (µs) | Min pin (V) | Within 4b |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 0.8301 | 1.909 | 0.0001 | within |
| `tt_27_1.2` | `two-pole` | 0.8301 | 2.433 | 0.0001 | within |
| `tt_27_1.2` | `split` | 0.8301 | 1.474 | 0.0001 | within |
| `tt_27_1.2` | `split-wide` | 0.8301 | 1.480 | 0.0001 | within |
| `tt_27_1.2` | `split-sc` | 0.8301 | 1.624 | 0.0001 | within |
| `bcs_-40_1.08` | `first-cut` | 0.8319 | 1.384 | 0.0001 | within |
| `bcs_-40_1.08` | `two-pole` | 0.8318 | 1.802 | 0.0001 | within |
| `bcs_-40_1.08` | `split` | 0.8319 | 1.093 | 0.0001 | within |
| `bcs_-40_1.08` | `split-wide` | 0.8319 | 1.095 | 0.0001 | within |
| `bcs_-40_1.08` | `split-sc` | 0.8319 | 1.212 | 0.0001 | within |
| `res_wcs_27_1.2` | `first-cut` | 0.8286 | 2.286 | 0.0001 | within |
| `res_wcs_27_1.2` | `two-pole` | 0.8285 | 2.907 | 0.0001 | within |
| `res_wcs_27_1.2` | `split` | 0.8286 | 1.759 | 0.0001 | within |
| `res_wcs_27_1.2` | `split-wide` | 0.8286 | 1.770 | 0.0001 | within |
| `res_wcs_27_1.2` | `split-sc` | 0.8285 | 1.941 | 0.0001 | within |
| `wcs_-40_1.2` | `first-cut` | 0.8491 | 2.220 | 0.0001 | within |
| `wcs_-40_1.2` | `two-pole` | 0.8491 | n/a | 0.8491 | outside |
| `wcs_-40_1.2` | `split` | 0.8491 | 1.716 | 0.0001 | within |
| `wcs_-40_1.2` | `split-wide` | 0.8491 | 1.686 | 0.0001 | within |
| `wcs_-40_1.2` | `split-sc` | 0.8491 | 2.188 | 0.0001 | within |
| `ss_-40_1.2` | `first-cut` | 0.8493 | 1.865 | 0.0001 | within |
| `ss_-40_1.2` | `two-pole` | 0.8493 | n/a | 0.0001 | unscored |
| `ss_-40_1.2` | `split` | 0.8493 | 1.447 | 0.0001 | within |
| `ss_-40_1.2` | `split-wide` | 0.8493 | 1.415 | 0.0001 | within |

### Step from release to 0.4 V

| Point | Candidate | Assertion from overdrive entry (µs) | Max pin after the deadline (V) | Within 4c |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 4.312 | 0.3999 | outside |
| `tt_27_1.2` | `two-pole` | 5.930 | 0.3999 | outside |
| `tt_27_1.2` | `split` | 3.301 | 0.3937 | outside |
| `tt_27_1.2` | `split-wide` | 2.956 | 0.0853 | within |
| `tt_27_1.2` | `split-sc` | 4.316 | 0.3998 | outside |
| `bcs_-40_1.08` | `first-cut` | 3.497 | 0.4001 | outside |
| `bcs_-40_1.08` | `two-pole` | 5.333 | 0.4000 | outside |
| `bcs_-40_1.08` | `split` | 2.703 | 0.0004 | within |
| `bcs_-40_1.08` | `split-wide` | 2.402 | 0.0004 | within |
| `bcs_-40_1.08` | `split-sc` | 3.965 | 0.4000 | outside |
| `res_wcs_27_1.2` | `first-cut` | 5.052 | 0.3999 | outside |
| `res_wcs_27_1.2` | `two-pole` | 6.879 | 0.3999 | outside |
| `res_wcs_27_1.2` | `split` | 3.845 | 0.3998 | outside |
| `res_wcs_27_1.2` | `split-wide` | 3.466 | 0.3997 | outside |
| `res_wcs_27_1.2` | `split-sc` | 4.981 | 0.3999 | outside |
| `wcs_-40_1.2` | `first-cut` | 10.842 | 0.4005 | outside |
| `wcs_-40_1.2` | `two-pole` | 70.908 | 0.4002 | outside |
| `wcs_-40_1.2` | `split` | 8.954 | 0.4005 | outside |
| `wcs_-40_1.2` | `split-wide` | 7.595 | 0.4006 | outside |
| `wcs_-40_1.2` | `split-sc` | 68.166 | 0.4002 | outside |
| `ss_-40_1.2` | `first-cut` | 9.609 | 0.4005 | outside |
| `ss_-40_1.2` | `two-pole` | 69.320 | 0.4002 | outside |
| `ss_-40_1.2` | `split` | 7.987 | 0.4005 | outside |
| `ss_-40_1.2` | `split-wide` | 6.755 | 0.4007 | outside |

### Cold start

| Point | Candidate | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 0.0005 | 0.0005 |
| `tt_27_1.2` | `two-pole` | 0.0005 | 0.0006 |
| `tt_27_1.2` | `split` | 0.0005 | 0.0032 |
| `tt_27_1.2` | `split-wide` | 0.0005 | 0.0005 |
| `tt_27_1.2` | `split-sc` | 0.0005 | 0.2275 |
| `bcs_-40_1.08` | `first-cut` | 0.0004 | 0.0004 |
| `bcs_-40_1.08` | `two-pole` | 0.0004 | 0.0078 |
| `bcs_-40_1.08` | `split` | 0.0004 | 0.0033 |
| `bcs_-40_1.08` | `split-wide` | 0.0004 | 0.0004 |
| `bcs_-40_1.08` | `split-sc` | 0.0004 | 0.2507 |
| `res_wcs_27_1.2` | `first-cut` | 0.0005 | 0.0005 |
| `res_wcs_27_1.2` | `two-pole` | 0.0005 | 0.0006 |
| `res_wcs_27_1.2` | `split` | 0.0005 | 0.0263 |
| `res_wcs_27_1.2` | `split-wide` | 0.0005 | 0.0005 |
| `res_wcs_27_1.2` | `split-sc` | 0.0005 | 0.2333 |
| `wcs_-40_1.2` | `first-cut` | 0.0033 | 0.2776 |
| `wcs_-40_1.2` | `two-pole` | 0.3879 | 0.3878 |
| `wcs_-40_1.2` | `split` | 0.0034 | 0.3672 |
| `wcs_-40_1.2` | `split-wide` | 0.0033 | 0.3535 |
| `wcs_-40_1.2` | `split-sc` | 0.3911 | 0.3927 |
| `ss_-40_1.2` | `first-cut` | 0.0033 | 0.2776 |
| `ss_-40_1.2` | `two-pole` | 0.3879 | 0.3878 |
| `ss_-40_1.2` | `split` | 0.0034 | 0.3636 |
| `ss_-40_1.2` | `split-wide` | 0.0033 | 0.3489 |

### Trips and released current

| Point | Candidate | Rising bracket (V) | Rising − falling (mV) | Released current (µA) |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 0.97734 to 0.98008 | 98.58 | 6.353 |
| `tt_27_1.2` | `two-pole` | 0.97734 to 0.98008 | 98.59 | 6.336 |
| `tt_27_1.2` | `split` | 0.97734 to 0.98008 | 98.58 | 6.359 |
| `tt_27_1.2` | `split-wide` | 0.97734 to 0.98008 | 98.59 | 6.360 |
| `tt_27_1.2` | `split-sc` | 0.97734 to 0.98008 | 98.58 | 6.359 |
| `bcs_-40_1.08` | `first-cut` | 0.98008 to 0.98281 | 99.52 | 6.236 |
| `bcs_-40_1.08` | `two-pole` | 0.98008 to 0.98281 | 99.62 | 6.218 |
| `bcs_-40_1.08` | `split` | 0.98008 to 0.98281 | 99.51 | 6.242 |
| `bcs_-40_1.08` | `split-wide` | 0.98008 to 0.98281 | 99.51 | 6.243 |
| `bcs_-40_1.08` | `split-sc` | 0.98008 to 0.98281 | 99.51 | 6.242 |
| `res_wcs_27_1.2` | `first-cut` | 0.97734 to 0.98008 | 100.16 | 5.845 |
| `res_wcs_27_1.2` | `two-pole` | 0.97734 to 0.98008 | 100.17 | 5.829 |
| `res_wcs_27_1.2` | `split` | 0.97734 to 0.98008 | 100.15 | 5.850 |
| `res_wcs_27_1.2` | `split-wide` | 0.97734 to 0.98008 | 100.13 | 5.850 |
| `res_wcs_27_1.2` | `split-sc` | 0.97734 to 0.98008 | 100.16 | 5.850 |
| `wcs_-40_1.2` | `first-cut` | 0.98555 to 0.98828 | 87.85 | 5.607 |
| `wcs_-40_1.2` | `two-pole` | 0.98555 to 0.98828 | 87.84 | 5.590 |
| `wcs_-40_1.2` | `split` | 0.98555 to 0.98828 | 87.84 | 5.612 |
| `wcs_-40_1.2` | `split-wide` | 0.98555 to 0.98828 | 87.85 | 5.612 |
| `wcs_-40_1.2` | `split-sc` | 0.98555 to 0.98828 | 87.83 | 5.612 |
| `ss_-40_1.2` | `first-cut` | 0.98555 to 0.98828 | 87.62 | 6.100 |
| `ss_-40_1.2` | `two-pole` | 0.98555 to 0.98828 | 87.65 | 6.081 |
| `ss_-40_1.2` | `split` | 0.98555 to 0.98828 | 87.66 | 6.105 |
| `ss_-40_1.2` | `split-wide` | 0.98555 to 0.98828 | 87.64 | 6.105 |

### Release after the fast returns: from 0.60 V, then from the trip − 50 mV fault

| Point | Candidate | 0.60 V return: leaving 0.20 V (µs) | Within 4d | trip − 50 mV return: leaving 0.20 V (µs) | Within 4d |
|---|---|---|
| `tt_27_1.2` | `first-cut` | 1.066 | unscored | 1.025 | unscored |
| `tt_27_1.2` | `two-pole` | 1.349 | unscored | 1.307 | within |
| `tt_27_1.2` | `split` | 0.672 | outside | 0.751 | outside |
| `tt_27_1.2` | `split-wide` | 0.615 | outside | 0.698 | outside |
| `tt_27_1.2` | `split-sc` | 0.563 | outside | 0.645 | outside |
| `bcs_-40_1.08` | `first-cut` | 0.983 | outside | 0.953 | outside |
| `bcs_-40_1.08` | `two-pole` | 1.236 | within | 1.208 | within |
| `bcs_-40_1.08` | `split` | 0.673 | outside | 0.745 | outside |
| `bcs_-40_1.08` | `split-wide` | 0.631 | outside | 0.705 | outside |
| `bcs_-40_1.08` | `split-sc` | 0.589 | outside | 0.664 | outside |
| `res_wcs_27_1.2` | `first-cut` | 1.118 | unscored | 1.066 | unscored |
| `res_wcs_27_1.2` | `two-pole` | 1.432 | unscored | 1.376 | within |
| `res_wcs_27_1.2` | `split` | 0.683 | outside | 0.779 | outside |
| `res_wcs_27_1.2` | `split-wide` | 0.617 | outside | 0.716 | outside |
| `res_wcs_27_1.2` | `split-sc` | 0.555 | outside | 0.654 | outside |
| `wcs_-40_1.2` | `first-cut` | 1.155 | unscored | 1.110 | unscored |
| `wcs_-40_1.2` | `two-pole` | 1.404 | unscored | 1.356 | unscored |
| `wcs_-40_1.2` | `split` | 0.717 | outside | 0.829 | outside |
| `wcs_-40_1.2` | `split-wide` | 0.641 | outside | 0.756 | outside |
| `wcs_-40_1.2` | `split-sc` | 0.542 | unscored | 0.658 | outside |
| `ss_-40_1.2` | `first-cut` | 1.096 | unscored | 1.057 | unscored |
| `ss_-40_1.2` | `two-pole` | 1.323 | unscored | 1.286 | within |
| `ss_-40_1.2` | `split` | 0.698 | outside | 0.789 | outside |
| `ss_-40_1.2` | `split-wide` | 0.634 | outside | 0.727 | outside |


Raw per-unit ngspice output is in `2026-12-28-filter-candidates/stdout.json.gz`; the `klt sim` reports in `2026-12-28-filter-candidates/*-report.json.gz`. Decks regenerate from `compare.py` at the revision that created this record.
