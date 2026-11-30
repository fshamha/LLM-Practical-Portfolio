from langchain.tools import tool

from memory_store import (
    initialize_database,
    save_memory,
    recall_memory,
)


@tool
def remember_fact(key: str, value: str) -> str:
    """Save a user-provided fact in persistent memory.

    Use a short lowercase key such as 'name' or 'course'.
    The value must come from the user, not a guess.
    Saving an existing key replaces its previous value.
    """
    initialize_database()
    return save_memory(key, value)


@tool
def search_memory(key: str) -> str:
    """Retrieve a previously saved user fact by its exact key.

    Use 'name' for the user's name and 'course' for their course.
    Returns a not-found message if the fact has not been saved.
    """
    initialize_database()
    return recall_memory(key)


if __name__ == "__main__":
    result = search_memory.invoke({"key": "name"})
    print("Tool result:", result)
