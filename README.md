# P0: quadratic workflow benchmark

This independent research repository owns the P0 problem definition, requests, trusted experiment plugin, results history, and local run records. Open `P0.code-workspace` in the neighboring `Agentic-Research-Workspace` folder to work on P0 beside the shared factory repository.

The plugin package in `src/p0_problem/` implements the `toy-optimization` objective and its deterministic follow-up rule. It is versioned here. The factory package provides the generic plan, approval, execution, and MLflow workflow.

Install both editable packages in the `agentic-research-factory` Conda environment. Then run from any directory:

```powershell
research-factory plan --request C:\Users\jonmu\Documents\Agentic-Research-Workspace\P0\requests\toy_request.md
```

The plan is saved in this repository's ignored `plans/` folder. Review it, then use `research-factory approve --plan <plan-path>` and `research-factory run --plan <plan-path>` when ready. Use `--from-run <mlflow-run-id>` to draft a follow-up. Each iteration requires fresh approval.

`experiment_history.md` records the earlier P0 runs. Earlier plans and runs have been moved here as historical records; the earlier shared MLflow store is archived beside the project repositories in `legacy-mlflow/`. New runs use this project's own `mlflow/` store. Historical schema 1/2 plans must be redrafted with the installed plugin before any new execution.
