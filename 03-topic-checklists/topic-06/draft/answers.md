# Topic 6 Checklist — Draft Answers

> Project: ResearchGraph · Iteration 1 CLI + Iteration 2 hardening  
> Fill on Coursera: https://www.coursera.org/learn/uol-cm3070-computer-science-final-project/assignment-submission/zwbQq/topic-6-checklist

| # | Question | Answer |
|---|----------|--------|
| 1 | Have you set up your testing framework? | **Yes** — `pytest` suite in `prototype/tests/test_core.py` (7 tests) |
| 2 | Have you set up your development environment? | **Yes** — Python 3.13 + `prototype/requirements.txt` (sentence-transformers, networkx, fastapi, pytest) |
| 3 | Have you developed a first iteration? | **Yes** — CLI pipeline: arXiv → SBERT → Louvain → A/B/C eval (`run_all.py`) |
| 4 | Have you written up your first iteration? | **Yes** — Draft report Ch.4 Implementation (submitted Jul 20) |
| 5 | What have you achieved this week? | See below |
| 6 | What do you plan to do next week? | See below |

---

## Q5 — What have you achieved this week?

This week I hardened ResearchGraph as Iteration 2 of the software artefact:

- Confirmed the development environment (`prototype/requirements.txt`) and ran the full CLI pipeline on a stratified arXiv corpus.
- Set up a **pytest** testing framework (`tests/test_core.py`) covering the relevance oracle, τ selection, precision@k, A/B/C ranking invariants, and recomputation of recorded macro P@5 (7/7 passing).
- Scaled the automatic evaluation corpus from 25 to **50 papers** (10 primary categories) and re-ran Systems A/B/C (macro P@5 0.524 / 0.564 / 0.576).
- Completed a diversity-bonus ablation and added a minimal FastAPI wrapper (`/papers`, `/similar`, `/pairs`) over pinned JSON artefacts.
- Wrote up Iteration 1 in the **Draft report** (Chapter 4 Implementation) and submitted the PDF on Coursera (20 Jul 2026).

The React/D3 UI and PostgreSQL store are still planned; Iteration 1 remains a verified CLI core with tests and a thin HTTP API.

---

## Q6 — What do you plan to do next week?

1. Topic 7 work: systematically re-test Iteration 1 after any code changes; begin a **second iteration** (larger corpus toward hundreds of papers and/or minimal graph UI).
2. Prepare a prototype package for peer testing if required.
3. Start collecting materials for the **manual n = 50** labelling rubric (Final evaluation).
4. Keep Draft feedback (when returned) for incorporation into the Final report.
