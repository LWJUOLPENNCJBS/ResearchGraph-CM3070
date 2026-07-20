# Iteration 3 — N2 latency (Topic 8)

**Date:** 2026-07-20

| Metric | Value |
|--------|-------|
| Endpoint | `GET /similar` (cached embeddings) |
| Runs | 50 (+5 warm-up) |
| p95 | **~15.6 ms** |
| N2 target | < 800 ms |
| Result | **Pass** |

Artefact: `prototype/results/latency_n2.json`  
Runner: `python measure_latency.py`
