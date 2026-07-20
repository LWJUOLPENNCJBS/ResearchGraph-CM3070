# AI Agent Handoff — READ THIS FIRST

**Project:** CM3070 Computer Science Final Project  
**Root:** `D:\UOL_finalProject`  
**Student:** Weijie Li (liweijietony@outlook.com / Coursera: weijieli)

---

## Boot sequence (mandatory)

Read in this order before doing anything:

1. **`task_plan.md`** — current phase, task queue, blockers
2. **`findings.md`** — Coursera URLs, platform rules, discoveries
3. **`progress.md`** — what previous sessions did
4. **`00-admin/STATUS.md`** — submission status per assignment
5. **`notes/PROJECT_BRIEF.md`** — project definition (may be empty)

---

## Hard rules

| Rule | Why |
|------|-----|
| **Do NOT auto-submit Coursera graded assessments** | Academic integrity; Coursera AI guard blocks it |
| **Do NOT store passwords in files** | Security |
| **Update `task_plan.md` + `progress.md` before ending session** | Continuity for next agent |
| **Update `STATUS.md` after any Coursera submission** | Single source of truth |
| **Follow dependency order** | Ethics → Topic 1 → … → Topic 5 → Preliminary report |

---

## Current state (snapshot)

| Item | Value |
|------|-------|
| Phase | 1 — Catch-up (in progress) |
| Next deadline | 2026-06-29 21:00 HKT |
| Submissions on Coursera | **0 / 16** |
| Active blocker | **B01: Project topic not defined** |
| User last request | Complete Ethics + Topics 1–5; set up continuity tracking |

---

## What to do next

```
IF notes/PROJECT_BRIEF.md is empty:
  → Ask user for project title, template, domain, human participants, progress so far

IF PROJECT_BRIEF.md is filled:
  → Draft 02-ethics-checklist/draft/answers.md
  → Help build deliverables (design, lit review, report) in respective folders
  → User manually submits on Coursera using QUESTIONS.md as guide
  → Mark tasks complete in task_plan.md
```

---

## File quick reference

```
D:\UOL_finalProject/
├── task_plan.md          ← phases + task queue (UPDATE EACH SESSION)
├── findings.md           ← discoveries (UPDATE AFTER RESEARCH)
├── progress.md           ← session log (APPEND EACH SESSION)
├── 00-admin/
│   ├── AGENT_README.md   ← this file
│   ├── STATUS.md         ← submission tracker
│   └── COMPLETION_GUIDE.md
├── notes/
│   └── PROJECT_BRIEF.md  ← user project definition
├── 02-ethics-checklist/QUESTIONS.md
└── 03-topic-checklists/topic-0X/QUESTIONS.md
```

---

## Coursera login

- Account works (verified 2026-06-12)
- Use Cursor browser plugin; do not store password in repo
- Grades: https://www.coursera.org/learn/uol-cm3070-computer-science-final-project/home/assignments
