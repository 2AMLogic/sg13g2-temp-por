# Temperature-core startup with a limited mirror copy

The candidate restores the temperature dependence of the core amplifier bias. At
`tt`, the 27 °C / 1.20 V trim gives **−0.31 K and −0.98 K** at 125 °C and 1.08 / 1.20 V.
All three cold slow ramps finished active at −40 °C / 1.08 V.
The other 78 slow points await fleet execution.
The transient measurements use schematic models, ideal clocks and a single
ideal PTAT gain trim. Row 5's ±3 K target remains proposed.

## Circuit and baseline

| Core | SHA-256 of exported netlist |
|---|---|
| Direct mirror copy before #143 | `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba` |
| Reference-biased tail on `main` at `a72b1d6` | `72b18554576faf35932486cfed5ba02c08f49f1ff87428dad63481b326d23733` |
| Limited mirror copy | `877737e56e0fafd302539ae66a0e83898418d09913ae39a4874af72e5e6170a0` |

The original `full_slow100ms_tt_m40_108` ended at 5.922 µA through Q1,
V(a) − V(b) = −173.09 mV and `pt` = 1.070 V. The earlier DC sweep found a
stable crossing near `vg` = 0.305 V. Low `vg` increased the mirror-derived
tail current until the amplifier input pair lost drain-source headroom. The
startup detector sensed current and stayed off. The transient's entry into
that state during the ramp remains unverified. The pre-fix values come from
the [buffer-resize record](2026-12-29-buffer-resize.md), which lacks a runner
stdout hash and a deck digest in that transcript's title. The operating points
and the subsequent reference-biased design are in the
[#143 record](2026-12-29-slow-ramp-lockup.md).

The following reruns use the frozen direct-copy netlist and the original
failing unit. Attempt 0 uses the original solver settings. Attempt 6
uses the same settings as the candidate's completed cold slow ramps. Its
bench and model inputs match the candidate deck outside the core subcircuit.
Both retain reference self-heating. Their digest-bound inputs and output
are under `original/` in the archive.

| Attempt | Mean absolute Q1 emitter current (µA) | a − b (mV) | pt (V) | End state |
|---|---|---|---|---|
| 0 | 5.922 | −173.09 | 1.0703 | inactive |
| 6 | 5.931 | −172.93 | 1.0702 | inactive |

MPC again copies half the branch current. Its drain now feeds the
diode-connected MND through RLIM, a 300 × 0.5 µm SG13G2 `rhigh` resistor.
At ordinary bias the resistor leaves MPC enough drain-source voltage to copy
the PTAT current. As `vg` falls, the larger resistor drop moves MPC's drain
toward VDD, bounding the current available to MND and the amplifier tail.
A zero-volt ammeter in series with RLIM measured 0.683 µA
at the old lock-up voltage (`vg` forced to 0.300 V). MPC's source was at
1.08 V and its drain at 1.0744 V, leaving 5.64 mV across MPC.
The loop drove +31.93 µA into the gate at that voltage.
Near the intended point (`vg` forced to 0.690 V), MPC had 0.513 V
of drain-source headroom and the copy carried 0.263 µA. These
are diagnostic DC measurements at `tt`, −40 °C and 1.08 V.

## Signed PTAT error

For each core, error in kelvin is
`300.15 × PTAT(T,V) / PTAT(27 °C,1.20 V) − (T + 273.15)`.
All entries below use the final four whole cancellation sequences of
`full_fast10us`, solver 0, with reference self-heating enabled.

| Core | T (°C) | VDD (V) | PTAT (V) | a − b (mV) | Error (K) | Supply current (µA) |
|---|---|---|---|---|---|---|
| Reference-biased | 27 | 1.20 | 0.612581 | −1.066 | +0.00 | 10.725 |
| Reference-biased | 125 | 1.08 | 0.805527 | −0.933 | −3.46 | 11.384 |
| Reference-biased | 125 | 1.20 | 0.804974 | −0.853 | −3.73 | 11.494 |
| Limited copy | 27 | 1.20 | 0.611559 | −0.976 | +0.00 | 10.996 |
| Limited copy | 125 | 1.08 | 0.810597 | −1.393 | −0.31 | 11.942 |
| Limited copy | 125 | 1.20 | 0.809246 | −1.233 | −0.98 | 12.039 |

The baseline and candidate used the same bench, PDK and runner for the
trim and hot points. The baseline came from the netlist at `a72b1d6`. Its three
archived #143 decks also match the rerun decks byte for byte after
the title. Supply current includes the reference, core and output buffers.

## Startup and recovery

The slow stimulus has a 100 ms ramp to 1.20 V, scaled with the final
rail (90 ms to 1.08 V), followed by a 2 ms hold. The clock inputs stay
static through the slow ramp. For each waveform, a completed final window
is active when mean |I_E(Q1)| ≥ 0.2 µA and |mean(V(a) − V(b))| ≤ 5 mV.

| Corner | Waveform at −40 °C, 1.08 V | Attempt | I_E(Q1) (µA) | a − b (mV) | pt (V) | End state |
|---|---|---|---|---|---|---|
| tt | slow100ms | 6 | 0.412 | −1.001 | 0.47775 | active |
| tt | fast10us | 0 | 0.411 | −0.893 | 0.47679 | active |
| tt | brownout | 5 | 0.411 | −0.972 | 0.47772 | active |
| ss | slow100ms | 6 | 0.412 | −1.029 | 0.47817 | active |
| ss | fast10us | 0 | 0.411 | −0.920 | 0.47726 | active |
| ss | brownout | 0 | 0.411 | −0.916 | 0.47719 | active |
| ff | slow100ms | 6 | 0.411 | −0.940 | 0.47720 | active |
| ff | fast10us | 0 | 0.410 | −0.838 | 0.47634 | active |
| ff | brownout | 5 | 0.411 | −0.912 | 0.47714 | active |

[All 81 slow units, the six cold fast and brown-out checks, and the trim
and hot points](2026-12-31-limited-tail/transients.csv) include the requested
model, solver options and maximum step per unit. Blank measurement cells
indicate that no final-window measurement was available.

Attempt 0 used 1 fF of global shunt capacitance per node and a 500 ns
maximum step on the fast and brown-out waveforms. The `tt` and `ff`
brown-outs stopped on attempt 0 and finished on attempt 5, with 100 fF
and the same step cap.

On the candidate, slow-ramp attempt 5 stopped in the reference VBIC model
at 83.35 ms (`tt`), 83.77 ms (`ss`) and 72.57 ms (`ff`), before the
clocks started. Attempt 6 keeps its 100 fF shunt and self-heating,
uses first-order Gear (backward Euler), and reduces the maximum
step from 20 µs to 1 µs. All three reached 92 ms. An additional 10 fF
backward-Euler trial reached the final window at `ss` (0.411 µA,
−0.946 mV), but stopped during the clocked hold at `tt` and `ff`.
The reported results are conditional on these solver aids. Each
unlaunched row lists the settings in the submitted deck.

## Equilibria with the mirror gate forced

The original 5 mV `vg` sweep drives the mirror gate with a DC source. A
positive-to-negative crossing of its current marks a stable equilibrium.
For each completed sweep, the table interpolates the zero of current and
the loop residual between the adjacent voltage samples. Each sweep reached
1.08 V from 0 V in 217 samples. The DC model disables self-heating on the
reference HBTs (`selft=0`), with static clocks.

| Corner at −40 °C, 1.08 V | Crossings | Stability | vg (V) | a − b (mV) |
|---|---|---|---|---|
| tt | 1 | stable | 0.69146 | −0.670 |
| ss | 1 | stable | 0.64436 | −0.768 |
| ff | 1 | stable | 0.73972 | −0.731 |

The [DC sweep inventory](2026-12-31-limited-tail/dc.csv) lists all 81 candidate points.

## Fleet coverage and replay

Both grid requests returned `batch_launch_credentials` while uploading their
inputs. The configured AWS profile `batch-runner-submit` was unavailable.
The retry of the slow grid with the new solver hit the same error.
Only the named probes have solver results. The other 78 slow transients
and 78 DC sweeps were never launched. Their absence leaves full PVT
startup unverified.

The [campaign archive](2026-12-31-limited-tail/campaign.tar.gz) contains the
requests, decks, raw ngspice streams and klt reports for the named probes.
It also contains the fleet requests and launcher errors. Additional numerical
trials are listed in `trials/index.csv` with their exact decks and runner output.
`models.json` identifies the netlists, PDK commit, compiler and OSDI module
hashes. The named probes used the same runner revision as the #143 archive,
klt `0.10.16.dev285+gf591fef18ab6`, and ngspice 47. Each accepted transient
has a passing runner entry, matching deck and stdout SHA-256 hashes, a
matching digest-bearing circuit title and a complete final window. The DC
checks also verify every sweep step.

To regrade the archived transients at this revision, extract the archive and
pass its `probes/` directory to `record.collect` with the campaign's verifier.

```sh
PYTHONPATH=sim/temp-core python3 - /path/to/probes <<'PY'
from pathlib import Path
import sys
import lockup, record, remaining
values, _ = record.collect(Path(sys.argv[1]), lockup.units(), remaining.verify)
for u, v in values.items():
    if "iq1" in v:
        print(u.uid, v["attempt"], v["iq1"], v["ab"], record.active(v))
PY
```

To run the slow grid on a provisioned fleet worker, use
`python3 sim/temp-core/lockup.py submit OUT 6 '^full_slow100ms_'`.
The request under `fleet/dc/` in the archive submits the 81 candidate-only DC
sweeps through `klt sim request.json --backend batch --wait-for-capacity 600`.
