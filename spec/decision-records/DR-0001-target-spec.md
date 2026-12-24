# DR-0001: Target specification — rail, junction devices, architecture, and the evidence behind each bound

- **Status**: PARTIALLY RATIFIED — row 1 (supply, as a design input) and the
  §1, §3, §4, §5 conditions of the target spec are ratified, excluding any
  pass/fail limit taken from a proposed row; the junction-device selection
  (§3) and rows 2–8 stay **proposed**
  (operator ruling on PR #7, 2026-12-16: partial ratification). Set in this
  pull request's head before review was requested, per `CLAUDE.md`. The ratification act is the EE and market
  review recorded on that head, the operator's ratification, and the merge
  commit; this line states the status that merges with them.
- **Date**: 2026-12-15
- **Decided by**: Builder agent, issue #1
- **Changes**: [`spec/target-spec.md`](../target-spec.md) (new) and the
  target table in `README.md` (one row added, `DRAFT` marker dropped)
- **Related**: issue #1 (this record is its deliverable), issue #4 (the T1
  tracker this specification unblocks), `CLAUDE.md` (ratification route and
  the startup-verification rule)

## 1. Context

`README.md` carried a draft target table with the note "engineering to
ratify". This record is the engineering. It settles every decision the table
left open — which rail, which junction device, which topology, which output,
what the area-efficiency row is — and states, bound by bound, what public
evidence supports the number or how far the number reaches past it.

Three rules governed the pass:

- **Evidence first.** Every bound is checked against the open PDK's own
  documents and models, public datasheets, literature, and the recorded
  measurements of sibling repos. Where nothing public supports a number,
  the record says so instead of manufacturing a citation.
- **No bound is relaxed.** The draft's numbers are the operator's targets.
  Where the evidence says a number is hard, the record keeps the number and
  says how hard. The proposed 0.60 V depth floor makes the short-pulse
  envelope explicit for ratification.
- **Nothing is simulated at block level.** No schematic exists. The one
  simulation run for this record is a single-device model probe, reproduced
  in §8 so a reader can re-derive it, and no bound rests on it alone.

PDK facts are read at IHP-Open-PDK release v0.3.0, commit `5cccb161`. The
local copies of every model file quoted in §6 were SHA-256 compared with that
commit on 2026-12-15 and match; [`2AMLogic/pdks`](https://github.com/2AMLogic/pdks)
pins the same commit for its own audit.

## 2. Decision 1 — one rail, the LV core flavor

**The macro supervises and is supplied from the 1.2 V core rail, built only
from 1.2 V core devices.** The dual 1.2 V / 3.3 V supervisor stays a named
stretch.

The process specification gives SG13G2 two gate oxides: "a thin gate oxide
for the 1.2 V digital logic and a thick oxide for a 3.3 V supply voltage",
with `VGS ≤ 1.65 V @ 125°C` for the core devices and `VGS ≤ 3.3 V (Maximum)`
for the I/O devices. There is no 1.8 V flavor. The block's own `README.md`
names the 1.2 V rail as the one monitored, and the two SG13G2 siblings that
run on the core rail (`sg13g2-comparator`, `sg13g2-opamp`) both specify it as
1.2 V ± 10 %.

**Alternatives considered.**

- *Dual-rail supervisor in the target.* Rejected for scope: a second
  supervised rail adds HV devices and its own threshold and hysteresis rows.
  Both core-rail siblings opened one flavor first, and `CLAUDE.md` requires a
  decision record to open a second.
- *3.3 V primary, as `sg13g2-bandgap` chose.* Not transferable. That choice
  pairs a 1.6 V `BVCEO` device with the headroom of a 3.3 V rail for a
  voltage reference. A power-on-reset must work from 0 V on the rail it
  supervises, and the rail here is the core rail.

**Consequence for the threshold window.** The 0.92–1.06 V release band
leaves 20 mV at its upper end before the 1.08 V minimum operating supply.
Protected logic must start at 0.92 V. After release it must also tolerate
the falling-rail envelope in spec row 3, including an ignored 0.60 V pulse
and a deep dip during the 3 µs assertion delay. The integrator must provide
independent protection if its receiver cannot tolerate that envelope.

## 3. Decision 2 (proposed) — two junction devices, one per job

**This selection is proposed, not ratified.** It is ratified with rows 2–5,
once block evidence or in-range device data supports it.

The process ships two bipolar devices. This record chooses a different one
for each of the block's two functions, because each function is limited by a
different property of its junction.

### 3a. Temperature-sensing junction: `pnpMPA`, diode-connected

**Evidence (P), from the model headers.**

- `sg13g2_hbt_mod.lib`, `npn13G2` header: "Meas. Temperature (TEMP): 27 grd
  C", and "Valid range for model … vbe: (0.65 – 0.96) V". The header's
  forward-Gummel fit range is wider (0.3 – 1.04 V) but still at one
  temperature. The same validity block also states "Temp: -40°C - +125°C", so
  the card claims the temperature range while recording a single measurement
  temperature.
- `pnpMPA` header in the same file: "DC Measurements at T=27C, T=-40C and
  T=125C (2013), 2022 only T=27C", "DUT: diode_pp=pnpMPA". No validity
  window is stated.
- `sg13g2_hbt_mod_mismatch.lib`: `pnpMPA` is the nominal subcircuit
  unchanged; `npn13G2` carries one term, `agauss(1, 0.1, …)`.

For a temperature sensor the junction's voltage **is** the signal, so the
device whose temperature behaviour was measured over the range is the right
one. The probe in §8 adds the decisive number: at +125 °C every `npn13G2`
operating point a 10 µA budget allows falls below the card's own stated
validity window (0.44 – 0.61 V against a 0.65 V floor). The same shortfall
applies to the `npn13G2` POR reference of §3b. It is left open there, not
resolved, which is one reason the selection stays proposed.

**Costs, stated rather than hidden.** `pnpMPA` has a forward current gain of
1.10 (`bf = 1.10·sgp_mpa_bf`), so in diode connection its base current is
about half its emitter current; that corner parameter spans 0.76 – 1.24. Its
layout PCell exposes `PLUS` / `MINUS` / `TIE` pins while the schematic symbol
is three-terminal, a mismatch `sg13g2-bandgap` recorded and that schematic
entry here must resolve by tying base to collector. It has **no mismatch
model**, which is the gap [TBD-1] registers.

**Alternatives considered.**

- *`npn13G2` as the sensing junction.* Rejected on the evidence above: a
  one-temperature model used as the thermometer, outside its stated validity
  window over the hot half of the range. It is the better device for a
  voltage reference, which is what `sg13g2-bandgap` needed; it is not the
  better-measured device for thermometry.
- *Subthreshold-MOS PTAT/CTAT core.* Rejected. The PTAT quantity would be a
  gate-voltage difference of `n·(kT/q)·ln N`, and the process specification's
  subthreshold slope (82 mV/decade target, 76 – 88 limits) puts `n` at 1.38
  with a ± 7 % process spread of its own. The PDK's only MOS mismatch term
  (`delvto` 3.9 mV·µm in `sg13g2_moslv_mismatch.lib`; the process
  specification defines the coefficient but publishes no value) gives, for a
  pair of 100 µm² devices, a 1σ difference error of 0.55 mV, 0.75 % of a
  74 mV signal, before the loop's amplifier is counted. The public PDK audit also records that the LV MOS
  model's threshold at 398 K drops 11 – 18 mV more than silicon's on the one
  measured die — directly in the signal path of a threshold-based
  thermometer. All-CMOS precision sensors exist in the literature (Souri and
  Makinwa 2017) and are not disqualified in principle; they are disqualified
  here by the absence of any sibling bench, device data or mismatch evidence
  for that route on this PDK.

### 3b. POR reference junction: `npn13G2`

The POR threshold needs a bandgap-class reference (§4b), and that reference
must still be alive at the 0.92 V release minimum. The probe gives the
headroom at −40 °C and 0.1 µA: `npn13G2` sits at 0.71 V and leaves 0.21 V;
`pnpMPA` sits at 0.80 V and leaves 0.12 V. A sub-1 V current-mode reference
(the topology Banba et al. introduced, 1999) must still fit its error
amplifier between the rail and the junction; a core-process amplifier in
weak inversion needs on the order of 0.2 V, an engineering estimate this
record does not verify. The lower-voltage device is therefore the reference
junction.

Reference feasibility remains open at both extremes. A later block bench
must start the reference from a discharged rail at −40 °C, including the
slow ramp, and record its operating current, VBE and trip behavior at
+125 °C. Where VBE falls below the card's 0.65 V validity floor, a passing
simulation is an extrapolation. Closing that gap needs independent device
data at the actual bias or a validated in-range design. Link the sized
netlist, bench and results in the evidence record (T1 tracker #4).

## 4. Decision 3 — architecture

### 4a. Temperature sensor: offset-cancelled ΔVBE loop, PTAT and CTAT analog outputs

A diode-connected `pnpMPA` pair at a fixed emitter-area ratio, a
resistor-ratio PTAT gain, and the `CTAT` output buffered from one junction.
The PTAT loop **must** cancel amplifier and mirror offset — by chopping,
auto-zeroing, or dynamic element matching, at the designer's choice — using a
clock generated on die.

**Why mandatory.** Both sibling temperature-sensor/POR repos built the
static-amplifier version of this core and measured it far outside a ± 3 °C
budget:

| Sibling | Measured, 3σ, local mismatch | Against |
|---|---|---|
| `gf180-temp-por` (`sim/temp-accuracy-mc/`, DR-029) | −19.23 … +19.63 °C untrimmed; −7.08 … +7.70 °C after a 25 °C trim | ±3 °C / ±1.5 °C |
| `sky130-temp-por` (DR-007) | 77.38 °C untrimmed; 22.76 °C trimmed, worst corner | ±3 °C / ±1.5 °C |

Both attribute the error to amplifier input offset (gf180: 518 – 571 % of
the ±3 °C budget at 3σ; sky130: 1 mV of offset is 5.5 °C) and to mirror
mismatch, and both converge on chopping as the remedy (`gf180-temp-por`
DR-031 supersedes its earlier rejection of chopping; `sky130-temp-por` DR-007
recommends chop plus source degeneration and projects ± 3.1 °C trimmed). A
static design on SG13G2's 3.9 mV·µm LV NMOS mismatch would start from the
same place. Requiring offset cancellation here is how this specification
inherits that result.

**Trim.** Calibrate PTAT gain once at 27 °C and 1.20 V on each die. Carry
the selected finite code and mismatch realization over the full temperature
and rail sweep. A proportional gain error cancels under ideal gain trim.
For `V = S·T + b` the residual in kelvins is `b·(T₀ − T)/(S·T₀ + b)`.
With a +1 mV offset at 1 mV/K, row 5 must budget +0.222 °C at −40 °C and
−0.325 °C at +125 °C before adding curvature, supply and code errors.

**Cost.** The sibling's estimate for a chopper is 0.3 – 0.5 µA for a
current-starved ring at about 100 kHz plus about 0.03 µA of switch drive — an
estimate it labels as such. It comes out of row 6.

### 4b. POR: continuous-time hysteresis supervisor with a deglitch latch

A resistor divider on VDD, a bandgap-class reference built on `npn13G2`
(§3b), a continuous-time comparator with hysteresis, a deglitch stage, and a
push-pull active-low `RST_N`.

- **Clockless by requirement.** The README requires operation "with zero
  external clock from `VDD = 0 V` upward", and row 4c requires a valid output
  at 0.4 V. A sampled or regenerative comparator needs a clock and a supply
  neither requirement permits.
- **Reference accuracy.** The design must control the rising trip across
  process, supply and temperature. The TPS3899 comparison in §7a gives a
  near-1 V release range based on specified falling-trip and hysteresis
  limits. A bandgap-class reference is the design choice for this target.
- **Deglitch behavior.** After release the latch must ride through a fast
  return from 0.60 V, even if the reference loses regulation. On sustained
  deep undervoltage a low-voltage assertion path must override the latch by
  the 3 µs deadline. On recovery from below 0.4 V it starts asserted.
  Spec rows 4a–4d define when the latch can release again.
- **Push-pull output.** An active-low open-drain NMOS sinks current against
  a pull-up when asserted. When released, it relies on the pull-up to charge
  the load. The macro must drive a released high with only 10 pF attached,
  which calls for an active pull-up on die. The separate 100 kΩ test pull-up
  loads the low-side driver, sourcing 2 µA at VDD = 0.4 V and VOL = 0.2 V.

**Alternatives considered.** *Sampled comparator with an internal
oscillator* (as TPS3839 does for 150 nA): rejected — it cannot give a defined
output at 0.4 V and adds a second internal clock. *Inverter-threshold
detector*: rejected on accuracy class. *Open-drain output*: rejected above.

## 5. Decision 4 — interface scope, PDK implementation, and siblings

### 5a. Analog outputs now; the trip threshold is not opened

The target interface is `PTAT` plus `CTAT`, the thermometer being `PTAT`
(spec row 5). A programmable over-temperature trip is deferred because it
needs three rows that do not exist — trip range, trip accuracy, trip
hysteresis — and because the one public part that combines both outputs
shows what the trip costs: TMP300 specifies its analog output at ± 3 to
± 5 °C maximum and its trip at ± 4 to ± 6 °C maximum over − 40 to +125 °C,
on 110 µA. A trip row at ± 3 °C would have no public precedent at this
current. Opening it is a decision record of its own.

### 5b. Devices, passives and metals

| Choice | Selection | Evidence |
|---|---|---|
| MOS | `sg13_lv_nmos`, `sg13_lv_pmos` only | The only core-rail flavor (§2) |
| Junctions | `pnpMPA` for sensing, `npn13G2` for the POR reference | §3 |
| Precision resistor | `rppd` at 2 µm width or more | 260 Ω/sq (235 – 285), TC1 170 ppm/K, matching coefficient 15 nm; the process specification recommends 2 µm or wider for precision resistors |
| Filter capacitor | `cap_cmim` | 1.5 fF/µm² (1.35 – 1.65), −26 ppm/V, 3.6 ppm/K |
| Signal routing and block power | Metal1 – Metal5 | Metal sheet resistance 88 mΩ/sq; TopMetal1 and TopMetal2 (18 and 11 mΩ/sq, 2 and 3 µm thick) are left to the integrator for chip-level power over the block |

**Resistor and capacitor evidence gap.** Of the resistor matching
coefficients the process specification publishes (6 and 1.4 nm for `rsil`,
15 nm for `rppd`, 48 nm for `rhigh`), only `rppd`'s equals its model's law
(1.5 %·µm). The MIM's matching coefficient is blank in the process
specification, and its 1 %·µm model law is documented only by the public
audit.

### 5c. Sibling adopt-or-keep

| Sibling | What it has | Decision | Why |
|---|---|---|---|
| `2AMLogic/sg13g2-bandgap` | `npn13G2` grounded-emitter bandgap core on 3.3 V ± 10 %, Iq < 50 µA; DR-0001 device selection, DR-0002 supply scope | **Adopt its evidence, keep own cores** | Its core is sized for a 3.3 V rail and a 1.05 V reference. The POR reference must start near 0.9 V and the thermometer needs the three-temperature junction (§3). Its process-flavor reading and its `BVCEO` headroom caution are reused; no schematic is. |
| `2AMLogic/sg13g2-comparator` | Single-tail StrongARM dynamic latch at a 33.3 MHz strobe; 3σ offset 7.5 – 10.5 mV; seeded per-instance Monte Carlo with a negative control, N ≥ 200 | **Adopt the evidence path, not the comparator** | A clocked regenerative latch cannot run from 0.4 V with no clock (§4b). Its mismatch-evidence discipline is the model for spec §4 and §5. |
| `2AMLogic/gf180-temp-por` | `temp_core`, `bias_core`, `por_comparator`, `por_output_chain`; benches `por-vth`, `por-threshold-mc`, `por-ramp-rate`, `por-brownout`, `por-glitch`, `temp-accuracy-vt`, `temp-accuracy-mc` | **Adopt the bench taxonomy and the lessons, no numbers** | `CLAUDE.md` names these benches for the harness bootstrap. Lessons applied: offset cancellation is mandatory (§4a); ramps are constant-rate (spec §3); a glitch claim needs a depth floor (spec row 4a); the release is latched (§4b). |
| `2AMLogic/sky130-temp-por` | Same architecture on sky130; DR-007's per-term error budget | **Adopt the error-budget method** | Its hand calculation reproduces the Monte Carlo from Pelgrom constants term by term (mirror, amplifier, resistor ratio, junction pair). That is the template for closing [TBD-1]. |

No sibling schematic, netlist or number is copied. `CLAUDE.md`'s harness
bootstrap asks for the sibling benches retargeted to SG13G2 models; that is
issue #3's work, and spec §3 is written so those benches port without
re-indexing (same nine-corner shape, same waveform taxonomy).

## 6. Evidence (P) — the PDK, quoted

Paths are relative to `IHP-Open-PDK` at `5cccb161`.

| Fact | Value | Source |
|---|---|---|
| Core and I/O device ratings | `VGS ≤ 1,65 V @ 125°C`; `VGS ≤ 3,3V (Maximum)` | `ihp-sg13g2/libs.doc/doc/SG13G2_os_process_spec.pdf` Rev. 1.2, §§2.1, 2.4 |
| LV threshold voltage, 10 × 0.13 µm | 0.43 / 0.50 / 0.55 V (NMOS); −0.53 / −0.47 / −0.41 V (PMOS) | same, §§2.1 – 2.2 |
| LV subthreshold slope | 76 / 82 / 88 mV/decade | same, §2.1 |
| LV MOS local mismatch | `delvto` 3.9 (N) and 2.2 (P) mV·µm; `factuo` 0.5 % and 0.33 %·µm; `dw` 4 nm, `dl` 2 nm | `ihp-sg13g2/libs.tech/ngspice/models/sg13g2_moslv_mismatch.lib` |
| `rppd` | 235 / 260 / 285 Ω/sq; TC1 170 ppm/K; matching 15 nm; "a line width of 2µm or higher is recommended" | process spec §2.8 |
| `rppd` model mismatch | `smm_rsh` 1.5 %·µm, `smm_w` = `smm_l` = 0.01 µm; draws `gauss(1, 1, s)`, mean 1 | `…/models/resistors_mod_mismatch.lib`; deviation documented by `2AMLogic/pdks` |
| MIM | 1.35 / 1.5 / 1.65 fF/µm²; −26 ppm/V; 3.6 ppm/K; matching coefficient blank | process spec §2.12 |
| `npn13G2` | BETA 300 / 650 / 1200; `BVCEO` 1.4 / 1.6 V; measured at 27 °C; validity `vbe` 0.65 – 0.96 V, `Temp: -40°C - +125°C` | process spec §3.1; `…/models/sg13g2_hbt_mod.lib` header |
| `pnpMPA` | `bf = 1.10·sgp_mpa_bf`; `vaf = 100`; DC at −40, 27, 125 °C; no mismatch term | `sg13g2_hbt_mod.lib`, `sg13g2_hbt_mod_mismatch.lib` |
| Junction corners | `sgp_mpa_is` 0.87 – 1.13, `sgp_mpa_bf` 0.76 – 1.24, `vbic_is` 0.74 – 1.26 | `…/models/cornerHBT.lib` |
| Corner sections | MOS `mos_tt/ss/ff/sf/fs`; R `res_typ/bcs/wcs`; C `cap_typ/bcs/wcs`; HBT `hbt_typ/bcs/wcs`; each with a `_mismatch` section | `cornerMOSlv.lib`, `cornerRES.lib`, `cornerCAP.lib`, `cornerHBT.lib` |
| Metal | Metal2 – Metal5 73 – 103 mΩ/sq (Metal1 85 – 135); TopMetal1 15 – 21; TopMetal2 7.5 – 14.5; the two top layers 2000 and 3000 nm thick | process spec §§1.1, 2.13 |
| LV MOS model versus silicon | 18 of 24 temperature shifts match on one die; at 398 K threshold drops 11 – 18 mV more than silicon | `2AMLogic/pdks`, README, "IHP SG13G2 transistors (measured silicon)" |

## 7. Evidence (D), (L), (S) — the public comparison, bound by bound

### 7a. Datasheets and literature against each bound

| Bound | Closest public data | Reading |
|---|---|---|
| Rising trip, 0.92–1.06 V | TPS3899DL09 senses a nominal 0.90 V falling threshold (±2.5 %) with 3–7 % hysteresis. Its derived rising bounds are 0.90 × 0.975 × 1.03 to 0.90 × 1.025 × 1.07, about 0.904–0.987 V over −40 to +125 °C. | The SG13G2 rising window is wider (140 mV vs about 83 mV). The TPS3899 senses a separate input. TPS3839A09's 0.874/0.900/0.914 V data are **falling** trip limits over −40 to +85 °C. |
| Hysteresis, 50–150 mV (stretch minimum 80 mV) | TPS3839A09 gives 54 mV typical at 0.9 V. TPS3840 specifies 75–125 mV for its 1.6–3.0 V options. | The near-1 V part motivates the 50 mV floor. The proposed cap is 25 mV above TI's 125 mV maximum. Its basis is the macro's 0.77 V minimum falling trip and the receiver constraint in spec row 3. |
| Valid low at VDD = 0.4 V | TPS3840PL push-pull controls VOL to 0.2 V from 0.3 V at 200 nA. TPS3840DL open-drain specifies 0.95 V at 5.6 µA. TPS3839 specifies valid reset from 0.6 V at 1 µA. | Our 100 kΩ test pull-up supplies 2 µA at the 0.4 V / 0.2 V boundary. The sink loads and rail slew conditions differ. |
| Short-dip immunity | TPS3840 lists 10 µs **typical** at 5 % overdrive. STM809 gives a **typical** 20 µs example at 100 mV below threshold. | At a common depth a longer rejected pulse gives more immunity. Our ≤1 µs fast-return target extends to 0.60 V, 170–410 mV below the allowed falling trips. The vendor examples do not establish immunity at those depths. |
| Fault detection and release hold | TPS3899 with CTS open specifies detection within 50 µs at 10 % overdrive. TPS3839 holds reset 120–350 ms on power-up. | Our ≤3 µs target favors fast detection at ≥50 mV overdrive. The 1 µs minimum post-trip hold suits a receiver ready in 1 µs. Longer startup loads need their own delay. |
| Temperature error, ±3.0 °C after one trim over −40 to +125 °C | TMP235A2 specifies ±2 °C **maximum** over −40 to +150 °C. Digital sensors report ±0.1 °C (Pertijs et al.) and ±0.25 °C (Aita et al.) at 3σ (§7b). | Our limit uses the worst trimmed mean ± 3σ across corners. A vendor maximum and a statistical interval express different guarantees. SG13G2 junction mismatch remains open. |
| Combined Iq ≤ 10 µA at nominal | TMP235 sensor alone draws 9 µA typical at 2.3 V and 25 °C (14.5 µA max over −40 to +125 °C). TPS3839 supervisor alone draws 0.15 µA typical and 0.5 µA max. | These separate functions on their supported rails put the combined nominal budget in context. The full-corner ceiling is proposed pending measured totals. |
| Pad-excluded area ≤ 0.04 mm² | Fath and Pretl report 0.003 mm² for a POR alone in 180 nm. GF180 records 0.575 mm² for both functions (§7c). | The GF180 layout is a cross-process reference. No cited vendor datasheet gives the combined pad-excluded area. Row 7 is an aggressive design target pending SG13G2 layout. |

Fath and Pretl report a 0.73 V POR trip with 22.9 mV spread at 1σ and
detection of a 3.4 µs brown-out in their preprint (§7b). These figures do
not specify a guaranteed pulse width at the overdrive used here.

The threshold, timing and load comparisons use the electrical characteristics
and timing tables in [TPS3899 §§5.5–5.6](https://www.ti.com/lit/ds/symlink/tps3899.pdf),
[TPS3839 §§7.5–7.6](https://www.ti.com/lit/ds/symlink/tps3839.pdf) and
[TPS3840 §§6.5–6.6](https://www.ti.com/lit/ds/symlink/tps3840.pdf). The
pulse example comes from [STM809, negative-going VCC transients](https://www.st.com/resource/en/datasheet/stm809.pdf).
For sensor accuracy and current see [TMP235 §6.5](https://www.ti.com/lit/ds/symlink/tmp235.pdf).

### 7b. Literature, and what was and was not read

Bibliographic data for every item below was verified through Crossref on
2026-12-15.

| Reference | DOI | Used for |
|---|---|---|
| H. Banba, H. Shiga, A. Umezawa, T. Miyaba, T. Tanzawa, S. Atsumi, K. Sakui, "A CMOS bandgap reference circuit with sub-1-V operation," *IEEE JSSC* 34(5), 1999, 670 – 674 | `10.1109/4.760378` | The sub-1 V current-mode reference topology named in §3b |
| A. P. Brokaw, "A simple three-terminal IC bandgap reference," *IEEE JSSC* 9(6), 1974, 388 – 393 | `10.1109/JSSC.1974.1050532` | Background of the bandgap-class reference |
| M. A. P. Pertijs, K. A. A. Makinwa, J. H. Huijsing, "A CMOS smart temperature sensor with a 3σ inaccuracy of ±0.1°C from −55°C to 125°C," *IEEE JSSC* 40(12), 2005, 2805 – 2815 | `10.1109/JSSC.2005.858476` | The stated result quoted in §7a |
| M. A. P. Pertijs, A. Niederkorn, X. Ma, B. McKillop, A. Bakker, J. H. Huijsing, "A CMOS smart temperature sensor with a 3σ inaccuracy of ±0.5°C from −50°C to 120°C," *IEEE JSSC* 40(2), 2005, 454 – 461 | `10.1109/JSSC.2004.841013` | Same class, same caveat |
| A. L. Aita, M. A. P. Pertijs, K. A. A. Makinwa, J. H. Huijsing, G. C. M. Meijer, "Low-power CMOS smart temperature sensor with a batch-calibrated inaccuracy of ±0.25°C (±3σ) from −70°C to 130°C," *IEEE Sensors J.* 13(5), 2013, 1840 – 1848 | `10.1109/JSEN.2013.2244033` | Same class, same caveat |
| M. A. P. Pertijs, J. H. Huijsing, *Precision Temperature Sensors in CMOS Technology*, Springer, 2006 | `10.1007/1-4020-5258-8` | Background; junction versus MOS sensing |
| A. Bakker, J. H. Huijsing, *High-Accuracy CMOS Smart Temperature Sensors*, Springer, 2000 | `10.1007/978-1-4757-3190-3` | Background |
| K. Souri, K. A. A. Makinwa, "All-CMOS precision temperature sensors," in *Analog Circuits and Signal Processing*, 2017, 91 – 108 | `10.1007/978-3-319-62307-8_5` | The MOS alternative named in §3a |
| K. A. A. Makinwa, "Smart temperature sensors in standard CMOS," *Procedia Engineering* 5, 2010, 930 – 939 | `10.1016/j.proeng.2010.09.262` | Background |
| P. Fath, H. Pretl, "A robust 90-nW power-on-reset circuit with brown-out detection for RF energy-harvesting," TechRxiv preprint, 2025 | `10.36227/techrxiv.176538286.64671811/v1` | The POR area, threshold spread and brown-out figures in §7a |
| I. Son, Y. Kim, Y.-H. Hwang, "A sub-100 nW power-on-reset circuit with integrated brown-out detection and autonomous power gating for edge devices," *IEEE APCCAS*, 2025 | `10.1109/APCCAS67402.2025.11379698` | Existence of the sub-100 nW POR class |
| E. K. F. Lee, "A low voltage auto-reconfigured power-on-reset/bandgap reference circuit," *IEEE ISCAS*, 2014, 918 – 921 | `10.1109/ISCAS.2014.6865286` | Background |
| P. Pandey, "Low-voltage power-on-reset circuit with least delay and high accuracy," *Electronics Letters* 51(11), 2015, 856 – 858 | `10.1049/el.2014.4203` | Background |

**What was read.** The Fath and Pretl and the Pandey figures come from the
abstracts distributed with their Crossref records. **What was not.** The
full texts of the IEEE and Springer items were not readable in this
environment; they are cited for the results stated in their own titles and
for topologies they are the standard reference for, and no other number is
taken from them. That is the full extent of the literature support, and the
EE key should weigh it accordingly.

### 7c. Sibling measurements used

| Sibling | Recorded result | Applied to |
|---|---|---|
| `gf180-temp-por`, `sim/temp-accuracy-mc/` record `20260802-082345-989ce7a`, DR-029, DR-031 | 3σ temperature error 6.5× and 4.9× over budget; amplifier offset 518 – 571 % of budget | §4a |
| `sky130-temp-por`, `sim/temp-core-accuracy-mc/` record `20261011-165907-69d13ac`, DR-007 | 3σ 77.38 °C untrimmed, 22.76 °C trimmed; hand budget within 0.77 – 1.03 of Monte Carlo | §4a, §5c |
| `gf180-temp-por`, DR-022, DR-033, `layout/reports/area-breakdown.md` | Footprint 0.575 mm² against a 0.05 mm² budget | Spec row 7 |
| `gf180-temp-por`, DR-014, DR-017 | An any-depth supply-glitch check scored 0 of 81; the block is immune to a 300 ns excursion to ≥ 0.65 V and regenerates at ≤ 0.5 V | Spec row 4a depth floor, §4b |
| `gf180-temp-por`, DR-021 | First threshold records confounded supply with ramp rate; constant-rate stimulus adopted | Spec §3 |
| `sg13g2-bandgap`, DR-0001, DR-0002 | `npn13G2` versus `pnpMPA`; flavor scope; the PCell pin mismatch | §2, §3 |

## 8. Evidence (X) — the exploratory device probe

One ngspice run per temperature, `ngspice-47`, `.lib cornerHBT.lib hbt_typ`
at the pinned commit, with `.temp` at −40, 27 and 125 °C. It is not an
evidence record: it has no record id, no harness, and no append-only trail,
and the device-characterisation work of the design issues supersedes it. It
is reproduced here so that every number in §3 can be re-derived from the
model cards.

Deck, unchanged across the three runs apart from `.temp`:

```spice
.lib <pdk>/ihp-sg13g2/libs.tech/ngspice/models/cornerHBT.lib hbt_typ
.temp 27
Vcc vdd 0 1.2
I1 vdd n1 dc 1u
X1 n1 n1 0 0 npn13G2 Nx=1
I4 vdd n4 dc 0.1u
X4 n4 n4 0 0 npn13G2 Nx=1
I6 vdd n6 dc 10u
X6 n6 n6 0 0 npn13G2 Nx=8
I7 vdd n7 dc 1u
X7 n7 n7 0 0 npn13G2 Nx=8
I2 vdd p1 dc 1u
X2 0 0 p1 pnpMPA
I5 vdd p5 dc 0.1u
X5 0 0 p5 pnpMPA
.op
```

Junction voltage in volts, forced current into a diode-connected device:

| Device and bias | −40 °C | 27 °C | +125 °C | Slope |
|---|---|---|---|---|
| `npn13G2`, Nx = 1, 1 µA | 0.7569 | 0.6653 | 0.5221 | −1.42 mV/°C |
| `npn13G2`, Nx = 1, 0.1 µA | 0.7101 | 0.6044 | 0.4399 | −1.64 mV/°C |
| `pnpMPA`, emitter 1 µA | 0.8442 | 0.7376 | 0.5750 | −1.63 mV/°C |
| `pnpMPA`, emitter 0.1 µA | 0.7971 | 0.6770 | 0.4947 | −1.83 mV/°C |
| `npn13G2` ΔVBE, Nx = 8 at 10 µA against 1 µA | 46.8 mV | 61.0 mV | 82.2 mV | 1.2 – 4.1 % above `kT/q·ln 10` |

Readings taken from it: the headroom figures of §3b, and the fact that
`npn13G2` is below its stated 0.65 V validity floor at +125 °C at every bias
a 10 µA budget allows.

## 9. Values proposed by this record

The table identifies the conditions and bounds submitted for EE and market
review alongside the draft targets. In particular, the 0.60 V floor qualifies
the depth of the public 1 µs immunity target.

| Spec | Proposed | Basis |
|---|---|---|
| §1 loads | Ideal supply, no external capacitor. Reset loaded by 10 pF to ground and 100 kΩ to VDD. Repeat released-high test with capacitor alone. Analog outputs each see 10 pF and 10 MΩ to ground. | Defines the assertion load and verifies active high drive. |
| Row 2 | Rising trip by hold-level bisection to 5 mV. Startup/re-release only after the rising crossing. | Separates the threshold from release delay. Rising margin to 1.08 V is 20 mV. |
| Row 3 | Cap hysteresis at 150 mV. Derived falling range 0.77–1.01 V. Require the receiver to tolerate the actual falling rail until valid low. | 150 mV exceeds the TPS3840 maximum of 125 mV. At the lowest falling trip, deep-fault qualification begins at 0.72 V. |
| Row 4 | Reject fast-return dips with bottom ≥ 0.60 V, hold ≤ 1 µs, both 10–90 % edges ≤ 100 ns. Assert within 3 µs of continuous 50 mV overdrive. Valid low ≤ 0.20 V from 0.4 V in the asserted state. Hold 1 µs–1 ms after the rising crossing before release. | Different prior states and measured dwell give distinct requirements for a short pulse, sustained fault and subsequent recovery. |
| Row 5 | Through-origin nominal PTAT transfer. Choose one code at 27 °C, 1.20 V per die. Trim range ≥ ±10 %, quantisation ≤ 0.25 °C, slope ≥ 1 mV/K, headroom 0.10 V. | The error budget retains additive offset after gain trim, including both temperature extremes (§4a). |
| Row 6 | Average settled current over complete clock sequences with 1 % convergence. Record nominal and all 81 points. Corner extension ≤ 10 µA remains proposed. | A single sample depends on clock phase. Row 6 is proposed in full, nominal ceiling included. |
| Row 8 | Dead margin ≤ 15 µm, largest empty fraction ≤ 0.30, utilization floor deferred, stretch ≥ 0.35. | AREA-EFF worked values and analog typical range. |
| Spec §3 | Five rates span four decades, including 0.012 V/µs at 100 µs. Check generated slopes. Fast-return and ramp-recovery dips record dwell below trip and at overdrive. P1–P4 on every mismatch draw at **each of 81 points**: N ≥ 10 per waveform, N ≥ 100 at promoted points. P4 bias tolerance ±5 % at 1 ms. Rectangular immunity scored at 100 ns and 10 ns edges; 1 ns is an unscored stress point. Fine time step (≤ edge/10) only inside the dip window. P1–P4 limits stay proposed with the rows they score; a zero-current bias solution fails on scored waveforms regardless. | `CLAUDE.md` requires mismatch startup across the full PVT grid. A faster edge injects more capacitive current, but a 1 ns edge from an ideal 0 Ω source cannot be told from a stimulus artifact. |
| Spec §§4–5 | Staged coverage ladder: deterministic over all 81 points; a mismatch screen at all 81 (N ≥ 30 for scalar metrics); full depth (N ≥ 300 for trip, hysteresis and temperature, N ≥ 100 for filter timing) at points promoted from the screen. Time the benches and record the compute budget before launch. Independently bound PNP mismatch for temperature error. | N ≥ 300 at all 81 points and five rates is not runnable. Screening every point keeps a nominal extremum from hiding a larger mismatch spread, at weaker confidence for unpromoted points (spec §4). A missing PNP mismatch model cannot establish the error budget. |
| §§3a–3b | `pnpMPA` senses, `npn13G2` references. Proposed with rows 2–5. | Device evidence in §3; no in-range data for `npn13G2` at +125 °C. |

## 10. Consequences, and what this record does not settle

**Why ratify only part of the spec before block measurements?** SKY130
DR-003 ratified only operating temperature and supply while holding its
performance rows for local characterization. The operator's ruling on this
pull request adopts that precedent. SG13G2 issue #1 asks for acceptance
bounds and test conditions before the schematic, simulation and layout work
tracked in #4, but the performance and area numbers (rows 2–8) have no
block-level evidence yet: no sized netlist, bench, Monte Carlo or layout
exists. Row 1 and the §1, §3, §4, §5 conditions are ratified now, so the
verification issues have a fixed supply, stimulus and grid to build
against. Row 1 is ratified as a design input, not as evidenced monitoring
behaviour, and pass/fail limits that come from rows 2–8 (P1–P4 included)
stay proposed with them. Rows 2–8 stay proposed targets under review until block evidence
exists and a later decision record ratifies them.
The only proposed Iq ceiling committed here is at nominal, the PNP contribution holds open
the accuracy verdict, and the utilization floor awaits the first layout.
The first physical record must link the same GDS and netlist revisions to
DRC, LVS, the pad-excluded bbox and the economy report. These targets carry
no claim of achieved electrical performance, area or T1 status.
[SKY130 DR-003](https://github.com/2AMLogic/sky130-temp-por/blob/7fd8748a7a96c070dfb5435dd008f1125053e85c/spec/decision-records/DR-003-ratify-target-spec-recommendation.md) · [SG13G2 issue #1](https://github.com/2AMLogic/sg13g2-temp-por/issues/1) · [T1 evidence tracker #4](https://github.com/2AMLogic/sg13g2-temp-por/issues/4)

**Consequences.**

- Design work starts against one binding row (supply) and proposed targets
  for rows 2–8, none claimed as met. The
  first schematic issue inherits two hard requirements — offset cancellation
  in the PTAT loop, and a hold-last-state deglitch in the POR — and two
  proposed device choices.
- The verification issues inherit a fixed stimulus taxonomy (spec §3) and
  grid (spec §4), so the sibling benches can be ported without redefining
  either.
- Two rows carry recorded risk: area (spec row 7, aggressive against the
  sibling's measurement) and the release threshold (§2, a 20 mV margin to the
  rail's −10 % point). A measured miss on either is recorded, not absorbed.
- The block needs an on-die clock for offset cancellation. "Zero external
  clock" is unaffected; its current comes out of row 6.

**Not settled here.**

- The junction-device selection of §3, proposed until in-range data or block
  evidence supports it.
- [TBD-1] a mismatch model for `pnpMPA`. Row 5's 3σ verdict is conditional
  until a record ratifies one.
- [TBD-2] the utilization floor of row 8.
- [TBD-3] the proposed corner-current ceiling, pending measured totals and review.
- [TBD-4] receiver qualification against the voltage/time envelope in spec rows 2–4.
- [TBD-5] the trim range, pending the measured untrimmed spread.
- The trim mechanism, the Iq split between supervisor and sensor, the
  internal clock frequency, and the divider ratio are design decisions.
- Whether to open the dual-rail supervisor or a trip output. Each is its own
  record.
