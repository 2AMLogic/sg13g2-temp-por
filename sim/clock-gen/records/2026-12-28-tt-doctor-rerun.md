# Clock generator TT feasibility, 2026-12-28-tt-doctor-rerun

> **FAIL: 2 of 3 units pass.**

`tt` schematic-level feasibility at 27 C and 1.20 V, starting from a discharged rail (`uic`, with no external clock, reset, `.ic`, `.nodeset` or forced bias). **Mismatch was not sampled**. Comparisons to the design note's current budget are informational.

## Circuit and load

- Generator (`design/clock_gen.spice`): five-stage capacitor-loaded ring, C2MOS divide-by-two and one-hot phase counter.
- Load (`design/ptat_ctat_core.spice`): each switch gate is represented by a MOSFET of the core device's size, with drain, source and bulk tied to its rail. `chop` drives eight 4/0.3 PMOS and eight 2/0.3 NMOS gates. Each phase drives three 2/0.3 NMOS gates. The four replica complement inverters drive the corresponding complement gates from their separately measured supply `ldd`.

## Conditions, written down before the runs (`sim/clock-gen/run.py`)

- Supply: a PWL ramp from 0 V to 1.20 V in 10 us (`fast10us`) or 100 ms (`slow100ms`), then flat. Stop time ramp + 100 us + 1 ms; the window is the last 1 ms, so it lies after VDD has reached 1.20 V: [0.11, 1.11] ms for the fast ramp and [100.10, 101.10] ms for the slow one.
- Counting: a signal is high after rising through 0.65 V and low after falling through 0.55 V (linear interpolation between samples); `osc`, `chop`, `p1`, `p2`, `p3` and `vdd` are saved. Over every full chop period in the window: exactly 2 oscillator rising crossings, one in each chop half; exactly 2 phase crossings, all within 100 ns before or 1 us after the chop rising crossing; exactly one phase high; and the high phase advancing p1 -> p2 -> p3 -> p1. The oscillator node is `xdut.osc`.
- Solver settings from the archived decks: `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` in `fast10us_max` `fast10us_half` `slow100ms_max`.
- Waveforms must cover both window endpoints and stay within the sampling bound reported for each unit below.

## Run inputs

| unit | ngspice | IHP-Open-PDK | transient step cap (ns) | window step bound (ns) |
|---|---|---|---|---|
| `fast10us_max` | 47 | 0.3.0 | 20 | 20 |
| `fast10us_half` | 47 | 0.3.0 | 10 | 10 |
| `slow100ms_max` | 47 | 0.3.0 | 200 | 50 |

| unit | generator netlist SHA-256 | core netlist SHA-256 | deck SHA-256 |
|---|---|---|---|
| `fast10us_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `37fa1e28f1287d7ca0048eabeb08b5046aec076d8408f02315003f61de02d4a0` |
| `fast10us_half` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `83fed0d44ee554c7ec16304aa7ca9d0bb0f5c244e1876f25f800ac17c4fb6245` |
| `slow100ms_max` | `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56` | `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a` | `22cfc7c8aa4bde7911855aba732329603442d2944eea1ea5808bbb927f93b45d` |

## Results

| unit | pass | points | wall (s) | f_osc (kHz) | f_chop (kHz) | I_VDD (uA) | I_load (uA) | I_gen (uA) | chop periods | max step in window (ns) | last phase edge after chop rise (ns) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `fast10us_max` | 1 | 174333 | 559 | 381.23 | 190.61 | 1.164 | 0.054 | 1.109 | 190 | 20.0 | 6 |
| `fast10us_half` | 1 | 207586 | 566 | 379.20 | 189.60 | 1.153 | 0.054 | 1.099 | 189 | 10.0 | 6 |
| `slow100ms_max` | 0 | 220422 | 327 | - | - | - | - | - | - | - | - |

I_VDD is the whole bench's supply current averaged over the window; I_load the four load inverters' share through `Vld`; I_gen = I_VDD - I_load. The count covers every full chop period in the window; the partial periods at the window edges are left out.

- **`slow100ms_max` did not pass.** did not reach the stop time 0.1011 s: last point 0.0356089104. ngspice exited with status -6. ngspice reported an aborted analysis. Solver message `doAnalyses: TRAN:  Timestep too small; time = 0.0356089, timestep = 2.5e-19: trouble with node "xdut.ob1"`.

### Fast ramp step comparison

Halving the maximum step changes oscillator frequency by -0.53 % and generator current by -0.97 %.

### Current against the design-note budget

The loaded generator draws 1.11 uA at 1.20 V and 27 C (`fast10us_max`), against the 1.0 uA budget of `design/ptat_ctat_core-note.md` for the oscillator and divider: over the budget by 109 nA. The load's gate charge is included, the load inverters' own current is not. A comparison, not a spec verdict.

## Reproducing

Set `PDK_ROOT` to the installed IHP-Open-PDK root. Run the units individually with ngspice and use a fresh output directory.

```sh
CLOCK_GEN_SOLVER='rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9' python3 sim/clock-gen/run.py local sim/clock-gen/_build/replay fast10us max
CLOCK_GEN_SOLVER='rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9' python3 sim/clock-gen/run.py local sim/clock-gen/_build/replay fast10us half
CLOCK_GEN_SOLVER='rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9' python3 sim/clock-gen/run.py local sim/clock-gen/_build/replay slow100ms max
python3 sim/clock-gen/run.py check sim/clock-gen/_build/replay
```

The exact input decks and logs are in [`2026-12-28-tt-doctor-rerun/`](2026-12-28-tt-doctor-rerun/). To replay a deck directly, decompress it into a scratch directory and run `ngspice -b <deck>` from that directory.\n