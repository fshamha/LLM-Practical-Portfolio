# Lab 05 – Technical report

## Introduction

For this practical, I developed a University AI Assistant that allows users to upload PDFs and ask questions about their contents. Instead of training a new language model, I used RAG to give the existing model useful information before it generates an answer. I then explored hybrid retrieval to improve the way the assistant finds relevant information.

The advanced activity follows the Group 1 topic from the lab sheet. It was completed individually later because the scheduled group activity was not completed.

## Methodology

### Basic application

I used WSL Ubuntu with Python 3.12.16 and a virtual environment. The language model was Llama 3.2 3B, running locally through Ollama. Qwen3 Embedding 0.6B converted the PDF text into numerical representations, which were stored in ChromaDB.

The ingestion process reads each PDF, divides the text into smaller chunks of up to 1,000 characters with 150 characters of overlap, and records the filename and page number. A file hash helps prevent the same PDF from being indexed twice. The Streamlit interface lets users upload several documents, process them and ask questions. Retrieved pages can be viewed below the answer.

The initial application already used vector search and a reranker. I first tested it with the Computing Awards Handbook and later uploaded the RAG lab sheet. Both documents remained accessible. Out of eight exploratory questions, six were correct, one was partially correct and one was incorrect. These were initial checks, not the final baseline experiment.

### Enhanced application

For the final comparison, I kept two retrieval options in the same interface:

- Basic RAG: vector search returns up to five chunks based on meaning.
- Hybrid RAG: vector search and BM25 keyword search each return up to ten candidates. Reciprocal Rank Fusion combines their rankings. A CrossEncoder reranks the top ten combined candidates and returns up to five chunks.

Both methods use the same PDFs, language model and answer prompt. This helps compare the retrieval methods rather than differences between language models.

![System architecture](architecture/rag_architecture.svg)

### Source files

| File | Purpose |
|---|---|
| `ingest.py` | Reads, splits and indexes uploaded PDFs |
| `retrieval.py` | Implements basic and hybrid search |
| `rag_pipeline.py` | Builds context and generates answers with source references |
| `app.py` | Provides the Streamlit interface and mode selector |
| `evaluate.py` | Runs the comparison and saves answers and measurements |

## Experimental evaluation

I tested ten questions using both methods, making a total of 20 measured queries. The questions cover degree durations, module names and codes, credits, the RAG practical and unavailable information. Both methods were warmed up before timing, and the order of execution alternated.

The [evaluation dataset](results/evaluation_dataset.csv) records the expected answers and supporting pages. For each of the nine answerable questions, Recall@5 checks whether the annotated page appears in the first five chunks. MRR@5 gives a higher score when the first matching page appears nearer the top. These are page-level measures, not a check of the exact contents of every chunk. The question about tuition fees has no reference page, so it was excluded from those two retrieval measures but included in the other metrics.

I assessed answer correctness manually: one point for the expected answer, zero otherwise. I also marked a response wrong if it gave the correct project credits but added the wrong module code. This measures agreement with the reference answer, not the accuracy of every citation. Latency is the total time taken to retrieve information and generate an answer.

## Results and discussion

| Metric | Basic RAG | Hybrid RAG |
|---|---:|---:|
| Reference pages found | 7/9 | 9/9 |
| Page-level Recall@5 | 77.78% | 100% |
| MRR@5 | 0.7778 | 0.9167 |
| Correct reference answers | 7/10 (70%) | 10/10 (100%) |
| Mean response time | 1.1706 s | 1.3042 s |

![Performance comparison](results/retrieval_answer_comparison.png)

Hybrid retrieval performed better on the selected questions, particularly those containing academic module codes. For example, the basic method missed page 11 when asked about the Software Engineering Honours Award Project. It gave the correct credit value of six but added the incorrect module code CS401.6. The hybrid method retrieved page 11 at rank four and gave the correct credit value. It also found SE401.6 when the basic method could not.

For CN204.3, the basic method retrieved page 16 but failed to give the module name. The hybrid method correctly returned Network Security, although it incorrectly claimed that page 8 also supported the answer. Other answers sometimes cited unrelated pages as well. This shows that finding the right page and giving a correct answer do not guarantee accurate citations.

Both methods correctly stated that annual tuition fee information was unavailable. The hybrid approach took about 0.13 seconds longer on average, because it performs extra search and ranking steps.

![Response time comparison](results/latency_comparison.png)

## Limitations and possible improvements

The evaluation used only two PDFs and ten questions, some of which had already been used during development. The results show how the system performed on this particular test and do not establish its accuracy on other documents. A page match does not prove that the retrieved chunk contains the necessary evidence. The language model can still make mistakes or cite the wrong source, and the timing results are from one run per question and method on the local machine. The BM25 index is rebuilt for each query, which may become slower with a larger collection.

In future, I would test more documents and questions that were not used while developing the application, check whether each cited chunk actually supports the answer, and reuse the BM25 index rather than rebuilding it each time.

## Learning outcomes and reflection

Through this practical, I understood how a language model can answer questions using external documents without being retrained. Building the assistant helped me see how PDF extraction, embeddings, document retrieval and answer generation work together.

At first, I thought that retrieving a few similar pieces of text would be enough to produce a correct answer. However, the initial tests showed that the system sometimes missed the right page or misunderstood information. Combining keyword search with vector search helped it find more relevant information, especially for exact module codes.

I also learned that a correct answer does not always mean the source references are correct. Comparing both methods helped me understand the balance between answer quality, retrieval accuracy and response time. Overall, this practical gave me a better understanding of how RAG can make an AI assistant more useful and why testing its actual answers is important.

## Evidence and demonstration

The [screenshots](screenshots/README.md) show the locally running app, multiple uploads and the two retrieval modes. The [saved experiment](results/evaluation_results_scored.csv) contains the full responses, retrieved pages and manual scores. A live demonstration to the lecturer is not recorded; the application can be demonstrated using the setup steps in the README.

## References

- NSBM Faculty of Computing, *UGC Computing Awards Handbook*, supplied for the lab.
- PUSL3205, *Lab Sheet 05 – RAG architecture*, supplied by the lecturer.
- [Ollama](https://ollama.com/), [LangChain](https://docs.langchain.com/), [Chroma](https://docs.trychroma.com/), [Streamlit](https://docs.streamlit.io/), [rank-bm25](https://github.com/dorianbrown/rank_bm25).
