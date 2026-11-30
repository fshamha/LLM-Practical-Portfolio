from datetime import datetime, timedelta, timezone
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_PATH = BASE_DIR / "credentials.json"
TOKEN_PATH = BASE_DIR / "token.json"

SCOPES = [
    "https://www.googleapis.com/auth/calendar.events.owned"
]

# Sri Lanka time: UTC+05:30.
SRI_LANKA_TZ = timezone(timedelta(hours=5, minutes=30))


def get_calendar_service():
    """Authenticate and return a Google Calendar API client."""
    credentials = None

    if TOKEN_PATH.exists():
        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_PATH),
            SCOPES,
        )

    if not credentials or not credentials.valid:
        if (
            credentials
            and credentials.expired
            and credentials.refresh_token
        ):
            credentials.refresh(Request())

        else:
            if not CREDENTIALS_PATH.exists():
                raise FileNotFoundError(
                    "Place credentials.json in the project folder."
                )

            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_PATH),
                SCOPES,
            )

            credentials = flow.run_local_server(port=0)

        TOKEN_PATH.write_text(
            credentials.to_json(),
            encoding="utf-8",
        )

    return build("calendar", "v3", credentials=credentials)


def test_today():
    service = get_calendar_service()
    print("\nAuthentication completed.")

    now = datetime.now(SRI_LANKA_TZ)
    start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=1)

    result = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        timeZone="Asia/Colombo",
        singleEvents=True,
        orderBy="startTime",
        maxResults=10,
    ).execute()

    events = result.get("items", [])

    print(f"\nToday's events: {start:%Y-%m-%d} (Sri Lanka time)")
    print("Calendar: primary")

    if not events:
        print("No events found today.")
        return

    for event in events:
        title = event.get("summary", "(No title)")
        event_start = event["start"]

        if "dateTime" in event_start:
            local_start = datetime.fromisoformat(
                event_start["dateTime"].replace("Z", "+00:00")
            ).astimezone(SRI_LANKA_TZ)

            label = local_start.strftime("%d %b, %I:%M %p")
        else:
            label = f"All-day event starting {event_start['date']}"

        print(f"- {label}: {title}")

    if result.get("nextPageToken"):
        print("\nMore events exist; this test displays only the first 10.")


if __name__ == "__main__":
    test_today()
