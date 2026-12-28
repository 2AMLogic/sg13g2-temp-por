# Correction to the second December 28 records (a2)

Applies to [the brown-out and restart record](2026-12-28-brownout-restart-a2.md) and [the mismatch record](2026-12-28-mismatch-tt-ss-ff-a2.md). No simulation was run for this correction: every number comes from their archived bundles. The records are unchanged; where this file differs from them or from their README summary, read this file.

## Which solver attempts are evidenced

The bundles' `reports.json.gz` hold the attempts below for the units with no passing run. Where an attempt is absent there is no report of it, so whether it ran, and how it ended, is unknown (the campaign scratch directory was not kept). It is not evidence that the setting fails.

| record | units with no passing run | attempts in `reports.json.gz` | count |
|---|---|---|---|
| brown-out | `full` waveforms | 0 only | 15 |
| brown-out | `full` waveforms | 0 and 1 | 43 |
| brown-out | `nostartup` waveforms | 0 and 1 | 35 |
| mismatch | `full` draws | 0 and 1 | 502 |
| mismatch | `mm_off` controls | 0 and 1 | 24 |
| mismatch | `mm_off` controls | 1 only | 6 |
| mismatch | `plain` controls | 0 and 1 | 3 |

- `full` waveforms, attempt 0 only: `full_4a-100ns_ff_m40`, `full_4a-10ns_ff_m40`, `full_4a-1ns_ff_m40`, `full_4b-od-3us_ff_m40`, `full_4c-cold-W-10ms_ss_125`, `full_4c-cold-W-1ms_ss_125`, `full_4c-cold-W-slow_ss_125`, `full_4c-step_ss_125`, `full_W-10ms_ff_m40`, `full_W-slow_ff_m40`, `full_qs-sweep_ff_m40`, `full_rr-0p30-100us-12Vps_ss_125`, `full_rr-0p30-1us-12Vps_ss_125`, `full_rr-0p30-3us-12Vps_ss_125`, `full_z-10ms-12Vps_ss_125`.
- `mm_off` controls, attempt 1 only: `mm_off_slow100ms_ff_mm_125_s005`, `mm_off_slow100ms_ff_mm_125_s006`, `mm_off_slow100ms_ff_mm_125_s007`, `mm_off_slow100ms_ff_mm_125_s008`, `mm_off_slow100ms_ff_mm_125_s009`, `mm_off_slow100ms_ff_mm_125_s010`.

So attempt 1 has no report for 15 brown-out waveforms (the next run can still try it), and attempt 0 has none for 6 `mm_off` controls. The sentence in the README that every aborted unit ran again is wrong for the 15.

The mismatch record says 97 of 632 rerun units finished at a later attempt. 83 first succeeded at attempt 1. The other 14 are `plain` controls that succeeded twice at attempt 0 and are read from attempt 0.

Still to run: 58 `full` and 35 `nostartup` waveforms, 502 `slow100ms` mismatch draws, and 33 mismatch controls (24 + 6 `mm_off`, 3 `plain`).

## `nostartup` dips that finished

| corner | T (C) | dips finished | correct before and after | not correct before the dip |
|---|---|---|---|---|
| tt | -40 | 34 | 0 | 34 |
| tt | 27 | 34 | 0 | 34 |
| tt | 125 | 19 | 19 | 0 |
| ss | -40 | 34 | 0 | 34 |
| ss | 27 | 34 | 0 | 34 |
| ss | 125 | 19 | 19 | 0 |
| ff | -40 | 34 | 0 | 34 |
| ff | 27 | 34 | 0 | 34 |
| ff | 125 | 30 | 0 | 30 |

68 dips finished at 125 C, not 38. TT and SS (19 each) were correct before and after. All 30 at FF were active but below the +/-2% band before the fall and stayed outside it: `nostartup_4a-100ns_ff_125` reads 0.51495 V before and 0.51495 V after against a 0.53118 V DC reference. Of the 234 dips not correct before the fall, 204 are below 125 C (never started) and 30 are FF/125 C (started, out of band), so not all are low-temperature start-up misses. No dip that was correct before the fall ended wrong; that finding is unchanged.

## Mismatch draws per point

`full` draws. *Classified* draws have the endpoint measurements; *unfinished* ones have no passing run, so whether they start and what `vref` they reach is unknown. The record's "undetermined 0" does not count them.

| corner | T (C) | ramp | attempted | classified | started | unfinished | `vref` sigma (mV) |
|---|---|---|---|---|---|---|---|
| tt_mm | -40 | `slow100ms` | 200 | 132 | 132 | 68 | 18.43 |
| tt_mm | -40 | `fast10us` | 200 | 200 | 200 | 0 | 18.33 |
| tt_mm | 27 | `slow100ms` | 200 | 161 | 161 | 39 | 20.71 |
| tt_mm | 27 | `fast10us` | 200 | 200 | 200 | 0 | 20.35 |
| tt_mm | 125 | `slow100ms` | 200 | 188 | 188 | 12 | 24.35 |
| tt_mm | 125 | `fast10us` | 200 | 200 | 200 | 0 | 24.26 |
| ss_mm | -40 | `slow100ms` | 200 | 188 | 188 | 12 | 18.55 |
| ss_mm | -40 | `fast10us` | 200 | 200 | 200 | 0 | 18.32 |
| ss_mm | 27 | `slow100ms` | 200 | 196 | 196 | 4 | 20.37 |
| ss_mm | 27 | `fast10us` | 200 | 200 | 200 | 0 | 20.34 |
| ss_mm | 125 | `slow100ms` | 200 | 200 | 200 | 0 | 24.44 |
| ss_mm | 125 | `fast10us` | 200 | 200 | 200 | 0 | 24.44 |
| ff_mm | -40 | `slow100ms` | 200 | 59 | 59 | 141 | 20.97 |
| ff_mm | -40 | `fast10us` | 200 | 200 | 200 | 0 | 18.26 |
| ff_mm | 27 | `slow100ms` | 200 | 77 | 77 | 123 | 22.02 |
| ff_mm | 27 | `fast10us` | 200 | 200 | 200 | 0 | 20.35 |
| ff_mm | 125 | `slow100ms` | 200 | 97 | 97 | 103 | 25.89 |
| ff_mm | 125 | `fast10us` | 200 | 200 | 200 | 0 | 23.82 |

All `fast10us` points are complete. "No draw failed to start" covers classified draws only; 502 `slow100ms` draws are unclassified. The largest sample sigma, 25.89 mV at FF/125 C `slow100ms`, comes from 97 of 200 seeds. The unfinished draws are not a random sample as far as anyone has shown, so the `slow100ms` sigmas and the choice of worst point are provisional.

## Fleet timing

The same DC deck, SHA-256 `8c8cfe8c31fa2fdc85d1c1183d2590310e9f107f0dc2849bda7dc594686a3a55`, took 41.815 s in the [a1 probe](2026-12-28-brownout-restart-a1/fleet-bisect.json.gz) on `c6i.4xlarge` on-demand and 0.449 s in the [a2 probe](2026-12-28-brownout-restart-a2/fleet-bisect.json.gz) on `m6i.4xlarge` Spot. The 42.291 s figure belongs to a different deck (`c8c3865c...`) with no a2 run. The instance type and purchase option changed along with the thread pinning, so the two probes do not isolate the cause of the speedup.
