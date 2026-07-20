# Preliminary Report — Multi-Agent Adversarial Review Log

**Date:** 2026-06-12 (Session 7)
**Process:** Wrote v1 draft → ran 3 parallel adversarial subagents → synthesised fixes → produced v2.

## Reviewers

| Agent | Role | Link |
|-------|------|------|
| 1 | Strict university examiner (mark-loss hunt) | [examiner](ad64a1cc-bb19-4db5-9861-8fc7ad33f74f) |
| 2 | Academic integrity & consistency auditor | [consistency](136a9bab-86b9-4811-b0d8-b37c41f02fc8) |
| 3 | Skeptical technical reviewer (validity/feasibility) | [technical](6a003ee5-9427-41ac-9b9b-707af28ed2c4) |

## Verdicts (v1)

- **Examiner:** competent, would pass; predicted **low–mid 50s** as-is, **high 60s–70s** with fixes. Biggest issues: descriptive (not critical) lit review; under-specified "gap" algorithm; unjustified targets; thin evaluation validity; buffer-free timeline.
- **Consistency:** report itself SAFE (correct planned tense, no fabricated numbers, real citations). **One HIGH landmine OUTSIDE the report:** `topic-05/draft/answers.md` Q4 fabricated a prototype + peer feedback + "P@5 = 0.58" contradicting the No/No/No checklist answers.
- **Technical:** report passes once scope is *reduced*: drop citation edges (arXiv has none), downgrade "research gaps" → mechanically-defined "under-connected pairs", break labelling circularity, add a fair SBERT-only baseline.

## Fixes applied in v2

| # | Finding (source) | Severity | Fix in v2 |
|---|------------------|----------|-----------|
| 1 | topic-05 Q4 fabrication (Consistency) | HIGH | **Fixed local file** `topic-05/draft/answers.md` — rewritten in planned tense, removed prototype/peer-feedback/P@5. (Coursera copy already honest.) |
| 2 | arXiv has no citation data (all 3) | HIGH | §6.3 explicit scoping decision: edges = semantic + shared-category/author; Semantic Scholar citations = optional stretch only. Removed citation edges from Abstract/Obj.2/data model. |
| 3 | "research gap" unverifiable (Examiner, Technical) | HIGH | Reframed throughout as "candidate under-connected pairs"; §6.4 concrete Louvain-based definition + ranking formula. |
| 4 | Evaluation circularity / single annotator (Examiner, Technical) | HIGH | §7.1 blind pre-registered labels; §7.2 independent oracle (category co-membership) + temporal link-prediction check; §7.4 threats-to-validity. |
| 5 | Unfair baseline / ill-defined F1 (Technical) | MED | §7.3 added Baseline B (SBERT no graph); precision@k primary; F1 only on labelled pool. |
| 6 | Lit review too descriptive (Examiner) | MED | §4.1 comparison Table 1 deriving the gap; new §4.2 literature-based discovery (Swanson) + link prediction (Liben-Nowell & Kleinberg); §4.4 Louvain. References expanded 9 → 14. |
| 7 | Objectives not measurable/justified (Examiner) | MED | §3 objective table with acceptance tests; success = improvement over baseline. |
| 8 | Timeline buffer-free (Examiner) | MED | §8 added weeks 13–14 contingency + MVP cut line. |
| 9 | Missing requirements/ToC/threats (Examiner) | LOW–MED | Added Table of Contents, §5 Requirements, §7.4 threats. |
| 10 | Tense "is a three-tier"; in-text years; p95 method (Consistency, Examiner) | LOW | "designed as"; tool years in-text; N1 specifies measurement method. |

## Predicted outcome after v2

Per examiner rubric, v2 addresses all five top mark-losing items → expected **mid-to-high 60s** for a preliminary report, comfortably passing. Remaining optional polish: confirm Coursera word count; add a visual Gantt; a second labeller would further strengthen validity (not required to pass, and avoids any human-participant overhead).

## Still required from user

1. Confirm exact word-count/format on Coursera, trim/expand to fit.
2. Review v2, then export to PDF/required format and submit (≤ Jun 29 21:00 HKT).
