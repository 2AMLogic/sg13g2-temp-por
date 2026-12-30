DUT `4491616d446fee1ee442415dd9dd973a821b40eaf0405d7673bb3aea081cb6e8` measured by `2026-12-30-reset-release`; 99 of 99 `full` units have a verified result.

## Counts against the proposed targets

| Proposed target | Within | Outside | Unscored | No verified run |
|---|---:|---:|---:|---:|
| Bisected rising trip, 0.92 to 1.06 V | 99 | 0 | 0 | 0 |
| Rising trip, 100 µs paused startup | 99 | 0 | 0 | 0 |
| Rising trip, 10 µs paused startup | 99 | 0 | 0 | 0 |
| Row 3, one release and one assertion on the quasi-static sweep | 99 | 0 | 0 | 0 |
| Paired hysteresis, 50 to 150 mV | 99 | 0 | 0 | 0 |
| 4a, high through the 1 µs dip and 10 µs recovery | 99 | 0 | 0 | 0 |
| 4b, 3 µs fault at 0.60 V | 99 | 0 | 0 | 0 |
| 4b, 3 µs fault at falling trip − 50 mV | 99 | 0 | 0 | 0 |
| 4c, step to 0.4 V | 99 | 0 | 0 | 0 |
| 4c, cold 100 µs ramp | 99 | 0 | 0 | 0 |
| 4c, cold 10 µs ramp | 99 | 0 | 0 | 0 |
| Released high without pull-up | 99 | 0 | 0 | 0 |
| 4d, 12 V/s startup | 0 | 0 | 99 | 0 |
| 4d, return from 0.60 V | 99 | 0 | 0 | 0 |
| 4d, return from trip − 50 mV | 99 | 0 | 0 | 0 |
| 4d, 12 V/s recovery from 0.4 V | 99 | 0 | 0 | 0 |
| 4d, 100 µs paused startup | 93 | 6 | 0 | 0 |
| 4d, 10 µs paused startup | 99 | 0 | 0 | 0 |

## Released reset-path current

Measured `m_idd` at 99 of 99 units. Readings above the 10 µA reset-path screen numbered 0.
Range 3.661 to 9.123 µA. The maximum occurs at `full_bcs_125_132`.

## 4a: minimum loaded pin margin above half-rail through the 1 µs dip and recovery

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 292 mV / 291 mV / 289 mV | 292 mV / 290 mV / 288 mV | 292 mV / 290 mV / 288 mV |
| `ss` | 290 mV / 288 mV / 286 mV | 290 mV / 287 mV / 285 mV | 290 mV / 288 mV / 286 mV |
| `ff` | 294 mV / 293 mV / 291 mV | 294 mV / 292 mV / 291 mV | 293 mV / 291 mV / 290 mV |
| `sf` | 293 mV / 292 mV / 290 mV | 293 mV / 291 mV / 290 mV | 293 mV / 291 mV / 289 mV |
| `fs` | 291 mV / 289 mV / 287 mV | 291 mV / 289 mV / 287 mV | 291 mV / 289 mV / 287 mV |
| `res_bcs` | 293 mV / 291 mV / 289 mV | 292 mV / 290 mV / 288 mV | 292 mV / 290 mV / 288 mV |
| `res_wcs` | 292 mV / 291 mV / 289 mV | 292 mV / 290 mV / 288 mV | 292 mV / 290 mV / 288 mV |
| `hbt_bcs` | 292 mV / 291 mV / 289 mV | 292 mV / 290 mV / 288 mV | 292 mV / 290 mV / 288 mV |
| `hbt_wcs` | 292 mV / 291 mV / 289 mV | 292 mV / 290 mV / 288 mV | 292 mV / 290 mV / 288 mV |
| `bcs` | 294 mV / 293 mV / 291 mV | 294 mV / 292 mV / 291 mV | 293 mV / 291 mV / 290 mV |
| `wcs` | 290 mV / 288 mV / 285 mV | 290 mV / 287 mV / 285 mV | 290 mV / 288 mV / 285 mV |

## 4b: 0.60 V fault, assertion from overdrive entry (µs); bold misses the 3 µs deadline

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 1.602 / 1.665 / 1.724 | 1.821 / 1.879 / 1.934 | 2.243 / 2.297 / 2.344 |
| `ss` | 1.461 / 1.528 / 1.591 | 1.618 / 1.684 / 1.746 | 2.021 / 2.084 / 2.145 |
| `ff` | 1.801 / 1.853 / 1.897 | 2.044 / 2.087 / 2.119 | 2.410 / 2.435 / 2.440 |
| `sf` | 1.604 / 1.668 / 1.730 | 1.811 / 1.874 / 1.933 | 2.196 / 2.256 / 2.312 |
| `fs` | 1.599 / 1.659 / 1.712 | 1.826 / 1.878 / 1.923 | 2.275 / 2.319 / 2.350 |
| `res_bcs` | 1.342 / 1.396 / 1.446 | 1.520 / 1.570 / 1.617 | 1.868 / 1.914 / 1.955 |
| `res_wcs` | 1.887 / 1.960 / 2.027 | 2.150 / 2.218 / 2.280 | 2.655 / 2.717 / 2.769 |
| `hbt_bcs` | 1.602 / 1.665 / 1.724 | 1.821 / 1.879 / 1.934 | 2.243 / 2.297 / 2.344 |
| `hbt_wcs` | 1.602 / 1.665 / 1.724 | 1.821 / 1.879 / 1.934 | 2.243 / 2.297 / 2.344 |
| `bcs` | 1.505 / 1.549 / 1.588 | 1.704 / 1.742 / 1.771 | 2.010 / 2.035 / 2.046 |
| `wcs` | 1.711 / 1.788 / 1.862 | 1.906 / 1.982 / 2.054 | 2.390 / 2.464 / 2.534 |

## 4b: trip − 50 mV fault, assertion from overdrive entry (µs); bold misses the 3 µs deadline

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 1.833 / 1.900 / 1.960 | 2.004 / 2.071 / 2.127 | 2.299 / 2.363 / 2.414 |
| `ss` | 1.664 / 1.733 / 1.797 | 1.829 / 1.899 / 1.961 | 2.136 / 2.207 / 2.269 |
| `ff` | 2.004 / 2.065 / 2.114 | 2.177 / 2.232 / 2.272 | 2.400 / 2.443 / 2.464 |
| `sf` | 1.833 / 1.901 / 1.963 | 1.988 / 2.056 / 2.117 | 2.247 / 2.314 / 2.372 |
| `fs` | 1.824 / 1.890 / 1.947 | 2.037 / 2.102 / 2.155 | 2.346 / 2.401 / 2.441 |
| `res_bcs` | 1.517 / 1.575 / 1.627 | 1.658 / 1.716 / 1.766 | 1.904 / 1.960 / 2.007 |
| `res_wcs` | 2.180 / 2.257 / 2.325 | 2.383 / 2.459 / 2.523 | 2.732 / 2.803 / 2.860 |
| `hbt_bcs` | 1.833 / 1.900 / 1.960 | 2.004 / 2.071 / 2.127 | 2.299 / 2.363 / 2.414 |
| `hbt_wcs` | 1.833 / 1.900 / 1.960 | 2.004 / 2.071 / 2.127 | 2.299 / 2.363 / 2.414 |
| `bcs` | 1.658 / 1.712 / 1.757 | 1.802 / 1.852 / 1.888 | 1.993 / 2.033 / 2.056 |
| `wcs` | 1.979 / 2.058 / 2.130 | 2.175 / 2.255 / 2.327 | 2.540 / 2.620 / 2.692 |

## 4c: released-to-0.4 V step, `RST_N` at 0.20 V from overdrive entry (µs); bold within 3 µs and held

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | **1.727** / **1.823** / **1.909** | **1.789** / **1.876** / **1.953** | **2.302** / **2.373** / **2.433** |
| `ss` | **2.046** / **2.172** / **2.278** | **1.693** / **1.798** / **1.892** | **2.049** / **2.141** / **2.224** |
| `ff` | **1.736** / **1.810** / **1.871** | **1.970** / **2.027** / **2.066** | **2.516** / **2.546** / **2.549** |
| `sf` | **1.686** / **1.779** / **1.866** | **1.749** / **1.839** / **1.921** | **2.223** / **2.302** / **2.362** |
| `fs` | **1.800** / **1.900** / **1.985** | **1.856** / **1.938** / **2.004** | **2.401** / **2.459** / **2.498** |
| `res_bcs` | **1.490** / **1.574** / **1.648** | **1.519** / **1.595** / **1.660** | **1.934** / **1.998** / **2.049** |
| `res_wcs` | **1.981** / **2.090** / **2.187** | **2.082** / **2.181** / **2.267** | **2.704** / **2.785** / **2.850** |
| `hbt_bcs` | **1.727** / **1.823** / **1.909** | **1.789** / **1.876** / **1.953** | **2.302** / **2.373** / **2.433** |
| `hbt_wcs` | **1.727** / **1.823** / **1.909** | **1.789** / **1.876** / **1.953** | **2.302** / **2.373** / **2.433** |
| `bcs` | **1.478** / **1.544** / **1.598** | **1.664** / **1.716** / **1.754** | **2.115** / **2.146** / **2.155** |
| `wcs` | **2.295** / **2.436** / **2.556** | **1.947** / **2.067** / **2.174** | **2.400** / **2.505** / **2.600** |

## 4c: cold start on the 100 µs ramp, highest loaded pin in the 0.4 V pause

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 7.84 mV / 7.84 mV / 7.84 mV | 9.09 mV / 9.09 mV / 9.09 mV | 11.43 mV / 11.43 mV / 11.43 mV |
| `ss` | 11.34 mV / 11.34 mV / 11.34 mV | 11.96 mV / 11.96 mV / 11.96 mV | 13.82 mV / 13.82 mV / 13.82 mV |
| `ff` | 5.90 mV / 5.90 mV / 5.90 mV | 7.27 mV / 7.27 mV / 7.27 mV | 9.76 mV / 9.76 mV / 9.76 mV |
| `sf` | 9.31 mV / 9.31 mV / 9.31 mV | 10.35 mV / 10.35 mV / 10.35 mV | 12.51 mV / 12.51 mV / 12.51 mV |
| `fs` | 6.76 mV / 6.76 mV / 6.76 mV | 8.10 mV / 8.10 mV / 8.10 mV | 10.58 mV / 10.58 mV / 10.58 mV |
| `res_bcs` | 7.84 mV / 7.84 mV / 7.84 mV | 9.09 mV / 9.09 mV / 9.09 mV | 11.43 mV / 11.43 mV / 11.43 mV |
| `res_wcs` | 7.84 mV / 7.84 mV / 7.84 mV | 9.09 mV / 9.09 mV / 9.09 mV | 11.43 mV / 11.43 mV / 11.43 mV |
| `hbt_bcs` | 7.84 mV / 7.84 mV / 7.84 mV | 9.09 mV / 9.09 mV / 9.09 mV | 11.43 mV / 11.43 mV / 11.43 mV |
| `hbt_wcs` | 7.84 mV / 7.84 mV / 7.84 mV | 9.09 mV / 9.09 mV / 9.09 mV | 11.43 mV / 11.43 mV / 11.43 mV |
| `bcs` | 5.90 mV / 5.90 mV / 5.90 mV | 7.27 mV / 7.27 mV / 7.27 mV | 9.76 mV / 9.76 mV / 9.76 mV |
| `wcs` | 11.34 mV / 11.34 mV / 11.34 mV | 11.96 mV / 11.96 mV / 11.96 mV | 13.82 mV / 13.82 mV / 13.82 mV |

## 4c: cold start on the 10 µs ramp, highest loaded pin in the 0.4 V pause

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 7.97 mV / 7.97 mV / 7.97 mV | 9.21 mV / 9.21 mV / 9.21 mV | 11.58 mV / 11.58 mV / 11.58 mV |
| `ss` | 20.24 mV / 20.24 mV / 20.24 mV | 12.23 mV / 12.23 mV / 12.23 mV | 14.03 mV / 14.03 mV / 14.03 mV |
| `ff` | 5.96 mV / 5.96 mV / 5.96 mV | 7.34 mV / 7.34 mV / 7.34 mV | 9.91 mV / 9.91 mV / 9.91 mV |
| `sf` | 9.52 mV / 9.52 mV / 9.52 mV | 10.52 mV / 10.52 mV / 10.52 mV | 12.67 mV / 12.67 mV / 12.67 mV |
| `fs` | 6.86 mV / 6.86 mV / 6.86 mV | 8.20 mV / 8.20 mV / 8.20 mV | 10.77 mV / 10.77 mV / 10.77 mV |
| `res_bcs` | 7.97 mV / 7.97 mV / 7.97 mV | 9.21 mV / 9.21 mV / 9.21 mV | 11.58 mV / 11.58 mV / 11.58 mV |
| `res_wcs` | 7.97 mV / 7.97 mV / 7.97 mV | 9.21 mV / 9.21 mV / 9.21 mV | 11.59 mV / 11.59 mV / 11.59 mV |
| `hbt_bcs` | 7.97 mV / 7.97 mV / 7.97 mV | 9.21 mV / 9.21 mV / 9.21 mV | 11.58 mV / 11.58 mV / 11.58 mV |
| `hbt_wcs` | 7.97 mV / 7.97 mV / 7.97 mV | 9.21 mV / 9.21 mV / 9.21 mV | 11.58 mV / 11.58 mV / 11.58 mV |
| `bcs` | 5.96 mV / 5.96 mV / 5.96 mV | 7.34 mV / 7.34 mV / 7.34 mV | 9.90 mV / 9.90 mV / 9.90 mV |
| `wcs` | 18.12 mV / 18.12 mV / 18.12 mV | 12.23 mV / 12.23 mV / 12.23 mV | 14.04 mV / 14.04 mV / 14.04 mV |


## 4d: fast return from 0.60 V, leaving of 0.20 V after the recovery edge starts (µs)

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 5.363 / 4.636 / 4.084 | 4.650 / 4.059 / 3.590 | 4.615 / 3.827 / 3.238 |
| `ss` | 6.278 / 5.386 / 4.745 | 5.428 / 4.752 / 4.243 | 4.616 / 4.041 / 3.587 |
| `ff` | 4.549 / 3.916 / 3.412 | 3.935 / 3.368 / 2.915 | 7.617 / 5.027 / 3.650 |
| `sf` | 5.607 / 4.866 / 4.297 | 4.881 / 4.261 / 3.761 | 4.102 / 3.461 / 2.965 |
| `fs` | 5.151 / 4.446 / 3.913 | 4.472 / 3.906 / 3.459 | 6.291 / 4.936 / 4.024 |
| `res_bcs` | 4.659 / 4.018 / 3.534 | 4.079 / 3.559 / 3.147 | 4.087 / 3.436 / 2.943 |
| `res_wcs` | 6.004 / 5.178 / 4.553 | 5.093 / 4.416 / 3.883 | 4.696 / 3.733 / 3.046 |
| `hbt_bcs` | 5.363 / 4.636 / 4.084 | 4.650 / 4.059 / 3.590 | 4.615 / 3.827 / 3.238 |
| `hbt_wcs` | 5.363 / 4.636 / 4.084 | 4.650 / 4.059 / 3.590 | 4.615 / 3.827 / 3.238 |
| `bcs` | 3.994 / 3.438 / 2.994 | 3.513 / 3.017 / 2.616 | 6.122 / 4.359 / 3.299 |
| `wcs` | 7.118 / 6.108 / 5.380 | 6.082 / 5.316 / 4.737 | 4.952 / 4.272 / 3.737 |

## 4d: fast return from trip − 50 mV, leaving of 0.20 V after the recovery edge starts (µs)

| Corner (1.08 / 1.20 / 1.32 V) | -40 °C | 27 °C | 125 °C |
|---|---|---|---|
| `tt` | 5.691 / 4.890 / 4.279 | 4.906 / 4.240 / 3.714 | 4.803 / 3.916 / 3.255 |
| `ss` | 6.663 / 5.701 / 4.999 | 5.740 / 4.996 / 4.428 | 4.821 / 4.166 / 3.651 |
| `ff` | 4.813 / 4.105 / 3.546 | 4.128 / 3.489 / 2.985 | 8.026 / 5.246 / 3.748 |
| `sf` | 5.918 / 5.109 / 4.480 | 5.128 / 4.438 / 3.883 | 4.280 / 3.562 / 3.004 |
| `fs` | 5.486 / 4.707 / 4.115 | 4.704 / 4.061 / 3.560 | 6.516 / 5.020 / 4.019 |
| `res_bcs` | 5.073 / 4.378 / 3.845 | 4.458 / 3.884 / 3.427 | 4.522 / 3.805 / 3.251 |
| `res_wcs` | 5.970 / 5.043 / 4.344 | 4.882 / 4.093 / 3.488 | 3.931 / 2.824 / 2.084 |
| `hbt_bcs` | 5.691 / 4.890 / 4.279 | 4.906 / 4.240 / 3.714 | 4.803 / 3.916 / 3.255 |
| `hbt_wcs` | 5.691 / 4.890 / 4.279 | 4.906 / 4.240 / 3.714 | 4.803 / 3.916 / 3.255 |
| `bcs` | 4.389 / 3.775 / 3.284 | 3.883 / 3.332 / 2.885 | 6.912 / 5.013 / 3.829 |
| `wcs` | 7.246 / 6.143 / 5.342 | 6.055 / 5.190 / 4.537 | 4.565 / 3.757 / 3.132 |

## Smallest signed margins (corner results; no mismatch sampled)

| Quantity | Smallest margin | Unit | Record |
|---|---:|---|---|
| 4a pin margin above half-rail (V) | 0.285 | `full_wcs_27_132` | `2026-12-30-reset-release` |
| 4b at 0.60 V: 3 µs less assertion (µs) | 0.231 | `full_res_wcs_125_132` | `2026-12-30-reset-release` |
| 4b at trip − 50 mV: 3 µs less assertion (µs) | 0.140 | `full_res_wcs_125_132` | `2026-12-30-reset-release` |
| 4c step: 3 µs less assertion, signed (µs) | 0.150 | `full_res_wcs_125_132` | `2026-12-30-reset-release` |
| 4c step: 0.20 V less the highest pin after the deadline, signed (mV) | 182.228 | `full_res_wcs_125_132` | `2026-12-30-reset-release` |
| cold 100 µs ramp: 0.20 V less the highest pin (mV) | 186.176 | `full_wcs_125_108` | `2026-12-30-reset-release` |
| cold 10 µs ramp: 0.20 V less the highest pin (mV) | 179.757 | `full_ss_m40_108` | `2026-12-30-reset-release` |
| Row 2, 12 V/s rising bracket inside 0.92–1.06 V (mV) | 51.875 | `full_fs_125_108` | `2026-12-30-reset-release` |
| Row 2, 100 µs paused rising bracket inside 0.92–1.06 V (mV) | 51.875 | `full_fs_125_108` | `2026-12-30-reset-release` |
| Row 2, 10 µs paused rising bracket inside 0.92–1.06 V (mV) | 51.875 | `full_fs_125_108` | `2026-12-30-reset-release` |
| Row 3, paired hysteresis interval inside 50–150 mV (mV) | 4.861 | `full_ff_125_120` | `2026-12-30-reset-release` |
| No pull-up, pin above half-rail at both release deadlines (mV) | 539.716 | `full_ff_125_108` | `2026-12-30-reset-release` |
| Reset-path current headroom below 10 µA (µA) | 0.877 | `full_bcs_125_132` | `2026-12-30-reset-release` |
| 4d return from 0.60 V, earliest leaving above the 1 µs floor (µs) | 1.481 | `full_bcs_27_132` | `2026-12-30-reset-release` |
| 4d return from 0.60 V, latest half-rail inside the 1 ms deadline (µs) | 992.365 | `full_ff_125_108` | `2026-12-30-reset-release` |
| 4d return from trip − 50 mV, earliest leaving above the 1 µs floor (µs) | 0.949 | `full_res_wcs_125_132` | `2026-12-30-reset-release` |
| 4d return from trip − 50 mV, latest half-rail inside the 1 ms deadline (µs) | 991.951 | `full_ff_125_108` | `2026-12-30-reset-release` |
| 4d return from 0.40 V at 12 V/s, earliest leaving above the 1 µs floor (µs) | 6.532 | `full_bcs_m40_120` | `2026-12-30-reset-release` |
| 4d return from 0.40 V at 12 V/s, latest half-rail inside the 1 ms deadline (µs) | 981.246 | `full_ff_125_132` | `2026-12-30-reset-release` |

## Every miss, unscored result and missing run

- 4d, 12 V/s startup, unscored (99): `full_tt_m40_108`, `full_tt_m40_120`, `full_tt_m40_132`, `full_tt_27_108`, `full_tt_27_120`, `full_tt_27_132`, `full_tt_125_108`, `full_tt_125_120`, `full_tt_125_132`, `full_ss_m40_108`, `full_ss_m40_120`, `full_ss_m40_132`, `full_ss_27_108`, `full_ss_27_120`, `full_ss_27_132`, `full_ss_125_108`, `full_ss_125_120`, `full_ss_125_132`, `full_ff_m40_108`, `full_ff_m40_120`, `full_ff_m40_132`, `full_ff_27_108`, `full_ff_27_120`, `full_ff_27_132`, `full_ff_125_108`, `full_ff_125_120`, `full_ff_125_132`, `full_sf_m40_108`, `full_sf_m40_120`, `full_sf_m40_132`, `full_sf_27_108`, `full_sf_27_120`, `full_sf_27_132`, `full_sf_125_108`, `full_sf_125_120`, `full_sf_125_132`, `full_fs_m40_108`, `full_fs_m40_120`, `full_fs_m40_132`, `full_fs_27_108`, `full_fs_27_120`, `full_fs_27_132`, `full_fs_125_108`, `full_fs_125_120`, `full_fs_125_132`, `full_res_bcs_m40_108`, `full_res_bcs_m40_120`, `full_res_bcs_m40_132`, `full_res_bcs_27_108`, `full_res_bcs_27_120`, `full_res_bcs_27_132`, `full_res_bcs_125_108`, `full_res_bcs_125_120`, `full_res_bcs_125_132`, `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_res_wcs_27_108`, `full_res_wcs_27_120`, `full_res_wcs_27_132`, `full_res_wcs_125_108`, `full_res_wcs_125_120`, `full_res_wcs_125_132`, `full_hbt_bcs_m40_108`, `full_hbt_bcs_m40_120`, `full_hbt_bcs_m40_132`, `full_hbt_bcs_27_108`, `full_hbt_bcs_27_120`, `full_hbt_bcs_27_132`, `full_hbt_bcs_125_108`, `full_hbt_bcs_125_120`, `full_hbt_bcs_125_132`, `full_hbt_wcs_m40_108`, `full_hbt_wcs_m40_120`, `full_hbt_wcs_m40_132`, `full_hbt_wcs_27_108`, `full_hbt_wcs_27_120`, `full_hbt_wcs_27_132`, `full_hbt_wcs_125_108`, `full_hbt_wcs_125_120`, `full_hbt_wcs_125_132`, `full_bcs_m40_108`, `full_bcs_m40_120`, `full_bcs_m40_132`, `full_bcs_27_108`, `full_bcs_27_120`, `full_bcs_27_132`, `full_bcs_125_108`, `full_bcs_125_120`, `full_bcs_125_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`, `full_wcs_27_108`, `full_wcs_27_120`, `full_wcs_27_132`, `full_wcs_125_108`, `full_wcs_125_120`, `full_wcs_125_132`
- 4d, 100 µs paused startup, outside (6): `full_res_wcs_m40_108`, `full_res_wcs_m40_120`, `full_res_wcs_m40_132`, `full_wcs_m40_108`, `full_wcs_m40_120`, `full_wcs_m40_132`
