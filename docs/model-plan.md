# Bayesian model and decision rule

The network has six observed inputs. Three concept difficulties each take easy or hard. Mastery and current stress each take low or high. Days remaining takes near for 0–7 days and far for 8 or more days. The controlled root StudyAction takes intensive, review, or rest. Its uniform prior and the uniform input priors serve as defaults. The planner observes all six inputs and fixes the action for each query.

The difficulty nodes, mastery, days remaining, and action are parents of ExamSuccess. Current stress, days remaining, and action are parents of ResultingStress.

## Handcrafted conditional probabilities

Exam success starts at 0.62. High mastery adds 0.20. Each hard concept subtracts 0.09 and a near exam subtracts 0.10. Review adds 0.05 plus 0.025 per hard concept. Intensive study adds 0.09 plus 0.055 per hard concept and adds 0.05 for low mastery. Rest leaves the baseline in place. The probability is capped at 0.97. The larger benefit of intensive study models the extra preparation available for a student with difficult material or low mastery.

High resulting stress starts at 0.08. High current stress adds 0.40 and a near exam adds 0.13. Review adds 0.12 and intensive study adds 0.35. Either study action adds another 0.15 when current stress is high, reflecting the additional burden on already stressed students. The probability is capped at 0.98.

Each conditional table enumerates every parent combination and gives the complementary outcome probability as one minus the stated value. The parameters are illustrative modeling assumptions. They have not been estimated from student data.

## Inference and utility

For each candidate action, pgmpy VariableElimination queries the joint posterior of ExamSuccess and ResultingStress under the supplied evidence and action. Utility awards 100 points for success and subtracts 30 points for high stress by default. Expected utility weights all four joint outcomes by their probabilities. The planner picks the highest expected utility and resolves ties in favor of fewer study hours.

The scenario check exercises all three recommendations and confirms that dropping the stress penalty changes the stressed profile to intensive study. The interface exposes the input settings and stress penalty for further comparisons.
