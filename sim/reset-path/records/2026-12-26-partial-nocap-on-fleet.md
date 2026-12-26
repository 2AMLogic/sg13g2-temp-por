# Record 2026-12-26-partial-nocap-on-fleet: por_reset reset-path characterization

> **PARTIAL RECORD: 33 of 165 units have results.** Every `n/a` and row absent from a table was **not run**, not failed.

> **NOT RUN ON THE FLEET.** `klt sim --backend batch --wait-for-capacity` was refused for the groups without a report: `full`: `batch_no_capacity` after 8 launch attempt(s); `nohys`: `batch_no_capacity` after 8 launch attempt(s). Under the dispatch-host rules the grid was not run locally (the host is shared; it simulated this circuit at seconds per time point during the attempt). The decks, the control scripts and the negative controls are in `run.py`; the campaign is replayed with `python3 sim/reset-path/run.py submit OUT`.

Characterization against **proposed** spec rows 2 to 4; no ratified pass or fail.
Schematic level, no device mismatch sampled, no layout parasitics.

- DUT netlist: `design/por_reset.spice`, sha256 `39a85e99bb4d9bdad79a21ce111ebfc98b418db8b78e62bb6f67732c8d83ea78`
- Corners: `spec` (the nine spec section 4 corners) plus `bcs`, `wcs` (all families skewed together, for the joint filter timing); temperatures [-40, 27, 125] C; corner supplies [1.08, 1.2, 1.32] V
- Simulator: ngspice, `klt sim` deck-list runs, backend `nocap`: `batch` (one deck per unit; every bench of a variant at that point is in the deck)
- **Reference: ideal.** `vref` is a source at 0.75 V rising in 1 us from t = 0 us; it does not collapse with VDD, start late, or carry error. No other ideal source is used: the comparator bias is the resistor `RBIAS` with `NB`/`NT` on the DUT.
- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` or forced bias. Load: 10 pF to VSS and 100 kΩ to VDD (section 1); the pull-up is removed for one transient by a behavioural resistor.

## Criteria

- **Rising trip** (row 2): lowest hold level L whose quasi-static ramp (L in 100 ms, so at or below 12 V/s) releases RST_N above 0.5 x L within 1 ms; bisected 8 times between 0.6 and 1.3 V, a 2.7 mV bracket. `Vrise on the 12 V/s ramp` is the comparator (`cmp`) crossing on a separate transient.
- **Falling trip** (row 3): the `cmp` falling crossing on a 12 V/s sweep from the released state, ahead of the deglitch timer. `VDD at RST_N assertion` is the loaded pin on the same sweep (row 4b), recorded separately.
- **4a**: rectangular dip to 0.6 V, 1 us bottom hold, 100 ns edges (10-90 %); RST_N min from the fall to 10 us after the return. Stay high: RST_N >= 0.5 x VDD(t).
- **4b**: 3 us bottom hold, same edges, bottom at 0.60 V and at the sample's own falling trip - 50 mV (the bottom is set inside the deck from that unit's measured trip). Delay is from entering the overdrive to RST_N crossing 0.2 V; deadline 3 us.
- **4c**: cold start paused at 0.4 V for 100 us (100 us and 10 us ramps), and a step from released to 0.4 V with a 100 ns edge held 100 us (delay measured from the end of the edge). Valid low: RST_N <= 0.2 V.
- **4d**: release delay from the upward crossing of the sample's rising trip on the 12 V/s ramp to RST_N rising through 0.2 V; proposed 1 us to 1 ms.

## Read against the proposed rows

Counts cover the `full` units that have the result; `n/a` units are in no count.

| proposed target | units with a result |
|---|---|
| Rising trip 0.92 to 1.06 V (row 2), bisected | 0 within / 0 outside |
| Hysteresis 50 to 150 mV (row 3), paired | 0 within / 0 outside |
| 1 us dip to 0.60 V: RST_N stays at or above 0.5 x VDD (4a) | 0 within / 0 outside |
| 3 us fault at trip - 50 mV: valid low (<= 0.20 V) by 3 us (4b) | 0 within / 0 outside |
| 3 us fault at 0.60 V: valid low by 3 us (4b) | 0 within / 0 outside |
| Step from released to 0.4 V: RST_N <= 0.20 V (4c) | 0 within / 0 outside |
| Cold start paused at 0.4 V: RST_N <= 0.20 V (4c) | 0 within / 0 outside |
| Released high with 10 pF and no pull-up: RST_N >= 0.5 x VDD | 0 within / 0 outside |
| Release 1 us to 1 ms after the rising crossing (4d), 12 V/s ramp | 0 within / 0 outside |
| Release 1 us to 1 ms after the rising crossing (4d), 100 ns return | 0 within / 0 outside |
| RST_N below 0.5 x 0.96 V on the ramp up to 0.96 V | 0 within / 0 outside |

## Trips (rising, falling, paired hysteresis)

| variant | corner | T (C) | VDD (V) | Vrise bisected (V) | Vrise on the 12 V/s ramp (V) | Vfall, comparator (V) | Vfall - Vrise paired (mV) | VDD at RST_N assertion (V) | RST_N max below 0.96 V on the ramp (V) | release after crossing (us) | Iq released (uA) | tail (V) | vsense released (V) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Dips: 1 us rejection, 3 us faults, 0.4 V step

| corner | T (C) | VDD (V) | 4a: min RST_N, dip + 10 us (V) | 4a: min cmp (V) | 4a: min flt (V) | 4a: min RST_N after (V) | 4b 0.60 V bottom: assertion after overdrive (us) | 4b 0.60 V: min RST_N (V) | 4b trip - 50 mV: bottom (V) | 4b: assertion after overdrive (us) | 4b: min RST_N (V) | 4c step: RST_N at 0.4 V (V) | 4c: valid low after the edge (us) | release after the rising crossing, return 2 / 3 / 4 (us) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Cold start at 0.4 V and the released high without a pull-up

| corner | T (C) | VDD (V) | cold start, 100 us ramp: RST_N at 0.4 V (V) | release after crossing (us) | RST_N at end (V) | cold start, 10 us ramp: RST_N at 0.4 V (V) | release after crossing (us) | RST_N at end (V) | 10 pF, no pull-up: RST_N high (V) | release after crossing (us) |
|---|---|---|---|---|---|---|---|---|---|---|

## Negative controls

`nocap` removes `CF`: the deglitch capacitor is gone and the 1 us dip should reach RST_N. `nohys` removes `RB2` and `NSW`, so the divider is the same in both states and the paired trip difference should be no larger than the 5 mV resolution. Both use the trips measurement as the `full` variant; `nocap` sets its 4b bottom at the nominal 0.85 V.

| variant | corner | T (C) | VDD (V) | Vrise (V) | Vfall (V) | Vrise - Vfall (mV) | within 5 mV | 4a: min RST_N, dip + 10 us (V) | false assertion |
|---|---|---|---|---|---|---|---|---|---|
| nocap | tt | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | tt | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | tt | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | ss | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | ss | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | ss | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | ff | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | ff | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | ff | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.807 | no |
| nocap | sf | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | sf | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | sf | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | fs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | fs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | fs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | res_bcs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | res_bcs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | res_bcs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | res_wcs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | res_wcs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | res_wcs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | hbt_bcs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | hbt_bcs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | hbt_bcs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | hbt_wcs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | hbt_wcs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | hbt_wcs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | bcs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | bcs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | bcs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.807 | no |
| nocap | wcs | -40 | 1.2 | n/a | n/a | n/a | n/a | 0.809 | no |
| nocap | wcs | 27 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |
| nocap | wcs | 125 | 1.2 | n/a | n/a | n/a | n/a | 0.808 | no |

**What the `nocap` units show.** In 33 of 33 the comparator output `cmp` stayed above 0.9 x 0.60 V through the 1 us dip, so the comparator did not decide "assert" when VDD fell below the designed trip. With no assertion request, the filter's absence changes nothing: the control's "no false assertion" is not a rejection result. The 3 us faults and the 0.4 V step in the same decks show the same thing: `RST_N` followed VDD. **The first-cut comparator does not assert on a falling supply in this run; the cause was not resolved in this step** (no further fleet slot for the diagnostic deck, and the shared host simulated this circuit at seconds per time point). Every estimate in `design/por_reset-sizing.md` that depends on the comparator asserting is unconfirmed.

No unit is graded against a ratified bound. Raw per-unit ngspice output is in `2026-12-26-partial-nocap-on-fleet/stdout.json.gz` and the `klt sim` reports (deck hashes, job ids) in `2026-12-26-partial-nocap-on-fleet/*.report.json.gz`. Decks are regenerated from `run.py`.
