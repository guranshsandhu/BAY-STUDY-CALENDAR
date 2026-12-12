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

## Full input experiment

The three presets demonstrate all three actions. To see how typical those choices are within the model, [sweep.py](../sweep.py) crosses eight concept difficulty triples with both values of mastery, stress and exam proximity. Each of the 64 inputs receives equal weight. At a stress penalty of 30, five hours wins 56 times (87.5%), review twice (3.1%) and rest six times (9.4%). The [results table](../data/sweep.csv) contains every input, all three expected utilities and the winning action.

The dominance of intensive study was less obvious from the balanced examples. Each hard concept increases the benefit of intensive study, while the utility function places no direct cost on time. For the advanced student with one hard concept, a cost of just 0.10 points per hour would subtract 0.50 from intensive study and 0.10 from review. Review would then win 74.40 to 74.10. A useful next experiment would repeat the sweep at multiple hourly costs and compare the decisions with student preferences. The counts describe the model under equal weighting. They cannot establish how often real students need intensive study.

## Verification and limitations

The [run instructions](../README.md#run-locally) reproduce the following checks on Python 3.12. All four automated tests passed, along with the model checks and full input experiment.

| Evidence | Pass criterion and result |
| --- | --- |
| [Model checks](../setup_check.py) and [profiles](../data/scenarios.json) | The network passed validation, all three decisions matched, the expected utility identity held and removing the stress penalty selected intensive study for the stressed profile. |
| [Difficulty and interface tests](../tests/test_project.py) | Review won with zero hard concepts and intensive study won with one through three. All three preset labels matched in Streamlit without exceptions. |
| [Mock Calendar tests](../tests/test_project.py) | Five-hour and one-hour requests had the expected end times. Rest made no call, repeat submissions avoided duplicate insertion and a busy slot blocked insertion. |
| [Full input experiment](../sweep.py) | All 64 unique cases matched the saved decisions and scores to two decimal places. |

### Live Calendar test

After desktop OAuth authorization, the advanced profile produced a light review session. The selected start was December 13, 2026 at 17:00 in America/Vancouver on the primary calendar. Streamlit reported “Study session saved.” Google Calendar displayed “Study Planner | Light review” from 5 to 6 PM on the selected date. The title, start and duration matched the expected result. Page 4 of the submitted PDF shows both screenshots. The [setup guide](calendar-setup.md) explains how to repeat this test with a future date.

The planner handles one exam and one decision at a time. It uses aggregate mastery and cannot check a session against the exact exam time. The live check covered one review session. The other scheduling cases used simulated API responses.
