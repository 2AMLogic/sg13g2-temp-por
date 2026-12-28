# design

Schematics (xschem).

| File | What |
|---|---|
| `por_vref.sch` / `por_vref.spice` | First-cut `npn13G2` current-mode reference with startup (issue #24); netlist exported with `klt netlist` |
| `ptat_ctat_core.sch` / `ptat_ctat_core.spice` | First-cut offset-cancelled PTAT/CTAT core on a `pnpMPA` pair (issue #26) |
| `ptat_ctat_core-note.md` | Topology, cancellation method, current and oscillator budget, known limits |
| `por_vref-sizing.md` | Bias currents, resistor values, headroom, current share, known limits |
| `clock_gen.sch` / `clock_gen.spice` | First-cut relaxation oscillator and phase divider for the core's chopping (issue #84); netlist exported with `klt netlist` |
| `clock_gen-note.md` | Oscillator and divider topology, the required relation between the phases, start-up argument, current, known limits, alternatives tried |
| `por_reset.sch` / `por_reset.spice` | First-cut reset path: divider with switched hysteresis resistor, NMOS-pair comparator, RC deglitch, push-pull `RST_N` (issue #25); netlist exported with `klt netlist` |
| `por_reset-sizing.md` | Trip, hysteresis, filter timing at the joint extremes, output at 0.4 V, current, known limits |
| `xschemrc` | PDK symbol path for `klt netlist --rcfile` |
