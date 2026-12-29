# Record 2026-12-28-brownout-restart-a1: por_vref on brown-outs, restarts and partly discharged restarts

Characterization against **proposed** spec rows; no pass/fail verdict, no spec row or bound is claimed or changed, and the section 4 coverage ladder is not claimed. Schematic level, typical devices (no mismatch sampled; that is the companion mismatch record), no layout parasitics.

- DUT netlist: `design/por_vref.spice`, sha256 `07bd87b0d88156d916cfb4cd5845b80a5695ec38739330d02a0094300b492071`; unchanged from the start-up records, which still describe this circuit.
- Units: `tt`, `ss`, `ff` at -40, 27, 125 C; the full circuit on every waveform, the `nostartup` copy on every dip and restart; the DC sweep at the same nine points.
- Simulator: ngspice, `klt sim` deck-list requests, backend `batch`, one deck per unit, scalar output only.
- Initial transient solver setting: `.options cshunt=1e-14`. The DC sweep decks carry none.
- **10 job directory(s) with no collected report when this record was written** (still running on the fleet or refused): full/01 (no report collected), full/03 (no report collected), full/04 (no report collected), full/05 (no report collected), full/06 (no report collected), full/07 (no report collected), full/08 (no report collected), full/09 (no report collected), full/10 (no report collected), nostartup/00 (no report collected)
- Fleet: 3 `klt sim` deck-list job(s) on `m6i.4xlarge` (spot), worker pool 8; job states done 1, failed 2
- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` or forced bias. Every dip starts from a released W-100us power-up and a 2 ms hold.
- **Fleet condition during this campaign (measured, `fleet-bisect.json.gz` in this bundle)**: the start-up record's DC deck (deck sha `c8c3865cdae324e0...`), which ran in 0.209 s on 2026-12-26 on `c6i.4xlarge` on-demand, took 42.3 s on 2026-12-28 on the same instance type and capacity, and a 3 ms transient took 109 s whatever its save list or step. Every deck timeout below has to be read against that: a unit listed as killed at its deck timeout or still running is **not a measured failure of the circuit**.

## Criteria

- **Supplies**: every waveform at the 1.2 V nominal rail only. The `od` bottoms are `vfall` - 50 mV with **`vfall` = 0.9 V**, the reset path's typical falling trip (`design/por_reset-sizing.md`); the reference alone has no trip.
- **Active current**: Q1 collector current >= 0.2 uA.
- **Settling band**: +/-2% of the reference's own DC `v(vref)` at 1.2 V, same corner and temperature (the `dc` units of this campaign).
- **Correct state** at a sample time: active current AND `v(vref)` inside the band.
- **Wrong state** at the end: anything else, named by `wrong_state` below with the node voltages. A `nostartup` copy or a mismatch draw that never reached the correct state before a dip is a *start-up* miss, not a *restart* miss.
- **Settling time**: from the end of the last return to the corner supply (the end of the ramp for a plain ramp) to the last instant `v(vref)` is outside the band; 0 when it never leaves the band after that instant. It is read only for a correct end state.
- **Overshoot**: the largest `v(vref)` after the recovery minus its end value. **Undershoot**: the end value minus the smallest `v(vref)` after that peak. Both relative to the end value, so a restart from 0 V shows its start-up overshoot.
- **Time step**: the section 3 fine step (a tenth of the falling edge) from 100 ns before the fall through the bottom hold and the first 200 us of the return; the section 3 ramp step over a fast ramp and the first 50 us of its hold; elsewhere at most 1 us, or 5 us on a deck with a 12 V/s segment. Each unit prints the largest step it took inside and outside the fine window.


## DC reference (full circuit, continuation from 1.32 V down)

DC sweep 1.32 V down to 0.6 V in 5 mV steps: where an already-started reference holds. `vref 1.20 V` is the band centre of every verdict below.

| corner | T (C) | vref 1.20 V | I_C(Q1) (uA) | IDD (uA) | lowest VDD in tolerance (V) |
|---|---|---|---|---|---|
| ff | -40 | 0.4890 | 0.433 | 6.623 | 0.920 |
| ff | 27 | 0.4988 | 0.558 | 6.601 | 0.855 |
| ff | 125 | 0.5312 | 0.776 | 6.934 | 0.750 |
| ss | -40 | 0.4883 | 0.431 | 6.330 | 0.915 |
| ss | 27 | 0.4976 | 0.555 | 6.355 | 0.845 |
| ss | 125 | 0.5145 | 0.736 | 6.474 | 0.740 |
| tt | -40 | 0.4887 | 0.432 | 6.473 | 0.925 |
| tt | 27 | 0.4982 | 0.556 | 6.474 | 0.855 |
| tt | 125 | 0.5190 | 0.747 | 6.631 | 0.750 |

## Waveforms on the full circuit

Each table is one (corner, temperature) point. `qs-sweep` ends at 0.40 V and never returns, so it has no settling verdict: it shows `vref` at the end of the released hold, the supply at which `vref` left the band on the way down, and its end values.
- Largest step inside a fine window: 52.79 ns, `full_4c-cold-W-100us_tt_m40` (limit 100 ns).
- Largest step outside: 1 us, `full_W-1ms_tt_m40` (limit 1 us).

### full, tt, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 42: `W-slow`, `W-10ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, tt, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | correct | 0.000 | 0.4982 | 0.556 | correct | 0.4 us | +699.3 mV | +26.6 mV |
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 44: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, tt, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | n/a | 0.5190 | 0.747 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | correct | 0.529 | 0.5190 | 0.747 | correct | 0.1 us | +129.9 mV | +2.1 mV |
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | correct | 0.555 | 0.5190 | 0.747 | correct | 0.1 us | +207.8 mV | +2.7 mV |
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | correct | 0.519 | 0.5190 | 0.747 | correct | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | correct | 0.519 | 0.5190 | 0.747 | correct | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | correct | 0.519 | 0.5190 | 0.747 | correct | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | correct | 0.147 | 0.5190 | 0.747 | correct | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | correct | 0.255 | 0.5190 | 0.747 | correct | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 37: `W-slow`, `W-10ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-3us-12Vps`, `rr-od-100us-12Vps`, `rr-0p30-1us-12Vps`, `rr-0p30-3us-12Vps`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, ss, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 45: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, ss, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 45: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, ss, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 45: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, ff, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 45: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, ff, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 45: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### full, ff, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | - | - | - | no result | - | - | -
| `W-10ms` | - | - | - | - | no result | - | - | -
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | - | - | - | no result | - | - | -
| `W-fast` | - | - | - | - | no result | - | - | -
| `qs-sweep` | - | - | - | - | no result | - | - | -
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 45: `W-slow`, `W-10ms`, `W-1ms`, `W-100us`, `W-fast`, `qs-sweep`, `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

## Restart verdicts over every dip

- **full**: 8 dip units with a result; correct before the dip and correct after it: 8; correct before and **wrong after**: 0; not correct before the dip (a start-up miss, not a restart): 0; undetermined: 0.
- **nostartup**: 0 dip units with a result; correct before the dip and correct after it: 0; correct before and **wrong after**: 0; not correct before the dip (a start-up miss, not a restart): 0; undetermined: 0.
  - Failed restarts (correct before, wrong after): none

## `nostartup` control on every dip and restart

`nostartup` removes `Q3`, `MSP1`, `MSP2`, `MSPD1`, `MSPD2`, `MSPD3`, `MSPD4`, `MSPD5`, `MSPD6`, `MSIP`, `MSIN`, `MSUSW`. A copy that was not in the correct state before the dip never started and is not a failed restart; the column says which.


### nostartup, tt, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, tt, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, tt, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, ss, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, ss, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, ss, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, ff, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, ff, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

### nostartup, ff, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | - | - | - | - | no result | - | - | -
| `4a-10ns` | - | - | - | - | no result | - | - | -
| `4a-1ns` | - | - | - | - | no result | - | - | -
| `4b-od-3us` | - | - | - | - | no result | - | - | -
| `4b-0p60-3us` | - | - | - | - | no result | - | - | -
| `4b-od-100us` | - | - | - | - | no result | - | - | -
| `4b-0p60-100us` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `4c-cold-W-slow` | - | - | - | - | no result | - | - | -
| `4c-cold-W-10ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | - | - | - | no result | - | - | -
| `4c-cold-W-fast` | - | - | - | - | no result | - | - | -
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | - | - | - | - | no result | - | - | -
| `z-3us-100ns` | - | - | - | - | no result | - | - | -
| `z-100us-100ns` | - | - | - | - | no result | - | - | -
| `z-1us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-100us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `z-10ms-12Vps` | - | - | - | - | no result | - | - | -
| `vl-3us-0p12Vpus` | - | - | - | - | no result | - | - | -
| `vl-1ms-0p12Vpus` | - | - | - | - | no result | - | - | -

No result for 39: `4a-100ns`, `4a-10ns`, `4a-1ns`, `4b-od-3us`, `4b-0p60-3us`, `4b-od-100us`, `4b-0p60-100us`, `rr-0p60-1us-12Vps`, `rr-0p60-1us-0p12Vpus`, `rr-0p60-3us-12Vps`, `rr-0p60-3us-0p12Vpus`, `rr-0p60-100us-12Vps`, `rr-0p60-100us-0p12Vpus`, `rr-od-1us-12Vps`, `rr-od-1us-0p12Vpus`, `rr-od-3us-12Vps`, `rr-od-3us-0p12Vpus`, `rr-od-100us-12Vps`, `rr-od-100us-0p12Vpus`, `rr-0p30-1us-12Vps`, `rr-0p30-1us-0p12Vpus`, `rr-0p30-3us-12Vps`, `rr-0p30-3us-0p12Vpus`, `rr-0p30-100us-12Vps`, `rr-0p30-100us-0p12Vpus`, `4c-cold-W-slow`, `4c-cold-W-10ms`, `4c-cold-W-1ms`, `4c-cold-W-100us`, `4c-cold-W-fast`, `4c-step`, `z-1us-100ns`, `z-3us-100ns`, `z-100us-100ns`, `z-1us-0p12Vpus`, `z-100us-0p12Vpus`, `z-10ms-12Vps`, `vl-3us-0p12Vpus`, `vl-1ms-0p12Vpus`

## Partly discharged restart (0 V dips)

DUT node voltages (V) at the end of the bottom hold, just before the return, for the full circuit at tt / 27 C, and the supply at the same instant. `z-10ms-12Vps` holds 0 V for 10 ms and is the discharged reference; `z-1us-100ns` holds it for 1 us.

| waveform | vdd | na | ne | vg | nb | nl | tail | nbias | su_c | su_s | su_on |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z-1us-100ns` tt/27 | 0.0000 | 0.0006 | 0.0009 | -0.1045 | 0.0009 | -0.0922 | -0.0918 | 0.0205 | -0.1930 | -0.0275 | -0.0186 |

## Wrong states and repairs

Node voltages at the end of the hold (V). The repair for a `nostartup` unit is the startup circuit itself: the `full` unit of the same waveform, corner and temperature is the rerun. For a mismatch draw that did not start, the paired draw on the other ramp is tried, then the same seed under the `full` circuit's plain sections is not available (a plain section has no draw).

No unit with a result ended in a wrong state.


## Ran without finishing

These units have a report entry whose status is not `pass` at every attempt. Their partial output is kept in the bundle and is **not** read as a result anywhere above. Each attempt is followed by the engine line that says why.

- Units with error (engine_exit, engine_output_tail), exit 1 (43)
  - `full_4a-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4a-10ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4a-1ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4b-0p60-100us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4b-0p60-3us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4b-od-100us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4b-od-3us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4c-cold-W-10ms_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00604874, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4c-cold-W-1ms_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00070271, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4c-cold-W-slow_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0603858, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4c-step_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_4c-step_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-100us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-1us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p30-3us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-100us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-1us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-3us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-100us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-1us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-od-3us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_z-100us-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_z-10ms-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_z-1us-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_z-3us-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- Units with timeout (timeout) (25)
  - `full_4a-10ns_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_4a-1ns_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_4b-0p60-100us_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_4b-od-100us_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_4b-od-3us_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_4c-cold-W-fast_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-100us_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-100us_tt_m40`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-10ms_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-10ms_tt_m40`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-fast_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-fast_tt_m40`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-slow_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_W-slow_tt_m40`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_qs-sweep_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_qs-sweep_tt_m40`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_rr-0p60-100us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_rr-0p60-1us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_rr-0p60-3us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_vl-1ms-0p12Vpus_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_vl-3us-0p12Vpus_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_z-100us-0p12Vpus_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_z-100us-100ns_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_z-1us-0p12Vpus_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout
  - `full_z-3us-100ns_tt_27`
    - attempt 0, schematic Q3 model: killed at the 600 s deck timeout

## Coverage

| group | units | with a schematic-model result |
|---|---|---|
| dc | 9 | 9 |
| full | 405 | 12 |
| nostartup | 351 | 0 |
| **all** | 765 | 21 |
Raw per-unit ngspice output is in `2026-12-28-brownout-restart-a1/stdout.json.gz`, stderr in `2026-12-28-brownout-restart-a1/stderr.json.gz`, the stderr of failed attempts in `2026-12-28-brownout-restart-a1/stderr-failed.json.gz`, and the `klt sim` reports (deck hashes, job ids) in `reports.json.gz`. Decks are regenerated from `run.py`.
