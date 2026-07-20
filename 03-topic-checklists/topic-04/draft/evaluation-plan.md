# Evaluation Plan (Draft)

**Project:** ResearchGraph  
**Human participants:** None

---

## 1. Objectives

Demonstrate that ResearchGraph retrieves relevant related papers and proposes meaningful gaps compared to a baseline (keyword co-occurrence only).

## 2. Test corpus

- 50 CS paper abstracts from arXiv (cs.AI, cs.CL, cs.LG), stratified by year.
- Developer labels relevant neighbours for each seed (binary relevance per candidate pair).
- Stored locally; no recruitment.

## 3. Metrics

| Metric | Definition | Target |
|--------|------------|--------|
| Precision@5 | Relevant in top 5 / 5 | ≥ 0.60 |
| F1 | Harmonic mean of precision & recall on edges | ≥ 0.55 |
| Latency | p95 API response for 20-node graph | < 3s |

## 4. Baselines

1. **Keyword baseline:** TF-IDF cosine similarity on abstracts.
2. **Proposed system:** Sentence-BERT embeddings + graph expansion.

## 5. Usability (no user study)

Automated checklist: search works, graph renders, gap panel shows ≥1 suggestion for 8/10 test queries.

## 6. Limitations

- arXiv CS subset may not generalise to all fields.
- Labels are single-annotator (developer) — acknowledged in report.

## 7. Timeline

| Week | Activity |
|------|----------|
| 9–10 | Label 50 abstracts; run baseline |
| 11–12 | Run embedding system; compare |
| 13 | Write results section for draft report |
