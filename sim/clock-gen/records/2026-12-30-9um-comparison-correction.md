# Correction to the grid comparisons of the 9 µm brown-out records

This record supersedes the "Counting against `2026-12-29-grid-99pt`" sections of
[job1](2026-12-30-9um-brownout-job1.md) and [bcs125](2026-12-30-9um-brownout-bcs125.md).
It runs nothing new. Their other sections and archived data are unchanged.

**What was wrong.** The comparison counted every point with no grade as a lost pass, so
points that were never requested read as regressions. No `fast10us` deck was in either
job, and neither record holds a measured change in `fast10us`.

**Combined comparison** of the two records' 28 distinct brown-out points (25 and 3) with
[`2026-12-29-grid-99pt`](2026-12-29-grid-99pt.md), from `compare_counting` as corrected:

**`fast10us`**: no point is graded, so no comparison is made. The baseline passed counting at 84 of 99.

**`brownout`**: partial coverage, 28 of 99 points graded. Not graded: 71, of which 59 passed on the baseline. On the graded points only, counting went from 18 to 24 of 28. Previously passing points without a new pass: 0.

Points that reached their stop time before and fail in the solver now: 1.

- `brownout_max_bcs_125_132`: convergence loss. Now: did not finish: doAnalyses: TRAN:  Timestep too small; time = 1.75155e-05, timestep = 2.5e-20: trouble with node "xdut.ro2". Baseline finished and failed: phase edge p1 at 294.1364 us is beside no chop rise or is beside more than one; dead_time 624.98 ns, overlap 4857.47 ns, overlap 4858.61 ns

Points that reached their stop time before with no finished run or solver failure now: 0.

Of 25 points finished in both, 4 had a overlap miss before and 0 have one now.
Of 25 points finished in both, 7 had a dead-time miss before and 25 have one now.

