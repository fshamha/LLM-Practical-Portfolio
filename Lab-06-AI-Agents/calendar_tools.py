from datetime import datetime, timedelta

from langchain.tools import tool

from calendar_auth import get_calendar_service, SRI_LANKA_TZ


@tool
def todays_schedule() -> str:
    """Read today's events from the user's primary Google Calendar.

    Uses Sri Lanka time. Does not create or modify events.
    """
    service = get_calendar_service()

    now = datetime.now(SRI_LANKA_TZ)
    start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=1)

    events = []
    page_token = None

    while True:
        result = service.events().list(
            calendarId="primary",
            timeMin=start.isoformat(),
            timeMax=end.isoformat(),
            timeZone="Asia/Colombo",
            singleEvents=True,
            orderBy="startTime",
            maxResults=100,
            pageToken=page_token,
        ).execute()

        events.extend(result.get("items", []))
        page_token = result.get("nextPageToken")

        if not page_token:
            break

    heading = f"Schedule for {start:%Y-%m-%d} (Sri Lanka time)"

    if not events:
        return f"{heading}\nNo events found in your primary calendar."

    lines = [heading]

    for event in events:
        title = event.get("summary", "(No title)")
        event_start = event["start"]

        if "dateTime" in event_start:
            local_start = datetime.fromisoformat(
                event_start["dateTime"].replace("Z", "+00:00")
            ).astimezone(SRI_LANKA_TZ)

            local_end = datetime.fromisoformat(
                event["end"]["dateTime"].replace("Z", "+00:00")
            ).astimezone(SRI_LANKA_TZ)

            time_label = (
                f"{local_start:%d %b, %I:%M %p} to "
                f"{local_end:%d %b, %I:%M %p}"
            )
        else:
            time_label = (
                f"All-day event, starting {event_start['date']}"
            )

        lines.append(f"- {time_label}: {title}")

    return "\n".join(lines)


if __name__ == "__main__":
    print("Checking today's schedule...")
    print(todays_schedule.invoke({}))
