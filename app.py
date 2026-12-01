"""Evaluate study plans and add the selected session to Google Calendar."""
import json
from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import streamlit as st
from google.auth.exceptions import GoogleAuthError
from googleapiclient.errors import HttpError

from src.bayes_model import VARIABLES
from src.calendar_client import add_study_session, calendar_service
from src.planner import ACTIONS, best_action, days_until_exam, evaluate_actions

st.title("Bayesian Study Planner")
scenarios = json.loads((Path(__file__).parent / "data/scenarios.json").read_text())
presets = {scenario["name"]: scenario["evidence"] for scenario in scenarios}
preset = st.selectbox("Student profile", ["Custom", *presets])
defaults = presets.get(preset, {})
inputs = {
    "Concept1Difficulty": "Concept 1 difficulty",
    "Concept2Difficulty": "Concept 2 difficulty",
    "Concept3Difficulty": "Concept 3 difficulty",
    "Mastery": "Current mastery",
    "CurrentStress": "Current stress",
}
today = date.today()
default_days = 14 if defaults.get("DaysRemaining") == "far" else 3
exam = st.date_input(
    "Upcoming exam date", min_value=today, key=f"exam-{preset}",
    value=today + timedelta(days=default_days),
)
evidence = {
    name: st.selectbox(label, VARIABLES[name], key=f"{preset}-{name}",
                       index=VARIABLES[name].index(defaults.get(name, VARIABLES[name][0])))
    for name, label in inputs.items()
}
evidence["DaysRemaining"] = "near" if days_until_exam(exam.isoformat(), today) <= 7 else "far"
stress_weight = st.slider("Stress penalty", min_value=0, max_value=100, value=30)
scores = evaluate_actions(evidence, stress_weight)
action = best_action(scores)
st.subheader(f"Recommended action · {ACTIONS[action]['label']}")
st.table([
    {"Action": ACTIONS[name]["label"], "Exam success": f"{score['exam_success']:.0%}",
     "High stress": f"{score['high_stress']:.0%}", "Expected utility": round(score["expected_utility"], 2)}
    for name, score in scores.items()
])
if action != "rest":
    with st.form("calendar"):
        calendar_id = st.text_input("Google Calendar ID")
        session_date = st.date_input("Session date", min_value=today, max_value=exam)
        session_time = st.time_input("Start time", value=time(17))
        timezone_name = st.text_input("Time zone", value="America/Vancouver")
        save = st.form_submit_button("Add study session to Google Calendar")
    if save:
        try:
            if not calendar_id.strip():
                raise ValueError("Enter your test calendar ID.")
            start = datetime.combine(session_date, session_time, ZoneInfo(timezone_name))
            if start <= datetime.now(start.tzinfo):
                raise ValueError("Choose a study start time in the future.")
            event = add_study_session(calendar_service(), calendar_id.strip(), action, start)
            st.success("Study session saved.")
            if event.get("htmlLink"):
                st.link_button("Open event", event["htmlLink"])
        except (ValueError, ZoneInfoNotFoundError, OSError, GoogleAuthError, HttpError) as error:
            st.error(f"Could not save the session. {error}")
