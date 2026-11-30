import csv
import time

from rag_pipeline import ask_university

HANDBOOK = "COMPUTING_AWARD_HANDBOOK_MOHE__2_.pdf"
LAB_SHEET = "Lab_sheet_5.pdf"

evaluation_dataset = [
    (
        "What is the duration of the Computer Science degree?",
        "4 years",
        HANDBOOK, 12
    ),
    (
        "What is the module code for Artificial Intelligence in Computer Science?",
        "CS403.3",
        HANDBOOK, 14
    ),
    (
        "How many credits is the Software Engineering Honours Award Project?",
        "6 credits; module code SE401.6 if mentioned",
        HANDBOOK, 11
    ),
    (
        "How long is the Multimedia internship?",
        "90 days",
        HANDBOOK, 18
    ),
    (
        "Which embedding model is specified in the RAG practical?",
        "Qwen3 Embedding 0.6B",
        LAB_SHEET, 2
    ),
    (
        "Which retrieval techniques should Group 1 implement?",
        "BM25, vector retrieval, rank fusion and reranking",
        LAB_SHEET, 6
    ),
    (
        "How long is the Multimedia degree programme?",
        "3 years",
        HANDBOOK, 18
    ),
    (
        "What is the module name for SE401.6?",
        "SE Honours Award Project",
        HANDBOOK, 11
    ),
    (
        "What is the module name for CN204.3?",
        "Network Security",
        HANDBOOK, 16
    ),
    (
        "What is the annual tuition fee for Computer Science?",
        "Information unavailable",
        None, None
    )
]

results = []

# Warm up both pipelines before measuring latency
print("Warming up retrieval methods...")

for mode in ["baseline", "hybrid"]:
    ask_university(
        "What programmes does the handbook describe?",
        mode=mode
    )

for question_id, item in enumerate(
    evaluation_dataset, start=1
):
    question, expected, document, page = item

    # Alternate execution order
    modes = (
        ["baseline", "hybrid"]
        if question_id % 2
        else ["hybrid", "baseline"]
    )

    for mode in modes:

        start = time.perf_counter()

        result = ask_university(
            question,
            mode=mode
        )

        latency = time.perf_counter() - start

        sources = result["sources"][:5]

        relevant_rank = None

        if document is not None:

            for rank, source in enumerate(
                sources, start=1
            ):
                if (
                    source["document"] == document
                    and source["page"] == page
                ):
                    relevant_rank = rank
                    break

            recall = int(relevant_rank is not None)

            reciprocal_rank = (
                1 / relevant_rank
                if relevant_rank else 0
            )

        else:
            recall = None
            reciprocal_rank = None

        results.append({
            "question_id": question_id,
            "mode": mode,
            "question": question,
            "expected_answer": expected,
            "generated_answer": result["answer"],
            "reference_document": document,
            "reference_page": page,
            "retrieved_sources": str(sources),
            "recall_at_5": recall,
            "reciprocal_rank": reciprocal_rank,
            "latency_seconds": round(latency, 3),
            "answer_correctness": ""
        })

        print(
            f"Question {question_id}/10 | "
            f"{mode} | "
            f"Recall@5: {recall} | "
            f"RR: {reciprocal_rank} | "
            f"Latency: {latency:.2f}s"
        )

# Save actual experimental results
with open(
    "evaluation_results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

print("\nEvaluation completed successfully.")
print("Results saved to evaluation_results.csv")