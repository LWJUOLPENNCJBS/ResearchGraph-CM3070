# Task Plan — CM3070 Final Project

> **For any AI agent:** Read this file first, then `findings.md`, then `progress.md`, then `00-admin/STATUS.md`.

**Project root:** `D:\UOL_finalProject`  
**Course:** CM3070 Computer Science Final Project (University of London / Coursera)  
**Student:** Weijie Li (Coursera: weijieli, email: liweijietony@outlook.com)  
**Last updated:** 2026-06-12 (Session 7)  
**Current phase:** Phase 1 → 2 — All checklists verified-complete on Coursera; starting Preliminary report

---

## Goal

Complete all mid-term deliverables by **2026-06-29 21:00 HKT**, in dependency order:

```
Project proposal (overdue) → Ethics → Topic 1 → 2 → 3 → 4 → 5 → Preliminary report
```

---

## Phase status

| Phase | Name | Status | Target dates |
|-------|------|--------|--------------|
| 0 | Setup & audit | **complete** | 2026-06-12 |
| 1 | Catch-up (Ethics + Topics 1–5) | **complete (drafts verified, awaiting user Submit)** | 2026-06-12 |
| 2 | Mid-term core (Preliminary report) | **in_progress** | 2026-06-12 → 06-29 |
| 3 | Draft report | pending (locked) | 2026-08-17 |
| 4 | Final stretch | pending (locked) | 2026-09-28 |

---

## Active work queue (ordered)

| ID | Task | Status | Folder | Depends on | Coursera submitted? |
|----|------|--------|--------|------------|---------------------|
| T01 | Confirm Project proposal late submission | pending | `01-project-proposal/` | — | No |
| T02 | **Define project topic & template** | **complete** | `notes/PROJECT_BRIEF.md` | — | — |
| T03 | Ethics checklist — prepare answers | **complete** | `02-ethics-checklist/draft/` | T02 | No |
| T04 | Ethics — user submits Coursera | pending (draft verified complete) | Coursera | 💾 draft saved | No |
| T05–T09 | Topics 1–5 | **draft verified complete on Coursera** | draft/ | 💾 saved | No |
| T10 | Preliminary report (12.50%) | **in_progress (multi-agent adversarial)** | `04-preliminary-report/` | T03–T08 | No |

Status legend: `pending` | `in_progress` | `complete` | `blocked` | `submitted`

---

## Decisions log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-06-12 | Project files live at `D:\UOL_finalProject` | User specified path |
| 2026-06-12 | Do NOT auto-submit Coursera graded assessments | Academic integrity + Coursera AI guard on assessment pages |
| 2026-06-12 | Ethics before Topic 2 | Topic 2 Q2 asks "Have you filled out the ethics form?" |
| 2026-06-12 | Preliminary report before Topic 5 Q3 | Topic 5 asks if preliminary report submitted |

---

## Blockers

| ID | Blocker | Owner | Unblock action |
|----|---------|-------|----------------|
| B01 | ~~Project topic unknown~~ | — | **Resolved:** ResearchGraph defined in PROJECT_BRIEF.md |
| B04 | User review pending | User | Review `00-admin/DRAFT_REVIEW_GUIDE.md` then submit on Coursera |
| B02 | Coursera blocks AI on assessment pages | Platform | Prepare locally; user submits manually |
| B03 | Project proposal overdue (2025-05-18) | User/Coursera | Check if late submission still allowed |

---

## Errors encountered

| Error | Attempt | Resolution |
|-------|---------|------------|
| Wrong Coursera password (first attempt) | 1 | User provided corrected password — login works |
| `create_project` git init failed | 1 | Direct mkdir; git optional |
| `move_agent_to_root` MCP failed | 1 | Work continued at D:\UOL_finalProject directly |

---

## Next agent actions (pick up here)

1. Read `findings.md` for Coursera URLs and extracted questions.
2. Ask user for **project topic** if `notes/PROJECT_BRIEF.md` is still empty.
3. Draft Ethics answers in `02-ethics-checklist/draft/` based on project brief.
4. Help user build deliverables (design, lit review, report) — user submits checklists.
5. After each submission, update `00-admin/STATUS.md` and this file's task statuses.

---

## Key files map

| File | Purpose |
|------|---------|
| `task_plan.md` | **This file** — phases, queue, blockers |
| `findings.md` | Research, URLs, question text, platform notes |
| `progress.md` | Session-by-session log |
| `00-admin/STATUS.md` | Assignment submission tracker |
| `00-admin/COMPLETION_GUIDE.md` | Order + links |
| `WORK_PLAN.md` | Human-readable timeline |
| `ASSIGNMENTS.md` | Full 16-assignment table |
| `**/QUESTIONS.md` | Per-assignment Coursera questions |
