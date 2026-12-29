# Temperature core on the real clock generator, 2026-12-29-tt-real-clock-fleet

> **WITHIN TOLERANCE: core on `design/clock_gen.spice` against frequency-matched ideal clocks, tolerance +/-1 mV on PTAT and CTAT.**

`tt`, 27 C, 1.20 V, schematic level, one point. **Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded.

## Inputs

- `design/ptat_ctat_core.spice` source SHA-256 `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a`. Embedded circuit SHA-256 `a2fa3c0e7bc12ecd09982da09c5caf9875b2ffacea078a9e94eb9bce5958ec7e`.
- `design/por_vref.spice` source SHA-256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`. Embedded circuit SHA-256 mixed inputs (real, matched, nominal: `b7da6a150301762703cd7376105babe83822ef0d342642fe77a11a38b8151f4e`; real_selft0, matched_selft0, nominal_selft0: `d9ef2231e78a4156cdc0e76b7cecf72fe31af1333cee04ebf8e1b0766c81063d`).
- `design/clock_gen.spice` source SHA-256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`. Embedded circuit SHA-256 `389270785282e2daf73db26b0323f74f085a380941e8368f7a23f110dcdbb98f`.
- The embedded reference in the `selft0` units includes the `selft=0` edits.
- Deck `.options` `rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9`.
- Fleet job `klt-sim-9333c5551bb7` on `c7i.4xlarge`.

## Provenance

- Job `klt-sim-9333c5551bb7` (`batch-receipt.json`): launched 2026-12-29T02:48:25.880426+00:00, completed 2026-12-29T02:57:17.573688+00:00.
- ngspice wrote the raw files at Tue Dec 29 02:48:33  2026 (each raw header's `Date`), inside the job's launch-to-completion window.
- Each waveform was reduced only after its bytes matched a recorded SHA-256 (the fleet report (runner klt 0.10.0) carries none; the collecting runner's `unit.json` beside each raw, which also names the deck, gives one for matched, matched_selft0, nominal, nominal_selft0, real, real_selft0). The report, `unit.json` files and `batch-receipt.json` are archived, and `check` verifies every waveform and deck again.

## Conditions, written down before the run (`sim/temp-core/realclock.py`)

VDD 0 to 1.2 V in 10 us, `uic`, stop 1.01 ms, maximum step 20 ns. Averages over the last 8 whole cancellation sequences (p1 rise to p1 rise). Chop pulses and phase rotation must be present in both windows and through the final partial sequence. Ideal chop periods: matched 5.2466 us (190.60 kHz), nominal 5 us. The matched comparison is graded.

## Runs

| unit | verified chop rises | chop period (us) | PTAT (V) | CTAT (V) | PTAT change from the previous window (mV) | CTAT change (mV) | I_VDD (uA) | wall (s) | problem |
|---|---|---|---|---|---|---|---|---|---|
| `real` | 51 | 5.2460 | 0.609609 | 0.718635 | +0.002 | +0.000 | 12.085 | 502 | - |
| `matched` | 49 | 5.2466 | 0.609822 | 0.718638 | -0.008 | -0.000 | 11.011 | 92 | - |
| `nominal` | 49 | 5.0000 | 0.609844 | 0.718640 | +0.000 | +0.000 | 11.015 | 91 | - |
| `real_selft0` | 51 | 5.2460 | 0.609609 | 0.718635 | -0.000 | +0.000 | 12.086 | 501 | - |
| `matched_selft0` | 49 | 5.2466 | 0.609822 | 0.718638 | -0.008 | -0.000 | 11.011 | 92 | - |
| `nominal_selft0` | 49 | 5.0000 | 0.609844 | 0.718640 | -0.000 | -0.000 | 11.015 | 91 | - |

## Real minus ideal

| reference | model | PTAT (mV) | CTAT (mV) | within 1 mV |
|---|---|---|---|---|
| matched | default | -0.212 | -0.004 | yes |
| nominal | default | -0.235 | -0.006 | yes (not graded) |

## Supply current

I_VDD with the real generator is 1.075 uA more than with matched ideal clocks (ideal sources cost VDD nothing), against the 1.0 uA oscillator-and-divider budget at 1.20 V, 27 C: **over (miss)**. It includes the charge of the core's switch gates.

## Reproducing

Recompute the sequence checks and averages from the archived waveforms.

```sh
python3 sim/temp-core/realclock.py check sim/temp-core/records/2026-12-29-tt-real-clock-fleet
```

To run the decks again with the same backend, use a fresh output directory.

```sh
python3 sim/temp-core/realclock.py submit sim/temp-core/_build/realclock
python3 sim/temp-core/realclock.py check sim/temp-core/_build/realclock
```

The submitted inputs, returned waveforms, logs and simulator report are in [`2026-12-29-tt-real-clock-fleet/`](2026-12-29-tt-real-clock-fleet/).
