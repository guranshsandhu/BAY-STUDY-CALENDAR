"""Verify the network and recommendations for the bundled scenarios."""
import json
from math import isclose
from pathlib import Path

from src.bayes_model import build_model
from src.planner import best_action, evaluate_actions

assert build_model().check_model()
scenarios = json.loads((Path(__file__).parent / "data/scenarios.json").read_text())
for scenario, expected in zip(scenarios, ("intensive", "review", "rest"), strict=True):
    scores = evaluate_actions(scenario["evidence"])
    action = best_action(scores)
    assert action == expected, (scenario["name"], action)
    for score in scores.values():
        assert isclose(
            score["expected_utility"],
            100 * score["exam_success"] - 30 * score["high_stress"],
        )
    print(f"{scenario['name']}: {action} (EU {scores[action]['expected_utility']:.2f})")

assert best_action(evaluate_actions(scenarios[-1]["evidence"], stress_weight=0)) == "intensive"
print("Network, scenario recommendations, and stress sensitivity checks passed.")
