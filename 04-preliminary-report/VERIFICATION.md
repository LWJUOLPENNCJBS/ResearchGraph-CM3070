# Prototype Verification Log

**Canonical freeze for Preliminary / Draft Iteration 1:** `prototype/results/iteration1_n25/`  
**Live Iteration 2+ artefacts:** `prototype/results/*.json` with `graph_mode: mutual_knn`  
**Pin doc:** `prototype/METRICS_PIN.md`

## Pass / fail summary (stratified, n = 25, frozen)

| Check | Result | Evidence |
|-------|--------|----------|
| arXiv fetch (stratified) | **Pass** | `iteration1_n25/corpus_snapshot.json` — 25 papers |
| Sentence-BERT embeddings | **Pass** | embedding_backend=sentence_transformers |
| Inference latency (N1) | **Pass** | load **9.45 s**, inference **0.89 s** (`iteration1_n25/similarity_demo.json`) |
| Louvain graph | **Pass** | 75 edges, 4 communities, τ=0.323 |
| Strict under-connected (threshold) | **0** | mode-specific; **not** universal at n≤50 |
| Pilot macro P@5 (n = 25) | **A=0.384, B=0.400, C=0.392** | `iteration1_n25/evaluate_pilot.json` |

## Live n=50 (do not confuse with n=25)

| Mode | A | B | C | Strict (union) | Source |
|------|---|---|---|----------------|--------|
| threshold | 0.524 | 0.564 | 0.576 | 0 | `iteration2_compare.json` |
| mutual_knn | 0.524 | 0.564 | 0.556 | 85 | live `evaluate_pilot.json` |

## N2

`latency_n2.json` — warm cached-embedding `/similar` via FastAPI TestClient; p95 ≪ 800 ms. Not network / cold SBERT.

## Honest findings

1. Embeddings beat TF-IDF (B > A) on auto oracle — core hypothesis supported at n=25 and n=50.
2. System C vs B is **mode-sensitive** (C>B threshold; C<B knn).
3. Strict emptiness is **threshold-only** at this corpus size.
4. Category oracle remains a proxy — **manual n=50** is the Final primary criterion (`manual_eval/`).

## Remaining for Final package

- [ ] Complete manual labels
- [ ] Final PDF ≤10 500 words + spoken MP4 3–5 min
- [ ] Public repo URL in report (this repository)
- [ ] Resolve Preliminary grade `--` on Coursera if still blank
