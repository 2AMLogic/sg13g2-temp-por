# `clock_gen`: oscillator and phase divider (issue #97)

The generator drives the switch gates of `ptat_ctat_core`. A five-stage ring
drives a divide-by-two (`chop`). Each rising `chop` edge advances the one-hot
sequence `p1 -> p2 -> p3`. The phase-counter revision for #135 is described
below. All measurements are schematic-level, no spec row is claimed and
mismatch was not sampled.

Regenerate `clock_gen.spice` from `clock_gen.sch` in `design/`. Add `--check`
to compare the export with the committed netlist.

```
klt netlist clock_gen.sch -o clock_gen.spice --block --pdk ihp-sg13g2 \
    --rcfile xschemrc --relative-paths
```

The schematic is written from a device list (every device drawn with its pins
labelled, no wires), so the netlist is one device per line in a fixed order.

## Topology

- **Oscillator.** Five capacitor-loaded inverters (PMOS 0.30/12, NMOS
  0.15/12, a 12.5 um square `cap_cmim` at every node, about 235 fF). The
  first stage's NMOS is 0.18 um wide: a ring started from the discharged rail
  rises through its symmetric metastable state, and the asymmetry is what
  breaks it. Three inverters (0.3/2, then 1/0.5, then 3/0.13) buffer the first
  node to `osc`; an inverter gives `oscb`. The long channels make the ring's
  edges slow (hundreds of ns), which is what keeps its crowbar current small
  and its period well resolved at a 20 ns step.
- **Divider: C2MOS latches only.** A latch is a clocked inverter of four
  devices (PMOS 0.6/1, NMOS 0.3/1). While transparent it inverts its
  input. During hold, the clock turns off one device in each stack and the
  MIM capacitor stores the output voltage. The divide-by-two uses 4.5 µm
  square capacitors (about 31 fF). The six phase masters and slaves use
  9 µm square capacitors. At the typical capacitor corner, the model gives
  81 µm² × 1.5 fF/µm² + 36 µm × 0.04 fF/µm ≈ 123 fF per plate pair.
  This is a schematic estimate before extraction. There is **no
  cross-coupled pair and no transmission gate anywhere**: a latch has one
  driven node, its state is a capacitor voltage, and the Newton iteration at a
  clock edge has one solution, not two basins to fall into. The two earlier
  cuts (`b55cb7b`, the Builder report on #88) both failed on regenerative
  latches. `chop` comes from a master-slave pair on `osc` with its output
  inverted back to its input: it toggles at every `osc` falling edge. The
  phases come from three master-slave pairs on `chop` (`chopb` from an
  inverter) that sample at the rising edge, wired as a one-hot ring counter:
  `d1 = q1 nor q2`, `d2 = q1`, `d3 = q2`. Every one of the eight states
  reaches the one-hot cycle within two clocks (`000 -> 100`; `110 -> 011 ->
  001`; `101 -> 010`; `111 -> 011`), so the counter needs no reset and the
  all-zero state it starts from is one of them.
- **Outputs.** `chop` through a 4/0.13 + 2/0.13 inverter (it drives the
  counter's six clock gates, `chopb` and the core's sixteen switch gates);
  each `pk` through two inverters (1/0.13, then 2/0.13 + 1/0.13) because the
  latch output inverts. 85 devices: 66 MOSFETs (10 ring, 8 buffer, 32 latch,
  4 NOR, 10 output, 2 `chopb`) and 19 MIM capacitors.

## Phase-counter hold capacitance (#135)

At the fast-MOS hot corners, the clocked-off stacks discharge the counter
nodes between writes. Increasing `XR1MC` through `XR3MC` and `XR1SC` through
`XR3SC` gives the same leakage current more stored charge to discharge over
a chop half. Doubling both plate dimensions quadruples their area. The six
capacitors add 364.5 µm² of nominal plate area and an estimated 0.55 pF
across the six nodes at the typical capacitor corner. Layout area and
parasitics have yet to be measured. The bench's 10 fF `cshunt` is additional
to each physical capacitor. The revised netlist SHA-256 is
`7d50aeb8b729d33fe0c411dfd72606c22ac9e0f279de3033f877a9c71edc8268`.

The [hold-node probes](../sim/clock-gen/records/2026-12-29-9um-hold-nodes.md)
ran on the 10 µs ramp at 1.20 V. At `ff`/125 °C the three held-high masters
lost a median 0.166–0.173 V over a 2.99 µs chop-high half. The held-high
slaves lost 0.409–0.410 V over a 2.98 µs chop-low half. None of the six
nodes crossed VDD/2 in its 33 measured hold halves. At `tt`/27 °C there
were zero crossings over 38 master and 37 slave halves per node.

| Fast ramp, `tt` / 27 °C / 1.20 V | Ring (kHz) | Dead time (ns) | Observed overlap (ns) | I_gen (µA) |
|---|---:|---:|---:|---:|
| [4.5 µm counter, original grid](../sim/clock-gen/records/2026-12-29-grid-99pt.md) | 380.78 | 3.98 | 0 | 1.106 |
| 9 µm counter, hold probe | 380.74 | 7.57 | 0 | 1.157 |

Both revised probes counted in the 200 µs steady window. The `tt` generator
exceeded the 1.0 µA budget by 0.157 µA. Both probes missed the 5 ns dead-time
limit, with 10.01 ns at `ff`. The probes resolve individual handovers in the
last 20 µs. Observed zero overlap in a probe does not bound overlap throughout
the earlier, more coarsely sampled portion.

## Hot-corner reruns of the revised counter

The [selected-point record](../sim/clock-gen/records/2026-12-29-9um-counter-points.md) covers
local 10 µs ramp and brown-out attempts. At `bcs`/125 °C/1.32 V, both
20 ns decks stopped at 17.52 µs with `Timestep too small` at `xdut.ro2`.

The 4.5 µm baseline reached the stop time on both waveforms and missed the
overlap and dead-time limits. With the 9 µm counter, the 17.51547 µs stop
depends on the matrix solver. A 25 µs probe reproduces it with SPARSE 1.3.
Changing only the solver to KLU carries the falling `ro2` edge through VDD/2
at 17.73019 µs and the following rising edge through VDD/2 at 19.06092 µs.
Recompiling the same PDK model sources also moves the SPARSE abort, to
82.88537 µs. The deck pair, raw ring-node traces and full-length reruns are
in the [solver and hot-corner record](../sim/clock-gen/records/2026-12-30-9um-hot-rerun.md).

At `ff`/125 °C/1.20 V the full-window fast ramp reached 310 µs. The phases counted.
The maximum sample gap was 0.500 ns over the 200 µs window.
Worst overlap was 0.000 ns (limit 1 ns) and dead time
was 10.027 ns (limit 5 ns).

At `bcs`/125 °C/1.32 V the full-window fast ramp reached 311 µs.
All 39 measured handovers resolved in the 200 µs steady window, at a
maximum sample gap of 0.500 ns. The phases counted, with 0.000 ns overlap
and a 7.879 ns dead-time miss. The 20 ns KLU control also counted, with
7.860 ns dead time. Brown-out timing at this point remains unverified.

The standard fast ramps at `ff`/125 °C and 1.20 and 1.32 V, and at
`bcs`/125 °C/1.20 V, reached their stops and counted in order. Each showed
0.000 ns observed overlap. Dead times of 10.012, 8.415 and 9.337 ns missed
the 5 ns limit. These decks sample only the last 20 µs of each steady window
at 0.5 ns spacing.

At `ff`/125 °C/1.08 V the earlier fast ramp counted to its 309 µs stop.
The follow-up brown-out reached 715.6 µs and counted before the dip and after
recovery. Observed overlap was zero in both windows. Dead time was 12.648 ns
before the dip and 12.612 ns after recovery, both above the 5 ns limit.

The 99-point reruns on both supply waveforms remain outstanding. The previous
84/99 fast-ramp and 77/99 brown-out counting results apply to the 4.5 µm counter.

## What the 9 µm choice costs

The larger capacitors are a first choice, not a sized end point. The same latch
drive now slews about four times the capacitance at each handover. In the fast
ramp at `tt`/27 °C, dead time went from 3.98 ns (inside the 5 ns limit) to
7.57 ns (outside it), and `I_gen` from 1.106 to 1.157 µA against a 1.0 µA
budget that was already missed. Neither a smaller capacitor nor a stronger
latch has been simulated. The intended next step is to sweep the capacitor
side between 4.5 and 9 µm for the smallest one that holds at `ff`/`bcs`
125 °C, and to size up the latch drive if that still misses the dead-time
limit. Until then the revision trades a hot-corner overlap failure for a
dead-time miss.

The sweep has not been run, so no smaller size is ruled out. Two later fleet
submissions each launched one 25-deck brown-out grid job and no `fast10us`
job ([first](../sim/clock-gen/records/2026-12-30-9um-grid-launch.md),
[second](../sim/clock-gen/records/2026-12-30-9um-brownout-second-launch.md)).
Eight whole-window hot-point decks were
[also launched](../sim/clock-gen/records/2026-12-30-9um-fullwindow-launch.md);
their results are not collected here.

## Brown-out results on the 9 µm counter

Three jobs graded 53 distinct points of the 99:
[first grid job](../sim/clock-gen/records/2026-12-30-9um-brownout-job1.md) (25),
[second grid job](../sim/clock-gen/records/2026-12-30-9um-brownout-job2.md) (25)
and the three
[`bcs`/125 °C points](../sim/clock-gen/records/2026-12-30-9um-brownout-bcs125.md).
Of the 53, 52 reached their stop time and 47 met the counting conditions. No
overlap was observed at any finished point. All 52 missed the 5 ns dead-time
limit (5.41 to 11.76 ns). At `ff`/125 °C, overlap went from 3.39 µs (1.20 V)
and 5.16 µs (1.32 V) on the 4.5 µm counter to none observed, with 10.01 and
8.42 ns dead time.

The six counting non-passes are:

- `sf`/125 °C/1.20 V and `fs`/125 °C/1.08 and 1.20 V: the `p3` to `p1`
  handover did not resolve in the fine-sampled window.
- `res_wcs`/125 °C/1.08 and 1.20 V: the fine-sampled window did not resolve all
  three handovers.
- `bcs`/125 °C/1.32 V: the run aborted at 17.52 µs (`Timestep too small`,
  `xdut.ro2`, the solver-dependent stop described above), so brown-out at that
  point is still unverified.

The other 46 brown-out points, including `ff`/125 °C/1.08 V (run separately
above), have no grade from these jobs.

Against [the 4.5 µm grid](../sim/clock-gen/records/2026-12-29-grid-99pt.md), on
the 53 points graded on both, counting went from 41 to 47 and no previous pass
was lost. Of the 49 that finished on both, overlap misses went from 4 to 0 and
dead-time misses from 10 to 49. These figures are the combined comparison at
the end of the second grid job's record. It covers more points than, and
replaces, the 28-point
[comparison correction](../sim/clock-gen/records/2026-12-30-9um-comparison-correction.md),
which still supersedes the full-grid totals printed in the first grid job's
and `bcs` records.

## Start-up of the original generator

The ring has a DC operating point (with the unequal first stage its five node
voltages need not be equal), and at every supply from 0.30 to 1.32 V that
point is unstable: it carries a growing oscillation, so the ring cannot rest
there (the circuit argument and its numbers are under "The rest state of the
ring" below). On the 10 us ramp the first full oscillator period ends about
1 us after the rail is reached. The divider latches are dynamic, so they hold
no state to start from: `chop` toggles from its first clock and the counter
leaves its all-zero state on the first chop rising edge.

## Original generator measurements

The following solver, current, grid and loaded-core results were measured on
the original generator, SHA-256
`8090f9d106c6af738022a75f96004f247552805959f301750989267a535fae56`.
The real-versus-ideal PTAT/CTAT comparison applies to that netlist. The original
circuit used a 4.5 µm square capacitor on all eight latches.

### Why the original cut simulated

- **No regenerative element.** A cross-coupled latch at a clock edge has two
  consistent solutions for almost the same capacitor voltages, and at a step
  much longer than its transition the Newton iteration lands in either.
- **Hold capacitors.** 30 fF at every latch output makes the state a
  capacitor voltage that a 20 ns step cannot flip: the devices drive about
  3 to 10 uA, so the node moves about 0.2 to 0.7 V per step at most, and the
  solver has to follow it.
- **Solver.** The deck needs first-order Gear (`method=gear maxord=1`), 10 fF
  of `cshunt` and `abstol=1e-9`. The stack mid-nodes of a C2MOS latch (the
  node between its two series devices) are near-floating while the latch is
  opaque, and ngspice-47's second-order Gear and trapezoidal both abort on
  them with "timestep too small" at a ring, buffer or latch node, in the
  quiet ramp as well as while the clock runs, at every other setting tried
  (see the original feasibility record). The `cshunt` stands in for those
  nodes' junction and overlap capacitance and costs about 5 % of frequency
  (the ring alone runs at 397.9 kHz without it). The bench states the solver
  and the step scheme before the run.

### Original current

Measured in the bench at 1.20 V and 27 C over the 1 ms window (fast ramp):
the whole bench draws 1.16 uA (`fast10us_max`) and 1.15 uA (`fast10us_half`);
the four load inverters take 0.05 uA of that, so the loaded generator draws
**1.11 and 1.10 uA**, gate charge of the core's switch inputs included. The
ring is most of it: five 235 fF nodes charged to 1.2 V at 380 kHz is
0.54 uA, and the rest is crowbar current in the slow edges and the output
drivers. The 1.0 uA budget of `ptat_ctat_core-note.md` is for the oscillator
and divider alone; this cut is **over it by about 0.1 uA** before the core
load's own current. The first places to look are three stages with larger
capacitors, and a weaker `chop` driver.

### Original 100 ms ramp

With a 200 ns maximum step the slow ramp aborts with `Timestep too small`
between 29 and 39 ms, where VDD is 0.35 to 0.47 V and the ring first
starts: the loaded rerun of the feasibility record at 35.6 ms
(`xdut.ob1`), and on the fleet at 31.8 ms (`xdut.osc`), 32.4 ms
(`xdut.ob0`), 30.3 ms (`xdut.oscb`, with 1 GOhm of `rshunt`) and 56.4 ms
(`xdut.oscb`, with 100 fF of `cshunt`). Each time the last samples show
the buffer or the divider taking its first transitions at that supply,
where the devices draw tens of nA: the whole generator toggles
rail to rail at 0.35 V, slowly. No quiet stretch of ramp before the ring
runs ever failed. Tried on the fleet, none of it helps: `rshunt=1e10`,
`reltol=1e-2 vntol=1e-4 abstol=1e-8`, `reltol=1e-4`, `cshunt=1e-13`,
`lvltim=1`, high-Vth (`sg13_hv`, 0.45 um) inverters for `osc` and `oscb`,
100 fF at every buffer node, both together, and 0.5 um low-Vth buffer
devices; every one aborts between 30.3 and 39.2 ms. A finer maximum step
is what passes: 20 ns, 100 ns and 50 ns all reach 40 ms. The 20 ns run
took 1713 s for 1.8 M points on a c6i.4xlarge, which is not affordable
over the whole ramp, so the campaign runs the slow ramp at a 100 ns
maximum step (`max`) and 50 ns (`half`); the fast ramp and the brownout
stay at 20 ns and 10 ns. These are unrecorded probes, named here only to
save the next reader the round trips; the record is `sim/clock-gen/records/`.

#### Solver variants on the 100 ns ramp (issue #90)

The record is `sim/clock-gen/records/2026-12-29-tt-slow-ramp-solver-variants.md`
(`sim/clock-gen/slowramp.py`). Nine decks at `tt`, 27 C, 1.20 V, 100 ns maximum
step, each changing only the `.options` line, each variant also running the
grid's `fast10us_max_tt_27_120` as a control against the baseline.

- The baseline, `gmin=1e-9` and `lvltim=1` abort at 42.49 ms to the digit, so
  neither setting changes the integration here. `itl4=500` (39.91 ms) and the
  loose tolerances (41.93 ms) stop earlier; `trtol=3` gets to 50.63 ms, as far
  as the 50 ns step did.
- Tighter tolerances (`reltol=1e-4 vntol=1e-7 abstol=1e-11`) and `cshunt=1e-13`
  pass the region every other run dies in and were still integrating, at 53.3
  and 77.4 ms, when the 3300 s per-deck timeout killed them, with no waveform.
  The tighter tolerances stay within the declared ones on the control
  (f -0.9 %, I -1.9 %); `cshunt=1e-13` moves it (f -36 %). A longer per-deck
  budget for the tighter tolerances is the next thing to try.
- The probe's waveform ends with the clocks having run since 21.8 ms
  (VDD 0.26 V) and toggling normally, a ring edge in flight and the step cut
  to 0.2 ns: the abort is the solver failing to carry one ring edge at that
  supply.
- Nothing completed. All 99 `slow100ms` points stay not run.

### A longer budget for the tighter tolerances (issue #84)

The record is `sim/clock-gen/records/2026-12-29-tt-slow-ramp-long-budget.md`:
the same tighter tolerances, run as one corner on a shared worker with 9000 s
of wall time. It **did not complete**: killed at the budget with its last
progress line at 68.8 of 101.1 ms (VDD 0.825 V), no `Timestep too small`
reported, and no waveform. The rate had fallen to about 2 ms of ramp per
1000 s, so the rest would take hours (an extrapolation). A fleet deck gets
3300 s, so all 99 `slow100ms` points stay not run.

### Three supply waveforms at tt (issue #88)

The record is `sim/clock-gen/records/2026-12-28-tt-three-waveforms.md`
(`sim/clock-gen/run.py`, run through `klt sim` on the fleet, m6i.4xlarge,
ngspice-47, IHP-Open-PDK 0.3.0). It is a **failure record**: 2 of 6 units
reach their stop time, and both miss the current budget.

- **10 us ramp (`fast10us`), the only waveform that completes.** At 20 ns
  and 10 ns maximum steps the clocks first count 21.2 us from 0 s, 11.2 us
  after the rail; from there every chop period counts to the end. 381.19
  and 379.18 kHz (halving the step moves f by -0.53 %), 1.109 and 1.099 uA
  for the loaded generator (-0.95 %), **over the 1.0 uA budget by 109 and
  99 nA: a miss**.
- **Handover timing at VDD/2** (0.5 ns and 0.25 ns ticks over the last
  10 us, samples 0.25 and 0.11 ns apart at the handovers): each run sampled
  two handovers. Across those observations the worst overlap was zero
  and the **worst dead time was 3.98 ns at 20 ns against 3.62 ns at 10 ns**.
  That is inside the first cut's 5 ns candidate but the two steps disagree
  by 0.36 ns, more than the declared 0.2 ns tolerance: the dead time is
  real, its second digit is not resolved. The new phase rises only after
  the old one is below VDD/2: the slave latches turn on more slowly than
  they turn off, or the output drivers' rise lags their fall. These samples
  leave the third transition unassessed. Subsequent decks sample the last
  20 us and the grader requires all three transitions in each steady window.
  It also reports, as a miss, any longer violation the samples of the rest
  of a window show, and counts a window as inside the limits only if all of
  it is sampled at the tick. The current decks tick only the last 20 us, so
  a unit with no miss is reported as not shown within the timing limits.
- **100 ms ramp (`slow100ms`).** At a 100 ns maximum step the transient
  aborts at 42.49 ms (`xdut.ro2`), at 50 ns at 50.80 ms (`xdut.oscb`),
  `Timestep too small` both times, past the region where the 200 ns runs
  died and still short of the rail. Nothing is measured: no startup time,
  no frequency, no current.
- **Brown-out.** Both decks were killed at the 3300 s deck timeout: the
  20 ns run had reached 541 us and the 10 ns run 421 us of the 1518 us
  stop time, with no waveform returned. **These timeouts do not locate a
  circuit or solver problem at the dip.** In the archived decks the pre-dip
  sampling pulse train, meant to cover 10 us from 300 us, had no pulse count
  and kept forcing sub-ns steps through the dip and the recovery. `run.py`
  now ends each train at its window; the rerun is recorded under
  `2026-12-29-tt-two-steps` (next section).
- **Negative control.** With the first ring stage made like the other four
  (`nostartup_fast10us_max`, netlist `d5eea93b...`), the transient aborts
  at 186 us (`xdut.ro2`). The record had no waveform to grade, so `run.py`
  graded it `inconclusive`. The rest-state record below reads the same run's
  waveform: the clocks **ran** from 21.4 us to the abort, so the control does
  not disable the startup path, and its abort is a solver event in a running
  ring, not a stuck state.
- **What is shown about startup.** The asymmetric generator started and
  counted on the 10 us ramp, at `tt`, 27 C, in both runs. The rest-state
  analysis under "The rest state of the ring" below closes the stuck-state
  question for the ring; the counter's eight states all reach the one-hot
  cycle within two clocks (above), which the brown-out rerun exercises.

### Both steps rerun with the bounded tick (issue #88)

The record is `sim/clock-gen/records/2026-12-29-tt-two-steps.md`: `fast10us`
and `brownout` at 20 ns and 10 ns through `klt sim`'s local backend on a
dispatch worker. The batch fleet refused the campaign for 90 minutes
(`batch_concurrency_cap`, then `batch_no_capacity` at the shared vCPU
budget; job `klt-sim-d6257f8cb6e4` never launched), and this worker runs the
PDK's OSDI models: its fast-ramp numbers reproduce the archived fleet run's,
381.14 against 381.19 kHz and 1.108 against 1.109 uA.

- **All four units pass.** Each reaches its stop time and every chop period
  of every steady window counts by two in phase order, and each window
  resolves all three transitions. The brown-out decks took 1631 s and
  2317 s here, inside the 3300 s deck timeout that killed the unbounded-tick
  decks.
- **The two steps agree.** Halving the step moves f_osc by -0.52 % and I_gen
  by -0.90 % (fast ramp) and -0.92 % (brown-out), inside the declared 1 %
  and 2 %. With all three transitions resolved in both units, the worst
  overlap is 0.000 ns at both steps and the worst dead time is 3.985 against
  3.978 ns on the fast ramp, 3.976 against 3.977 ns before the dip and 3.971
  against 3.979 ns after it: deltas of 0.007, 0.001 and 0.008 ns, inside the
  declared 0.2 ns. The earlier 3.98 against 3.62 ns was two different
  transitions: at both steps p3 -> p1 takes 3.98 ns, p1 -> p2 3.62 ns and
  p2 -> p3 2.46 ns.
- **Brown-out.** Startup is 11.23 us after the rail at both steps. The dip
  to 0.30 V leaves one phase high at the bottom (p2 at `max`, p1 at `half`,
  at the 0.30 V rail; the other two at 0 V) and two chop rises occur while
  VDD is away. After the return one (`half`) or two (`max`) chop periods fail
  a counting condition, one of them with no phase or several high at `max`;
  then p1 -> p2 -> p3 resumes and every period counts to the end. Recovery,
  to the first chop rise that begins sustained counting, is 11.25 us at `max`
  and 10.28 us at `half` after VDD is back.
- **The current miss stands:** 1.108 and 1.098 uA against the 1.0 uA budget
  on both waveforms.
- **100 ms ramp.** Not rerun: the solver variants above still do not complete
  it. It stays a failure.

## The rest state of the ring (issue #88)

The record is `sim/clock-gen/records/2026-12-29-tt-rest-state.md`
(`sim/clock-gen/stuck.py`: ngspice-47, IHP-Open-PDK 0.3.0, `tt`, 27 C, the
bench's `.options`, schematic level, no mismatch sampled). Each deck is built
from `design/clock_gen.spice`'s own device lines. It answers the question
the negative control could not: can the oscillator stay stuck?

- **Every stage drives the next one across its transition band.** At 1.20 V
  the asymmetric first stage has its unity-gain inputs at 0.377 and 0.529 V
  and swings 1.119 to 0.087 V; a symmetric stage has them at 0.393 and
  0.546 V and swings 1.115 to 0.088 V. Every adjacent pair of stages has
  both noise margins positive: 0.57 to 0.59 V high and 0.29 to 0.31 V low at
  1.20 V, about the same at 1.08 and 1.32 V, and 0.21 and 0.03 V at the
  0.30 V bottom of the brown-out. Now take any DC point of the ring and any
  node in it. If that node were above its stage's V_IH, the stage's output
  would be below the next stage's V_IL; that stage's output would be above
  the next V_IH, and so on round the ring; five stages later the first node
  would be below its V_IL, against the assumption. The same chain runs from
  a node below V_IL. So at every rest point each node lies inside its own
  stage's band, where the stage's gain magnitude exceeds one: 119 for the
  asymmetric stage and 129 for the others at 1.20 V, 14 at 0.30 V.
- **The rest point is unstable at every supply measured.** With the loop
  closed at DC through a 0 V source, `.op` finds the ring's rest point
  (0.466 V at the node the first stage reads, 0.479 V at the other four, at
  1.20 V), and the loop gain around it makes two clockwise encirclements of
  +1 on its Nyquist plot at every supply from 0.30 to 1.32 V: one unstable
  pole pair, and nowhere a stable rest state. The loop gain where the plot
  passes +1 is 1.1e10 at 1.20 V and 2.2e5 at 0.30 V; the crossing moves
  from 0.28 kHz at 0.30 V to 7.4 kHz at 1.32 V. At the brown-out bottom the
  rest point is unstable too, with a loop gain 50 000 times smaller and a
  crossing 20 times slower; what the clocks do in the 100 us dip is a
  transient question, answered by the brown-out record.
- **The designed asymmetry is not what starts the ring.** The control's
  symmetric ring has the same unstable rest point (loop gain 1.2e10 at
  1.20 V), and its transient shows it: `nostartup_fast10us_max` counts
  p1 -> p2 -> p3 at 376.6 kHz from 21.4 us, 0.1 us after the design's ring,
  through 30 chop periods to the abort. The asymmetry moves the rest point
  (0.466 against 0.479 V) and nothing else that has been measured. What
  breaks the ring's symmetry in simulation is the buffer on `ro1` and the
  solver's own noise; on silicon, mismatch and thermal noise do the same,
  and on an unstable rest point any of them is enough.
- **The divider.** The counter's next state is (q1 NOR q2, q1, q2):
  `000 -> 100`, `110 -> 011 -> 001`, `101 -> 010`, `111 -> 011`, and the
  one-hot states cycle. Whatever binary state a brown-out leaves, none high
  or two or three high included, the one-hot cycle resumes within two chop
  periods. The latches are dynamic: within a chop period after the clocks
  return, every master has been rewritten by its active inverter from the
  slaves' levels through the NOR, and every slave from its master, so analog
  levels left by the dip resolve to logic levels before the count is read.
  The brown-out record reads the phases at the bottom of the dip and the
  periods after the return.

### The 99-point grid and the core on the real clocks (issue #90)

The [grid record](../sim/clock-gen/records/2026-12-29-grid-99pt.md) covers 11
corners x -40/27/125 C x 1.08/1.20/1.32 V at a maximum step of 20 ns.
The [loaded-core record](../sim/temp-core/records/2026-12-29-tt-real-clock-fleet.md)
compares the real and ideal clocks at the typical point, on the fleet's own
waveforms (job `klt-sim-9333c5551bb7`, recovered from the campaign's output
directory and verified against the digests the collecting runner recorded); the
[local repeat](../sim/temp-core/records/2026-12-29-tt-real-clock-local.md) of the
same six decks gives the same averages to the microvolt.

| | `fast10us` | `brownout` |
|---|---|---|
| points meeting the counting conditions | 84 of 99 | 77 of 99 |
| deck did not finish (`Timestep too small`) | 2 | 5 |
| phase errors (`ff`/`bcs`, 125 C) | 5 | 5 |
| counting non-passes with only unresolved handovers in the counting checks | 8 | 12 |
| of those, points with observed dead time above 5 ns | 6 | 8 |
| points with a timing-limit miss | 18 | 18 |

- Where it runs, `f_chop` spans 102 to 323 kHz.
- At `ff` and `bcs`, 125 C (1.20 and 1.32 V, and `bcs` 1.08 V) the phases
  overlap for microseconds and the current rises to about 30 uA. This is a
  circuit failure at those points: the [overlap record](../sim/clock-gen/records/2026-12-29-ff125-phase-overlap.md)
  shows the one-hot counter's dynamic C2MOS latches losing their held state
  (below).
- The 20 us fine-sampled window misses some handovers at slow points. The
  samples still show dead-time violations in six of those fast-ramp points
  and eight of those brown-out points. At `fs`, 125 C, 1.08 V, the observed
  dead time is 7.81 ns on the fast ramp and 7.89 ns on brown-out.
- At 27 C, 1.20 V the current is over the 1.0 uA budget at 9 of 11 corners on
  `fast10us` (0.85 to 1.52 uA).
- The 100 ms ramp was not run over the grid (it aborts at `tt`).
- At `tt`, 27 C, 1.20 V, the default-model fleet run measured real minus
  frequency-matched ideal differences of -0.212 mV on PTAT and -0.004 mV
  on CTAT. Both are within the predeclared ±1 mV tolerance. Each average
  covers eight whole cancellation sequences. The reducer verified 51 chop
  rises on the real clock and 49 on the matched clock through 1.01 ms, on
  the fleet's waveforms and again on the local repeat.
- The frequencies lie inside the 100 to 400 kHz chop range. On the current
  core netlist (`e084f255`) ideal clocks at 100 and 400 kHz move the PTAT error
  by -0.21 to +0.44 K against 200 kHz, `tt`, 1.20 V, -40/27/125 C
  ([record](../sim/temp-core/records/2026-12-29-tt-chop-sweep-resized.md),
  issue #84). These shifts are **unverified**: the fleet values behind them
  have no evidence tying each transcript to its deck (see the record's
  correction). The grid record's note on the #89 sweep predates it.

### The phase overlap at 125 C (issue #90)

The record is `sim/clock-gen/records/2026-12-29-ff125-phase-overlap.md`
(`sim/clock-gen/overlap.py`). It re-reads the five grid waveforms the fleet
returned, each checked against a recorded digest, and runs the same bench at
`ff`, 125 C, 1.20 V and at `tt`, 27 C, 1.20 V with the counter's masters,
slaves and C2MOS stack mid-nodes saved.

- **Every hold node loses its state in every hold half at `ff`, 125 C.** Held
  high, `r1m`, `r2m`, `r3m` fall 0.54 to 0.70 V across the 3 us chop-high half
  and cross VDD/2 in 17 of 17, 33 of 33 and 16 of 16 halves; the slaves fall
  0.57 to 0.65 V across the chop-low half and cross in 33 of 33 each. At `tt`
  the same nodes move 0.08 to 0.19 V and never cross.
- **The droop is a step and then a steady fall.** The step at the chop edge
  (charge shared with the stack's mid-node) is 0.05 to 0.09 V at both points;
  the steady fall is 0.16 V/us at `ff`, 125 C against 0.01 V/us at `tt`, that
  is 7 to 10 nA against 0.3 to 0.5 nA on about 45 fF. The corners say which
  devices leak: the failures are the fast-MOS corners (`ff`, and `bcs`, whose
  MOS sections are `mos_ff`) at 125 C; `ss`/`wcs` at 125 C and `ff` at 27 C
  pass, and `fs` at 125 C only misses dead time.
- A transparent slave follows its drooping master and snaps at its trip point,
  so the next phase rises early and the old one falls late; two phases are
  high for most of the period, three at the handover, and the current is the
  stacks' crowbar current (30.8 uA against 1.1 uA at `tt`).
- It is in the circuit: `chopb` is clean, the drooping nodes are the counter's
  own, the samples are 0.005 to 0.25 ns apart, and a local run of the probe
  reproduced the grid's fleet run point for point.
- `ff`, 125 C, 1.08 V still did not finish (`Timestep too small`, `xdut.ob1`);
  that abort is not diagnosed.

Those five overlapping points on each waveform and the unfinished
`ff`/125 °C/1.08 V runs are the baseline for #135.

## Known limits

- Schematic level only: no mismatch and no layout parasitics. The corner,
  temperature and supply spread is in the grid record above; the step was not
  halved off `tt`, and the rest-state analysis is at `tt`, 27 C only.
- On the original netlist, the 4.5 µm hold capacitors lost their state
  within one chop half at `ff` and `bcs`, 125 °C. The revised counter
  still relies on dynamic storage. Its hold margin depends on leakage,
  capacitance and chop period, including the bench’s 10 fF shunt.
- The 100 ms supply ramp has not completed at any point, at either step or
  with any of the solver variants above or with the longer budget. It is a
  failure, not a measurement.
- `chop` changes at `osc` falling edges and the phases at `chop` rising
  edges, a few ns after the crossing; the core's ideal clocks change all four
  at one instant.
