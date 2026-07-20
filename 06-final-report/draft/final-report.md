# Final report — working draft (metrics-aligned)

> Build toward ≤10 500 words PDF. Numbers below are pinned to `prototype/METRICS_PIN.md`.
> Incorporate `05-draft-report/DRAFT_ERRATA.md` before any staff-facing claim.

**Public repository:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Template:** Software artefact with empirical evaluation

---

## 1 Aims and objectives (≤1500)

**Primary success criterion (Final):** macro P@5 on a **manually labelled** n=50 set with System B > System A.  
Auto category-oracle results are **proxy** evidence only until `manual_eval/` is complete.

### Objectives (honest acceptance)

| Obj | Acceptance (Final) | Status |
|-----|--------------------|--------|
| 1 Ingest & index | Demonstrated at n=50 stratified snapshot + storage extrapolation | Partial (not ≥2000) |
| 2 Similarity graph | SBERT + Louvain; threshold and mutual_knn both measured | Met |
| 3 Under-connected pairs | Mode-conditional; non-zero under mutual_knn | Met (with threats) |
| 4 Ranking A/B/C | Macro P@5 tables with JSON provenance | Met (auto); manual pending |
| N2 Latency | Warm `/similar` p95 < 800 ms (TestClient, cached) | Met with harness caveat |

---

## 5 Evaluation tables (pinned)

### Iteration 1 freeze (n=25, threshold)

Source: `prototype/results/iteration1_n25/evaluate_pilot.json`

| System | Macro P@5 |
|--------|-----------|
| A TF-IDF | 0.384 |
| B Embedding | 0.400 |
| C Full | 0.392 |

### Iteration 2 mode comparison (n=50)

Source: `prototype/results/iteration2_compare.json`

| Mode | Edges | Strict (union) | A | B | C |
|------|-------|----------------|---|---|---|
| threshold | 305 | 0 | 0.524 | 0.564 | 0.576 |
| mutual_knn k=5 | 82 | 85 | 0.524 | 0.564 | 0.556 |

Live artefacts use **mutual_knn**.

### N2

Source: `prototype/results/latency_n2.json` — warm cached path; not cold SBERT / not real HTTP.

### Manual study

Source: `prototype/results/manual_eval_macros.json` — **pending complete labels**.

---

## Remaining chapters

Reuse Draft Ch.2–4 structure; expand Ch.4 for Iterations 1–3; rewrite Ch.5–6 per errata; append public repo URL and video storyboard from `VIDEO_PLAN.md`.
