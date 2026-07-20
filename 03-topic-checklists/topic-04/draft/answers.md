# Topic 4 Checklist — Draft Answers

> **NOT SUBMITTED.** Project: ResearchGraph

| # | Question | Answer |
|---|----------|--------|
| 1 | Written a project design? | **Yes** — `draft/project-design.md` |
| 2 | Written a work plan? | **Yes** — `draft/work-plan-excerpt.md` + root `WORK_PLAN.md` |
| 3 | Written an evaluation plan? | **Yes** — `draft/evaluation-plan.md` |
| 4 | What achieved this week? | See below |
| 5 | What plan next week? | See below |

---

## Q4 — What have you achieved this week?

- Completed project design: three-tier architecture (React frontend, FastAPI backend, PostgreSQL + embedding service).
- Defined core modules: Ingestion, GraphBuilder, SimilarityEngine, GapSuggester, API layer.
- Produced work plan aligned to CM3070 milestones (prototype → preliminary report → full implementation).
- Wrote evaluation plan: offline metrics on 50-abstract test set; no human subjects; success criteria defined (P@5 ≥ 0.6 target).

---

## Q5 — What plan next week?

1. Build MVP: search arXiv → display 20-node graph.
2. Integrate sentence-transformers for edge weighting.
3. Draft preliminary report sections 1–4 using design + lit review.
4. Set up GitHub CI for linting and unit tests.
