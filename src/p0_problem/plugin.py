"""P0's quadratic benchmark and its deterministic follow-up policy."""

from __future__ import annotations

from math import isfinite
from pathlib import Path
from typing import Any

from .experiment import run as run_experiment


BOUNDS = {"x": [-5.0, 5.0], "y": [-5.0, 5.0]}


def _valid_bounds(bounds: Any) -> bool:
    try:
        return all(
            BOUNDS[axis][0] <= float(bounds[axis][0]) < float(bounds[axis][1]) <= BOUNDS[axis][1]
            for axis in BOUNDS
        )
    except (KeyError, IndexError, TypeError, ValueError):
        return False


class P0Plugin:
    experiment_id = "toy-optimization"
    scope_note = "This synthetic workflow demo does not test a real-world scientific hypothesis."
    max_evaluations = 2_000

    def review_methods(self, intake: dict[str, Any], trials: int) -> dict[str, Any]:
        method = intake["proposed_method"].lower()
        supported = any(
            phrase in method
            for phrase in ("random search", "uniform random", "uniform sampling", "randomly sample")
        )
        return {
            "status": "eligible" if supported else "needs_revision",
            "checks": {"supported_method": supported},
            "findings": (
                ["The request matches P0's bounded uniform-search plugin.",
                 "This workflow benchmark does not test a real-world scientific hypothesis."]
                if supported else ["P0 requires a uniform random-search method."]
            ),
        }

    def suggest_next_step(self, previous_run: dict[str, Any]) -> dict[str, Any]:
        metrics = previous_run.get("metrics", {})
        parameters = previous_run.get("parameters", {})
        try:
            center = {axis: float(metrics[f"best_{axis}"]) for axis in BOUNDS}
            prior_bounds = parameters.get("search_bounds", BOUNDS)
            if not _valid_bounds(prior_bounds) or not all(isfinite(value) for value in center.values()):
                raise ValueError("Invalid prior bounds or best point.")
            bounds = {}
            for axis, (global_low, global_high) in BOUNDS.items():
                low, high = (float(value) for value in prior_bounds[axis])
                radius = max((high - low) / 4.0, 0.05)
                bounds[axis] = [
                    round(max(global_low, center[axis] - radius), 12),
                    round(min(global_high, center[axis] + radius), 12),
                ]
            if not _valid_bounds(bounds):
                raise ValueError("The follow-up region is empty.")
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError("Previous P0 run lacks valid best-point evidence.") from error
        return {
            "agent": "next_step_proposer", "status": "complete",
            "strategy": "local_uniform_refinement", "search_bounds": bounds,
            "rationale": (
                "Center the next uniform-search batch on the previous best observed point and "
                "halve each interval width, while keeping the search inside the toy domain."
            ),
            "based_on_run_id": previous_run["run_id"],
        }

    def design_protocol(
        self, intake: dict[str, Any], methods_review: dict[str, Any],
        trials: int, seed: int, suggestion: dict[str, Any] | None,
    ) -> dict[str, Any]:
        return {
            "experiment_id": self.experiment_id,
            "objective": "f(x, y) = (x - 2.5)^2 + (y + 1.5)^2",
            "known_optimum": {"x": 2.5, "y": -1.5, "value": 0.0},
            "method": (
                "Uniform random search inside bounds proposed from the previous best point."
                if suggestion else "Uniform random search over x and y in [-5, 5]."
            ),
            "search_bounds": suggestion["search_bounds"] if suggestion else BOUNDS,
            "trials": trials, "seed": seed,
            "metrics": ["best_objective", "best_x", "best_y", "evaluations", "runtime_seconds"],
            "expected_outputs": ["results.csv", "manifest.json", "report.md", "plan.json"],
            "resource_limits": {"max_evaluations": self.max_evaluations, "network_access": False},
            "request_hypothesis": intake["hypothesis"],
            "request_method": intake["proposed_method"],
            "methods_review_status": methods_review["status"],
        }

    def protocol_checks(
        self, intake: dict[str, Any], methods_review: dict[str, Any],
        protocol: dict[str, Any], suggestion: dict[str, Any] | None,
    ) -> dict[str, bool]:
        return {
            "search_bounds_bounded": _valid_bounds(protocol.get("search_bounds")),
            "resource_limit_fixed": protocol.get("resource_limits") == {
                "max_evaluations": self.max_evaluations, "network_access": False
            },
        }

    def run(self, protocol: dict[str, Any], output_dir: Path) -> dict[str, float]:
        return run_experiment(
            trials=int(protocol["trials"]), seed=int(protocol["seed"]),
            output_dir=output_dir, search_bounds=protocol["search_bounds"],
        )

    def analyze_results(self, metrics: dict[str, float], plan: dict[str, Any]) -> str:
        protocol = plan["protocol"]
        lineage, prior = plan.get("lineage", {}), plan.get("previous_run")
        followup = (
            f"This is iteration {lineage.get('iteration', 1)} of campaign "
            f"{lineage.get('campaign_id', 'untracked')}; it follows run {prior['run_id']}. "
            f"The approved suggestion searched within {protocol['search_bounds']}.\n\n"
            if prior else "This is the initial run in its campaign.\n\n"
        )
        return (
            "## Observations\n\n"
            f"Uniform random search evaluated {int(metrics['evaluations'])} candidates with seed "
            f"{int(protocol['seed'])} within bounds {protocol['search_bounds']}. The best observed "
            f"objective was {metrics['best_objective']:.8g} at "
            f"(x={metrics['best_x']:.6g}, y={metrics['best_y']:.6g}).\n\n"
            f"{followup}## Interpretation and limits\n\n"
            "The known minimum is 0 at (2.5, -1.5). This result describes only the bounded "
            "synthetic search; another seed or budget may produce a different best point.\n"
        )


PLUGIN = P0Plugin()
