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
