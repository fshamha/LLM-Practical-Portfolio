import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "agent_memory.db"


def initialize_database():
    """Create the memory table if it does not already exist."""
    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        connection.commit()
    finally:
        connection.close()


def save_memory(key: str, value: str) -> str:
    """Save a fact, updating its value if the key already exists."""
    key = key.strip().lower()
    value = value.strip()

    if not key or not value:
        return "The memory key and value must not be empty."

    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute(
            """
            INSERT INTO memories (key, value)
            VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
            """,
            (key, value),
        )
        connection.commit()
    finally:
        connection.close()

    return f"Saved: {key} = {value}"


def recall_memory(key: str) -> str:
    """Retrieve a fact using its exact key."""
    key = key.strip().lower()
    connection = sqlite3.connect(DB_PATH)

    try:
        row = connection.execute(
            "SELECT value FROM memories WHERE key = ?",
            (key,),
        ).fetchone()
    finally:
        connection.close()

    if row is None:
        return f"No memory found for '{key}'."

    return row[0]


if __name__ == "__main__":
    initialize_database()

    action = input("Enter save or recall: ").strip().lower()

    if action == "save":
        key = input("Fact label (for example, name): ")
        value = input("Fact value: ")
        print(save_memory(key, value))

    elif action == "recall":
        key = input("Fact label to recall: ")
        print("Memory:", recall_memory(key))

    else:
        print("Unknown option. Enter save or recall.")
