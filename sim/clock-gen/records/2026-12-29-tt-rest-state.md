# The clock_gen ring's rest state at tt, 2026-12-29-tt-rest-state

> **The ring has no stable rest point: at every supply measured (0.3 to 1.32 V), its rest point carries an unstable pole pair, for the design's ring and for the control's alike; the control, its startup path removed, oscillates anyway before its solver aborts.**

Small-signal analyses of `design/clock_gen.spice` at `tt`, 27 C, schematic level, ngspice-47, IHP-Open-PDK 0.3.0, `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9`. **Mismatch was not sampled**. Each deck is built from the netlist's own device lines by `sim/clock-gen/stuck.py`; they are not transient startup runs and force nothing in the main bench. No spec row is graded.

## Stage curves

Each stage type drives the gates it drives in the ring; the input is swept in 0.02 mV steps. V_IL and V_IH are the inputs where the stage's gain magnitude is one, V_OH and V_OL its output there, V_M where output meets input.

| stage | VDD (V) | V_OH (V) | V_IL (V) | V_M (V) | V_IH (V) | V_OL (V) | max gain | gain at V_M |
|---|---|---|---|---|---|---|---|---|
| `asym` | 0.3 | 0.2870 | 0.0437 | 0.0615 | 0.0756 | 0.0125 | 160.9 | 14.3 |
| `sym` | 0.3 | 0.2870 | 0.0436 | 0.0613 | 0.0753 | 0.0125 | 193.5 | 14.5 |
| `asym` | 1.08 | 1.0114 | 0.3406 | 0.4154 | 0.4701 | 0.0722 | 137.9 | 121.7 |
| `sym` | 1.08 | 1.0088 | 0.3536 | 0.4258 | 0.4837 | 0.0731 | 149.2 | 133.5 |
| `asym` | 1.2 | 1.1187 | 0.3765 | 0.4661 | 0.5294 | 0.0871 | 133.6 | 118.9 |
| `sym` | 1.2 | 1.1151 | 0.3930 | 0.4792 | 0.5464 | 0.0881 | 143.1 | 128.9 |
| `asym` | 1.32 | 1.2255 | 0.4111 | 0.5163 | 0.5882 | 0.1028 | 129.3 | 116.1 |
| `sym` | 1.32 | 1.2209 | 0.4312 | 0.5321 | 0.6088 | 0.1040 | 137.2 | 124.7 |

Noise margins of each adjacent pair (driver -> receiver): high = V_OH(driver) - V_IH(receiver), low = V_IL(receiver) - V_OL(driver). A pair without a band has no margin.

| VDD (V) | pair | high margin (V) | low margin (V) |
|---|---|---|---|
| 0.3 | `sym->asym` | 0.2114 | 0.0312 |
| 0.3 | `asym->sym` | 0.2117 | 0.0312 |
| 0.3 | `sym->sym` | 0.2116 | 0.0311 |
| 1.08 | `sym->asym` | 0.5386 | 0.2675 |
| 1.08 | `asym->sym` | 0.5277 | 0.2815 |
| 1.08 | `sym->sym` | 0.5250 | 0.2805 |
| 1.2 | `sym->asym` | 0.5857 | 0.2884 |
| 1.2 | `asym->sym` | 0.5722 | 0.3060 |
| 1.2 | `sym->sym` | 0.5687 | 0.3049 |
| 1.32 | `sym->asym` | 0.6327 | 0.3070 |
| 1.32 | `asym->sym` | 0.6168 | 0.3285 |
| 1.32 | `sym->sym` | 0.6121 | 0.3272 |

## Loop gain at the rest point

The loop is closed at DC through a 0 V source between stage 5's output and stage 1's gate; `.op` is the closed ring's rest point (node volts below). H = V(return)/V(inject) is swept from 1 Hz to 1 GHz. `encirclements` counts the clockwise turns of H - 1 about the origin on the Nyquist plot: the number of unstable poles of the closed ring. `|H| at DC` is the loop gain at 1 Hz; the first positive-real crossing is where the plot passes +1.

| ring | VDD (V) | ro1 (V) | ro2 (V) | ro3 (V) | ro4 (V) | ro5 (V) | \|H\| at DC | first +real crossing | \|H\| there | unstable poles |
|---|---|---|---|---|---|---|---|---|---|---|
| `full` | 0.3 | 0.0616 | 0.0613 | 0.0613 | 0.0613 | 0.0613 | 652 k | 277 Hz | 222 k | 2 |
| `nostartup` | 0.3 | 0.0613 | 0.0613 | 0.0613 | 0.0613 | 0.0613 | 657 k | 277 Hz | 224 k | 2 |
| `full` | 0.35 | 0.0853 | 0.0851 | 0.0851 | 0.0851 | 0.0851 | 57.1 M | 249 Hz | 19.1 M | 2 |
| `nostartup` | 0.35 | 0.0851 | 0.0851 | 0.0851 | 0.0851 | 0.0851 | 58.9 M | 248 Hz | 19.7 M | 2 |
| `full` | 0.4 | 0.1095 | 0.1094 | 0.1094 | 0.1094 | 0.1094 | 12.5 G | 172 Hz | 3.97 G | 2 |
| `nostartup` | 0.4 | 0.1094 | 0.1094 | 0.1094 | 0.1094 | 0.1094 | 13.7 G | 168 Hz | 4.38 G | 2 |
| `full` | 0.45 | 0.1338 | 0.1338 | 0.1338 | 0.1338 | 0.1338 | 235 G | 176 Hz | 69.9 G | 2 |
| `nostartup` | 0.45 | 0.1338 | 0.1338 | 0.1338 | 0.1338 | 0.1338 | 281 G | 169 Hz | 84.1 G | 2 |
| `full` | 0.5 | 0.1576 | 0.1580 | 0.1580 | 0.1580 | 0.1580 | 281 G | 290 Hz | 81.1 G | 2 |
| `nostartup` | 0.5 | 0.1580 | 0.1580 | 0.1580 | 0.1580 | 0.1580 | 341 G | 276 Hz | 99.1 G | 2 |
| `full` | 0.6 | 0.2043 | 0.2058 | 0.2058 | 0.2058 | 0.2058 | 151 G | 736 Hz | 43.6 G | 2 |
| `nostartup` | 0.6 | 0.2058 | 0.2058 | 0.2058 | 0.2058 | 0.2058 | 179 G | 703 Hz | 52.1 G | 2 |
| `full` | 0.7 | 0.2497 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 93.6 G | 1.4 kHz | 27.2 G | 2 |
| `nostartup` | 0.7 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 0.2527 | 108 G | 1.34 kHz | 31.8 G | 2 |
| `full` | 0.8 | 0.2942 | 0.2990 | 0.2990 | 0.2990 | 0.2990 | 69.1 G | 2.22 kHz | 20.2 G | 2 |
| `nostartup` | 0.8 | 0.2990 | 0.2990 | 0.2990 | 0.2990 | 0.2990 | 78.7 G | 2.13 kHz | 23.1 G | 2 |
| `full` | 0.9 | 0.3380 | 0.3447 | 0.3447 | 0.3447 | 0.3447 | 56 G | 3.12 kHz | 16.4 G | 2 |
| `nostartup` | 0.9 | 0.3447 | 0.3447 | 0.3447 | 0.3447 | 0.3447 | 63 G | 3 kHz | 18.5 G | 2 |
| `full` | 1 | 0.3811 | 0.3899 | 0.3899 | 0.3899 | 0.3900 | 47.5 G | 4.08 kHz | 13.9 G | 2 |
| `nostartup` | 1 | 0.3899 | 0.3899 | 0.3899 | 0.3899 | 0.3899 | 52.9 G | 3.93 kHz | 15.6 G | 2 |
| `full` | 1.08 | 0.4153 | 0.4258 | 0.4258 | 0.4258 | 0.4259 | 42.4 G | 4.88 kHz | 12.4 G | 2 |
| `nostartup` | 1.08 | 0.4258 | 0.4258 | 0.4258 | 0.4258 | 0.4258 | 46.8 G | 4.71 kHz | 13.8 G | 2 |
| `full` | 1.2 | 0.4660 | 0.4792 | 0.4792 | 0.4792 | 0.4793 | 36.2 G | 6.13 kHz | 10.6 G | 2 |
| `nostartup` | 1.2 | 0.4792 | 0.4792 | 0.4792 | 0.4792 | 0.4792 | 39.6 G | 5.91 kHz | 11.6 G | 2 |
| `full` | 1.32 | 0.5162 | 0.5321 | 0.5321 | 0.5321 | 0.5323 | 31 G | 7.4 kHz | 9.1 G | 2 |
| `nostartup` | 1.32 | 0.5321 | 0.5321 | 0.5321 | 0.5321 | 0.5321 | 33.7 G | 7.15 kHz | 9.91 G | 2 |

`nostartup` is the control's ring (first stage made like the other four); `full` is the design's.

## The negative control's waveform

`nostartup_fast10us_max` ran here with `run.py`'s deck (backend local; the archived fleet run of 2026-12-28 stopped at the same place: 27869 points, t_last 0.0001859611 s). It did not complete: doAnalyses: TRAN:  Timestep too small; time = 0.000185961, timestep = 2.5e-20: trouble with node "xdut.ro2". Up to its last sample, t_last = 0.0001859611 s, 27869 points:

- First counting chop rise from 0 s: 21.374 us (VDD 1.20 V).
- From there to t_last: counts (0 problems over 30 chop periods); f_osc 377 kHz, f_chop 188 kHz; phase order [0, 1, 2, 0, 1, 2, 0, 1, 2]....

## Reproducing

Set `PDK_ROOT` to the installed IHP-Open-PDK root; every deck runs here in seconds to minutes.

```sh
python3 sim/clock-gen/stuck.py local sim/clock-gen/_build/rest-state
python3 sim/clock-gen/stuck.py record sim/clock-gen/_build/rest-state 2026-12-29-tt-rest-state
```

The decks, their logs and the numbers are in [`2026-12-29-tt-rest-state/`](2026-12-29-tt-rest-state/).
