# 2026-12-28: correction to the `fc_gain` experiment deck (no new results)

The `fc_gain` units named in the `2026-12-28-second-cut-*` records used a deck
whose gain source drove `vg` from ground. The amplifier output (`vg_a`) was
left without the compensation capacitor and startup pull-down, so the circuit
differed from the first cut even at zero boost.

No `fc_gain` unit finished in those records, and no number or loop-gain share
rests on that deck. Their solver messages for `fc_gain` describe the old deck
and say nothing about the corrected one. The source is now in series between
`vg` and `vg_a` (`breakdown.py`). The corrected experiment has not been run.
`run.py retry` refuses to resume the old `fc_gain` units; start a fresh
campaign. The loop-gain share stays open in #85.
