import re
from collections import defaultdict

from rank_bm25 import BM25Okapi
from langchain_core.documents import Document
from sentence_transformers import CrossEncoder

from ingest import get_vectorstore


def tokenize(text):
    """Tokenize text while preserving academic module codes."""
    return re.findall(
        r"\b\w+(?:[.-]\w+)*\b",
        text.lower()
    )


def document_key(doc):
    """Identify the same chunk across retrieval methods."""
    return (
        doc.metadata.get("file_hash", ""),
        doc.metadata.get("page", 0),
        doc.page_content
    )


# 1. Baseline vector retrieval
def baseline_retrieve(question, k=5):
    vectorstore = get_vectorstore()

    return vectorstore.similarity_search(
        question,
        k=k
    )


# 2. BM25 keyword retrieval
def bm25_retrieve(question, k=10):
    vectorstore = get_vectorstore()

    stored = vectorstore.get(
        include=["documents", "metadatas"]
    )

    documents = [
        Document(
            page_content=text,
            metadata=metadata
        )
        for text, metadata in zip(
            stored["documents"],
            stored["metadatas"]
        )
    ]

    if not documents:
        return []

    corpus = [
        tokenize(doc.page_content)
        for doc in documents
    ]

    bm25 = BM25Okapi(corpus)
    query_tokens = tokenize(question)
    scores = bm25.get_scores(query_tokens)

    query_terms = set(query_tokens)

    ranked_indices = sorted(
        [
            i for i, tokens in enumerate(corpus)
            if query_terms.intersection(tokens)
        ],
        key=lambda i: scores[i],
        reverse=True
    )[:k]

    return [documents[i] for i in ranked_indices]


# 3. Reciprocal Rank Fusion
def reciprocal_rank_fusion(
    ranked_lists, rank_constant=60
):
    scores = defaultdict(float)
    documents = {}

    for ranked_list in ranked_lists:
        seen = set()

        for rank, doc in enumerate(
            ranked_list, start=1
        ):
            key = document_key(doc)

            if key in seen:
                continue

            seen.add(key)
            documents[key] = doc

            scores[key] += 1 / (
                rank_constant + rank
            )

    ranked_keys = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    return [
        documents[key] for key in ranked_keys
    ]


# 4. CrossEncoder reranking
reranker = None


def rerank_documents(question, documents, k=5):
    global reranker

    if not documents:
        return []

    if reranker is None:
        reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    pairs = [
        (question, doc.page_content)
        for doc in documents
    ]

    scores = reranker.predict(pairs)

    ranked = sorted(
        zip(documents, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    return [doc for doc, score in ranked[:k]]


# 5. Complete hybrid retrieval
def hybrid_retrieve(question, k=5):

    vector_docs = baseline_retrieve(
        question, k=10
    )

    keyword_docs = bm25_retrieve(
        question, k=10
    )

    fused_docs = reciprocal_rank_fusion(
        [vector_docs, keyword_docs]
    )

    return rerank_documents(
        question,
        fused_docs[:10],
        k=k
    )