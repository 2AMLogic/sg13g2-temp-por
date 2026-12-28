# design

Schematics (xschem).

| File | What |
|---|---|
| `por_vref.sch` / `por_vref.spice` | First-cut `npn13G2` current-mode reference with startup (issue #24); netlist exported with `klt netlist` |
| `ptat_ctat_core.sch` / `ptat_ctat_core.spice` | First-cut offset-cancelled PTAT/CTAT core on a `pnpMPA` pair (issue #26) |
| `ptat_ctat_core-note.md` | Topology, cancellation method, current and oscillator budget, known limits |
| `clock_gen.sch` / `clock_gen.spice` | Oscillator and phase divider for the core's `chop`, `p1`, `p2`, `p3`: a capacitor-loaded ring, C2MOS divide-by-two and a one-hot ring counter (issue #97); netlist exported with `klt netlist` |
| `clock_gen-note.md` | Topology, start-up, why it simulates where the regenerative cuts did not, current, known limits |
| `por_vref-sizing.md` | Bias currents, resistor values, headroom, current share, known limits |
| `por_reset.sch` / `por_reset.spice` | First-cut reset path: divider with switched hysteresis resistor, NMOS-pair comparator, RC deglitch, push-pull `RST_N` (issue #25); netlist exported with `klt netlist` |
| `por_reset-sizing.md` | Trip, hysteresis, filter timing at the joint extremes, output at 0.4 V, current, known limits |
| `xschemrc` | PDK symbol path for `klt netlist --rcfile` |
