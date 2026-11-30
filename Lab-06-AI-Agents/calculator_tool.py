import re
import subprocess
import time

import pyautogui
import pygetwindow as gw
from langchain.tools import tool


@tool
def calculator(expression: str) -> str:
    """Perform a basic calculation using Windows Calculator."""

    expression = (
        expression.replace(" ", "")
        .replace("\u00d7", "*")
        .replace("\u00f7", "/")
    )

    pattern = r"\d+(?:\.\d+)?[+\-*/]\d+(?:\.\d+)?"

    if not re.fullmatch(pattern, expression):
        return "Invalid calculation. Example: 25*4"

    subprocess.Popen(["calc.exe"])
    time.sleep(4)

    try:
        window = gw.getWindowsWithTitle("Calculator")[0]

        if window.isMinimized:
            window.restore()

        window.activate()
        time.sleep(2)

        operators = {
            "+": "add",
            "-": "subtract",
            "*": "multiply",
            "/": "divide",
            ".": "decimal"
        }

        def calculator_focused():
            active = gw.getActiveWindow()
            return (
                active is not None
                and active.title.strip().lower() == "calculator"
            )

        if not calculator_focused():
            return "Calculator is not focused."

        pyautogui.press("esc")
        time.sleep(0.5)

        for character in expression:

            if not calculator_focused():
                return "Calculation stopped because focus changed."

            pyautogui.press(
                operators.get(character, character)
            )
            time.sleep(0.3)

        if not calculator_focused():
            return "Calculator lost focus."

        pyautogui.press("enter")

        return (
            f"Sent {expression} to Windows Calculator. "
            "Check the displayed result."
        )

    except Exception as error:
        return f"Calculator operation failed: {error}"


if __name__ == "__main__":
    print(calculator.invoke({"expression": "25*4"}))
