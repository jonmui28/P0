# P0: generic sequential measurement example

This repository is an independent research problem using Agentic Research
Factory 0.5.0. The active measurement contract is `measurement.py`; it reads
one JSON request with controllable `x` and `y` and writes one JSON response
with `objective`. No problem plugin is registered. The factory owns the
campaign loop, decision policy, approvals, and MLflow logging.

The new draft charter is `campaigns/p0-generic-pilot-v1.json`.
It uses the same generic Gaussian process expected improvement policy as any
other bounded numeric optimization problem. It has a 20 measurement cap.

```powershell
research-factory campaign validate --charter campaigns/p0-generic-pilot-v1.json --project-dir .
research-factory campaign status --charter campaigns/p0-generic-pilot-v1.json --project-dir .
```

These checks do not approve or run measurements. The schema 1 charter and
`src/p0_problem/` are preserved for historical reproducibility;
the active campaign path does not load them. Earlier run records and
`experiment_history.md` remain intact. See the factory's
`docs/creating_problem.md` for the contract and approval flow.
