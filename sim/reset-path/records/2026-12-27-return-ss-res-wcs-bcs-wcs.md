# Record 2026-12-27-return-ss-res-wcs-bcs-wcs: por_reset reset-path characterization

> **PARTIAL RECORD: 24 of 165 units have results.**

The last 24 `full` units on the decks that trace the 12 V/s return from 0.4 V at 10 ns and bracket its crossing (issue #53), in three fleet jobs on `m6i.4xlarge` (pool of 8, 2111 to 2133 s), each submitted with `klt sim --submit-only --wait-for-capacity 600` and attached by job id: `full/00` (`klt-sim-7e3af975aa9a`), the eight `ss` units at 27 and 125 °C at every supply and at −40 °C and 1.20 and 1.32 V; `full/01` (`klt-sim-a3370b2e994f`), the eight `res_wcs` units at −40 and 27 °C at every supply and at 125 °C and 1.08 and 1.20 V; `full/02` (`klt-sim-73bdeda33a00`), `res_wcs` at 125 °C and 1.32 V, `bcs` at −40, 27 and 125 °C at 1.08 and 1.32 V and `wcs` at −40 °C and 1.08 V. The fleet admitted one slice on the first launch wave and refused the other two `batch_no_capacity` through one 600 s capacity wait each; both were admitted on the next wave, so no refused slice is listed below. With the [HBT `bcs`](2026-12-26-return-hbt-bcs-wcs.md), [sf, res_bcs and wcs](2026-12-27-return-sf-res-bcs-wcs.md), [tt, ff and sf](2026-12-27-return-tt-ss-ff.md), [`hbt_wcs`](2026-12-27-return-hbt-wcs.md) and [fs and res_bcs](2026-12-27-return-fs-res-bcs.md) records, the 10 ns return is now measured in 99 of the 99 `full` units. Over the return window the largest step is 9.901 ns in every unit and each crossing has its own 10.7 µV bracket; the per-unit brackets for leaving valid low span 1.31 to 4.39 µs after the crossing. The return is within both 4d limits in 22 units. In `bcs` at 125 °C, at 1.08 V as at 1.32 V, it leaves valid low on time and stays released but reaches half-rail with VDD at 0.917 V, below the 0.92 V floor: outside, as the earlier 198 ns record scored these two units. Measurements before the return do not all equal the earlier records: `full_ss_m40_132` gains a bisected rising trip (0.98555 to 0.98828 V, paired hysteresis 86.1 to 89.1 mV) where the retry-ladder record had none, and `full_res_wcs_125_108` gains its verdict on the 3 µs fault at trip − 50 mV (unscored to within); the other 22 keep every verdict (see Campaign coverage). Four units took the retry ladder at an aborted analysis (`ss` at −40 °C and 1.32 V and `res_wcs` at −40 °C and 1.32 V six rungs each on `reltol=1.2e-3`, `ss` at 27 °C and 1.08 V one on `reltol=1.2e-3`, `wcs` at −40 °C and 1.08 V one on `reltol=1.5e-3`), all on `xdut.vsense` at the rising crossing of the 12 V/s sweep. At −40 °C the `ss` return at 1.20 V and at 1.32 V differ by one bracket width (the pin leaves valid low 3.48 to 4.39 µs after the crossing at 1.20 V and 2.59 to 3.50 µs at 1.32 V) where the other corners' returns match across supplies to 1 µV. Controls: the 12 V/s return of the `nocap` deck is in the [nocap record](2026-12-27-return-nocap.md); `nohys` runs no dip bench and measures no return.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch)
- Job `full/00`: klt-sim-7e3af975aa9a, m6i.4xlarge, pool of 8, 2111 s.
- Job `full/01`: klt-sim-a3370b2e994f, m6i.4xlarge, pool of 8, 2131 s.
- Job `full/02`: klt-sim-73bdeda33a00, m6i.4xlarge, pool of 8, 2133 s.

## Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 24 in this record and 75 in earlier records. The controls: `nocap` 1 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_108 | 9.901 | 0.9172302 to 0.9172409 | 1.312 to 2.222 | 1.716 to 2.626 | 0.917 to 0.917 | outside |
| full_bcs_125_132 | 9.901 | 0.9172302 to 0.9172409 | 1.312 to 2.222 | 1.716 to 2.626 | 0.917 to 0.917 | outside |
| full_bcs_27_108 | 9.901 | 0.9675598 to 0.9675705 | 1.867 to 2.777 | 1.928 to 2.838 | 0.968 to 0.968 | within |
| full_bcs_27_132 | 9.901 | 0.9675598 to 0.9675705 | 1.867 to 2.777 | 1.928 to 2.838 | 0.968 to 0.968 | within |
| full_bcs_m40_108 | 9.901 | 0.9810074 to 0.9810181 | 1.463 to 2.373 | 1.478 to 2.388 | 0.981 to 0.981 | within |
| full_bcs_m40_132 | 9.901 | 0.9810074 to 0.9810181 | 1.463 to 2.373 | 1.478 to 2.388 | 0.981 to 0.981 | within |
| full_res_wcs_125_108 | 9.901 | 0.9463257 to 0.9463364 | 2.350 to 3.259 | 2.492 to 3.402 | 0.946 to 0.946 | within |
| full_res_wcs_125_120 | 9.901 | 0.9463257 to 0.9463364 | 2.350 to 3.259 | 2.492 to 3.402 | 0.946 to 0.946 | within |
| full_res_wcs_125_132 | 9.901 | 0.9463257 to 0.9463364 | 2.350 to 3.259 | 2.492 to 3.401 | 0.946 to 0.946 | within |
| full_res_wcs_27_108 | 9.901 | 0.9782303 to 0.9782410 | 2.460 to 3.370 | 2.487 to 3.397 | 0.978 to 0.978 | within |
| full_res_wcs_27_120 | 9.901 | 0.9782303 to 0.9782410 | 2.460 to 3.370 | 2.487 to 3.397 | 0.978 to 0.978 | within |
| full_res_wcs_27_132 | 9.901 | 0.9782303 to 0.9782410 | 2.460 to 3.370 | 2.487 to 3.397 | 0.978 to 0.978 | within |
| full_res_wcs_m40_108 | 9.901 | 0.9843399 to 0.9843506 | 2.472 to 3.382 | 2.488 to 3.398 | 0.984 to 0.984 | within |
| full_res_wcs_m40_120 | 9.901 | 0.9843399 to 0.9843506 | 2.472 to 3.382 | 2.488 to 3.398 | 0.984 to 0.984 | within |
| full_res_wcs_m40_132 | 9.901 | 0.9843399 to 0.9843506 | 2.472 to 3.382 | 2.488 to 3.398 | 0.984 to 0.984 | within |
| full_ss_125_108 | 9.901 | 0.9698776 to 0.9698883 | 2.581 to 3.491 | 2.640 to 3.550 | 0.970 to 0.970 | within |
| full_ss_125_120 | 9.901 | 0.9698776 to 0.9698883 | 2.581 to 3.491 | 2.640 to 3.550 | 0.970 to 0.970 | within |
| full_ss_125_132 | 9.901 | 0.9698776 to 0.9698883 | 2.581 to 3.491 | 2.640 to 3.550 | 0.970 to 0.970 | within |
| full_ss_27_108 | 9.901 | 0.9841904 to 0.9842010 | 2.493 to 3.403 | 2.511 to 3.421 | 0.984 to 0.984 | within |
| full_ss_27_120 | 9.901 | 0.9841904 to 0.9842010 | 2.493 to 3.403 | 2.511 to 3.420 | 0.984 to 0.984 | within |
| full_ss_27_132 | 9.901 | 0.9841904 to 0.9842010 | 2.493 to 3.403 | 2.511 to 3.420 | 0.984 to 0.984 | within |
| full_ss_m40_120 | 9.901 | 0.9868607 to 0.9868713 | 3.480 to 4.390 | 3.498 to 4.408 | 0.987 to 0.987 | within |
| full_ss_m40_132 | 9.901 | 0.9868713 to 0.9868820 | 2.590 to 3.500 | 2.608 to 3.517 | 0.987 to 0.987 | within |
| full_wcs_m40_108 | 9.901 | 0.9867325 to 0.9867432 | 3.002 to 3.912 | 3.022 to 3.932 | 0.987 to 0.987 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

22 of the 24 units with an earlier result keep every verdict before the return; 2 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_res_wcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_ss_m40_132 | Bisected rising trip, 0.92 to 1.06 V | unscored | within |
| full_ss_m40_132 | Paired hysteresis, 50 to 150 mV | unscored | within |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_108 | yes | unchanged | 0.916616 V → 0.916637 V | maximum pin in the first 80 ms 0.957688 V → 0.957615 V (-73.1 µV) | none | 5 of 91 | none |
| full_bcs_125_132 | yes | unchanged | 0.916612 V → 0.916614 V | pin at the step deadline 0.153006 V → 0.154097 V (+1091.4 µV) | 12 V/s startup leaving valid low 76438.064 µs → 76438.061 µs (-3.3 ns) | 8 of 91 | none |
| full_bcs_27_108 | yes | unchanged | 0.865243 V → 0.865123 V | 0.4 V step maximum pin 0.145912 V → 0.144386 V (-1525.8 µV) | none | 7 of 91 | none |
| full_bcs_27_132 | yes | unchanged | 0.865243 V → 0.865128 V | VDD at pin assertion 0.865234 V → 0.865116 V (-118.2 µV) | 12 V/s startup leaving valid low 80632.686 µs → 80632.729 µs (+42.6 ns) | 9 of 91 | none |
| full_bcs_m40_108 | yes | unchanged | 0.881833 V → 0.881830 V | 1 µs dip minimum comparator output 0.001978 V → 0.001971 V (-7.3 µV) | 12 V/s startup leaving valid low 81752.979 µs → 81752.890 µs (-89.7 ns) | 7 of 91 | none |
| full_bcs_m40_132 | yes | unchanged | 0.881844 V → 0.881935 V | VDD at pin assertion 0.881833 V → 0.881923 V (+90.5 µV) | 12 V/s startup leaving valid low 81752.970 µs → 81752.978 µs (+8.0 ns) | 7 of 91 | none |
| full_res_wcs_125_108 | no | unchanged | 0.891752 V → 0.891883 V | trip − 50 mV fault bottom 0.841752 V → 0.841882 V (+130.0 µV) | none | 4 of 91 | none |
| full_res_wcs_125_120 | yes | unchanged | unchanged | 0.60 V fault minimum pin 0.482282 V → 0.479675 V (-2606.5 µV) | none | 4 of 92 | none |
| full_res_wcs_125_132 | yes | unchanged | 0.891745 V → 0.891734 V | 1 µs dip minimum filter node 0.695826 V → 0.695767 V (-58.8 µV) | 12 V/s startup reaching half-rail 78863.868 µs → 78863.867 µs (-1.4 ns) | 7 of 92 | none |
| full_res_wcs_27_108 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.542486 V → 0.542476 V (-10.4 µV) | none | 1 of 91 | none |
| full_res_wcs_27_120 | yes | unchanged | 0.878554 V → 0.878552 V | 0.60 V return pin at the start 0.578890 V → 0.579135 V (+245.0 µV) | none | 7 of 92 | none |
| full_res_wcs_27_132 | yes | unchanged | 0.878552 V → 0.878548 V | 1 µs dip minimum comparator output 0.003054 V → 0.003133 V (+79.1 µV) | 12 V/s startup reaching half-rail 81522.582 µs → 81522.580 µs (-1.7 ns) | 7 of 92 | none |
| full_res_wcs_m40_108 | yes | unchanged | 0.893799 V → 0.893795 V | 0.60 V fault minimum pin 0.516599 V → 0.516945 V (+345.8 µV) | none | 6 of 92 | none |
| full_res_wcs_m40_120 | yes | unchanged | 0.893816 V → 0.893940 V | VDD at pin assertion 0.893799 V → 0.893923 V (+123.9 µV) | 12 V/s startup reaching half-rail 82030.405 µs → 82031.175 µs (+770.6 ns) | 7 of 92 | none |
| full_res_wcs_m40_132 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.672231 V → 0.672076 V (-154.5 µV) | 12 V/s startup leaving valid low 82030.081 µs → 82031.675 µs (+1593.6 ns) | 6 of 92 | none |
| full_ss_125_108 | yes | unchanged | unchanged | 1 µs dip margin -0.389302 V → -0.390554 V (-1251.5 µV) | none | 3 of 87 | none |
| full_ss_125_120 | yes | unchanged | 0.881061 V → 0.881068 V | 1 µs dip margin 0.066374 V → 0.064927 V (-1447.3 µV) | none | 5 of 87 | none |
| full_ss_125_132 | yes | unchanged | 0.881073 V → 0.881068 V | VDD at pin assertion 0.881058 V → 0.881053 V (-5.2 µV) | 12 V/s startup leaving valid low 80826.526 µs → 80826.623 µs (+97.3 ns) | 5 of 87 | none |
| full_ss_27_108 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.480519 V → 0.480632 V (+112.5 µV) | 12 V/s startup leaving valid low 82018.651 µs → 82017.175 µs (-1476.6 ns) | 6 of 87 | none |
| full_ss_27_120 | yes | unchanged | unchanged | 1 µs dip minimum pin 0.560348 V → 0.561057 V (+708.5 µV) | none | 4 of 87 | none |
| full_ss_27_132 | yes | unchanged | unchanged | 1 µs dip minimum filter node 0.604701 V → 0.604664 V (-36.8 µV) | 12 V/s startup reaching half-rail 82018.639 µs → 82017.201 µs (-1438.3 ns) | 7 of 87 | none |
| full_ss_m40_120 | yes | unchanged | 0.899323 V → 0.899249 V | 1 µs dip minimum pin 0.006808 V → 0.007128 V (+320.0 µV) | none | 8 of 88 | none |
| full_ss_m40_132 | no | n/a → 0.98555 to 0.98828 V | unchanged | 1 µs dip margin 0.095842 V → 0.102327 V (+6484.3 µV) | 12 V/s startup leaving valid low 82241.581 µs → 82235.896 µs (-5684.2 ns) | 7 of 88 | now rising midpoint; now rising bracket, high end; now pin at the high search hold; now rising bracket, low end |
| full_wcs_m40_108 | yes | unchanged | 0.899064 V → 0.899083 V | 1 µs dip minimum filter node 0.538071 V → 0.538112 V (+40.3 µV) | none | 7 of 92 | none |

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to 100 ns after its 12 V/s return ends, the whole dip window of section 3. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. The 12 V/s return from 0.4 V is bracketed on its own rail history: each trial replays the dips through the 0.4 V hold and then rises at 12 V/s to the search level, through 16 halvings (10.7 µV, 0.89 µs at 12 V/s). The fast dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 22 | 2 | 0 | 75 |
| Rising trip, 100 µs paused startup | 22 | 2 | 0 | 75 |
| Rising trip, 10 µs paused startup | 22 | 2 | 0 | 75 |
| Row 3, one release and one assertion on the quasi-static sweep | 24 | 0 | 0 | 75 |
| Paired hysteresis, 50 to 150 mV | 22 | 2 | 0 | 75 |
| 4a, high through the 1 µs dip and 10 µs recovery | 14 | 10 | 0 | 75 |
| 4b, 3 µs fault at 0.60 V | 13 | 10 | 1 | 75 |
| 4b, 3 µs fault at falling trip − 50 mV | 22 | 0 | 2 | 75 |
| 4c, step to 0.4 V | 3 | 21 | 0 | 75 |
| 4c, cold 100 µs ramp | 24 | 0 | 0 | 75 |
| 4c, cold 10 µs ramp | 21 | 3 | 0 | 75 |
| Released high without pull-up | 24 | 0 | 0 | 75 |
| 4d, 12 V/s startup | 0 | 2 | 22 | 75 |
| 4d, return from 0.60 V | 3 | 4 | 17 | 75 |
| 4d, return from trip − 50 mV | 1 | 6 | 17 | 75 |
| 4d, 12 V/s recovery from 0.4 V | 22 | 2 | 0 | 75 |
| 4d, 100 µs paused startup | 3 | 0 | 21 | 75 |
| 4d, 10 µs paused startup | 24 | 0 | 0 | 75 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_ss_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89925 | 87.66 | n/a | 0.899 | 6.100 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89932 | 87.59 | n/a | 0.899 | 6.968 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89368 | 90.50 | n/a | 0.894 | 5.296 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89368 | 90.50 | n/a | 0.894 | 6.102 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89368 | 90.50 | n/a | 0.894 | 6.925 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_108 | 0.96914 to 0.97188 | 0.97051 | 0.88106 | 89.45 | n/a | 0.881 | 5.635 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_120 | 0.96914 to 0.97188 | 0.97051 | 0.88107 | 89.44 | n/a | 0.881 | 6.395 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ss_125_132 | 0.96914 to 0.97188 | 0.97051 | 0.88107 | 89.44 | n/a | 0.881 | 7.172 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89380 | 90.38 | n/a | 0.894 | 5.025 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89394 | 90.24 | n/a | 0.894 | 5.811 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89383 | 90.35 | n/a | 0.894 | 6.611 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 5.099 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 5.845 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.87855 | 100.16 | n/a | 0.879 | 6.605 | 0.000 / 1.300 | 2 / 2 | yes |
| full_res_wcs_125_108 | 0.94453 to 0.94727 | 0.94590 | 0.89188 | 54.02 | n/a | 0.892 | 6.445 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_120 | 0.94453 to 0.94727 | 0.94590 | 0.89175 | 54.15 | n/a | 0.892 | 7.216 | 0.000 / 1.299 | 2 / 2 | yes |
| full_res_wcs_125_132 | 0.94453 to 0.94727 | 0.94590 | 0.89173 | 54.16 | n/a | 0.892 | 8.001 | 0.000 / 1.299 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98008 to 0.98281 | 0.98145 | 0.88183 | 99.62 | n/a | 0.882 | 6.236 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_132 | 0.98008 to 0.98281 | 0.98145 | 0.88193 | 99.51 | n/a | 0.882 | 8.129 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_108 | 0.96641 to 0.96914 | 0.96777 | 0.86512 | 102.65 | n/a | 0.865 | 6.425 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_132 | 0.96641 to 0.96914 | 0.96777 | 0.86513 | 102.65 | n/a | 0.865 | 8.240 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.91719 to 0.91992 | 0.91855 | 0.91664 | 1.92 | n/a | 0.917 | 10.842 | 0.000 / 1.298 | 2 / 2 | yes |
| full_bcs_125_132 | 0.91719 to 0.91992 | 0.91855 | 0.91661 | 1.94 | n/a | 0.917 | 13.078 | 0.000 / 1.298 | 2 / 2 | yes |
| full_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89908 | 87.83 | n/a | 0.899 | 4.822 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_ss_m40_120 | 0.00713 | 0.00228 | -0.593 | no |
| full_ss_m40_132 | 0.60000 | 0.00216 | 0.102 | yes |
| full_ss_27_108 | 0.00147 | 0.00309 | -0.539 | no |
| full_ss_27_120 | 0.56106 | 0.00312 | -0.039 | no |
| full_ss_27_132 | 0.60000 | 0.00311 | 0.285 | yes |
| full_ss_125_108 | 0.14945 | 0.00471 | -0.391 | no |
| full_ss_125_120 | 0.59972 | 0.00485 | 0.065 | yes |
| full_ss_125_132 | 0.59972 | 0.00518 | 0.285 | yes |
| full_res_wcs_m40_108 | 0.60000 | 0.00219 | 0.292 | yes |
| full_res_wcs_m40_120 | 0.60000 | 0.00221 | 0.290 | yes |
| full_res_wcs_m40_132 | 0.60000 | 0.00188 | 0.289 | yes |
| full_res_wcs_27_108 | 0.59997 | 0.00297 | 0.292 | yes |
| full_res_wcs_27_120 | 0.59997 | 0.00303 | 0.290 | yes |
| full_res_wcs_27_132 | 0.59997 | 0.00313 | 0.288 | yes |
| full_res_wcs_125_108 | 0.59876 | 0.00459 | 0.291 | yes |
| full_res_wcs_125_120 | 0.59876 | 0.00477 | 0.289 | yes |
| full_res_wcs_125_132 | 0.59876 | 0.00507 | 0.287 | yes |
| full_bcs_m40_108 | 0.00006 | 0.00197 | -0.540 | no |
| full_bcs_m40_132 | 0.00007 | 0.00195 | -0.660 | no |
| full_bcs_27_108 | 0.00008 | 0.00271 | -0.540 | no |
| full_bcs_27_132 | 0.00008 | 0.00300 | -0.660 | no |
| full_bcs_125_108 | 0.00010 | 0.00436 | -0.540 | no |
| full_bcs_125_132 | 0.00011 | 0.00498 | -0.660 | no |
| full_wcs_m40_108 | 0.60000 | 0.00236 | 0.290 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_ss_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_ss_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_res_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |
| full_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 9.901 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_ss_m40_120 | 0.60 V | 0.60000 | 0.59832 | n/a | n/a | n/a | no |
| full_ss_m40_120 | trip − 50 mV | 0.84925 | 0.00008 | 1.990 | 1.865 | no | yes |
| full_ss_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_ss_m40_132 | trip − 50 mV | 0.84932 | 0.00008 | 2.147 | 2.022 | no | yes |
| full_ss_27_108 | 0.60 V | 0.60000 | 0.00017 | 2.753 | 2.692 | no | yes |
| full_ss_27_108 | trip − 50 mV | 0.84368 | 0.00009 | 1.829 | 1.704 | no | yes |
| full_ss_27_120 | 0.60 V | 0.60000 | 0.00017 | 2.933 | 2.859 | no | yes |
| full_ss_27_120 | trip − 50 mV | 0.84368 | 0.00009 | 2.007 | 1.882 | no | yes |
| full_ss_27_132 | 0.60 V | 0.60000 | 0.03631 | 3.091 | 3.009 | no | n/a |
| full_ss_27_132 | trip − 50 mV | 0.84368 | 0.00009 | 2.165 | 2.040 | no | yes |
| full_ss_125_108 | 0.60 V | 0.60000 | 0.00017 | 2.541 | 2.477 | no | yes |
| full_ss_125_108 | trip − 50 mV | 0.83106 | 0.00011 | 1.898 | 1.773 | no | yes |
| full_ss_125_120 | 0.60 V | 0.60000 | 0.00017 | 2.721 | 2.644 | no | yes |
| full_ss_125_120 | trip − 50 mV | 0.83107 | 0.00011 | 2.079 | 1.954 | no | yes |
| full_ss_125_132 | 0.60 V | 0.60000 | 0.00017 | 2.882 | 2.797 | no | yes |
| full_ss_125_132 | trip − 50 mV | 0.83107 | 0.00011 | 2.238 | 2.113 | no | yes |
| full_res_wcs_m40_108 | 0.60 V | 0.60000 | 0.51695 | n/a | n/a | n/a | no |
| full_res_wcs_m40_108 | trip − 50 mV | 0.84379 | 0.00007 | 2.105 | 1.980 | no | yes |
| full_res_wcs_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_res_wcs_m40_120 | trip − 50 mV | 0.84394 | 0.00007 | 2.316 | 2.191 | no | yes |
| full_res_wcs_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_res_wcs_m40_132 | trip − 50 mV | 0.84383 | 0.00007 | 2.503 | n/a | no | n/a |
| full_res_wcs_27_108 | 0.60 V | 0.60000 | 0.00018 | 3.012 | 2.947 | no | yes |
| full_res_wcs_27_108 | trip − 50 mV | 0.82855 | 0.00008 | 2.198 | 2.073 | no | yes |
| full_res_wcs_27_120 | 0.60 V | 0.60000 | 0.58082 | n/a | n/a | n/a | no |
| full_res_wcs_27_120 | trip − 50 mV | 0.82855 | 0.00008 | 2.410 | 2.285 | no | yes |
| full_res_wcs_27_132 | 0.60 V | 0.60000 | 0.59996 | n/a | n/a | n/a | no |
| full_res_wcs_27_132 | trip − 50 mV | 0.82855 | 0.00008 | 2.599 | 2.474 | no | yes |
| full_res_wcs_125_108 | 0.60 V | 0.60000 | 0.00016 | 2.963 | 2.901 | no | yes |
| full_res_wcs_125_108 | trip − 50 mV | 0.84188 | 0.00010 | 2.266 | 2.141 | no | yes |
| full_res_wcs_125_120 | 0.60 V | 0.60000 | 0.47968 | n/a | n/a | n/a | no |
| full_res_wcs_125_120 | trip − 50 mV | 0.84175 | 0.00010 | 2.478 | n/a | no | n/a |
| full_res_wcs_125_132 | 0.60 V | 0.60000 | 0.59518 | n/a | n/a | n/a | no |
| full_res_wcs_125_132 | trip − 50 mV | 0.84173 | 0.00011 | 2.664 | 2.539 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00010 | 2.073 | 2.008 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.83183 | 0.00007 | 1.509 | 1.384 | no | yes |
| full_bcs_m40_132 | 0.60 V | 0.60000 | 0.00010 | 2.339 | 2.254 | no | yes |
| full_bcs_m40_132 | trip − 50 mV | 0.83193 | 0.00007 | 1.781 | 1.656 | no | yes |
| full_bcs_27_108 | 0.60 V | 0.60000 | 0.00010 | 2.051 | 1.982 | no | yes |
| full_bcs_27_108 | trip − 50 mV | 0.81512 | 0.00008 | 1.611 | 1.486 | no | yes |
| full_bcs_27_132 | 0.60 V | 0.60000 | 0.00010 | 2.320 | 2.233 | no | yes |
| full_bcs_27_132 | trip − 50 mV | 0.81513 | 0.00008 | 1.879 | 1.754 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00011 | 2.044 | 1.988 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.86664 | 0.00009 | 1.559 | 1.434 | no | yes |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00011 | 2.318 | 2.240 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.86661 | 0.00009 | 1.827 | 1.702 | no | yes |
| full_wcs_m40_108 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_108 | trip − 50 mV | 0.84908 | 0.00008 | 2.133 | 2.008 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_ss_m40_120 | 0.00334 | 0.27760 | 0.40051 | 9.609 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_m40_132 | 0.00334 | 0.27760 | 0.40051 | 9.944 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_108 | 0.00114 | 0.00120 | 0.40008 | 5.368 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_120 | 0.00114 | 0.00120 | 0.40008 | 5.614 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ss_27_132 | 0.00114 | 0.00120 | 0.40008 | 5.836 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ss_125_108 | 0.00048 | 0.00048 | 0.39861 | 3.744 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_ss_125_120 | 0.00048 | 0.00048 | 0.39887 | 3.924 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_ss_125_132 | 0.00048 | 0.00048 | 0.39896 | 4.088 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_108 | 0.00086 | 0.00090 | 0.40025 | 6.223 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_120 | 0.00086 | 0.00090 | 0.40025 | 6.452 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_m40_132 | 0.00086 | 0.00090 | 0.40025 | 6.663 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.843 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 5.052 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_27_132 | 0.00047 | 0.00047 | 0.39986 | 5.240 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_108 | 0.00028 | 0.00028 | 0.39646 | 4.077 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_120 | 0.00028 | 0.00028 | 0.39659 | 4.282 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_res_wcs_125_132 | 0.00028 | 0.00028 | 0.39664 | 4.470 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00036 | 0.00036 | 0.40006 | 3.497 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_132 | 0.00036 | 0.00036 | 0.40006 | 3.757 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_108 | 0.00025 | 0.00025 | 0.14439 | 2.976 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_132 | 0.00025 | 0.00025 | 0.39513 | 3.232 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00019 | 0.00019 | 0.00021 | 2.725 | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00019 | 0.00019 | 0.15410 | 2.983 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_108 | 0.00334 | 0.27757 | 0.40047 | 10.416 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_ss_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -126.660 to 121.204 | -126.399 to 121.465 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_120 | return from 0.60 V | n/a | 0.961 to 1.105 | 0.974 to 1.119 | 1.200 to 1.200 | yes | n/a |
| full_ss_m40_120 | return from trip − 50 mV | n/a | 0.923 to 1.067 | 0.936 to 1.081 | 1.200 to 1.200 | yes | n/a |
| full_ss_m40_120 | 12 V/s recovery from 0.4 V | 0.9868607 to 0.9868713 | 3.480 to 4.390 | 3.498 to 4.408 | 0.987 to 0.987 | yes | yes |
| full_ss_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 1.383 to 1.506 | 1.398 to 1.521 | 1.156 to 1.168 | yes | yes |
| full_ss_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -130.874 to 116.990 | -130.560 to 117.305 | 0.987 to 0.987 | yes | n/a |
| full_ss_m40_132 | return from 0.60 V | n/a | 0.934 to 1.078 | 0.945 to 1.090 | 1.320 to 1.320 | yes | n/a |
| full_ss_m40_132 | return from trip − 50 mV | n/a | 0.896 to 1.041 | 0.908 to 1.053 | 1.320 to 1.320 | yes | n/a |
| full_ss_m40_132 | 12 V/s recovery from 0.4 V | 0.9868713 to 0.9868820 | 2.590 to 3.500 | 2.608 to 3.517 | 0.987 to 0.987 | yes | yes |
| full_ss_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 0.563 to 1.790 | 0.580 to 1.808 | 0.995 to 1.007 | yes | n/a |
| full_ss_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 1.383 to 1.506 | 1.398 to 1.521 | 1.156 to 1.168 | yes | yes |
| full_ss_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -121.732 to 126.133 | -121.713 to 126.151 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_108 | return from 0.60 V | n/a | 0.999 to 1.144 | 1.015 to 1.160 | 1.080 to 1.080 | yes | n/a |
| full_ss_27_108 | return from trip − 50 mV | n/a | 0.961 to 1.106 | 0.977 to 1.122 | 1.080 to 1.080 | yes | n/a |
| full_ss_27_108 | 12 V/s recovery from 0.4 V | 0.9841904 to 0.9842010 | 2.493 to 3.403 | 2.511 to 3.421 | 0.984 to 0.984 | yes | yes |
| full_ss_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.501 to 1.729 | 0.519 to 1.747 | 0.992 to 1.004 | yes | n/a |
| full_ss_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.305 to 1.428 | 1.321 to 1.444 | 1.080 to 1.080 | yes | yes |
| full_ss_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -120.255 to 127.610 | -120.237 to 127.628 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_120 | return from 0.60 V | n/a | 0.958 to 1.103 | 0.972 to 1.117 | 1.200 to 1.200 | yes | n/a |
| full_ss_27_120 | return from trip − 50 mV | n/a | 0.918 to 1.063 | 0.932 to 1.077 | 1.200 to 1.200 | yes | n/a |
| full_ss_27_120 | 12 V/s recovery from 0.4 V | 0.9841904 to 0.9842010 | 2.493 to 3.403 | 2.511 to 3.420 | 0.984 to 0.984 | yes | yes |
| full_ss_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.501 to 1.729 | 0.519 to 1.747 | 0.992 to 1.004 | yes | n/a |
| full_ss_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.382 to 1.504 | 1.398 to 1.521 | 1.153 to 1.165 | yes | yes |
| full_ss_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -121.723 to 126.141 | -121.705 to 126.159 | 0.984 to 0.984 | yes | n/a |
| full_ss_27_132 | return from 0.60 V | n/a | 0.936 to 1.080 | 0.948 to 1.093 | 1.320 to 1.320 | yes | n/a |
| full_ss_27_132 | return from trip − 50 mV | n/a | 0.897 to 1.042 | 0.910 to 1.054 | 1.320 to 1.320 | yes | n/a |
| full_ss_27_132 | 12 V/s recovery from 0.4 V | 0.9841904 to 0.9842010 | 2.493 to 3.403 | 2.511 to 3.420 | 0.984 to 0.984 | yes | yes |
| full_ss_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.501 to 1.729 | 0.519 to 1.747 | 0.992 to 1.004 | yes | n/a |
| full_ss_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.382 to 1.504 | 1.398 to 1.521 | 1.153 to 1.165 | yes | yes |
| full_ss_125_108 | 12 V/s startup | 0.96914 to 0.97188 | -172.957 to 74.908 | -172.899 to 74.966 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_108 | return from 0.60 V | n/a | 1.020 to 1.165 | 1.037 to 1.182 | 1.080 to 1.080 | yes | yes |
| full_ss_125_108 | return from trip − 50 mV | n/a | 0.976 to 1.121 | 0.993 to 1.137 | 1.080 to 1.080 | yes | n/a |
| full_ss_125_108 | 12 V/s recovery from 0.4 V | 0.9698776 to 0.9698883 | 2.581 to 3.491 | 2.640 to 3.550 | 0.970 to 0.970 | yes | yes |
| full_ss_125_108 | 100 µs paused startup | 0.96914 to 0.97188 | 0.755 to 1.983 | 0.773 to 2.001 | 0.981 to 0.993 | yes | n/a |
| full_ss_125_108 | 10 µs paused startup | 0.96914 to 0.97188 | 1.351 to 1.474 | 1.368 to 1.491 | 1.080 to 1.080 | yes | yes |
| full_ss_125_120 | 12 V/s startup | 0.96914 to 0.97188 | -172.957 to 74.908 | -172.899 to 74.966 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_120 | return from 0.60 V | n/a | 0.991 to 1.136 | 1.007 to 1.152 | 1.200 to 1.200 | yes | n/a |
| full_ss_125_120 | return from trip − 50 mV | n/a | 0.945 to 1.090 | 0.961 to 1.106 | 1.200 to 1.200 | yes | n/a |
| full_ss_125_120 | 12 V/s recovery from 0.4 V | 0.9698776 to 0.9698883 | 2.581 to 3.491 | 2.640 to 3.550 | 0.970 to 0.970 | yes | yes |
| full_ss_125_120 | 100 µs paused startup | 0.96914 to 0.97188 | 0.755 to 1.983 | 0.773 to 2.001 | 0.981 to 0.993 | yes | n/a |
| full_ss_125_120 | 10 µs paused startup | 0.96914 to 0.97188 | 1.433 to 1.556 | 1.452 to 1.574 | 1.146 to 1.158 | yes | yes |
| full_ss_125_132 | 12 V/s startup | 0.96914 to 0.97188 | -172.960 to 74.905 | -172.901 to 74.964 | 0.970 to 0.970 | yes | n/a |
| full_ss_125_132 | return from 0.60 V | n/a | 0.977 to 1.122 | 0.993 to 1.137 | 1.320 to 1.320 | yes | n/a |
| full_ss_125_132 | return from trip − 50 mV | n/a | 0.932 to 1.077 | 0.948 to 1.093 | 1.320 to 1.320 | yes | n/a |
| full_ss_125_132 | 12 V/s recovery from 0.4 V | 0.9698776 to 0.9698883 | 2.581 to 3.491 | 2.640 to 3.550 | 0.970 to 0.970 | yes | yes |
| full_ss_125_132 | 100 µs paused startup | 0.96914 to 0.97188 | 0.755 to 1.983 | 0.773 to 2.001 | 0.981 to 0.993 | yes | n/a |
| full_ss_125_132 | 10 µs paused startup | 0.96914 to 0.97188 | 1.433 to 1.556 | 1.452 to 1.574 | 1.146 to 1.158 | yes | yes |
| full_res_wcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -107.688 to 140.177 | -107.672 to 140.193 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_108 | return from 0.60 V | n/a | 1.031 to 1.175 | 1.045 to 1.190 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_m40_108 | return from trip − 50 mV | n/a | 0.985 to 1.130 | 0.999 to 1.144 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 2.472 to 3.382 | 2.488 to 3.398 | 0.984 to 0.984 | yes | yes |
| full_res_wcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.764 to 1.992 | 0.780 to 2.008 | 0.995 to 1.007 | yes | n/a |
| full_res_wcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.503 to 1.626 | 1.517 to 1.640 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -107.747 to 140.118 | -107.731 to 140.134 | 0.984 to 0.984 | yes | n/a |
| full_res_wcs_m40_120 | return from 0.60 V | n/a | 0.985 to 1.130 | 0.998 to 1.143 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_m40_120 | return from trip − 50 mV | n/a | 0.937 to 1.081 | 0.949 to 1.094 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_m40_120 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 2.472 to 3.382 | 2.488 to 3.398 | 0.984 to 0.984 | yes | yes |
| full_res_wcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.764 to 1.992 | 0.780 to 2.008 | 0.995 to 1.007 | yes | n/a |
| full_res_wcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.620 to 1.743 | 1.634 to 1.757 | 1.182 to 1.194 | yes | yes |
| full_res_wcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -107.231 to 140.633 | -107.215 to 140.649 | 0.984 to 0.985 | yes | n/a |
| full_res_wcs_m40_132 | return from 0.60 V | n/a | 0.960 to 1.105 | 0.972 to 1.117 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_m40_132 | return from trip − 50 mV | n/a | 0.912 to 1.056 | 0.924 to 1.068 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9843399 to 0.9843506 | 2.472 to 3.382 | 2.488 to 3.398 | 0.984 to 0.984 | yes | yes |
| full_res_wcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.764 to 1.992 | 0.780 to 2.008 | 0.995 to 1.007 | yes | n/a |
| full_res_wcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.620 to 1.743 | 1.634 to 1.757 | 1.182 to 1.194 | yes | yes |
| full_res_wcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -160.625 to 87.240 | -160.597 to 87.267 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_108 | return from 0.60 V | n/a | 1.019 to 1.164 | 1.034 to 1.179 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_108 | return from trip − 50 mV | n/a | 0.970 to 1.115 | 0.985 to 1.130 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_27_108 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 2.460 to 3.370 | 2.487 to 3.397 | 0.978 to 0.978 | yes | yes |
| full_res_wcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.937 to 2.165 | 0.954 to 2.182 | 0.992 to 1.004 | yes | n/a |
| full_res_wcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.501 to 1.624 | 1.516 to 1.639 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -160.625 to 87.240 | -160.597 to 87.267 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_120 | return from 0.60 V | n/a | 0.983 to 1.128 | 0.997 to 1.142 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_27_120 | return from trip − 50 mV | n/a | 0.931 to 1.076 | 0.945 to 1.090 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_27_120 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 2.460 to 3.370 | 2.487 to 3.397 | 0.978 to 0.978 | yes | yes |
| full_res_wcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.937 to 2.165 | 0.954 to 2.181 | 0.992 to 1.004 | yes | n/a |
| full_res_wcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.621 to 1.744 | 1.637 to 1.760 | 1.177 to 1.189 | yes | yes |
| full_res_wcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -160.625 to 87.240 | -160.597 to 87.267 | 0.978 to 0.978 | yes | n/a |
| full_res_wcs_27_132 | return from 0.60 V | n/a | 0.963 to 1.108 | 0.977 to 1.122 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_27_132 | return from trip − 50 mV | n/a | 0.912 to 1.056 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_27_132 | 12 V/s recovery from 0.4 V | 0.9782303 to 0.9782410 | 2.460 to 3.370 | 2.487 to 3.397 | 0.978 to 0.978 | yes | yes |
| full_res_wcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.937 to 2.165 | 0.954 to 2.182 | 0.992 to 1.004 | yes | n/a |
| full_res_wcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.621 to 1.744 | 1.637 to 1.760 | 1.177 to 1.189 | yes | yes |
| full_res_wcs_125_108 | 12 V/s startup | 0.94453 to 0.94727 | -85.171 to 162.693 | -84.970 to 162.895 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_108 | return from 0.60 V | n/a | 1.047 to 1.192 | 1.066 to 1.211 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_108 | return from trip − 50 mV | n/a | 0.966 to 1.110 | 0.985 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_res_wcs_125_108 | 12 V/s recovery from 0.4 V | 0.9463257 to 0.9463364 | 2.350 to 3.259 | 2.492 to 3.402 | 0.946 to 0.946 | yes | yes |
| full_res_wcs_125_108 | 100 µs paused startup | 0.94453 to 0.94727 | 1.068 to 2.296 | 1.087 to 2.315 | 0.960 to 0.972 | yes | yes |
| full_res_wcs_125_108 | 10 µs paused startup | 0.94453 to 0.94727 | 1.615 to 1.738 | 1.635 to 1.758 | 1.080 to 1.080 | yes | yes |
| full_res_wcs_125_120 | 12 V/s startup | 0.94453 to 0.94727 | -85.171 to 162.693 | -84.970 to 162.895 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_120 | return from 0.60 V | n/a | 1.025 to 1.170 | 1.045 to 1.190 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_125_120 | return from trip − 50 mV | n/a | 0.943 to 1.088 | 0.964 to 1.109 | 1.200 to 1.200 | yes | n/a |
| full_res_wcs_125_120 | 12 V/s recovery from 0.4 V | 0.9463257 to 0.9463364 | 2.350 to 3.259 | 2.492 to 3.402 | 0.946 to 0.946 | yes | yes |
| full_res_wcs_125_120 | 100 µs paused startup | 0.94453 to 0.94727 | 1.068 to 2.296 | 1.087 to 2.315 | 0.960 to 0.972 | yes | yes |
| full_res_wcs_125_120 | 10 µs paused startup | 0.94453 to 0.94727 | 1.737 to 1.859 | 1.761 to 1.884 | 1.159 to 1.171 | yes | yes |
| full_res_wcs_125_132 | 12 V/s startup | 0.94453 to 0.94727 | -85.077 to 162.788 | -84.935 to 162.929 | 0.946 to 0.946 | yes | n/a |
| full_res_wcs_125_132 | return from 0.60 V | n/a | 1.015 to 1.160 | 1.037 to 1.182 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_125_132 | return from trip − 50 mV | n/a | 0.938 to 1.083 | 0.960 to 1.105 | 1.320 to 1.320 | yes | n/a |
| full_res_wcs_125_132 | 12 V/s recovery from 0.4 V | 0.9463257 to 0.9463364 | 2.350 to 3.259 | 2.492 to 3.401 | 0.946 to 0.946 | yes | yes |
| full_res_wcs_125_132 | 100 µs paused startup | 0.94453 to 0.94727 | 1.068 to 2.296 | 1.087 to 2.315 | 0.960 to 0.972 | yes | yes |
| full_res_wcs_125_132 | 10 µs paused startup | 0.94453 to 0.94727 | 1.737 to 1.859 | 1.761 to 1.884 | 1.159 to 1.171 | yes | yes |
| full_bcs_m40_108 | 12 V/s startup | 0.98008 to 0.98281 | -158.152 to 89.713 | -158.102 to 89.763 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 0.848 to 0.993 | 0.859 to 1.004 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 0.818 to 0.963 | 0.829 to 0.974 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9810074 to 0.9810181 | 1.463 to 2.373 | 1.478 to 2.388 | 0.981 to 0.981 | yes | yes |
| full_bcs_m40_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.234 to 1.461 | 0.245 to 1.473 | 0.986 to 0.998 | yes | n/a |
| full_bcs_m40_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.014 to 1.137 | 1.025 to 1.147 | 1.080 to 1.080 | yes | yes |
| full_bcs_m40_132 | 12 V/s startup | 0.98008 to 0.98281 | -158.064 to 89.801 | -158.048 to 89.816 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_132 | return from 0.60 V | n/a | 0.796 to 0.941 | 0.806 to 0.951 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | return from trip − 50 mV | n/a | 0.763 to 0.908 | 0.772 to 0.917 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | 12 V/s recovery from 0.4 V | 0.9810074 to 0.9810181 | 1.463 to 2.373 | 1.478 to 2.388 | 0.981 to 0.981 | yes | yes |
| full_bcs_m40_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.234 to 1.461 | 0.245 to 1.473 | 0.986 to 0.998 | yes | n/a |
| full_bcs_m40_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.045 to 1.168 | 1.056 to 1.179 | 1.110 to 1.122 | yes | yes |
| full_bcs_27_108 | 12 V/s startup | 0.96641 to 0.96914 | -138.965 to 108.899 | -138.905 to 108.960 | 0.967 to 0.968 | yes | n/a |
| full_bcs_27_108 | return from 0.60 V | n/a | 0.851 to 0.996 | 0.862 to 1.007 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | return from trip − 50 mV | n/a | 0.817 to 0.962 | 0.828 to 0.973 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | 12 V/s recovery from 0.4 V | 0.9675598 to 0.9675705 | 1.867 to 2.777 | 1.928 to 2.838 | 0.968 to 0.968 | yes | yes |
| full_bcs_27_108 | 100 µs paused startup | 0.96641 to 0.96914 | 0.446 to 1.673 | 0.458 to 1.685 | 0.975 to 0.987 | yes | n/a |
| full_bcs_27_108 | 10 µs paused startup | 0.96641 to 0.96914 | 1.037 to 1.160 | 1.049 to 1.171 | 1.080 to 1.080 | yes | yes |
| full_bcs_27_132 | 12 V/s startup | 0.96641 to 0.96914 | -138.990 to 108.875 | -138.906 to 108.959 | 0.967 to 0.968 | yes | n/a |
| full_bcs_27_132 | return from 0.60 V | n/a | 0.809 to 0.954 | 0.821 to 0.965 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | return from trip − 50 mV | n/a | 0.774 to 0.919 | 0.785 to 0.930 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | 12 V/s recovery from 0.4 V | 0.9675598 to 0.9675705 | 1.867 to 2.777 | 1.928 to 2.838 | 0.968 to 0.968 | yes | yes |
| full_bcs_27_132 | 100 µs paused startup | 0.96641 to 0.96914 | 0.446 to 1.673 | 0.458 to 1.685 | 0.975 to 0.987 | yes | n/a |
| full_bcs_27_132 | 10 µs paused startup | 0.96641 to 0.96914 | 1.058 to 1.181 | 1.070 to 1.193 | 1.098 to 1.110 | yes | yes |
| full_bcs_125_108 | 12 V/s startup | 0.91719 to 0.91992 | -232.092 to 15.773 | -231.686 to 16.179 | 0.917 to 0.917 | yes | no |
| full_bcs_125_108 | return from 0.60 V | n/a | 0.897 to 1.042 | 0.916 to 1.061 | 1.080 to 1.080 | yes | n/a |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 0.832 to 0.976 | 0.851 to 0.996 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | 0.9172302 to 0.9172409 | 1.312 to 2.222 | 1.716 to 2.626 | 0.917 to 0.917 | yes | no |
| full_bcs_125_108 | 100 µs paused startup | 0.91719 to 0.91992 | 0.488 to 1.716 | 0.506 to 1.734 | 0.926 to 0.938 | yes | n/a |
| full_bcs_125_108 | 10 µs paused startup | 0.91719 to 0.91992 | 1.148 to 1.271 | 1.171 to 1.293 | 1.060 to 1.072 | yes | yes |
| full_bcs_125_132 | 12 V/s startup | 0.91719 to 0.91992 | -232.095 to 15.769 | -231.687 to 16.178 | 0.917 to 0.917 | yes | no |
| full_bcs_125_132 | return from 0.60 V | n/a | 0.875 to 1.020 | 0.901 to 1.046 | 1.320 to 1.320 | yes | n/a |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 0.820 to 0.965 | 0.846 to 0.990 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | 0.9172302 to 0.9172409 | 1.312 to 2.222 | 1.716 to 2.626 | 0.917 to 0.917 | yes | no |
| full_bcs_125_132 | 100 µs paused startup | 0.91719 to 0.91992 | 0.488 to 1.716 | 0.506 to 1.734 | 0.926 to 0.938 | yes | n/a |
| full_bcs_125_132 | 10 µs paused startup | 0.91719 to 0.91992 | 1.148 to 1.271 | 1.171 to 1.293 | 1.060 to 1.072 | yes | yes |
| full_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -144.207 to 103.658 | -143.892 to 103.973 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_108 | return from 0.60 V | n/a | 1.073 to 1.218 | 1.090 to 1.235 | 1.080 to 1.080 | yes | n/a |
| full_wcs_m40_108 | return from trip − 50 mV | n/a | 1.030 to 1.175 | 1.047 to 1.192 | 1.080 to 1.080 | yes | yes |
| full_wcs_m40_108 | 12 V/s recovery from 0.4 V | 0.9867325 to 0.9867432 | 3.002 to 3.912 | 3.022 to 3.932 | 0.987 to 0.987 | yes | yes |
| full_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 0.806 to 2.034 | 0.825 to 2.053 | 0.998 to 1.010 | yes | n/a |
| full_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 1.550 to 1.673 | 1.567 to 1.690 | 1.080 to 1.080 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_res_wcs_m40_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0820162, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_ss_27_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0568635, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_ss_m40_132`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0571212, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`
- `full_wcs_m40_108`: 2 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0570879, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.5e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-27-return-ss-res-wcs-bcs-wcs/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-27-return-ss-res-wcs-bcs-wcs/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
