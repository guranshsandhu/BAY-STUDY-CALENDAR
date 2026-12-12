# Bayesian Study Calendar

COSC 329 project by [Guransh Sandhu (@guranshsandhu)](https://github.com/guranshsandhu).

The planner uses a nine-variable Bayesian network to compare a five-hour study block, a one-hour review, and a rest day. It estimates exam success and resulting stress, then recommends the action with the highest expected utility.

## Project and bug status

The planner, Streamlit interface and Google Calendar integration are implemented. The [report](docs/report.md) covers the model, experiments and limitations. All four automated tests passed. The live Calendar check saved a one-hour light review on December 13, 2026, from 5 to 6 PM in Vancouver. The submitted PDF shows the confirmation and event on page 4.

**Known limitations.** No failures occurred in the documented checks. The app handles one exam and uses one mastery rating. It accepts an exam date without an exam time, so verify that a session ends before the exam. A valid desktop OAuth configuration is required only to save a real event.

## Run locally

Clone the repository and open its root folder. Use Python 3.12. The following commands install the dependencies, check the model, run the tests, reproduce the experiment and launch Streamlit. No Google account is needed for these steps.

```sh
git clone https://github.com/guranshsandhu/BAY-STUDY-CALENDAR.git
cd BAY-STUDY-CALENDAR
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe setup_check.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe sweep.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### macOS or Linux

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python setup_check.py
python -m unittest discover -s tests -v
python sweep.py
python -m streamlit run app.py
```

## Demonstrate the planner

Choose each student profile and compare the three actions in the utility table.

| Profile | Default recommendation | Expected utility |
| --- | --- | ---: |
| Struggling | Intensive study | 38.70 |
| Advanced | Light review | 81.00 |
| Highly stressed | Rest day | 58.60 |

Set the stress penalty to zero for the highly stressed profile to see the recommendation change to intensive study. These results come from handcrafted probabilities for simulated profiles.

For the Calendar demo, configure a desktop OAuth client and select a study session on a dedicated calendar. A rest recommendation adds no event. See the [Calendar setup](docs/calendar-setup.md), [model design](docs/model-plan.md), and [project timeline](docs/timeline.md).

## AI assistance

ChatGPT assisted with the Week 8 scaffold and the implementation and documentation of the Bayesian model, planner interface, and calendar integration.

## Submission materials and status

- [Individual project report and discussion](docs/report.md)
- [Five-minute class presentation](docs/COSC329_Project_Presentation.mp4)
- [Short project demonstration](docs/Bayesian_Study_Calendar_Demo.mp4)
- [Original project milestones](docs/timeline.md)

| Planned feature | Implementation and data |
| --- | --- |
| Define the Bayesian network and handcrafted CPTs | `src/bayes_model.py` and [parameter rationale](docs/model-plan.md) |
| Infer outcomes and rank actions | `src/planner.py` |
| Compare profiles and explore sensitivity | `app.py` and [three scenario inputs](data/scenarios.json) |
| Schedule a study session | `src/calendar_client.py` and [OAuth setup](docs/calendar-setup.md) |
| Reproduce results and check integrations | `setup_check.py` and [application tests](tests/test_project.py) |
| Reproduce the full input experiment | [sweep.py](sweep.py) and [64 input combinations with scores](data/sweep.csv) |

## How to check the results

| Check | Passing result |
| --- | --- |
| [Model checks](setup_check.py) | Valid probability tables, expected utilities equal 100 times success probability minus 30 times high-stress probability, all three preset decisions match, and zero penalty changes the stressed decision to intensive study. |
| [Four automated tests](tests/test_project.py) | The runner prints OK. Tests cover difficulty changes, all Streamlit presets, calendar durations, rest, duplicate prevention and busy slots using simulated Calendar responses. |
| [Full experiment](sweep.py) | 64 unique profiles, with 56 intensive, 2 review and 6 rest decisions. Every decision and all 192 scores rounded to two decimals match the CSV. |
| [Manual Calendar test](docs/calendar-setup.md) | The app confirms the save and Google Calendar displays the matching title, date and one-hour interval. |

To export another run, use `python sweep.py --export results.csv` with an unused filename in the activated environment. The reference CSV records model outputs for regression testing. These simulations do not measure accuracy on real students.
