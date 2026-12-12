# Google Calendar setup

1. Enable the Google Calendar API in a Google Cloud project.
2. Configure the Google Auth Platform consent screen and add your account as a test user if the app is in testing.
3. Create a Desktop app OAuth client and save the downloaded file as `credentials.json` in the project root.
4. Create a dedicated calendar that your Google account owns. Copy its calendar ID from Settings and sharing.
5. Run Streamlit locally. Choose a profile with a study recommendation, enter the calendar ID, and select a future start time and IANA time zone such as `America/Vancouver`.
6. Click **Add study session to Google Calendar** and approve the browser prompt on first use.

The app requests permission to manage owned calendar events and keeps the local OAuth token in `token.json`. Both JSON files are ignored by Git. The app checks for overlapping busy events on the selected calendar and uses a stable event ID for repeat submissions of the same action and start time. A rest day adds no event.

## Repeat the one-hour acceptance test

Select Advanced student and keep the stress penalty at 30. Confirm that Light review wins with 81.00 points. Enter your owned test calendar ID, choose a free future hour before the exam and use America/Vancouver. After saving, open the event and verify that “Study Planner | Light review” starts at the chosen local time and ends exactly one hour later. This creates a real event on the selected calendar.

If sign-in is blocked in testing mode, check the signed-in address against the project's test user list. On Windows, check the filename with `Test-Path .\credentials.json` from the repository root. Keep credentials and tokens private.
