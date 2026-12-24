# spec

The target specification and its decision records.

| File | What it holds |
|---|---|
| [`target-spec.md`](target-spec.md) | The target table that `README.md` reproduces row for row, each row's definition and test condition, the external load models, the PVT and statistical corner matrix, and the open items |
| [`decision-records/DR-0001-target-spec.md`](decision-records/DR-0001-target-spec.md) | The record behind the table: the rail, junction-device, architecture and interface decisions, and the public evidence checked against each bound |

Status: row 1 (as a design input) and the verification conditions are ratified;
the junction-device choice, rows 2–8, and pass limits taken from them, are
proposed.

A change to a spec row or bound needs a decision record with the reviews
`CLAUDE.md` requires. A record is never rewritten to make a later result
pass; a later record supersedes an earlier one and says why.
