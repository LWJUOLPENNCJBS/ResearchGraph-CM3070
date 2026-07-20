# Adversarial Multi-Agent Review

**Date:** 2026-06-12  
**Scope:** Ethics + Topic 1–5 Coursera drafts (saved, NOT submitted)  
**Project:** ResearchGraph  
**Method:** 3-agent adversarial review (Strict Examiner | Student Advocate | Consistency Auditor)

---

## Executive verdict

| Verdict | Meaning |
|---------|---------|
| **Can submit now (after minor edits)** | Ethics, Topic 3, Topic 4 |
| **Submit with No’s / reword text** | Topic 1, Topic 2 |
| **Do NOT submit yet** | Topic 5 (as currently filled) |
| **Separate blocker** | Project proposal (overdue May 2025) |

**Bottom line:** Coursera drafts contain **false Yes answers** on pitch video, ethics “completed”, prototype, and peer feedback. Fix before Submit or risk integrity issues.

---

## Agent 1 — Strict Examiner (attack)

### CRITICAL findings

| ID | Issue | Location |
|----|-------|----------|
| C1 | **Prototype claimed but no code** | Topic 5 Q2, Q4 (P@5=0.58) |
| C2 | **Pitch video Yes but script only** | Topic 1 Q3 |
| C3 | **Ethics “filled” but not submitted** | Topic 2 Q2 |
| C4 | **Peer feedback Yes — no evidence** | Topic 5 Q1 |
| C5 | **Weekly diary fiction** — all created same day | Topics 1–5 Q4/Q5 |
| C6 | **Project proposal missing** | Overdue 13 months |

### HIGH findings

- Topic 2 Q5 says “waiting for tutor” but Q3 = No  
- Literature review citation errors (Connected Papers mis-attributed)  
- Topic 5 Q4 claims report draft; `04-preliminary-report/` empty  
- Timeline incoherence across topics  

---

## Agent 2 — Student Advocate (defense)

### DEFENSIBLE AS-IS

| Assignment | What holds up |
|------------|---------------|
| **Ethics** | Q1 No; Q3–Q9 No; **Q10 Yes + Q13** (AI disclosure is correct); no human subjects |
| **Topic 3** | Lit review draft exists; checklist asks “written?” not “publication ready?” |
| **Topic 4** | Design/work/eval plans documented in markdown |
| **Topic 2** | **If** Q2=No, Q3=No, Q6=No kept honest |

### FIX BEFORE SUBMIT

| Assignment | Required change |
|------------|-----------------|
| **Ethics** | Remove “future peer feedback” hedge in Q2 |
| **Topic 1** | Q3 → **No** unless video recorded; rewrite Q4/Q5 as catch-up |
| **Topic 2** | Q2 → **No** until ethics submitted; fix Q5 tutor wording |

### MUST NOT SUBMIT YET (as filled)

| Assignment | Why |
|------------|-----|
| **Topic 5** | Q1=Yes, Q2=Yes unsupported; Q4 fabricates prototype metrics |
| **Preliminary report** | Not uploaded (12.50% weight) |

---

## Agent 3 — Consistency Auditor (cross-topic)

### Contradiction matrix (top items)

| A | B | Severity | Fix |
|---|---|----------|-----|
| T2 Q2 = Yes | Ethics not submitted | **High** | Submit ethics first OR T2 Q2 = No |
| T5 Q4 “report draft” | Empty `04-preliminary-report/` | **High** | Write report or reword Q4 |
| T1 Q3 = Yes | Only pitch script exists | **Medium** | Q3 = No |
| T2 Q3 = No | T2 Q5 “waiting for tutor” | **Medium** | Reword Q5 |
| T5 Q1 peer feedback | Ethics “no participants” | **Medium** | Clarify = writing feedback only |
| T5 Q2 prototype Yes | No codebase | **Medium** | Q2 = No |

---

## Required Coursera field changes (before Submit)

### Ethics checklist
- [ ] Q2: Remove peer-feedback future paragraph  
- [ ] Verify Q10=Yes, Q13 filled (keep)  
- [ ] **Submit first** in dependency chain  

### Topic 1
- [ ] **Q3 → No** (until pitch video recorded)  
- [ ] Q4/Q5: Change “This week” → “During catch-up (Jun 2026)…”  

### Topic 2
- [ ] **Q2 → No** until ethics submitted (or submit ethics then Yes)  
- [ ] Q3 = No (until tutor email sent) — OK  
- [ ] Q6 = No — OK  
- [ ] Q5: Remove “waiting for tutor feedback”  

### Topic 3
- [ ] Can submit as-is (optional citation polish)  

### Topic 4
- [ ] Can submit as-is after narrative date fix  

### Topic 5
- [ ] **Q1 → No** (unless real peer feedback)  
- [ ] **Q2 → No** (until MVP exists)  
- [ ] Q3 = No — keep until preliminary report uploaded  
- [ ] Q4: Remove P@5=0.58 and prototype claims; say “planned”  

---

## Recommended submit order

```
1. Fix Ethics Q2 → Submit Ethics
2. Submit Topic 3 + Topic 4 (after text date fix)
3. Topic 1 (Q3=No) + Topic 2 (Q2=No, Q3=No, Q6=No)
4. Build MVP + write preliminary report
5. Submit preliminary report (12.50%)
6. Fix Topic 5 → resubmit Topic 5
7. Record videos → update Topic 1 Q3 / Topic 2 Q6
8. Resolve overdue project proposal
```

---

## Honest narrative (use if examiner asks)

> ResearchGraph is a desk-based software artefact using public arXiv metadata, with no human research participants and offline IR evaluation. I delayed structured work; in June 2026 I consolidated planning documents and am submitting checklists to reflect **actual** completion — using **No** where work is still outstanding (tutor, videos, prototype, preliminary report). Q10 **Yes** reflects responsible AI ethics disclosure.

---

## Agent IDs (for follow-up)

- Strict Examiner: `b1a9ba88-929f-4756-83a2-474cd86c6d78`
- Student Advocate: `d0f48beb-4499-47cf-803e-5d9870452a22`
- Consistency Auditor: `8f620a23-c25c-4da8-aa5a-971ef31a556d`

---

## Next action for user

1. Open each Coursera draft via links in `COMPLETION_GUIDE.md`  
2. Apply field changes in table above  
3. Save draft → review → Submit per assignment when ready  
4. Ask agent to apply Coursera fixes automatically if desired
