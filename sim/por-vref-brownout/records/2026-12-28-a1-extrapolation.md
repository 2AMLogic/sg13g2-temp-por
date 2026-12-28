# Model range of the 2026-12-28 partial results

This note adds to the [brown-out and restart record](2026-12-28-brownout-restart-a1.md). It changes no electrical state verdict.

The npn13G2 forward-active VBE range of the pinned model starts at 0.65 V (`design/por_vref-sizing.md`). Q1 and Q2 are diode-connected, so their VBE is `v(na)` and `v(ne)` at the end of the hold. A "correct" result below that floor is an extrapolation of the model.

| Waveform unit | Q1 VBE (V) | Q2 VBE (V) | Model range |
|---|---:|---:|---|
| `full_4a-100ns_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_4b-0p60-3us_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_4c-cold-W-100us_tt_m40` | 0.73984 | 0.69757 | inside |
| `full_4c-cold-W-fast_tt_m40` | 0.73984 | 0.69757 | inside |
| `full_W-1ms_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_W-1ms_tt_m40` | 0.73984 | 0.69757 | inside |
| `full_rr-0p30-1us-0p12Vpus_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_rr-0p30-3us-0p12Vpus_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_rr-od-100us-0p12Vpus_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_rr-od-1us-0p12Vpus_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_rr-od-3us-0p12Vpus_tt_125` | 0.51173 | 0.43750 | **extrapolation** |
| `full_z-1us-100ns_tt_27` | 0.64986 | 0.59483 | **extrapolation** |

All eight completed TT/125 °C waveforms are extrapolations. So is the TT/27 °C dip to 0 V, where Q1 sits about 0.14 mV and Q2 about 55 mV below the floor. The record's DC reference rows at 27 °C and 125 °C are below the floor as well. The values come from the archived [scalar output](2026-12-28-brownout-restart-a1/stdout.json.gz). The [mismatch record](2026-12-28-mismatch-tt-ss-ff-a1.md) holds no results.
