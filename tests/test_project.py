import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import MagicMock

from googleapiclient.errors import HttpError
from httplib2 import Response
from streamlit.testing.v1 import AppTest

from src.calendar_client import add_study_session
from src.planner import choose_action

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "data/scenarios.json").read_text())


class ProjectTests(unittest.TestCase):
    def test_change_only_difficulty(self):
        evidence = dict(CASES[1]["evidence"])
        for count, expected in enumerate(["review", "intensive", "intensive", "intensive"]):
            for index in range(3):
                evidence[f"Concept{index + 1}Difficulty"] = "hard" if index < count else "easy"
            with self.subTest(count=count):
                self.assertEqual(choose_action(evidence), expected)

    def test_profile_selection(self):
        app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
        for case, label in zip(CASES, ["Intensive study", "Light review", "Rest day"], strict=True):
            app.selectbox[0].select(case["name"]).run()
            self.assertFalse(app.exception)
            self.assertIn(label, app.subheader[0].value)

    def test_calendar_decisions(self):
        start = datetime.now(timezone.utc) + timedelta(days=1)
        for case, hours in zip(CASES, [5, 1, 0], strict=True):
            with self.subTest(profile=case["name"]):
                service = MagicMock()
                events = service.events.return_value
                events.get.return_value.execute.side_effect = HttpError(Response({"status": "404"}), b"")
                events.list.return_value.execute.return_value = {"items": []}
                events.list_next.return_value = None
                action = choose_action(case["evidence"])
                add_study_session(service, "test", action, start)
                if hours == 0:
                    service.events.assert_not_called()
                    continue
                body = events.insert.call_args.kwargs["body"]
                self.assertEqual(datetime.fromisoformat(body["end"]["dateTime"]), start + timedelta(hours=hours))
                events.get.return_value.execute.side_effect = None
                events.get.return_value.execute.return_value = body
                self.assertEqual(add_study_session(service, "test", action, start), body)
                events.insert.assert_called_once()

    def test_busy_slot(self):
        service = MagicMock()
        events = service.events.return_value
        events.get.return_value.execute.side_effect = HttpError(Response({"status": "404"}), b"")
        events.list.return_value.execute.return_value = {"items": [{"transparency": "opaque"}]}
        with self.assertRaisesRegex(ValueError, "overlaps"):
            add_study_session(service, "test", "review", datetime.now(timezone.utc) + timedelta(days=1))
        events.insert.assert_not_called()
