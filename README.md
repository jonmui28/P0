# P0: quadratic workflow benchmark

This independent research repository owns the P0 problem definition, requests, trusted experiment plugin, results history, and local run records. Open `P0.code-workspace` in the neighboring `Agentic-Research-Workspace` folder to work on P0 beside the shared factory repository.

The plugin package in `src/p0_problem/` implements the `toy-optimization` objective and its deterministic follow-up rule. It is versioned here. The factory package provides the generic plan, approval, execution, and MLflow workflow.

Install both editable packages in the `agentic-research-factory` Conda environment. Then run from any directory:

```powershell
research-factory plan --request C:\Users\jonmu\Documents\Agentic-Research-Workspace\P0\requests\toy_request.md
```

The plan is saved in this repository's ignored `plans/` folder. Review it, then use `research-factory approve --plan <plan-path>` and `research-factory run --plan <plan-path>` when ready. Use `--from-run <mlflow-run-id>` to draft a follow-up. Under this exact-plan path, each iteration requires fresh approval.

`experiment_history.md` records the earlier P0 runs. Earlier plans and runs have been moved here as historical records; the earlier shared MLflow store is archived beside the project repositories in `legacy-mlflow/`. New runs use this project's own `mlflow/` store. Historical schema 1/2 plans must be redrafted with the installed plugin before any new execution.

## Draft pilot campaign charter

`campaigns/p0-refinement-pilot-v1.json` is a factory 0.4.0 charter for three shared-start comparisons of local refinement against a global continuation. It allows at most nine local runs and 2,250 objective evaluations. It is a draft: storing it in Git does not approve or run it.

Review with `research-factory campaign validate --charter campaigns/p0-refinement-pilot-v1.json --project-dir .` and `research-factory campaign status --charter campaigns/p0-refinement-pilot-v1.json --project-dir .`. If you later approve the exact charter, `research-factory campaign run --charter campaigns/p0-refinement-pilot-v1.json --project-dir . --max-steps 1` executes at most one new step. See the factory's `docs/campaign_charters.md` for the approval and safety rules.
