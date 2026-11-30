import re

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

from calculator_tool import calculator
from datetime_tool import current_datetime
from notepad_tool import write_notepad
from file_search_tool import search_files
from file_creation_tool import create_text_file
from system_info_tool import system_information
from memory_tools import remember_fact, search_memory
from rag_tool import university_search
from calendar_tools import todays_schedule
from calendar_create_tool import create_calendar_event


llm = ChatOllama(
    model="llama3.2:3b",
    base_url="http://localhost:11434",
    temperature=0,
)

user_request = input("Enter your request: ").strip()
request = user_request.lower().replace("’", "'")

is_handbook_request = request.startswith("handbook:")
is_schedule_request = request.startswith("schedule:")
is_save_request = bool(re.match(r"^remember\b", request))
is_event_request = request.startswith("event:")

is_personal_question = bool(
    re.match(r"^(what is my|what's my|what are my)\b", request)
    or re.match(r"^what course (am i|do i)\b", request)
)

is_notepad_request = bool(
    re.match(r"^(open|write|type)\b", request)
    and "notepad" in request
)

is_file_creation = bool(
    re.match(r"^create\b", request)
    and re.search(r"\bfile\b", request)
)

is_calculation = bool(re.match(r"^calculate\b", request))


# Restrict the available tools according to the request.
if is_handbook_request:
    available_tools = {"university_search": university_search}
    task_instruction = (
        "Use university_search to answer the handbook question. "
        "Pass the complete question after 'Handbook:' as the question "
        "argument, preserving the programme name."
    )

elif is_schedule_request:
    available_tools = {"todays_schedule": todays_schedule}
    task_instruction = (
        "Use todays_schedule for requests to check today's calendar. "
        "This tool only reads today's events in Sri Lanka time. "
        "If the user asks for another date or to change events, "
        "explain that this route only supports reading today's schedule."
    )

elif is_save_request:
    available_tools = {"remember_fact": remember_fact}
    task_instruction = "Save the user-provided fact using remember_fact."

elif is_event_request:
    available_tools = {"create_calendar_event": create_calendar_event}
    task_instruction = (
        "Use create_calendar_event to propose a calendar event. "
        "Extract title, date, start_time and end_time from the request. "
        "Use YYYY-MM-DD for date and HH:MM in 24-hour format for times. "
        "All times are Sri Lanka time. "
        "Convert explicit AM/PM times correctly. "
        "Require an explicit date including the year. "
        "If a required detail is missing or ambiguous, ask for it "
        "instead of guessing or calling the tool. "
        "The tool itself asks the user for confirmation."
    )

elif is_personal_question:
    available_tools = {"search_memory": search_memory}
    task_instruction = "Retrieve the requested personal fact using search_memory."

elif is_notepad_request:
    available_tools = {"write_notepad": write_notepad}
    task_instruction = "Write the requested text using write_notepad."

elif is_file_creation:
    available_tools = {"create_text_file": create_text_file}
    task_instruction = "Create the requested text file using create_text_file."

elif is_calculation:
    available_tools = {"calculator": calculator}
    task_instruction = "Enter the requested calculation using calculator."

else:
    available_tools = {
        "search_memory": search_memory,
        "current_datetime": current_datetime,
        "search_files": search_files,
        "system_information": system_information,
    }

    task_instruction = (
        "Choose the appropriate information-retrieval tool. "
        "For university handbook questions, ask the user to start "
        "their request with 'Handbook:'. "
        "For unavailable actions, ask the user to start with Remember, "
        "Calculate, Open Notepad, or Create a file, as appropriate."
    )


instructions = (
    task_instruction
    + " Select exactly one tool when the required information is present. "
    "For memory keys, use 'name' for name, 'course' for course, "
    "and 'favourite_colour' for favourite or favorite colour. "
    "Use the same keys when saving and retrieving. "
    "Preserve the user's fact value, filename and content exactly. "
    "Never invent personal facts or document facts. "
    "For file search, provide directory and pattern, such as '*.pdf'. "
    "For file creation, provide directory, filename and content. "
    "If required information is missing, ask for it."
)

messages = [
    SystemMessage(content=instructions),
    HumanMessage(content=user_request),
]

print("\nAvailable tools:", ", ".join(available_tools))
print("Selecting a tool...")

llm_with_tools = llm.bind_tools(list(available_tools.values()))
response = llm_with_tools.invoke(messages)

if not response.tool_calls:
    print("\nNo tool was run.")

    if is_save_request:
        print("Nothing was saved.")
    elif is_personal_question:
        print("Memory was not searched; no fact has been verified.")
    elif is_handbook_request:
        print("The handbook was not searched; no answer has been verified.")
    else:
        print("Agent:", response.content)

elif len(response.tool_calls) != 1:
    print("\nPlease request one action at a time. No tools were run.")

else:
    tool_call = response.tool_calls[0]
    tool_name = tool_call["name"]
    arguments = tool_call["args"]

    print("Requested tool:", tool_name)
    print("Arguments:", arguments)

    if tool_name not in available_tools:
        print("\nBlocked: that tool is not available for this request.")

    else:
        try:
            tool_result = available_tools[tool_name].invoke(arguments)
        except Exception as error:
            tool_result = f"Tool failed: {error}"

        # Display the actual result returned by the tool.
        print("\nAgent:")
        print(tool_result)
