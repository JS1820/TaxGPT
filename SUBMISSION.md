# Submission checklist

Use this list when submitting to TaxGPT.

## 1. GitHub repository

- [ ] Create a **private** GitHub repository with this project.
- [ ] Invite **BE.assignment@taxgpt.com** as a **collaborator** (Settings → Collaborators → Add people).
- [ ] Push the code (README, tests, evaluation, DEMO_SCRIPT, etc.).

## 2. README

- [ ] **Setup instructions** — in README (see [Setup instructions](README.md#setup-instructions)).
- [ ] **Usage guide** — in README (see [Usage guide](README.md#usage-guide)).
- [ ] **Design rationale** — in README (see [Design decisions](README.md#design-decisions) and [Evaluation criteria](README.md#evaluation-criteria-how-this-submission-addresses-them)).
- [ ] **Your full name or LinkedIn profile link** — add in the [Author](README.md#author) section of the README (or mention in the GitHub invite note).

## 3. Tests and evaluation

- [ ] **Tests** — run `pytest tests/` (see [Tests and evaluation](README.md#tests-and-evaluation)). Repo includes `tests/` (ingest, graph, retrieval, optional chatbot test).
- [ ] **Evaluation datasets** — `evaluation/eval_queries.json` and `evaluation/run_evaluation.py` to validate the solution (see [Tests and evaluation](README.md#tests-and-evaluation)).

## 4. Demo (highly recommended)

- [ ] Record a **3–5 minute demo** of the project. Use [DEMO_SCRIPT.md](DEMO_SCRIPT.md) for a suggested flow.
- [ ] Upload the video (e.g. YouTube unlisted, Loom, or Google Drive) and add the link in the README or in the repo description.

---

**Summary:** Repo includes README (setup, usage, design rationale), tests, evaluation script and queries, Author placeholder, and a demo script. You only need to: create the private repo, invite BE.assignment@taxgpt.com, add your name/LinkedIn, and (recommended) record the demo.
