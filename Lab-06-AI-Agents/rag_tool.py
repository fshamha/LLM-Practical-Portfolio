from langchain.tools import tool

from rag_pipeline import ask_university


@tool
def university_search(question: str) -> str:
    """Answer questions using the indexed university handbook.

    Use for questions about degree programmes, modules, duration,
    academic progression and career prospects.

    Pass the full question, including the programme name.
    This searches documents, not saved personal facts.
    """
    question = question.strip()

    if not question:
        return "Please provide a university handbook question."

    result = ask_university(question)

    output = [
        "Handbook answer:",
        result["answer"],
    ]

    if result["sources"]:
        output.append("\nRetrieved pages (not necessarily all cited):")

        for source in result["sources"]:
            output.append(
                f"[Source {source['id']}] "
                f"{source['document']} — "
                f"PDF page {source['page']} — "
                f"{source['programme']}"
            )

    return "\n".join(output)


if __name__ == "__main__":
    question = input("Ask a handbook question: ").strip()

    print("\nRunning the university-search tool...")
    result = university_search.invoke({"question": question})

    print("\nTool result:")
    print(result)
