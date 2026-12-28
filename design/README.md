# design

Schematics (xschem).

| File | What |
|---|---|
| `por_vref.sch` / `por_vref.spice` | First-cut `npn13G2` current-mode reference with startup (issue #24); netlist exported with `klt netlist` |
| `ptat_ctat_core.sch` / `ptat_ctat_core.spice` | First-cut offset-cancelled PTAT/CTAT core on a `pnpMPA` pair (issue #26) |
| `ptat_ctat_core-note.md` | Topology, cancellation method, current and oscillator budget, known limits |
| `por_vref-sizing.md` | Bias currents, resistor values, headroom, current share, known limits |
| `por_reset.sch` / `por_reset.spice` | Reset path with a switched hysteresis divider (issue #25), `CSN`/`CSP` comparator stage (issue #82), deglitch capacitor coupled to VDD through a released-state switch and wider output inverter (issue #83) |
| `por_reset-sizing.md` | Trip, hysteresis, filter timing at the joint extremes, the reset-filter timing budget and candidate comparison (#83), output at 0.4 V, current, known limits |
| `xschemrc` | PDK symbol path for `klt netlist --rcfile` |
