# Record 2026-12-28-brownout-restart-a3: por_vref on brown-outs, restarts and partly discharged restarts

Characterization against **proposed** spec rows; no pass/fail verdict, no spec row or bound is claimed or changed, and the section 4 coverage ladder is not claimed. Schematic level, typical devices (no mismatch sampled; that is the companion mismatch record), no layout parasitics.

- DUT netlist: `design/por_vref.spice`, sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`; the same netlist as start-up record(s) `2026-12-28-pvt-spec-cshunt-4port`.
- Units: `tt`, `ss`, `ff` at -40, 27, 125 C; the full circuit on every waveform, the `nostartup` copy on every dip and restart; the DC sweep at the same nine points.
- Simulator: ngspice, `klt sim` deck-list requests, backend `batch`, one deck per unit, scalar output only.
- Initial transient solver setting: `.options cshunt=1e-14`. The DC sweep decks carry none.
- Fleet: 6 job(s) on `c6i.4xlarge` (spot), worker pool 8, state failed.
- Fleet: 2 job(s) on `c7i.4xlarge` (spot), worker pool 8, state done.
- Fleet: 4 job(s) on `c7i.4xlarge` (spot), worker pool 8, state failed.
- Fleet: 5 job(s) on `m6i.4xlarge` (spot), worker pool 8, state done.
- Fleet: 19 job(s) on `m6i.4xlarge` (spot), worker pool 8, state failed.
- Fleet: 1 job(s) on `unknown` (spot), worker pool unknown, state interrupted.
- Simulator threads per deck worker (`options.ngspice_init`): `set num_threads=1`, 74 job(s).
- Start state: transient `uic`, every node at 0 V; no `.ic`, `.nodeset` or forced bias. Every dip starts from a released W-100us power-up and a 2 ms hold.

## Criteria

- **Supplies**: every waveform at the 1.2 V nominal rail only. The `od` bottoms are `vfall` - 50 mV with **`vfall` = 0.9 V**, the reset path's typical falling trip (`design/por_reset-sizing.md`); the reference alone has no trip.
- **Active current**: Q1 collector current >= 0.2 uA.
- **Settling band**: +/-2% of the reference's own DC `v(vref)` at 1.2 V, same corner and temperature. Timed decks sweep the full circuit first, then reset before the transient. Earlier decks use the companion DC unit for state classification and have no DC-referenced timing scalar.
- **Correct state** at a sample time: active current AND `v(vref)` inside the band.
- **Model range**: the npn13G2 forward-active VBE range starts at 0.65 V (`design/por_vref-sizing.md`). A result labelled *model extrapolation* keeps its electrical state verdict, but Q1 or Q2 sits below that range at the end of the hold.
- **Wrong state** at the end: anything else, named by `wrong_state` below with the node voltages. A `nostartup` copy or a mismatch draw that never reached the correct state before a dip is a *start-up* miss, not a *restart* miss.
- **Settling time**: from the end of the last return to the corner supply (the end of the ramp for a plain ramp) to the last instant `v(vref)` is outside the band; 0 when it never leaves the band after that instant. It is read only for a correct end state.
- **Overshoot**: the largest `v(vref)` after the recovery minus its end value. **Undershoot**: the end value minus the smallest `v(vref)` over the same recovery window. Both relative to the end value, so a restart from 0 V shows its start-up overshoot.
- **Time step**: the section 3 fine step (a tenth of the falling edge) from 100 ns before the fall through the bottom hold and the first 200 us of the return; the section 3 ramp step over a fast ramp and the first 50 us of its hold; elsewhere at most 1 us, or 5 us on a deck with a 12 V/s segment. A bottom hold longer than 1 ms keeps the fine step only for its first 100 us and again around the return, and runs at the ordinary step in between. Each unit prints the largest step it took inside and outside the fine window.


## DC reference (full circuit, continuation from 1.32 V down)

DC sweep 1.32 V down to 0.6 V in 5 mV steps: where an already-started reference holds. Timed decks repeat this calibration before the transient.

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

DC points outside the model range: ff/27: model extrapolation: VBE Q1/Q2 0.6499/0.5949 V; ff/125: model extrapolation: VBE Q1/Q2 0.5131/0.4387 V; ss/27: model extrapolation: VBE Q1/Q2 0.6498/0.5948 V; ss/125: model extrapolation: VBE Q1/Q2 0.5112/0.4370 V; tt/27: model extrapolation: VBE Q1/Q2 0.6499/0.5948 V; tt/125: model extrapolation: VBE Q1/Q2 0.5117/0.4375 V.

## Waveforms on the full circuit

Each table is one (corner, temperature) point. `qs-sweep` ends at 0.40 V and never returns, so it has no settling verdict: it shows `vref` at the end of the released hold, the supply at which `vref` left the band on the way down, and its end values.
- Largest step inside a fine window: 52.79 ns, `full_4c-cold-W-100us_tt_m40` (limit 100 ns).
- Largest step outside: 5 us, `full_W-slow_tt_m40` (limit 5 us).

### full, tt, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `qs-sweep` | 0.4887 | 0.922 | 0.2809 | 0.000 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.3 us | +703.6 mV | +28.2 mV |
| `4a-10ns` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.3 us | +705.3 mV | +29.2 mV |
| `4a-1ns` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.3 us | +706.0 mV | +28.6 mV |
| `4b-od-3us` | correct | 0.648 | 0.4887 | 0.432 | correct | 0.1 us | +23.3 mV | +16.7 mV |
| `4b-0p60-3us` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.3 us | +703.7 mV | +28.1 mV |
| `4b-od-100us` | correct | 0.675 | 0.4887 | 0.432 | correct | 0.1 us | +23.7 mV | +18.3 mV |
| `4b-0p60-100us` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.3 us | +703.7 mV | +28.2 mV |
| `rr-0p60-1us-12Vps` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p60-3us-12Vps` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p60-100us-12Vps` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.593 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-od-1us-12Vps` | correct | 0.601 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.601 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-od-3us-12Vps` | correct | 0.648 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.648 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-od-100us-12Vps` | correct | 0.675 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.675 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p30-1us-12Vps` | correct | 0.028 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.028 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p30-3us-12Vps` | correct | 0.025 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.025 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p30-100us-12Vps` | correct | 0.009 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.009 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `4c-cold-W-slow` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `4c-step` | correct | 0.281 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.4887 | 0.432 | correct | 0.4 us | +707.5 mV | +578.9 mV |
| `z-3us-100ns` | correct | 0.000 | 0.4887 | 0.432 | correct | 0.4 us | +707.6 mV | +585.6 mV |
| `z-100us-100ns` | correct | 0.000 | 0.4887 | 0.432 | correct | 0.4 us | +707.5 mV | +586.6 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `z-10ms-12Vps` | correct | -0.000 | 0.4887 | 0.432 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.281 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `vl-1ms-0p12Vpus` | correct | 0.281 | 0.4887 | 0.432 | correct | 0.0 us | +1.1 mV | +0.4 mV |

### full, tt, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.1 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `qs-sweep` | 0.4982 | 0.854 | 0.3690 | 0.000 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.582 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.2 us | +585.2 mV | +19.6 mV |
| `4a-10ns` | correct | 0.579 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.2 us | +658.7 mV | +21.5 mV |
| `4a-1ns` | correct | 0.579 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.3 us | +654.8 mV | +22.7 mV |
| `4b-od-3us` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +39.0 mV | +5.7 mV |
| `4b-0p60-3us` | correct | 0.512 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.2 us | +123.9 mV | +16.0 mV |
| `4b-od-100us` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +39.0 mV | +5.7 mV |
| `4b-0p60-100us` | correct | 0.562 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.2 us | +272.6 mV | +21.9 mV |
| `rr-0p60-1us-12Vps` | correct | 0.582 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.582 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p60-3us-12Vps` | correct | 0.512 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.512 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p60-100us-12Vps` | correct | 0.559 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.562 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-od-1us-12Vps` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-od-3us-12Vps` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-od-100us-12Vps` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.509 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p30-1us-12Vps` | correct | 0.045 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.045 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p30-3us-12Vps` | correct | 0.063 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.063 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p30-100us-12Vps` | correct | 0.063 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.063 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `4c-cold-W-slow` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `4c-step` | correct | 0.369 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.4 us | +699.3 mV | +553.9 mV |
| `z-3us-100ns` | correct | 0.000 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.4 us | +698.1 mV | +569.2 mV |
| `z-100us-100ns` | correct | 0.000 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.4 us | +698.1 mV | +585.8 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.369 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `vl-1ms-0p12Vpus` | correct | 0.369 | 0.4982 | 0.556 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5948 V) | 0.0 us | +1.4 mV | +0.2 mV |

### full, tt, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `qs-sweep` | 0.5190 | 0.749 | 0.2590 | 0.012 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.529 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +129.9 mV | +2.1 mV |
| `4a-10ns` | correct | 0.522 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +213.6 mV | +2.7 mV |
| `4a-1ns` | correct | 0.521 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +199.5 mV | +2.2 mV |
| `4b-od-3us` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +42.0 mV | +0.7 mV |
| `4b-0p60-3us` | correct | 0.555 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +207.8 mV | +2.7 mV |
| `4b-od-100us` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +42.0 mV | +0.8 mV |
| `4b-0p60-100us` | correct | 0.561 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.1 us | +248.9 mV | +3.1 mV |
| `rr-0p60-1us-12Vps` | correct | 0.529 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.529 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | correct | 0.555 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.555 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | correct | 0.561 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.561 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-1us-12Vps` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-3us-12Vps` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-100us-12Vps` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.519 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | correct | 0.147 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.147 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | correct | 0.255 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.255 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | correct | 0.256 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.256 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `4c-step` | correct | 0.259 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.5 us | +674.5 mV | +544.3 mV |
| `z-3us-100ns` | correct | 0.000 | 0.5193 | 0.749 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.4 us | +675.0 mV | +552.0 mV |
| `z-100us-100ns` | correct | 0.000 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.4 us | +674.6 mV | +556.6 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.270 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | correct | 0.259 | 0.5190 | 0.747 | correct (model extrapolation: VBE Q1/Q2 0.5117/0.4375 V) | 0.0 us | +1.8 mV | +0.0 mV |

### full, ss, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | - | - | - | no result | - | - | -
| `W-100us` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `qs-sweep` | 0.4883 | 0.915 | 0.0768 | 0.000 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.3 us | +702.2 mV | +23.5 mV |
| `4a-10ns` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.3 us | +704.8 mV | +25.1 mV |
| `4a-1ns` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.3 us | +706.0 mV | +24.6 mV |
| `4b-od-3us` | correct | 0.528 | 0.4883 | 0.431 | correct | 0.1 us | +30.3 mV | +10.7 mV |
| `4b-0p60-3us` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.3 us | +702.3 mV | +25.3 mV |
| `4b-od-100us` | correct | 0.528 | 0.4883 | 0.431 | correct | 0.1 us | +30.3 mV | +10.7 mV |
| `4b-0p60-100us` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.2 us | +702.4 mV | +23.1 mV |
| `rr-0p60-1us-12Vps` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-0p60-3us-12Vps` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-0p60-100us-12Vps` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.590 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-od-1us-12Vps` | correct | 0.526 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.526 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-od-3us-12Vps` | correct | 0.528 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.528 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-od-100us-12Vps` | correct | 0.528 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.528 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-0p30-1us-12Vps` | correct | 0.015 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.015 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-0p30-3us-12Vps` | correct | 0.014 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.014 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `rr-0p30-100us-12Vps` | correct | 0.001 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.001 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `4c-cold-W-slow` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `4c-step` | correct | 0.077 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.4883 | 0.431 | correct | 0.4 us | +707.9 mV | +575.7 mV |
| `z-3us-100ns` | correct | 0.000 | 0.4883 | 0.431 | correct | 0.4 us | +707.9 mV | +577.0 mV |
| `z-100us-100ns` | correct | 0.000 | 0.4883 | 0.431 | correct | 0.3 us | +705.0 mV | +24.7 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `z-10ms-12Vps` | correct | -0.000 | 0.4883 | 0.431 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.077 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |
| `vl-1ms-0p12Vpus` | correct | 0.077 | 0.4883 | 0.431 | correct | 0.0 us | +1.2 mV | +0.4 mV |

No result for 1: `W-1ms`

### full, ss, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `qs-sweep` | 0.4976 | 0.843 | 0.2343 | 0.000 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.589 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.2 us | +649.0 mV | +17.0 mV |
| `4a-10ns` | correct | 0.579 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.2 us | +659.7 mV | +19.8 mV |
| `4a-1ns` | correct | 0.578 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.3 us | +654.0 mV | +17.8 mV |
| `4b-od-3us` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +40.2 mV | +5.0 mV |
| `4b-0p60-3us` | correct | 0.352 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.1 us | +51.4 mV | +5.3 mV |
| `4b-od-100us` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +40.2 mV | +5.0 mV |
| `4b-0p60-100us` | correct | 0.293 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +13.5 mV | +2.0 mV |
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | correct | 0.589 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | correct | 0.352 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | correct | 0.293 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-od-1us-12Vps` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-od-3us-12Vps` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-od-100us-12Vps` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.506 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-0p30-1us-12Vps` | correct | 0.031 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.031 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-0p30-3us-12Vps` | correct | 0.024 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.024 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `rr-0p30-100us-12Vps` | correct | 0.017 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.017 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `4c-cold-W-slow` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | - | - | - | no result | - | - | -
| `4c-cold-W-100us` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `4c-step` | correct | 0.234 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.4 us | +698.1 mV | +573.7 mV |
| `z-3us-100ns` | correct | 0.000 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.4 us | +698.5 mV | +568.2 mV |
| `z-100us-100ns` | correct | 0.000 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.4 us | +698.5 mV | +532.0 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.234 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |
| `vl-1ms-0p12Vpus` | correct | 0.234 | 0.4976 | 0.555 | correct (model extrapolation: VBE Q1/Q2 0.6498/0.5948 V) | 0.0 us | +1.5 mV | +0.2 mV |

No result for 4: `rr-0p60-1us-12Vps`, `rr-0p60-3us-12Vps`, `rr-0p60-100us-12Vps`, `4c-cold-W-1ms`

### full, ss, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `qs-sweep` | 0.5145 | 0.737 | 0.1820 | 0.006 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.483 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +85.5 mV | +0.7 mV |
| `4a-10ns` | correct | 0.469 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +110.8 mV | +3.4 mV |
| `4a-1ns` | correct | 0.468 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +104.7 mV | +6.2 mV |
| `4b-od-3us` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +43.4 mV | +0.3 mV |
| `4b-0p60-3us` | correct | 0.510 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +109.9 mV | +0.7 mV |
| `4b-od-100us` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +43.4 mV | +0.4 mV |
| `4b-0p60-100us` | correct | 0.516 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.1 us | +117.6 mV | +0.8 mV |
| `rr-0p60-1us-12Vps` | correct | 0.483 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.483 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | correct | 0.510 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.510 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | correct | 0.516 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.516 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-od-1us-12Vps` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-od-3us-12Vps` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-od-100us-12Vps` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.515 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | correct | 0.087 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.087 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | correct | 0.054 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.054 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | correct | 0.157 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.157 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `4c-step` | correct | 0.152 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.5144 | 0.733 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.4 us | +682.9 mV | +523.2 mV |
| `z-3us-100ns` | correct | 0.000 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.4 us | +678.4 mV | +543.8 mV |
| `z-100us-100ns` | correct | 0.000 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.4 us | +678.6 mV | +549.6 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.149 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | correct | 0.319 | 0.5145 | 0.736 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4370 V) | 0.0 us | +1.9 mV | +0.0 mV |

### full, ff, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `qs-sweep` | 0.4890 | 0.920 | 0.3809 | 0.000 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.3 us | +704.4 mV | +33.8 mV |
| `4a-10ns` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.3 us | +705.7 mV | +34.7 mV |
| `4a-1ns` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.3 us | +706.1 mV | +34.9 mV |
| `4b-od-3us` | correct | 0.803 | 0.4890 | 0.433 | correct | 0.1 us | +52.2 mV | +37.4 mV |
| `4b-0p60-3us` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.3 us | +704.4 mV | +33.8 mV |
| `4b-od-100us` | correct | 0.829 | 0.4890 | 0.433 | correct | 0.2 us | +347.6 mV | +45.3 mV |
| `4b-0p60-100us` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.3 us | +704.4 mV | +33.7 mV |
| `rr-0p60-1us-12Vps` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p60-3us-12Vps` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p60-100us-12Vps` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.594 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-od-1us-12Vps` | correct | 0.658 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.658 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-od-3us-12Vps` | correct | 0.803 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.803 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-od-100us-12Vps` | correct | 0.829 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.829 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p30-1us-12Vps` | correct | 0.059 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.059 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p30-3us-12Vps` | correct | 0.059 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.059 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `rr-0p30-100us-12Vps` | correct | 0.059 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.059 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `4c-cold-W-slow` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `4c-step` | correct | 0.381 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.4890 | 0.433 | correct | 0.4 us | +707.4 mV | +569.8 mV |
| `z-3us-100ns` | correct | 0.000 | 0.4890 | 0.433 | correct | 0.4 us | +707.4 mV | +585.8 mV |
| `z-100us-100ns` | correct | 0.000 | 0.4890 | 0.433 | correct | 0.4 us | +707.5 mV | +591.6 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.4890 | 0.433 | correct | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.381 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |
| `vl-1ms-0p12Vpus` | correct | 0.381 | 0.4890 | 0.433 | correct | 0.0 us | +1.1 mV | +0.4 mV |

### full, ff, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.1 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `qs-sweep` | 0.4988 | 0.852 | 0.3852 | 0.000 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.584 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.2 us | +606.8 mV | +23.9 mV |
| `4a-10ns` | correct | 0.583 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.2 us | +668.8 mV | +26.3 mV |
| `4a-1ns` | correct | 0.583 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.3 us | +667.6 mV | +28.6 mV |
| `4b-od-3us` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +37.4 mV | +6.4 mV |
| `4b-0p60-3us` | correct | 0.563 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.2 us | +259.4 mV | +26.2 mV |
| `4b-od-100us` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +37.4 mV | +6.4 mV |
| `4b-0p60-100us` | correct | 0.554 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.2 us | +201.1 mV | +25.0 mV |
| `rr-0p60-1us-12Vps` | correct | 0.584 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.584 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p60-3us-12Vps` | correct | 0.563 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.563 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p60-100us-12Vps` | correct | 0.554 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.554 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-od-1us-12Vps` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-od-3us-12Vps` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-od-100us-12Vps` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.509 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p30-1us-12Vps` | correct | 0.137 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.140 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p30-3us-12Vps` | correct | 0.211 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.211 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `rr-0p30-100us-12Vps` | correct | 0.211 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.211 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `4c-cold-W-slow` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `4c-step` | correct | 0.385 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.4 us | +697.7 mV | +560.9 mV |
| `z-3us-100ns` | correct | 0.000 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.4 us | +698.0 mV | +564.8 mV |
| `z-100us-100ns` | correct | 0.000 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.4 us | +698.0 mV | +563.0 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.385 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |
| `vl-1ms-0p12Vpus` | correct | 0.385 | 0.4988 | 0.558 | correct (model extrapolation: VBE Q1/Q2 0.6499/0.5949 V) | 0.0 us | +1.4 mV | +0.2 mV |

### full, ff, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `W-slow` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-10ms` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-1ms` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `W-100us` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `W-fast` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `qs-sweep` | 0.5312 | 0.748 | 0.3600 | 0.021 | no return (ends at 0.40 V) | - | - | -
| `4a-100ns` | correct | 0.557 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.1 us | +190.4 mV | +4.4 mV |
| `4a-10ns` | correct | 0.553 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.2 us | +386.2 mV | +1.6 mV |
| `4a-1ns` | correct | 0.553 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.1 us | +362.3 mV | +1.3 mV |
| `4b-od-3us` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.1 us | +38.7 mV | +1.3 mV |
| `4b-0p60-3us` | correct | 0.575 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.1 us | +386.0 mV | +3.8 mV |
| `4b-od-100us` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.1 us | +38.7 mV | +1.2 mV |
| `4b-0p60-100us` | correct | 0.578 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.1 us | +435.3 mV | +2.8 mV |
| `rr-0p60-1us-12Vps` | correct | 0.557 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.557 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-0p60-3us-12Vps` | correct | 0.575 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.575 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-0p60-100us-12Vps` | correct | 0.578 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.578 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-od-1us-12Vps` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-od-3us-12Vps` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-od-100us-12Vps` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.529 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-0p30-1us-12Vps` | correct | 0.230 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.230 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | correct | 0.280 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.280 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `rr-0p30-100us-12Vps` | correct | 0.280 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.280 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `4c-cold-W-slow` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `4c-step` | correct | 0.360 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.5 us | +662.8 mV | +532.5 mV |
| `z-3us-100ns` | correct | 0.000 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.4 us | +662.9 mV | +539.3 mV |
| `z-100us-100ns` | correct | 0.000 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.4 us | +662.8 mV | +541.1 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.0 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.0 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.358 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |
| `vl-1ms-0p12Vpus` | correct | 0.360 | 0.5312 | 0.776 | correct (model extrapolation: VBE Q1/Q2 0.5131/0.4387 V) | 0.0 us | +1.6 mV | +0.1 mV |

## Restart verdicts over every dip

- **full**: 303 reported dip units; correct before the dip and correct after it: 303; correct before and **wrong after**: 0; not correct before the dip (so no restart was asked of it): 0, of which 0 never started (no Q1 current 1 us before the fall) and 0 were active but outside the band; undetermined: 0. Of these units, 201 end in a model extrapolation.
- **nostartup**: 296 reported dip units; correct before the dip and correct after it: 58; correct before and **wrong after**: 0; not correct before the dip (so no restart was asked of it): 238, of which 204 never started (no Q1 current 1 us before the fall) and 34 were active but outside the band; undetermined: 0. Of these units, 92 end in a model extrapolation.
  - Failed restarts (correct before, wrong after): none

## `nostartup` control on every dip and restart

`nostartup` removes `Q3`, `MSP1`, `MSP2`, `MSPD1`, `MSPD2`, `MSPD3`, `MSPD4`, `MSPD5`, `MSPD6`, `MSIP`, `MSIN`, `MSUSW`. A copy that was not in the correct state before the dip never started and is not a failed restart; the column says which.


### nostartup, tt, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +24.2 mV | +0.0 mV |
| `4a-10ns` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +104.1 mV | +0.0 mV |
| `4a-1ns` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +131.1 mV | +0.0 mV |
| `4b-od-3us` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +14.1 mV | +0.0 mV |
| `4b-0p60-3us` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +24.4 mV | +0.0 mV |
| `4b-od-100us` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +14.1 mV | +0.0 mV |
| `4b-0p60-100us` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +24.4 mV | +0.0 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.000 | 0.0081 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.1 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.000 | 0.0081 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.1 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.000 | 0.0081 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.1 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-1us-12Vps` | not correct | 0.000 | 0.0057 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.5 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-3us-12Vps` | not correct | 0.000 | 0.0057 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.5 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-100us-12Vps` | not correct | 0.000 | 0.0057 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.5 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.000 | 0.0085 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.9 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.000 | 0.0085 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.9 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.000 | 0.0085 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.9 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.0085 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.8 mV |
| `4c-cold-W-10ms` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `4c-step` | not correct | 0.000 | 0.0084 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.9 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +49.7 mV | +0.0 mV |
| `z-3us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +50.2 mV | +0.0 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +50.2 mV | +0.0 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `z-10ms-12Vps` | not correct | -0.000 | 0.0085 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.8 mV |
| `vl-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |

### nostartup, tt, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +23.4 mV | +1.3 mV |
| `4a-10ns` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +104.0 mV | +1.3 mV |
| `4a-1ns` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +131.0 mV | +1.3 mV |
| `4b-od-3us` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +13.1 mV | +1.3 mV |
| `4b-0p60-3us` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +23.6 mV | +1.3 mV |
| `4b-od-100us` | not correct | 0.000 | 0.0017 | 0.000 | **off: no Q1 current, vref collapsed** | - | +13.1 mV | +1.4 mV |
| `4b-0p60-100us` | not correct | 0.000 | 0.0017 | 0.000 | **off: no Q1 current, vref collapsed** | - | +23.7 mV | +1.3 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.000 | 0.0017 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-od-1us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-od-3us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-od-100us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.000 | 0.0017 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.4 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `4c-cold-W-slow` | - | n/a | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `4c-cold-W-10ms` | - | n/a | 0.0060 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.9 mV |
| `4c-cold-W-1ms` | - | n/a | 0.0008 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.7 mV |
| `4c-cold-W-100us` | - | n/a | 0.0003 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.3 mV |
| `4c-cold-W-fast` | - | n/a | 0.0003 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.3 mV | +0.3 mV |
| `4c-step` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.0011 | 0.000 | **off: no Q1 current, vref collapsed** | - | +50.0 mV | +0.9 mV |
| `z-3us-100ns` | not correct | 0.000 | 0.0010 | -0.000 | **off: no Q1 current, vref collapsed** | - | +50.6 mV | +0.8 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.0003 | -0.000 | **off: no Q1 current, vref collapsed** | - | +50.6 mV | +0.3 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.0011 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.9 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.0003 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.3 mV | +0.3 mV |
| `z-10ms-12Vps` | not correct | 0.000 | 0.0067 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `vl-3us-0p12Vpus` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.3 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.000 | 0.0020 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +1.6 mV |

### nostartup, tt, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | correct | 0.525 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.1 us | +122.7 mV | +1.1 mV |
| `4a-10ns` | correct | 0.517 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.1 us | +200.3 mV | +0.7 mV |
| `4a-1ns` | correct | 0.516 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.1 us | +188.2 mV | +0.9 mV |
| `4b-od-3us` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +41.2 mV | +0.6 mV |
| `4b-0p60-3us` | correct | 0.552 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.1 us | +193.1 mV | +1.8 mV |
| `4b-od-100us` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +41.2 mV | +0.5 mV |
| `4b-0p60-100us` | correct | 0.559 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.1 us | +232.7 mV | +1.4 mV |
| `rr-0p60-1us-12Vps` | correct | 0.525 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | correct | 0.525 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | correct | 0.552 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | correct | 0.552 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | correct | 0.559 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | correct | 0.559 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-1us-12Vps` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-3us-12Vps` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-100us-12Vps` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | correct | 0.515 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | correct | 0.144 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | correct | 0.144 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | correct | 0.103 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | correct | 0.103 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | correct | 0.086 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | correct | 0.086 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.2 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 116.8 us | +48.1 mV | +488.9 mV |
| `4c-step` | correct | 0.239 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | correct | 0.000 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 246.6 us | +0.0 mV | +509.0 mV |
| `z-3us-100ns` | correct | 0.000 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 266.5 us | +0.0 mV | +511.1 mV |
| `z-100us-100ns` | correct | 0.000 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 272.8 us | +0.0 mV | +511.8 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 233.0 us | +0.0 mV | +507.5 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 258.6 us | +0.0 mV | +510.3 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.256 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | correct | 0.239 | 0.5142 | 0.737 | correct (model extrapolation: VBE Q1/Q2 0.5113/0.4370 V) | 0.0 us | +1.8 mV | +0.0 mV |

### nostartup, ss, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +24.7 mV | +0.0 mV |
| `4a-10ns` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +105.7 mV | +0.0 mV |
| `4a-1ns` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +133.0 mV | +0.0 mV |
| `4b-od-3us` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +14.4 mV | +0.0 mV |
| `4b-0p60-3us` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +24.9 mV | +0.0 mV |
| `4b-od-100us` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +14.4 mV | +0.0 mV |
| `4b-0p60-100us` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +24.9 mV | +0.0 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-1us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-3us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-100us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `4c-step` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +50.7 mV | +0.0 mV |
| `z-3us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +51.2 mV | +0.0 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +51.2 mV | +0.0 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `z-10ms-12Vps` | not correct | -0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |

### nostartup, ss, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +25.1 mV | +0.0 mV |
| `4a-10ns` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +106.8 mV | +0.0 mV |
| `4a-1ns` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +134.1 mV | +0.0 mV |
| `4b-od-3us` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +14.7 mV | +0.0 mV |
| `4b-0p60-3us` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +25.4 mV | +0.0 mV |
| `4b-od-100us` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +14.7 mV | +0.0 mV |
| `4b-0p60-100us` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +25.4 mV | +0.0 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-1us-12Vps` | not correct | 0.000 | 0.0013 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-3us-12Vps` | not correct | 0.000 | 0.0013 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-od-100us-12Vps` | not correct | 0.000 | 0.0013 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `4c-cold-W-10ms` | - | n/a | 0.0002 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `4c-cold-W-1ms` | - | n/a | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.1 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `4c-step` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +51.7 mV | +0.0 mV |
| `z-3us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +52.2 mV | +0.0 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.0000 | -0.000 | **off: no Q1 current, vref collapsed** | - | +52.1 mV | +0.0 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `z-10ms-12Vps` | not correct | 0.000 | 0.0016 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.1 mV |
| `vl-3us-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.000 | 0.0000 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.6 mV | +0.0 mV |

### nostartup, ss, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | correct | 0.481 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +82.6 mV | +0.9 mV |
| `4a-10ns` | correct | 0.467 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +108.3 mV | +4.5 mV |
| `4a-1ns` | correct | 0.466 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +102.3 mV | +7.6 mV |
| `4b-od-3us` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +42.2 mV | +0.5 mV |
| `4b-0p60-3us` | correct | 0.508 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +105.9 mV | +0.9 mV |
| `4b-od-100us` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +42.2 mV | +0.5 mV |
| `4b-0p60-100us` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.1 us | +113.1 mV | +0.9 mV |
| `rr-0p60-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-1us-0p12Vpus` | correct | 0.481 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-3us-0p12Vpus` | correct | 0.508 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-0p60-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p60-100us-0p12Vpus` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.8 mV | +0.0 mV |
| `rr-od-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-1us-0p12Vpus` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-od-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-3us-0p12Vpus` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-od-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-od-100us-0p12Vpus` | correct | 0.514 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p30-1us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-1us-0p12Vpus` | correct | 0.087 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-3us-0p12Vpus` | correct | 0.053 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 7.0 us | +46.1 mV | +425.6 mV |
| `rr-0p30-100us-12Vps` | - | - | - | - | no result | - | - | -
| `rr-0p30-100us-0p12Vpus` | correct | 0.019 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 210.6 us | +0.0 mV | +485.1 mV |
| `4c-cold-W-slow` | - | n/a | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 892.5 us | +45.0 mV | +507.6 mV |
| `4c-cold-W-fast` | - | n/a | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 1055.4 us | +0.0 mV | +510.0 mV |
| `4c-step` | - | - | - | - | no result | - | - | -
| `z-1us-100ns` | correct | 0.000 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 1058.8 us | +45.7 mV | +510.1 mV |
| `z-3us-100ns` | correct | 0.000 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 1164.6 us | +0.0 mV | +511.5 mV |
| `z-100us-100ns` | correct | 0.000 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 1217.2 us | +0.0 mV | +512.2 mV |
| `z-1us-0p12Vpus` | correct | 0.000 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 1067.9 us | +46.0 mV | +510.2 mV |
| `z-100us-0p12Vpus` | correct | 0.000 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 1204.5 us | +0.0 mV | +512.0 mV |
| `z-10ms-12Vps` | correct | 0.000 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | correct | 0.147 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.9 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | correct | 0.082 | 0.5136 | 0.735 | correct (model extrapolation: VBE Q1/Q2 0.5112/0.4369 V) | 0.0 us | +1.9 mV | +0.0 mV |

No result for 10: `rr-0p60-1us-12Vps`, `rr-0p60-3us-12Vps`, `rr-0p60-100us-12Vps`, `rr-od-1us-12Vps`, `rr-od-3us-12Vps`, `rr-od-100us-12Vps`, `rr-0p30-1us-12Vps`, `rr-0p30-3us-12Vps`, `rr-0p30-100us-12Vps`, `4c-step`

### nostartup, ff, -40 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.000 | 0.0039 | -0.000 | **off: no Q1 current, vref collapsed** | - | +20.1 mV | +3.7 mV |
| `4a-10ns` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +99.3 mV | +3.7 mV |
| `4a-1ns` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +126.2 mV | +3.7 mV |
| `4b-od-3us` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +10.2 mV | +3.7 mV |
| `4b-0p60-3us` | not correct | 0.000 | 0.0039 | -0.000 | **off: no Q1 current, vref collapsed** | - | +20.4 mV | +3.7 mV |
| `4b-od-100us` | not correct | 0.000 | 0.0040 | 0.000 | **off: no Q1 current, vref collapsed** | - | +10.1 mV | +3.9 mV |
| `4b-0p60-100us` | not correct | 0.000 | 0.0039 | -0.000 | **off: no Q1 current, vref collapsed** | - | +20.4 mV | +3.7 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-od-1us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-od-3us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-od-100us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.000 | 0.0040 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.9 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.000 | 0.0039 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.000 | 0.0038 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `4c-cold-W-slow` | - | n/a | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `4c-cold-W-10ms` | - | n/a | 0.0126 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +9.9 mV |
| `4c-cold-W-1ms` | - | n/a | 0.0003 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.3 mV |
| `4c-cold-W-100us` | - | n/a | 0.0002 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `4c-cold-W-fast` | - | n/a | 0.0002 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.4 mV | +0.1 mV |
| `4c-step` | not correct | 0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.0025 | -0.000 | **off: no Q1 current, vref collapsed** | - | +46.7 mV | +2.4 mV |
| `z-3us-100ns` | not correct | -0.000 | 0.0022 | -0.000 | **off: no Q1 current, vref collapsed** | - | +47.5 mV | +2.2 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.0005 | -0.000 | **off: no Q1 current, vref collapsed** | - | +48.7 mV | +0.5 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.0024 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +2.3 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.0005 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.1 mV | +0.5 mV |
| `z-10ms-12Vps` | not correct | -0.000 | 0.0151 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +0.2 mV |
| `vl-3us-0p12Vpus` | not correct | 0.000 | 0.0039 | -0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.7 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.000 | 0.0041 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +3.9 mV |

### nostartup, ff, 27 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.018 | 0.0489 | 0.000 | **off: no Q1 current, vref collapsed** | - | +1.6 mV | +22.5 mV |
| `4a-10ns` | not correct | 0.018 | 0.0491 | 0.000 | **off: no Q1 current, vref collapsed** | - | +75.2 mV | +22.4 mV |
| `4a-1ns` | not correct | 0.018 | 0.0491 | 0.000 | **off: no Q1 current, vref collapsed** | - | +99.9 mV | +22.3 mV |
| `4b-od-3us` | not correct | 0.021 | 0.0488 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +22.7 mV |
| `4b-0p60-3us` | not correct | 0.018 | 0.0489 | 0.000 | **off: no Q1 current, vref collapsed** | - | +1.9 mV | +22.6 mV |
| `4b-od-100us` | not correct | 0.019 | 0.0478 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +24.0 mV |
| `4b-0p60-100us` | not correct | 0.015 | 0.0470 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.1 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.018 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.018 | 0.0488 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +22.7 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.018 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.018 | 0.0487 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +22.8 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.015 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.015 | 0.0469 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.3 mV |
| `rr-od-1us-12Vps` | not correct | 0.021 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.021 | 0.0488 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +22.7 mV |
| `rr-od-3us-12Vps` | not correct | 0.021 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.021 | 0.0488 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +22.7 mV |
| `rr-od-100us-12Vps` | not correct | 0.019 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.019 | 0.0478 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +24.0 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.013 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.013 | 0.0485 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +23.0 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.015 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.015 | 0.0483 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +23.3 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.009 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.009 | 0.0448 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +28.5 mV |
| `4c-cold-W-slow` | - | n/a | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `4c-cold-W-10ms` | - | n/a | 0.0516 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +19.9 mV |
| `4c-cold-W-1ms` | - | n/a | 0.0387 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +34.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.0276 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +27.3 mV |
| `4c-cold-W-fast` | - | n/a | 0.0261 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.9 mV |
| `4c-step` | not correct | 0.013 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.0332 | 0.000 | **off: no Q1 current, vref collapsed** | - | +17.9 mV | +32.0 mV |
| `z-3us-100ns` | not correct | 0.000 | 0.0293 | 0.000 | **off: no Q1 current, vref collapsed** | - | +21.3 mV | +28.8 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.0241 | 0.000 | **off: no Q1 current, vref collapsed** | - | +25.7 mV | +24.0 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.0326 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +31.5 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.0243 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +24.2 mV |
| `z-10ms-12Vps` | not correct | 0.000 | 0.0778 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +25.8 mV |
| `vl-3us-0p12Vpus` | not correct | 0.016 | 0.0486 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +23.0 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.005 | 0.0413 | 0.000 | **off: no Q1 current, vref collapsed** | - | +0.0 mV | +32.8 mV |

### nostartup, ff, 125 C

| waveform | state 1 us before the fall | vref at the dip bottom (V) | vref end (V) | I_C(Q1) end (uA) | end state | settling (us) | over (mV) | under (mV) |
|---|---|---|---|---|---|---|---|---|
| `4a-100ns` | not correct | 0.550 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +167.0 mV | +3.3 mV |
| `4a-10ns` | not correct | 0.546 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +329.5 mV | +1.3 mV |
| `4a-1ns` | not correct | 0.545 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +309.4 mV | +1.2 mV |
| `4b-od-3us` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +40.0 mV | +1.1 mV |
| `4b-0p60-3us` | not correct | 0.572 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +336.8 mV | +3.7 mV |
| `4b-od-100us` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +40.0 mV | +1.0 mV |
| `4b-0p60-100us` | not correct | 0.576 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +403.9 mV | +2.6 mV |
| `rr-0p60-1us-12Vps` | not correct | 0.550 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-0p60-1us-0p12Vpus` | not correct | 0.550 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `rr-0p60-3us-12Vps` | not correct | 0.572 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-0p60-3us-0p12Vpus` | not correct | 0.572 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.1 mV |
| `rr-0p60-100us-12Vps` | not correct | 0.576 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-0p60-100us-0p12Vpus` | not correct | 0.576 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `rr-od-1us-12Vps` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-od-1us-0p12Vpus` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.1 mV |
| `rr-od-3us-12Vps` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-od-3us-0p12Vpus` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `rr-od-100us-12Vps` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-od-100us-0p12Vpus` | not correct | 0.516 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.1 mV |
| `rr-0p30-1us-12Vps` | not correct | 0.221 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-0p30-1us-0p12Vpus` | not correct | 0.221 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `rr-0p30-3us-12Vps` | not correct | 0.208 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-0p30-3us-0p12Vpus` | not correct | 0.208 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `rr-0p30-100us-12Vps` | not correct | 0.205 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `rr-0p30-100us-0p12Vpus` | not correct | 0.205 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `4c-cold-W-slow` | - | n/a | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-10ms` | - | n/a | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-1ms` | - | n/a | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `4c-cold-W-100us` | - | n/a | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.2 mV | +0.0 mV |
| `4c-cold-W-fast` | - | n/a | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.1 mV |
| `4c-step` | not correct | 0.353 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `z-1us-100ns` | not correct | 0.000 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +505.6 mV |
| `z-3us-100ns` | not correct | 0.000 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +508.6 mV |
| `z-100us-100ns` | not correct | 0.000 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +509.0 mV |
| `z-1us-0p12Vpus` | not correct | 0.000 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +489.4 mV |
| `z-100us-0p12Vpus` | not correct | 0.000 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +494.8 mV |
| `z-10ms-12Vps` | not correct | 0.000 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +0.0 mV | +0.0 mV |
| `vl-3us-0p12Vpus` | not correct | 0.350 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.0 mV |
| `vl-1ms-0p12Vpus` | not correct | 0.353 | 0.5149 | 0.739 | **active but out of band (-3.1 %)** (model extrapolation: VBE Q1/Q2 0.5113/0.4371 V) | - | +1.7 mV | +0.1 mV |

## Partly discharged restart (0 V dips)

DUT node voltages (V) at the end of the bottom hold, just before the return, for the full circuit at tt / 27 C, and the supply at the same instant. `z-10ms-12Vps` holds 0 V for 10 ms and is the discharged reference; `z-1us-100ns` holds it for 1 us.

| waveform | vdd | na | ne | vg | nb | nl | tail | nbias | su_c | su_s | su_on |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `z-1us-100ns` tt/27 | 0.0000 | 0.0006 | 0.0009 | -0.1045 | 0.0009 | -0.0922 | -0.0918 | 0.0205 | -0.1930 | -0.0275 | -0.0186 |
| `z-1us-100ns` ss/-40 | 0.0000 | 0.0003 | 0.0008 | -0.1677 | 0.0008 | -0.1186 | -0.1094 | 0.0878 | -0.2874 | -0.0484 | -0.0373 |
| `z-1us-100ns` ff/125 | 0.0000 | 0.0007 | 0.0008 | -0.0179 | 0.0007 | -0.0149 | -0.0148 | 0.0002 | -0.0410 | -0.0145 | 0.0001 |
| `z-3us-100ns` tt/27 | 0.0000 | 0.0002 | 0.0001 | -0.0815 | 0.0001 | -0.0733 | -0.0730 | 0.0062 | -0.1626 | -0.0090 | -0.0129 |
| `z-3us-100ns` ss/-40 | 0.0000 | 0.0001 | 0.0001 | -0.1552 | 0.0001 | -0.1116 | -0.1097 | 0.0707 | -0.2726 | -0.0233 | -0.0353 |
| `z-3us-100ns` ff/125 | 0.0000 | 0.0001 | 0.0000 | -0.0019 | 0.0000 | -0.0015 | -0.0015 | 0.0000 | -0.0106 | -0.0019 | 0.0000 |
| `z-100us-100ns` tt/27 | 0.0000 | 0.0000 | 0.0000 | -0.0089 | 0.0000 | -0.0072 | -0.0071 | 0.0000 | -0.0565 | -0.0006 | 0.0001 |
| `z-100us-100ns` ss/-40 | 0.0000 | 0.0000 | 0.0000 | -0.0947 | 0.0000 | -0.0782 | -0.0776 | 0.0276 | -0.1988 | -0.0032 | -0.0305 |
| `z-100us-100ns` ff/125 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| `z-1us-0p12Vpus` tt/27 | 0.0000 | 0.0006 | 0.0009 | -0.1045 | 0.0009 | -0.0922 | -0.0918 | 0.0205 | -0.1930 | -0.0275 | -0.0186 |
| `z-1us-0p12Vpus` ss/-40 | 0.0000 | 0.0003 | 0.0008 | -0.1677 | 0.0008 | -0.1186 | -0.1094 | 0.0878 | -0.2874 | -0.0484 | -0.0373 |
| `z-1us-0p12Vpus` ff/125 | 0.0000 | 0.0007 | 0.0008 | -0.0179 | 0.0007 | -0.0149 | -0.0148 | 0.0002 | -0.0410 | -0.0145 | 0.0001 |
| `z-10ms-12Vps` tt/27 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | -0.0000 | 0.0000 | -0.0000 |
| `z-10ms-12Vps` ss/-40 | 0.0000 | -0.0000 | 0.0000 | -0.0178 | 0.0000 | -0.0143 | -0.0141 | 0.0000 | -0.0626 | -0.0079 | -0.0049 |
| `z-10ms-12Vps` ff/125 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

## Wrong states and repairs

Node voltages at the end of the hold (V). The repair for a `nostartup` unit is the startup circuit itself: the `full` unit of the same waveform, corner and temperature is the rerun. For a mismatch draw that did not start, the paired draw on the other ramp is tried, then the same seed under the `full` circuit's plain sections is not available (a plain section has no draw).

| unit | end state | na | ne | vg | nb | nl | tail | nbias | su_c | su_s | su_on | repair | rerun |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `nostartup_4a-100ns_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_ff_125`: correct |
| `nostartup_4a-100ns_ff_27` | off: no Q1 current, vref collapsed | 0.1160 | 0.1160 | 0.9612 | 0.1160 | 0.9647 | 0.0779 | 0.1131 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_ff_27`: correct |
| `nostartup_4a-100ns_ff_m40` | off: no Q1 current, vref collapsed | 0.0091 | 0.0091 | 0.9696 | 0.0091 | 1.0125 | 0.0044 | 0.1129 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_ff_m40`: correct |
| `nostartup_4a-100ns_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_ss_27`: correct |
| `nostartup_4a-100ns_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_ss_m40`: correct |
| `nostartup_4a-100ns_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_tt_27`: correct |
| `nostartup_4a-100ns_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-100ns_tt_m40`: correct |
| `nostartup_4a-10ns_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_ff_125`: correct |
| `nostartup_4a-10ns_ff_27` | off: no Q1 current, vref collapsed | 0.1163 | 0.1163 | 0.9611 | 0.1163 | 0.9646 | 0.0781 | 0.1132 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_ff_27`: correct |
| `nostartup_4a-10ns_ff_m40` | off: no Q1 current, vref collapsed | 0.0091 | 0.0091 | 0.9696 | 0.0091 | 1.0125 | 0.0044 | 0.1129 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_ff_m40`: correct |
| `nostartup_4a-10ns_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_ss_27`: correct |
| `nostartup_4a-10ns_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_ss_m40`: correct |
| `nostartup_4a-10ns_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_tt_27`: correct |
| `nostartup_4a-10ns_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-10ns_tt_m40`: correct |
| `nostartup_4a-1ns_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_ff_125`: correct |
| `nostartup_4a-1ns_ff_27` | off: no Q1 current, vref collapsed | 0.1164 | 0.1164 | 0.9611 | 0.1164 | 0.9645 | 0.0781 | 0.1132 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_ff_27`: correct |
| `nostartup_4a-1ns_ff_m40` | off: no Q1 current, vref collapsed | 0.0091 | 0.0091 | 0.9696 | 0.0091 | 1.0125 | 0.0044 | 0.1129 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_ff_m40`: correct |
| `nostartup_4a-1ns_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_ss_27`: correct |
| `nostartup_4a-1ns_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_ss_m40`: correct |
| `nostartup_4a-1ns_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_tt_27`: correct |
| `nostartup_4a-1ns_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4a-1ns_tt_m40`: correct |
| `nostartup_4b-0p60-100us_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_ff_125`: correct |
| `nostartup_4b-0p60-100us_ff_27` | off: no Q1 current, vref collapsed | 0.1114 | 0.1114 | 0.9626 | 0.1114 | 0.9662 | 0.0752 | 0.1119 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_ff_27`: correct |
| `nostartup_4b-0p60-100us_ff_m40` | off: no Q1 current, vref collapsed | 0.0093 | 0.0093 | 0.9692 | 0.0093 | 1.0124 | 0.0044 | 0.1133 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_ff_m40`: correct |
| `nostartup_4b-0p60-100us_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1065 | 0.0001 | 1.0568 | 0.0646 | 0.0061 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_ss_27`: correct |
| `nostartup_4b-0p60-100us_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1484 | 0.0000 | 1.0532 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_ss_m40`: correct |
| `nostartup_4b-0p60-100us_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0204 | 0.0039 | 1.0246 | 0.0389 | 0.0501 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_tt_27`: correct |
| `nostartup_4b-0p60-100us_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0962 | 0.0000 | 1.0589 | 0.0499 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-100us_tt_m40`: correct |
| `nostartup_4b-0p60-3us_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_ff_125`: correct |
| `nostartup_4b-0p60-3us_ff_27` | off: no Q1 current, vref collapsed | 0.1158 | 0.1158 | 0.9613 | 0.1158 | 0.9647 | 0.0778 | 0.1131 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_ff_27`: correct |
| `nostartup_4b-0p60-3us_ff_m40` | off: no Q1 current, vref collapsed | 0.0091 | 0.0091 | 0.9696 | 0.0091 | 1.0125 | 0.0044 | 0.1129 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_ff_m40`: correct |
| `nostartup_4b-0p60-3us_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_ss_27`: correct |
| `nostartup_4b-0p60-3us_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_ss_m40`: correct |
| `nostartup_4b-0p60-3us_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0392 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_tt_27`: correct |
| `nostartup_4b-0p60-3us_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-0p60-3us_tt_m40`: correct |
| `nostartup_4b-od-100us_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_ff_125`: correct |
| `nostartup_4b-od-100us_ff_27` | off: no Q1 current, vref collapsed | 0.1133 | 0.1133 | 0.9620 | 0.1133 | 0.9656 | 0.0764 | 0.1124 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_ff_27`: correct |
| `nostartup_4b-od-100us_ff_m40` | off: no Q1 current, vref collapsed | 0.0096 | 0.0096 | 0.9684 | 0.0096 | 1.0120 | 0.0043 | 0.1141 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_ff_m40`: correct |
| `nostartup_4b-od-100us_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1062 | 0.0001 | 1.0568 | 0.0646 | 0.0062 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_ss_27`: correct |
| `nostartup_4b-od-100us_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1483 | 0.0000 | 1.0533 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_ss_m40`: correct |
| `nostartup_4b-od-100us_tt_27` | off: no Q1 current, vref collapsed | 0.0040 | 0.0040 | 1.0200 | 0.0040 | 1.0243 | 0.0386 | 0.0505 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_tt_27`: correct |
| `nostartup_4b-od-100us_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0959 | 0.0000 | 1.0589 | 0.0498 | 0.0106 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-100us_tt_m40`: correct |
| `nostartup_4b-od-3us_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_ff_125`: correct |
| `nostartup_4b-od-3us_ff_27` | off: no Q1 current, vref collapsed | 0.1157 | 0.1157 | 0.9613 | 0.1157 | 0.9648 | 0.0778 | 0.1131 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_ff_27`: correct |
| `nostartup_4b-od-3us_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_ff_m40`: correct |
| `nostartup_4b-od-3us_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_ss_27`: correct |
| `nostartup_4b-od-3us_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_ss_m40`: correct |
| `nostartup_4b-od-3us_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0210 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_tt_27`: correct |
| `nostartup_4b-od-3us_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4b-od-3us_tt_m40`: correct |
| `nostartup_4c-cold-W-100us_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_ff_125`: correct |
| `nostartup_4c-cold-W-100us_ff_27` | off: no Q1 current, vref collapsed | 0.0655 | 0.0655 | 0.9798 | 0.0655 | 0.9863 | 0.0522 | 0.0954 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_ff_27`: correct |
| `nostartup_4c-cold-W-100us_ff_m40` | off: no Q1 current, vref collapsed | 0.0004 | 0.0004 | 1.0468 | 0.0004 | 1.0488 | 0.0308 | 0.0395 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_ff_m40`: correct |
| `nostartup_4c-cold-W-100us_ss_27` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1296 | 0.0000 | 1.0594 | 0.0669 | 0.0033 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_ss_27`: correct |
| `nostartup_4c-cold-W-100us_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1596 | 0.0000 | 1.0518 | 0.0469 | 0.0093 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_ss_m40`: correct |
| `nostartup_4c-cold-W-100us_tt_27` | off: no Q1 current, vref collapsed | 0.0008 | 0.0008 | 1.0703 | 0.0008 | 1.0510 | 0.0596 | 0.0181 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_tt_27`: correct |
| `nostartup_4c-cold-W-100us_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1307 | 0.0000 | 1.0614 | 0.0529 | 0.0069 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-100us_tt_m40`: correct |
| `nostartup_4c-cold-W-10ms_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_ff_125`: correct |
| `nostartup_4c-cold-W-10ms_ff_27` | off: no Q1 current, vref collapsed | 0.1223 | 0.1223 | 0.9595 | 0.1223 | 0.9626 | 0.0818 | 0.1148 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_ff_27`: correct |
| `nostartup_4c-cold-W-10ms_ff_m40` | off: no Q1 current, vref collapsed | 0.0299 | 0.0299 | 0.9408 | 0.0299 | 0.9916 | 0.0033 | 0.1417 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_ff_m40`: correct |
| `nostartup_4c-cold-W-10ms_ss_27` | off: no Q1 current, vref collapsed | 0.0005 | 0.0005 | 1.0388 | 0.0005 | 1.0344 | 0.0451 | 0.0327 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_ss_27`: correct |
| `nostartup_4c-cold-W-10ms_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1394 | 0.0000 | 1.0528 | 0.0469 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_ss_m40`: correct |
| `nostartup_4c-cold-W-10ms_tt_27` | off: no Q1 current, vref collapsed | 0.0143 | 0.0143 | 0.9798 | 0.0143 | 0.9976 | 0.0238 | 0.0862 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_tt_27`: correct |
| `nostartup_4c-cold-W-10ms_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0673 | 0.0000 | 1.0524 | 0.0427 | 0.0199 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-10ms_tt_m40`: correct |
| `nostartup_4c-cold-W-1ms_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_ff_125`: correct |
| `nostartup_4c-cold-W-1ms_ff_27` | off: no Q1 current, vref collapsed | 0.0917 | 0.0917 | 0.9689 | 0.0917 | 0.9737 | 0.0643 | 0.1058 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_ff_27`: correct |
| `nostartup_4c-cold-W-1ms_ff_m40` | off: no Q1 current, vref collapsed | 0.0008 | 0.0008 | 1.0284 | 0.0008 | 1.0385 | 0.0214 | 0.0554 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_ff_m40`: correct |
| `nostartup_4c-cold-W-1ms_ss_27` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1176 | 0.0000 | 1.0583 | 0.0659 | 0.0045 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_ss_27`: no result |
| `nostartup_4c-cold-W-1ms_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1574 | 0.0000 | 1.0521 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_ss_m40`: correct |
| `nostartup_4c-cold-W-1ms_tt_27` | off: no Q1 current, vref collapsed | 0.0019 | 0.0019 | 1.0441 | 0.0019 | 1.0387 | 0.0496 | 0.0326 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_tt_27`: correct |
| `nostartup_4c-cold-W-1ms_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1239 | 0.0000 | 1.0612 | 0.0525 | 0.0073 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-1ms_tt_m40`: correct |
| `nostartup_4c-cold-W-fast_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_ff_125`: correct |
| `nostartup_4c-cold-W-fast_ff_27` | off: no Q1 current, vref collapsed | 0.0619 | 0.0619 | 0.9816 | 0.0619 | 0.9883 | 0.0508 | 0.0937 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_ff_27`: correct |
| `nostartup_4c-cold-W-fast_ff_m40` | off: no Q1 current, vref collapsed | 0.0004 | 0.0004 | 1.0490 | 0.0004 | 1.0500 | 0.0320 | 0.0377 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_ff_m40`: correct |
| `nostartup_4c-cold-W-fast_ss_27` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1310 | 0.0000 | 1.0595 | 0.0670 | 0.0031 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_ss_27`: correct |
| `nostartup_4c-cold-W-fast_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1599 | 0.0000 | 1.0518 | 0.0469 | 0.0093 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_ss_m40`: correct |
| `nostartup_4c-cold-W-fast_tt_27` | off: no Q1 current, vref collapsed | 0.0008 | 0.0008 | 1.0732 | 0.0008 | 1.0521 | 0.0605 | 0.0168 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_tt_27`: correct |
| `nostartup_4c-cold-W-fast_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1316 | 0.0000 | 1.0614 | 0.0529 | 0.0069 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-fast_tt_m40`: correct |
| `nostartup_4c-cold-W-slow_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_ff_125`: correct |
| `nostartup_4c-cold-W-slow_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_ff_27`: correct |
| `nostartup_4c-cold-W-slow_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_ff_m40`: correct |
| `nostartup_4c-cold-W-slow_ss_27` | off: no Q1 current, vref collapsed | 0.0038 | 0.0038 | 0.9749 | 0.0038 | 0.9993 | 0.0171 | 0.0858 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_ss_27`: correct |
| `nostartup_4c-cold-W-slow_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0086 | 0.0000 | 1.0231 | 0.0150 | 0.0597 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_ss_m40`: correct |
| `nostartup_4c-cold-W-slow_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_tt_27`: correct |
| `nostartup_4c-cold-W-slow_tt_m40` | off: no Q1 current, vref collapsed | 0.0203 | 0.0203 | 0.9022 | 0.0203 | 0.9897 | 0.0007 | 0.1702 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-cold-W-slow_tt_m40`: correct |
| `nostartup_4c-step_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_ff_125`: correct |
| `nostartup_4c-step_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_ff_27`: correct |
| `nostartup_4c-step_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_ff_m40`: correct |
| `nostartup_4c-step_ss_27` | off: no Q1 current, vref collapsed | 0.0037 | 0.0037 | 0.9750 | 0.0037 | 0.9994 | 0.0171 | 0.0857 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_ss_27`: correct |
| `nostartup_4c-step_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0162 | 0.0000 | 1.0265 | 0.0182 | 0.0529 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_ss_m40`: correct |
| `nostartup_4c-step_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_tt_27`: correct |
| `nostartup_4c-step_tt_m40` | off: no Q1 current, vref collapsed | 0.0199 | 0.0199 | 0.9027 | 0.0199 | 0.9901 | 0.0007 | 0.1697 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_4c-step_tt_m40`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1061 | 0.1061 | 0.9642 | 0.1061 | 0.9681 | 0.0722 | 0.1103 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0091 | 0.0091 | 0.9698 | 0.0091 | 1.0126 | 0.0044 | 0.1127 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0061 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1485 | 0.0000 | 1.0531 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0209 | 0.0039 | 1.0249 | 0.0391 | 0.0497 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-0p30-100us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0965 | 0.0000 | 1.0590 | 0.0499 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-0p30-100us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_ff_125`: correct |
| `nostartup_rr-0p30-100us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_ff_27`: correct |
| `nostartup_rr-0p30-100us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_ff_m40`: correct |
| `nostartup_rr-0p30-100us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0038 | 0.0038 | 0.9750 | 0.0038 | 0.9994 | 0.0171 | 0.0858 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_ss_27`: correct |
| `nostartup_rr-0p30-100us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0129 | 0.0000 | 1.0250 | 0.0168 | 0.0558 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_ss_m40`: correct |
| `nostartup_rr-0p30-100us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_tt_27`: correct |
| `nostartup_rr-0p30-100us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0200 | 0.0200 | 0.9025 | 0.0200 | 0.9899 | 0.0007 | 0.1699 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-100us-12Vps_tt_m40`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1150 | 0.1150 | 0.9615 | 0.1150 | 0.9650 | 0.0773 | 0.1129 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-0p30-1us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-0p30-1us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_ff_125`: correct |
| `nostartup_rr-0p30-1us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1843 | 0.1843 | 0.9458 | 0.1843 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_ff_27`: correct |
| `nostartup_rr-0p30-1us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_ff_m40`: correct |
| `nostartup_rr-0p30-1us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0038 | 0.0038 | 0.9750 | 0.0038 | 0.9994 | 0.0171 | 0.0858 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_ss_27`: correct |
| `nostartup_rr-0p30-1us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0129 | 0.0000 | 1.0250 | 0.0168 | 0.0558 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_ss_m40`: correct |
| `nostartup_rr-0p30-1us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_tt_27`: correct |
| `nostartup_rr-0p30-1us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0200 | 0.0200 | 0.9025 | 0.0200 | 0.9899 | 0.0007 | 0.1699 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-1us-12Vps_tt_m40`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1146 | 0.1146 | 0.9616 | 0.1146 | 0.9651 | 0.0771 | 0.1128 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0392 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-0p30-3us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-0p30-3us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_ff_125`: correct |
| `nostartup_rr-0p30-3us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_ff_27`: correct |
| `nostartup_rr-0p30-3us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_ff_m40`: correct |
| `nostartup_rr-0p30-3us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0038 | 0.0038 | 0.9750 | 0.0038 | 0.9994 | 0.0171 | 0.0858 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_ss_27`: correct |
| `nostartup_rr-0p30-3us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0129 | 0.0000 | 1.0250 | 0.0168 | 0.0558 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_ss_m40`: correct |
| `nostartup_rr-0p30-3us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_tt_27`: correct |
| `nostartup_rr-0p30-3us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0200 | 0.0200 | 0.9025 | 0.0200 | 0.9899 | 0.0007 | 0.1699 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p30-3us-12Vps_tt_m40`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1111 | 0.1111 | 0.9626 | 0.1111 | 0.9663 | 0.0751 | 0.1118 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0093 | 0.0093 | 0.9691 | 0.0093 | 1.0123 | 0.0044 | 0.1133 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1064 | 0.0001 | 1.0568 | 0.0646 | 0.0061 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1484 | 0.0000 | 1.0532 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0040 | 0.0040 | 1.0204 | 0.0040 | 1.0246 | 0.0388 | 0.0502 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-0p60-100us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0962 | 0.0000 | 1.0589 | 0.0499 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-0p60-100us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_ff_125`: correct |
| `nostartup_rr-0p60-100us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_ff_27`: correct |
| `nostartup_rr-0p60-100us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_ff_m40`: correct |
| `nostartup_rr-0p60-100us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0037 | 0.0037 | 0.9755 | 0.0037 | 0.9996 | 0.0173 | 0.0853 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_ss_27`: no result |
| `nostartup_rr-0p60-100us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0267 | 0.0000 | 1.0315 | 0.0230 | 0.0440 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_ss_m40`: correct |
| `nostartup_rr-0p60-100us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_tt_27`: correct |
| `nostartup_rr-0p60-100us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0191 | 0.0191 | 0.9036 | 0.0191 | 0.9908 | 0.0007 | 0.1687 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-100us-12Vps_tt_m40`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1156 | 0.1156 | 0.9613 | 0.1156 | 0.9648 | 0.0777 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0210 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-0p60-1us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-0p60-1us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_ff_125`: correct |
| `nostartup_rr-0p60-1us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1843 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_ff_27`: correct |
| `nostartup_rr-0p60-1us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_ff_m40`: correct |
| `nostartup_rr-0p60-1us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0037 | 0.0037 | 0.9755 | 0.0037 | 0.9996 | 0.0173 | 0.0853 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_ss_27`: no result |
| `nostartup_rr-0p60-1us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0268 | 0.0000 | 1.0316 | 0.0231 | 0.0439 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_ss_m40`: correct |
| `nostartup_rr-0p60-1us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_tt_27`: correct |
| `nostartup_rr-0p60-1us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0191 | 0.0191 | 0.9037 | 0.0191 | 0.9908 | 0.0007 | 0.1687 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-1us-12Vps_tt_m40`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1155 | 0.1155 | 0.9614 | 0.1155 | 0.9648 | 0.0776 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0210 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-0p60-3us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-0p60-3us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_ff_125`: correct |
| `nostartup_rr-0p60-3us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_ff_27`: correct |
| `nostartup_rr-0p60-3us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_ff_m40`: correct |
| `nostartup_rr-0p60-3us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0037 | 0.0037 | 0.9755 | 0.0037 | 0.9996 | 0.0173 | 0.0853 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_ss_27`: no result |
| `nostartup_rr-0p60-3us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0268 | 0.0000 | 1.0316 | 0.0230 | 0.0439 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_ss_m40`: correct |
| `nostartup_rr-0p60-3us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_tt_27`: correct |
| `nostartup_rr-0p60-3us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0191 | 0.0191 | 0.9037 | 0.0191 | 0.9908 | 0.0007 | 0.1687 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-0p60-3us-12Vps_tt_m40`: correct |
| `nostartup_rr-od-100us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-od-100us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1133 | 0.1133 | 0.9620 | 0.1133 | 0.9656 | 0.0763 | 0.1124 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-od-100us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0096 | 0.0096 | 0.9684 | 0.0096 | 1.0120 | 0.0043 | 0.1141 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-od-100us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1061 | 0.0001 | 1.0568 | 0.0646 | 0.0062 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-od-100us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1483 | 0.0000 | 1.0532 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-od-100us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0040 | 0.0040 | 1.0199 | 0.0040 | 1.0243 | 0.0386 | 0.0505 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-od-100us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0958 | 0.0000 | 1.0589 | 0.0498 | 0.0106 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-od-100us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_ff_125`: correct |
| `nostartup_rr-od-100us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_ff_27`: correct |
| `nostartup_rr-od-100us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_ff_m40`: correct |
| `nostartup_rr-od-100us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0031 | 0.0031 | 0.9806 | 0.0031 | 1.0022 | 0.0190 | 0.0806 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_ss_27`: correct |
| `nostartup_rr-od-100us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0532 | 0.0000 | 1.0431 | 0.0347 | 0.0256 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_ss_m40`: correct |
| `nostartup_rr-od-100us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_tt_27`: correct |
| `nostartup_rr-od-100us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0136 | 0.0136 | 0.9119 | 0.0136 | 0.9961 | 0.0008 | 0.1605 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-100us-12Vps_tt_m40`: correct |
| `nostartup_rr-od-1us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-od-1us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1157 | 0.1157 | 0.9613 | 0.1157 | 0.9648 | 0.0778 | 0.1131 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-od-1us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-od-1us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-od-1us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-od-1us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0210 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-od-1us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-od-1us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_ff_125`: correct |
| `nostartup_rr-od-1us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1843 | 0.1843 | 0.9458 | 0.1843 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_ff_27`: correct |
| `nostartup_rr-od-1us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_ff_m40`: correct |
| `nostartup_rr-od-1us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0031 | 0.0031 | 0.9806 | 0.0031 | 1.0022 | 0.0191 | 0.0805 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_ss_27`: correct |
| `nostartup_rr-od-1us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0533 | 0.0000 | 1.0432 | 0.0348 | 0.0255 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_ss_m40`: correct |
| `nostartup_rr-od-1us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_tt_27`: correct |
| `nostartup_rr-od-1us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0135 | 0.0135 | 0.9120 | 0.0135 | 0.9962 | 0.0008 | 0.1603 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-1us-12Vps_tt_m40`: correct |
| `nostartup_rr-od-3us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_ff_125`: correct |
| `nostartup_rr-od-3us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1156 | 0.1156 | 0.9613 | 0.1156 | 0.9648 | 0.0777 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_ff_27`: correct |
| `nostartup_rr-od-3us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_ff_m40`: correct |
| `nostartup_rr-od-3us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_ss_27`: correct |
| `nostartup_rr-od-3us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_ss_m40`: correct |
| `nostartup_rr-od-3us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0210 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_tt_27`: correct |
| `nostartup_rr-od-3us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-0p12Vpus_tt_m40`: correct |
| `nostartup_rr-od-3us-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_ff_125`: correct |
| `nostartup_rr-od-3us-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1843 | 0.1843 | 0.9458 | 0.1843 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_ff_27`: correct |
| `nostartup_rr-od-3us-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_ff_m40`: correct |
| `nostartup_rr-od-3us-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0031 | 0.0031 | 0.9806 | 0.0031 | 1.0022 | 0.0191 | 0.0805 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_ss_27`: correct |
| `nostartup_rr-od-3us-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0533 | 0.0000 | 1.0432 | 0.0348 | 0.0255 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_ss_m40`: correct |
| `nostartup_rr-od-3us-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_tt_27`: correct |
| `nostartup_rr-od-3us-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0135 | 0.0135 | 0.9120 | 0.0135 | 0.9962 | 0.0008 | 0.1603 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_rr-od-3us-12Vps_tt_m40`: correct |
| `nostartup_vl-1ms-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_ff_125`: correct |
| `nostartup_vl-1ms-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.0979 | 0.0979 | 0.9668 | 0.0979 | 0.9712 | 0.0676 | 0.1078 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_ff_27`: correct |
| `nostartup_vl-1ms-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0097 | 0.0097 | 0.9680 | 0.0097 | 1.0118 | 0.0043 | 0.1145 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_ff_m40`: correct |
| `nostartup_vl-1ms-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1002 | 0.0001 | 1.0558 | 0.0637 | 0.0072 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_ss_27`: correct |
| `nostartup_vl-1ms-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1478 | 0.0000 | 1.0523 | 0.0469 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_ss_m40`: correct |
| `nostartup_vl-1ms-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0048 | 0.0048 | 1.0144 | 0.0048 | 1.0208 | 0.0362 | 0.0551 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_tt_27`: correct |
| `nostartup_vl-1ms-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0948 | 0.0000 | 1.0587 | 0.0497 | 0.0108 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-1ms-0p12Vpus_tt_m40`: correct |
| `nostartup_vl-3us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_ff_125`: correct |
| `nostartup_vl-3us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.1152 | 0.1152 | 0.9615 | 0.1152 | 0.9649 | 0.0774 | 0.1129 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_ff_27`: correct |
| `nostartup_vl-3us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0092 | 0.0092 | 0.9695 | 0.0092 | 1.0125 | 0.0044 | 0.1130 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_ff_m40`: correct |
| `nostartup_vl-3us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1068 | 0.0001 | 1.0569 | 0.0646 | 0.0060 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_ss_27`: correct |
| `nostartup_vl-3us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_ss_m40`: correct |
| `nostartup_vl-3us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0039 | 0.0039 | 1.0211 | 0.0039 | 1.0250 | 0.0391 | 0.0496 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_tt_27`: correct |
| `nostartup_vl-3us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0966 | 0.0000 | 1.0590 | 0.0500 | 0.0105 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_vl-3us-0p12Vpus_tt_m40`: correct |
| `nostartup_z-100us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_ff_125`: correct |
| `nostartup_z-100us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.0575 | 0.0575 | 0.9840 | 0.0575 | 0.9909 | 0.0492 | 0.0915 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_ff_27`: correct |
| `nostartup_z-100us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0013 | 0.0013 | 1.0173 | 0.0013 | 1.0326 | 0.0163 | 0.0658 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_ff_m40`: correct |
| `nostartup_z-100us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1224 | 0.0000 | 1.0588 | 0.0663 | 0.0040 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_ss_27`: correct |
| `nostartup_z-100us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1491 | 0.0000 | 1.0528 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_ss_m40`: correct |
| `nostartup_z-100us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0008 | 0.0008 | 1.0732 | 0.0008 | 1.0520 | 0.0605 | 0.0168 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_tt_27`: correct |
| `nostartup_z-100us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1072 | 0.0000 | 1.0601 | 0.0513 | 0.0088 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-0p12Vpus_tt_m40`: correct |
| `nostartup_z-100us-100ns_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_ff_125`: correct |
| `nostartup_z-100us-100ns_ff_27` | off: no Q1 current, vref collapsed | 0.0571 | 0.0571 | 0.9842 | 0.0571 | 0.9912 | 0.0491 | 0.0912 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_ff_27`: correct |
| `nostartup_z-100us-100ns_ff_m40` | off: no Q1 current, vref collapsed | 0.0013 | 0.0013 | 1.0172 | 0.0013 | 1.0326 | 0.0163 | 0.0658 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_ff_m40`: correct |
| `nostartup_z-100us-100ns_ss_27` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1225 | 0.0000 | 1.0588 | 0.0663 | 0.0039 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_ss_27`: correct |
| `nostartup_z-100us-100ns_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1491 | 0.0000 | 1.0528 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_ss_m40`: correct |
| `nostartup_z-100us-100ns_tt_27` | off: no Q1 current, vref collapsed | 0.0008 | 0.0008 | 1.0735 | 0.0008 | 1.0521 | 0.0606 | 0.0167 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_tt_27`: correct |
| `nostartup_z-100us-100ns_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1072 | 0.0000 | 1.0601 | 0.0513 | 0.0088 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-100us-100ns_tt_m40`: correct |
| `nostartup_z-10ms-12Vps_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_ff_125`: correct |
| `nostartup_z-10ms-12Vps_ff_27` | off: no Q1 current, vref collapsed | 0.1842 | 0.1842 | 0.9458 | 0.1842 | 0.9471 | 0.1233 | 0.1279 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_ff_27`: correct |
| `nostartup_z-10ms-12Vps_ff_m40` | off: no Q1 current, vref collapsed | 0.0358 | 0.0358 | 0.9364 | 0.0358 | 0.9862 | 0.0035 | 0.1461 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_ff_m40`: correct |
| `nostartup_z-10ms-12Vps_ss_27` | off: no Q1 current, vref collapsed | 0.0038 | 0.0038 | 0.9749 | 0.0038 | 0.9993 | 0.0171 | 0.0858 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_ss_27`: correct |
| `nostartup_z-10ms-12Vps_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0084 | 0.0000 | 1.0230 | 0.0149 | 0.0599 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_ss_m40`: correct |
| `nostartup_z-10ms-12Vps_tt_27` | off: no Q1 current, vref collapsed | 0.0159 | 0.0159 | 0.9763 | 0.0159 | 0.9951 | 0.0230 | 0.0895 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_tt_27`: correct |
| `nostartup_z-10ms-12Vps_tt_m40` | off: no Q1 current, vref collapsed | 0.0203 | 0.0203 | 0.9022 | 0.0203 | 0.9897 | 0.0007 | 0.1702 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-10ms-12Vps_tt_m40`: correct |
| `nostartup_z-1us-0p12Vpus_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_ff_125`: correct |
| `nostartup_z-1us-0p12Vpus_ff_27` | off: no Q1 current, vref collapsed | 0.0772 | 0.0772 | 0.9745 | 0.0772 | 0.9802 | 0.0572 | 0.1005 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_ff_27`: correct |
| `nostartup_z-1us-0p12Vpus_ff_m40` | off: no Q1 current, vref collapsed | 0.0056 | 0.0056 | 0.9815 | 0.0056 | 1.0176 | 0.0060 | 0.1010 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_ff_m40`: correct |
| `nostartup_z-1us-0p12Vpus_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1077 | 0.0001 | 1.0570 | 0.0648 | 0.0059 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_ss_27`: correct |
| `nostartup_z-1us-0p12Vpus_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_ss_m40`: correct |
| `nostartup_z-1us-0p12Vpus_tt_27` | off: no Q1 current, vref collapsed | 0.0025 | 0.0025 | 1.0345 | 0.0025 | 1.0332 | 0.0453 | 0.0392 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_tt_27`: correct |
| `nostartup_z-1us-0p12Vpus_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0967 | 0.0000 | 1.0590 | 0.0500 | 0.0104 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-0p12Vpus_tt_m40`: correct |
| `nostartup_z-1us-100ns_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_ff_125`: correct |
| `nostartup_z-1us-100ns_ff_27` | off: no Q1 current, vref collapsed | 0.0787 | 0.0787 | 0.9739 | 0.0787 | 0.9795 | 0.0579 | 0.1011 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_ff_27`: correct |
| `nostartup_z-1us-100ns_ff_m40` | off: no Q1 current, vref collapsed | 0.0060 | 0.0060 | 0.9797 | 0.0060 | 1.0169 | 0.0057 | 0.1028 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_ff_m40`: correct |
| `nostartup_z-1us-100ns_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1074 | 0.0001 | 1.0570 | 0.0647 | 0.0059 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_ss_27`: correct |
| `nostartup_z-1us-100ns_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_ss_m40`: correct |
| `nostartup_z-1us-100ns_tt_27` | off: no Q1 current, vref collapsed | 0.0025 | 0.0025 | 1.0346 | 0.0025 | 1.0333 | 0.0454 | 0.0391 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_tt_27`: correct |
| `nostartup_z-1us-100ns_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0967 | 0.0000 | 1.0590 | 0.0500 | 0.0104 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-1us-100ns_tt_m40`: correct |
| `nostartup_z-3us-100ns_ff_125` | active but out of band (-3.1 %) | 0.5113 | 0.4371 | 0.9488 | 0.5119 | 0.9353 | 0.4398 | 0.1203 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_ff_125`: correct |
| `nostartup_z-3us-100ns_ff_27` | off: no Q1 current, vref collapsed | 0.0694 | 0.0694 | 0.9779 | 0.0694 | 0.9841 | 0.0538 | 0.0972 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_ff_27`: correct |
| `nostartup_z-3us-100ns_ff_m40` | off: no Q1 current, vref collapsed | 0.0053 | 0.0053 | 0.9827 | 0.0053 | 1.0181 | 0.0062 | 0.0997 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_ff_m40`: correct |
| `nostartup_z-3us-100ns_ss_27` | off: no Q1 current, vref collapsed | 0.0001 | 0.0001 | 1.1090 | 0.0001 | 1.0572 | 0.0649 | 0.0057 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_ss_27`: correct |
| `nostartup_z-3us-100ns_ss_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.1486 | 0.0000 | 1.0534 | 0.0470 | 0.0092 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_ss_m40`: correct |
| `nostartup_z-3us-100ns_tt_27` | off: no Q1 current, vref collapsed | 0.0024 | 0.0024 | 1.0360 | 0.0024 | 1.0341 | 0.0460 | 0.0381 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_tt_27`: correct |
| `nostartup_z-3us-100ns_tt_m40` | off: no Q1 current, vref collapsed | 0.0000 | 0.0000 | 1.0970 | 0.0000 | 1.0590 | 0.0500 | 0.0104 | n/a | n/a | n/a | the startup circuit (`full` variant, the smallest change: every other device is already present) | `full_z-3us-100ns_tt_m40`: correct |

## Solver attempts

A unit that did not finish, or lacked a recovery measurement, was rerun at a later setting. It is read whole from the first schematic-model attempt with complete measurements, else from the first classifiable one:

- Attempt 1: `.options cshunt=1e-14 maxord=1`
- Attempt 2: `.options cshunt=1e-14 maxord=1`, every largest step cut to 0.2 of the deck's own

297 of the 312 rerun units finished at a later attempt, so they ran with a different setting from the rest of the grid: `full_4a-100ns_ff_125` (attempt 1), `full_4a-100ns_ff_m40` (attempt 1), `full_4a-100ns_ss_m40` (attempt 1), `full_4a-100ns_tt_m40` (attempt 1), `full_4a-10ns_ff_125` (attempt 1), `full_4a-10ns_ff_m40` (attempt 1), `full_4a-10ns_ss_m40` (attempt 1), `full_4a-10ns_tt_m40` (attempt 1), `full_4a-1ns_ff_125` (attempt 1), `full_4a-1ns_ff_m40` (attempt 1), `full_4a-1ns_ss_m40` (attempt 1), `full_4a-1ns_tt_m40` (attempt 1), `full_4b-0p60-100us_ff_125` (attempt 1), `full_4b-0p60-100us_ff_m40` (attempt 1), `full_4b-0p60-100us_ss_m40` (attempt 1), `full_4b-0p60-100us_tt_m40` (attempt 1), `full_4b-0p60-3us_ff_125` (attempt 1), `full_4b-0p60-3us_ff_m40` (attempt 1), `full_4b-0p60-3us_ss_m40` (attempt 1), `full_4b-0p60-3us_tt_m40` (attempt 1), `full_4b-od-100us_ff_125` (attempt 1), `full_4b-od-100us_ff_m40` (attempt 1), `full_4b-od-100us_ss_m40` (attempt 1), `full_4b-od-100us_tt_m40` (attempt 1), `full_4b-od-3us_ff_125` (attempt 1), `full_4b-od-3us_ff_m40` (attempt 1), `full_4b-od-3us_ss_m40` (attempt 1), `full_4b-od-3us_tt_m40` (attempt 1), `full_4c-cold-W-10ms_ff_m40` (attempt 1), `full_4c-cold-W-10ms_ss_125` (attempt 1), `full_4c-cold-W-10ms_ss_27` (attempt 1), `full_4c-cold-W-10ms_ss_m40` (attempt 1), `full_4c-cold-W-10ms_tt_27` (attempt 1), `full_4c-cold-W-10ms_tt_m40` (attempt 1), `full_4c-cold-W-1ms_ss_125` (attempt 1), `full_4c-cold-W-1ms_ss_m40` (attempt 2), `full_4c-cold-W-1ms_tt_27` (attempt 1), `full_4c-cold-W-1ms_tt_m40` (attempt 1), `full_4c-cold-W-slow_ff_27` (attempt 2), `full_4c-cold-W-slow_ff_m40` (attempt 2), `full_4c-cold-W-slow_ss_125` (attempt 1), `full_4c-cold-W-slow_ss_27` (attempt 1), `full_4c-cold-W-slow_ss_m40` (attempt 1), `full_4c-cold-W-slow_tt_27` (attempt 1), `full_4c-cold-W-slow_tt_m40` (attempt 1), `full_4c-step_ff_125` (attempt 1), `full_4c-step_ff_27` (attempt 1), `full_4c-step_ff_m40` (attempt 2), `full_4c-step_ss_125` (attempt 1), `full_4c-step_ss_27` (attempt 1), `full_4c-step_ss_m40` (attempt 2), `full_4c-step_tt_125` (attempt 1), `full_4c-step_tt_27` (attempt 1), `full_4c-step_tt_m40` (attempt 1), `full_W-10ms_ff_m40` (attempt 1), `full_W-10ms_ss_125` (attempt 1), `full_W-10ms_ss_27` (attempt 1), `full_W-10ms_ss_m40` (attempt 1), `full_W-10ms_tt_27` (attempt 1), `full_W-10ms_tt_m40` (attempt 1), `full_W-1ms_ff_27` (attempt 1), `full_W-1ms_ss_125` (attempt 1), `full_W-1ms_ss_27` (attempt 2), `full_W-slow_ff_27` (attempt 2), `full_W-slow_ff_m40` (attempt 2), `full_W-slow_ss_125` (attempt 1), `full_W-slow_ss_27` (attempt 1), `full_W-slow_ss_m40` (attempt 1), `full_W-slow_tt_27` (attempt 1), `full_W-slow_tt_m40` (attempt 1), `full_qs-sweep_ff_27` (attempt 2), `full_qs-sweep_ff_m40` (attempt 2), `full_qs-sweep_ss_125` (attempt 1), `full_qs-sweep_ss_27` (attempt 1), `full_qs-sweep_ss_m40` (attempt 1), `full_qs-sweep_tt_27` (attempt 1), `full_qs-sweep_tt_m40` (attempt 1), `full_rr-0p30-100us-0p12Vpus_ff_125` (attempt 1), `full_rr-0p30-100us-0p12Vpus_ff_m40` (attempt 1), `full_rr-0p30-100us-0p12Vpus_ss_m40` (attempt 1), `full_rr-0p30-100us-0p12Vpus_tt_m40` (attempt 1), `full_rr-0p30-100us-12Vps_ff_125` (attempt 1), `full_rr-0p30-100us-12Vps_ff_27` (attempt 1), `full_rr-0p30-100us-12Vps_ff_m40` (attempt 2), `full_rr-0p30-100us-12Vps_ss_125` (attempt 1), `full_rr-0p30-100us-12Vps_ss_27` (attempt 1), `full_rr-0p30-100us-12Vps_ss_m40` (attempt 2), `full_rr-0p30-100us-12Vps_tt_125` (attempt 1), `full_rr-0p30-100us-12Vps_tt_27` (attempt 1), `full_rr-0p30-100us-12Vps_tt_m40` (attempt 1), `full_rr-0p30-1us-0p12Vpus_ff_125` (attempt 1), `full_rr-0p30-1us-0p12Vpus_ff_m40` (attempt 1), `full_rr-0p30-1us-0p12Vpus_ss_m40` (attempt 1), `full_rr-0p30-1us-0p12Vpus_tt_m40` (attempt 1), `full_rr-0p30-1us-12Vps_ff_125` (attempt 1), `full_rr-0p30-1us-12Vps_ff_27` (attempt 2), `full_rr-0p30-1us-12Vps_ff_m40` (attempt 2), `full_rr-0p30-1us-12Vps_ss_125` (attempt 1), `full_rr-0p30-1us-12Vps_ss_27` (attempt 1), `full_rr-0p30-1us-12Vps_ss_m40` (attempt 2), `full_rr-0p30-1us-12Vps_tt_125` (attempt 1), `full_rr-0p30-1us-12Vps_tt_27` (attempt 1), `full_rr-0p30-1us-12Vps_tt_m40` (attempt 1), `full_rr-0p30-3us-0p12Vpus_ff_125` (attempt 1), `full_rr-0p30-3us-0p12Vpus_ff_m40` (attempt 1), `full_rr-0p30-3us-0p12Vpus_ss_m40` (attempt 1), `full_rr-0p30-3us-0p12Vpus_tt_m40` (attempt 1), `full_rr-0p30-3us-12Vps_ff_125` (attempt 1), `full_rr-0p30-3us-12Vps_ff_27` (attempt 2), `full_rr-0p30-3us-12Vps_ff_m40` (attempt 2), `full_rr-0p30-3us-12Vps_ss_125` (attempt 1), `full_rr-0p30-3us-12Vps_ss_27` (attempt 1), `full_rr-0p30-3us-12Vps_ss_m40` (attempt 2), `full_rr-0p30-3us-12Vps_tt_125` (attempt 1), `full_rr-0p30-3us-12Vps_tt_27` (attempt 1), `full_rr-0p30-3us-12Vps_tt_m40` (attempt 1), `full_rr-0p60-100us-0p12Vpus_ff_125` (attempt 1), `full_rr-0p60-100us-0p12Vpus_ff_m40` (attempt 1), `full_rr-0p60-100us-0p12Vpus_ss_m40` (attempt 1), `full_rr-0p60-100us-0p12Vpus_tt_m40` (attempt 1), `full_rr-0p60-100us-12Vps_ff_125` (attempt 1), `full_rr-0p60-100us-12Vps_ff_27` (attempt 2), `full_rr-0p60-100us-12Vps_ff_m40` (attempt 2), `full_rr-0p60-100us-12Vps_ss_m40` (attempt 2), `full_rr-0p60-100us-12Vps_tt_125` (attempt 1), `full_rr-0p60-100us-12Vps_tt_27` (attempt 1), `full_rr-0p60-100us-12Vps_tt_m40` (attempt 1), `full_rr-0p60-1us-0p12Vpus_ff_125` (attempt 1), `full_rr-0p60-1us-0p12Vpus_ff_m40` (attempt 1), `full_rr-0p60-1us-0p12Vpus_ss_m40` (attempt 1), `full_rr-0p60-1us-0p12Vpus_tt_m40` (attempt 1), `full_rr-0p60-1us-12Vps_ff_125` (attempt 1), `full_rr-0p60-1us-12Vps_ff_27` (attempt 2), `full_rr-0p60-1us-12Vps_ff_m40` (attempt 2), `full_rr-0p60-1us-12Vps_ss_m40` (attempt 2), `full_rr-0p60-1us-12Vps_tt_125` (attempt 1), `full_rr-0p60-1us-12Vps_tt_27` (attempt 1), `full_rr-0p60-1us-12Vps_tt_m40` (attempt 1), `full_rr-0p60-3us-0p12Vpus_ff_125` (attempt 1), `full_rr-0p60-3us-0p12Vpus_ff_m40` (attempt 1), `full_rr-0p60-3us-0p12Vpus_ss_m40` (attempt 1), `full_rr-0p60-3us-0p12Vpus_tt_m40` (attempt 1), `full_rr-0p60-3us-12Vps_ff_125` (attempt 1), `full_rr-0p60-3us-12Vps_ff_27` (attempt 2), `full_rr-0p60-3us-12Vps_ff_m40` (attempt 2), `full_rr-0p60-3us-12Vps_ss_m40` (attempt 2), `full_rr-0p60-3us-12Vps_tt_125` (attempt 1), `full_rr-0p60-3us-12Vps_tt_27` (attempt 1), `full_rr-0p60-3us-12Vps_tt_m40` (attempt 1), `full_rr-od-100us-0p12Vpus_ff_125` (attempt 1), `full_rr-od-100us-0p12Vpus_ff_m40` (attempt 1), `full_rr-od-100us-0p12Vpus_ss_m40` (attempt 1), `full_rr-od-100us-0p12Vpus_tt_m40` (attempt 1), `full_rr-od-100us-12Vps_ff_125` (attempt 1), `full_rr-od-100us-12Vps_ff_27` (attempt 1), `full_rr-od-100us-12Vps_ff_m40` (attempt 2), `full_rr-od-100us-12Vps_ss_27` (attempt 1), `full_rr-od-100us-12Vps_ss_m40` (attempt 2), `full_rr-od-100us-12Vps_tt_125` (attempt 1), `full_rr-od-100us-12Vps_tt_27` (attempt 1), `full_rr-od-100us-12Vps_tt_m40` (attempt 1), `full_rr-od-1us-0p12Vpus_ff_125` (attempt 1), `full_rr-od-1us-0p12Vpus_ff_m40` (attempt 1), `full_rr-od-1us-0p12Vpus_ss_m40` (attempt 1), `full_rr-od-1us-0p12Vpus_tt_m40` (attempt 1), `full_rr-od-1us-12Vps_ff_125` (attempt 1), `full_rr-od-1us-12Vps_ff_27` (attempt 1), `full_rr-od-1us-12Vps_ff_m40` (attempt 2), `full_rr-od-1us-12Vps_ss_27` (attempt 1), `full_rr-od-1us-12Vps_ss_m40` (attempt 2), `full_rr-od-1us-12Vps_tt_125` (attempt 1), `full_rr-od-1us-12Vps_tt_27` (attempt 1), `full_rr-od-1us-12Vps_tt_m40` (attempt 1), `full_rr-od-3us-0p12Vpus_ff_125` (attempt 1), `full_rr-od-3us-0p12Vpus_ff_m40` (attempt 1), `full_rr-od-3us-0p12Vpus_ss_m40` (attempt 1), `full_rr-od-3us-0p12Vpus_tt_m40` (attempt 1), `full_rr-od-3us-12Vps_ff_125` (attempt 1), `full_rr-od-3us-12Vps_ff_27` (attempt 1), `full_rr-od-3us-12Vps_ff_m40` (attempt 1), `full_rr-od-3us-12Vps_ss_27` (attempt 1), `full_rr-od-3us-12Vps_ss_m40` (attempt 2), `full_rr-od-3us-12Vps_tt_125` (attempt 1), `full_rr-od-3us-12Vps_tt_27` (attempt 1), `full_rr-od-3us-12Vps_tt_m40` (attempt 1), `full_vl-1ms-0p12Vpus_ff_125` (attempt 1), `full_vl-1ms-0p12Vpus_ff_m40` (attempt 1), `full_vl-1ms-0p12Vpus_ss_m40` (attempt 1), `full_vl-1ms-0p12Vpus_tt_m40` (attempt 1), `full_vl-3us-0p12Vpus_ff_125` (attempt 1), `full_vl-3us-0p12Vpus_ff_m40` (attempt 1), `full_vl-3us-0p12Vpus_ss_m40` (attempt 1), `full_vl-3us-0p12Vpus_tt_m40` (attempt 1), `full_z-100us-0p12Vpus_ff_125` (attempt 1), `full_z-100us-0p12Vpus_ff_m40` (attempt 1), `full_z-100us-0p12Vpus_ss_m40` (attempt 1), `full_z-100us-0p12Vpus_tt_m40` (attempt 1), `full_z-100us-100ns_ff_125` (attempt 1), `full_z-100us-100ns_ff_m40` (attempt 1), `full_z-100us-100ns_ss_m40` (attempt 1), `full_z-100us-100ns_tt_125` (attempt 1), `full_z-100us-100ns_tt_m40` (attempt 1), `full_z-10ms-12Vps_ff_125` (attempt 1), `full_z-10ms-12Vps_ff_27` (attempt 2), `full_z-10ms-12Vps_ff_m40` (attempt 2), `full_z-10ms-12Vps_ss_125` (attempt 1), `full_z-10ms-12Vps_ss_27` (attempt 1), `full_z-10ms-12Vps_ss_m40` (attempt 1), `full_z-10ms-12Vps_tt_125` (attempt 1), `full_z-10ms-12Vps_tt_27` (attempt 1), `full_z-10ms-12Vps_tt_m40` (attempt 1), `full_z-1us-0p12Vpus_ff_125` (attempt 1), `full_z-1us-0p12Vpus_ff_m40` (attempt 1), `full_z-1us-0p12Vpus_ss_m40` (attempt 1), `full_z-1us-0p12Vpus_tt_m40` (attempt 1), `full_z-1us-100ns_ff_125` (attempt 1), `full_z-1us-100ns_ff_m40` (attempt 1), `full_z-1us-100ns_ss_m40` (attempt 1), `full_z-1us-100ns_tt_125` (attempt 1), `full_z-1us-100ns_tt_m40` (attempt 1), `full_z-3us-100ns_ff_125` (attempt 1), `full_z-3us-100ns_ff_m40` (attempt 1), `full_z-3us-100ns_ss_m40` (attempt 1), `full_z-3us-100ns_tt_m40` (attempt 1), `nostartup_4a-100ns_ff_125` (attempt 1), `nostartup_4a-100ns_tt_125` (attempt 1), `nostartup_4a-10ns_ff_125` (attempt 1), `nostartup_4a-10ns_tt_125` (attempt 1), `nostartup_4a-1ns_ff_125` (attempt 1), `nostartup_4a-1ns_tt_125` (attempt 1), `nostartup_4b-0p60-100us_ff_125` (attempt 1), `nostartup_4b-0p60-100us_tt_125` (attempt 1), `nostartup_4b-0p60-3us_ff_125` (attempt 1), `nostartup_4b-0p60-3us_tt_125` (attempt 1), `nostartup_4b-od-100us_ff_125` (attempt 1), `nostartup_4b-od-100us_tt_125` (attempt 1), `nostartup_4b-od-3us_ff_125` (attempt 1), `nostartup_4b-od-3us_tt_125` (attempt 1), `nostartup_4c-cold-W-1ms_ss_125` (attempt 1), `nostartup_4c-cold-W-fast_ss_125` (attempt 2), `nostartup_4c-step_ff_125` (attempt 1), `nostartup_4c-step_tt_125` (attempt 2), `nostartup_rr-0p30-100us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-0p30-100us-0p12Vpus_ss_125` (attempt 2), `nostartup_rr-0p30-100us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-0p30-100us-12Vps_ff_125` (attempt 1), `nostartup_rr-0p30-100us-12Vps_tt_125` (attempt 2), `nostartup_rr-0p30-1us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-0p30-1us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-0p30-1us-12Vps_ff_125` (attempt 1), `nostartup_rr-0p30-1us-12Vps_tt_125` (attempt 2), `nostartup_rr-0p30-3us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-0p30-3us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-0p30-3us-12Vps_ff_125` (attempt 1), `nostartup_rr-0p30-3us-12Vps_tt_125` (attempt 2), `nostartup_rr-0p60-100us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-0p60-100us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-0p60-100us-12Vps_ff_125` (attempt 1), `nostartup_rr-0p60-100us-12Vps_tt_125` (attempt 2), `nostartup_rr-0p60-1us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-0p60-1us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-0p60-1us-12Vps_ff_125` (attempt 1), `nostartup_rr-0p60-1us-12Vps_tt_125` (attempt 2), `nostartup_rr-0p60-3us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-0p60-3us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-0p60-3us-12Vps_ff_125` (attempt 1), `nostartup_rr-0p60-3us-12Vps_tt_125` (attempt 2), `nostartup_rr-od-100us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-od-100us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-od-100us-12Vps_ff_125` (attempt 1), `nostartup_rr-od-100us-12Vps_tt_125` (attempt 2), `nostartup_rr-od-1us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-od-1us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-od-1us-12Vps_ff_125` (attempt 1), `nostartup_rr-od-1us-12Vps_tt_125` (attempt 2), `nostartup_rr-od-3us-0p12Vpus_ff_125` (attempt 1), `nostartup_rr-od-3us-0p12Vpus_tt_125` (attempt 1), `nostartup_rr-od-3us-12Vps_ff_125` (attempt 1), `nostartup_rr-od-3us-12Vps_tt_125` (attempt 2), `nostartup_vl-1ms-0p12Vpus_ff_125` (attempt 1), `nostartup_vl-1ms-0p12Vpus_tt_125` (attempt 1), `nostartup_vl-3us-0p12Vpus_ff_125` (attempt 1), `nostartup_vl-3us-0p12Vpus_tt_125` (attempt 1), `nostartup_z-100us-0p12Vpus_ff_125` (attempt 2), `nostartup_z-100us-0p12Vpus_ss_125` (attempt 2), `nostartup_z-100us-0p12Vpus_tt_125` (attempt 2), `nostartup_z-100us-100ns_ff_125` (attempt 2), `nostartup_z-100us-100ns_ss_125` (attempt 2), `nostartup_z-100us-100ns_tt_125` (attempt 2), `nostartup_z-10ms-12Vps_ff_125` (attempt 1), `nostartup_z-1us-0p12Vpus_ff_125` (attempt 2), `nostartup_z-1us-0p12Vpus_tt_125` (attempt 2), `nostartup_z-1us-100ns_ff_125` (attempt 1), `nostartup_z-1us-100ns_tt_125` (attempt 1), `nostartup_z-3us-100ns_ff_125` (attempt 2), `nostartup_z-3us-100ns_ss_125` (attempt 2), `nostartup_z-3us-100ns_tt_125` (attempt 2). 15 have no classifiable result.


## Q3 model experiment

Attempt 4 disables Q3 self-heating (`selft=0`). The schematic tables and repair verdicts exclude these runs. Raw output is in `model-experiments.json.gz`.

- `full_4c-cold-W-1ms_ss_27` (attempt 4, pass (no diagnostic), exit 0), vref (V): 0.4976
- `full_W-1ms_ss_m40` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.4883
- `full_rr-0p60-100us-12Vps_ss_27` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.4976
- `full_rr-0p60-1us-12Vps_ss_27` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.4976
- `full_rr-0p60-3us-12Vps_ss_27` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.4976
- `nostartup_4c-step_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-0p30-100us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-0p30-1us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-0p30-3us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-0p60-100us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-0p60-1us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-0p60-3us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-od-100us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-od-1us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145
- `nostartup_rr-od-3us-12Vps_ss_125` (attempt 4, error (engine_exit, engine_output_tail), exit 1), vref (V): 0.5145

## Ran without finishing

These units have no passing schematic-model attempt. Their partial output is kept in the bundle and is **not** read as a result anywhere above. Each attempt is followed by the engine line that says why.

- Units with error (engine_exit, engine_output_tail), exit 1 (15)
  - `full_4c-cold-W-1ms_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000582708, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000619179, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.000587421, timestep = 2.5e-19: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_W-1ms_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000587634, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000623314, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.000623141, timestep = 2.5e-19: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-100us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00245164, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00240846, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-1us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00233695, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00236799, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `full_rr-0p60-3us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00235852, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00238339, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_4c-step_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-0p30-100us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-0p30-1us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-0p30-3us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-0p60-100us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-0p60-1us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-0p60-3us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-od-100us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-od-1us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
  - `nostartup_rr-od-3us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0011425, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first

### Failed attempts of units that also have a passing attempt

- `full_4a-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-100ns_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-100ns_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-10ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-10ns_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-10ns_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-10ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-1ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-1ns_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-1ns_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4a-1ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-100us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-100us_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-100us_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-100us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-3us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-3us_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-3us_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-0p60-3us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-100us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-100us_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-100us_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-100us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-3us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-3us_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-3us_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4b-od-3us_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-10ms_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00608261, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-10ms_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00303708, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-10ms_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00492437, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-10ms_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00595908, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-10ms_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00498212, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-10ms_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00604874, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-1ms_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000355728, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-1ms_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000692617, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000709008, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-1ms_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000603627, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-1ms_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00070271, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0661758, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0661658, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0726808, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.072679, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0301876, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0482974, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0593257, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0493108, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-cold-W-slow_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0603858, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0414408, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_4c-step_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00240261, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_4c-step_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_4c-step_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-10ms_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00727101, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-10ms_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00300607, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-10ms_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00480686, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-10ms_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00586485, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-10ms_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00491946, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-10ms_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00592664, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-1ms_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000667572, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-1ms_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000335482, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-1ms_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000497704, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000500576, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_W-slow_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0660748, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0660648, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_W-slow_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725842, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725792, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_W-slow_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0304641, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-slow_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0481979, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-slow_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0591448, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-slow_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0492098, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_W-slow_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0600698, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_qs-sweep_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0660748, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0660648, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result
- `full_qs-sweep_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725842, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725792, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result
- `full_qs-sweep_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0304641, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_qs-sweep_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0481979, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_qs-sweep_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0591448, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_qs-sweep_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0492098, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_qs-sweep_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0600698, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0497758, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00742196, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-100us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0431712, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0496768, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00727974, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-1us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0431686, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0496824, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00751691, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p30-3us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0182702, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0247758, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-100us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0181668, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0246802, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-1us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0181686, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0246786, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-0p60-3us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00394703, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-100us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00384181, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-1us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.28449e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 6.06163e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51072e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_rr-od-3us-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11023e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-1ms-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-1ms-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-1ms-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-1ms-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-3us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-3us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_vl-3us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-100ns_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-100ns_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-100ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00220038, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-100us-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.54882e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_ff_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.53682e-05, timestep = 6.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0781655, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.6307e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0846795, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: batch job interrupted (Spot reclaimed) before this unit's completion was verified; its partial output is not a result; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0422772, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_ss_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 4.42629e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.91334e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.55232e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_tt_27`
    - attempt 0, schematic Q3 model: Timestep too small; time = 6.51071e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-10ms-12Vps_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.11976e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-0p12Vpus_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-0p12Vpus_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-0p12Vpus_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-100ns_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-100ns_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-100ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0021014, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-1us-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-3us-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.96734e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-3us-100ns_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.36999e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-3us-100ns_ss_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.88759e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_z-3us-100ns_tt_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 7.23109e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4a-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4a-100ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4a-10ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4a-10ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4a-1ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4a-1ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-0p60-100us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-0p60-100us_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-0p60-3us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-0p60-3us_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-od-100us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-od-100us_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-od-3us_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4b-od-3us_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4c-cold-W-1ms_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.000843833, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4c-cold-W-fast_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00116423, timestep = 1.25e-18: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00116283, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4c-step_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_4c-step_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-100us-0p12Vpus_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00241693, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-100us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-100us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-1us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-1us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-3us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-3us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p30-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-100us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-100us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-1us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-1us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-3us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-3us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-0p60-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-100us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-100us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-100us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-1us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-1us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-1us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-3us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-3us-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_rr-od-3us-12Vps_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001175, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.000125374, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_vl-1ms-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_vl-1ms-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_vl-3us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_vl-3us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-100us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00224759, timestep = 1.25e-18: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-100us-0p12Vpus_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00341241, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-100us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00246704, timestep = 1.25e-18: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-100us-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00225456, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-100us-100ns_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0034154, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-100us-100ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00246994, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-10ms-12Vps_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.69564e-05, timestep = 6.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-1us-0p12Vpus_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00214341, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-1us-0p12Vpus_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00234203, timestep = 1.25e-18: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-1us-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-1us-100ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-3us-100ns_ff_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 5.896e-05, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00215705, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-3us-100ns_ss_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.00326652, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.00114738, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
- `nostartup_z-3us-100ns_tt_125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0001215, timestep = 1.25e-18: trouble with xdut.xq1:npn13g2_nx_vbic-instance q.xdut.xq1.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0023676, timestep = 1.25e-18: trouble with xdut.xq2:npn13g2_nx_vbic-instance q.xdut.xq2.qnpn13g2; the VBIC temperature limiter received NaN first

## Coverage

| group | units | with a schematic-model result |
|---|---|---|
| dc | 9 | 9 |
| full | 405 | 400 |
| nostartup | 351 | 341 |
| **all** | 765 | 750 |
Raw per-unit ngspice output is in `2026-12-28-brownout-restart-a3/stdout.json.gz`, stderr in `2026-12-28-brownout-restart-a3/stderr.json.gz`, the stderr of failed attempts in `2026-12-28-brownout-restart-a3/stderr-failed.json.gz`, and the `klt sim` reports (deck hashes, job ids) in `reports.json.gz`. Decks are regenerated from `run.py`. Output of other classifiable attempts, when there are any, is in `stdout-other-attempts.json.gz`.

## Fleet timing probe

Supplied report: `2026-12-28-brownout-restart-a3/fleet-bisect.json.gz`.

| Unit | Deck SHA-256 | Status | Duration (s) |
|---|---|---|---|
| `full_dc_tt_m40` | `36e8322b2f4fc0fbb9e1962eb1278f4982afed22118f672db11f185264e7b4c7` | pass | 0.406 |
| `full_dc_tt_27` | `93f757ca75dd98aa93f55fecd67c0e82c31dfb25d8d456e4ad56f378632c1a29` | pass | 0.375 |
| `full_dc_tt_125` | `b94e9e55827193b2a518967fc121f24ca1b828dee5bb87375828903872da0923` | pass | 0.383 |
| `full_dc_ss_m40` | `6e2636d34f44197d84d793a822687c199a30cc9c3647a6339b662e0b2b0ca8d4` | pass | 0.394 |
| `full_dc_ss_27` | `5bd2dc6c963a6c7545c1fa3164868c56d8295a02c50bbccfaadee037a734e708` | pass | 0.373 |
| `full_dc_ss_125` | `4cbcc1bbdf98eace552b994215444c4192a2bf5ab5e0e6d269b228c6f0f9671d` | pass | 0.372 |
| `full_dc_ff_m40` | `9affcffb054abd0e49ddc4b71073b95f3e7d2aa9d7563dd711c4c73d6536597e` | pass | 0.398 |
| `full_dc_ff_27` | `f96198c8b3eb071d21bf276efabff0e5a15bf23a4ce7596bd24c09162e749303` | pass | 0.379 |
| `full_dc_ff_125` | `3f1d03ae427dba6caf8344dd037bd6fb826694553273a0a9c9eca44970227eda` | pass | 0.140 |
