# Record 2026-12-26-remaining-corners-and-nohys: por_reset reset-path characterization

> **PARTIAL RECORD: 96 of 165 units have results.**

Twelve fleet jobs on 4xlarge Spot instances (pool of 8) carry the 96 units this record adds. Every other unit of the grid is in an earlier record ([first fleet slices](2026-12-26-first-fleet-slices.md), [retry ladder and `res_wcs`](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [local TT](2026-12-26-shared-crossing-tt.md)), so across the records all 165 units now have a verified result; `full_ss_m40_132` still has no bisected rising trip. The decks are the ones `run.py` generates at this revision (retry ladder included); `record` refuses any other.

- `full/00` and `full/01` (`fs`, `hbt_wcs`) were launched by the previous pass's `run.py submit`. Its client processes ended before the jobs did, so both were collected again here by job id (`klt sim --attach`). That pass's `tt`, `ff` and `hbt_bcs` slices were refused with `batch_no_capacity` after 8 launch attempts each (archived as `full/90` to `full/92`), and its `bcs` and `wcs` slices never launched: their pending jobs were cancelled to release their launch reservations.
- The other ten jobs were submitted one slice at a time with `klt sim --submit-only --wait-for-capacity 600`, so each job id was on disk before any unit came back, and attached the same way. `full/04` (`ff`) was admitted on its second submit. A collection helper of this pass then cancelled that job by mistake (`klt-sim-69be3c3dd2c4`); the instance had already finished and its report is complete. Before that was known the corner had been submitted again as `full/07`, which reproduced every measurement of `full/04`; both reports are archived. The `nohys/03` job was likewise admitted on its second submit, after a first that waited 600 s and was refused.

- `full/90` submission: batch_no_capacity (8 launch attempts). Diagnostic in `2026-12-26-remaining-corners-and-nohys/full-90-stderr.log.gz`.
- `full/91` submission: batch_no_capacity (8 launch attempts). Diagnostic in `2026-12-26-remaining-corners-and-nohys/full-91-stderr.log.gz`.
- `full/92` submission: batch_no_capacity (8 launch attempts). Diagnostic in `2026-12-26-remaining-corners-and-nohys/full-92-stderr.log.gz`.

Characterization against proposed spec rows 2–4. Schematic devices, ideal reference, no mismatch or layout parasitics.

- DUT `design/por_reset.spice`, SHA-256 `42fd530392cc948a995b962af1ef83a02b8caa8070347846b78078730808f59a`.
- Ideal reference 0.75 V, starts at 0 s and rises over 1 µs. The comparator bias comes from the DUT.
- Each transient starts discharged (`uic`). The standard pin load is 10 pF to ground and 100 kΩ to the ideal supply. The no-pull-up bench retains the capacitor.
- Campaign grid: nine §4 corners plus bcs/wcs, −40/27/125 °C and 1.08/1.20/1.32 V. Negative controls use 1.20 V. Tables list the units with verified output.
- ngspice via `klt sim`: full (batch), nohys (batch)
- Job `full/00`: klt-sim-d782c7b449c4, m6i.4xlarge, pool of 8, 359 s.
- Job `full/01`: klt-sim-f88146e29e2e, m6i.4xlarge, pool of 8, 361 s.
- Job `full/02`: klt-sim-3916459a3737, m6i.4xlarge, pool of 8, 375 s.
- Job `full/03`: klt-sim-5ec791bd9172, m6i.4xlarge, pool of 8, 360 s.
- Job `full/04`: klt-sim-69be3c3dd2c4, m6i.4xlarge, pool of 8, 360 s.
- Job `full/05`: klt-sim-2a708429b663, c6i.4xlarge, pool of 8, 361 s.
- Job `full/06`: klt-sim-3dc851931c3a, c7i.4xlarge, pool of 8, 309 s.
- Job `full/07`: klt-sim-026c499417ee, m6i.4xlarge, pool of 8, 399 s.
- Job `nohys/00`: klt-sim-7001b207d74b, m6i.4xlarge, pool of 8, 25 s.
- Job `nohys/01`: klt-sim-38869e2df25c, c7i.4xlarge, pool of 8, 33 s.
- Job `nohys/02`: klt-sim-d9f98048baab, m6i.4xlarge, pool of 8, 25 s.
- Job `nohys/03`: klt-sim-4a01ca1106a3, c7i.4xlarge, pool of 8, 20 s.

## Campaign coverage

Every unit of the 165 now has a passing report entry in a committed record.
The fleet columns count distinct units across the
[first fleet record](2026-12-26-first-fleet-slices.md), the
[retry-ladder record](2026-12-26-retry-ladder-rerun-and-res-wcs.md) and this
one; the [local TT record](2026-12-26-shared-crossing-tt.md) adds none that
the fleet lacks, since every unit it measured is also in a fleet record.

| Variant | Verified fleet results | Without a fleet result | Verified results across all records | Without a verified result |
|---|---:|---:|---:|---:|
| `full` | 99 | 0 | 99 | 0 |
| `nocap` | 33 | 0 | 33 | 0 |
| `nohys` | 33 | 0 | 33 | 0 |
| Total | 165 | 0 | 165 | 0 |

A passing entry is not a complete measurement. `full_ss_m40_132` (retry-ladder
record) has no bisected rising trip: no rung of the ladder completed its
1.30 V search endpoint. In this record the four units `full_ff_125_108`,
`full_ff_125_120`, `full_ff_125_132` and `full_bcs_125_120` have no falling
decision, because the comparator crossed half-rail 6, 10, 6 and 4 times on
the downward sweep instead of once, so their paired hysteresis and the faults
and releases that need the falling decision are `n/a`. The 12 V/s return from 0.4 V is traced at a
largest step of 198.020 ns in every unit, coarser than the 10 ns of section 3,
so its 4d result counts no pass here. Issue #53 resolved that return at TT,
27 °C and 1.20 V only ([record](2026-12-26-fine-return-tt.md)); the decks this
record ran predate it, and the fine return at every other point stays open
under issue #25.

## Measurement criteria

- Trips use a 12 V/s ramp. The low endpoint must stay below half-rail and the high endpoint must reach half-rail by the 1 ms hold check before eight bisections. A completed hold with the wrong pin state counts outside even when there is no numerical trip. The falling decision is the comparator crossing half its instantaneous rail on the downward sweep from release. It qualifies only when both comparator and pin start low at 0.4 V, are high at the top, end low after the 2 ms bottom hold and cross half-rail exactly twice over the cycle.
- The rising trip, the paired difference and the 5 mV control are scored on the whole bisection bracket (the difference also carries ±0.12 mV for the sweep's time step). An interval that straddles a limit is inconclusive.
- 4a uses the minimum loaded pin margin above half-rail during the 1 µs dip to 0.60 V and the next 10 µs after recovery. Dip edges are 100 ns (10–90%).
- 4b uses 3 µs holds at 0.60 V and the measured falling trip minus 50 mV. A missing or ineligible falling decision disables the latter fault. The delay starts on entry to overdrive. The pin must reach 0.20 V by the deadline and remain at or below 0.20 V from the first assertion to the recovery edge.
- 4c uses the maximum pin voltage throughout each 100 µs cold pause at 0.4 V, and from the 4b deadline to the end of the 100 µs step hold. The step must also stay at or below 0.20 V from its first assertion to the recovery. Each 0.4 V hold counts within only with a largest time step of at most 10 ns. The fourth dip uses that limit from 100 ns before the fall to the end of the hold. Its smooth 12 V/s return is traced at 200 ns, coarser than the section 3 limit of 10 ns. Section 3 coverage of the slow return is outstanding under issue #25: its 4d result is never counted within. Observed misses count, and excursions shorter than the step can go undetected.
- The no-pull-up bench counts both the startup and the recovery: within if the pin is half-rail or more 1 ms after the supply edge starts, outside if it is below half-rail 1 ms after the edge ends.
- 4d requires leaving valid low at least 1 µs after the rising crossing and reaching half-rail within 1 ms. The paused startups each have a separate bracket at their own ramp rate and pause. Dip recoveries lack a matching bracket, so the start and end of the recovery edge bound their crossing. A timing interval that straddles a boundary is inconclusive. Both events share one crossing, so a pin that takes more than 1 ms less 1 µs from leaving 0.20 V to half-rail is outside. A pin that reaches half-rail with VDD below 0.92 V is outside whatever the trip uncertainty. Reaching half-rail more than 1 ms after VDD reaches 1.06 V also misses the independent row 2 deadline.
- The nocap control removes CF. A negative 4a margin from a released state shows a false assertion. The nohys control bypasses RB2 permanently; compare its paired difference with the 5 mV resolution.
- An analysis ngspice aborts is retried on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and the default tolerance is restored afterwards. Each retry that reached its stop time is counted under the unit below.

## Counts against the proposed targets

| Proposed target | Within | Outside | Inconclusive or inapplicable | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 54 | 9 | 0 | 36 |
| Rising trip, 100 µs paused startup | 54 | 9 | 0 | 36 |
| Rising trip, 10 µs paused startup | 54 | 9 | 0 | 36 |
| Row 3, one release and one assertion on the quasi-static sweep | 59 | 4 | 0 | 36 |
| Paired hysteresis, 50 to 150 mV | 54 | 5 | 4 | 36 |
| 4a, high through the 1 µs dip and 10 µs recovery | 43 | 20 | 0 | 36 |
| 4b, 3 µs fault at 0.60 V | 50 | 9 | 4 | 36 |
| 4b, 3 µs fault at falling trip − 50 mV | 59 | 0 | 4 | 36 |
| 4c, step to 0.4 V | 3 | 56 | 4 | 36 |
| 4c, cold 100 µs ramp | 63 | 0 | 0 | 36 |
| 4c, cold 10 µs ramp | 60 | 3 | 0 | 36 |
| Released high without pull-up | 63 | 0 | 0 | 36 |
| 4d, 12 V/s startup | 0 | 9 | 54 | 36 |
| 4d, return from 0.60 V | 1 | 9 | 53 | 36 |
| 4d, return from trip − 50 mV | 3 | 19 | 41 | 36 |
| 4d, 12 V/s recovery from 0.4 V | 0 | 9 | 54 | 36 |
| 4d, 100 µs paused startup | 6 | 3 | 54 | 36 |
| 4d, 10 µs paused startup | 63 | 0 | 0 | 36 |

## Paired trips

| Unit | Rising bracket (V) | Rising midpoint (V) | Falling decision (V) | Rising − falling (mV) | nohys within 5 mV | VDD at pin assertion (V) | Released current (µA) | Pin at low / high search hold (V) | Comparator / pin transitions | Within row 3 transition count |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| full_tt_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89428 | 89.90 | n/a | 0.894 | 5.469 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 7.192 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 5.543 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 7.180 | 0.000 / 1.300 | 2 / 2 | yes |
| full_tt_125_108 | 0.94727 to 0.95000 | 0.94863 | 0.89176 | 56.87 | n/a | 0.892 | 6.891 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.89173 | 56.90 | n/a | 0.892 | 7.721 | 0.000 / 1.299 | 2 / 2 | yes |
| full_tt_125_132 | 0.94727 to 0.95000 | 0.94863 | 0.89176 | 56.87 | n/a | 0.892 | 8.567 | 0.000 / 1.299 | 2 / 2 | yes |
| full_ff_m40_108 | 0.98008 to 0.98281 | 0.98145 | 0.88040 | 101.05 | n/a | 0.880 | 5.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.88040 | 101.05 | n/a | 0.880 | 6.533 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_m40_132 | 0.98008 to 0.98281 | 0.98145 | 0.88041 | 101.04 | n/a | 0.880 | 7.404 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_108 | 0.96367 to 0.96641 | 0.96504 | 0.86236 | 102.68 | n/a | 0.862 | 5.868 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_120 | 0.96367 to 0.96641 | 0.96504 | 0.86229 | 102.75 | n/a | 0.862 | 6.688 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_27_132 | 0.96367 to 0.96641 | 0.96504 | 0.86236 | 102.68 | n/a | 0.862 | 7.525 | 0.000 / 1.300 | 2 / 2 | yes |
| full_ff_125_108 | 0.90898 to 0.91172 | 0.91035 | n/a | n/a | n/a | 0.910 | 10.283 | 0.000 / 1.298 | 6 / 2 | no |
| full_ff_125_120 | 0.90898 to 0.91172 | 0.91035 | n/a | n/a | n/a | 0.910 | 11.321 | 0.000 / 1.298 | 10 / 2 | no |
| full_ff_125_132 | 0.90898 to 0.91172 | 0.91035 | n/a | n/a | n/a | 0.910 | 12.373 | 0.000 / 1.298 | 6 / 2 | no |
| full_fs_m40_108 | 0.98008 to 0.98281 | 0.98145 | 0.87347 | 107.98 | n/a | 0.873 | 5.569 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.87349 | 107.95 | n/a | 0.873 | 6.423 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_m40_132 | 0.98008 to 0.98281 | 0.98145 | 0.87354 | 107.91 | n/a | 0.874 | 7.293 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_108 | 0.95820 to 0.96094 | 0.95957 | 0.83131 | 128.26 | n/a | 0.831 | 5.678 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_120 | 0.95820 to 0.96094 | 0.95957 | 0.83131 | 128.26 | n/a | 0.831 | 6.491 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_27_132 | 0.95820 to 0.96094 | 0.95957 | 0.83140 | 128.17 | n/a | 0.831 | 7.320 | 0.000 / 1.300 | 2 / 2 | yes |
| full_fs_125_108 | 0.87344 to 0.87617 | 0.87480 | 0.86697 | 7.83 | n/a | 0.867 | 8.090 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_125_120 | 0.87344 to 0.87617 | 0.87480 | 0.86695 | 7.86 | n/a | 0.867 | 8.989 | 0.000 / 1.299 | 2 / 2 | yes |
| full_fs_125_132 | 0.87344 to 0.87617 | 0.87480 | 0.86699 | 7.82 | n/a | 0.867 | 9.903 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89428 | 89.90 | n/a | 0.894 | 5.469 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 7.192 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 5.543 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 7.180 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_bcs_125_108 | 0.94727 to 0.95000 | 0.94863 | 0.89176 | 56.87 | n/a | 0.892 | 6.891 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.89173 | 56.90 | n/a | 0.892 | 7.721 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_bcs_125_132 | 0.94727 to 0.95000 | 0.94863 | 0.89176 | 56.87 | n/a | 0.892 | 8.567 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_m40_108 | 0.98281 to 0.98555 | 0.98418 | 0.89428 | 89.90 | n/a | 0.894 | 5.469 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 6.323 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_m40_132 | 0.98281 to 0.98555 | 0.98418 | 0.89430 | 89.88 | n/a | 0.894 | 7.192 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_108 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 5.543 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.88012 | 98.59 | n/a | 0.880 | 6.353 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_27_132 | 0.97734 to 0.98008 | 0.97871 | 0.88013 | 98.58 | n/a | 0.880 | 7.180 | 0.000 / 1.300 | 2 / 2 | yes |
| full_hbt_wcs_125_108 | 0.94727 to 0.95000 | 0.94863 | 0.89176 | 56.87 | n/a | 0.892 | 6.891 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.89173 | 56.90 | n/a | 0.892 | 7.721 | 0.000 / 1.299 | 2 / 2 | yes |
| full_hbt_wcs_125_132 | 0.94727 to 0.95000 | 0.94863 | 0.89176 | 56.87 | n/a | 0.892 | 8.567 | 0.000 / 1.299 | 2 / 2 | yes |
| full_bcs_m40_108 | 0.98008 to 0.98281 | 0.98145 | 0.88183 | 99.61 | n/a | 0.882 | 6.236 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.88184 | 99.60 | n/a | 0.882 | 7.174 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_m40_132 | 0.98008 to 0.98281 | 0.98145 | 0.88184 | 99.60 | n/a | 0.882 | 8.129 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_108 | 0.96641 to 0.96914 | 0.96777 | 0.86524 | 102.53 | n/a | 0.865 | 6.425 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_120 | 0.96641 to 0.96914 | 0.96777 | 0.86513 | 102.65 | n/a | 0.865 | 7.324 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_27_132 | 0.96641 to 0.96914 | 0.96777 | 0.86524 | 102.53 | n/a | 0.865 | 8.240 | 0.000 / 1.300 | 2 / 2 | yes |
| full_bcs_125_108 | 0.91719 to 0.91992 | 0.91855 | 0.91662 | 1.94 | n/a | 0.917 | 10.842 | 0.000 / 1.298 | 2 / 2 | yes |
| full_bcs_125_120 | 0.91719 to 0.91992 | 0.91855 | n/a | n/a | n/a | 0.917 | 11.952 | 0.000 / 1.298 | 4 / 2 | no |
| full_bcs_125_132 | 0.91719 to 0.91992 | 0.91855 | 0.91661 | 1.94 | n/a | 0.917 | 13.078 | 0.000 / 1.298 | 2 / 2 | yes |
| full_wcs_m40_108 | 0.98555 to 0.98828 | 0.98691 | 0.89906 | 87.85 | n/a | 0.899 | 4.822 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.89907 | 87.84 | n/a | 0.899 | 5.607 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_m40_132 | 0.98555 to 0.98828 | 0.98691 | 0.89907 | 87.85 | n/a | 0.899 | 6.406 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_108 | 0.98281 to 0.98555 | 0.98418 | 0.89310 | 91.08 | n/a | 0.893 | 4.870 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.89297 | 91.21 | n/a | 0.893 | 5.612 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_27_132 | 0.98281 to 0.98555 | 0.98418 | 0.89310 | 91.08 | n/a | 0.893 | 6.370 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_108 | 0.96641 to 0.96914 | 0.96777 | 0.87964 | 88.13 | n/a | 0.880 | 5.207 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_120 | 0.96641 to 0.96914 | 0.96777 | 0.87964 | 88.13 | n/a | 0.880 | 5.907 | 0.000 / 1.300 | 2 / 2 | yes |
| full_wcs_125_132 | 0.96641 to 0.96914 | 0.96777 | 0.87964 | 88.13 | n/a | 0.880 | 6.624 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.98472 | -0.54 | yes | 0.985 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.97899 | -0.28 | yes | 0.979 | 6.726 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_tt_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.94940 | -0.76 | yes | 0.949 | 8.093 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_ss_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98712 | -0.21 | yes | 0.987 | 6.455 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ss_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.98448 | -0.30 | yes | 0.984 | 6.474 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ss_125_120 | 0.96914 to 0.97188 | 0.97051 | 0.97012 | 0.39 | yes | 0.970 | 6.780 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.98088 | 0.56 | yes | 0.981 | 6.891 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_27_120 | 0.96367 to 0.96641 | 0.96504 | 0.96629 | -1.25 | yes | 0.966 | 7.060 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_ff_125_120 | 0.90898 to 0.91172 | 0.91035 | 0.91044 | -0.09 | yes | 0.910 | 11.651 | 0.000 / 1.298 | 2 / 2 | yes |
| nohys_sf_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.98496 | -0.78 | yes | 0.985 | 6.570 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_sf_27_120 | 0.98008 to 0.98281 | 0.98145 | 0.98238 | -0.93 | yes | 0.982 | 6.597 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_sf_125_120 | 0.96914 to 0.97188 | 0.97051 | 0.97139 | -0.88 | yes | 0.971 | 7.255 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.98170 | -0.25 | yes | 0.982 | 6.781 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_27_120 | 0.95820 to 0.96094 | 0.95957 | 0.96067 | -1.10 | yes | 0.961 | 6.865 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_fs_125_120 | 0.87344 to 0.87617 | 0.87480 | 0.87418 | 0.63 | yes | 0.874 | 9.347 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_res_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.98485 | -0.67 | yes | 0.985 | 7.343 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.97957 | -0.86 | yes | 0.980 | 7.387 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_bcs_125_120 | 0.95000 to 0.95273 | 0.95137 | 0.95232 | -0.95 | yes | 0.952 | 8.751 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_res_wcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.98458 | -0.40 | yes | 0.985 | 6.130 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.97844 | 0.27 | yes | 0.978 | 6.179 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_res_wcs_125_120 | 0.94453 to 0.94727 | 0.94590 | 0.94651 | -0.61 | yes | 0.946 | 7.549 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_hbt_bcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.98472 | -0.54 | yes | 0.985 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.97899 | -0.28 | yes | 0.979 | 6.726 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_bcs_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.94940 | -0.76 | yes | 0.949 | 8.093 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_hbt_wcs_m40_120 | 0.98281 to 0.98555 | 0.98418 | 0.98472 | -0.54 | yes | 0.985 | 6.679 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_27_120 | 0.97734 to 0.98008 | 0.97871 | 0.97899 | -0.28 | yes | 0.979 | 6.726 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_hbt_wcs_125_120 | 0.94727 to 0.95000 | 0.94863 | 0.94940 | -0.76 | yes | 0.949 | 8.093 | 0.000 / 1.299 | 2 / 2 | yes |
| nohys_bcs_m40_120 | 0.98008 to 0.98281 | 0.98145 | 0.98121 | 0.24 | yes | 0.981 | 7.577 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_bcs_27_120 | 0.96641 to 0.96914 | 0.96777 | 0.96774 | 0.03 | yes | 0.968 | 7.743 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_bcs_125_120 | 0.91719 to 0.91992 | 0.91855 | 0.91743 | 1.12 | yes | 0.917 | 12.329 | 0.000 / 1.298 | 2 / 2 | yes |
| nohys_wcs_m40_120 | 0.98555 to 0.98828 | 0.98691 | 0.98700 | -0.08 | yes | 0.987 | 5.925 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_wcs_27_120 | 0.98281 to 0.98555 | 0.98418 | 0.98424 | -0.06 | yes | 0.984 | 5.946 | 0.000 / 1.300 | 2 / 2 | yes |
| nohys_wcs_125_120 | 0.96641 to 0.96914 | 0.96777 | 0.96885 | -1.07 | yes | 0.969 | 6.254 | 0.000 / 1.300 | 2 / 2 | yes |

## 1 µs dip and recovery

| Unit | Min pin (V) | Min comparator output during dip (V) | Min pin − VDD/2 through recovery (V) | Held high |
|---|---:|---:|---:|---|
| full_tt_m40_108 | 0.00016 | 0.00214 | -0.540 | no |
| full_tt_m40_120 | 0.20966 | 0.00210 | -0.390 | no |
| full_tt_m40_132 | 0.60000 | 0.00188 | 0.289 | yes |
| full_tt_27_108 | 0.08196 | 0.00291 | -0.458 | no |
| full_tt_27_120 | 0.59997 | 0.00293 | 0.290 | yes |
| full_tt_27_132 | 0.59997 | 0.00300 | 0.288 | yes |
| full_tt_125_108 | 0.59876 | 0.00452 | 0.097 | yes |
| full_tt_125_120 | 0.59876 | 0.00476 | 0.285 | yes |
| full_tt_125_132 | 0.59876 | 0.00508 | 0.287 | yes |
| full_ff_m40_108 | 0.00609 | 0.00207 | -0.534 | no |
| full_ff_m40_120 | 0.60000 | 0.00201 | 0.293 | yes |
| full_ff_m40_132 | 0.60000 | 0.00200 | 0.291 | yes |
| full_ff_27_108 | 0.59989 | 0.00285 | 0.294 | yes |
| full_ff_27_120 | 0.59989 | 0.00295 | 0.292 | yes |
| full_ff_27_132 | 0.59989 | 0.00319 | 0.290 | yes |
| full_ff_125_108 | 0.53712 | 0.00450 | -0.003 | no |
| full_ff_125_120 | 0.59645 | 0.00480 | 0.070 | yes |
| full_ff_125_132 | 0.59645 | 0.00511 | 0.054 | yes |
| full_fs_m40_108 | 0.60000 | 0.00209 | 0.291 | yes |
| full_fs_m40_120 | 0.60000 | 0.00198 | 0.289 | yes |
| full_fs_m40_132 | 0.60000 | 0.00188 | 0.287 | yes |
| full_fs_27_108 | 0.59993 | 0.00287 | 0.291 | yes |
| full_fs_27_120 | 0.59993 | 0.00285 | 0.289 | yes |
| full_fs_27_132 | 0.59993 | 0.00303 | 0.287 | yes |
| full_fs_125_108 | 0.59738 | 0.00460 | 0.288 | yes |
| full_fs_125_120 | 0.59738 | 0.00488 | 0.286 | yes |
| full_fs_125_132 | 0.59738 | 0.00518 | 0.284 | yes |
| full_hbt_bcs_m40_108 | 0.00016 | 0.00214 | -0.540 | no |
| full_hbt_bcs_m40_120 | 0.20966 | 0.00210 | -0.390 | no |
| full_hbt_bcs_m40_132 | 0.60000 | 0.00188 | 0.289 | yes |
| full_hbt_bcs_27_108 | 0.08196 | 0.00291 | -0.458 | no |
| full_hbt_bcs_27_120 | 0.59997 | 0.00293 | 0.290 | yes |
| full_hbt_bcs_27_132 | 0.59997 | 0.00300 | 0.288 | yes |
| full_hbt_bcs_125_108 | 0.59876 | 0.00452 | 0.097 | yes |
| full_hbt_bcs_125_120 | 0.59876 | 0.00476 | 0.285 | yes |
| full_hbt_bcs_125_132 | 0.59876 | 0.00508 | 0.287 | yes |
| full_hbt_wcs_m40_108 | 0.00016 | 0.00214 | -0.540 | no |
| full_hbt_wcs_m40_120 | 0.20966 | 0.00210 | -0.390 | no |
| full_hbt_wcs_m40_132 | 0.60000 | 0.00188 | 0.289 | yes |
| full_hbt_wcs_27_108 | 0.08196 | 0.00291 | -0.458 | no |
| full_hbt_wcs_27_120 | 0.59997 | 0.00293 | 0.290 | yes |
| full_hbt_wcs_27_132 | 0.59997 | 0.00300 | 0.288 | yes |
| full_hbt_wcs_125_108 | 0.59876 | 0.00452 | 0.097 | yes |
| full_hbt_wcs_125_120 | 0.59876 | 0.00476 | 0.285 | yes |
| full_hbt_wcs_125_132 | 0.59876 | 0.00508 | 0.287 | yes |
| full_bcs_m40_108 | 0.00006 | 0.00198 | -0.540 | no |
| full_bcs_m40_120 | 0.00006 | 0.00170 | -0.600 | no |
| full_bcs_m40_132 | 0.00007 | 0.00190 | -0.660 | no |
| full_bcs_27_108 | 0.00008 | 0.00271 | -0.540 | no |
| full_bcs_27_120 | 0.00008 | 0.00280 | -0.600 | no |
| full_bcs_27_132 | 0.00008 | 0.00299 | -0.660 | no |
| full_bcs_125_108 | 0.00010 | 0.00436 | -0.540 | no |
| full_bcs_125_120 | 0.00011 | 0.00468 | -0.600 | no |
| full_bcs_125_132 | 0.00011 | 0.00499 | -0.660 | no |
| full_wcs_m40_108 | 0.60000 | 0.00236 | 0.290 | yes |
| full_wcs_m40_120 | 0.60000 | 0.00232 | 0.287 | yes |
| full_wcs_m40_132 | 0.60000 | 0.00202 | 0.285 | yes |
| full_wcs_27_108 | 0.60000 | 0.00317 | 0.290 | yes |
| full_wcs_27_120 | 0.60000 | 0.00315 | 0.287 | yes |
| full_wcs_27_132 | 0.60000 | 0.00302 | 0.285 | yes |
| full_wcs_125_108 | 0.59972 | 0.00479 | 0.290 | yes |
| full_wcs_125_120 | 0.59972 | 0.00486 | 0.287 | yes |
| full_wcs_125_132 | 0.59972 | 0.00517 | 0.285 | yes |

## Largest step in each dip window (ns)

| Unit | 1 µs dip | 0.60 V fault | Trip − 50 mV fault | 0.4 V step and hold | 12 V/s return |
|---|---:|---:|---:|---:|---:|
| full_tt_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_tt_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_ff_125_108 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| full_ff_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| full_ff_125_132 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| full_fs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_fs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_hbt_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_bcs_125_120 | 9.901 | 9.901 | n/a | 9.901 | 198.020 |
| full_bcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_m40_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_m40_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_m40_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_27_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_27_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_27_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_125_108 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_125_120 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |
| full_wcs_125_132 | 9.901 | 9.901 | 9.901 | 9.901 | 198.020 |

## 3 µs faults

| Unit | Fault | Measured bottom (V) | Min pin (V) | Assertion from start of fall (µs) | Assertion from overdrive entry (µs) | Rose above 0.20 V again, from start of fall (µs) | Within 4b |
|---|---|---:|---:|---:|---:|---:|---|
| full_tt_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.716 | 2.654 | no | yes |
| full_tt_m40_108 | trip − 50 mV | 0.84428 | 0.00007 | 1.784 | 1.659 | no | yes |
| full_tt_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.892 | 2.818 | no | yes |
| full_tt_m40_120 | trip − 50 mV | 0.84430 | 0.00007 | 1.960 | 1.835 | no | yes |
| full_tt_m40_132 | 0.60 V | 0.60000 | 0.00038 | 3.048 | 2.965 | no | yes |
| full_tt_m40_132 | trip − 50 mV | 0.84430 | 0.00007 | 2.116 | 1.991 | no | yes |
| full_tt_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.550 | 2.485 | no | yes |
| full_tt_27_108 | trip − 50 mV | 0.83013 | 0.00008 | 1.856 | 1.731 | no | yes |
| full_tt_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.725 | 2.648 | no | yes |
| full_tt_27_120 | trip − 50 mV | 0.83012 | 0.00008 | 2.034 | 1.909 | no | yes |
| full_tt_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.881 | 2.796 | no | yes |
| full_tt_27_132 | trip − 50 mV | 0.83013 | 0.00008 | 2.192 | 2.067 | no | yes |
| full_tt_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.499 | 2.437 | no | yes |
| full_tt_125_108 | trip − 50 mV | 0.84176 | 0.00010 | 1.921 | 1.796 | no | yes |
| full_tt_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.678 | 2.603 | no | yes |
| full_tt_125_120 | trip − 50 mV | 0.84173 | 0.00010 | 2.097 | 1.972 | no | yes |
| full_tt_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.838 | 2.755 | no | yes |
| full_tt_125_132 | trip − 50 mV | 0.84176 | 0.00010 | 2.252 | 2.127 | no | yes |
| full_ff_m40_108 | 0.60 V | 0.60000 | 0.00010 | 2.487 | 2.422 | no | yes |
| full_ff_m40_108 | trip − 50 mV | 0.83040 | 0.00007 | 1.813 | 1.688 | no | yes |
| full_ff_m40_120 | 0.60 V | 0.60000 | 0.00010 | 2.658 | 2.581 | no | yes |
| full_ff_m40_120 | trip − 50 mV | 0.83040 | 0.00007 | 1.989 | 1.864 | no | yes |
| full_ff_m40_132 | 0.60 V | 0.60000 | 0.00010 | 2.812 | 2.727 | no | yes |
| full_ff_m40_132 | trip − 50 mV | 0.83041 | 0.00007 | 2.145 | 2.020 | no | yes |
| full_ff_27_108 | 0.60 V | 0.60000 | 0.00010 | 2.468 | 2.398 | no | yes |
| full_ff_27_108 | trip − 50 mV | 0.81236 | 0.00008 | 1.941 | 1.816 | no | yes |
| full_ff_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.642 | 2.561 | no | yes |
| full_ff_27_120 | trip − 50 mV | 0.81229 | 0.00008 | 2.115 | 1.990 | no | yes |
| full_ff_27_132 | 0.60 V | 0.60000 | 0.00010 | 2.798 | 2.710 | no | yes |
| full_ff_27_132 | trip − 50 mV | 0.81236 | 0.00008 | 2.267 | 2.142 | no | yes |
| full_ff_125_108 | 0.60 V | 0.60000 | 0.00012 | 2.463 | n/a | no | n/a |
| full_ff_125_108 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_120 | 0.60 V | 0.60000 | 0.00012 | 2.640 | n/a | no | n/a |
| full_ff_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_132 | 0.60 V | 0.60000 | 0.00012 | 2.798 | n/a | no | n/a |
| full_ff_125_132 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_fs_m40_108 | 0.60 V | 0.60000 | 0.00012 | 2.877 | 2.811 | no | yes |
| full_fs_m40_108 | trip − 50 mV | 0.82347 | 0.00007 | 1.961 | 1.836 | no | yes |
| full_fs_m40_120 | 0.60 V | 0.60000 | 0.00063 | 3.053 | 2.974 | no | yes |
| full_fs_m40_120 | trip − 50 mV | 0.82349 | 0.00007 | 2.136 | 2.011 | no | yes |
| full_fs_m40_132 | 0.60 V | 0.60000 | 0.54187 | n/a | n/a | n/a | no |
| full_fs_m40_132 | trip − 50 mV | 0.82354 | 0.00007 | 2.292 | 2.167 | no | yes |
| full_fs_27_108 | 0.60 V | 0.60000 | 0.00011 | 2.712 | 2.634 | no | yes |
| full_fs_27_108 | trip − 50 mV | 0.78131 | 0.00008 | 2.136 | 2.011 | no | yes |
| full_fs_27_120 | 0.60 V | 0.60000 | 0.00011 | 2.885 | 2.798 | no | yes |
| full_fs_27_120 | trip − 50 mV | 0.78131 | 0.00008 | 2.309 | 2.184 | no | yes |
| full_fs_27_132 | 0.60 V | 0.60000 | 0.00029 | 3.040 | 2.947 | no | yes |
| full_fs_27_132 | trip − 50 mV | 0.78140 | 0.00008 | 2.463 | 2.338 | no | yes |
| full_fs_125_108 | 0.60 V | 0.60000 | 0.00013 | 2.683 | 2.614 | no | yes |
| full_fs_125_108 | trip − 50 mV | 0.81697 | 0.00010 | 2.228 | 2.103 | no | yes |
| full_fs_125_120 | 0.60 V | 0.60000 | 0.00013 | 2.860 | 2.780 | no | yes |
| full_fs_125_120 | trip − 50 mV | 0.81695 | 0.00010 | 2.393 | 2.268 | no | yes |
| full_fs_125_132 | 0.60 V | 0.60000 | 0.00020 | 3.018 | 2.931 | no | yes |
| full_fs_125_132 | trip − 50 mV | 0.81699 | 0.00010 | 2.540 | 2.415 | no | yes |
| full_hbt_bcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.716 | 2.654 | no | yes |
| full_hbt_bcs_m40_108 | trip − 50 mV | 0.84428 | 0.00007 | 1.784 | 1.659 | no | yes |
| full_hbt_bcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.892 | 2.818 | no | yes |
| full_hbt_bcs_m40_120 | trip − 50 mV | 0.84430 | 0.00007 | 1.960 | 1.835 | no | yes |
| full_hbt_bcs_m40_132 | 0.60 V | 0.60000 | 0.00038 | 3.048 | 2.965 | no | yes |
| full_hbt_bcs_m40_132 | trip − 50 mV | 0.84430 | 0.00007 | 2.116 | 1.991 | no | yes |
| full_hbt_bcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.550 | 2.485 | no | yes |
| full_hbt_bcs_27_108 | trip − 50 mV | 0.83013 | 0.00008 | 1.856 | 1.731 | no | yes |
| full_hbt_bcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.725 | 2.648 | no | yes |
| full_hbt_bcs_27_120 | trip − 50 mV | 0.83012 | 0.00008 | 2.034 | 1.909 | no | yes |
| full_hbt_bcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.881 | 2.796 | no | yes |
| full_hbt_bcs_27_132 | trip − 50 mV | 0.83013 | 0.00008 | 2.192 | 2.067 | no | yes |
| full_hbt_bcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.499 | 2.437 | no | yes |
| full_hbt_bcs_125_108 | trip − 50 mV | 0.84176 | 0.00010 | 1.921 | 1.796 | no | yes |
| full_hbt_bcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.678 | 2.603 | no | yes |
| full_hbt_bcs_125_120 | trip − 50 mV | 0.84173 | 0.00010 | 2.097 | 1.972 | no | yes |
| full_hbt_bcs_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.838 | 2.755 | no | yes |
| full_hbt_bcs_125_132 | trip − 50 mV | 0.84176 | 0.00010 | 2.252 | 2.127 | no | yes |
| full_hbt_wcs_m40_108 | 0.60 V | 0.60000 | 0.00013 | 2.716 | 2.654 | no | yes |
| full_hbt_wcs_m40_108 | trip − 50 mV | 0.84428 | 0.00007 | 1.784 | 1.659 | no | yes |
| full_hbt_wcs_m40_120 | 0.60 V | 0.60000 | 0.00013 | 2.892 | 2.818 | no | yes |
| full_hbt_wcs_m40_120 | trip − 50 mV | 0.84430 | 0.00007 | 1.960 | 1.835 | no | yes |
| full_hbt_wcs_m40_132 | 0.60 V | 0.60000 | 0.00038 | 3.048 | 2.965 | no | yes |
| full_hbt_wcs_m40_132 | trip − 50 mV | 0.84430 | 0.00007 | 2.116 | 1.991 | no | yes |
| full_hbt_wcs_27_108 | 0.60 V | 0.60000 | 0.00013 | 2.550 | 2.485 | no | yes |
| full_hbt_wcs_27_108 | trip − 50 mV | 0.83013 | 0.00008 | 1.856 | 1.731 | no | yes |
| full_hbt_wcs_27_120 | 0.60 V | 0.60000 | 0.00013 | 2.725 | 2.648 | no | yes |
| full_hbt_wcs_27_120 | trip − 50 mV | 0.83012 | 0.00008 | 2.034 | 1.909 | no | yes |
| full_hbt_wcs_27_132 | 0.60 V | 0.60000 | 0.00013 | 2.881 | 2.796 | no | yes |
| full_hbt_wcs_27_132 | trip − 50 mV | 0.83013 | 0.00008 | 2.192 | 2.067 | no | yes |
| full_hbt_wcs_125_108 | 0.60 V | 0.60000 | 0.00014 | 2.499 | 2.437 | no | yes |
| full_hbt_wcs_125_108 | trip − 50 mV | 0.84176 | 0.00010 | 1.921 | 1.796 | no | yes |
| full_hbt_wcs_125_120 | 0.60 V | 0.60000 | 0.00014 | 2.678 | 2.603 | no | yes |
| full_hbt_wcs_125_120 | trip − 50 mV | 0.84173 | 0.00010 | 2.097 | 1.972 | no | yes |
| full_hbt_wcs_125_132 | 0.60 V | 0.60000 | 0.00014 | 2.838 | 2.755 | no | yes |
| full_hbt_wcs_125_132 | trip − 50 mV | 0.84176 | 0.00010 | 2.252 | 2.127 | no | yes |
| full_bcs_m40_108 | 0.60 V | 0.60000 | 0.00010 | 2.073 | 2.008 | no | yes |
| full_bcs_m40_108 | trip − 50 mV | 0.83183 | 0.00007 | 1.509 | 1.384 | no | yes |
| full_bcs_m40_120 | 0.60 V | 0.60000 | 0.00010 | 2.213 | 2.137 | no | yes |
| full_bcs_m40_120 | trip − 50 mV | 0.83184 | 0.00007 | 1.653 | 1.528 | no | yes |
| full_bcs_m40_132 | 0.60 V | 0.60000 | 0.00010 | 2.339 | 2.254 | no | yes |
| full_bcs_m40_132 | trip − 50 mV | 0.83184 | 0.00007 | 1.781 | 1.656 | no | yes |
| full_bcs_27_108 | 0.60 V | 0.60000 | 0.00010 | 2.051 | 1.982 | no | yes |
| full_bcs_27_108 | trip − 50 mV | 0.81524 | 0.00008 | 1.611 | 1.486 | no | yes |
| full_bcs_27_120 | 0.60 V | 0.60000 | 0.00010 | 2.192 | 2.112 | no | yes |
| full_bcs_27_120 | trip − 50 mV | 0.81513 | 0.00008 | 1.753 | 1.628 | no | yes |
| full_bcs_27_132 | 0.60 V | 0.60000 | 0.00010 | 2.320 | 2.233 | no | yes |
| full_bcs_27_132 | trip − 50 mV | 0.81524 | 0.00008 | 1.879 | 1.754 | no | yes |
| full_bcs_125_108 | 0.60 V | 0.60000 | 0.00011 | 2.044 | 1.988 | no | yes |
| full_bcs_125_108 | trip − 50 mV | 0.86662 | 0.00009 | 1.559 | 1.434 | no | yes |
| full_bcs_125_120 | 0.60 V | 0.60000 | 0.00011 | 2.189 | n/a | no | n/a |
| full_bcs_125_120 | trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_bcs_125_132 | 0.60 V | 0.60000 | 0.00011 | 2.318 | 2.239 | no | yes |
| full_bcs_125_132 | trip − 50 mV | 0.86661 | 0.00009 | 1.827 | 1.702 | no | yes |
| full_wcs_m40_108 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_108 | trip − 50 mV | 0.84906 | 0.00008 | 2.133 | 2.008 | no | yes |
| full_wcs_m40_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_120 | trip − 50 mV | 0.84907 | 0.00008 | 2.345 | 2.220 | no | yes |
| full_wcs_m40_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_m40_132 | trip − 50 mV | 0.84907 | 0.00008 | 2.532 | 2.407 | no | yes |
| full_wcs_27_108 | 0.60 V | 0.60000 | 0.56381 | n/a | n/a | n/a | no |
| full_wcs_27_108 | trip − 50 mV | 0.84310 | 0.00009 | 2.155 | 2.030 | no | yes |
| full_wcs_27_120 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_27_120 | trip − 50 mV | 0.84297 | 0.00009 | 2.370 | 2.245 | no | yes |
| full_wcs_27_132 | 0.60 V | 0.60000 | 0.60000 | n/a | n/a | n/a | no |
| full_wcs_27_132 | trip − 50 mV | 0.84310 | 0.00009 | 2.559 | 2.434 | no | yes |
| full_wcs_125_108 | 0.60 V | 0.60000 | 0.00023 | 3.004 | 2.939 | no | yes |
| full_wcs_125_108 | trip − 50 mV | 0.82964 | 0.00011 | 2.245 | 2.120 | no | yes |
| full_wcs_125_120 | 0.60 V | 0.60000 | 0.56179 | n/a | n/a | n/a | no |
| full_wcs_125_120 | trip − 50 mV | 0.82964 | 0.00011 | 2.461 | 2.336 | no | yes |
| full_wcs_125_132 | 0.60 V | 0.60000 | 0.59904 | n/a | n/a | n/a | no |
| full_wcs_125_132 | trip − 50 mV | 0.82964 | 0.00011 | 2.653 | 2.528 | no | yes |

## Valid low and released high

| Unit | Cold 100 µs ramp max pin (V) | Cold 10 µs ramp max pin (V) | Step max pin after deadline (V) | Step assertion from overdrive entry (µs) | 10 pF only: released / after 10 µs at 0.60 V / recovered (V) | Largest step in 100 µs / 10 µs / step holds (ns) |
|---|---:|---:|---:|---:|---|---|
| full_tt_m40_108 | 0.00086 | 0.00090 | 0.40029 | 5.352 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.553 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_tt_m40_132 | 0.00086 | 0.00090 | 0.40029 | 5.737 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_tt_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.137 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_tt_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.312 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_tt_27_132 | 0.00047 | 0.00047 | 0.39986 | 4.470 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_tt_125_108 | 0.00028 | 0.00028 | 0.39390 | 3.445 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_tt_125_120 | 0.00028 | 0.00028 | 0.39563 | 3.615 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_tt_125_132 | 0.00028 | 0.00028 | 0.39621 | 3.771 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_108 | 0.00036 | 0.00036 | 0.40004 | 4.168 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_120 | 0.00036 | 0.00036 | 0.40004 | 4.335 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_ff_m40_132 | 0.00036 | 0.00036 | 0.40004 | 4.485 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_ff_27_108 | 0.00025 | 0.00025 | 0.39943 | 3.565 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_ff_27_120 | 0.00025 | 0.00025 | 0.39957 | 3.729 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_ff_27_132 | 0.00025 | 0.00025 | 0.39961 | 3.880 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_ff_125_108 | 0.00019 | 0.00019 | n/a | n/a | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_ff_125_120 | 0.00019 | 0.00019 | n/a | n/a | 1.19794 / 0.00000 / 1.19794 | 4.36 / 3.25 / 9.90 |
| full_ff_125_132 | 0.00019 | 0.00019 | n/a | n/a | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_108 | 0.00053 | 0.00271 | 0.40010 | 5.830 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_120 | 0.00053 | 0.00271 | 0.40010 | 6.014 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_fs_m40_132 | 0.00053 | 0.00271 | 0.40009 | 6.174 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_fs_27_108 | 0.00033 | 0.00034 | 0.39950 | 4.416 | 1.07997 / 0.00000 / 1.07997 | 4.36 / 3.25 / 9.90 |
| full_fs_27_120 | 0.00033 | 0.00034 | 0.39952 | 4.589 | 1.19997 / 0.00000 / 1.19997 | 4.36 / 3.25 / 9.90 |
| full_fs_27_132 | 0.00033 | 0.00034 | 0.39952 | 4.744 | 1.31997 / 0.00000 / 1.31997 | 4.36 / 3.25 / 9.90 |
| full_fs_125_108 | 0.00022 | 0.00023 | 0.38958 | 3.680 | 1.07871 / 0.00000 / 1.07871 | 4.36 / 3.25 / 9.90 |
| full_fs_125_120 | 0.00022 | 0.00023 | 0.39076 | 3.849 | 1.19878 / 0.00000 / 1.19878 | 4.36 / 3.25 / 9.90 |
| full_fs_125_132 | 0.00022 | 0.00023 | 0.39128 | 4.004 | 1.31884 / 0.00000 / 1.31884 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_108 | 0.00086 | 0.00090 | 0.40029 | 5.352 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.553 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_m40_132 | 0.00086 | 0.00090 | 0.40029 | 5.737 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.137 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.312 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_27_132 | 0.00047 | 0.00047 | 0.39986 | 4.470 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_108 | 0.00028 | 0.00028 | 0.39390 | 3.445 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_120 | 0.00028 | 0.00028 | 0.39563 | 3.615 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_bcs_125_132 | 0.00028 | 0.00028 | 0.39621 | 3.771 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_108 | 0.00086 | 0.00090 | 0.40029 | 5.352 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_120 | 0.00086 | 0.00090 | 0.40029 | 5.553 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_m40_132 | 0.00086 | 0.00090 | 0.40029 | 5.737 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_108 | 0.00047 | 0.00047 | 0.39986 | 4.137 | 1.07999 / 0.00000 / 1.07999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_120 | 0.00047 | 0.00047 | 0.39986 | 4.312 | 1.19999 / 0.00000 / 1.19999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_27_132 | 0.00047 | 0.00047 | 0.39986 | 4.470 | 1.31999 / 0.00000 / 1.31999 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_108 | 0.00028 | 0.00028 | 0.39390 | 3.445 | 1.07934 / 0.00000 / 1.07934 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_120 | 0.00028 | 0.00028 | 0.39563 | 3.615 | 1.19937 / 0.00000 / 1.19937 | 4.36 / 3.25 / 9.90 |
| full_hbt_wcs_125_132 | 0.00028 | 0.00028 | 0.39621 | 3.771 | 1.31939 / 0.00000 / 1.31939 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_108 | 0.00036 | 0.00036 | 0.40006 | 3.497 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_120 | 0.00036 | 0.00036 | 0.40006 | 3.634 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_bcs_m40_132 | 0.00036 | 0.00036 | 0.40006 | 3.757 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_108 | 0.00025 | 0.00025 | 0.14591 | 2.976 | 1.07994 / 0.00000 / 1.07994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_120 | 0.00025 | 0.00025 | 0.36098 | 3.110 | 1.19994 / 0.00000 / 1.19994 | 4.36 / 3.25 / 9.90 |
| full_bcs_27_132 | 0.00025 | 0.00025 | 0.39515 | 3.232 | 1.31994 / 0.00000 / 1.31994 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_108 | 0.00019 | 0.00019 | 0.00021 | 2.725 | 1.07786 / 0.00000 / 1.07786 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_120 | 0.00019 | 0.00019 | n/a | n/a | 1.19794 / 0.00000 / 1.19794 | 4.36 / 3.25 / 9.90 |
| full_bcs_125_132 | 0.00019 | 0.00019 | 0.15301 | 2.983 | 1.31800 / 0.00000 / 1.31800 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_108 | 0.00334 | 0.27757 | 0.40047 | 10.416 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_120 | 0.00334 | 0.27757 | 0.40047 | 10.842 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_m40_132 | 0.00334 | 0.27757 | 0.40047 | 11.231 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_108 | 0.00114 | 0.00120 | 0.40006 | 6.183 | 1.08000 / 0.00000 / 1.08000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_120 | 0.00114 | 0.00120 | 0.40006 | 6.459 | 1.20000 / 0.00000 / 1.20000 | 4.36 / 3.25 / 9.90 |
| full_wcs_27_132 | 0.00114 | 0.00120 | 0.40006 | 6.714 | 1.32000 / 0.00000 / 1.32000 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_108 | 0.00048 | 0.00048 | 0.39899 | 4.397 | 1.07987 / 0.00000 / 1.07987 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_120 | 0.00048 | 0.00048 | 0.39901 | 4.612 | 1.19988 / 0.00000 / 1.19988 | 4.36 / 3.25 / 9.90 |
| full_wcs_125_132 | 0.00048 | 0.00048 | 0.39902 | 4.807 | 1.31989 / 0.00000 / 1.31989 | 4.36 / 3.25 / 9.90 |

## Release delay intervals

| Unit | Edge | Rising bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | First high by 1 ms at or above 1.06 V | Within release targets |
|---|---|---|---|---|---|---|---|
| full_tt_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -96.507 to 151.358 | -96.492 to 151.373 | 0.984 to 0.985 | yes | n/a |
| full_tt_m40_108 | return from 0.60 V | n/a | 0.971 to 1.116 | 0.984 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_tt_m40_108 | return from trip − 50 mV | n/a | 0.934 to 1.079 | 0.947 to 1.092 | 1.080 to 1.080 | yes | n/a |
| full_tt_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7957.355 to 48709.708 | -7957.340 to 48709.723 | 0.985 to 0.985 | yes | n/a |
| full_tt_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.268 to 1.390 | 1.281 to 1.404 | 1.080 to 1.080 | yes | yes |
| full_tt_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -96.507 to 151.358 | -96.492 to 151.373 | 0.984 to 0.985 | yes | n/a |
| full_tt_m40_120 | return from 0.60 V | n/a | 0.930 to 1.075 | 0.942 to 1.087 | 1.200 to 1.200 | yes | n/a |
| full_tt_m40_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.046 | 1.200 to 1.200 | yes | n/a |
| full_tt_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17957.355 to 48709.708 | -17957.340 to 48709.723 | 0.985 to 0.985 | yes | n/a |
| full_tt_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_tt_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -97.381 to 150.483 | -97.366 to 150.498 | 0.984 to 0.985 | yes | n/a |
| full_tt_m40_132 | return from 0.60 V | n/a | 0.906 to 1.051 | 0.917 to 1.062 | 1.320 to 1.320 | yes | n/a |
| full_tt_m40_132 | return from trip − 50 mV | n/a | 0.867 to 1.012 | 0.878 to 1.023 | 1.320 to 1.320 | yes | n/a |
| full_tt_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27957.355 to 48709.707 | -27957.341 to 48709.722 | 0.985 to 0.985 | yes | n/a |
| full_tt_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_tt_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_tt_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_108 | return from 0.60 V | n/a | 0.965 to 1.110 | 0.979 to 1.123 | 1.080 to 1.080 | yes | n/a |
| full_tt_27_108 | return from trip − 50 mV | n/a | 0.926 to 1.071 | 0.940 to 1.085 | 1.080 to 1.080 | yes | n/a |
| full_tt_27_108 | 12 V/s recovery from 0.4 V | n/a | -8433.770 to 48233.293 | -8433.745 to 48233.318 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_tt_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.268 to 1.391 | 1.282 to 1.405 | 1.080 to 1.080 | yes | yes |
| full_tt_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_120 | return from 0.60 V | n/a | 0.931 to 1.076 | 0.944 to 1.089 | 1.200 to 1.200 | yes | n/a |
| full_tt_27_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.903 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_tt_27_120 | 12 V/s recovery from 0.4 V | n/a | -18433.768 to 48233.295 | -18433.743 to 48233.320 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_tt_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_tt_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -116.730 to 131.135 | -116.705 to 131.159 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_132 | return from 0.60 V | n/a | 0.913 to 1.058 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_tt_27_132 | return from trip − 50 mV | n/a | 0.871 to 1.016 | 0.884 to 1.028 | 1.320 to 1.320 | yes | n/a |
| full_tt_27_132 | 12 V/s recovery from 0.4 V | n/a | -28433.770 to 48233.292 | -28433.745 to 48233.317 | 0.979 to 0.979 | yes | n/a |
| full_tt_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_tt_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_tt_125_108 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_108 | return from 0.60 V | n/a | 0.996 to 1.141 | 1.013 to 1.158 | 1.080 to 1.080 | yes | n/a |
| full_tt_125_108 | return from trip − 50 mV | n/a | 0.935 to 1.080 | 0.952 to 1.097 | 1.080 to 1.080 | yes | n/a |
| full_tt_125_108 | 12 V/s recovery from 0.4 V | n/a | -10897.248 to 45769.814 | -10897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_108 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_tt_125_108 | 10 µs paused startup | 0.94727 to 0.95000 | 1.365 to 1.488 | 1.382 to 1.505 | 1.080 to 1.080 | yes | yes |
| full_tt_125_120 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_120 | return from 0.60 V | n/a | 0.974 to 1.119 | 0.992 to 1.137 | 1.200 to 1.200 | yes | n/a |
| full_tt_125_120 | return from trip − 50 mV | n/a | 0.913 to 1.057 | 0.931 to 1.075 | 1.200 to 1.200 | yes | n/a |
| full_tt_125_120 | 12 V/s recovery from 0.4 V | n/a | -20897.249 to 45769.814 | -20897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_120 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_tt_125_120 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_tt_125_132 | 12 V/s startup | 0.94727 to 0.95000 | -73.715 to 174.150 | -73.579 to 174.286 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_132 | return from 0.60 V | n/a | 0.963 to 1.108 | 0.983 to 1.128 | 1.320 to 1.320 | yes | n/a |
| full_tt_125_132 | return from trip − 50 mV | n/a | 0.905 to 1.050 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_tt_125_132 | 12 V/s recovery from 0.4 V | n/a | -30897.249 to 45769.813 | -30897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_tt_125_132 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_tt_125_132 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_ff_m40_108 | 12 V/s startup | 0.98008 to 0.98281 | -182.191 to 65.673 | -182.170 to 65.695 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_108 | return from 0.60 V | n/a | 0.940 to 1.085 | 0.952 to 1.096 | 1.080 to 1.080 | yes | n/a |
| full_ff_m40_108 | return from trip − 50 mV | n/a | 0.903 to 1.048 | 0.914 to 1.059 | 1.080 to 1.080 | yes | n/a |
| full_ff_m40_108 | 12 V/s recovery from 0.4 V | n/a | -8271.355 to 48395.708 | -8271.337 to 48395.725 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.445 to 1.673 | 0.457 to 1.685 | 0.988 to 1.000 | yes | n/a |
| full_ff_m40_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.223 to 1.346 | 1.235 to 1.357 | 1.080 to 1.080 | yes | yes |
| full_ff_m40_120 | 12 V/s startup | 0.98008 to 0.98281 | -182.191 to 65.673 | -182.170 to 65.695 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_120 | return from 0.60 V | n/a | 0.905 to 1.049 | 0.915 to 1.060 | 1.200 to 1.200 | yes | n/a |
| full_ff_m40_120 | return from trip − 50 mV | n/a | 0.864 to 1.009 | 0.875 to 1.019 | 1.200 to 1.200 | yes | n/a |
| full_ff_m40_120 | 12 V/s recovery from 0.4 V | n/a | -18271.356 to 48395.707 | -18271.338 to 48395.724 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.445 to 1.673 | 0.457 to 1.685 | 0.988 to 1.000 | yes | n/a |
| full_ff_m40_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.288 to 1.411 | 1.300 to 1.423 | 1.139 to 1.151 | yes | yes |
| full_ff_m40_132 | 12 V/s startup | 0.98008 to 0.98281 | -182.187 to 65.677 | -182.170 to 65.695 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_132 | return from 0.60 V | n/a | 0.883 to 1.028 | 0.894 to 1.039 | 1.320 to 1.320 | yes | n/a |
| full_ff_m40_132 | return from trip − 50 mV | n/a | 0.843 to 0.987 | 0.853 to 0.998 | 1.320 to 1.320 | yes | no |
| full_ff_m40_132 | 12 V/s recovery from 0.4 V | n/a | -28271.356 to 48395.707 | -28271.338 to 48395.724 | 0.981 to 0.981 | yes | n/a |
| full_ff_m40_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.445 to 1.673 | 0.457 to 1.685 | 0.988 to 1.000 | yes | n/a |
| full_ff_m40_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.288 to 1.411 | 1.300 to 1.423 | 1.139 to 1.151 | yes | yes |
| full_ff_27_108 | 12 V/s startup | 0.96367 to 0.96641 | -30.238 to 217.627 | -30.173 to 217.691 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_108 | return from 0.60 V | n/a | 0.938 to 1.083 | 0.951 to 1.096 | 1.080 to 1.080 | yes | n/a |
| full_ff_27_108 | return from trip − 50 mV | n/a | 0.894 to 1.039 | 0.906 to 1.051 | 1.080 to 1.080 | yes | n/a |
| full_ff_27_108 | 12 V/s recovery from 0.4 V | n/a | -9486.587 to 47180.475 | -9486.523 to 47180.540 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_108 | 100 µs paused startup | 0.96367 to 0.96641 | 0.771 to 1.999 | 0.785 to 2.012 | 0.976 to 0.988 | yes | n/a |
| full_ff_27_108 | 10 µs paused startup | 0.96367 to 0.96641 | 1.262 to 1.385 | 1.275 to 1.398 | 1.080 to 1.080 | yes | yes |
| full_ff_27_120 | 12 V/s startup | 0.96367 to 0.96641 | -30.238 to 217.627 | -30.173 to 217.691 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_120 | return from 0.60 V | n/a | 0.910 to 1.055 | 0.923 to 1.068 | 1.200 to 1.200 | yes | n/a |
| full_ff_27_120 | return from trip − 50 mV | n/a | 0.864 to 1.008 | 0.876 to 1.021 | 1.200 to 1.200 | yes | n/a |
| full_ff_27_120 | 12 V/s recovery from 0.4 V | n/a | -19486.587 to 47180.475 | -19486.523 to 47180.540 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_120 | 100 µs paused startup | 0.96367 to 0.96641 | 0.771 to 1.999 | 0.785 to 2.012 | 0.976 to 0.988 | yes | n/a |
| full_ff_27_120 | 10 µs paused startup | 0.96367 to 0.96641 | 1.321 to 1.443 | 1.335 to 1.458 | 1.127 to 1.139 | yes | yes |
| full_ff_27_132 | 12 V/s startup | 0.96367 to 0.96641 | -30.238 to 217.627 | -30.174 to 217.691 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_132 | return from 0.60 V | n/a | 0.895 to 1.039 | 0.908 to 1.053 | 1.320 to 1.320 | yes | n/a |
| full_ff_27_132 | return from trip − 50 mV | n/a | 0.849 to 0.994 | 0.862 to 1.007 | 1.320 to 1.320 | yes | no |
| full_ff_27_132 | 12 V/s recovery from 0.4 V | n/a | -29486.587 to 47180.476 | -29486.523 to 47180.540 | 0.966 to 0.966 | yes | n/a |
| full_ff_27_132 | 100 µs paused startup | 0.96367 to 0.96641 | 0.771 to 1.999 | 0.785 to 2.012 | 0.976 to 0.988 | yes | n/a |
| full_ff_27_132 | 10 µs paused startup | 0.96367 to 0.96641 | 1.321 to 1.443 | 1.335 to 1.458 | 1.127 to 1.139 | yes | yes |
| full_ff_125_108 | 12 V/s startup | 0.90898 to 0.91172 | -129.774 to 118.091 | -129.324 to 118.540 | 0.910 to 0.910 | yes | no |
| full_ff_125_108 | return from 0.60 V | n/a | 0.988 to 1.133 | 1.010 to 1.155 | 1.080 to 1.080 | yes | n/a |
| full_ff_125_108 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_108 | 12 V/s recovery from 0.4 V | n/a | -14143.408 to 42523.655 | -14142.962 to 42524.100 | 0.910 to 0.910 | yes | no |
| full_ff_125_108 | 100 µs paused startup | 0.90898 to 0.91172 | 0.835 to 2.063 | 0.855 to 2.083 | 0.922 to 0.934 | yes | n/a |
| full_ff_125_108 | 10 µs paused startup | 0.90898 to 0.91172 | 1.429 to 1.552 | 1.452 to 1.575 | 1.080 to 1.080 | yes | yes |
| full_ff_125_120 | 12 V/s startup | 0.90898 to 0.91172 | -129.776 to 118.088 | -129.324 to 118.540 | 0.910 to 0.910 | yes | no |
| full_ff_125_120 | return from 0.60 V | n/a | 0.973 to 1.118 | 0.999 to 1.144 | 1.200 to 1.200 | yes | n/a |
| full_ff_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_120 | 12 V/s recovery from 0.4 V | n/a | -24143.408 to 42523.655 | -24142.962 to 42524.101 | 0.910 to 0.910 | yes | no |
| full_ff_125_120 | 100 µs paused startup | 0.90898 to 0.91172 | 0.835 to 2.063 | 0.855 to 2.083 | 0.922 to 0.934 | yes | n/a |
| full_ff_125_120 | 10 µs paused startup | 0.90898 to 0.91172 | 1.442 to 1.565 | 1.469 to 1.592 | 1.088 to 1.100 | yes | yes |
| full_ff_125_132 | 12 V/s startup | 0.90898 to 0.91172 | -129.776 to 118.089 | -129.324 to 118.541 | 0.910 to 0.910 | yes | no |
| full_ff_125_132 | return from 0.60 V | n/a | 0.970 to 1.114 | 1.000 to 1.144 | 1.320 to 1.320 | yes | n/a |
| full_ff_125_132 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_ff_125_132 | 12 V/s recovery from 0.4 V | n/a | -34143.408 to 42523.655 | -34142.962 to 42524.100 | 0.910 to 0.910 | yes | no |
| full_ff_125_132 | 100 µs paused startup | 0.90898 to 0.91172 | 0.835 to 2.063 | 0.855 to 2.083 | 0.922 to 0.934 | yes | n/a |
| full_ff_125_132 | 10 µs paused startup | 0.90898 to 0.91172 | 1.442 to 1.565 | 1.469 to 1.592 | 1.088 to 1.100 | yes | yes |
| full_fs_m40_108 | 12 V/s startup | 0.98008 to 0.98281 | -130.506 to 117.359 | -130.492 to 117.373 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_108 | return from 0.60 V | n/a | 0.886 to 1.031 | 0.899 to 1.044 | 1.080 to 1.080 | yes | n/a |
| full_fs_m40_108 | return from trip − 50 mV | n/a | 0.848 to 0.993 | 0.861 to 1.006 | 1.080 to 1.080 | yes | no |
| full_fs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -8219.427 to 48447.636 | -8219.412 to 48447.650 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.323 to 1.551 | 0.337 to 1.565 | 0.987 to 0.999 | yes | n/a |
| full_fs_m40_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.174 to 1.297 | 1.187 to 1.310 | 1.080 to 1.080 | yes | yes |
| full_fs_m40_120 | 12 V/s startup | 0.98008 to 0.98281 | -130.506 to 117.359 | -130.492 to 117.373 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_120 | return from 0.60 V | n/a | 0.854 to 0.998 | 0.865 to 1.010 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | return from trip − 50 mV | n/a | 0.814 to 0.959 | 0.825 to 0.970 | 1.200 to 1.200 | yes | no |
| full_fs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -18219.425 to 48447.637 | -18219.411 to 48447.652 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.323 to 1.551 | 0.337 to 1.565 | 0.987 to 0.999 | yes | n/a |
| full_fs_m40_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.230 to 1.353 | 1.244 to 1.366 | 1.132 to 1.144 | yes | yes |
| full_fs_m40_132 | 12 V/s startup | 0.98008 to 0.98281 | -130.323 to 117.542 | -130.308 to 117.556 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_132 | return from 0.60 V | n/a | 0.836 to 0.981 | 0.847 to 0.992 | 1.320 to 1.320 | yes | n/a |
| full_fs_m40_132 | return from trip − 50 mV | n/a | 0.796 to 0.941 | 0.807 to 0.952 | 1.320 to 1.320 | yes | no |
| full_fs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -28219.425 to 48447.637 | -28219.411 to 48447.652 | 0.981 to 0.981 | yes | n/a |
| full_fs_m40_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.323 to 1.551 | 0.337 to 1.565 | 0.987 to 0.999 | yes | n/a |
| full_fs_m40_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.230 to 1.353 | 1.244 to 1.366 | 1.132 to 1.144 | yes | yes |
| full_fs_27_108 | 12 V/s startup | 0.95820 to 0.96094 | -58.460 to 189.405 | -58.361 to 189.504 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_108 | return from 0.60 V | n/a | 0.876 to 1.020 | 0.889 to 1.034 | 1.080 to 1.080 | yes | n/a |
| full_fs_27_108 | return from trip − 50 mV | n/a | 0.838 to 0.983 | 0.852 to 0.997 | 1.080 to 1.080 | yes | no |
| full_fs_27_108 | 12 V/s recovery from 0.4 V | n/a | -9970.518 to 46696.545 | -9970.440 to 46696.622 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_108 | 100 µs paused startup | 0.95820 to 0.96094 | 0.690 to 1.918 | 0.705 to 1.933 | 0.969 to 0.981 | yes | n/a |
| full_fs_27_108 | 10 µs paused startup | 0.95820 to 0.96094 | 1.207 to 1.330 | 1.221 to 1.343 | 1.080 to 1.080 | yes | yes |
| full_fs_27_120 | 12 V/s startup | 0.95820 to 0.96094 | -58.460 to 189.405 | -58.361 to 189.504 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_120 | return from 0.60 V | n/a | 0.852 to 0.996 | 0.864 to 1.009 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | return from trip − 50 mV | n/a | 0.812 to 0.957 | 0.825 to 0.970 | 1.200 to 1.200 | yes | no |
| full_fs_27_120 | 12 V/s recovery from 0.4 V | n/a | -19970.517 to 46696.546 | -19970.441 to 46696.622 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_120 | 100 µs paused startup | 0.95820 to 0.96094 | 0.690 to 1.918 | 0.705 to 1.933 | 0.969 to 0.981 | yes | n/a |
| full_fs_27_120 | 10 µs paused startup | 0.95820 to 0.96094 | 1.247 to 1.370 | 1.262 to 1.385 | 1.112 to 1.124 | yes | yes |
| full_fs_27_132 | 12 V/s startup | 0.95820 to 0.96094 | -59.029 to 188.835 | -58.722 to 189.143 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_132 | return from 0.60 V | n/a | 0.840 to 0.984 | 0.852 to 0.997 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | return from trip − 50 mV | n/a | 0.801 to 0.945 | 0.813 to 0.958 | 1.320 to 1.320 | yes | no |
| full_fs_27_132 | 12 V/s recovery from 0.4 V | n/a | -29970.517 to 46696.545 | -29970.441 to 46696.622 | 0.960 to 0.960 | yes | n/a |
| full_fs_27_132 | 100 µs paused startup | 0.95820 to 0.96094 | 0.690 to 1.918 | 0.705 to 1.933 | 0.969 to 0.981 | yes | n/a |
| full_fs_27_132 | 10 µs paused startup | 0.95820 to 0.96094 | 1.247 to 1.370 | 1.262 to 1.385 | 1.112 to 1.124 | yes | yes |
| full_fs_125_108 | 12 V/s startup | 0.87344 to 0.87617 | -225.112 to 22.753 | -224.716 to 23.149 | 0.873 to 0.874 | yes | no |
| full_fs_125_108 | return from 0.60 V | n/a | 0.895 to 1.040 | 0.914 to 1.058 | 1.080 to 1.080 | yes | n/a |
| full_fs_125_108 | return from trip − 50 mV | n/a | 0.807 to 0.952 | 0.826 to 0.970 | 1.080 to 1.080 | yes | no |
| full_fs_125_108 | 12 V/s recovery from 0.4 V | n/a | -17200.982 to 39466.081 | -17200.591 to 39466.472 | 0.874 to 0.874 | yes | no |
| full_fs_125_108 | 100 µs paused startup | 0.87344 to 0.87617 | 0.706 to 1.934 | 0.725 to 1.953 | 0.885 to 0.897 | yes | no |
| full_fs_125_108 | 10 µs paused startup | 0.87344 to 0.87617 | 1.350 to 1.473 | 1.371 to 1.494 | 1.041 to 1.053 | yes | yes |
| full_fs_125_120 | 12 V/s startup | 0.87344 to 0.87617 | -225.111 to 22.754 | -224.714 to 23.150 | 0.873 to 0.874 | yes | no |
| full_fs_125_120 | return from 0.60 V | n/a | 0.884 to 1.029 | 0.904 to 1.049 | 1.200 to 1.200 | yes | n/a |
| full_fs_125_120 | return from trip − 50 mV | n/a | 0.802 to 0.946 | 0.821 to 0.966 | 1.200 to 1.200 | yes | no |
| full_fs_125_120 | 12 V/s recovery from 0.4 V | n/a | -27200.981 to 39466.081 | -27200.590 to 39466.472 | 0.874 to 0.874 | yes | no |
| full_fs_125_120 | 100 µs paused startup | 0.87344 to 0.87617 | 0.706 to 1.934 | 0.725 to 1.953 | 0.885 to 0.897 | yes | no |
| full_fs_125_120 | 10 µs paused startup | 0.87344 to 0.87617 | 1.350 to 1.473 | 1.371 to 1.494 | 1.041 to 1.053 | yes | yes |
| full_fs_125_132 | 12 V/s startup | 0.87344 to 0.87617 | -225.111 to 22.754 | -224.714 to 23.150 | 0.873 to 0.874 | yes | no |
| full_fs_125_132 | return from 0.60 V | n/a | 0.881 to 1.026 | 0.903 to 1.048 | 1.320 to 1.320 | yes | n/a |
| full_fs_125_132 | return from trip − 50 mV | n/a | 0.805 to 0.949 | 0.827 to 0.971 | 1.320 to 1.320 | yes | no |
| full_fs_125_132 | 12 V/s recovery from 0.4 V | n/a | -37200.981 to 39466.081 | -37200.590 to 39466.472 | 0.874 to 0.874 | yes | no |
| full_fs_125_132 | 100 µs paused startup | 0.87344 to 0.87617 | 0.706 to 1.934 | 0.725 to 1.953 | 0.885 to 0.897 | yes | no |
| full_fs_125_132 | 10 µs paused startup | 0.87344 to 0.87617 | 1.350 to 1.473 | 1.371 to 1.494 | 1.041 to 1.053 | yes | yes |
| full_hbt_bcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -96.507 to 151.358 | -96.492 to 151.373 | 0.984 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_108 | return from 0.60 V | n/a | 0.971 to 1.116 | 0.984 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_m40_108 | return from trip − 50 mV | n/a | 0.934 to 1.079 | 0.947 to 1.092 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7957.355 to 48709.708 | -7957.340 to 48709.723 | 0.985 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.268 to 1.390 | 1.281 to 1.404 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -96.507 to 151.358 | -96.492 to 151.373 | 0.984 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_120 | return from 0.60 V | n/a | 0.930 to 1.075 | 0.942 to 1.087 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_m40_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.046 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17957.355 to 48709.708 | -17957.340 to 48709.723 | 0.985 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_hbt_bcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -97.381 to 150.483 | -97.366 to 150.498 | 0.984 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_132 | return from 0.60 V | n/a | 0.906 to 1.051 | 0.917 to 1.062 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_m40_132 | return from trip − 50 mV | n/a | 0.867 to 1.012 | 0.878 to 1.023 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27957.355 to 48709.707 | -27957.341 to 48709.722 | 0.985 to 0.985 | yes | n/a |
| full_hbt_bcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_bcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_hbt_bcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_108 | return from 0.60 V | n/a | 0.965 to 1.110 | 0.979 to 1.123 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_27_108 | return from trip − 50 mV | n/a | 0.926 to 1.071 | 0.940 to 1.085 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_27_108 | 12 V/s recovery from 0.4 V | n/a | -8433.770 to 48233.293 | -8433.745 to 48233.318 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_bcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.268 to 1.391 | 1.282 to 1.405 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_120 | return from 0.60 V | n/a | 0.931 to 1.076 | 0.944 to 1.089 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_27_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.903 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_27_120 | 12 V/s recovery from 0.4 V | n/a | -18433.768 to 48233.295 | -18433.743 to 48233.320 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_bcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_hbt_bcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -116.730 to 131.135 | -116.705 to 131.159 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_132 | return from 0.60 V | n/a | 0.913 to 1.058 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_27_132 | return from trip − 50 mV | n/a | 0.871 to 1.016 | 0.884 to 1.028 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_27_132 | 12 V/s recovery from 0.4 V | n/a | -28433.770 to 48233.292 | -28433.745 to 48233.317 | 0.979 to 0.979 | yes | n/a |
| full_hbt_bcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_bcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_hbt_bcs_125_108 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_108 | return from 0.60 V | n/a | 0.996 to 1.141 | 1.013 to 1.158 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_125_108 | return from trip − 50 mV | n/a | 0.935 to 1.080 | 0.952 to 1.097 | 1.080 to 1.080 | yes | n/a |
| full_hbt_bcs_125_108 | 12 V/s recovery from 0.4 V | n/a | -10897.248 to 45769.814 | -10897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_108 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_bcs_125_108 | 10 µs paused startup | 0.94727 to 0.95000 | 1.365 to 1.488 | 1.382 to 1.505 | 1.080 to 1.080 | yes | yes |
| full_hbt_bcs_125_120 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_120 | return from 0.60 V | n/a | 0.974 to 1.119 | 0.992 to 1.137 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_125_120 | return from trip − 50 mV | n/a | 0.913 to 1.057 | 0.931 to 1.075 | 1.200 to 1.200 | yes | n/a |
| full_hbt_bcs_125_120 | 12 V/s recovery from 0.4 V | n/a | -20897.249 to 45769.814 | -20897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_120 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_bcs_125_120 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_hbt_bcs_125_132 | 12 V/s startup | 0.94727 to 0.95000 | -73.715 to 174.150 | -73.579 to 174.286 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_132 | return from 0.60 V | n/a | 0.963 to 1.108 | 0.983 to 1.128 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_125_132 | return from trip − 50 mV | n/a | 0.905 to 1.050 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_hbt_bcs_125_132 | 12 V/s recovery from 0.4 V | n/a | -30897.249 to 45769.813 | -30897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_hbt_bcs_125_132 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_bcs_125_132 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_hbt_wcs_m40_108 | 12 V/s startup | 0.98281 to 0.98555 | -96.507 to 151.358 | -96.492 to 151.373 | 0.984 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_108 | return from 0.60 V | n/a | 0.971 to 1.116 | 0.984 to 1.129 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_m40_108 | return from trip − 50 mV | n/a | 0.934 to 1.079 | 0.947 to 1.092 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7957.355 to 48709.708 | -7957.340 to 48709.723 | 0.985 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_108 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.268 to 1.390 | 1.281 to 1.404 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_m40_120 | 12 V/s startup | 0.98281 to 0.98555 | -96.507 to 151.358 | -96.492 to 151.373 | 0.984 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_120 | return from 0.60 V | n/a | 0.930 to 1.075 | 0.942 to 1.087 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_m40_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.902 to 1.046 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17957.355 to 48709.708 | -17957.340 to 48709.723 | 0.985 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_120 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_hbt_wcs_m40_132 | 12 V/s startup | 0.98281 to 0.98555 | -97.381 to 150.483 | -97.366 to 150.498 | 0.984 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_132 | return from 0.60 V | n/a | 0.906 to 1.051 | 0.917 to 1.062 | 1.320 to 1.320 | yes | n/a |
| full_hbt_wcs_m40_132 | return from trip − 50 mV | n/a | 0.867 to 1.012 | 0.878 to 1.023 | 1.320 to 1.320 | yes | n/a |
| full_hbt_wcs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27957.355 to 48709.707 | -27957.341 to 48709.722 | 0.985 to 0.985 | yes | n/a |
| full_hbt_wcs_m40_132 | 100 µs paused startup | 0.98281 to 0.98555 | 0.551 to 1.778 | 0.565 to 1.793 | 0.992 to 1.004 | yes | n/a |
| full_hbt_wcs_m40_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.338 to 1.461 | 1.352 to 1.474 | 1.148 to 1.160 | yes | yes |
| full_hbt_wcs_27_108 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_wcs_27_108 | return from 0.60 V | n/a | 0.965 to 1.110 | 0.979 to 1.123 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_27_108 | return from trip − 50 mV | n/a | 0.926 to 1.071 | 0.940 to 1.085 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_27_108 | 12 V/s recovery from 0.4 V | n/a | -8433.770 to 48233.293 | -8433.745 to 48233.318 | 0.979 to 0.979 | yes | n/a |
| full_hbt_wcs_27_108 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_wcs_27_108 | 10 µs paused startup | 0.97734 to 0.98008 | 1.268 to 1.391 | 1.282 to 1.405 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_27_120 | 12 V/s startup | 0.97734 to 0.98008 | -116.732 to 131.133 | -116.707 to 131.158 | 0.979 to 0.979 | yes | n/a |
| full_hbt_wcs_27_120 | return from 0.60 V | n/a | 0.931 to 1.076 | 0.944 to 1.089 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_27_120 | return from trip − 50 mV | n/a | 0.890 to 1.035 | 0.903 to 1.047 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_27_120 | 12 V/s recovery from 0.4 V | n/a | -18433.768 to 48233.295 | -18433.743 to 48233.320 | 0.979 to 0.979 | yes | n/a |
| full_hbt_wcs_27_120 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_wcs_27_120 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_hbt_wcs_27_132 | 12 V/s startup | 0.97734 to 0.98008 | -116.730 to 131.135 | -116.705 to 131.159 | 0.979 to 0.979 | yes | n/a |
| full_hbt_wcs_27_132 | return from 0.60 V | n/a | 0.913 to 1.058 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_hbt_wcs_27_132 | return from trip − 50 mV | n/a | 0.871 to 1.016 | 0.884 to 1.028 | 1.320 to 1.320 | yes | n/a |
| full_hbt_wcs_27_132 | 12 V/s recovery from 0.4 V | n/a | -28433.770 to 48233.292 | -28433.745 to 48233.317 | 0.979 to 0.979 | yes | n/a |
| full_hbt_wcs_27_132 | 100 µs paused startup | 0.97734 to 0.98008 | 0.741 to 1.969 | 0.756 to 1.984 | 0.989 to 1.001 | yes | n/a |
| full_hbt_wcs_27_132 | 10 µs paused startup | 0.97734 to 0.98008 | 1.339 to 1.462 | 1.354 to 1.476 | 1.143 to 1.155 | yes | yes |
| full_hbt_wcs_125_108 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_hbt_wcs_125_108 | return from 0.60 V | n/a | 0.996 to 1.141 | 1.013 to 1.158 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_125_108 | return from trip − 50 mV | n/a | 0.935 to 1.080 | 0.952 to 1.097 | 1.080 to 1.080 | yes | n/a |
| full_hbt_wcs_125_108 | 12 V/s recovery from 0.4 V | n/a | -10897.248 to 45769.814 | -10897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_hbt_wcs_125_108 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_wcs_125_108 | 10 µs paused startup | 0.94727 to 0.95000 | 1.365 to 1.488 | 1.382 to 1.505 | 1.080 to 1.080 | yes | yes |
| full_hbt_wcs_125_120 | 12 V/s startup | 0.94727 to 0.95000 | -73.920 to 173.945 | -73.644 to 174.221 | 0.949 to 0.949 | yes | n/a |
| full_hbt_wcs_125_120 | return from 0.60 V | n/a | 0.974 to 1.119 | 0.992 to 1.137 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_125_120 | return from trip − 50 mV | n/a | 0.913 to 1.057 | 0.931 to 1.075 | 1.200 to 1.200 | yes | n/a |
| full_hbt_wcs_125_120 | 12 V/s recovery from 0.4 V | n/a | -20897.249 to 45769.814 | -20897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_hbt_wcs_125_120 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_wcs_125_120 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_hbt_wcs_125_132 | 12 V/s startup | 0.94727 to 0.95000 | -73.715 to 174.150 | -73.579 to 174.286 | 0.949 to 0.949 | yes | n/a |
| full_hbt_wcs_125_132 | return from 0.60 V | n/a | 0.963 to 1.108 | 0.983 to 1.128 | 1.320 to 1.320 | yes | n/a |
| full_hbt_wcs_125_132 | return from trip − 50 mV | n/a | 0.905 to 1.050 | 0.925 to 1.070 | 1.320 to 1.320 | yes | n/a |
| full_hbt_wcs_125_132 | 12 V/s recovery from 0.4 V | n/a | -30897.249 to 45769.813 | -30897.114 to 45769.949 | 0.949 to 0.949 | yes | n/a |
| full_hbt_wcs_125_132 | 100 µs paused startup | 0.94727 to 0.95000 | 0.824 to 2.052 | 0.842 to 2.070 | 0.960 to 0.972 | yes | n/a |
| full_hbt_wcs_125_132 | 10 µs paused startup | 0.94727 to 0.95000 | 1.426 to 1.548 | 1.446 to 1.569 | 1.124 to 1.136 | yes | yes |
| full_bcs_m40_108 | 12 V/s startup | 0.98008 to 0.98281 | -158.062 to 89.802 | -158.047 to 89.817 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_108 | return from 0.60 V | n/a | 0.849 to 0.994 | 0.859 to 1.004 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | return from trip − 50 mV | n/a | 0.818 to 0.963 | 0.829 to 0.974 | 1.080 to 1.080 | yes | no |
| full_bcs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -8247.226 to 48419.837 | -8247.211 to 48419.852 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_108 | 100 µs paused startup | 0.98008 to 0.98281 | 0.234 to 1.461 | 0.245 to 1.473 | 0.986 to 0.998 | yes | n/a |
| full_bcs_m40_108 | 10 µs paused startup | 0.98008 to 0.98281 | 1.014 to 1.137 | 1.025 to 1.147 | 1.080 to 1.080 | yes | yes |
| full_bcs_m40_120 | 12 V/s startup | 0.98008 to 0.98281 | -158.152 to 89.713 | -158.102 to 89.763 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_120 | return from 0.60 V | n/a | 0.816 to 0.961 | 0.826 to 0.971 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | return from trip − 50 mV | n/a | 0.782 to 0.927 | 0.792 to 0.937 | 1.200 to 1.200 | yes | no |
| full_bcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -18247.226 to 48419.837 | -18247.210 to 48419.852 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_120 | 100 µs paused startup | 0.98008 to 0.98281 | 0.234 to 1.461 | 0.245 to 1.473 | 0.986 to 0.998 | yes | n/a |
| full_bcs_m40_120 | 10 µs paused startup | 0.98008 to 0.98281 | 1.045 to 1.168 | 1.056 to 1.179 | 1.110 to 1.122 | yes | yes |
| full_bcs_m40_132 | 12 V/s startup | 0.98008 to 0.98281 | -158.072 to 89.793 | -158.052 to 89.813 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_132 | return from 0.60 V | n/a | 0.796 to 0.941 | 0.806 to 0.951 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | return from trip − 50 mV | n/a | 0.762 to 0.907 | 0.772 to 0.917 | 1.320 to 1.320 | yes | no |
| full_bcs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -28247.226 to 48419.837 | -28247.211 to 48419.852 | 0.981 to 0.981 | yes | n/a |
| full_bcs_m40_132 | 100 µs paused startup | 0.98008 to 0.98281 | 0.234 to 1.461 | 0.245 to 1.473 | 0.986 to 0.998 | yes | n/a |
| full_bcs_m40_132 | 10 µs paused startup | 0.98008 to 0.98281 | 1.045 to 1.168 | 1.056 to 1.179 | 1.110 to 1.122 | yes | yes |
| full_bcs_27_108 | 12 V/s startup | 0.96641 to 0.96914 | -138.965 to 108.899 | -138.905 to 108.960 | 0.967 to 0.968 | yes | n/a |
| full_bcs_27_108 | return from 0.60 V | n/a | 0.851 to 0.996 | 0.862 to 1.007 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | return from trip − 50 mV | n/a | 0.817 to 0.962 | 0.828 to 0.973 | 1.080 to 1.080 | yes | no |
| full_bcs_27_108 | 12 V/s recovery from 0.4 V | n/a | -9367.448 to 47299.615 | -9367.388 to 47299.675 | 0.968 to 0.968 | yes | n/a |
| full_bcs_27_108 | 100 µs paused startup | 0.96641 to 0.96914 | 0.446 to 1.673 | 0.458 to 1.685 | 0.975 to 0.987 | yes | n/a |
| full_bcs_27_108 | 10 µs paused startup | 0.96641 to 0.96914 | 1.037 to 1.160 | 1.049 to 1.171 | 1.080 to 1.080 | yes | yes |
| full_bcs_27_120 | 12 V/s startup | 0.96641 to 0.96914 | -138.965 to 108.899 | -138.905 to 108.960 | 0.967 to 0.968 | yes | n/a |
| full_bcs_27_120 | return from 0.60 V | n/a | 0.824 to 0.969 | 0.835 to 0.980 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | return from trip − 50 mV | n/a | 0.788 to 0.933 | 0.799 to 0.944 | 1.200 to 1.200 | yes | no |
| full_bcs_27_120 | 12 V/s recovery from 0.4 V | n/a | -19367.448 to 47299.614 | -19367.388 to 47299.675 | 0.968 to 0.968 | yes | n/a |
| full_bcs_27_120 | 100 µs paused startup | 0.96641 to 0.96914 | 0.446 to 1.673 | 0.458 to 1.685 | 0.975 to 0.987 | yes | n/a |
| full_bcs_27_120 | 10 µs paused startup | 0.96641 to 0.96914 | 1.058 to 1.181 | 1.070 to 1.193 | 1.098 to 1.110 | yes | yes |
| full_bcs_27_132 | 12 V/s startup | 0.96641 to 0.96914 | -139.032 to 108.832 | -138.938 to 108.926 | 0.967 to 0.968 | yes | n/a |
| full_bcs_27_132 | return from 0.60 V | n/a | 0.809 to 0.953 | 0.820 to 0.965 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | return from trip − 50 mV | n/a | 0.774 to 0.918 | 0.785 to 0.930 | 1.320 to 1.320 | yes | no |
| full_bcs_27_132 | 12 V/s recovery from 0.4 V | n/a | -29367.448 to 47299.614 | -29367.388 to 47299.675 | 0.968 to 0.968 | yes | n/a |
| full_bcs_27_132 | 100 µs paused startup | 0.96641 to 0.96914 | 0.446 to 1.673 | 0.458 to 1.685 | 0.975 to 0.987 | yes | n/a |
| full_bcs_27_132 | 10 µs paused startup | 0.96641 to 0.96914 | 1.058 to 1.181 | 1.070 to 1.193 | 1.098 to 1.110 | yes | yes |
| full_bcs_125_108 | 12 V/s startup | 0.91719 to 0.91992 | -232.092 to 15.773 | -231.686 to 16.179 | 0.917 to 0.917 | yes | no |
| full_bcs_125_108 | return from 0.60 V | n/a | 0.897 to 1.042 | 0.916 to 1.061 | 1.080 to 1.080 | yes | n/a |
| full_bcs_125_108 | return from trip − 50 mV | n/a | 0.831 to 0.976 | 0.851 to 0.996 | 1.080 to 1.080 | yes | no |
| full_bcs_125_108 | 12 V/s recovery from 0.4 V | n/a | -13562.133 to 43104.929 | -13561.730 to 43105.332 | 0.917 to 0.917 | yes | no |
| full_bcs_125_108 | 100 µs paused startup | 0.91719 to 0.91992 | 0.488 to 1.716 | 0.506 to 1.734 | 0.926 to 0.938 | yes | n/a |
| full_bcs_125_108 | 10 µs paused startup | 0.91719 to 0.91992 | 1.148 to 1.271 | 1.171 to 1.293 | 1.060 to 1.072 | yes | yes |
| full_bcs_125_120 | 12 V/s startup | 0.91719 to 0.91992 | -232.095 to 15.770 | -231.687 to 16.177 | 0.917 to 0.917 | yes | no |
| full_bcs_125_120 | return from 0.60 V | n/a | 0.881 to 1.026 | 0.903 to 1.048 | 1.200 to 1.200 | yes | n/a |
| full_bcs_125_120 | return from trip − 50 mV | n/a | n/a | n/a | n/a | n/a | n/a |
| full_bcs_125_120 | 12 V/s recovery from 0.4 V | n/a | -23562.133 to 43104.929 | -23561.731 to 43105.332 | 0.917 to 0.917 | yes | no |
| full_bcs_125_120 | 100 µs paused startup | 0.91719 to 0.91992 | 0.488 to 1.716 | 0.506 to 1.734 | 0.926 to 0.938 | yes | n/a |
| full_bcs_125_120 | 10 µs paused startup | 0.91719 to 0.91992 | 1.148 to 1.271 | 1.171 to 1.293 | 1.060 to 1.072 | yes | yes |
| full_bcs_125_132 | 12 V/s startup | 0.91719 to 0.91992 | -232.092 to 15.773 | -231.686 to 16.179 | 0.917 to 0.917 | yes | no |
| full_bcs_125_132 | return from 0.60 V | n/a | 0.875 to 1.020 | 0.901 to 1.046 | 1.320 to 1.320 | yes | n/a |
| full_bcs_125_132 | return from trip − 50 mV | n/a | 0.820 to 0.964 | 0.845 to 0.990 | 1.320 to 1.320 | yes | no |
| full_bcs_125_132 | 12 V/s recovery from 0.4 V | n/a | -33562.133 to 43104.929 | -33561.731 to 43105.332 | 0.917 to 0.917 | yes | no |
| full_bcs_125_132 | 100 µs paused startup | 0.91719 to 0.91992 | 0.488 to 1.716 | 0.506 to 1.734 | 0.926 to 0.938 | yes | n/a |
| full_bcs_125_132 | 10 µs paused startup | 0.91719 to 0.91992 | 1.148 to 1.271 | 1.171 to 1.293 | 1.060 to 1.072 | yes | yes |
| full_wcs_m40_108 | 12 V/s startup | 0.98555 to 0.98828 | -144.207 to 103.658 | -143.892 to 103.973 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_108 | return from 0.60 V | n/a | 1.073 to 1.218 | 1.090 to 1.235 | 1.080 to 1.080 | yes | n/a |
| full_wcs_m40_108 | return from trip − 50 mV | n/a | 1.030 to 1.175 | 1.047 to 1.192 | 1.080 to 1.080 | yes | yes |
| full_wcs_m40_108 | 12 V/s recovery from 0.4 V | n/a | -7768.588 to 48898.474 | -7768.569 to 48898.494 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_108 | 100 µs paused startup | 0.98555 to 0.98828 | 0.806 to 2.034 | 0.825 to 2.053 | 0.998 to 1.010 | yes | n/a |
| full_wcs_m40_108 | 10 µs paused startup | 0.98555 to 0.98828 | 1.550 to 1.673 | 1.567 to 1.690 | 1.080 to 1.080 | yes | yes |
| full_wcs_m40_120 | 12 V/s startup | 0.98555 to 0.98828 | -143.840 to 104.025 | -143.473 to 104.392 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_120 | return from 0.60 V | n/a | 1.020 to 1.165 | 1.035 to 1.179 | 1.200 to 1.200 | yes | n/a |
| full_wcs_m40_120 | return from trip − 50 mV | n/a | 0.975 to 1.120 | 0.989 to 1.134 | 1.200 to 1.200 | yes | n/a |
| full_wcs_m40_120 | 12 V/s recovery from 0.4 V | n/a | -17768.587 to 48898.476 | -17768.567 to 48898.495 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_120 | 100 µs paused startup | 0.98555 to 0.98828 | 0.806 to 2.034 | 0.825 to 2.053 | 0.998 to 1.010 | yes | n/a |
| full_wcs_m40_120 | 10 µs paused startup | 0.98555 to 0.98828 | 1.671 to 1.793 | 1.687 to 1.810 | 1.191 to 1.200 | yes | yes |
| full_wcs_m40_132 | 12 V/s startup | 0.98555 to 0.98828 | -137.503 to 110.361 | -137.188 to 110.677 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_132 | return from 0.60 V | n/a | 0.991 to 1.136 | 1.004 to 1.149 | 1.320 to 1.320 | yes | n/a |
| full_wcs_m40_132 | return from trip − 50 mV | n/a | 0.946 to 1.091 | 0.959 to 1.104 | 1.320 to 1.320 | yes | n/a |
| full_wcs_m40_132 | 12 V/s recovery from 0.4 V | n/a | -27768.592 to 48898.471 | -27768.572 to 48898.491 | 0.987 to 0.987 | yes | n/a |
| full_wcs_m40_132 | 100 µs paused startup | 0.98555 to 0.98828 | 0.806 to 2.034 | 0.825 to 2.053 | 0.998 to 1.010 | yes | n/a |
| full_wcs_m40_132 | 10 µs paused startup | 0.98555 to 0.98828 | 1.671 to 1.793 | 1.687 to 1.810 | 1.191 to 1.203 | yes | yes |
| full_wcs_27_108 | 12 V/s startup | 0.98281 to 0.98555 | -140.301 to 107.564 | -140.281 to 107.584 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_108 | return from 0.60 V | n/a | 1.057 to 1.202 | 1.075 to 1.220 | 1.080 to 1.080 | yes | n/a |
| full_wcs_27_108 | return from trip − 50 mV | n/a | 1.012 to 1.157 | 1.030 to 1.174 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_108 | 12 V/s recovery from 0.4 V | n/a | -8001.571 to 48665.492 | -8001.551 to 48665.511 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_108 | 100 µs paused startup | 0.98281 to 0.98555 | 1.058 to 2.286 | 1.077 to 2.305 | 0.998 to 1.010 | yes | yes |
| full_wcs_27_108 | 10 µs paused startup | 0.98281 to 0.98555 | 1.544 to 1.667 | 1.562 to 1.684 | 1.080 to 1.080 | yes | yes |
| full_wcs_27_120 | 12 V/s startup | 0.98281 to 0.98555 | -140.957 to 106.907 | -140.938 to 106.927 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_120 | return from 0.60 V | n/a | 1.013 to 1.158 | 1.029 to 1.173 | 1.200 to 1.200 | yes | n/a |
| full_wcs_27_120 | return from trip − 50 mV | n/a | 0.966 to 1.110 | 0.981 to 1.126 | 1.200 to 1.200 | yes | n/a |
| full_wcs_27_120 | 12 V/s recovery from 0.4 V | n/a | -18001.572 to 48665.490 | -18001.553 to 48665.509 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_120 | 100 µs paused startup | 0.98281 to 0.98555 | 1.059 to 2.286 | 1.078 to 2.306 | 0.998 to 1.010 | yes | yes |
| full_wcs_27_120 | 10 µs paused startup | 0.98281 to 0.98555 | 1.671 to 1.794 | 1.688 to 1.811 | 1.188 to 1.200 | yes | yes |
| full_wcs_27_132 | 12 V/s startup | 0.98281 to 0.98555 | -142.891 to 104.973 | -142.872 to 104.992 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_132 | return from 0.60 V | n/a | 0.990 to 1.135 | 1.004 to 1.149 | 1.320 to 1.320 | yes | n/a |
| full_wcs_27_132 | return from trip − 50 mV | n/a | 0.943 to 1.087 | 0.957 to 1.101 | 1.320 to 1.320 | yes | n/a |
| full_wcs_27_132 | 12 V/s recovery from 0.4 V | n/a | -28001.571 to 48665.492 | -28001.551 to 48665.512 | 0.984 to 0.984 | yes | n/a |
| full_wcs_27_132 | 100 µs paused startup | 0.98281 to 0.98555 | 1.059 to 2.286 | 1.078 to 2.306 | 0.998 to 1.010 | yes | yes |
| full_wcs_27_132 | 10 µs paused startup | 0.98281 to 0.98555 | 1.671 to 1.794 | 1.688 to 1.811 | 1.188 to 1.200 | yes | yes |
| full_wcs_125_108 | 12 V/s startup | 0.96641 to 0.96914 | -49.378 to 198.486 | -49.312 to 198.553 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_108 | return from 0.60 V | n/a | 1.076 to 1.221 | 1.094 to 1.239 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | return from trip − 50 mV | n/a | 1.019 to 1.164 | 1.037 to 1.182 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_108 | 12 V/s recovery from 0.4 V | n/a | -9277.876 to 47389.187 | -9277.812 to 47389.251 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_108 | 100 µs paused startup | 0.96641 to 0.96914 | 1.132 to 2.360 | 1.152 to 2.380 | 0.983 to 0.995 | yes | yes |
| full_wcs_125_108 | 10 µs paused startup | 0.96641 to 0.96914 | 1.614 to 1.737 | 1.633 to 1.755 | 1.080 to 1.080 | yes | yes |
| full_wcs_125_120 | 12 V/s startup | 0.96641 to 0.96914 | -49.378 to 198.486 | -49.312 to 198.553 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_120 | return from 0.60 V | n/a | 1.046 to 1.191 | 1.064 to 1.208 | 1.200 to 1.200 | yes | n/a |
| full_wcs_125_120 | return from trip − 50 mV | n/a | 0.986 to 1.131 | 1.004 to 1.149 | 1.200 to 1.200 | yes | n/a |
| full_wcs_125_120 | 12 V/s recovery from 0.4 V | n/a | -19277.876 to 47389.187 | -19277.812 to 47389.251 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_120 | 100 µs paused startup | 0.96641 to 0.96914 | 1.132 to 2.360 | 1.152 to 2.380 | 0.983 to 0.995 | yes | yes |
| full_wcs_125_120 | 10 µs paused startup | 0.96641 to 0.96914 | 1.756 to 1.879 | 1.777 to 1.899 | 1.182 to 1.194 | yes | yes |
| full_wcs_125_132 | 12 V/s startup | 0.96641 to 0.96914 | -49.379 to 198.486 | -49.315 to 198.550 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_132 | return from 0.60 V | n/a | 1.031 to 1.176 | 1.049 to 1.194 | 1.320 to 1.320 | yes | n/a |
| full_wcs_125_132 | return from trip − 50 mV | n/a | 0.973 to 1.118 | 0.991 to 1.136 | 1.320 to 1.320 | yes | n/a |
| full_wcs_125_132 | 12 V/s recovery from 0.4 V | n/a | -29277.876 to 47389.187 | -29277.812 to 47389.251 | 0.969 to 0.969 | yes | n/a |
| full_wcs_125_132 | 100 µs paused startup | 0.96641 to 0.96914 | 1.132 to 2.360 | 1.152 to 2.380 | 0.983 to 0.995 | yes | yes |
| full_wcs_125_132 | 10 µs paused startup | 0.96641 to 0.96914 | 1.756 to 1.879 | 1.777 to 1.899 | 1.182 to 1.194 | yes | yes |

## Aborted analyses inside completed units

ngspice aborted an analysis in each of these units; the deck then retried it on `reltol=1.2e-3`, `reltol=1.5e-3`, `reltol=2e-3`, `method=gear`, in that order, and restored the default tolerance afterwards. An analysis no rung completed leaves the measurements it owed as `n/a` above, never counted as within: the bisected rising trip needs its 1.30 V search endpoint, and without it the sweep crossing is the only rising trip measured.

- `full_wcs_27_108`: 1 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0819944, timestep = 1.25e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 1 at `reltol=1.2e-3`
- `full_wcs_m40_108`: 5 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0822145, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 5 at `reltol=1.2e-3`
- `full_wcs_m40_120`: 6 abort line(s), the first: doAnalyses: TRAN:  Timestep too small; time = 0.0822245, timestep = 2.5e-17: trouble with node "xdut.vsense"; tran simulation(s) aborted; recovered 6 at `reltol=1.2e-3`

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-remaining-corners-and-nohys/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-remaining-corners-and-nohys/*-report.json.gz`. Decks regenerate from `run.py` at the revision that created this record.
