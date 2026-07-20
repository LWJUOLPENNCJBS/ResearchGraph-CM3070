# Gap Analysis — Topics + Draft Report vs Local Work

**Date:** 2026-07-19  
**Sources:** Coursera Grades + Draft report Instructions + Topics 6–10 questions + local `D:\UOL_finalProject`  
**Project:** ResearchGraph (software artefact + empirical evaluation)

---

## Coursera live status (2026-07-19)

| Item | Grade | Notes |
|------|-------|-------|
| Ethics + Topics 1–5 | **100%** each | Mid-term progress ≈ **3.10%** (= checklist weights only) |
| **Preliminary report (12.50%)** | **`--` / Locked** | Local PDF/MP4 materials exist; **not reflected as graded** — treat as critical unresolved |
| Project proposal | Overdue `--` | Still open as overdue item |
| Draft report | Open, due **Aug 17 21:00 HKT** | No local draft yet |
| Topics 6–10 | Open, due Sep 28 | No local answers yet |
| Final report | Open, due Sep 28 | 81.30% |

---

## Part A — Draft report (next due)

### Required (Coursera Instructions)

| # | Chapter | Max words | What markers expect |
|---|---------|-----------|---------------------|
| 1 | Introduction | 1000 | Concept, motivation, **state project template** |
| 2 | Literature review | 2500 | Revised from preliminary |
| 3 | Design | 2000 | Revised from preliminary |
| 4 | Implementation | 2000 | Implementation **to date**; algorithms, key code, screenshots/graphs |
| 5 | Evaluation | 2500 | Whole-project evaluation so far (not only feature prototype) |
| 6 | Conclusion | 1000 | Summary, themes, further work |
| — | **Total** | **≤ 9500** | Refs / title / figures excluded |
| — | Format | **PDF only** | **No video** for draft |

### Gap vs what we have

| Chapter | Have locally | Gap |
|---------|--------------|-----|
| 1 Intro | Strong — preliminary Part 1 | Small: restructure as Ch.1; add explicit **template name**; trim to ≤1000 |
| 2 Lit review | Strong — preliminary Part 2 | Small: revise with any tutor feedback (if none, self-revise); trim/expand to ≤2500 |
| 3 Design | Strong — preliminary Part 3 | Medium: mark what is **designed vs actually built**; drop aspirational stack that isn’t implemented yet, or label as planned |
| 4 Implementation | **Weak** | **Major gap.** Have CLI pipeline (`prototype/*.py`) + figures, **not** the designed FastAPI/React/PostgreSQL app. Need written “implementation to date”, key code excerpts, screenshots of CLI/output/graphs |
| 5 Evaluation | Partial — pilot P@5 on n=25 | **Major gap.** Draft needs **whole-project** evaluation (unit/integration tests, corpus scale, threats, progress vs objectives). Pilot alone is too narrow |
| 6 Conclusion | Missing as standalone chapter | Write ≤1000 from current status + next steps to final |
| PDF package | Preliminary PDF only | No `05-draft-report/` body yet |

**Bottom line for Draft:** ~60% of word budget can be recycled from preliminary (Ch.1–3). The **blocker is Ch.4–5**: need a clearer “iteration 1 product” story and broader evaluation than the June pilot.

---

## Part B — Topics 1–5 (already graded 100%)

| Topic | Coursera requirement (summary) | Local artefacts | Reality gap (substance, not grade) |
|-------|-------------------------------|-----------------|-------------------------------------|
| **1** Concept | Template, related work, pitch video, weekly text | Answers + pitch script | Pitch video was answered **No** (script only). Grade still 100% |
| **2** Proposal | Idea clarified, ethics, tutor contact, proposal video | Answers + tutor email draft | Tutor contact & proposal video likely **No**. Ethics done |
| **3** Background | Lit research, lit review, citations, reference list | `literature-review.md` + report Part 2 | Substantively OK for checklist |
| **4** Design/plan | Design, work plan, evaluation plan | topic-04 drafts + report Part 3 | Design docs exist; **implementation lagged design** |
| **5** Prelim | Peer revise, feature prototype, submit prelim | Report v8 + `prototype/` + MP4 script | Checklist graded; **preliminary report grade still empty** — upload/grade unresolved |

---

## Part C — Topics 6–10 (open until Sep 28)

### Topic 6 — Development (Weeks 11–12)

| # | Question | Local status | Gap |
|---|----------|--------------|-----|
| 1 | Testing framework set up? | No formal test suite (`pytest` etc.) | **Missing** |
| 2 | Dev environment set up? | Python env for `prototype/` | Partial — not full stack (no FastAPI/React/DB) |
| 3 | First iteration developed? | CLI MVP (`run_all.py`) | Partial — counts as feature prototype, not full product iteration |
| 4 | First iteration written up? | Described inside preliminary Part 4 | Partial — need dedicated iteration write-up for Topic 6 / Draft Ch.4 |
| 5–6 | Weekly progress text | Not drafted for T6 | **Missing** |

### Topic 7 — Testing and iteration (Weeks 13–14)

| # | Question | Local status | Gap |
|---|----------|--------------|-----|
| 1 | Appropriately tested first iteration? | Ad-hoc pilot metrics only | **Missing** systematic tests |
| 2 | Second iteration developed? | Still on same June CLI snapshot | **Missing** |
| 3 | Prototype submitted for peer testing? | No peer-test submission found | **Missing** (or answer No honestly) |
| 5–6 | Weekly text | — | **Missing** |

### Topic 8 — Academic writing (Weeks 15–16)

| # | Question | Local status | Gap |
|---|----------|--------------|-----|
| 1 | New iteration developed? | No | **Missing** |
| 2 | Latest iteration tested? | No | **Missing** |
| 3 | Prelim feedback folded into draft report? | No draft report; prelim may lack returned feedback | **Missing** — start draft anyway with self-review |
| 5–6 | Weekly text | — | **Missing** |

### Topic 9 — Career / portfolio (Weeks 17–18)

| # | Question | Local status | Gap |
|---|----------|--------------|-----|
| 1 | Another iteration developed & tested? | No | **Missing** |
| 2 | Portfolio framing considered? | No write-up | **Missing** (easy win) |
| 3 | Peer testing prototype submitted? | No | **Missing** / No |
| 4 | Draft report completed & submitted? | No | **Blocked by Draft due Aug 17** |
| 5–6 | Weekly text | — | **Missing** |

### Topic 10 — Completing the project (Weeks 19–20)

| # | Question | Local status | Gap |
|---|----------|--------------|-----|
| 1 | Final evaluation planned? | Evaluation plan exists (topic-04 / report) but not “final” plan | Partial — update for n=50 + full system |
| 2 | Video demo planned? | Have prelim MP4 script only | Partial — need **final** 3–5 min plan |
| 3 | Completion plan for last weeks? | `WORK_PLAN.md` outdated (Jun) | **Needs rewrite** to Aug–Sep |
| 4–5 | Progress + endgame quality plan | — | **Missing** |

---

## Part D — Product vs design ambition

| Designed (PROJECT_BRIEF / report) | Actually built | Gap severity |
|-----------------------------------|----------------|--------------|
| FastAPI backend | — | High for Final; Draft can document CLI as Iteration 1 |
| React + D3.js UI | — | High |
| PostgreSQL + pgvector | JSON snapshot files | High |
| ≥2000 papers indexed | 25 stratified papers | High for Obj.1 |
| Interactive under-connection UI | CLI + static PNG figures | Medium for Draft; High for Final |
| Manual n=50 evaluation | Auto oracle n=25 pilot | Medium |
| Public repo link (Final) | Local folder only | Needed before Final |

---

## Priority order (recommended)

1. **Clarify Preliminary report** on Coursera (why grade `--`) — 12.50% at risk  
2. **Draft report by Aug 17** — build Ch.4–6 around current CLI as Iteration 1; be honest about not-yet-built web stack  
3. **Iteration 2 before Final** — minimal web UI *or* expanded CLI + tests + larger corpus (pick one path)  
4. **Topics 6–9** — fill after each real iteration; Topic 9 Q4 depends on Draft submit  
5. **Topic 10 + Final** (PDF ≤10500 + MP4 3–5 min + public repo)

---

## Honest one-liner

Checklists mid-term are done; **writing + CLI prototype are ahead of the full product**. The Draft’s hard gaps are **Implementation & whole-project Evaluation**; Topics 6–9 mostly need **real second/third iterations + tests (+ peer testing if you choose Yes)**.
