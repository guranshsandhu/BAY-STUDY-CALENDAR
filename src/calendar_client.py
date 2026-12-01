"""Create study events on an explicitly selected Google Calendar."""
import hashlib
from datetime import datetime, timedelta, timezone
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from src.planner import ACTIONS

SCOPES = ["https://www.googleapis.com/auth/calendar.events.owned"]
ROOT = Path(__file__).resolve().parents[1]


def calendar_service():
    token = ROOT / "token.json"
    credentials = Credentials.from_authorized_user_file(str(token), SCOPES) if token.exists() else None
    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())
    if not credentials or not credentials.valid:
        client = ROOT / "credentials.json"
        if not client.is_file():
            raise FileNotFoundError("Add the desktop OAuth credentials.json in the project root.")
        flow = InstalledAppFlow.from_client_secrets_file(str(client), SCOPES)
        credentials = flow.run_local_server(port=0)
    token.write_text(credentials.to_json(), encoding="utf-8")
    return build("calendar", "v3", credentials=credentials)


def add_study_session(service, calendar_id, action, start):
    if action == "rest":
        return None
    if not calendar_id.strip() or start.utcoffset() is None:
        raise ValueError("Select a calendar ID and a timezone-aware start time.")
    start = start.astimezone(timezone.utc)
    if start <= datetime.now(timezone.utc):
        raise ValueError("Choose a study start time in the future.")
    end = start + timedelta(hours=ACTIONS[action]["hours"])
    event_id = hashlib.sha256(f"study-planner|{action}|{start.isoformat()}".encode()).hexdigest()
    events = service.events()
    try:
        return events.get(calendarId=calendar_id, eventId=event_id).execute()
    except HttpError as error:
        if error.resp.status != 404:
            raise
    conflicts = events.list(
        calendarId=calendar_id, timeMin=start.isoformat(), timeMax=end.isoformat(),
        singleEvents=True, maxResults=250,
    )
    while conflicts is not None:
        page = conflicts.execute()
        if any(event.get("transparency") != "transparent" for event in page.get("items", [])):
            raise ValueError("This study block overlaps an event on the selected calendar.")
        conflicts = events.list_next(conflicts, page)
    event = {
        "id": event_id, "summary": f"Study Planner | {ACTIONS[action]['label']}",
        "start": {"dateTime": start.isoformat()},
        "end": {"dateTime": end.isoformat()},
    }
    try:
        return events.insert(calendarId=calendar_id, body=event).execute()
    except HttpError as error:
        if error.resp.status != 409:
            raise
        return events.get(calendarId=calendar_id, eventId=event_id).execute()
