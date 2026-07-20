# Portfolio framing — ResearchGraph

**For Topic 9.** How this project would appear in a job / postgraduate portfolio.

## One-line pitch

ResearchGraph is a reproducible NLP + graph pipeline that ranks *under-connected* CS papers on arXiv and exposes provenance (scores + ids) via CLI, tests, and a small web API.

## Portfolio artefact list

| Artefact | Where | Why it matters to employers |
|----------|-------|-------------------------------|
| Verified CLI pipeline | `prototype/run_all.py` | End-to-end data → model → eval |
| Automated tests | `prototype/tests/` (13+) | Regression discipline |
| Ablation study | `results/ablation_bonus.json` | Scientific honesty about hyperparameters |
| Sparse-graph iteration | mutual k-NN (`pair_demo.py`) | Iteration based on measurement |
| API + dashboard | `api_server.py` `/dashboard` | Productisation beyond notebook |
| Written reports | Preliminary + Draft | Academic communication |

## Roles this demonstrates

- Applied ML / information retrieval (Sentence-BERT, P@5 baselines)
- Graph analytics (Louvain, sparsification)
- Software engineering (pytest, FastAPI, reproducible snapshots)
- Research communication (word-limited reports, threats to validity)

## GitHub README bullets (when repo is public)

1. Problem: citation maps show *visible* links; we surface semantic neighbours that are structurally distant.  
2. Method: stratified arXiv ingest → embeddings → threshold or mutual-kNN graph → A/B/C eval.  
3. Result snapshot: on n=50, B 0.564 > A 0.524; sparsification yields 85 strict pairs (0 under dense threshold).  
4. Run: `pip install -r requirements.txt && python run_all.py`.

## Career next step

Frame as: “solo research-software project with empirical evaluation” for RA / ML engineer / backend-with-ML applications — emphasise tests and honest failed strict-isolation finding, not only demos.
