# Record 2026-12-29-pmos-finger-width: output PMOS current against finger width (issue #83)

`sim/reset-path/width_probe.py`, one local operating-point deck (SHA-256 `3df40f9606a6c19b5eebef63e9fb58483a4bf0c668efd80cb3cf660a470db2d0`), all families worst case, −40 °C. `sg13_lv_pmos`, L = 0.5 µm, gate at ground, source and bulk on the rail, drain at half the rail. Characterization of the model only.

| Total width (µm) | `ng` | `m` | Current at 0.4 V (A) | Current at 1.2 V (A) |
|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 9.829e-08 | 1.528e-04 |
| 6 | 1 | 1 | 1.898e-07 | 2.972e-04 |
| 10 | 1 | 1 | 3.098e-07 | 4.884e-04 |
| 12 | 1 | 1 | 3.693e-07 | 5.838e-04 |
| 16 | 1 | 1 | 4.176e-07 | 7.625e-04 |
| 20 | 1 | 1 | 1.921e-07 | 8.614e-04 |
| 36 | 1 | 1 | 2.892e-09 | 9.182e-04 |
| 20 | 2 | 1 | 6.197e-07 | 9.768e-04 |
| 36 | 6 | 1 | 1.139e-06 | 1.783e-03 |
| 36 | 1 | 3 | 1.108e-06 | 1.751e-03 |
| 144 | 1 | 12 | 4.431e-06 | 7.005e-03 |
