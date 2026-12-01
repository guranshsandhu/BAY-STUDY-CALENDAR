"""Discrete Bayesian network with handcrafted probabilities."""
from itertools import product

from pgmpy.factors.discrete import TabularCPD
from pgmpy.models import DiscreteBayesianNetwork


VARIABLES = {
    "Concept1Difficulty": ["easy", "hard"],
    "Concept2Difficulty": ["easy", "hard"],
    "Concept3Difficulty": ["easy", "hard"],
    "Mastery": ["low", "high"],
    "CurrentStress": ["low", "high"],
    "DaysRemaining": ["near", "far"],
    "StudyAction": ["intensive", "review", "rest"],
    "ExamSuccess": ["false", "true"],
    "ResultingStress": ["low", "high"],
}
EDGES = [(v, "ExamSuccess") for v in
         ["Concept1Difficulty", "Concept2Difficulty", "Concept3Difficulty",
          "Mastery", "DaysRemaining", "StudyAction"]] + [
         (v, "ResultingStress") for v in
         ["CurrentStress", "DaysRemaining", "StudyAction"]]

def success_probability(d1, d2, d3, mastery, days, action):
    hard_count = (d1, d2, d3).count("hard")
    baseline = 0.62 + 0.20 * (mastery == "high")
    baseline -= 0.09 * hard_count + 0.10 * (days == "near")
    review_gain = 0.05 + 0.025 * hard_count
    intensive_gain = 0.09 + 0.055 * hard_count + 0.05 * (mastery == "low")
    return min(0.97, baseline + {
        "rest": 0.0, "review": review_gain, "intensive": intensive_gain,
    }[action])


def stress_probability(current, days, action):
    baseline = 0.08 + 0.40 * (current == "high") + 0.13 * (days == "near")
    added = {"rest": 0.0, "review": 0.12, "intensive": 0.35}[action]
    if current == "high" and action != "rest":
        added += 0.15
    return min(0.98, baseline + added)


def outcome_cpd(outcome, probability):
    parents = [parent for parent, child in EDGES if child == outcome]
    probabilities = [
        probability(*states)
        for states in product(*(VARIABLES[parent] for parent in parents))
    ]
    return TabularCPD(
        outcome, 2, [[1 - p for p in probabilities], probabilities],
        evidence=parents,
        evidence_card=[len(VARIABLES[parent]) for parent in parents],
        state_names={name: VARIABLES[name] for name in [outcome, *parents]},
    )


def build_model():
    model = DiscreteBayesianNetwork(EDGES)
    for node in model.nodes():
        if model.get_parents(node):
            continue
        states = VARIABLES[node]
        model.add_cpds(TabularCPD(
            node, len(states), [[1 / len(states)] for _ in states],
            state_names={node: states},
        ))
    model.add_cpds(
        outcome_cpd("ExamSuccess", success_probability),
        outcome_cpd("ResultingStress", stress_probability),
    )
    model.check_model()
    return model
