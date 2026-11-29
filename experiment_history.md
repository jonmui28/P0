# P0 experiment history

This summary captures the first three iterative tests. The source data and full per-evaluation CSVs remain in the local run folders and MLflow store; this file records the experiment settings, outcome, and lineage for review in GitHub.

| Iteration | Parent MLflow run | Seed | Evaluations | Search bounds `(x, y)` | Best objective | Best point `(x, y)` | MLflow run ID |
| --- | --- | ---: | ---: | --- | ---: | --- | --- |
| 1 | None | 7 | 250 | `x,y: [-5, 5]` | 0.3694918215 | `(2.5949825500, -2.1003916528)` | `01edcd2437bb482c8038fb93dc68961a` |
| 2 | Iteration 1 | 8 | 250 | `x: [0.0949825500, 5]`; `y: [-4.6003916528, 0.3996083472]` | 0.0232367902 | `(2.5356237569, -1.3517848250)` | `4578a211471c4abf80d63605229459bd` |
| 3 | Iteration 2 | 9 | 250 | `x: [1.3093693944, 3.7618781194]`; `y: [-2.6017848250, -0.1017848250]` | 0.0314300564 | `(2.4448989792, -1.6685049965)` | `a673ebce7b224cbb995eecc59c322781` |

## Interpretation

The second run improved the best objective from 0.36949 to 0.02324. The third run regressed to 0.03143, while remaining better than the first. This is expected for a stochastic search and shows why an individual run should not be treated as proof of improvement. The known optimum is zero at `(2.5, -1.5)`.

Across follow-ups, the deterministic proposer centered the next search region on the immediate parent's best point and halved the previous interval widths. It did not preserve the campaign-wide best point as its incumbent. Iteration 3's regression is therefore useful evidence for a future proposer-design change, but these three runs are too few to establish optimizer quality.

The factory repository's [Issue #1](https://github.com/jonmui28/Agentic-Research-Factory-v2/issues/1) is the ongoing GitHub discussion record for the iterative workflow and methodology adjustments.

## Factory 0.3.0 architecture check (separate campaign)

A new initial run used plan `plan-20261129T050038Z-56c0c45d`, seed 7, 250 uniform-random evaluations, and the full `[-5, 5]` domain. The best objective was **0.3694918215** at `(2.5949825500, -2.1003916528)`. The MLflow run ID is `968ca37f4b98463aa28753cf9efc0f68` in P0's own local tracking store. This exactly reproduced the earlier seed-7 baseline, demonstrating the moved objective code produces the same result.

The run manifest, 250 CSV rows, approved plan hash, framework and project revisions, metrics, and all five MLflow artifacts were cross-checked. The framework revision was `6b3c686`; the P0 revision was `a0b2bdf`. The framework checkout was marked dirty because of an unrelated untracked documentation file; P0 was clean.

Follow-up draft `plan-20261129T050619Z-c2004674` links to this run and proposes uniform sampling in `x: [0.094982549986, 5]`, `y: [-4.600391652756, 0.399608347244]` with seed 8. It is awaiting its own approval and has not run.
