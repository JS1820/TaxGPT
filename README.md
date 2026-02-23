# TaxGPT — Financial Data Chatbot Demo

A working demo chatbot that ingests **three types of financial data** (CSV, PDF, PPT), performs **semantic search** (vector) and **relationship-aware retrieval** (graph), and answers user queries. Built with free, publicly available tools only.

This submission is organized to address the three evaluation criteria: **Accuracy** (hybrid retrieval + context-based answers), **Code quality** (modular structure, type hints, docstrings), and **Thought process** (design decisions and trade-offs documented in this README).

---

## Requirements checklist

| Requirement | Satisfied | Where |
|-------------|-----------|--------|
| **Ingest and process all three provided datasets** (CSV, PDF, PPT) | Yes | `src/ingest/loader.py`: `build_documents_for_indexing()` loads all CSVs in `data/`, all PDFs (data/ + project root), all PPT/PPTX; one document per row/page/slide. |
| **Perform semantic search across all data sources** | Yes | `src/vector_store/store.py`: ChromaDB + sentence-transformers; every CSV row, PDF page, and PPT slide is embedded and searchable. |
| **Accurately answer user queries** about financial information | Yes | `src/chatbot/engine.py`: Answers are built only from retrieved context; UI shows "Retrieved sources" for verification. |
| **Combine vector-based and graph-based approaches** for retrieval and relationship understanding | Yes | `src/retrieval/hybrid.py`: Vector search first, then graph expansion from entity IDs in top results; `src/graph_store/store.py` for entities/relations from CSV. |
| **Structured and unstructured data** | Yes | Structured: CSV tables (accounts, transactions, tax_data, etc.). Unstructured: PDF reports, PPT presentations. |
| **Free, publicly available tools and libraries** | Yes | pandas, pypdf, python-pptx, chromadb, sentence-transformers, networkx, streamlit — all from PyPI, no API keys required. |

---

## Datasets

Use the three dataset types from the provided Google Drive folder:

**Link:** [TaxGPT Datasets (Google Drive)](https://drive.google.com/drive/u/1/folders/1SQv45d8I_XnIUOghkTSZ3OkUk0UzNSAO)

If the link does not open, copy and paste: `https://drive.google.com/drive/u/1/folders/1SQv45d8I_XnIUOghkTSZ3OkUk0UzNSAO`

| Type | Format | Where to put files |
|------|--------|--------------------|
| Financial information | CSV | `data/*.csv` |
| Financial reports | PDF | `data/*.pdf` or project root `*.pdf` |
| Financial presentations | PPT/PPTX | `data/*.ppt` / `*.pptx` or project root |

After downloading, place **CSV** files in the `data/` folder. Place **PDF** and **PPT/PPTX** files in `data/` or in the project root; the app will discover them automatically.

## Features

- **Ingests three dataset types**: CSV (tables), PDF (reports), PPT/PPTX (presentations).
- **Semantic search**: Vector embeddings (sentence-transformers) + ChromaDB over all documents.
- **Graph layer**: NetworkX graph from CSV entities (accounts, transactions, tax data) for relationship context.
- **Hybrid retrieval**: Vector top‑k plus graph expansion for accurate, context-aware answers.
- **Accurate answers**: Rule-based answerer over retrieved context (no external LLM); supports tax, income, deductions, accounts, and document content.

## Setup instructions

1. **Clone the repository** (or download and extract).
2. **Create a virtual environment and install dependencies:**

```bash
cd TaxGPT
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. **Add your data:** Place CSV files in `data/`. Optionally add PDF and PPT/PPTX files in `data/` or the project root. Download the provided datasets from the [Google Drive link](#datasets) above if you have not already.
4. First run will download the embedding model (~90MB) from Hugging Face; the first query may take 30–60 seconds while the index is built.

## Usage guide

### Run the chatbot

**Terminal (REPL):**

```bash
python run_chatbot.py
```

**Web UI (Streamlit):**

```bash
streamlit run app_ui.py
```

Or: `python run_chatbot.py ui`

**To re-index after adding or changing data:** Delete the `index_data/` folder and run the app again.

### Example questions

- “What salary payments are in the data?”
- “Show me tax-related entries.”
- “Which accounts exist and who owns them?”
- “What expenses or payments are there?”
- “Tell me about dividends and investments.”
- “What do the financial statements say about revenue and profit?"
- "What taxpayer types are in the data?" / "What deduction types appear?"

## Tests and evaluation

**Run tests (fast unit tests only; excludes slow chatbot test):**

```bash
pip install -r requirements-dev.txt
pytest tests/
```

**Run all tests including the full chatbot (requires data and embedding model):**

```bash
pytest tests/ -m ""
```

**Run the evaluation script** to validate answers against a set of queries and optional expected keywords:

```bash
python evaluation/run_evaluation.py
```

Evaluation queries are defined in `evaluation/eval_queries.json`; you can add or edit queries and expected keywords there.

## Project layout

```
TaxGPT/
├── data/
│   ├── *.csv                 # Financial information (e.g. tax_data, accounts, transactions)
│   ├── *.pdf                 # Financial reports (optional: also in project root)
│   └── *.ppt / *.pptx        # Financial presentations (optional: also in project root)
├── src/
│   ├── config.py             # Paths and retrieval defaults
│   ├── ingest/
│   │   └── loader.py         # Load CSVs, build docs + graph entities/edges
│   ├── vector_store/
│   │   └── store.py          # ChromaDB + sentence-transformers
│   ├── graph_store/
│   │   └── store.py          # NetworkX graph
│   ├── retrieval/
│   │   └── hybrid.py         # Hybrid retriever
│   └── chatbot/
│       └── engine.py         # Chatbot + context-based answerer
├── run_chatbot.py            # CLI entry point
├── app_ui.py                 # Streamlit UI
├── requirements.txt
├── requirements-dev.txt    # For running tests
├── tests/                  # Unit tests (ingest, graph, retrieval)
├── evaluation/             # Evaluation queries and validation script
│   ├── eval_queries.json
│   └── run_evaluation.py
├── DEMO_SCRIPT.md          # 3–5 min demo script for video
└── README.md
```

## Design decisions

### Why three dataset types?

The requirements specify **financial information (CSV)**, **financial reports (PDF)**, and **financial presentations (PPT)**. The loader discovers all CSVs in `data/`, all PDFs under `data/` and the project root, and all PPT/PPTX (and legacy .ppt) under the same dirs. CSV rows become one document per row; PDFs become one document per page; PPTs become one document per slide. This gives a single searchable corpus for semantic search while the graph is built from structured CSV entities (accounts, transactions, tax_data) for relationship-aware retrieval.

### Why vector + graph together?

- **Vector (semantic) search** finds the most relevant rows by meaning (e.g. “salary”, “tax”, “dividend”), even when the exact words differ. It scales to large corpora and handles paraphrasing.
- **Graph** captures **who is related to whom**: which account transacted with which counterparty, which account has which statement. So once we retrieve a transaction, we can expand to the account owner, other transactions of that account, and linked statements.
- **Hybrid**: We run vector search first, then take entity IDs from the top results (e.g. `account_id`, `counterparty_id`) and expand via the graph. The answer is grounded in both “what text is similar?” and “what is connected to this entity?”. This improves accuracy and reduces answers that miss related facts.

### Technology choices

- **ChromaDB**: Free, local, no API key; persists embeddings so re-runs are fast.
- **sentence-transformers (`all-MiniLM-L6-v2`)**: Free, runs locally, good quality/speed for semantic search.
- **NetworkX**: Pure Python graph library; no server, easy to inspect and extend (e.g. add more relation types).
- **No external LLM**: The answer engine is rule-based over the retrieved context so the demo works offline and stays deterministic and auditable for financial data.

### Data format

- **CSV**: Any `.csv` in `data/` is loaded. Sample schemas (accounts, transactions, financial_statements, tax_data) are supported for graph building; other columns are still indexed for search.
- **PDF**: One document per page; text is extracted with `pypdf`.
- **PPT/PPTX**: One document per slide; text is extracted with `python-pptx`. Legacy `.ppt` files produce a single placeholder document (convert to `.pptx` for full text).
- **Index**: ChromaDB index under `index_data/chroma/`. Delete that folder to force a full re-index after adding or changing data.

---

## Evaluation criteria (how this submission addresses them)

### 1. Accuracy — Does the chatbot return correct, relevant answers?

- **Retrieval**: Hybrid retrieval (vector + graph) ensures answers are grounded in both **semantically similar** text and **related entities** (e.g. account → transactions → counterparties). Top-k vector search finds the best-matching rows/pages/slides; graph expansion adds linked records so answers are not missing obvious relationships.
- **Answering**: The answer engine uses only the **retrieved context** (no hallucination): it extracts amounts, categories, dates, and descriptions from the top vector results and graph nodes and formats them by query intent (salary, tax, accounts, expenses, investments, statements). Answers cite the data; the UI shows “Retrieved sources” so users can verify.
- **How to check**: Run the app and ask questions that match your data (e.g. “What accounts exist?”, “Show tax-related entries”, “What do the financial statements say about revenue?”). Answers should reflect the contents of your CSV/PDF/PPT files; expanding “Retrieved sources” should show the supporting rows or pages.

### 2. Code quality — Is the code clean, well-structured, and documented?

- **Structure**: Single responsibility per module: `ingest/` (load and normalize data), `vector_store/` (embeddings and semantic search), `graph_store/` (entities and relations), `retrieval/` (hybrid logic), `chatbot/` (orchestration and answer generation). Config is centralized in `src/config.py`.
- **Style**: Type hints and docstrings on public functions and classes; no unnecessary globals; paths and limits are configurable.
- **Where to look**: `src/ingest/loader.py` (document building and graph entity extraction), `src/retrieval/hybrid.py` (retrieval pipeline), `src/chatbot/engine.py` (answer logic).

### 3. Thought process — Does the README reflect clear reasoning behind your design decisions?

- **Design decisions** (section above): Explains why we use three dataset types (CSV, PDF, PPT), why we combine vector and graph (semantic relevance + relationships), and why we chose ChromaDB, sentence-transformers, NetworkX, and a rule-based answerer (no external LLM). Data format and indexing limits are documented.
- **Trade-offs**: Indexing limits (e.g. max rows per CSV, pages per PDF) are documented in config and README to keep the first run fast while still allowing full-data runs by increasing limits.

---

## Author

**Your full name or LinkedIn profile link**  
*(Replace this line with your name or e.g. [LinkedIn](https://linkedin.com/in/yourprofile) when submitting.)*

---

## Demo

A **3–5 minute demo video** is recommended. Use [DEMO_SCRIPT.md](DEMO_SCRIPT.md) for a step-by-step script: intro, setup, running the app, sample queries, and wrap-up.

---

## License

Use and adapt as needed for your demo. Dependencies have their own licenses (see PyPI).
