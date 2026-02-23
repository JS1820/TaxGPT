# TaxGPT — 3–5 Minute Demo Script

Use this script to record a short demo video for your submission.

---

## Before recording

1. Place sample data in `data/`: at least one CSV (e.g. `accounts.csv`, `transactions.csv`, or `tax_data.csv`).
2. Run once so the index is built: `streamlit run app_ui.py` and ask one question, then stop the server.
3. Restart Streamlit so the demo starts with the app ready (first query will be fast).

---

## Demo flow (~3–5 minutes)

### 1. Intro (30 sec)

- **Say:** “This is TaxGPT, a chatbot that answers financial questions using your own data.”
- **Show:** README or project layout — “It ingests three types of data: CSV tables, PDF reports, and PPT presentations. It uses semantic search over a vector index plus a graph of entities and relationships.”

### 2. Setup (30 sec)

- **Show:** Terminal. “Setup is: clone the repo, create a virtualenv, install requirements.”
- **Run:**  
  `cd TaxGPT`  
  `python -m venv .venv`  
  `source .venv/bin/activate`  (or Windows equivalent)  
  `pip install -r requirements.txt`
- **Say:** “Data goes in the `data/` folder. I’ve put CSV files here; PDFs and PPTs can go in `data/` or the project root.”

### 3. Run the app (30 sec)

- **Run:** `streamlit run app_ui.py`
- **Show:** Browser opening to the Streamlit UI. “You get a simple chat interface. The first question may take a bit while the index is built; after that it’s fast.”

### 4. Show queries and answers (2 min)

- **Ask:** “What accounts exist?”  
  **Show:** Answer listing accounts; open “Retrieved sources” to show it’s grounded in the data.
- **Ask:** “What salary payments are in the data?” (or “Show tax-related entries.”)  
  **Show:** Answer with amounts/categories; briefly show sources again.
- **Ask:** One more question that matches your data (e.g. “What do the financial statements say about revenue?” or “What taxpayer types are in the data?”).  
  **Say:** “Answers are built only from retrieved rows and the graph, so they stay accurate and verifiable.”

### 5. Wrap-up (30 sec)

- **Say:** “Under the hood we use vector search with ChromaDB and sentence-transformers, and a graph built from the CSV entities for relationship context. The README has the design rationale, and the repo includes tests and an evaluation script to validate the solution.”
- **Optional:** Show `tests/` and `evaluation/run_evaluation.py` in the file tree.

---

## Tips

- Keep the terminal and browser visible (e.g. split screen).
- If the first query is slow, say “First query builds the index; subsequent ones are quick.”
- Mention the dataset link in the README so reviewers know where to get the provided datasets.
