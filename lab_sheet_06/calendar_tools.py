
import os
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# File locations
BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

# Permission to view and create calendar events
SCOPES = ["https://www.googleapis.com/auth/calendar.events"]

TIMEZONE = ZoneInfo("Asia/Colombo")


# --------------------------------------------------
# 1. Google Calendar Authentication
# --------------------------------------------------

def get_calendar_service():

    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    if not creds or not creds.valid:

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE), SCOPES
        )

        creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    service = build("calendar", "v3", credentials=creds)

    return service


# --------------------------------------------------
# 2. Tool: Check Today's Schedule
# --------------------------------------------------

def check_today_schedule():

    try:
        service = get_calendar_service()

        now = datetime.now(TIMEZONE)

        start_of_day = now.replace(
            hour=0, minute=0, second=0, microsecond=0
        )

        end_of_day = start_of_day + timedelta(days=1)

        events_result = service.events().list(
            calendarId="primary",
            timeMin=start_of_day.isoformat(),
            timeMax=end_of_day.isoformat(),
            singleEvents=True,
            orderBy="startTime"
        ).execute()

        events = events_result.get("items", [])

        if not events:
            return "There are no events scheduled for today."

        result = ["Today's schedule:"]

        for event in events:

            start = event["start"].get(
                "dateTime", event["start"].get("date")
            )

            result.append(
                f"- {event.get('summary', 'Untitled event')} at {start}"
            )

        return "\n".join(result)

    except Exception as e:
        return f"Calendar error: {e}"


# --------------------------------------------------
# 3. Tool: Create New Calendar Event
# --------------------------------------------------

def create_calendar_event(title, start_time, end_time):

    try:
        service = get_calendar_service()

        event = {
            "summary": title,
            "start": {
                "dateTime": start_time,
                "timeZone": "Asia/Colombo"
            },
            "end": {
                "dateTime": end_time,
                "timeZone": "Asia/Colombo"
            }
        }

        created_event = service.events().insert(
            calendarId="primary",
            body=event
        ).execute()

        return (
            "Event created successfully: "
            + created_event.get("htmlLink", "")
        )

    except Exception as e:
        return f"Calendar error: {e}"


# --------------------------------------------------
# 4. Test the Calendar Connection
# --------------------------------------------------

if __name__ == "__main__":

    print("Connecting to Google Calendar...")

    service = get_calendar_service()

    print("Google Calendar connected successfully!")

    print("\nChecking today's schedule...\n")

    print(check_today_schedule())
