# Lab 05 – Retrieval-Augmented Generation (RAG)

**Module:** PUSL3205 – Large Language Models and Generative AI  
**Project:** University AI Assistant

## Objective

Build a local assistant that answers questions using university PDFs, then explore whether combining keyword and vector search improves its answers.

## Implementation

The application uses Python 3.12.16 in WSL Ubuntu, Ollama (Llama 3.2 3B and Qwen3 Embedding 0.6B), ChromaDB, LangChain and Streamlit. Users can upload multiple PDFs and ask questions. The assistant displays the retrieved document names and page numbers.

The original application used vector search followed by reranking. I tested this first, then added a vector-only mode for a fair comparison with the new hybrid mode. The advanced topic follows Group 1's task in the lab sheet, completed individually after the scheduled group activity was missed.

![Basic and hybrid architecture](architecture/rag_architecture.svg)

## How to run

Use WSL Ubuntu or a compatible local Python environment. Install Ollama and `uv` first if needed. From the folder containing `app.py`:

```bash
uv venv --python 3.12 rag_env
source rag_env/bin/activate
uv pip install -r requirements.txt
```

The requirements file records the actual tested environment, including GPU-related packages. It may need adjustment on other platforms; a fresh installation was not tested. If those exact dependencies are unsuitable, the main packages are `langchain`, `langchain-community`, `langchain-text-splitters`, `langchain-ollama`, `langchain-chroma`, `chromadb`, `streamlit`, `pymupdf`, `python-docx`, `sentence-transformers`, `python-dotenv` and `rank-bm25`.

Start Ollama if it is not running (`ollama serve` in a separate terminal), then run:

```bash
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
curl http://localhost:11434
streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

Open `http://localhost:8501`. Upload the two original PDFs described in [data/README.md](data/README.md), select **Process Documents**, and choose a retrieval mode. The CrossEncoder model is downloaded on first use if not cached. Keep Streamlit running while using the interface.

To repeat the evaluation, stop Streamlit, keep Ollama running and execute:

```bash
python evaluate.py
```

This saves a new `evaluation_results.csv` in the current working directory. Do not reuse manual answer scores for new responses; assess them against the reference answers. The original results are kept separately in `results/`.

## Results

| Metric | Basic RAG | Hybrid RAG |
|---|---:|---:|
| Page-level Recall@5 | 77.78% | 100% |
| MRR@5 | 0.7778 | 0.9167 |
| Reference-answer correctness | 70% | 100% |
| Mean response time | 1.1706 s | 1.3042 s |

Hybrid retrieval found the expected page for all nine answerable questions. Both methods correctly declined to invent a tuition fee. Hybrid answers still contained some incorrect source references; 100% means the expected answers were returned on this small test, not that every statement or citation was correct.

![Retrieval and answer comparison](results/retrieval_answer_comparison.png)

## Evidence and documentation

- [Technical report, observations and learning reflection](Technical-Report.md)
- [Evaluation questions and reference answers](results/evaluation_dataset.csv)
- [Original responses and measurements](results/evaluation_results.csv)
- [Manually scored responses](results/evaluation_results_scored.csv)
- [Summary metrics](results/evaluation_summary.csv) and [latency graph](results/latency_comparison.png)
- [Application screenshots](screenshots/README.md)

The source code is preserved from the tested application. The input PDFs, generated database and model weights are not included.
