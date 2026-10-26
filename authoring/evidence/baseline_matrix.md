# Measured incomplete-solver diagnostics

`python3 authoring/provenance/ablation.py` on the 20 sealed cases produced:

| Incomplete solver | Cases matching the independent optimum | Cases rejected |
|---|---:|---:|
| Starter: feasible greedy due-date dispatch | 1/20 | 19/20 |
| No rolling cumulative cap | 11/20 | 9/20 |
| Assume machines are warm for the first family | 2/20 | 18/20 |
| Remove all predecessor requirements | 16/20 | 4/20 |

The starter's first substantive mismatch breaks down into five incomplete schedules, five wrong primary tardiness scores, five wrong setup counts, one wrong energy tie, and three wrong final deterministic schedule ties. `case_00` matches. These are observed programmatic baselines, **not** attempts by the hosted low-effort agent. A baseline with 1/20 success still scores 0 under the strict all-or-nothing checker.
