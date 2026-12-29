# Written before the runs: PTAT buffer resize (issue #85)

Committed before any unit of this campaign was submitted.

Change: in `ptat_ctat_core`, PTAT buffer load `BMP1/2` 5u to 2.5u, input pair
`BMN1/2` 16u to 4u, output device `BMPO` 10u to 20u. Ports unchanged.
Netlist sha256 `e084f255883e063db881d9027736ba1f27969a108e94727394f44edfd23348ba`
(second cut as merged: `7f1d04b84efd...`; reference: `f756967f414d...`).

## 5 mV offset control, chopping off (`tt`, 1.20 V, trim at 27 C with the offset)

| T (C) | predicted induced error (K) | tolerance (K) |
|---|---|---|
| -40 | +5.62 | +/-0.5 |
| 125 | -8.22 | +/-0.5 |

Same hand calculation (`run.hand_error`) and tolerance as the second-cut record.
Chopping on: remaining error within 0.1 K.

## Expectation for the buffer (not a bound)

Local DC operating points of the buffer alone, chopper static, put pin minus
`pt` within 1 mV at -40/27/125 C and 1.08/1.32 V on five MOS corners (before:
up to -18 mV). Those probes are design history, not evidence; the claim rests on
the full-circuit transients.
