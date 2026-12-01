# Bayesian Study Calendar
Guransh Sandhu · COSC 329 · Individual project

## Decision and scope

Given an exam date and a student's current preparation, should the student study for five hours, review for one hour, or rest? The planner makes one decision at a time. Changing the date, concept difficulties, mastery, or stress in Streamlit recalculates all three scores. The student confirms the start time before saving a study session to Google Calendar. Rest leaves the day free of new planner events.

## Network and inference

Six observations describe the student: three separate easy/hard concept ratings, overall mastery, current stress, and days remaining (near through day seven, far thereafter). StudyAction is a controlled root. Its three states represent the alternatives. ExamSuccess and ResultingStress are the two outcomes, bringing the network to nine variables.

Concept difficulty, mastery, time remaining, and action influence success. Current stress, time remaining, and action influence resulting stress. For each action, pgmpy's VariableElimination computes the joint distribution of the two outcomes given the six observations and that action. Each of the four outcome pairs earns 100 points for success and loses 30 points for high stress. The planner weights each payoff by its joint probability, sums the four terms, and chooses the largest expected utility. A tie favors fewer study hours.

The conditional probability tables are handcrafted. For example, the baseline success probability for high mastery, three easy concepts, and a distant exam is 0.82. Review raises it to 0.87. With low current stress, review gives a 0.20 chance of high resulting stress. Its expected utility is therefore 100 × 0.87 − 30 × 0.20 = 81. The [parameter specification](model-plan.md) explains how to reproduce every table entry. All experiments use simulated inputs. No model training or student records were involved.

## Results and discussion

| Simulated student | Five hours | One hour | Rest | Decision |
| --- | ---: | ---: | ---: | --- |
| Struggling | 38.70 | 27.60 | 18.70 | Five hours |
| Advanced | 78.10 | 81.00 | 79.60 | One hour |
| Highly stressed | 58.10 | 58.00 | 58.60 | Rest |

Each cell is an expected utility in points. The struggling student's three hard concepts, low mastery, and near exam produce a large benefit from studying. The advanced student's smaller gain from intensive study does not outweigh the added stress.

To isolate concept difficulty, hold mastery high, current stress low, and the exam more than seven days away. With three easy concepts, review beats intensive study by 2.90 points. Change just one concept to hard and intensive study scores 74.60 versus 74.50 for review. The model switches actions, though its advantage is only 0.10 points. This controlled comparison establishes that difficulty itself can change the decision.

The stressed profile also gives a close result. Rest wins by 0.50 points over intensive study. Removing the stress penalty reverses that decision. The simulated results demonstrate the consequences of the assumptions. Measuring actual exam outcomes, eliciting student-specific stress preferences, or representing mastery separately by concept would help assess whether the recommendations fit real students.

## Verification and limitations

The [scenario data](../data/scenarios.json), [model checks](../setup_check.py), and [application tests](../tests/test_project.py) accompany the implementation. The pass criteria are valid probability tables, correct expected utilities, the three expected decisions, a change under controlled difficulty and stress-weight tests, matching UI recommendations, and calendar requests with the expected duration and conflict and duplicate handling. These criteria evaluate implementation behavior. Predictive accuracy would require observed outcomes.

The Google API client supports local desktop OAuth and writes to an owned calendar. Integration tests use a simulated API response. A live write to an authorized calendar still needs verification. The planner handles one upcoming exam and one session per decision. It does not optimize a multi-exam timetable.
