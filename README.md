# LLM & Generative AI Practical Portfolio

**Module:** PUSL3205 — Large Language Models and Generative AI

This portfolio brings together six practical sessions, starting with traditional machine learning and progressing to language model training, fine-tuning, document-based question answering and tool-using AI agents.

Each lab includes the objective, implementation, results, supporting evidence, observations and learning outcomes.

**6 laboratory sessions | 3 notebooks | 2 local applications | [Final Reflection](Final-Reflection.md)**

## Laboratory Overview

| Lab | Topic | Practical outcome | Documentation |
|---|---|---|---|
| 01 | Sentiment Analysis | Classified positive and negative reviews using Logistic Regression and Bag of Words. Achieved 81.18% test accuracy. | [README](Lab-01-Machine-Learning/README.md) · [Notebook](Lab-01-Machine-Learning/notebooks/Lab_01_Sentiment_Analysis.ipynb) |
| 02 | LLMs in Everyday Life | Designed EcoReward, a group product concept encouraging students to reduce single-use plastic. | [README](Lab-02-LLM-Everyday-Life/README.md) · [Group activity](Lab-02-LLM-Everyday-Life/group-activity/activity-outcomes.md) |
| 03 | Tiny Transformer | Trained a small language model on TinyStories and experimented with model settings, tokenization and story generation. | [README](Lab-03-Tiny-Transformer/README.md) · [Notebook](Lab-03-Tiny-Transformer/notebooks/Lab_03_Tiny_Transformer.ipynb) |
| 04 | Fine-Tuning with LoRA | Adapted Qwen2.5-0.5B-Instruct for a university shop scenario. Correct answers improved from 0/7 to 3/7 in a small evaluation. | [README](Lab-04-Fine-Tune/README.md) · [Notebook](Lab-04-Fine-Tune/notebooks/Lab_04_Fine_Tuning_LoRA_Final.ipynb) |
| 05 | Retrieval-Augmented Generation (RAG) | Built a university document assistant with Streamlit and compared basic and hybrid retrieval. Page-level Recall@5 improved from 77.78% to 100% on nine answerable questions. | [README](Lab-05-RAG-Pipeline/README.md) · [Report](Lab-05-RAG-Pipeline/Technical-Report.md) · [Application](Lab-05-RAG-Pipeline/app.py) |
| 06 | AI Agents (Parts A–D) | Built a local agent with Windows tools, SQLite memory, handbook search and Google Calendar integration with user confirmation. | [README](Lab-06-AI-Agents/README.md) · [Agent](Lab-06-AI-Agents/agent.py) |

## Portfolio Structure

```text
LLM-Practical-Portfolio/
├── README.md
├── Lab-01-Machine-Learning/
│   ├── README.md
│   ├── notebooks/
│   └── screenshots/
├── Lab-02-LLM-Everyday-Life/
│   ├── README.md
│   ├── group-activity/
│   └── screenshots/
├── Lab-03-Tiny-Transformer/
│   ├── README.md
│   ├── notebooks/
│   └── results/
├── Lab-04-Fine-Tune/
│   ├── README.md
│   ├── notebooks/
│   └── results/
├── Lab-05-RAG-Pipeline/
│   ├── README.md
│   ├── Technical-Report.md
│   ├── app.py
│   ├── ingest.py
│   ├── rag_pipeline.py
│   ├── retrieval.py
│   ├── evaluate.py
│   ├── requirements.txt
│   ├── architecture/
│   ├── data/
│   ├── results/
│   └── screenshots/
├── Lab-06-AI-Agents/
│   ├── README.md
│   ├── agent.py
│   ├── requirements.txt
│   ├── architecture/
│   ├── data/
│   ├── results/
│   └── screenshots/
└── Final-Reflection.md
```

The structure above highlights the main files and folders. Lab 06 also contains the individual tools and supporting Python scripts.

## Tools and Technologies

| Area | Tools |
|---|---|
| Programming and development | Python, Google Colab, VS Code, WSL Ubuntu, Windows PowerShell |
| Machine learning | pandas, scikit-learn, Matplotlib |
| Language models | PyTorch, Hugging Face Transformers, Tokenizers, PEFT, LoRA |
| Local models and RAG | Ollama, Llama 3.2, Qwen3 Embedding, LangChain, ChromaDB, BM25, Streamlit |
| Agents and integrations | PyAutoGUI, PyGetWindow, SQLite, Google Calendar API, OAuth |
| Version control | GitHub |

## Final Reflection

The [final reflection](Final-Reflection.md) summarizes the knowledge gained throughout the module, challenges encountered, practical skills developed and areas for future learning.

The individual lab READMEs provide setup instructions and detailed observations. Saved notebook outputs, experimental results and screenshots allow the practical work to be reviewed without running every implementation again. The results reflect the specific experiments conducted, and their limitations are discussed in the relevant lab documentation.
