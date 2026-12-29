# Clock generator at tt on 2 supply waveforms (`fast10us`, `brownout`), 2026-12-29-tt-two-steps

> **PARTIAL RECORD: 4 of 6 units have results; 4 passes, 0 within limits.**

A unit passes only if its transient reached the stated stop time and every full chop period of every steady window met the counting conditions below; a unit that passes can still miss a declared limit (timing or current), which is listed as a miss.

`tt` schematic-level results at 27 C and 1.20 V, from a discharged rail (`uic`, with no external clock, reset, `.ic`, `.nodeset` or forced bias). **Mismatch was not sampled**, no other corner or temperature was run, and there are no layout parasitics. No spec row or bound is graded here; the current is compared with the design note's budget as a number, not as a verdict.

## Circuit and load

- Generator (`design/clock_gen.spice`): five-stage capacitor-loaded ring, C2MOS divide-by-two and one-hot phase counter. Netlist SHA-256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`.
- Load (`design/ptat_ctat_core.spice`): each switch gate is represented by a MOSFET of the core device's size, with drain, source and bulk tied to its rail. `chop` drives eight 4/0.3 PMOS and eight 2/0.3 NMOS gates. Each phase drives three 2/0.3 NMOS gates. The four replica complement inverters drive the corresponding complement gates from their separately measured supply `ldd`. Core netlist SHA-256 `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a`.

## Conditions, written down before the runs (`sim/clock-gen/run.py`)

- Supply `fast10us`: VDD PWL 0 us: 0 V, 10 us: 1.2 V. Stop 1.1100 ms; steady windows: steady [0.1100, 1.1100] ms. The last window is the measurement window.
- Supply `slow100ms`: VDD PWL 0 us: 0 V, 100 ms: 1.2 V. Stop 101.1000 ms; steady windows: steady [100.1000, 101.1000] ms. The last window is the measurement window.
- Supply `brownout`: VDD PWL 0 us: 0 V, 10 us: 1.2 V, 310 us: 1.2 V, 310.1 us: 0.3 V, 410.1 us: 0.3 V, 417.6 us: 1.2 V (a 100 ns fall to 0.3 V, 100 us at the bottom, back at 0.12 V/us). Stop 1.5176 ms; steady windows: predip [0.1100, 0.3100] ms, recovered [0.5176, 1.5176] ms. The last window is the measurement window.
- Counting: a signal is high after rising through 0.65 V and low after falling through 0.55 V (linear interpolation between samples); `osc`, `chop`, `p1`, `p2`, `p3` and `vdd` are saved. Over every full chop period in a steady window: exactly 2 oscillator rising crossings, one in each chop half; exactly 2 phase crossings, all within 100 ns before or 1 us after the chop rising crossing; exactly one phase high; and the high phase advancing p1 -> p2 -> p3 -> p1. The oscillator node is `xdut.osc`.
- Sustained clocks: the maximum time without a rising crossing is 5 us for `osc` and 10 us for `chop` (two nominal periods each). Steady-window endpoints also bound the first and last gaps.
- Startup time runs from the instant VDD first reaches 1.20 V to the earliest chop rise that begins sustained clocks. For `brownout`, recovery measures from the instant VDD is back at 1.20 V. `first valid` searches from 0 s. Each search requires at least 3 consecutive full chop periods in phase order (one full phase cycle). From the selected rise through the next dip or the stop time, every full chop period must count in phase order and both clocks must meet the gap limits, including the interval after the last rise.
- Handover timing: each phase's crossings of VDD/2 = 0.6 V are interpolated. Around every chop rising crossing of a steady window (from 100 ns before it to 1 us after it), overlap is the time two or more phases are above VDD/2 and dead time the time none is. Limits adopted from the first cut's candidates: overlap <= 1 ns and dead time <= 5 ns. A handover counts as resolved only if no two of its samples are further apart than the unit's tick (0.5 ns at `max`, 0.25 ns at `half`). New decks apply an isolated PULSE over the last 20 us of every steady window. The worst values are over the handovers in that stretch only (the `handovers` column), not the whole window. A window must resolve p1 -> p2, p2 -> p3 and p3 -> p1, with exactly one phase high at each endpoint. Over the whole window, the longest run of consecutive samples with no phase, or two or more, above VDD/2 is a lower bound on dead time or overlap, and one over its limit is a miss. The limits are shown met only if the whole window is sampled at the tick; otherwise a unit with no miss is not counted as within limits.
- Steps: the maximum step is 20 ns at `max` and 10 ns at `half` on the fast ramp and the brownout, and 100 ns and 50 ns on the slow ramp.
- Convergence tolerances between `max` and `half`: |df|/f <= 1 %, |dI|/I <= 2 % and |d overlap|, |d dead time| <= 0.2 ns.
- Solver settings from the archived decks: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` in `fast10us_max` `fast10us_half` `brownout_max` `brownout_half`.
- Waveforms must cover both window endpoints and stay within the sampling bound reported for each unit below. A startup, first-valid or recovery time is claimed only if the waveform covers its interval at that bound and the saved VDD follows the supply within 2 mV.

## Run inputs

| unit | backend | job | instance | ngspice | IHP-Open-PDK | max step (ns) | tick (ns) | fine interval (us) |
|---|---|---|---|---|---|---|---|---|
| `fast10us_max` | local-parallel | - | - | 47 | 0.3.0 | 20 | 0.5 | 20.000 |
| `fast10us_half` | local-parallel | - | - | 47 | 0.3.0 | 10 | 0.25 | 20.000 |
| `brownout_max` | local-parallel | - | - | 47 | 0.3.0 | 20 | 0.5 | 20.000 |
| `brownout_half` | local-parallel | - | - | 47 | 0.3.0 | 10 | 0.25 | 20.000 |

| unit | generator netlist SHA-256 | core netlist SHA-256 | deck SHA-256 |
|---|---|---|---|
| `fast10us_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `e7ac4a17827a0a63e327b425cc5a48600367b82085924cfad264228437f2e1af` |
| `fast10us_half` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `5157fcb8c2f9578bcca74ae5140369768a15231e20d21820cb4dfaeb309d300e` |
| `brownout_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `35f56fa0e2c296f4d30940893adcb9f9d25daea6309dfafca5b2573fbce34692` |
| `brownout_half` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `999fb0da41231ca71584048f09bd90c5c4cab80db2ff168c6072358b91967ec0` |

## Results

| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | periods | startup | first valid from 0 s | recovery after the dip | I_VDD (uA) | I_load (uA) | I_gen (uA) | misses
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `fast10us_max` | 1 | 411845 | 1721 | 381.14 | 190.57 | 190 | 11.234 us (VDD 1.20 V) | 21.234 us (VDD 1.20 V) | - | 1.163 | 0.054 | 1.108 | current 1.108uA |
| `fast10us_half` | 1 | 684199 | 2136 | 379.15 | 189.58 | 189 | 11.340 us (VDD 1.20 V) | 21.340 us (VDD 1.20 V) | - | 1.152 | 0.054 | 1.098 | current 1.098uA |
| `brownout_max` | 1 | 702478 | 1631 | 381.14 | 190.57 | 190 | 11.234 us (VDD 1.20 V) | 21.234 us (VDD 1.20 V) | 11.248 us (VDD 1.20 V) | 1.163 | 0.054 | 1.108 | current 1.108uA |
| `brownout_half` | 1 | 1227891 | 2317 | 379.15 | 189.58 | 188 | 11.340 us (VDD 1.20 V) | 21.340 us (VDD 1.20 V) | 10.277 us (VDD 1.20 V) | 1.152 | 0.054 | 1.098 | current 1.098uA |

I_VDD is the whole bench's supply current averaged over the measurement window; I_load the four load inverters' share through `Vld`; I_gen = I_VDD - I_load, the loaded generator with the core's switch-gate charge included and the load inverters' own current left out. `first valid` is where the clocks first count from the discharged rail, with VDD there; `startup` runs from the rail.

- **`slow100ms` was not run in this campaign.** Its recorded result stands: `2026-12-28-tt-three-waveforms` aborted at 42.49 ms (`max`) and 50.80 ms (`half`), `Timestep too small`, and no solver variant in `2026-12-29-tt-slow-ramp-solver-variants` completes it. It is a failure, not a measurement.

### Handover timing

| unit | window | handovers | resolved | worst overlap (ns) | worst dead time (ns) | max sample gap at a handover (ns) | transitions without a resolved measurement | seen over the whole window: overlap / dead time (ns, lower bounds) | whole window at the tick |
|---|---|---|---|---|---|---|---|---|---|
| `fast10us_max` | steady | 4 | 4 | 0.000 | 3.985 | 0.248 | none | 0.000 / 3.978 | no |
| `fast10us_half` | steady | 4 | 4 | 0.000 | 3.978 | 0.125 | none | 0.000 / 3.976 | no |
| `brownout_max` | predip | 3 | 3 | 0.000 | 3.976 | 0.222 | none | 0.000 / 3.976 | no |
| `brownout_max` | recovered | 4 | 4 | 0.000 | 3.971 | 0.249 | none | 0.000 / 3.974 | no |
| `brownout_half` | predip | 4 | 4 | 0.000 | 3.977 | 0.126 | none | 0.000 / 3.975 | no |
| `brownout_half` | recovered | 4 | 4 | 0.000 | 3.979 | 0.126 | none | 0.000 / 3.981 | no |

### Maximum step against half

| wave | window | f_osc max (kHz) | f_osc half (kHz) | df/f | I_gen max (uA) | I_gen half (uA) | dI/I | overlap max / half (ns) | dead max / half (ns) | within the tolerances |
|---|---|---|---|---|---|---|---|---|---|---|
| `fast10us` | steady | 381.14 | 379.15 | -0.52% | 1.108 | 1.098 | -0.90% | 0.000 / 0.000 | 3.985 / 3.978 | yes |
| `brownout` | predip | 381.14 | 379.15 | -0.52% | 1.108 | 1.098 | -0.92% | 0.000 / 0.000 | 3.976 / 3.977 | yes |
| `brownout` | recovered | 381.14 | 379.15 | -0.52% | 1.108 | 1.098 | -0.92% | 0.000 / 0.000 | 3.971 / 3.979 | yes |

The last column is one decision per wave over every window. `yes` means every comparison was made and passed; `no` means the two steps disagree by more than a declared tolerance; `-` means evidence is missing (a unit did not pass, or a window lacks timing for all three transitions) and none of the comparisons made failed. A pair with different or unknown run conditions is unassessed. The frequency and current columns are those of the measurement window.

### Brown-out

| unit | startup before the dip | phases high at the bottom (level, V) | chop rises during the dip | periods after the return | bad periods after the return | phase sequence after the return | recovery |
|---|---|---|---|---|---|---|---|
| `brownout_max` | 11.234 us (VDD 1.20 V) | 0.00, 0.30, 0.00 | 2 | 209 | 2 | [0, 1, 2, 0, 1, 2] | 11.248 us (VDD 1.20 V) |
| `brownout_half` | 11.340 us (VDD 1.20 V) | 0.30, 0.00, 0.00 | 2 | 207 | 1 | [0, 1, 2, 0, 1, 2] | 10.277 us (VDD 1.20 V) |

The phases are read at the end of the dip, just before VDD returns. A bad period after the return is one that fails a per-period counting condition, zero or several phases high included.

### Current against the design-note budget

| unit | I_gen (uA) | against the 1.0 uA budget |
|---|---|---|
| `fast10us_max` | 1.108 | over by 108 nA (miss) |
| `fast10us_half` | 1.098 | over by 98 nA (miss) |
| `brownout_max` | 1.108 | over by 108 nA (miss) |
| `brownout_half` | 1.098 | over by 98 nA (miss) |

The budget of `design/ptat_ctat_core-note.md` is for the oscillator and divider alone at 1.20 V and 27 C. The load's gate charge is included, the load inverters' own current is not. A comparison, not a spec verdict.

## Reproducing

With the recorded sources, simulator and PDK, set `PDK_ROOT` to the installed root. Use fresh output directories to regenerate the recorded attempts.

```sh
CLOCK_GEN_SOLVER='rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9' python3 sim/clock-gen/run.py submit sim/clock-gen/_build/replay-1 '^(fast10us_max|fast10us_half|brownout_max|brownout_half)$' --local
```

The exact input decks and logs are in [`2026-12-29-tt-two-steps/`](2026-12-29-tt-two-steps/). To replay a deck directly, decompress it into a scratch directory and run `ngspice -b <deck>` from that directory.
