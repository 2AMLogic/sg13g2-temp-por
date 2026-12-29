# The 100 ms ramp at tt: solver variants, 2026-12-29-tt-slow-ramp-solver-variants

> **NOT COMPLETED at tt: 9 variants, none reached the stop time (7 aborted between 39.91 and 50.63 ms with `Timestep too small`; 2 did not abort but were killed at the 3300 s per-deck timeout, their transcripts last reporting 53.29 and 77.43 ms, with no waveform returned). Neither an abort nor a timeout is a completion. All 99 `slow100ms` grid points stay not run.**

Schematic level, from a discharged rail (`uic`; no external clock, reset, `.ic`, `.nodeset` or forced bias), with the core's switch-gate load, `tt`, 27 C, 1.20 V. **Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded. The circuit is unchanged throughout: a redesign would be a new issue.

## Inputs

- Generator `design/clock_gen.spice` SHA-256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`.
- Core netlist `design/ptat_ctat_core.spice` SHA-256 (load sizes) `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a`.
- Switch-gate load SHA-256 `6b2adaa51346d2d81ab4e6bdf3fe9ef88d34e4ab50c76d4a759eedebf7b98fde`.
- ngspice `47`, IHP-Open-PDK `0.3.0`.

| variant | deck `.options` |
|---|---|
| `baseline` | `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` |
| `probe` | `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` |
| `itl4` | `rshunt=1e12 cshunt=1e-14 itl4=500 method=gear maxord=1 abstol=1e-9` |
| `trtol` | `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9 trtol=3` |
| `tight` | `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 reltol=1e-4 vntol=1e-7 abstol=1e-11` |
| `cshunt13` | `rshunt=1e12 cshunt=1e-13 itl4=100 method=gear maxord=1 abstol=1e-9` |
| `gmin` | `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9 gmin=1e-9` |
| `loose` | `rshunt=1e12 cshunt=1e-14 itl4=500 method=gear maxord=1 reltol=1e-2 vntol=1e-4 abstol=1e-8` |
| `lvltim` | `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9 lvltim=1` |

## Conditions, written down before the run (`sim/clock-gen/run.py`, `slowramp.py`)

- `slow100ms`: VDD PWL 0 us: 0 V, 100 ms: 1.2 V; stop 101.1000 ms; steady window [100.1000, 101.1000] ms; maximum step 100 ns.
- `fast10us` control: the grid unit `fast10us_max_tt_27_120` (200 us hold, maximum step 20 ns).
- Counting, startup and handover rules as in `2026-12-28-tt-three-waveforms` and the grid record. A variant is a candidate only if its slow unit passes and its control's f_osc is within 1%, I_gen within 2%, and overlap and dead time within 0.2 ns of the baseline's (`moves()` in slowramp.py).
- A stopped, aborted or timed-out slow unit is not a pass, whatever it reached.

## `slow100ms` outcomes

| variant | outcome | last point (ms) | VDD there (V) | wall (s) | points |
|---|---|---|---|---|---|
| `baseline` | aborted | 42.493 | 0.510 | 438 | 472512 |
| `probe` | aborted | 42.493 | 0.510 | 439 | 472512 |
| `itl4` | aborted | 39.910 | 0.479 | 370 | 427377 |
| `trtol` | aborted | 50.627 | 0.608 | 966 | 776789 |
| `tight` | timed out | 53.294 | 0.640 | 3300 | - |
| `cshunt13` | timed out | 77.431 | 0.929 | 3300 | - |
| `gmin` | aborted | 42.493 | 0.510 | 440 | 472512 |
| `loose` | aborted | 41.929 | 0.503 | 308 | 419309 |
| `lvltim` | aborted | 42.493 | 0.510 | 441 | 472512 |

Solver messages (for a killed unit, the transcript's last progress line):

- `baseline_slow100ms_max`: aborted at 42.493 ms (VDD 0.510 V): doAnalyses: TRAN:  Timestep too small; time = 0.0424934, timestep = 1.25e-19: trouble with node "xdut.ro2"
- `probe_slow100ms_max`: aborted at 42.493 ms (VDD 0.510 V): doAnalyses: TRAN:  Timestep too small; time = 0.0424934, timestep = 1.25e-19: trouble with node "xdut.ro2"
- `itl4_slow100ms_max`: aborted at 39.910 ms (VDD 0.479 V): doAnalyses: TRAN:  Timestep too small; time = 0.0399104, timestep = 1.25e-19: trouble with node "xdut.ob1"
- `trtol_slow100ms_max`: aborted at 50.627 ms (VDD 0.608 V): doAnalyses: TRAN:  Timestep too small; time = 0.0506272, timestep = 1.25e-19: trouble with node "xdut.ro2"
- `tight_slow100ms_max`: timed out: no waveform returned; its transcript's last progress line is at 53.294 ms (VDD 0.640 V), ngspice was killed at the 3300 s timeout
- `cshunt13_slow100ms_max`: timed out: no waveform returned; its transcript's last progress line is at 77.431 ms (VDD 0.929 V), ngspice was killed at the 3300 s timeout
- `gmin_slow100ms_max`: aborted at 42.493 ms (VDD 0.510 V): doAnalyses: TRAN:  Timestep too small; time = 0.0424934, timestep = 1.25e-19: trouble with node "xdut.ro2"
- `loose_slow100ms_max`: aborted at 41.929 ms (VDD 0.503 V): doAnalyses: TRAN:  Timestep too small; time = 0.0419294, timestep = 1.25e-19: trouble with node "xdut.ob1"
- `lvltim_slow100ms_max`: aborted at 42.493 ms (VDD 0.510 V): doAnalyses: TRAN:  Timestep too small; time = 0.0424934, timestep = 1.25e-19: trouble with node "xdut.ro2"

For a killed unit the last-point column is that progress time, not a waveform's last sample.

What this says:

- The baseline stops where the #88 record's `slow100ms_max` did, to the digit (42.49 ms), so the abort is repeatable. `gmin`, `lvltim` stop at the same instant: neither setting changes the integration here.
- More Newton iterations per step (`itl4=500`) and looser tolerances (`loose`) stop earlier, at 39.91 and 41.93 ms; a smaller truncation-error tolerance (`trtol=3`) gets as far as the #88 record's 50 ns step did, 50.63 ms.
- Tighter tolerances (`tight`) and a larger `cshunt` (`cshunt13`) pass the region every other run dies in and were still integrating when killed, at 53.29 and 77.43 ms. Both had spent the whole 3300 s to get there, so the ramp needs more than the per-deck budget this campaign allows; how much more is not measured. `cshunt13` moves its `fast10us` control anyway (below). `tight` stays within the declared tolerances on its control, so a run with a longer per-deck budget is the first thing to try next; it is not a completion.
- Nothing here is a pass: neither an abort nor a unit that did not finish is a completion, so all 99 `slow100ms` grid points stay not run.


## `fast10us` controls against the baseline

| variant | control | f_osc (kHz) | f_chop (kHz) | I_gen (uA) | overlap (ns) | dead (ns) | df/f | dI/I | d overlap (ns) | d dead (ns) | within the tolerances |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `baseline` | pass | 380.78 | 190.44 | 1.106 | 0.00 | 3.98 | 0.00% | 0.00% | 0.00 | 0.00 | yes |
| `itl4` | pass | 380.78 | 190.44 | 1.106 | 0.00 | 3.98 | 0.00% | 0.00% | 0.00 | 0.00 | yes |
| `trtol` | pass | 379.08 | 189.55 | 1.095 | 0.00 | 3.98 | -0.45% | -0.93% | 0.00 | 0.00 | yes |
| `tight` | pass | 377.42 | 188.71 | 1.085 | 0.00 | 3.98 | -0.88% | -1.88% | 0.00 | 0.01 | yes |
| `cshunt13` | pass | 244.94 | 122.48 | 2.056 | 0.00 | 11.64 | -35.67% | 85.92% | 0.00 | 7.67 | **no** |
| `gmin` | pass | 380.78 | 190.44 | 1.106 | 0.00 | 3.98 | 0.00% | 0.00% | 0.00 | 0.00 | yes |
| `loose` | pass | 380.98 | 190.48 | 1.133 | 0.00 | 3.98 | 0.05% | 2.47% | 0.00 | 0.00 | **no** |
| `lvltim` | pass | 380.78 | 190.44 | 1.106 | 0.00 | 3.98 | 0.00% | 0.00% | 0.00 | 0.00 | yes |

The baseline row is the reference itself (zero by construction). A blank delta means the control or the baseline did not pass, so there is nothing to compare.

## The probe at its last point

`probe_slow100ms_max` saves the ring (`ro1` to `ro5`), buffer (`ob0`, `ob1`, `oscb`) and divider (`tm`, `ts`, `tq`, `chopb`) nodes beside the bench signals. Its waveform has 472512 points and ends at 42.4934 ms, VDD 0.510 V. Over its last 200 us the samples come 0.199 to 100.0 ns apart (705 gaps under 1 ns of 3752), so the solver was cutting its step there.

| node | last (V) | min (V) | max (V) | rises in the last 200 us | falls in the last 200 us | first rise (ms) |
|---|---|---|---|---|---|---|
| `v(xdut.osc)` | -0.0002 | -0.0047 | 0.5125 | 11 | 12 | 21.599 |
| `v(chop)` | 0.5099 | -0.0020 | 0.5108 | 6 | 6 | 21.789 |
| `v(p1)` | 0.0000 | -0.0053 | 0.5169 | 2 | 2 | 21.248 |
| `v(p2)` | 0.5099 | -0.0051 | 0.5157 | 2 | 2 | 21.248 |
| `v(p3)` | 0.0000 | -0.0053 | 0.5151 | 2 | 2 | 23.295 |
| `v(vdd)` | 0.5099 | 0.5075 | 0.5099 | 0 | 0 | 21.247 |
| `v(xdut.ro1)` | 0.1354 | -0.0042 | 0.5129 | 12 | 12 | 22.145 |
| `v(xdut.ro2)` | -0.0038 | -0.0047 | 0.5129 | 11 | 12 | 22.486 |
| `v(xdut.ro3)` | 0.5093 | -0.0044 | 0.5130 | 12 | 11 | 22.259 |
| `v(xdut.ro4)` | 0.0007 | -0.0043 | 0.5130 | 11 | 12 | 22.022 |
| `v(xdut.ro5)` | 0.4360 | -0.0043 | 0.5130 | 12 | 11 | 22.374 |
| `v(xdut.ob0)` | 0.2189 | -0.0001 | 0.5099 | 11 | 12 | 21.602 |
| `v(xdut.ob1)` | 0.3689 | -0.0001 | 0.5100 | 12 | 11 | 21.261 |
| `v(xdut.oscb)` | 0.5099 | -0.0078 | 0.5175 | 12 | 11 | 21.248 |
| `v(xdut.tm)` | 0.4208 | -0.0143 | 0.5203 | 6 | 5 | 21.607 |
| `v(xdut.ts)` | 0.0000 | -0.0095 | 0.5192 | 6 | 6 | 21.309 |
| `v(xdut.tq)` | 0.5099 | -0.0067 | 0.5129 | 6 | 6 | 21.933 |
| `v(xdut.chopb)` | 0.0000 | -0.0030 | 0.5153 | 6 | 6 | 21.248 |

`chop` first rises at 21.79 ms (VDD 0.261 V), so the clocks have run for 20.7 ms before the abort, and they toggled normally up to the end: 11 oscillator rises in the last 200 us. The last sample has 5 ring, buffer and divider nodes between the rails (`v(xdut.ro1)`, `v(xdut.ro5)`, `v(xdut.ob0)`, `v(xdut.ob1)`, `v(xdut.tm)`), a ring edge in flight, with the step cut to 0.2 ns. The quiet ramp runs at the full 100 ns step; the cuts begin where the ring starts and reach 0.2 ns by 35 ms. The waveform shows ordinary toggling to the last sample and a ring edge in flight there, so the abort is the solver failing to carry one ring edge at this supply.

Where the points went (median sample gap per band of the ramp):

| from (ms) | to (ms) | points | median gap | min gap | max gap |
|---|---|---|---|---|---|
| 0.00 | 10.00 | 100010 | 100.0 ns | 1.0 ns | 100.0 ns |
| 10.00 | 20.00 | 100000 | 100.0 ns | 100.0 ns | 100.0 ns |
| 20.00 | 25.00 | 50000 | 100.0 ns | 100.0 ns | 100.0 ns |
| 25.00 | 30.00 | 50446 | 100.0 ns | 2.6 ns | 100.0 ns |
| 30.00 | 35.00 | 56564 | 100.0 ns | 0.6 ns | 100.0 ns |
| 35.00 | 40.00 | 71838 | 100.0 ns | 0.2 ns | 100.0 ns |
| 40.00 | 41.00 | 16766 | 100.0 ns | 0.2 ns | 100.0 ns |
| 41.00 | 42.00 | 17785 | 100.0 ns | 0.2 ns | 100.0 ns |
| 42.00 | 42.40 | 7397 | 100.0 ns | 0.2 ns | 100.0 ns |
| 42.40 | 42.49 | 1672 | 100.0 ns | 0.2 ns | 100.0 ns |
| 42.49 | 42.49 | 33 | 100.0 ns | 100.0 ns | 100.0 ns |

## Runs

| submission | fleet job | returned | instance | runner klt | state |
|---|---|---|---|---|---|
| fast10us-job0 | - | 0 | - | - | batch_no_capacity |
| fast10us-job1 | - | 0 | - | - | batch_no_capacity |
| fast10us-job2 | klt-sim-4c17651bd151 | 8 | c6i.4xlarge | 0.10.0 | fleet report returned |
| slow100ms-job0 | - | 0 | - | - | batch_no_capacity |
| slow100ms-job1 | klt-sim-786af370793b | 9 | c7i.4xlarge | 0.10.0 | fleet report returned |

## Reproducing

```sh
python3 sim/clock-gen/slowramp.py submit sim/clock-gen/_build/slowramp
python3 sim/clock-gen/slowramp.py collect sim/clock-gen/_build/slowramp
python3 sim/clock-gen/slowramp.py probe sim/clock-gen/_build/slowramp
```

Decks, logs, graded results, fleet reports and the last 0.5 ms of the probe's waveform are in [`2026-12-29-tt-slow-ramp-solver-variants/`](2026-12-29-tt-slow-ramp-solver-variants/).
