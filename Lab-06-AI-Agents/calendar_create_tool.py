from datetime import datetime
from uuid import uuid4

from langchain.tools import tool

from calendar_auth import get_calendar_service, SRI_LANKA_TZ


@tool
def create_calendar_event(
    title: str,
    date: str,
    start_time: str,
    end_time: str,
) -> str:
    """Create a same-day event in the user's primary Google Calendar.

    Requires interactive user confirmation before saving.
    date: YYYY-MM-DD.
    start_time and end_time: HH:MM in 24-hour Sri Lanka time.
    Creates an event without attendees.
    """
    title = title.strip()

    if not title or any(ord(character) < 32 for character in title):
        return "Provide a non-empty, single-line event title."

    try:
        start = datetime.strptime(
            f"{date} {start_time}", "%Y-%m-%d %H:%M"
        ).replace(tzinfo=SRI_LANKA_TZ)

        end = datetime.strptime(
            f"{date} {end_time}", "%Y-%m-%d %H:%M"
        ).replace(tzinfo=SRI_LANKA_TZ)

    except ValueError:
        return "Use date YYYY-MM-DD and times HH:MM in 24-hour format."

    if end <= start:
        return "The end time must be after the start time on the same day."

    if start <= datetime.now(SRI_LANKA_TZ):
        return "Choose a start date and time in the future."

    service = get_calendar_service()

    # Build the exact event that will be submitted.
    event_body = {
        "id": uuid4().hex,
        "summary": title,
        "start": {
            "dateTime": start.isoformat(),
            "timeZone": "Asia/Colombo",
        },
        "end": {
            "dateTime": end.isoformat(),
            "timeZone": "Asia/Colombo",
        },
    }

    print("\n--- Review proposed event ---")
    print("Calendar: primary")
    print("Title:", title)
    print("Date:", start.strftime("%A, %d %B %Y"))
    print("Start:", start.strftime("%I:%M %p"))
    print("End:", end.strftime("%I:%M %p"))
    print("Timezone: Asia/Colombo (UTC+05:30)")
    print("Attendees: none")
    print("Existing-event conflicts have not been checked.")

    confirmation = input(
        "\nType yes to create this event, or anything else to cancel: "
    ).strip().lower()

    if confirmation != "yes":
        return "Cancelled. No event was created."

    try:
        created = service.events().insert(
            calendarId="primary",
            body=event_body,
        ).execute()

    except Exception as error:
        return (
            f"Creation could not be confirmed: {error}\n"
            "Check Google Calendar before retrying, because a request "
            "can sometimes succeed even if its response is interrupted."
        )

    return (
        f"Created event: {created.get('summary', title)}\n"
        f"Start: {start.isoformat()}\n"
        f"End: {end.isoformat()}\n"
        f"Link: {created.get('htmlLink', 'Not returned')}"
    )


if __name__ == "__main__":
    details = {
        "title": input("Event title: "),
        "date": input("Date (YYYY-MM-DD): "),
        "start_time": input("Start time (HH:MM, 24-hour): "),
        "end_time": input("End time (HH:MM, 24-hour): "),
    }

    print(create_calendar_event.invoke(details))
