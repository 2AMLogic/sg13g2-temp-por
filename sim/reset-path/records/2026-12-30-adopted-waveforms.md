# Record 2026-12-30-adopted-waveforms: comparator, filter and pin waveforms (issue #83)

Local single-point transients of `dip_probe.py`'s deck at `wcs`, -40 °C. Ideal reference, 10 pF and 100 kΩ load, schematic devices.

- `earlier`: `sim/reset-path/candidates/export_975cc744.spice`, SHA-256 `975cc744d65ccdb9f72d39c63d6ada9a883ea4e7b8856830beade6223413780b`
- `export`: `design/por_reset.spice`, SHA-256 `b3add64369bbc5186b0242e63c549ae9b7a0babe3284775d14b05a468e6df00f`

| Panel | Netlist | Falling trip (V) | Pin ≤ 0.20 V, from overdrive entry (µs) | Max pin from deadline to end of trace (V) | Min pin through the event (V) |
|---|---|---:|---:|---:|---:|
| `step-wcs-m40-108` | earlier | 0.9008 | 35.664 | 0.400 | 0.003 |
| `step-wcs-m40-108` | export | 0.9002 | 2.293 | 0.002 | 0.002 |
| `dip-wcs-m40-132` | earlier | 0.9008 | — | — | 0.600 |
| `dip-wcs-m40-132` | export | 0.9001 | — | — | 0.600 |

![step-wcs-m40-108](2026-12-30-adopted-waveforms/step-wcs-m40-108.svg)
![dip-wcs-m40-132](2026-12-30-adopted-waveforms/dip-wcs-m40-132.svg)

The plotted samples are in `2026-12-30-adopted-waveforms/samples.json.gz`.
