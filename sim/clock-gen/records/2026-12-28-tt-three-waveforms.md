# Clock generator at tt on three supply waveforms, 2026-12-28-tt-three-waveforms

> **FAIL: 2 of 6 units reach their stop time and count by two; 0 of those stay inside the declared limits.**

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
- Startup time: from the instant VDD first reaches 1.20 V to the first chop rising crossing after which every full chop period up to the next supply event counts. For `brownout` the recovery time runs the same way from the instant VDD is back at 1.20 V. `first valid` is the same search from 0 s, which on the slow ramp finds the crossing where the clocks first count, below the rail.
- Handover timing: each phase's crossings of VDD/2 = 0.6 V are interpolated. Around every chop rising crossing of a steady window (from 100 ns before it to 1 us after it), overlap is the time two or more phases are above VDD/2 and dead time the time none is. Limits adopted from the first cut's candidates: overlap <= 1 ns and dead time <= 5 ns. A handover counts as resolved only if no two of its samples are further apart than the unit's tick (0.5 ns at `max`, 0.25 ns at `half`), which an isolated PULSE source enforces over the last 10 us of every steady window.
- Steps: the maximum step is 20 ns at `max` and 10 ns at `half` on the fast ramp and the brownout, and 100 ns and 50 ns on the slow ramp; nothing else differs between the two steps of a waveform.
- Convergence tolerances between `max` and `half`: |df|/f <= 1 %, |dI|/I <= 2 % and |d overlap|, |d dead time| <= 0.2 ns.
- Solver settings from the archived decks: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` in `fast10us_max` `fast10us_half` `slow100ms_max` `slow100ms_half` `brownout_max` `brownout_half` `nostartup_fast10us_max`.
- Waveforms must cover both window endpoints and stay within the sampling bound reported for each unit below.

## Run inputs

| unit | backend | job | instance | ngspice | IHP-Open-PDK | max step (ns) | tick (ns) |
|---|---|---|---|---|---|---|---|
| `fast10us_max` | batch | klt-sim-46ca91bfc83e | m6i.4xlarge | 47 | 0.3.0 | 20 | 0.5 |
| `fast10us_half` | batch | klt-sim-46ca91bfc83e | m6i.4xlarge | 47 | 0.3.0 | 10 | 0.25 |
| `slow100ms_max` | batch | klt-sim-46ca91bfc83e | m6i.4xlarge | 47 | 0.3.0 | 100 | 0.5 |
| `slow100ms_half` | batch | klt-sim-46ca91bfc83e | m6i.4xlarge | 47 | 0.3.0 | 50 | 0.25 |
| `brownout_max` | batch | klt-sim-46ca91bfc83e | m6i.4xlarge | 47 | 0.3.0 | 20 | 0.5 |
| `brownout_half` | batch | klt-sim-46ca91bfc83e | m6i.4xlarge | 47 | 0.3.0 | 10 | 0.25 |

| unit | generator netlist SHA-256 | core netlist SHA-256 | deck SHA-256 |
|---|---|---|---|
| `fast10us_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `a5b643a56d539b1accf1869e00c0aed7225889ecbcaef9d27bd424870903d191` |
| `fast10us_half` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `03c972eca7a2d5e14b3b738e62661bf6fb7219a755162c144ea85dc5ba61bd01` |
| `slow100ms_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `183adf669f327e17ef28aa6d3ccbce70d6d60bba1597ecb3138a2b4e699729d6` |
| `slow100ms_half` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `b38f3b18937457283a099b14372a696c41c4d440328fbe323400c44bd45ef42e` |
| `brownout_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `cb4669e733638af2a71dff315da147689a57fc3a1e97ddbba79e6c01631be002` |
| `brownout_half` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `d3d50478f7772c0a8c47f196a992df0482adce5758a2161c440f48c1e3a71a27` |

## Results

| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | periods | startup | first valid from 0 s | recovery after the dip | I_VDD (uA) | I_load (uA) | I_gen (uA) | misses
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `fast10us_max` | 1 | 293183 | 529 | 381.19 | 190.60 | 190 | 11.234 us (VDD 1.20 V) | 21.234 us (VDD 1.20 V) | - | 1.164 | 0.054 | 1.109 | current 1.109uA |
| `fast10us_half` | 1 | 445936 | 660 | 379.18 | 189.59 | 189 | 11.340 us (VDD 1.20 V) | 21.340 us (VDD 1.20 V) | - | 1.153 | 0.054 | 1.099 | current 1.099uA |
| `slow100ms_max` | 0 | 472512 | 592 | - | - | - | not valid | not valid | - | - | - | - | - |
| `slow100ms_half` | 0 | 1169148 | 1500 | - | - | - | not valid | not valid | - | - | - | - | - |
| `brownout_max` | 0 | - | 3300 | - | - | - | not valid | not valid | not valid | - | - | - | - |
| `brownout_half` | 0 | - | 3300 | - | - | - | not valid | not valid | not valid | - | - | - | - |

I_VDD is the whole bench's supply current averaged over the measurement window; I_load the four load inverters' share through `Vld`; I_gen = I_VDD - I_load, the loaded generator with the core's switch-gate charge included and the load inverters' own current left out. `first valid` is where the clocks first count from the discharged rail, with VDD there; `startup` runs from the rail.

- **`slow100ms_max` did not pass.** did not reach the stop time 0.1011 s: last point 0.04249336. ngspice reported an aborted analysis. Solver message `doAnalyses: TRAN:  Timestep too small; time = 0.0424934, timestep = 1.25e-19: trouble with node "xdut.ro2"`.
- **`slow100ms_half` did not pass.** did not reach the stop time 0.1011 s: last point 0.05079575. ngspice reported an aborted analysis. Solver message `doAnalyses: TRAN:  Timestep too small; time = 0.0507957, timestep = 6.25e-20: trouble with node "xdut.oscb"`.
- **`brownout_max` did not pass.** did not reach the stop time 0.0015176 s: last point None. ngspice exited with status 124. no raw file. Solver message `ngspice was killed at the 3300 s timeout`.
- **`brownout_half` did not pass.** did not reach the stop time 0.0015176 s: last point None. ngspice exited with status 124. no raw file. Solver message `ngspice was killed at the 3300 s timeout`.

### Handover timing

| unit | window | handovers | resolved | worst overlap (ns) | worst dead time (ns) | max sample gap at a handover (ns) |
|---|---|---|---|---|---|---|
| `fast10us_max` | steady | 2 | 2 | 0.000 | 3.981 | 0.246 |
| `fast10us_half` | steady | 2 | 2 | 0.000 | 3.619 | 0.110 |

### Maximum step against half

| wave | f_osc max (kHz) | f_osc half (kHz) | df/f | I_gen max (uA) | I_gen half (uA) | dI/I | overlap max / half (ns) | dead max / half (ns) | within the tolerances |
|---|---|---|---|---|---|---|---|---|---|
| `fast10us` | 381.19 | 379.18 | -0.53% | 1.109 | 1.099 | -0.95% | 0.000 / 0.000 | 3.981 / 3.619 | no |
| `slow100ms` | - | - | - | - | - | - | - / - | - / - | - |
| `brownout` | - | - | - | - | - | - | - / - | - / - | - |

A blank comparison means one of the two units did not pass, so there is nothing to compare; `no` means the two steps disagree by more than the declared tolerance.

### Brown-out

| unit | startup before the dip | phases high at the bottom (level, V) | chop rises during the dip | periods after the return | bad periods after the return | phase sequence after the return | recovery |
|---|---|---|---|---|---|---|---|
| `brownout_max` | not valid | - | - | - | - | - | not valid |
| `brownout_half` | not valid | - | - | - | - | - | not valid |

The phases are read at the end of the dip, just before VDD returns. A bad period after the return is one that fails any counting condition, zero or several phases high included.

### Negative control: the startup path disabled

`nostartup_fast10us_max` is the same deck with the first ring stage made like the other four (NMOS 0.15 um instead of 0.18 um), so the ring has no built-in asymmetry to leave its metastable point. Netlist SHA-256 `d5eea93b0d2b5603298f4046536db753fdc74ffb4c49253ef28bd52ce11380f5`. It did not finish: doAnalyses: TRAN:  Timestep too small; time = 0.000185961, timestep = 2.5e-20: trouble with node "xdut.ro2". This control is reported, not graded: it shows what the checker does with a generator whose startup path is removed.

### Current against the design-note budget

| unit | I_gen (uA) | against the 1.0 uA budget |
|---|---|---|
| `fast10us_max` | 1.109 | over by 109 nA (miss) |
| `fast10us_half` | 1.099 | over by 99 nA (miss) |
| `slow100ms_max` | - | not measured |
| `slow100ms_half` | - | not measured |
| `brownout_max` | - | not measured |
| `brownout_half` | - | not measured |

The budget of `design/ptat_ctat_core-note.md` is for the oscillator and divider alone at 1.20 V and 27 C. The load's gate charge is included, the load inverters' own current is not. A comparison, not a spec verdict.

## Reproducing

Set `PDK_ROOT` to the installed IHP-Open-PDK root and use a fresh output directory. The units ran through `klt sim`:

```sh
python3 sim/clock-gen/run.py submit sim/clock-gen/_build/replay
python3 sim/clock-gen/run.py check sim/clock-gen/_build/replay
```

`--local` after the output directory runs the same decks with the local backend instead. Single decks also run alone with `python3 sim/clock-gen/run.py local OUT WAVE STEP`. The archived report carries the fleet job, its instance type and the worker's PDK stamp.

The exact input decks and logs are in [`2026-12-28-tt-three-waveforms/`](2026-12-28-tt-three-waveforms/). To replay a deck directly, decompress it into a scratch directory and run `ngspice -b <deck>` from that directory.
