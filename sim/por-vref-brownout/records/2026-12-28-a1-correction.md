# Correction to the 2026-12-28 partial records

## Recovery at the nominal rail

The table covers all 12 completed waveform units in the [brown-out and restart record](2026-12-28-brownout-restart-a1.md). It supersedes that record’s undershoot and settling columns. Undershoot is the end voltage minus the lowest voltage anywhere after recovery, including samples before the recovery peak. For the 1 µs dip to 0 V at 27 °C, the end voltage was 0.498159 V and the recovery minimum was −0.055771 V, giving **553.9 mV**.

The archived last-outside times used a band centred on the transient endpoint. Where both recovery extrema lie inside ±2% of the full-circuit DC value at the same corner and temperature, they establish a settling time of zero. For the three excursions outside that band, its crossing time requires a new transient. All values below come from the original [scalar output](2026-12-28-brownout-restart-a1/stdout.json.gz) and [job reports](2026-12-28-brownout-restart-a1/reports.json.gz).

| Waveform unit | End (V) | Recovery min (V) | Recovery max (V) | Over (mV) | Under (mV) | DC-band settling (µs) |
|---|---:|---:|---:|---:|---:|---:|
| `full_W-1ms_tt_m40` | 0.488717 | 0.488715 | 0.488729 | 0.0 | 0.0 | 0 |
| `full_4c-cold-W-100us_tt_m40` | 0.488717 | 0.488673 | 0.488828 | 0.1 | 0.0 | 0 |
| `full_4c-cold-W-fast_tt_m40` | 0.488717 | 0.488316 | 0.489864 | 1.1 | 0.4 | 0 |
| `full_z-1us-100ns_tt_27` | 0.498159 | -0.055771 | 1.197418 | 699.3 | 553.9 | unavailable |
| `full_W-1ms_tt_125` | 0.519017 | 0.519014 | 0.519035 | 0.0 | 0.0 | 0 |
| `full_4a-100ns_tt_125` | 0.519017 | 0.516898 | 0.648882 | 129.9 | 2.1 | unavailable |
| `full_4b-0p60-3us_tt_125` | 0.519017 | 0.516276 | 0.726838 | 207.8 | 2.7 | unavailable |
| `full_rr-od-1us-0p12Vpus_tt_125` | 0.519017 | 0.518985 | 0.520828 | 1.8 | 0.0 | 0 |
| `full_rr-od-3us-0p12Vpus_tt_125` | 0.519017 | 0.518984 | 0.520828 | 1.8 | 0.0 | 0 |
| `full_rr-od-100us-0p12Vpus_tt_125` | 0.519017 | 0.518985 | 0.520828 | 1.8 | 0.0 | 0 |
| `full_rr-0p30-1us-0p12Vpus_tt_125` | 0.519017 | 0.518985 | 0.520828 | 1.8 | 0.0 | 0 |
| `full_rr-0p30-3us-0p12Vpus_tt_125` | 0.519017 | 0.518984 | 0.520828 | 1.8 | 0.0 | 0 |

## Fleet timing in both records

The timing note in the waveform and [mismatch record](2026-12-28-mismatch-tt-ss-ff-a1.md) overstates the step comparison. The short-save and alternative-step entries both have deck SHA-256 `cab8751a056ad86182b396d3e2e306e94317c84241ebfc8f79c96c14289d7e12`. Their durations of 109.051 s and 109.079 s measure repeat runs of the same input. The effect of changing the time step is undetermined. [Fleet probe report](2026-12-28-brownout-restart-a1/fleet-bisect.json.gz)
