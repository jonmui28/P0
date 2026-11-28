# P0 problem definition

## Purpose

Exercise a complete, approval-gated, iterative optimization workflow locally with a reproducible problem whose true answer is known. This benchmark checks experiment planning, bounded execution, result recording, parent-run lineage, and follow-up planning. It does not test a scientific hypothesis or model the behavior of a physical system.

## Objective

Minimize the synthetic function

```text
f(x, y) = (x - 2.5)^2 + (y + 1.5)^2
```

over `x, y ∈ [-5, 5]`. The known global minimum is `f(2.5, -1.5) = 0`.

## Baseline method and constraints

- Draw `x` and `y` independently from uniform distributions over the active bounds.
- Evaluate 250 candidates per run for the recorded baseline iterations.
- Use an explicit seed for reproducibility.
- Enforce the runner's maximum budget of 2,000 evaluations per run and bounds within `[-5, 5]` on each axis.
- Keep all execution local; the objective uses no external data, services, or equipment.

## Iterative workflow question

Can the workflow use a completed run's result to draft a follow-up plan that explores a narrower region around the best observed point, preserve the parent-run lineage, and make the next experiment's plan available for review and approval?

## Success criteria

1. A request produces a structured, reviewable plan with the objective, method, bounds, seed, budget, and scope limits.
2. Execution requires approval of the exact plan and records its parameters, source revision, metrics, and parent lineage in MLflow and local run artifacts.
3. A follow-up plan refers to its parent run and provides a bounded next-step proposal that can be reviewed before execution.
4. Results can be compared with the known optimum and earlier runs.

Finding a better point on every run is not a workflow correctness requirement. Optimization quality is a separate question and needs more runs and a stronger comparison against baselines.
