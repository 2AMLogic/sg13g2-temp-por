# design

Schematics (xschem).

| File | What |
|---|---|
| `por_vref.sch` / `por_vref.spice` | First-cut `npn13G2` current-mode reference with startup (issue #24); ports `vdd vss vref nbias`, the bias output added for the temperature core (issue #85); netlist exported with `klt netlist` |
| `ptat_ctat_core.sch` / `ptat_ctat_core.spice` | Second-cut offset-cancelled PTAT/CTAT core on a `pnpMPA` pair (issues #26, #85), biased from the reference's `nbias`; the first cut is frozen in `sim/temp-core/first-cut/` |
| `ptat_ctat_core-note.md` | Topology, cancellation method, current and oscillator budget, known limits |
| `por_vref-sizing.md` | Bias currents, resistor values, headroom, current share, known limits |
| `por_reset.sch` / `por_reset.spice` | First-cut reset path: divider with switched hysteresis resistor, NMOS-pair comparator, RC deglitch, push-pull `RST_N` (issue #25); netlist exported with `klt netlist` |
| `por_reset-sizing.md` | Trip, hysteresis, filter timing at the joint extremes, output at 0.4 V, current, known limits |
| `xschemrc` | PDK symbol path for `klt netlist --rcfile` |
