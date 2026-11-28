# P0 — Toy quadratic optimization workflow benchmark

P0 is the first independently versioned problem repository used by Agentic Research Factory. It provides a small, synthetic optimization problem for checking the plan → approval → execution → MLflow recording → iterative follow-up workflow.

## Problem files

- [`problem.md`](problem.md) defines the objective, known optimum, scope, and success criteria.
- [`requests/toy_request.md`](requests/toy_request.md) is the input request used to create the plans.
- [`experiment_history.md`](experiment_history.md) records the design and best result from each of the first three iterations, including parent run lineage.

The problem-specific definition and its version history live here. In this initial repository split, the shared orchestration and trusted local runner remain in the factory repository at `src/research_factory/`. Run artifacts and the MLflow tracking store remain local and are not committed here; MLflow run IDs are recorded in the history for reference.

## Run through the factory

From the root of the factory checkout, use the request in this repository:

```powershell
research-factory plan --request problems/P0/requests/toy_request.md
```

Review and explicitly approve the generated plan before running it. For a follow-up, pass the preceding MLflow run ID to `research-factory plan --from-run <run-id>` and use the same request path.

The current deterministic follow-up proposer narrows the search around the preceding run's best point. The result is a workflow demonstration, not evidence that the proposal strategy is an effective optimizer.
