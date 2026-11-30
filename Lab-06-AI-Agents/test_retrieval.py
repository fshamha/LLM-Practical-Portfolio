from ingest import get_vectorstore


PROGRAMMES = [
    "management information systems",
    "software engineering",
    "computer science",
    "computer networks",
    "multimedia",
]


def detect_programmes(question: str) -> list[str]:
    """Find full programme names explicitly mentioned in the question."""
    normalized = " ".join(question.lower().split())

    return [
        programme
        for programme in PROGRAMMES
        if programme in normalized
    ]


def retrieve_documents(question: str):
    """Retrieve passages, restricting them to named programmes."""
    vectorstore = get_vectorstore()
    programmes = detect_programmes(question)

    if programmes:
        documents = vectorstore.similarity_search(
            question,
            k=3,
            filter=lambda document: (
                document.metadata.get("programme") in programmes
            ),
        )
    else:
        # General questions search the full handbook.
        documents = vectorstore.similarity_search(
            question,
            k=3,
        )

    return programmes, documents


def main():
    question = input("Ask a question about your handbook: ").strip()

    if not question:
        print("Please enter a question.")
        return

    print("\nSearching the saved index...")
    programmes, documents = retrieve_documents(question)

    if programmes:
        print("Programme filter:", ", ".join(programmes))
    else:
        print("Programme filter: none — searching the full handbook")

    if not documents:
        print("No matching passages were retrieved.")
        return

    for number, document in enumerate(documents, start=1):
        filename = document.metadata.get("filename", "Unknown")
        programme = document.metadata.get("programme", "Unknown")
        page = document.metadata.get("page")
        pdf_page = page + 1 if isinstance(page, int) else "Unknown"

        print(f"\n--- Retrieved passage {number} ---")
        print(f"Document: {filename}")
        print(f"Programme: {programme}")
        print(f"PDF page: {pdf_page}")
        print("Text:")
        print(document.page_content)


if __name__ == "__main__":
    main()
