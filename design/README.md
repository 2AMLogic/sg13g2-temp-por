# design

Schematics (xschem).

| File | What |
|---|---|
| `por_vref.sch` / `por_vref.spice` | First-cut `npn13G2` current-mode reference with startup (issue #24); ports `vdd vss vref nbias`, the bias output added for the temperature core (issue #85); netlist exported with `klt netlist` |
| `ptat_ctat_core.sch` / `ptat_ctat_core.spice` | Second-cut offset-cancelled PTAT/CTAT core on a `pnpMPA` pair (issues #26, #85), biased from the reference's `nbias`; the first cut is frozen in `sim/temp-core/first-cut/` |
| `ptat_ctat_core-note.md` | Topology, cancellation method, current and oscillator budget, known limits |
| `clock_gen.sch` / `clock_gen.spice` | Oscillator and phase divider for the core's `chop`, `p1`, `p2`, `p3`: a capacitor-loaded ring, C2MOS divide-by-two and a one-hot ring counter (issue #97); netlist exported with `klt netlist` |
| `clock_gen-note.md` | Topology, start-up, why it simulates where the regenerative cuts did not, current, known limits |
| `por_vref-sizing.md` | Bias currents, resistor values, headroom, current share, known limits |
| `por_reset.sch` / `por_reset.spice` | Reset path with a switched hysteresis divider (issue #25), `CSN`/`CSP` comparator stage (issue #82; `CSN` gated by the pair output since #83), deglitch capacitor coupled to VDD through a released-state switch, rail-referenced filter clamp and stronger output inverters (issue #83). A bypassed resistor in the comparator buffer pull-up delays release after a fault (issue #162) |
| `por_reset-sizing.md` | Trip, hysteresis, filter timing at the joint extremes, the reset-filter timing budget and candidate comparison (#83), output at 0.4 V, released current and fault-return timing (#162), known limits |
| `xschemrc` | PDK symbol path for `klt netlist --rcfile` |
