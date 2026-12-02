# Bayesian Study Calendar

COSC 329 project by [Guransh Sandhu (@guranshsandhu)](https://github.com/guranshsandhu).

The planner uses a nine-variable Bayesian network to compare a five-hour study block, a one-hour review, and a rest day. It estimates exam success and resulting stress, then recommends the action with the highest expected utility.

## Run locally

Create a Python 3.12 virtual environment and activate it, then run:

```sh
python -m pip install -r requirements.txt
python setup_check.py
python -m streamlit run app.py
```

On Windows PowerShell, create the environment with `py -3.12 -m venv .venv`. If activation is unavailable, replace `python` in the commands above with `.\.venv\Scripts\python.exe`.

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

From the repository root, after installing dependencies, run both checks:

```sh
python setup_check.py
python -m unittest discover -s tests -v
```

The first checks probability tables, all three profile decisions, expected utilities and stress sensitivity. The second checks a difficulty-only comparison, Streamlit profile changes, and mocked calendar insertion, duration, duplicate suppression, rest and busy slots. Success means both commands exit with status zero. Google credentials are required only for a live event. The remaining verification item is a live OAuth write. The model assumes one exam and aggregate mastery across the three concepts.
