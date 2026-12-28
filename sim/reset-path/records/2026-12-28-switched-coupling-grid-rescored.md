# Record 2026-12-28-switched-coupling-grid-rescored: row 4b at falling trip − 50 mV (issue #83)

Supersedes the row 4b trip − 50 mV verdicts, and the campaign-coverage differences, of
[2026-12-28-switched-coupling-grid](2026-12-28-switched-coupling-grid.md). No new simulation:
this replays that record's archived transcripts.

That record was written reading overdrive entry within the deck's 1 µV bottom quantization.
Row 4b's 3 µs clock starts when the rail crosses the measured falling trip less 50 mV. Where
the measured bottom stayed above that level, no crossing was measured, so the verdict is
**unscored**, not within. Its 34-unit count for this fault is therefore 28 within and 6
unscored; over all 99 `full` units of the export it is 93 within and 6 unscored.

| Unit | Falling trip (V) | Measured fault bottom (V) | Bottom above trip − 50 mV (nV) |
|---|---:|---:|---:|
| `full_fs_m40_108` | 0.9021769992423 | 0.852177 | 0.76 |
| `full_res_bcs_m40_120` | 0.9009259773925 | 0.850926 | 22.61 |
| `full_bcs_m40_108` | 0.9010779856675 | 0.851078 | 14.33 |
| `full_bcs_125_108` | 0.9257799726786 | 0.875780 | 27.32 |
| `full_wcs_125_108` | 0.9066409539531 | 0.856641 | 46.05 |
| `full_wcs_125_120` | 0.9066419773273 | 0.856642 | 22.67 |

## Replayed Campaign coverage

The 12 V/s return from 0.4 V at 10 ns is measured in 99 of the 99 `full` units: 34 in this record and 65 in earlier records. The controls: `nocap` 33 of 33, `nohys` 0 of 33; the `nocap` deck replays the dips and brackets its return the same way, the `nohys` deck runs no dip bench and measures none.

Coverage counts use this record’s DUT SHA-256. The comparisons below can include earlier DUTs.

### The 12 V/s return in this record

| Unit | Largest step over the return (ns) | Crossing bracket (V) | Leaving 0.20 V (µs) | Reaching half-rail (µs) | VDD at half-rail (V) | Within 4d |
|---|---:|---|---|---|---|---|
| full_bcs_125_108 | 9.901 | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_125_120 | 9.901 | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_125_132 | 9.901 | 0.9903320 to 0.9903427 | 0.536 to 1.446 | 0.543 to 1.453 | 0.990 to 0.990 | unscored |
| full_bcs_27_108 | 9.901 | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | within |
| full_bcs_27_120 | 9.901 | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | within |
| full_bcs_27_132 | 9.901 | 0.9901825 to 0.9901932 | 1.192 to 2.102 | 1.197 to 2.107 | 0.990 to 0.990 | within |
| full_bcs_m40_108 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_bcs_m40_132 | 9.901 | 0.9900970 to 0.9901077 | 1.719 to 2.629 | 1.724 to 2.634 | 0.990 to 0.990 | within |
| full_fs_m40_108 | 9.901 | 0.9900757 to 0.9900864 | 2.398 to 3.308 | 2.404 to 3.314 | 0.990 to 0.990 | within |
| full_hbt_bcs_125_108 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_bcs_125_120 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_bcs_125_132 | 9.901 | 0.9903214 to 0.9903320 | 1.484 to 2.394 | 1.492 to 2.402 | 0.990 to 0.990 | within |
| full_hbt_bcs_27_108 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_bcs_27_120 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_bcs_27_132 | 9.901 | 0.9901505 to 0.9901611 | 1.958 to 2.868 | 1.965 to 2.875 | 0.990 to 0.990 | within |
| full_hbt_bcs_m40_108 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_bcs_m40_120 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_bcs_m40_132 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_wcs_m40_108 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_wcs_m40_120 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_hbt_wcs_m40_132 | 9.901 | 0.9900650 to 0.9900757 | 2.234 to 3.144 | 2.240 to 3.150 | 0.990 to 0.990 | within |
| full_res_bcs_m40_120 | 9.901 | 0.9900543 to 0.9900650 | 2.235 to 3.145 | 2.241 to 3.151 | 0.990 to 0.990 | within |
| full_res_wcs_125_108 | 9.901 | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | within |
| full_res_wcs_125_120 | 9.901 | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | within |
| full_res_wcs_125_132 | 9.901 | 0.9903427 to 0.9903534 | 1.157 to 2.067 | 1.165 to 2.075 | 0.990 to 0.990 | within |
| full_wcs_125_108 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_125_120 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_125_132 | 9.901 | 0.9903000 to 0.9903107 | 1.744 to 2.653 | 1.752 to 2.662 | 0.990 to 0.990 | within |
| full_wcs_27_108 | 9.901 | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | within |
| full_wcs_27_120 | 9.901 | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | within |
| full_wcs_27_132 | 9.901 | 0.9901077 to 0.9901184 | 2.756 to 3.666 | 2.763 to 3.673 | 0.990 to 0.990 | within |
| full_wcs_m40_108 | 9.901 | 0.9900330 to 0.9900436 | 2.967 to 3.877 | 2.973 to 3.883 | 0.990 to 0.990 | within |
| full_wcs_m40_120 | 9.901 | 0.9900330 to 0.9900436 | 2.967 to 3.877 | 2.973 to 3.883 | 0.990 to 0.990 | within |
| full_wcs_m40_132 | 9.901 | 0.9900330 to 0.9900436 | 2.966 to 3.876 | 2.973 to 3.883 | 0.990 to 0.990 | within |

### Differences before the return from the [2026-12-26-remaining-corners-and-nohys](2026-12-26-remaining-corners-and-nohys.md), [2026-12-26-retry-ladder-rerun-and-res-wcs](2026-12-26-retry-ladder-rerun-and-res-wcs.md), [2026-12-26-first-fleet-slices](2026-12-26-first-fleet-slices.md) records

0 of the 34 units with an earlier result keep every verdict before the return; 34 change at least one.

**Units that change a verdict**

| Unit | Proposed target | Earlier | This record |
|---|---|---|---|
| full_bcs_125_108 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_108 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_108 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_108 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_bcs_125_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_bcs_125_108 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_125_120 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_120 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_120 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_120 | Row 3, one release and one assertion on the quasi-static sweep | outside | within |
| full_bcs_125_120 | Paired hysteresis, 50 to 150 mV | unscored | within |
| full_bcs_125_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_120 | 4b, 3 µs fault at 0.60 V | unscored | within |
| full_bcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_bcs_125_120 | 4c, step to 0.4 V | unscored | within |
| full_bcs_125_120 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_bcs_125_132 | Bisected rising trip, 0.92 to 1.06 V | outside | within |
| full_bcs_125_132 | Rising trip, 100 µs paused startup | outside | within |
| full_bcs_125_132 | Rising trip, 10 µs paused startup | outside | within |
| full_bcs_125_132 | Paired hysteresis, 50 to 150 mV | outside | within |
| full_bcs_125_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_125_132 | 4d, 12 V/s startup | outside | unscored |
| full_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_bcs_27_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_27_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_108 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_bcs_m40_108 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_bcs_m40_132 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_bcs_m40_132 | 4c, step to 0.4 V | outside | within |
| full_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_fs_m40_108 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_fs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_fs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_125_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_27_108 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_120 | 4c, step to 0.4 V | outside | within |
| full_hbt_bcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_bcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_bcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_bcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_108 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_hbt_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_hbt_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_hbt_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |
| full_res_bcs_m40_120 | 4a, high through the 1 µs dip and 10 µs recovery | outside | within |
| full_res_bcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_res_wcs_125_108 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | unscored | within |
| full_res_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_120 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_res_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_res_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_res_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_res_wcs_125_132 | 4d, 100 µs paused startup | within | unscored |
| full_res_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_108 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_wcs_125_108 | 4d, return from 0.60 V | within | outside |
| full_wcs_125_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_125_108 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_120 | 4b, 3 µs fault at falling trip − 50 mV | within | unscored |
| full_wcs_125_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_120 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_125_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_125_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_125_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_125_132 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_125_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_108 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_27_108 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_27_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_27_120 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_27_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_27_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_27_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_27_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_27_132 | 4d, 100 µs paused startup | within | unscored |
| full_wcs_27_132 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_108 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_108 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_108 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_108 | 4d, return from trip − 50 mV | within | outside |
| full_wcs_m40_108 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_120 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_120 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_120 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_120 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_m40_120 | 4d, 10 µs paused startup | within | outside |
| full_wcs_m40_132 | 4b, 3 µs fault at 0.60 V | outside | within |
| full_wcs_m40_132 | 4c, cold 10 µs ramp | outside | within |
| full_wcs_m40_132 | 4d, return from 0.60 V | unscored | outside |
| full_wcs_m40_132 | 4d, return from trip − 50 mV | unscored | outside |
| full_wcs_m40_132 | 4d, 10 µs paused startup | within | outside |

**Largest movements in each unit** (measurements beyond 1 µV, 1 ns and 0.001 nA; the return's own measurements are left out)

| Unit | Verdicts kept | Rising bracket (V) | Falling decision (V) | Largest other voltage movement | Largest time movement | Moved | Measurements one deck lacks |
|---|---|---|---|---|---|---:|---|
| full_bcs_125_108 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | 0.916616 V → 0.925780 V | maximum pin in the first 80 ms 0.957688 V → 0.051591 V (-906097.9 µV) | 12 V/s startup leaving valid low 76438.064 µs → 82527.980 µs (+6089916.0 ns) | 65 of 91 | none |
| full_bcs_125_120 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | n/a → 0.925836 V | maximum pin in the first 80 ms 0.957676 V → 0.051591 V (-906085.7 µV) | 12 V/s startup leaving valid low 76438.062 µs → 82527.980 µs (+6089918.8 ns) | 60 of 80 | now trip − 50 mV fault minimum pin; now trip − 50 mV fault pin at the start; now trip − 50 mV fault assertion time; now trip − 50 mV fault bottom; now 0.4 V step maximum pin; now trip − 50 mV return margin at the end; now trip − 50 mV return reaching half-rail; now trip − 50 mV return pin at the start; now trip − 50 mV return leaving valid low; now falling decision; now pin at the step deadline |
| full_bcs_125_132 | no | 0.91719 to 0.91992 V → 0.98828 to 0.99102 V | 0.916612 V → 0.925793 V | 1 µs dip margin -0.659887 V → 0.286666 V (+946553.2 µV) | 12 V/s startup leaving valid low 76438.064 µs → 82528.180 µs (+6090115.4 ns) | 67 of 91 | none |
| full_bcs_27_108 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.865243 V → 0.903537 V | 1 µs dip margin -0.539924 V → 0.293490 V (+833413.4 µV) | 12 V/s startup leaving valid low 80632.753 µs → 82517.032 µs (+1884278.2 ns) | 38 of 91 | none |
| full_bcs_27_120 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.865126 V → 0.903540 V | 1 µs dip margin -0.599922 V → 0.291963 V (+891885.2 µV) | 12 V/s startup leaving valid low 80632.753 µs → 82517.032 µs (+1884278.2 ns) | 38 of 91 | none |
| full_bcs_27_132 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.865243 V → 0.903537 V | 1 µs dip margin -0.659920 V → 0.290359 V (+950279.1 µV) | 12 V/s startup leaving valid low 80632.686 µs → 82517.068 µs (+1884381.8 ns) | 38 of 91 | none |
| full_bcs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881833 V → 0.901078 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.979 µs → 82510.571 µs (+757591.3 ns) | 40 of 91 | none |
| full_bcs_m40_132 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.881844 V → 0.901083 V | pin held to the step deadline 0.000062 V → 0.991014 V (+990951.9 µV) | 12 V/s startup leaving valid low 81752.970 µs → 82510.566 µs (+757595.9 ns) | 39 of 91 | none |
| full_fs_m40_108 | no | 0.98008 to 0.98281 V → 0.98828 to 0.99102 V | 0.873468 V → 0.902177 V | pin held to the step deadline 0.000062 V → 0.991015 V (+990952.3 µV) | 12 V/s startup reaching half-rail 81780.550 µs → 82500.950 µs (+720399.6 ns) | 39 of 91 | none |
| full_hbt_bcs_125_108 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913135 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 51 of 91 | none |
| full_hbt_bcs_125_120 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891731 V → 0.913026 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.747 µs → 82528.630 µs (+3425883.3 ns) | 54 of 91 | none |
| full_hbt_bcs_125_132 | no | 0.94727 to 0.95000 V → 0.98828 to 0.99102 V | 0.891763 V → 0.913123 V | pin held to the step deadline 0.000094 V → 0.990322 V (+990227.5 µV) | 12 V/s startup leaving valid low 79102.952 µs → 82528.616 µs (+3425664.0 ns) | 52 of 91 | none |
| full_hbt_bcs_27_108 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880128 V → 0.902188 V | 1 µs dip margin -0.458040 V → 0.291892 V (+749932.1 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.398 µs (+948953.1 ns) | 39 of 91 | none |
| full_hbt_bcs_27_120 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880123 V → 0.902203 V | pin at the step deadline 0.399863 V → 0.000674 V (-399189.3 µV) | 12 V/s startup leaving valid low 81566.445 µs → 82515.399 µs (+948953.7 ns) | 38 of 91 | none |
| full_hbt_bcs_27_132 | no | 0.97734 to 0.98008 V → 0.98828 to 0.99102 V | 0.880129 V → 0.902192 V | maximum pin in the first 80 ms 0.099879 V → 0.293030 V (+193151.2 µV) | 12 V/s startup leaving valid low 81566.447 µs → 82515.398 µs (+948951.0 ns) | 40 of 91 | none |
| full_hbt_bcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894283 V → 0.900911 V | 1 µs dip margin -0.539839 V → 0.292321 V (+832159.7 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.901020 V | 1 µs dip margin -0.390342 V → 0.290458 V (+680800.5 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_bcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.900912 V | 1 µs dip minimum filter node 0.599406 V → 0.469573 V (-129833.1 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82501.272 µs (+459732.2 ns) | 40 of 91 | none |
| full_hbt_wcs_m40_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894283 V → 0.900911 V | 1 µs dip margin -0.539839 V → 0.292321 V (+832159.7 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_wcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.901020 V | 1 µs dip margin -0.390342 V → 0.290458 V (+680800.5 µV) | 12 V/s startup reaching half-rail 82042.414 µs → 82500.950 µs (+458535.3 ns) | 39 of 91 | none |
| full_hbt_wcs_m40_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894298 V → 0.900912 V | 1 µs dip minimum filter node 0.599406 V → 0.469573 V (-129833.1 µV) | 12 V/s startup reaching half-rail 82041.540 µs → 82501.272 µs (+459732.2 ns) | 40 of 91 | none |
| full_res_bcs_m40_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.894778 V → 0.900926 V | 1 µs dip margin -0.599938 V → 0.290445 V (+890382.7 µV) | 12 V/s startup leaving valid low 82054.350 µs → 82507.204 µs (+452854.1 ns) | 40 of 91 | none |
| full_res_wcs_125_108 | no | 0.94453 to 0.94727 V → 0.98828 to 0.99102 V | 0.891752 V → 0.913617 V | maximum pin in the first 80 ms 0.959295 V → 0.155668 V (-803627.3 µV) | 12 V/s startup leaving valid low 78863.631 µs → 82529.947 µs (+3666316.7 ns) | 52 of 91 | none |
| full_res_wcs_125_120 | no | 0.94453 to 0.94727 V → 0.98828 to 0.99102 V | 0.891752 V → 0.913617 V | maximum pin in the first 80 ms 0.959287 V → 0.155668 V (-803618.4 µV) | 12 V/s startup leaving valid low 78863.631 µs → 82529.947 µs (+3666316.7 ns) | 51 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_res_wcs_125_132 | no | 0.94453 to 0.94727 V → 0.98828 to 0.99102 V | 0.891745 V → 0.913617 V | maximum pin in the first 80 ms 0.959236 V → 0.155668 V (-803567.7 µV) | 12 V/s startup leaving valid low 78863.726 µs → 82529.947 µs (+3666221.5 ns) | 51 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_125_108 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906641 V | maximum pin in the first 80 ms 0.059097 V → 0.239167 V (+180070.1 µV) | 12 V/s startup leaving valid low 80722.341 µs → 82527.305 µs (+1804964.0 ns) | 49 of 91 | none |
| full_wcs_125_120 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906642 V | 0.60 V fault minimum pin 0.561790 V → 0.000174 V (-561616.1 µV) | 12 V/s startup leaving valid low 80722.341 µs → 82527.305 µs (+1804964.0 ns) | 48 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_125_132 | no | 0.96641 to 0.96914 V → 0.98828 to 0.99102 V | 0.879643 V → 0.906641 V | 0.60 V return pin at the start 0.599044 V → 0.000180 V (-598864.2 µV) | 12 V/s startup leaving valid low 80722.340 µs → 82527.309 µs (+1804968.6 ns) | 48 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_27_108 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893098 V → 0.901583 V | 0.60 V fault minimum pin 0.563812 V → 0.000168 V (-563643.5 µV) | 12 V/s startup leaving valid low 81998.606 µs → 82512.124 µs (+513517.8 ns) | 45 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_27_120 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.892973 V → 0.901586 V | 0.60 V return pin at the start 0.600104 V → 0.000168 V (-599935.7 µV) | 12 V/s startup leaving valid low 81997.949 µs → 82512.123 µs (+514174.3 ns) | 45 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_27_132 | no | 0.98281 to 0.98555 V → 0.98828 to 0.99102 V | 0.893098 V → 0.901603 V | 0.60 V return pin at the start 0.600031 V → 0.000169 V (-599862.7 µV) | 12 V/s startup leaving valid low 81996.015 µs → 82512.183 µs (+516167.8 ns) | 44 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_m40_108 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899064 V → 0.900834 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82222.879 µs → 82500.950 µs (+278071.1 ns) | 40 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_m40_120 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899074 V → 0.900852 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup reaching half-rail 82223.298 µs → 82500.950 µs (+277651.9 ns) | 39 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
| full_wcs_m40_132 | no | 0.98555 to 0.98828 V → 0.98828 to 0.99102 V | 0.899067 V → 0.900834 V | pin held to the step deadline 0.000068 V → 0.991016 V (+990947.9 µV) | 12 V/s startup leaving valid low 82229.267 µs → 82501.770 µs (+272503.0 ns) | 40 of 90 | now 0.60 V fault assertion time; no longer 0.60 V return second half-rail crossing; no longer 0.60 V return leaving valid low again |
