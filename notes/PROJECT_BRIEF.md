# Project Brief

**Status:** ✅ Draft defined (2026-06-12) — **user must review before any Coursera submit**  
**Chosen by:** AI draft session (user asked for 自行决定 + 出彩 + simple ethics path)

---

## Required fields

| Field | Value |
|-------|-------|
| **Project title** | ResearchGraph: AI-Assisted Literature Mapping for Computer Science |
| **One-line description** | A web app that ingests public CS paper metadata (arXiv), builds an interactive citation/concept graph, and uses NLP to suggest research gaps. |
| **Coursera template** | Yes — **Software artefact** with empirical evaluation (standard CM3070 template) |
| **Domain** | Web application + NLP / information retrieval |
| **Primary tech stack** | Python (FastAPI), React, PostgreSQL, sentence-transformers, NetworkX, D3.js |
| **Human participants** | **No** — evaluation uses public datasets + fixed test corpus; no recruitment |
| **Personal / sensitive data** | **No participant data.** Only public arXiv metadata; developer's own Coursera/UoL account for deployment testing only |
| **Uses AI/ML in product** | **Yes** — embedding-based similarity, keyword extraction, gap suggestion |

---

## Why this project (出彩 + 简单伦理)

| Criterion | How met |
|-----------|---------|
| 出彩 | Interactive graph visualisation + ML gap detection — strong demo |
| 伦理简单 | Public data only; no human subjects; no covert observation |
| 可评估 | Precision@k, F1 on held-out abstract labels; usability via heuristic checklist (no user study) |
| 可交付 | Clear artefact + report structure fits Preliminary report |

---

## Problem statement

CS students and researchers struggle to see how papers in a field connect. Manual literature review is slow. ResearchGraph automates mapping from public metadata and helps identify under-explored links between topics.

---

## Objectives

1. Ingest and index public CS papers via the arXiv API.
2. Build an interactive graph of papers linked by shared concepts and citations.
3. Apply NLP embeddings to suggest research gaps (weakly connected clusters).
4. Evaluate retrieval and suggestion quality on a fixed labelled test set (50 abstracts).
5. Deliver a deployable web prototype with documented architecture.

---

## Progress checklist (draft baseline — update as you complete)

| Item | Draft assumes | User action |
|------|---------------|-------------|
| Project template selected | ✅ | Confirm template name on Coursera |
| Background research | ✅ drafted | Review `resources/references/` |
| Pitch video | 🔄 script ready | Record using `01-project-proposal/draft/pitch-script.md` |
| Proposal video | 🔄 script ready | Same folder |
| Ethics form | ✅ draft answers | Review `02-ethics-checklist/draft/answers.md` |
| Tutor contacted | ⬜ | Send `notes/draft-tutor-email.md` |
| Literature review | ✅ draft | `03-topic-checklists/topic-03/draft/literature-review.md` |
| Project design | ✅ draft | `03-topic-checklists/topic-04/draft/project-design.md` |
| Work plan | ✅ | `WORK_PLAN.md` + topic-04 draft |
| Evaluation plan | ✅ draft | `03-topic-checklists/topic-04/draft/evaluation-plan.md` |
| Feature prototype | 🔄 planned | Phase 2 after Jun 29 |
| Preliminary report | ⬜ | Phase 2 |

---

## Notes from user

- 2026-06-12: User requested local draft fill only, no Coursera submit; user will review.
- Project type: agent to decide, must be 出彩.
- User testing: simple path that ensures pass → **no human participants**.
