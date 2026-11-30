from pathlib import Path

import pymupdf
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
INDEX_PATH = BASE_DIR / "university_index.json"

HANDBOOK_FILENAME = "COMPUTING AWARD HANDBOOK_MOHE (2).pdf"

DATA_DIR.mkdir(parents=True, exist_ok=True)


def get_programme(filename: str, pdf_page: int) -> str:
    """Label sections of the handbook whose page ranges we verified."""
    if filename != HANDBOOK_FILENAME:
        return "unclassified"

    sections = [
        (6, 8, "management information systems"),
        (9, 11, "software engineering"),
        (12, 14, "computer science"),
        (15, 17, "computer networks"),
        (18, 20, "multimedia"),
    ]

    for first_page, last_page, programme in sections:
        if first_page <= pdf_page <= last_page:
            return programme

    return "general"


def get_embeddings():
    return OllamaEmbeddings(
        model="qwen3-embedding:0.6b",
        base_url="http://localhost:11434",
    )


def get_vectorstore():
    if not INDEX_PATH.exists():
        raise FileNotFoundError(
            "No document index found. Run ingest.py first."
        )

    return InMemoryVectorStore.load(
        str(INDEX_PATH),
        embedding=get_embeddings(),
    )


def build_index():
    pdf_files = sorted(
        path for path in DATA_DIR.iterdir()
        if path.is_file() and path.suffix.lower() == ".pdf"
    )

    if not pdf_files:
        print(f"Add a university PDF to: {DATA_DIR}")
        return

    documents = []

    for pdf_path in pdf_files:
        print(f"Reading: {pdf_path.name}")
        page_count = 0

        with pymupdf.open(str(pdf_path)) as pdf:
            for page_number, page in enumerate(pdf):
                text = page.get_text().strip()

                if not text:
                    continue

                programme = get_programme(
                    pdf_path.name,
                    page_number + 1,
                )

                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "filename": pdf_path.name,
                            "page": page_number,
                            "programme": programme,
                        },
                    )
                )
                page_count += 1

        if page_count == 0:
            raise ValueError(
                f"No extractable text in {pdf_path.name}. "
                "This script does not perform OCR."
            )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
    )

    # Each chunk inherits its page's programme metadata.
    chunks = splitter.split_documents(documents)

    print(f"\nTotal chunks: {len(chunks)}")
    print("\nChunks per programme:")

    labels = sorted({chunk.metadata["programme"] for chunk in chunks})

    for label in labels:
        count = sum(
            chunk.metadata["programme"] == label
            for chunk in chunks
        )
        print(f"  {label}: {count}")

    vectorstore = InMemoryVectorStore(get_embeddings())

    for start in range(0, len(chunks), 16):
        vectorstore.add_documents(chunks[start:start + 16])
        completed = min(start + 16, len(chunks))
        print(f"Embedded {completed}/{len(chunks)} chunks")

    temporary_path = INDEX_PATH.with_suffix(".tmp")
    vectorstore.dump(str(temporary_path))
    temporary_path.replace(INDEX_PATH)

    print(f"\nIndex saved: {INDEX_PATH}")


if __name__ == "__main__":
    build_index()
