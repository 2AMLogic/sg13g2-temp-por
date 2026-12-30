# Phase-counter hold measurements, 2026-12-29-9um-hold-nodes

Both probes use the fast ramp at 1.20 V with the core's switch-gate load. Mismatch was not sampled. The table gives median end-minus-start voltage over complete hold halves of the 200 µs steady window. The held-high column uses the halves that started at or above 0.60 V. The last columns count halves with at least one interpolated crossing strictly between the chop edges.

- `latches_fast10us_max_ff_125_120` (local), netlist SHA-256 `7d50aeb8b729d33fe0c411dfd72606c22ac9e0f279de3033f877a9c71edc8268`, 276832 samples, raw SHA-256 `e1d92c416a48103490979c3b60da4a71dde2ee3f6b997ae33428477a9338c44b`.
- `latches_fast10us_max_tt_27_120` (local), netlist SHA-256 `7d50aeb8b729d33fe0c411dfd72606c22ac9e0f279de3033f877a9c71edc8268`, 287426 samples, raw SHA-256 `239c9089173ce6f59ac115f54d68cc8a38fbb26e91b937fb5898447d0b62779a`.

| unit | half | length (us) | node | change (V) | change when held high (V) | halves crossing VDD/2 | of |
|---|---|---|---|---|---|---|---|
| `latches_fast10us_max_ff_125_120` | chop high | 2.99 | `r1m` | -0.1707 | -0.1733 | 0 | 33 |
| `latches_fast10us_max_ff_125_120` | chop high | 2.99 | `r2m` | -0.1646 | -0.1665 | 0 | 33 |
| `latches_fast10us_max_ff_125_120` | chop high | 2.99 | `r3m` | -0.1645 | -0.1663 | 0 | 33 |
| `latches_fast10us_max_ff_125_120` | chop low | 2.98 | `r1q` | -0.0084 | -0.4098 | 0 | 33 |
| `latches_fast10us_max_ff_125_120` | chop low | 2.98 | `r2q` | -0.0098 | -0.4088 | 0 | 33 |
| `latches_fast10us_max_ff_125_120` | chop low | 2.98 | `r3q` | -0.0136 | -0.4093 | 0 | 33 |
| `latches_fast10us_max_tt_27_120` | chop high | 2.63 | `r1m` | -0.0614 | -0.0765 | 0 | 38 |
| `latches_fast10us_max_tt_27_120` | chop high | 2.63 | `r2m` | -0.0310 | -0.0311 | 0 | 38 |
| `latches_fast10us_max_tt_27_120` | chop high | 2.63 | `r3m` | -0.0310 | -0.0311 | 0 | 38 |
| `latches_fast10us_max_tt_27_120` | chop low | 2.62 | `r1q` | -0.0171 | -0.0787 | 0 | 37 |
| `latches_fast10us_max_tt_27_120` | chop low | 2.62 | `r2q` | -0.0171 | -0.0787 | 0 | 37 |
| `latches_fast10us_max_tt_27_120` | chop low | 2.62 | `r3q` | -0.0218 | -0.0565 | 0 | 37 |

The table uses the full waveforms. The archived excerpts keep samples at least 5 ns apart around one complete chop period. The excerpt index gives their spans and SHA-256 digests.

[Probe decks, logs, grades, excerpts and readings](2026-12-29-9um-hold-nodes/)

Reproduce with `overlap.py submit OUT` followed by `overlap.py holds OUT ID`. A tree of `run.py local OUT UID` attempts is also supported.
