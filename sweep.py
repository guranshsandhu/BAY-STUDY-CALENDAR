"""Reproduce the report's full-factorial experiment at stress penalty 30."""
import argparse
import csv
from collections import Counter
from itertools import product
from pathlib import Path

from src.bayes_model import VARIABLES
from src.planner import best_action, evaluate_actions

INPUTS = ("Concept1Difficulty", "Concept2Difficulty", "Concept3Difficulty",
          "Mastery", "CurrentStress", "DaysRemaining")
EXPECTED = {"intensive": 56, "review": 2, "rest": 6}
REFERENCE = Path(__file__).resolve().parent / "data" / "sweep.csv"


def run():
    rows = []
    for states in product(*(VARIABLES[key] for key in INPUTS)):
        evidence = dict(zip(INPUTS, states, strict=True))
        scores = evaluate_actions(evidence, stress_weight=30)
        utilities = {f"{key}_EU": format(value["expected_utility"], ".2f")
                     for key, value in scores.items()}
        rows.append({**evidence, **utilities, "decision": best_action(scores)})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="Write results to a new CSV file")
    args = parser.parse_args()
    rows = run()
    counts = Counter(row["decision"] for row in rows)
    print(f"{len(rows)} combinations: {dict(counts)}")
    if args.export:
        with args.export.open("x", newline="", encoding="utf-8") as output:
            writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    if counts != EXPECTED or len({tuple(r[k] for k in INPUTS) for r in rows}) != 64:
        raise SystemExit("Coverage or decision counts differ from the report.")
    with REFERENCE.open(newline="", encoding="utf-8") as source:
        if rows != list(csv.DictReader(source)):
            raise SystemExit("Scores or decisions differ from data/sweep.csv.")
    print("PASS: all 64 rows match the reference scores and decisions.")


if __name__ == "__main__":
    main()
