# Lab 06 – Building a Tool-Using AI Agent with Ollama

## Objective

The aim of this practical was to build an agent that can understand a request, choose a suitable tool and carry out a task. The agent was extended to remember information, answer university questions and work with Google Calendar. This practical covers Parts A–D.

## Tools and libraries

| Tool | Purpose |
|---|---|
| Python 3.14.5 and LangChain | Build the agent and connect its tools |
| Ollama and Llama 3.2 (3B) | Understand requests and generate handbook answers |
| PyAutoGUI and PyGetWindow | Interact with Windows applications |
| SQLite | Save and retrieve information |
| PyMuPDF and Qwen3 Embedding (0.6B) | Read and search the university handbook |
| Google Calendar API and OAuth | Read the schedule and create events |

## How the agent works

![Agent architecture](architecture/agent_architecture.svg)

The user enters a request in the terminal. The agent makes the relevant tools available, and the language model selects a tool and provides its arguments. The selected tool runs and its actual result is displayed. For handbook questions, the RAG tool generates an answer using retrieved document passages.

## Part A – Calculator and additional tools

The Calculator tool opens Windows Calculator and enters a basic expression automatically. Focus checks help prevent typing into another application. The result is checked on the Calculator screen. The agent also includes five other computer tools.

| Tool | Test result |
|---|---|
| Calculator | 25 × 4 = 100 |
| Date and time | Local date, time and UTC offset returned |
| Notepad | Hello Students entered in a new document |
| File search | 18 Python files found in the project folder |
| File creation | Tool reported creation of a new text file |
| System information | Windows, processor and RAM details returned |

[Calculator result](screenshots/02_calculator_display.png) · [Notepad result](screenshots/05_notepad_display.png) · [File search](screenshots/06_file_search.png) · [System information](screenshots/08_system_information.png)

## Part B – Agent memory

SQLite stores facts as a key and value. The memory tools can save a fact, update an existing fact and retrieve a saved value. Testing used the sample name Alex and the course Data Science. Both were recalled after restarting the program. An unknown favourite colour returned a not-found message instead of an invented answer.

[Saving a fact](screenshots/09_save_name.png) · [Recalling a fact](screenshots/10_recall_name.png) · [Missing memory](screenshots/13_unknown_memory.png)

## Part C – RAG-powered agent

The university handbook is divided into smaller passages and converted into embeddings. The saved index is searched when a request begins with `Handbook:`. When a programme is named, the search is limited to that programme's pages. The retrieved passages are sent to Llama 3.2 to produce an answer with references.

| Question | Observed result |
|---|---|
| Computer Science degree duration | 4 years, page 12 |
| Software Engineering project credits | 6 credits, but the supporting page was not retrieved |
| Artificial Intelligence module code | CS403.3, page 14 |
| Annual tuition fee | Information unavailable in the retrieved passages |

The credits answer was treated as a partial pass because the reference page (11) was missing from the retrieved results. The RAG implementation in this lab uses programme filtering and a saved JSON index, rather than the hybrid ChromaDB approach in Lab 05.

[Degree duration](screenshots/14_rag_duration.png) · [Project credits](screenshots/15_rag_credits.png) · [Module code](screenshots/16_rag_module_code.png)

## Part D – Google Calendar

Google Calendar was connected using OAuth authentication. The agent can check today's schedule and create a same-day event. It shows the proposed event details and asks for confirmation before saving. Dates and times are handled in Sri Lanka time.

The schedule test returned no events for 30 November 2026. The event creation test successfully added Lab 6 Final Test on 1 December 2026, from 10:00 AM to 10:30 AM. The event was verified in Google Calendar.

[Schedule retrieval](screenshots/17_calendar_schedule.png) · [Event creation](screenshots/18_calendar_creation.png) · [Calendar verification](screenshots/19_calendar_verification.png)

## Running the project

Use Windows PowerShell and Python 3.14.5 (the version used during testing). Ollama must be running and accessible at `http://localhost:11434`, with `llama3.2:3b` and `qwen3-embedding:0.6b` installed.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For Part C, place the handbook in `data/` with its original filename and run:

```powershell
.\.venv\Scripts\python.exe ingest.py
```

For Part D, enable the Google Calendar API in a Google Cloud project and configure an OAuth desktop client. Save your own client credentials locally as `credentials.json`, then run `calendar_auth.py` with the virtual environment's Python to sign in. Keep credentials and tokens private.

Run the agent:

```powershell
.\.venv\Scripts\python.exe agent.py
```

Enter one request per run. Use `Remember` to save facts, `Handbook:` for document questions, `Schedule:` to read today's events and `Event:` to propose a calendar event. Use a future date for a new event test.

## Observations

- The Calculator initially opened without entering the expression. Using individual keyboard commands and checking window focus helped resolve this.
- Some successful tool outputs were incorrectly described as errors by the model. Displaying the original output directly made the responses more reliable.
- The initial RAG answer missed information that was already present in a retrieved passage. Simplifying the prompt improved the answer.
- The expired Calendar token required signing in again before the schedule could be retrieved.

## Limitations

The agent handles one request at a time and depends on prefixes for some tasks. Calculator and Notepad depend on Windows application focus. Notepad supports basic ASCII text. RAG answers and citations still need checking. Calendar event conflicts are not checked automatically.

## Learning outcomes and reflection

This practical helped me understand how an agent differs from a normal chatbot. Instead of only generating text, it can select tools to perform tasks and return actual results. I learned how to connect a local language model to computer applications, store information using SQLite, use a document search tool and work with Google Calendar. Testing also showed me that a successful tool call does not always mean the final response is correct. Returning the actual output made the agent more reliable. I also learned why checking retrieved evidence, protecting credentials and confirming actions before creating events are important.

## Results and evidence

- [Test results](results/test_results.csv)
- [Additional observations](results/terminal_observations.md)
- [Screenshots](screenshots/README.md)
