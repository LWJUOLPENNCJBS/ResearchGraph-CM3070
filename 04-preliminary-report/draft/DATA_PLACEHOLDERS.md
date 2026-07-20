# Data Placeholders — Preliminary Report

**Policy (user requirement, 2026-06-12):** No fabricated empirical results in any submitted document. Values not yet measured are marked **`XX`** or **`[TBD — post-MVP]`**.

---

## Where to fill after MVP

| Location | Table / field | What to run | When |
|----------|---------------|-------------|------|
| §3.1 | Storage estimate `XX` MB | Count embedding bytes × corpus size | After ingestion MVP |
| §3.2 | Threshold τ = `XX` | Tune on 10-paper dev split | After similarity MVP |
| §3.3 | p50 / p95 latency | 100 timed API requests | After API MVP |
| §3.4 | Systems A/B/C macro P@5 | Full 50-seed benchmark | Evaluation sprint |
| §3.4 | Temporal hit-rate `XX`% | Temporal proxy script | Evaluation sprint |
| §4.3 Table 3 | Prototype output rows | `similarity_demo.py` | Before PDF + MP4 |
| §4.3 Table 4 | Pair walkthrough | PairDetector on live graph | After graph MVP |
| §4.3 | Pass criteria Result column | Manual rubric + timing | Before submission |
| §4.4 | MP4 video | Screen record demo | Before Coursera Q2 |

---

## What is NOT empirical data (OK to keep)

- Literature review claims (cited sources)
- Formal definitions (G, τ, score formula) — τ value itself is `XX` until tuned
- Design decisions and trade-offs table
- Work plan milestones
- API JSON **schema** (field names only; scores = `"XX"`)
- P@5 **formula** definition (not a reported result)

---

## Submission checklist

Before exporting PDF:

- [ ] Search report for digits that look like results (0.68, 0.71, 0.60, etc.) — replace with XX or real measured values
- [ ] Table 3–4 filled OR clearly still TBD if submitting interim draft (prefer fill before final submit)
- [ ] Abstract/conclusion use future/conditional tense for validation
- [ ] MP4 matches Table 3 data

---

## Quick find-replace after MVP

In `preliminary-report.md`, replace:

```
XX  →  actual values in tables only
[TBD — post-MVP]  →  remove tag once filled
```

Keep a copy of the pre-fill v5 draft in git if using version control.
