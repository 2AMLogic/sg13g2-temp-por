# Record 2026-12-28-mismatch-ff-m40-slow100ms: por_vref under device mismatch at ff_mm, -40 C, `slow100ms` completed

Characterization against **proposed** spec rows; no pass/fail verdict, no spec row or bound is claimed or changed, and the section 4 coverage ladder is not claimed. Schematic level, no layout parasitics.

- DUT netlist: `design/por_vref.spice`, sha256 `f756967f414dd3ff11153474bec13559542d84c383f3a89ca04534b98f13fd62`.
- Point: `ff_mm` at -40 C, 1.2 V; `slow100ms` (0 V to 1.2 V in 100 ms, held to 200 ms) with `fast10us` (10 us, held to 300 us) at the same point for comparison, both from `uic` with every node at 0 V.
- Seed: `.options seed=<k>`, k = 1..200, written on line 2 of the deck after the title (ngspice treats line 1 as the title). The same k is the same die at every point.
- What this record adds: the draws of this point that record `2026-12-28-mismatch-tt-ss-ff-a3` left unfinished on `slow100ms`, rerun here (49 unit(s) with a result). Every other number of the point is that record's own, read from its bundle and marked *read from* it in the table. Both ramps' criteria and the model limitations are restated below.
- Simulator: ngspice, `klt sim` deck-list requests, backend `batch`, one deck per unit, scalar output only.
- Initial transient solver setting: `.options cshunt=1e-14`.
- Fleet: 1 job(s) on `c6i.4xlarge` (spot), worker pool 8, state done.
- Fleet: 1 job(s) on `c7i.4xlarge` (spot), worker pool 8, state done.
- Fleet: 4 job(s) on `c7i.4xlarge` (spot), worker pool 8, state failed.
- Fleet: 1 job(s) on `m6i.4xlarge` (spot), worker pool 8, state done.
- Fleet: 4 job(s) on `m6i.4xlarge` (spot), worker pool 8, state failed.
- Report scope: each report in `reports.json.gz` lists only this record's units of its job; its header counters (`unit_count`, `passed`, `errored`, `timed_out`, `status`) and the job state above describe the whole submitted job.
- Simulator threads per deck worker (`options.ngspice_init`): `set num_threads=1`, 11 job(s).

## Criteria

- **Started**: Q1 collector current >= 0.2 uA at the end of the hold. No `vref` band applies to a mismatch draw: its spread is the measurement.
- **Not started**: Q1 current below threshold with a measured endpoint. Incomplete endpoint measurements leave the draw undetermined.
- **Settled voltage**: `v(vref)` at the end of the hold.
- **Model range**: the npn13G2 forward-active VBE range starts at 0.65 V (`design/por_vref-sizing.md`). A result labelled *model extrapolation* keeps its electrical state verdict, but Q1 or Q2 sits below that range at the end of the hold.


## The point: ff_mm, -40 C, `slow100ms` completed

**ff_mm, -40 C, `slow100ms`**: 200 draws attempted, seeds 1 to 200; 200 classified, 0 unfinished or incomplete; started 200, **not started 0**; `vref` mean 0.4902 V, sigma 18.25 mV, min 0.4464 max 0.5344; plain-section value 0.4890 V; `vref` peak mean 0.830 V sigma 57.8 mV; supply at activation mean 0.742 V sigma 11.4 mV.

- **Distinct classified seeds on `slow100ms`: 200** of 200 attempted; none unfinished.
- No seed above 200 is drawn: every classified seed is one of the 200 the earlier record drew, so no draw replaces an aborted one.

**The 200-seed `fast10us` result at the same point**:

**ff_mm, -40 C, `fast10us`**: 200 draws attempted, seeds 1 to 200; 200 classified, 0 unfinished or incomplete; started 200, **not started 0**; `vref` mean 0.4902 V, sigma 18.26 mV, min 0.4464 max 0.5344; plain-section value 0.4890 V; `vref` peak mean 0.909 V sigma 32.2 mV; supply at activation mean 0.726 V sigma 1.8 mV.

- `slow100ms` against `fast10us`: 200 against 200 classified; `vref` mean 0.4902 V against 0.4902 V (+0.01 mV); sample sigma 18.25 mV against 18.26 mV.
- Over the 200 seeds classified on both ramps, 199 settle to the same voltage within 100 nV (median 3.535 nV).
  - The largest gap is seed 22 at 1.14 mV: its `su_on` node, the startup switch's gate, reads 0.185 V at 200 ms against 0.056 V at 300 us, so on that die the startup circuit has not fully released by the end of the slow ramp's hold; two solver settings agree on that value within 0.46 nV.
- **Selection the original aborts made**: the 49 seeds that aborted on `slow100ms` at every setting the earlier record tried are not a random subset of the 200: on `fast10us` their `vref` mean is 0.4953 V (sigma 17.29 mV, n = 49) against 0.4886 V (sigma 18.32 mV, n = 151) for the other seeds, a difference between the two groups of +6.72 mV. Including them moves the mean from that of the other seeds by +1.65 mV on `fast10us` and +1.65 mV on `slow100ms`. No replacement seeds were drawn, so what drawing others in their place would have given is not known.
- **Cross-check at a second setting**: 141 of the point's seeds also finished at attempt 6 (`.options cshunt=1e-14 maxord=1 chgtol=1e-16 reltol=1e-5 abstol=1e-15`); their end voltages agree with the results read here within 12 nV. The record reads the first setting that finished each draw and keeps the other in `stdout-other-attempts.json.gz`.


### Every seed of the point

`vref` and `I_C(Q1)` at the end of the hold. *Read from* names the record whose bundle holds the stream; the attempt is the solver setting and the deck is its SHA-256 prefix. The last column is the same die's end voltage on the slow ramp less its value on the fast ramp.

| seed | `slow100ms` read from | attempt | deck | vref end (V) | I_C(Q1) end (uA) | started | `fast10us` read from | attempt | vref end (V) | slow - fast (nV) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 1b7a0ef5611e | 0.523518 | 0.5042 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.523518 | +3.5 |
| 2 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | de23fc4b2c80 | 0.498699 | 0.4389 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.498699 | -2.8 |
| 3 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 6dc1a1d7351f | 0.459007 | 0.3488 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.459007 | -2.7 |
| 4 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 4a00484ce2cb | 0.490382 | 0.4202 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.490382 | +10.3 |
| 5 | this record | 5 | 61d063f548e9 | 0.470265 | 0.4071 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.470265 | +0.8 |
| 6 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 2eafd63b9b01 | 0.491105 | 0.4894 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.491105 | +0.7 |
| 7 | this record | 6 | 1ab18938a6ff | 0.497317 | 0.4612 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.497317 | +3.5 |
| 8 | this record | 5 | a19939d8ebe1 | 0.496451 | 0.4588 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.496451 | -7.8 |
| 9 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 7e9dc934fe40 | 0.495412 | 0.4679 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.495412 | +5.2 |
| 10 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | bb75ae306f44 | 0.492689 | 0.4528 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.492689 | +6.2 |
| 11 | this record | 5 | 4526b6b1a8ec | 0.506115 | 0.4781 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.506115 | -0.2 |
| 12 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | e8df8288dfc5 | 0.484276 | 0.4320 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.484276 | +6.4 |
| 13 | this record | 6 | 9e422c7184d0 | 0.534397 | 0.5550 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.534397 | -1.9 |
| 14 | this record | 5 | 9dfa1587b5b4 | 0.492643 | 0.4166 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.492643 | +8.2 |
| 15 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | eb4e75163627 | 0.511407 | 0.4847 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.511407 | +1.8 |
| 16 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | dac5825e3d8e | 0.495055 | 0.4598 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.495055 | +1.9 |
| 17 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e6e43800048e | 0.482092 | 0.4297 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482092 | -0.6 |
| 18 | this record | 5 | 544c5a30895b | 0.480638 | 0.4067 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480638 | +5.5 |
| 19 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | af41d3bae9d5 | 0.477503 | 0.4002 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.477503 | +2.3 |
| 20 | this record | 5 | 2b24583860f1 | 0.503881 | 0.4709 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.503881 | -13.4 |
| 21 | this record | 5 | fd9f9ffd2db3 | 0.498004 | 0.4636 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.498004 | -1.9 |
| 22 | this record | 5 | dd14028b158d | 0.464997 | 0.3647 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.463860 | +1137390.8 |
| 23 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | 2a944dc2e419 | 0.487703 | 0.4202 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487703 | -3.9 |
| 24 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 13794987578a | 0.494833 | 0.4286 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.494833 | -5.6 |
| 25 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | e1cb4da5a862 | 0.526450 | 0.4948 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.526450 | -0.9 |
| 26 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 8475a84bb868 | 0.489313 | 0.4080 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.489313 | -0.1 |
| 27 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 87aac5c10972 | 0.481765 | 0.4020 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.481765 | -6.0 |
| 28 | this record | 5 | 1bd074aac957 | 0.515687 | 0.5060 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.515687 | -5.9 |
| 29 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 8812842afee6 | 0.518154 | 0.4903 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.518154 | -1.4 |
| 30 | this record | 5 | 8193ba8c3c93 | 0.520589 | 0.5109 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.520589 | -1.5 |
| 31 | this record | 6 | 5fcb7eea89a0 | 0.506012 | 0.4538 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.506012 | +2.9 |
| 32 | this record | 6 | 0817be62215a | 0.513415 | 0.5116 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.513415 | -2.6 |
| 33 | this record | 5 | ad84ade976a4 | 0.492338 | 0.4366 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.492338 | +3.1 |
| 34 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | cf04885aba89 | 0.482055 | 0.4277 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482055 | +13.5 |
| 35 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | f010ec9cb71e | 0.500042 | 0.4721 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.500041 | +3.3 |
| 36 | this record | 5 | e6be7d67d6ee | 0.511563 | 0.4994 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.511563 | +4.4 |
| 37 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 77c1e120f728 | 0.487593 | 0.4531 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487593 | +2.2 |
| 38 | this record | 5 | 33c402fb90d3 | 0.483908 | 0.4284 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.483908 | +8.8 |
| 39 | this record | 5 | 5518d5cfed1d | 0.462755 | 0.3600 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.462755 | -3.0 |
| 40 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 79151bf4355e | 0.491018 | 0.4492 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.491018 | +5.9 |
| 41 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 6de16d7a9b5f | 0.509120 | 0.4634 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.509120 | -3.8 |
| 42 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | c6a33c4648e0 | 0.508641 | 0.4862 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.508641 | -1.7 |
| 43 | this record | 5 | 4dd232ef0269 | 0.516513 | 0.4695 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.516513 | +5.9 |
| 44 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 402651cd48ea | 0.470366 | 0.3923 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.470366 | -2.0 |
| 45 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | e69e79231e04 | 0.512920 | 0.5201 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.512920 | +2.6 |
| 46 | this record | 5 | 085f58cb79bc | 0.476896 | 0.4151 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.476896 | -1.6 |
| 47 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 699eaaab30b0 | 0.478526 | 0.4282 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.478526 | +3.0 |
| 48 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 77873deca1d6 | 0.465472 | 0.3852 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.465472 | -4.7 |
| 49 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 6e6da1d7ab8b | 0.503171 | 0.4591 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.503171 | +3.6 |
| 50 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 1fa65002d2e1 | 0.488844 | 0.4179 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.488844 | -0.0 |
| 51 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 4defacdb8bbf | 0.515793 | 0.5267 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.515793 | +2.3 |
| 52 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 134550367267 | 0.467075 | 0.3828 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.467075 | -7.1 |
| 53 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 5223095bd403 | 0.492585 | 0.4594 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.492585 | +9.8 |
| 54 | this record | 6 | 37dcf0f607d3 | 0.514998 | 0.4713 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.514998 | +3.4 |
| 55 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 778d7903cc51 | 0.493725 | 0.4502 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.493725 | -0.5 |
| 56 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 0b555cb102e6 | 0.493304 | 0.4253 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.493304 | +4.8 |
| 57 | this record | 5 | 25a648235503 | 0.487501 | 0.4332 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487501 | +3.5 |
| 58 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9baaf43454ef | 0.490814 | 0.4219 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.490814 | -0.1 |
| 59 | this record | 5 | 8b61f95b0c94 | 0.504504 | 0.4818 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.504504 | +6.6 |
| 60 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 4a8c9dca40e8 | 0.492316 | 0.4603 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.492316 | +3.8 |
| 61 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 15e72339a236 | 0.459513 | 0.3726 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.459513 | -5.6 |
| 62 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e976d37d007f | 0.499933 | 0.4304 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.499933 | +2.5 |
| 63 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 688497cddb53 | 0.462251 | 0.3873 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.462251 | +1.4 |
| 64 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 5b64d50f8924 | 0.487178 | 0.4217 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487178 | -8.7 |
| 65 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 6c315ed1a9ac | 0.477221 | 0.4087 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.477221 | +12.4 |
| 66 | this record | 6 | 0ed74acc6f96 | 0.471002 | 0.4040 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.471002 | +7.8 |
| 67 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 1f3adf252134 | 0.459478 | 0.3569 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.459478 | +16.1 |
| 68 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 5ad420bf103a | 0.498277 | 0.4556 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.498277 | +3.0 |
| 69 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 656a12a8a8e9 | 0.525898 | 0.5366 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.525898 | -3.4 |
| 70 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 3c095c62edbf | 0.520598 | 0.5181 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.520598 | +0.7 |
| 71 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | a7ff59355052 | 0.501175 | 0.4631 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.501175 | +4.3 |
| 72 | this record | 5 | 35597fc70d36 | 0.485241 | 0.4503 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.485241 | +2.4 |
| 73 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 88c2ebd9939d | 0.480915 | 0.3964 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480915 | -1.3 |
| 74 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | d08d34c4a68c | 0.479897 | 0.3772 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.479897 | +3.8 |
| 75 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | b138bc92a4ee | 0.476135 | 0.3926 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.476135 | +4.4 |
| 76 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 299c10bd644f | 0.461065 | 0.3605 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.461065 | -6.4 |
| 77 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | c1358fe1a076 | 0.499705 | 0.4171 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.499705 | -6.1 |
| 78 | this record | 5 | f66657cb2fe3 | 0.485755 | 0.4162 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.485755 | +8.4 |
| 79 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 8e8069a29359 | 0.457487 | 0.3537 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.457487 | -5.3 |
| 80 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | d097ee39595a | 0.489196 | 0.4156 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.489196 | -6.9 |
| 81 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | c62b70d46344 | 0.526961 | 0.5392 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.526961 | -6.3 |
| 82 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 06517d67ad06 | 0.486093 | 0.4327 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.486093 | -6.5 |
| 83 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 90fcd4f788ac | 0.515826 | 0.4885 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.515826 | +10.2 |
| 84 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | cbab40d52304 | 0.501334 | 0.4665 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.501334 | +7.1 |
| 85 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 3d35c5bd956a | 0.487598 | 0.4205 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487598 | -5.5 |
| 86 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 33bae7c11aca | 0.481153 | 0.3961 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.481153 | +2.9 |
| 87 | this record | 5 | dd4714ee8f22 | 0.490482 | 0.4390 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.490482 | +8.0 |
| 88 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | bd7d2b0b32de | 0.484300 | 0.3971 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.484300 | -6.8 |
| 89 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 64669fa212e9 | 0.504505 | 0.4570 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.504505 | -5.5 |
| 90 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 3578c605a7cb | 0.510044 | 0.4577 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.510044 | +4.0 |
| 91 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 996fb97a1920 | 0.486133 | 0.4458 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.486133 | +4.5 |
| 92 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | dbf70adfb610 | 0.491646 | 0.4175 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.491646 | +3.1 |
| 93 | this record | 5 | a49033f46b32 | 0.499269 | 0.4633 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.499269 | +1.0 |
| 94 | this record | 5 | cd2bc98faec5 | 0.512254 | 0.4923 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.512254 | +1.8 |
| 95 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | ffabba4628a1 | 0.488673 | 0.4467 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.488673 | -9.0 |
| 96 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | 4d4143811557 | 0.514798 | 0.4975 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.514798 | +1.7 |
| 97 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 8cbc0e7dc938 | 0.508398 | 0.4781 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.508398 | +5.4 |
| 98 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9ef8dd4012b5 | 0.469455 | 0.3986 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.469455 | -7.2 |
| 99 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 120e66d47b8a | 0.517682 | 0.5508 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.517682 | +7.5 |
| 100 | this record | 5 | 7dc87a0d132d | 0.523256 | 0.5146 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.523256 | +6.6 |
| 101 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | a6608594ce81 | 0.508213 | 0.4895 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.508213 | -0.2 |
| 102 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e3b54edcfe6f | 0.459433 | 0.3585 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.459433 | +2.9 |
| 103 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 2212f1cfb3cd | 0.497022 | 0.4387 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.497022 | +13.7 |
| 104 | this record | 6 | 5cfc9ae3c4eb | 0.507498 | 0.5060 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.507498 | +7.3 |
| 105 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e6cb55ea01eb | 0.482517 | 0.4210 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482517 | -0.3 |
| 106 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | dcaac598c9e4 | 0.466107 | 0.3948 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.466107 | -4.7 |
| 107 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 84a225ab4802 | 0.484001 | 0.4337 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.484001 | +1.1 |
| 108 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | b53214af4b9e | 0.504689 | 0.4543 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.504689 | +1.9 |
| 109 | this record | 5 | 839c8c961fcf | 0.489412 | 0.4296 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.489412 | +4.3 |
| 110 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 0c8eaa661772 | 0.478121 | 0.3836 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.478121 | -3.2 |
| 111 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 7fd8bd874bdf | 0.488621 | 0.4493 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.488621 | +7.8 |
| 112 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | d86c339f2ba0 | 0.457426 | 0.3626 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.457426 | +4.8 |
| 113 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 072103f37c3b | 0.464509 | 0.3840 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.464509 | +0.7 |
| 114 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 5ded7e26a9e8 | 0.505379 | 0.4553 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.505379 | -4.6 |
| 115 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 6164d84dab1e | 0.507235 | 0.4984 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.507235 | +0.2 |
| 116 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | f50d7c40e188 | 0.496169 | 0.4462 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.496169 | +0.3 |
| 117 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9489acd7b1e1 | 0.473570 | 0.4099 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.473570 | +1.6 |
| 118 | this record | 5 | b01051b96555 | 0.510771 | 0.4615 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.510771 | -1.5 |
| 119 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 149a4dc3ddbd | 0.505179 | 0.4640 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.505179 | -0.7 |
| 120 | this record | 5 | d721ed8fec39 | 0.506853 | 0.5044 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.506853 | +3.3 |
| 121 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | beea6d3f984f | 0.507015 | 0.4902 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.507015 | -4.3 |
| 122 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 0ad226ec431b | 0.499921 | 0.4732 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.499921 | +7.7 |
| 123 | this record | 5 | c818c6f677f5 | 0.495446 | 0.4726 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.495446 | -4.4 |
| 124 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 44ab4aa84afd | 0.496660 | 0.4406 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.496660 | +10.5 |
| 125 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 6142f70f2a8b | 0.506031 | 0.4542 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.506031 | -2.9 |
| 126 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | d81a48bd3626 | 0.505874 | 0.4739 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.505874 | +5.3 |
| 127 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | db1abf2708a7 | 0.480651 | 0.4218 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480651 | -5.2 |
| 128 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9ebf5f8933c7 | 0.478864 | 0.3948 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.478864 | -2.3 |
| 129 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | e58ec8036ade | 0.482303 | 0.3869 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482303 | -7.1 |
| 130 | this record | 5 | 1abd2d466f86 | 0.511561 | 0.4585 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.511561 | -3.1 |
| 131 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | a5674a3d4bac | 0.503788 | 0.4634 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.503788 | -0.8 |
| 132 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e3245c900602 | 0.519728 | 0.4587 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.519728 | +10.4 |
| 133 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0c5c36c540b0 | 0.446435 | 0.3688 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.446435 | -1.2 |
| 134 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 156908cdd500 | 0.483218 | 0.4290 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.483218 | +10.2 |
| 135 | this record | 5 | 7b72fd2395df | 0.468305 | 0.3555 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.468305 | -1.1 |
| 136 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | d0f7562fe3ef | 0.477121 | 0.4274 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.477121 | -2.0 |
| 137 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 71e1fd7496f2 | 0.497266 | 0.4692 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.497266 | -2.5 |
| 138 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | f38385614b95 | 0.464532 | 0.3994 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.464532 | -0.0 |
| 139 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | b0d096c423bd | 0.466016 | 0.3909 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.466016 | -1.4 |
| 140 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 60422df91b23 | 0.478844 | 0.4046 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.478844 | -0.9 |
| 141 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 0ef7ca7bd261 | 0.490005 | 0.4289 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.490005 | -6.7 |
| 142 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | b7acef722ce8 | 0.464984 | 0.3928 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.464984 | +7.8 |
| 143 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | ce531ff34375 | 0.483326 | 0.4171 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.483326 | +7.5 |
| 144 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 000d7446932b | 0.480385 | 0.3940 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480385 | +3.7 |
| 145 | this record | 5 | 5485302cc624 | 0.510298 | 0.4704 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.510298 | +3.7 |
| 146 | this record | 5 | 481f914dba6b | 0.508526 | 0.4709 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.508526 | -2.2 |
| 147 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e08928c844b3 | 0.481603 | 0.4332 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.481603 | -1.7 |
| 148 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 012453025172 | 0.487338 | 0.3981 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487338 | -1.7 |
| 149 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 19f611c69165 | 0.516089 | 0.4918 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.516089 | +6.0 |
| 150 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 03599c0c7053 | 0.476986 | 0.3895 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.476986 | -4.9 |
| 151 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | 8646b7c50629 | 0.475123 | 0.4102 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.475123 | +8.4 |
| 152 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | d6464ff8634b | 0.446936 | 0.3329 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.446936 | +3.8 |
| 153 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | e08461fa1e65 | 0.520977 | 0.4981 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.520977 | -1.7 |
| 154 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 66d258d44b44 | 0.458083 | 0.3574 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.458083 | +0.1 |
| 155 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | d32123956b3c | 0.481863 | 0.4296 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.481863 | -1.7 |
| 156 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9c71dd45b805 | 0.496054 | 0.4546 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.496054 | +3.0 |
| 157 | this record | 5 | f5839709eacd | 0.480927 | 0.4138 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480927 | -5.7 |
| 158 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 7c0e604a6cc6 | 0.513083 | 0.5071 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.513083 | +3.4 |
| 159 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 1 | ee7a79602ec1 | 0.493147 | 0.4056 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.493147 | -5.3 |
| 160 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | ddc2712688af | 0.461027 | 0.3685 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.461027 | +3.2 |
| 161 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 1b53c204de72 | 0.481896 | 0.4161 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.481896 | +1.9 |
| 162 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | ce444f279dee | 0.480560 | 0.4392 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480560 | +9.0 |
| 163 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | d0a2f421fea8 | 0.466955 | 0.3754 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.466955 | +2.5 |
| 164 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | a3f3e5222bc1 | 0.486591 | 0.4524 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.486591 | -2.0 |
| 165 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | cc05acdb09e1 | 0.496462 | 0.4771 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.496462 | -4.4 |
| 166 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | f8493e340a9d | 0.504680 | 0.4395 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.504680 | +1.5 |
| 167 | this record | 5 | 1090f65917ef | 0.482602 | 0.4012 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482602 | +1.1 |
| 168 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 357319a1318e | 0.498214 | 0.4701 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.498214 | +2.5 |
| 169 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | c9dbf930d61e | 0.514942 | 0.4860 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.514942 | -3.2 |
| 170 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 8e11f0319c25 | 0.529623 | 0.4943 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.529623 | -0.6 |
| 171 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 5d46b023fadf | 0.451668 | 0.3473 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.451668 | +8.2 |
| 172 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | b9a2e7a5c103 | 0.469521 | 0.3794 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.469521 | +8.9 |
| 173 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 98593c1cf856 | 0.492319 | 0.4300 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.492319 | +5.5 |
| 174 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9bff2434a07c | 0.491934 | 0.4493 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.491934 | +3.9 |
| 175 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9cc60d82d565 | 0.467525 | 0.3844 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.467525 | +0.3 |
| 176 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 0e06690f90f3 | 0.505511 | 0.4446 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.505511 | -2.9 |
| 177 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | a34594ea351e | 0.458789 | 0.3510 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.458789 | +2.7 |
| 178 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 21dc63df0ecc | 0.467965 | 0.3799 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.467965 | +6.0 |
| 179 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | 1611e3ff2ca1 | 0.454328 | 0.3513 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.454328 | +1.9 |
| 180 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 119d134b976a | 0.474770 | 0.3929 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.474770 | +2.7 |
| 181 | this record | 5 | 3aaaa72cc2c9 | 0.471844 | 0.4062 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.471844 | +3.5 |
| 182 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 70cde4d93448 | 0.480423 | 0.3943 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.480423 | +6.1 |
| 183 | this record | 5 | fb823601505b | 0.510673 | 0.4754 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.510673 | -3.8 |
| 184 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 7099040c6935 | 0.500218 | 0.4611 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.500218 | -4.2 |
| 185 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 514b399c91f5 | 0.484368 | 0.4269 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.484368 | -11.3 |
| 186 | this record | 5 | 395154b188b4 | 0.487355 | 0.4301 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.487355 | +1.6 |
| 187 | this record | 5 | df9cc03e43eb | 0.490739 | 0.4436 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.490739 | +4.3 |
| 188 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | c472a4ddf919 | 0.500932 | 0.4552 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.500932 | +0.6 |
| 189 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | bbb3bbc75bd3 | 0.459401 | 0.3602 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.459401 | +0.7 |
| 190 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 9da61828a41a | 0.472916 | 0.4149 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.472916 | -2.4 |
| 191 | this record | 6 | 3ea5fe358fdf | 0.482699 | 0.4360 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482699 | +5.8 |
| 192 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 4cdbed634878 | 0.496870 | 0.4467 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.496870 | -1.0 |
| 193 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 42672e538f5d | 0.493589 | 0.4209 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.493589 | +2.4 |
| 194 | this record | 5 | 382ec606051a | 0.464970 | 0.3755 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.464970 | +5.4 |
| 195 | this record | 5 | c375b44a8611 | 0.493819 | 0.4672 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.493819 | +7.9 |
| 196 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 2 | bec3b0dd85a8 | 0.482102 | 0.4106 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.482102 | +4.8 |
| 197 | this record | 5 | 9cad67ad6f81 | 0.477036 | 0.3991 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.477036 | +1.7 |
| 198 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 1676b9ddc74f | 0.489483 | 0.4172 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.489483 | +0.7 |
| 199 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 2fee3bb67fe0 | 0.477109 | 0.4113 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.477109 | +6.9 |
| 200 | record `2026-12-28-mismatch-tt-ss-ff-a3` | 3 | 7eca7318b4ab | 0.489195 | 0.4667 | yes | record `2026-12-28-mismatch-tt-ss-ff-a3` | 0 | 0.489195 | -5.1 |

### Mismatch-off control and the resistor deviation

`mm_off` is the mismatch deck with `mm_ok=0` on every instance, run at seeds 1 to 10; `plain` is the same transient under the plain sections. A spread of exactly 0 across the seeds is the control passing.

| corner | T (C) | ramp | mm_off draws | mm_off vref spread (V) | mm_off mean vref (V) | plain vref (V) | mm_off - plain (mV) | mismatch mean (V) |
|---|---|---|---|---|---|---|---|---|
| ff | -40 | `fast10us` | 10 | 0.000000 | 0.4890 | 0.4890 | -0.0 | 0.4902 |
| ff | -40 | `slow100ms` | 10 | 0.000000 | 0.4890 | 0.4890 | -0.0 | 0.4902 |

**Model limitations carried by every number above** (spec section 5):

- `npn13G2` mismatch is one term, `agauss(1, 0.1, s)` on the VBIC area: a 10 % 1-sigma spread of every current that does not scale with emitter count (not a Pelgrom model). Q1 (`Nx=1`) and Q2 (`Nx=8`) therefore draw the same absolute spread, and no matched-device data says whether that over- or understates silicon. Every spread in this section depends on it.
- `rppd` mismatch is `gauss(1, 1, s)` on the sheet-resistance, width and length sigma counts: its mean is 1, not 0, so a `_mismatch` section raises every resistor slightly even with the spread off. The `mm_off - plain` column measures that shift; the plain sections are unaffected.
- `cap_cmim` mismatch is `agauss(1, 0.01, s)` scaled by 1/sqrt(area in um^2).
- The MOS mismatch is the PDK's Pelgrom model (per instance, 1/sqrt(m L W)).
- A draw is judged started on its Q1 current alone; no `vref` band applies to a mismatch draw, whose spread is the measurement.


## Wrong states and repairs

Node voltages at the end of the hold (V). The repair for a `nostartup` unit is the startup circuit itself: the `full` unit of the same waveform, corner and temperature is the rerun. For a mismatch draw that did not start, the paired draw on the other ramp is tried, then the same seed under the `full` circuit's plain sections is not available (a plain section has no draw).

No wrong state was established from the available measurements.


## Solver attempts

A unit that did not finish, or lacked a recovery measurement, was rerun at a later setting. It is read whole from the first schematic-model attempt with complete measurements, else from the first classifiable one:

- Attempt 1: `.options cshunt=1e-14 maxord=1`
- Attempt 2: `.options cshunt=1e-14 maxord=1`, every largest step cut to 0.2 of the deck's own
- Attempt 3: `.options cshunt=1e-14 maxord=1`, every largest step cut to 0.05 of the deck's own
- Attempt 4: `.options cshunt=1e-14 maxord=1`, every largest step cut to 0.2 of the deck's own and Q3 simulated without self-heating (`selft=0`)
- Attempt 5: `.options cshunt=1e-14 maxord=1 trtol=1 itl4=100`
- Attempt 6: `.options cshunt=1e-14 maxord=1 chgtol=1e-16 reltol=1e-5 abstol=1e-15`

160 of the 160 rerun units finished at a later attempt, so they ran with a different setting from the rest of the grid: `full_slow100ms_ff_mm_m40_s003` (attempt 2), `full_slow100ms_ff_mm_m40_s005` (attempt 5), `full_slow100ms_ff_mm_m40_s006` (attempt 2), `full_slow100ms_ff_mm_m40_s007` (attempt 6), `full_slow100ms_ff_mm_m40_s008` (attempt 5), `full_slow100ms_ff_mm_m40_s009` (attempt 2), `full_slow100ms_ff_mm_m40_s010` (attempt 2), `full_slow100ms_ff_mm_m40_s011` (attempt 5), `full_slow100ms_ff_mm_m40_s012` (attempt 2), `full_slow100ms_ff_mm_m40_s013` (attempt 6), `full_slow100ms_ff_mm_m40_s014` (attempt 5), `full_slow100ms_ff_mm_m40_s018` (attempt 5), `full_slow100ms_ff_mm_m40_s019` (attempt 3), `full_slow100ms_ff_mm_m40_s020` (attempt 5), `full_slow100ms_ff_mm_m40_s021` (attempt 5), `full_slow100ms_ff_mm_m40_s022` (attempt 5), `full_slow100ms_ff_mm_m40_s023` (attempt 1), `full_slow100ms_ff_mm_m40_s025` (attempt 3), `full_slow100ms_ff_mm_m40_s026` (attempt 3), `full_slow100ms_ff_mm_m40_s027` (attempt 3), `full_slow100ms_ff_mm_m40_s028` (attempt 5), `full_slow100ms_ff_mm_m40_s030` (attempt 5), `full_slow100ms_ff_mm_m40_s031` (attempt 6), `full_slow100ms_ff_mm_m40_s032` (attempt 6), `full_slow100ms_ff_mm_m40_s033` (attempt 5), `full_slow100ms_ff_mm_m40_s034` (attempt 3), `full_slow100ms_ff_mm_m40_s035` (attempt 3), `full_slow100ms_ff_mm_m40_s036` (attempt 5), `full_slow100ms_ff_mm_m40_s037` (attempt 3), `full_slow100ms_ff_mm_m40_s038` (attempt 5), `full_slow100ms_ff_mm_m40_s039` (attempt 5), `full_slow100ms_ff_mm_m40_s040` (attempt 3), `full_slow100ms_ff_mm_m40_s041` (attempt 3), `full_slow100ms_ff_mm_m40_s043` (attempt 5), `full_slow100ms_ff_mm_m40_s045` (attempt 3), `full_slow100ms_ff_mm_m40_s046` (attempt 5), `full_slow100ms_ff_mm_m40_s047` (attempt 3), `full_slow100ms_ff_mm_m40_s048` (attempt 3), `full_slow100ms_ff_mm_m40_s049` (attempt 3), `full_slow100ms_ff_mm_m40_s050` (attempt 2), `full_slow100ms_ff_mm_m40_s051` (attempt 2), `full_slow100ms_ff_mm_m40_s052` (attempt 3), `full_slow100ms_ff_mm_m40_s053` (attempt 2), `full_slow100ms_ff_mm_m40_s054` (attempt 6), `full_slow100ms_ff_mm_m40_s055` (attempt 2), `full_slow100ms_ff_mm_m40_s056` (attempt 2), `full_slow100ms_ff_mm_m40_s057` (attempt 5), `full_slow100ms_ff_mm_m40_s058` (attempt 3), `full_slow100ms_ff_mm_m40_s059` (attempt 5), `full_slow100ms_ff_mm_m40_s061` (attempt 3), `full_slow100ms_ff_mm_m40_s064` (attempt 3), `full_slow100ms_ff_mm_m40_s065` (attempt 2), `full_slow100ms_ff_mm_m40_s066` (attempt 6), `full_slow100ms_ff_mm_m40_s068` (attempt 3), `full_slow100ms_ff_mm_m40_s070` (attempt 2), `full_slow100ms_ff_mm_m40_s072` (attempt 5), `full_slow100ms_ff_mm_m40_s073` (attempt 2), `full_slow100ms_ff_mm_m40_s074` (attempt 1), `full_slow100ms_ff_mm_m40_s075` (attempt 2), `full_slow100ms_ff_mm_m40_s077` (attempt 3), `full_slow100ms_ff_mm_m40_s078` (attempt 5), `full_slow100ms_ff_mm_m40_s080` (attempt 3), `full_slow100ms_ff_mm_m40_s081` (attempt 3), `full_slow100ms_ff_mm_m40_s082` (attempt 3), `full_slow100ms_ff_mm_m40_s083` (attempt 2), `full_slow100ms_ff_mm_m40_s085` (attempt 3), `full_slow100ms_ff_mm_m40_s087` (attempt 5), `full_slow100ms_ff_mm_m40_s088` (attempt 3), `full_slow100ms_ff_mm_m40_s089` (attempt 3), `full_slow100ms_ff_mm_m40_s093` (attempt 5), `full_slow100ms_ff_mm_m40_s094` (attempt 5), `full_slow100ms_ff_mm_m40_s095` (attempt 3), `full_slow100ms_ff_mm_m40_s096` (attempt 1), `full_slow100ms_ff_mm_m40_s097` (attempt 3), `full_slow100ms_ff_mm_m40_s098` (attempt 3), `full_slow100ms_ff_mm_m40_s100` (attempt 5), `full_slow100ms_ff_mm_m40_s103` (attempt 2), `full_slow100ms_ff_mm_m40_s104` (attempt 6), `full_slow100ms_ff_mm_m40_s106` (attempt 3), `full_slow100ms_ff_mm_m40_s107` (attempt 3), `full_slow100ms_ff_mm_m40_s109` (attempt 5), `full_slow100ms_ff_mm_m40_s110` (attempt 3), `full_slow100ms_ff_mm_m40_s111` (attempt 2), `full_slow100ms_ff_mm_m40_s112` (attempt 3), `full_slow100ms_ff_mm_m40_s113` (attempt 3), `full_slow100ms_ff_mm_m40_s114` (attempt 3), `full_slow100ms_ff_mm_m40_s115` (attempt 3), `full_slow100ms_ff_mm_m40_s117` (attempt 3), `full_slow100ms_ff_mm_m40_s118` (attempt 5), `full_slow100ms_ff_mm_m40_s119` (attempt 2), `full_slow100ms_ff_mm_m40_s120` (attempt 5), `full_slow100ms_ff_mm_m40_s121` (attempt 3), `full_slow100ms_ff_mm_m40_s122` (attempt 3), `full_slow100ms_ff_mm_m40_s123` (attempt 5), `full_slow100ms_ff_mm_m40_s125` (attempt 3), `full_slow100ms_ff_mm_m40_s126` (attempt 3), `full_slow100ms_ff_mm_m40_s127` (attempt 3), `full_slow100ms_ff_mm_m40_s128` (attempt 3), `full_slow100ms_ff_mm_m40_s129` (attempt 1), `full_slow100ms_ff_mm_m40_s130` (attempt 5), `full_slow100ms_ff_mm_m40_s131` (attempt 3), `full_slow100ms_ff_mm_m40_s134` (attempt 2), `full_slow100ms_ff_mm_m40_s135` (attempt 5), `full_slow100ms_ff_mm_m40_s136` (attempt 3), `full_slow100ms_ff_mm_m40_s137` (attempt 3), `full_slow100ms_ff_mm_m40_s138` (attempt 1), `full_slow100ms_ff_mm_m40_s139` (attempt 3), `full_slow100ms_ff_mm_m40_s140` (attempt 3), `full_slow100ms_ff_mm_m40_s141` (attempt 3), `full_slow100ms_ff_mm_m40_s143` (attempt 2), `full_slow100ms_ff_mm_m40_s144` (attempt 3), `full_slow100ms_ff_mm_m40_s145` (attempt 5), `full_slow100ms_ff_mm_m40_s146` (attempt 5), `full_slow100ms_ff_mm_m40_s148` (attempt 3), `full_slow100ms_ff_mm_m40_s150` (attempt 3), `full_slow100ms_ff_mm_m40_s151` (attempt 1), `full_slow100ms_ff_mm_m40_s152` (attempt 1), `full_slow100ms_ff_mm_m40_s154` (attempt 3), `full_slow100ms_ff_mm_m40_s155` (attempt 3), `full_slow100ms_ff_mm_m40_s156` (attempt 3), `full_slow100ms_ff_mm_m40_s157` (attempt 5), `full_slow100ms_ff_mm_m40_s159` (attempt 1), `full_slow100ms_ff_mm_m40_s161` (attempt 2), `full_slow100ms_ff_mm_m40_s167` (attempt 5), `full_slow100ms_ff_mm_m40_s168` (attempt 2), `full_slow100ms_ff_mm_m40_s169` (attempt 3), `full_slow100ms_ff_mm_m40_s170` (attempt 2), `full_slow100ms_ff_mm_m40_s172` (attempt 3), `full_slow100ms_ff_mm_m40_s173` (attempt 3), `full_slow100ms_ff_mm_m40_s174` (attempt 3), `full_slow100ms_ff_mm_m40_s175` (attempt 3), `full_slow100ms_ff_mm_m40_s176` (attempt 3), `full_slow100ms_ff_mm_m40_s177` (attempt 3), `full_slow100ms_ff_mm_m40_s179` (attempt 2), `full_slow100ms_ff_mm_m40_s180` (attempt 3), `full_slow100ms_ff_mm_m40_s181` (attempt 5), `full_slow100ms_ff_mm_m40_s183` (attempt 5), `full_slow100ms_ff_mm_m40_s184` (attempt 3), `full_slow100ms_ff_mm_m40_s185` (attempt 3), `full_slow100ms_ff_mm_m40_s186` (attempt 5), `full_slow100ms_ff_mm_m40_s187` (attempt 5), `full_slow100ms_ff_mm_m40_s190` (attempt 3), `full_slow100ms_ff_mm_m40_s191` (attempt 6), `full_slow100ms_ff_mm_m40_s194` (attempt 5), `full_slow100ms_ff_mm_m40_s195` (attempt 5), `full_slow100ms_ff_mm_m40_s196` (attempt 2), `full_slow100ms_ff_mm_m40_s197` (attempt 5), `full_slow100ms_ff_mm_m40_s198` (attempt 3), `full_slow100ms_ff_mm_m40_s200` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s001` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s002` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s003` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s004` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s005` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s006` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s007` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s008` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s009` (attempt 3), `mm_off_slow100ms_ff_mm_m40_s010` (attempt 3), `plain_slow100ms_ff_m40` (attempt 3). 0 have no classifiable result.

- `full_slow100ms_ff_mm_m40_s003` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4590 V, I_C(Q1) 0.349 uA.
- `full_slow100ms_ff_mm_m40_s005` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4703 V, I_C(Q1) 0.407 uA.
- `full_slow100ms_ff_mm_m40_s006` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4911 V, I_C(Q1) 0.489 uA.
- `full_slow100ms_ff_mm_m40_s008` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4965 V, I_C(Q1) 0.459 uA.
- `full_slow100ms_ff_mm_m40_s009` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4954 V, I_C(Q1) 0.468 uA.
- `full_slow100ms_ff_mm_m40_s010` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4927 V, I_C(Q1) 0.453 uA.
- `full_slow100ms_ff_mm_m40_s011` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5061 V, I_C(Q1) 0.478 uA.
- `full_slow100ms_ff_mm_m40_s012` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4843 V, I_C(Q1) 0.432 uA.
- `full_slow100ms_ff_mm_m40_s014` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4926 V, I_C(Q1) 0.417 uA.
- `full_slow100ms_ff_mm_m40_s018` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4806 V, I_C(Q1) 0.407 uA.
- `full_slow100ms_ff_mm_m40_s019` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4775 V, I_C(Q1) 0.400 uA.
- `full_slow100ms_ff_mm_m40_s020` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5039 V, I_C(Q1) 0.471 uA.
- `full_slow100ms_ff_mm_m40_s021` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4980 V, I_C(Q1) 0.464 uA.
- `full_slow100ms_ff_mm_m40_s022` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4650 V, I_C(Q1) 0.365 uA.
- `full_slow100ms_ff_mm_m40_s023` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4877 V, I_C(Q1) 0.420 uA.
- `full_slow100ms_ff_mm_m40_s025` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5264 V, I_C(Q1) 0.495 uA.
- `full_slow100ms_ff_mm_m40_s026` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4893 V, I_C(Q1) 0.408 uA.
- `full_slow100ms_ff_mm_m40_s027` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4818 V, I_C(Q1) 0.402 uA.
- `full_slow100ms_ff_mm_m40_s028` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5157 V, I_C(Q1) 0.506 uA.
- `full_slow100ms_ff_mm_m40_s030` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5206 V, I_C(Q1) 0.511 uA.
- `full_slow100ms_ff_mm_m40_s033` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4923 V, I_C(Q1) 0.437 uA.
- `full_slow100ms_ff_mm_m40_s034` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4821 V, I_C(Q1) 0.428 uA.
- `full_slow100ms_ff_mm_m40_s035` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5000 V, I_C(Q1) 0.472 uA.
- `full_slow100ms_ff_mm_m40_s036` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5116 V, I_C(Q1) 0.499 uA.
- `full_slow100ms_ff_mm_m40_s037` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4876 V, I_C(Q1) 0.453 uA.
- `full_slow100ms_ff_mm_m40_s038` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4839 V, I_C(Q1) 0.428 uA.
- `full_slow100ms_ff_mm_m40_s039` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4628 V, I_C(Q1) 0.360 uA.
- `full_slow100ms_ff_mm_m40_s040` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4910 V, I_C(Q1) 0.449 uA.
- `full_slow100ms_ff_mm_m40_s041` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5091 V, I_C(Q1) 0.463 uA.
- `full_slow100ms_ff_mm_m40_s043` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5165 V, I_C(Q1) 0.470 uA.
- `full_slow100ms_ff_mm_m40_s045` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5129 V, I_C(Q1) 0.520 uA.
- `full_slow100ms_ff_mm_m40_s046` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4769 V, I_C(Q1) 0.415 uA.
- `full_slow100ms_ff_mm_m40_s047` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4785 V, I_C(Q1) 0.428 uA.
- `full_slow100ms_ff_mm_m40_s048` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4655 V, I_C(Q1) 0.385 uA.
- `full_slow100ms_ff_mm_m40_s049` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5032 V, I_C(Q1) 0.459 uA.
- `full_slow100ms_ff_mm_m40_s050` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4888 V, I_C(Q1) 0.418 uA.
- `full_slow100ms_ff_mm_m40_s051` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.5158 V, I_C(Q1) 0.527 uA.
- `full_slow100ms_ff_mm_m40_s052` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4671 V, I_C(Q1) 0.383 uA.
- `full_slow100ms_ff_mm_m40_s053` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4926 V, I_C(Q1) 0.459 uA.
- `full_slow100ms_ff_mm_m40_s055` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4937 V, I_C(Q1) 0.450 uA.
- `full_slow100ms_ff_mm_m40_s056` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4933 V, I_C(Q1) 0.425 uA.
- `full_slow100ms_ff_mm_m40_s057` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4875 V, I_C(Q1) 0.433 uA.
- `full_slow100ms_ff_mm_m40_s058` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4908 V, I_C(Q1) 0.422 uA.
- `full_slow100ms_ff_mm_m40_s059` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5045 V, I_C(Q1) 0.482 uA.
- `full_slow100ms_ff_mm_m40_s061` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4595 V, I_C(Q1) 0.373 uA.
- `full_slow100ms_ff_mm_m40_s064` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4872 V, I_C(Q1) 0.422 uA.
- `full_slow100ms_ff_mm_m40_s065` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4772 V, I_C(Q1) 0.409 uA.
- `full_slow100ms_ff_mm_m40_s068` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4983 V, I_C(Q1) 0.456 uA.
- `full_slow100ms_ff_mm_m40_s070` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.5206 V, I_C(Q1) 0.518 uA.
- `full_slow100ms_ff_mm_m40_s072` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4852 V, I_C(Q1) 0.450 uA.
- `full_slow100ms_ff_mm_m40_s073` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4809 V, I_C(Q1) 0.396 uA.
- `full_slow100ms_ff_mm_m40_s074` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4799 V, I_C(Q1) 0.377 uA.
- `full_slow100ms_ff_mm_m40_s075` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4761 V, I_C(Q1) 0.393 uA.
- `full_slow100ms_ff_mm_m40_s077` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4997 V, I_C(Q1) 0.417 uA.
- `full_slow100ms_ff_mm_m40_s078` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4858 V, I_C(Q1) 0.416 uA.
- `full_slow100ms_ff_mm_m40_s080` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4892 V, I_C(Q1) 0.416 uA.
- `full_slow100ms_ff_mm_m40_s081` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5270 V, I_C(Q1) 0.539 uA.
- `full_slow100ms_ff_mm_m40_s082` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4861 V, I_C(Q1) 0.433 uA.
- `full_slow100ms_ff_mm_m40_s083` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.5158 V, I_C(Q1) 0.489 uA.
- `full_slow100ms_ff_mm_m40_s085` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4876 V, I_C(Q1) 0.420 uA.
- `full_slow100ms_ff_mm_m40_s087` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4905 V, I_C(Q1) 0.439 uA.
- `full_slow100ms_ff_mm_m40_s088` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4843 V, I_C(Q1) 0.397 uA.
- `full_slow100ms_ff_mm_m40_s089` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5045 V, I_C(Q1) 0.457 uA.
- `full_slow100ms_ff_mm_m40_s093` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4993 V, I_C(Q1) 0.463 uA.
- `full_slow100ms_ff_mm_m40_s094` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5123 V, I_C(Q1) 0.492 uA.
- `full_slow100ms_ff_mm_m40_s095` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4887 V, I_C(Q1) 0.447 uA.
- `full_slow100ms_ff_mm_m40_s096` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.5148 V, I_C(Q1) 0.497 uA.
- `full_slow100ms_ff_mm_m40_s097` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5084 V, I_C(Q1) 0.478 uA.
- `full_slow100ms_ff_mm_m40_s098` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4695 V, I_C(Q1) 0.399 uA.
- `full_slow100ms_ff_mm_m40_s100` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5233 V, I_C(Q1) 0.515 uA.
- `full_slow100ms_ff_mm_m40_s103` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4970 V, I_C(Q1) 0.439 uA.
- `full_slow100ms_ff_mm_m40_s106` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4661 V, I_C(Q1) 0.395 uA.
- `full_slow100ms_ff_mm_m40_s107` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4840 V, I_C(Q1) 0.434 uA.
- `full_slow100ms_ff_mm_m40_s109` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4894 V, I_C(Q1) 0.430 uA.
- `full_slow100ms_ff_mm_m40_s110` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4781 V, I_C(Q1) 0.384 uA.
- `full_slow100ms_ff_mm_m40_s111` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4886 V, I_C(Q1) 0.449 uA.
- `full_slow100ms_ff_mm_m40_s112` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4574 V, I_C(Q1) 0.363 uA.
- `full_slow100ms_ff_mm_m40_s113` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4645 V, I_C(Q1) 0.384 uA.
- `full_slow100ms_ff_mm_m40_s114` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5054 V, I_C(Q1) 0.455 uA.
- `full_slow100ms_ff_mm_m40_s115` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5072 V, I_C(Q1) 0.498 uA.
- `full_slow100ms_ff_mm_m40_s117` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4736 V, I_C(Q1) 0.410 uA.
- `full_slow100ms_ff_mm_m40_s118` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5108 V, I_C(Q1) 0.461 uA.
- `full_slow100ms_ff_mm_m40_s119` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.5052 V, I_C(Q1) 0.464 uA.
- `full_slow100ms_ff_mm_m40_s120` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5069 V, I_C(Q1) 0.504 uA.
- `full_slow100ms_ff_mm_m40_s121` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5070 V, I_C(Q1) 0.490 uA.
- `full_slow100ms_ff_mm_m40_s122` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4999 V, I_C(Q1) 0.473 uA.
- `full_slow100ms_ff_mm_m40_s123` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4954 V, I_C(Q1) 0.473 uA.
- `full_slow100ms_ff_mm_m40_s125` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5060 V, I_C(Q1) 0.454 uA.
- `full_slow100ms_ff_mm_m40_s126` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5059 V, I_C(Q1) 0.474 uA.
- `full_slow100ms_ff_mm_m40_s127` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4807 V, I_C(Q1) 0.422 uA.
- `full_slow100ms_ff_mm_m40_s128` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4789 V, I_C(Q1) 0.395 uA.
- `full_slow100ms_ff_mm_m40_s129` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4823 V, I_C(Q1) 0.387 uA.
- `full_slow100ms_ff_mm_m40_s130` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5116 V, I_C(Q1) 0.458 uA.
- `full_slow100ms_ff_mm_m40_s131` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5038 V, I_C(Q1) 0.463 uA.
- `full_slow100ms_ff_mm_m40_s134` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4832 V, I_C(Q1) 0.429 uA.
- `full_slow100ms_ff_mm_m40_s135` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4683 V, I_C(Q1) 0.356 uA.
- `full_slow100ms_ff_mm_m40_s136` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4771 V, I_C(Q1) 0.427 uA.
- `full_slow100ms_ff_mm_m40_s137` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4973 V, I_C(Q1) 0.469 uA.
- `full_slow100ms_ff_mm_m40_s138` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4645 V, I_C(Q1) 0.399 uA.
- `full_slow100ms_ff_mm_m40_s139` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4660 V, I_C(Q1) 0.391 uA.
- `full_slow100ms_ff_mm_m40_s140` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4788 V, I_C(Q1) 0.405 uA.
- `full_slow100ms_ff_mm_m40_s141` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4900 V, I_C(Q1) 0.429 uA.
- `full_slow100ms_ff_mm_m40_s143` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4833 V, I_C(Q1) 0.417 uA.
- `full_slow100ms_ff_mm_m40_s144` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4804 V, I_C(Q1) 0.394 uA.
- `full_slow100ms_ff_mm_m40_s145` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5103 V, I_C(Q1) 0.470 uA.
- `full_slow100ms_ff_mm_m40_s146` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5085 V, I_C(Q1) 0.471 uA.
- `full_slow100ms_ff_mm_m40_s148` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4873 V, I_C(Q1) 0.398 uA.
- `full_slow100ms_ff_mm_m40_s150` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4770 V, I_C(Q1) 0.390 uA.
- `full_slow100ms_ff_mm_m40_s151` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4751 V, I_C(Q1) 0.410 uA.
- `full_slow100ms_ff_mm_m40_s152` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4469 V, I_C(Q1) 0.333 uA.
- `full_slow100ms_ff_mm_m40_s154` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4581 V, I_C(Q1) 0.357 uA.
- `full_slow100ms_ff_mm_m40_s155` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4819 V, I_C(Q1) 0.430 uA.
- `full_slow100ms_ff_mm_m40_s156` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4961 V, I_C(Q1) 0.455 uA.
- `full_slow100ms_ff_mm_m40_s157` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4809 V, I_C(Q1) 0.414 uA.
- `full_slow100ms_ff_mm_m40_s159` is read from attempt 1. Attempt 6 also classified, not used: vref end 0.4931 V, I_C(Q1) 0.406 uA.
- `full_slow100ms_ff_mm_m40_s161` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4819 V, I_C(Q1) 0.416 uA.
- `full_slow100ms_ff_mm_m40_s167` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4826 V, I_C(Q1) 0.401 uA.
- `full_slow100ms_ff_mm_m40_s168` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4982 V, I_C(Q1) 0.470 uA.
- `full_slow100ms_ff_mm_m40_s169` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5149 V, I_C(Q1) 0.486 uA.
- `full_slow100ms_ff_mm_m40_s170` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.5296 V, I_C(Q1) 0.494 uA.
- `full_slow100ms_ff_mm_m40_s172` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4695 V, I_C(Q1) 0.379 uA.
- `full_slow100ms_ff_mm_m40_s173` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4923 V, I_C(Q1) 0.430 uA.
- `full_slow100ms_ff_mm_m40_s174` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4919 V, I_C(Q1) 0.449 uA.
- `full_slow100ms_ff_mm_m40_s175` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4675 V, I_C(Q1) 0.384 uA.
- `full_slow100ms_ff_mm_m40_s176` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5055 V, I_C(Q1) 0.445 uA.
- `full_slow100ms_ff_mm_m40_s177` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4588 V, I_C(Q1) 0.351 uA.
- `full_slow100ms_ff_mm_m40_s179` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4543 V, I_C(Q1) 0.351 uA.
- `full_slow100ms_ff_mm_m40_s180` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4748 V, I_C(Q1) 0.393 uA.
- `full_slow100ms_ff_mm_m40_s181` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4718 V, I_C(Q1) 0.406 uA.
- `full_slow100ms_ff_mm_m40_s183` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.5107 V, I_C(Q1) 0.475 uA.
- `full_slow100ms_ff_mm_m40_s184` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.5002 V, I_C(Q1) 0.461 uA.
- `full_slow100ms_ff_mm_m40_s185` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4844 V, I_C(Q1) 0.427 uA.
- `full_slow100ms_ff_mm_m40_s186` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4874 V, I_C(Q1) 0.430 uA.
- `full_slow100ms_ff_mm_m40_s187` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4907 V, I_C(Q1) 0.444 uA.
- `full_slow100ms_ff_mm_m40_s190` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4729 V, I_C(Q1) 0.415 uA.
- `full_slow100ms_ff_mm_m40_s194` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4650 V, I_C(Q1) 0.375 uA.
- `full_slow100ms_ff_mm_m40_s195` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4938 V, I_C(Q1) 0.467 uA.
- `full_slow100ms_ff_mm_m40_s196` is read from attempt 2. Attempt 6 also classified, not used: vref end 0.4821 V, I_C(Q1) 0.411 uA.
- `full_slow100ms_ff_mm_m40_s197` is read from attempt 5. Attempt 6 also classified, not used: vref end 0.4770 V, I_C(Q1) 0.399 uA.
- `full_slow100ms_ff_mm_m40_s198` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4895 V, I_C(Q1) 0.417 uA.
- `full_slow100ms_ff_mm_m40_s200` is read from attempt 3. Attempt 6 also classified, not used: vref end 0.4892 V, I_C(Q1) 0.467 uA.

### Failed attempts of units that also have a passing attempt

- `full_slow100ms_ff_mm_m40_s003`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0754667, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0754533, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s005`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0778505, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0778445, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Warning: singular matrix: check node q.xdut.xq3.qnpn13g2#collCI; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.077854, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s006`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.073629, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0736108, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s007`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0757505, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.075741, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0757438, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.075752, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0757174, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s008`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0749392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0749324, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0749558, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0749646, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s009`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0708992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0708935, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s010`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0734955, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0734777, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s011`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0735392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0735473, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0735518, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0735615, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s012`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0723167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0723156, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s013`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.075208, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0751909, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0752067, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0752117, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0751974, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s014`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0740392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0740553, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0740553, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0740618, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s018`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0735667, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0735787, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0735786, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.073581, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s019`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0734867, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0734699, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0734838, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s020`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0733192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.073319, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0733318, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0733391, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s021`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0778467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0778358, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0778438, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0778528, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s022`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727367, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727365, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727398, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.072748, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s023`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0755508, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s025`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0735392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.073556, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0735613, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s026`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0724192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.072411, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0724306, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s027`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0734167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0734119, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0734271, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s028`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0735392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0735324, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0735478, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0735548, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s030`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0746192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0746116, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0746273, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0746327, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s031`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0738192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0738285, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0738358, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.073844, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0738219, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s032`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0750992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0750886, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0751073, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0751138, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0750946, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s033`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0738392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0738274, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0738318, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.07384, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s034`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0723592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0723519, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0723758, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s035`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0714792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0714698, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0714878, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s036`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0784148, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0783836, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0784078, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.078415, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s037`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0734592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0734602, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0734673, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s038`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0753505, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0753532, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0753562, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0753566, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s039`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0734392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.073449, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0734568, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0734618, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s040`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0716467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0716332, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0716465, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s041`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0735882, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0735761, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0735824, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s043`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0738592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0738782, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0738793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.073885, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s045`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0740992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0741058, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0741118, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s046`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0757467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0757317, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0757515, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.075752, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s047`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0717967, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.071773, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0717958, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s048`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0712867, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0712762, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0712873, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s049`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0712992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0712968, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0713118, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s050`
    - attempt 0, schematic Q3 model: Warning: singular matrix: check node q.xdut.xq3.qnpn13g2#baseBI; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0712204, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s051`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0750667, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0750579, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s052`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0730767, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0730754, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.073088, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s053`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0726467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0726386, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s054`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0784392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0784278, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0784478, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0784535, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0784371, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s055`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0705392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0705319, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s056`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0703792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0703322, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s057`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0771755, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0771554, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0771753, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.077179, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s058`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0746992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0746899, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0746998, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s059`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0752555, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.075229, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0752518, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0752597, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s061`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0720467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0720179, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0720489, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s064`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0736596, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0736306, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0736513, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s065`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0707167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0707091, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s066`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0724792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0724897, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725048, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.072509, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0724921, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s068`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0742592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0742495, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0742766, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s070`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0714792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0714713, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s072`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0741992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0741894, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0742208, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0742245, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s073`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.072566, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725489, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s074`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0724392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s075`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0756792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.075672, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s077`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0720967, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0720733, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0720998, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s078`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0726467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0726359, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0726473, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0726538, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s080`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0732792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0732972, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0732998, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s081`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0717592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0717591, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0717741, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s082`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0739467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0739386, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.073955, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s083`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0709192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0709112, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s085`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0726967, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727012, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727058, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s087`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0751067, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.075108, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0751086, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0751116, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s088`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0715567, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0715465, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0715622, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s089`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0738592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0738605, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0738753, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s093`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0747592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0747584, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0747638, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.07477, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s094`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0739367, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0739272, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0739454, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.073948, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s095`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0719392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0719557, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0719558, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s096`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725905, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s097`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0718192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0718094, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0718278, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s098`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725836, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725503, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725845, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s100`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.074048, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0740366, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0740471, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0740508, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s103`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0708592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0708548, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s104`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0758392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.07586, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0758646, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0758681, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0758509, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s106`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0722167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0722177, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0722158, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s107`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0757592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0757509, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0757673, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s109`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0751436, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0751307, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0751393, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0751446, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s110`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0754305, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.075428, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0754338, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s111`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0709167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0708998, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s112`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0732367, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0732284, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0732358, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s113`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0730422, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0730109, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0730382, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s114`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0749767, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0749786, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0749798, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s115`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0745955, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0745956, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0745948, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s117`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0720592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0720531, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0720718, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s118`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0757192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.075736, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0757417, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.075741, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s119`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0713392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.07133, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s120`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0770567, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0770304, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0770558, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.077064, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s121`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0731392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0731384, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0731463, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s122`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0714767, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0714683, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0714798, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s123`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0729567, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0729597, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0729598, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0729687, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s125`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0750167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0750175, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0750268, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s126`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727494, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727678, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s127`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0736392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.073637, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0736633, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s128`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727677, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727993, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s129`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727067, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s130`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0746592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0746699, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0746638, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.074672, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s131`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727442, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727293, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727433, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s134`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0762967, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0762898, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s135`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0757078, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0757031, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0757033, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0757098, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s136`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727124, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727393, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s137`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0726467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0726323, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0726518, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s138`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0760492, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s139`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0714667, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0714499, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0714718, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s140`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0711355, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0711239, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0711278, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s141`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0730526, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0730382, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0730438, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s143`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0712592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0712634, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s144`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0740992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0740988, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0741073, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s145`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0748442, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0748372, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0748433, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0748478, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s146`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0763167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0763049, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0763198, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.076329, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s148`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0707792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0707779, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0707867, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s150`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0721192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0721142, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0721278, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s151`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0773792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s152`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0709992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s154`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0706867, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0706718, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0706913, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s155`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0720167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0720109, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0720261, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s156`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0764376, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0764053, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0764278, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s157`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0748567, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0748575, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0748598, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.074866, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s159`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0718355, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s161`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0706592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0706536, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s167`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0736467, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0736298, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0736478, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0736555, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s168`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0709992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.070989, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s169`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0728767, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0728699, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0728798, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s170`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0713567, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0713493, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s172`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0732792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0732778, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0732838, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s173`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0723755, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0723586, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0723753, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s174`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0710392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0710298, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0710588, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s175`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0749567, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0749559, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0749558, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s176`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725305, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725163, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725278, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s177`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0716767, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0716708, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0716838, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s179`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0742167, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0741934, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s180`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0731792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0731731, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0732027, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s181`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0737992, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0738034, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0738158, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.073822, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s183`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0750192, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.07501, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0750318, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.075038, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s184`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0727392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0727401, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0727531, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s185`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0737555, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0737545, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0737566, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s186`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0771592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0771505, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0771613, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0771668, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s187`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0763867, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0763702, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0763968, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.076401, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s190`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0769355, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0769274, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0769358, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s191`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0772792, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0772762, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0772786, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0772812, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 5, schematic Q3 model: Timestep too small; time = 0.0772641, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s194`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0732592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0732688, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0732793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.0732835, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s195`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0756592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0756778, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0756846, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.075686, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s196`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0708267, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0708094, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s197`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0748433, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0748385, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0748428, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 3, schematic Q3 model: Timestep too small; time = 0.074843, timestep = 1.25e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s198`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0731392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0731423, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0731473, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `full_slow100ms_ff_mm_m40_s200`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0774392, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0774314, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0774564, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s001`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s002`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s003`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s004`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s005`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s006`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s007`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s008`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s009`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `mm_off_slow100ms_ff_mm_m40_s010`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725592, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725756, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
- `plain_slow100ms_ff_m40`
    - attempt 0, schematic Q3 model: Timestep too small; time = 0.0725767, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 1, schematic Q3 model: Timestep too small; time = 0.0725709, timestep = 2.5e-17: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first
    - attempt 2, schematic Q3 model: Timestep too small; time = 0.0725793, timestep = 5e-18: trouble with xdut.xq3:npn13g2_nx_vbic-instance q.xdut.xq3.qnpn13g2; the VBIC temperature limiter received NaN first

## Coverage

| group | units | with a schematic-model result |
|---|---|---|
| mm-ctl | 22 | 22 |
| mm-ff | 400 | 400 |
| **all** | 422 | 422 |
Raw per-unit ngspice output is in `2026-12-28-mismatch-ff-m40-slow100ms/stdout.json.gz`, stderr in `2026-12-28-mismatch-ff-m40-slow100ms/stderr.json.gz`, the stderr of failed attempts in `2026-12-28-mismatch-ff-m40-slow100ms/stderr-failed.json.gz`, and the `klt sim` reports (deck hashes, job ids) in `reports.json.gz`; a job archived from an earlier record names it in its directory (`from/<record>/...`). Decks are regenerated from `run.py`. Output of other classifiable attempts, when there are any, is in `stdout-other-attempts.json.gz`.
