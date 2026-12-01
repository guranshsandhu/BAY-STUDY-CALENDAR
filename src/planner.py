"""Study actions, Bayesian inference, and expected utility."""
from datetime import date
from itertools import product

from pgmpy.inference import VariableElimination

from src.bayes_model import VARIABLES, build_model
ACTIONS = {
    "intensive": {"hours": 5, "label": "Intensive study"},
    "review": {"hours": 1, "label": "Light review"},
    "rest": {"hours": 0, "label": "Rest day"},
}

def days_until_exam(exam_date, today=None):
    return (date.fromisoformat(exam_date) - (today or date.today())).days

def utility(exam_success, high_stress, stress_weight=30):
    return (100 if exam_success else 0) - (stress_weight if high_stress else 0)

def evaluate_actions(evidence, stress_weight=30):
    outcomes = ["ExamSuccess", "ResultingStress"]
    inputs = set(VARIABLES) - {*outcomes, "StudyAction"}
    if set(evidence) != inputs or any(
        value not in VARIABLES[name] for name, value in evidence.items()
    ):
        raise ValueError("Supply a valid state for each of the six student inputs.")
    inference = VariableElimination(build_model())
    scores = {}
    for action in ACTIONS:
        joint = inference.query(
            outcomes, evidence={**evidence, "StudyAction": action},
            show_progress=False,
        )
        success = high_stress = expected = 0.0
        for exam, stress in product(*(VARIABLES[name] for name in outcomes)):
            probability = float(joint.get_value(ExamSuccess=exam, ResultingStress=stress))
            success += probability * (exam == "true")
            high_stress += probability * (stress == "high")
            expected += probability * utility(exam == "true", stress == "high", stress_weight)
        scores[action] = {
            "exam_success": success, "high_stress": high_stress,
            "expected_utility": expected,
        }
    return scores


def best_action(scores):
    return max(
        scores,
        key=lambda action: (
            round(scores[action]["expected_utility"], 10), -ACTIONS[action]["hours"]
        ),
    )


def choose_action(evidence, stress_weight=30):
    return best_action(evaluate_actions(evidence, stress_weight))
