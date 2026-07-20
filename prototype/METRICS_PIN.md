# Metrics pin (canonical numbers for Final / public repo)

**Last refreshed:** 2026-07-20  
**Rule:** Every report table must cite **file path + `graph_mode` + n**. Never claim “strict = 0 at n ≤ 50” as a universal fact.

## Live default (Iteration 2+)

| Item | Value | Source |
|------|-------|--------|
| Canonical live mode | `mutual_knn` (k=5) | `run_all.py --mode mutual_knn` → `pair_demo.json` |
| n | 50 | `similarity_demo.json` / `corpus_snapshot.json` |
| Macro P@5 A/B/C | **0.524 / 0.564 / 0.556** | `evaluate_pilot.json` |
| Edges / communities | 82 / 11 | `pair_demo.json` |
| Strict (union) | 85 | `pair_demo.json` → `candidate_count_strict` |
| Strict (design = meta_isolated only) | **39** | `candidate_count_strict_design` / compare JSON |

## Mode comparison (same n=50 snapshot)

Source: `results/iteration2_compare.json` (regenerate: `python compare_modes.py`)

| Mode | Edges | Strict (union) | A | B | C |
|------|-------|----------------|---|---|---|
| threshold | 305 | **0** | 0.524 | 0.564 | **0.576** |
| mutual_knn k=5 | 82 | **85** | 0.524 | 0.564 | **0.556** |

C > B holds under **threshold** only. Under live **mutual_knn**, C < B.

## Iteration 1 freeze (n=25)

| Item | Value | Source |
|------|-------|--------|
| A/B/C | 0.384 / 0.400 / 0.392 | `results/iteration1_n25/evaluate_pilot.json` |
| τ / edges / communities | 0.323 / 75 / 4 | `results/iteration1_n25/pair_demo.json` |
| N1 load / inference | 9.45 s / 0.89 s | `results/iteration1_n25/similarity_demo.json` |
| Mode | threshold (pre–graph_mode field) | treat as threshold |

**Do not cite** live `results/evaluate_pilot.json` for n=25 numbers.

## N2 latency

| Item | Value | Source |
|------|-------|--------|
| p95 | ~15.6 ms (machine-dependent) | `results/latency_n2.json` |
| Pass bar | p95 < 800 ms | design N2 |
| Harness | FastAPI `TestClient`, cached embeddings | **not** network / cold SBERT |

## Ablation

Must include `graph_mode` matching the pair file used. Regenerate: `python ablation_bonus.py`.

## Primary success criterion (Final)

Manual n=50 labelled macro P@5 (System B > A). Auto category-oracle is a **proxy only**.  
Labelling workflow: `prototype/manual_eval/`.
