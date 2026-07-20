# Quality Uplift — Adversarial Review v3 → v4 → v5

**Date:** 2026-06-12  
**Goal:** Move from "safe pass (~55%)" to "sound upper second (~62–66%)" **without fabricated data**

---

## v5 update (data integrity)

Per user requirement: **no fictional empirical results.** v5 replaces all numeric examples with `XX` / `[TBD — post-MVP]`. See `DATA_PLACEHOLDERS.md`. Quality structure from v4 retained (formal defs, trade-offs, rubrics); scores filled only after MVP runs.

---

## Why v3 was "底线"

| Tell | v3 problem | v4 fix |
|------|------------|--------|
| Template voice | Lists features, rarely argues | Critical note after Table 1; §2.4 synthesis |
| Thin prototype | "Preliminary observation (to be updated)" sounded like fake results | Honest protocol + empty results table to fill after demo |
| Abstract checklist | Listed sections | States problem, method, evaluation, contribution in 120 words |
| No design judgement | τ, Louvain, n=50 stated without alternatives | §3.6 trade-offs table |
| Algorithm hand-waving | Steps without definitions | §3.2 formal G, C, meta-graph, score formula + illustrative walkthrough |
| Weak conclusion | Restated aims | Links lit → design → prototype; states contingency if P@5 fails |

---

## Changes applied in v4

### Structure (+350 words, total ~3,380)

- **§1.5 User scenario** — concrete MSc student walkthrough  
- **§1.4 Design thread** — golden thread sentence  
- **§2.4 Synthesis** — explicit "Therefore ResearchGraph adopts…"  
- **§3.6 Design decisions table** — Louvain vs k-means, model choice, n=50  
- **§3.1 API contract + data flow** — JSON example, pgvector scalability note  

### Technical depth

- Formal under-connected pair definition with meta-graph  
- Worked P@5 calculation (single seed, illustrative)  
- Labelling rubric + blind protocol + fair Systems A/B/C  
- Temporal proxy defined honestly (not "expert gap validation")  

### Academic polish

- Stronger abstract and conclusion  
- Removed vague "concrete need" / "valuable for exploration"  
- Added Fortunato (2010), Weeber et al. (2001), Adamic & Adar (2003) — refs 14→17  

### Integrity

- **No fabricated prototype numbers** — §4.3 table left for post-demo fill  
- Synthetic walkthrough in §3.2 explicitly labelled "illustrative"  
- Removed past-tense claims about transformer query results  

---

## Predicted band

| Version | Band | Notes |
|---------|------|-------|
| v3 | 54–58% | Complete but thin evidence |
| **v4 (before demo)** | **58–62%** | Strong design + critical voice |
| **v4 + filled §4.3 table + MP4** | **62–66%** | Examiner: prototype evidence is the main uplift lever |

---

## To reach 65%+ (your next 2 hours)

1. **Run** `similarity_demo.py` → fill §4.3 results table with real arXiv IDs, scores, timings  
2. **Record MP4** showing the same run (links report ↔ video)  
3. **Optional:** one architecture diagram (export from draw.io) replacing ASCII box — +1–2% presentation  

Do **not** add: more references, user study, full API spec, Gantt chart.
