# Temperature core on the real clock generator, 2026-12-29-tt-real-clock

> **The original fleet averages are unverified.** The archived job lacks the raw waveforms needed to check the cancellation sequences.

The [local repeat](2026-12-29-tt-real-clock-local.md) uses the same six decks and retains the waveforms for sequence verification.

`tt`, 27 C, 1.20 V, schematic level, one point. **Mismatch was not sampled**; no layout parasitics. No spec row or bound is graded.

## Inputs

- Core `design/ptat_ctat_core.spice` sha256 `7f1d04b84efd94c52ee6d70dbb9239d9fd4e8b32cd864074e9e6096585d1ee5a`.
- Reference `design/por_vref.spice` sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`.
- Generator `design/clock_gen.spice` sha256 `8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`.
- Fleet job `klt-sim-9333c5551bb7` on `c7i.4xlarge`.

The job predates submission-time source manifests. The [reconstructed manifest](2026-12-29-tt-real-clock/sources.json.gz) uses the sources at `c83e66b`. Each of the six regenerated decks matches the archived deck byte for byte and has the SHA-256 in the fleet report.

## Conditions, written down before the run (`sim/temp-core/realclock.py`)

VDD 0 to 1.2 V in 10 us, `uic`, stop 1.01 ms, maximum step 20 ns, `.options rshunt=1e12 cshunt=1e-14 itl4=100 method=gear maxord=1 abstol=1e-9` on every run. Averages over the last 8 whole cancellation sequences (p1 rise to p1 rise). Ideal chop periods: matched 5.2466 us (190.60 kHz), nominal 5 us. The matched comparison is graded.

The corrected reducer validates the chop pulses and phase rotation through both averaging windows and the final partial sequence. The original fleet waveforms were unavailable for those checks.

## Original fleet reduction

| unit | chop period (us) | PTAT (V) | CTAT (V) | PTAT change from the previous window (mV) | CTAT change (mV) | I_VDD (uA) | wall (s) | problem |
|---|---|---|---|---|---|---|---|---|
| `real` | 5.2460 | 0.609609 | 0.718635 | +0.002 | +0.000 | 12.085 | 502 | - |
| `matched` | 5.2466 | 0.609822 | 0.718638 | -0.008 | -0.000 | 11.011 | 92 | - |
| `nominal` | 5.0000 | 0.609844 | 0.718640 | +0.000 | +0.000 | 11.015 | 91 | - |
| `real_selft0` | 5.2460 | 0.609609 | 0.718635 | -0.000 | +0.000 | 12.086 | 501 | - |
| `matched_selft0` | 5.2466 | 0.609822 | 0.718638 | -0.008 | -0.000 | 11.011 | 92 | - |
| `nominal_selft0` | 5.0000 | 0.609844 | 0.718640 | -0.000 | -0.000 | 11.015 | 91 | - |

### Real minus ideal

| reference | model | original PTAT (mV) | original CTAT (mV) | within 1 mV before sequence verification |
|---|---|---|---|---|
| matched | default | -0.212 | -0.004 | yes |
| nominal | default | -0.235 | -0.006 | yes (not graded) |

### Supply current

I_VDD with the real generator is 1.075 uA more than with matched ideal clocks (ideal sources cost VDD nothing), against the 1.0 uA oscillator-and-divider budget at 1.20 V, 27 C: **over (miss)**. It includes the charge of the core's switch gates.

## Reproducing

```sh
python3 sim/temp-core/realclock.py submit sim/temp-core/_build/realclock
python3 sim/temp-core/realclock.py check sim/temp-core/_build/realclock
```

The decks, logs and fleet report are in [`2026-12-29-tt-real-clock/`](2026-12-29-tt-real-clock/).
