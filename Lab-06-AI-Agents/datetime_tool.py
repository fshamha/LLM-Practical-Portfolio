from datetime import datetime
from langchain.tools import tool


@tool
def current_datetime() -> str:
    """Return the current local date, time and timezone of this computer."""
    now = datetime.now().astimezone()

    return now.strftime(
        "Date: %A, %d %B %Y | Time: %H:%M:%S | UTC offset: %z"
    )


if __name__ == "__main__":
    result = current_datetime.invoke({})
    print(result)
