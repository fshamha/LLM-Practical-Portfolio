import subprocess
import time

import pyautogui
import pygetwindow as gw
from langchain.tools import tool


@tool
def write_notepad(text: str) -> str:
    """Open a new Notepad document and type English text into it.

    Supports basic ASCII characters. Does not save the document.
    """
    # This typing method does not support Sinhala or Tamil characters.
    if not text.isascii():
        return "This tool currently supports basic English/ASCII text only."

    if any(ord(char) < 32 and char not in "\n\t" for char in text):
        return "The text contains unsupported control characters."

    subprocess.Popen(["notepad.exe"])
    time.sleep(2)

    # Find a Notepad window.
    windows = [
        window for window in gw.getWindowsWithTitle("Notepad")
        if window.title.strip().lower().endswith("notepad")
    ]

    if not windows:
        return "Could not find Notepad. No text was typed."

    window = windows[0]

    try:
        if window.isMinimized:
            window.restore()
        window.activate()
    except Exception as error:
        return f"Could not focus Notepad: {error}. No text was typed."

    time.sleep(1)

    active = gw.getActiveWindow()
    active_title = active.title if active else ""

    print("Active window:", repr(active_title))

    if not active_title.strip().lower().endswith("notepad"):
        return "Notepad is not focused. No text was typed."

    # Create a blank document instead of editing an existing one.
    pyautogui.hotkey("ctrl", "n")
    time.sleep(1)

    active = gw.getActiveWindow()
    if not active or not active.title.strip().lower().endswith("notepad"):
        return "Notepad lost focus. No text was typed."

    pyautogui.write(text, interval=0.05)

    return "Sent the text to a new Notepad document. It has not been saved."


if __name__ == "__main__":
    result = write_notepad.invoke({"text": "Hello Students"})
    print(result)
