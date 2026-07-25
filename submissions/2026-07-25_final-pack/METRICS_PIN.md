# Metrics pin (canonical numbers for Final / public repo)

**Last refreshed:** 2026-07-24 (First-band elevation — n=200 live)  
**Rule:** Every report table must cite **file path + `graph_mode` + n**.

## Live default (Iteration 3+ / elevation)

| Item | Value | Source |
|------|-------|--------|
| Canonical live mode | `mutual_knn` (k=5) | `run_all.py --mode mutual_knn` |
| n | **200** | `similarity_demo.json` / `iteration3_n200/` |
| Macro P@5 A/B/C | **0.606 / 0.694 / 0.679** | `evaluate_pilot.json` |
| Edges / communities | 281 / 40 | `pair_demo.json` |
| Strict (union / design) | 3268 / **386** | `candidate_count_*` |
| ΔB−A | **+0.088** | automatic oracle |

## Mode comparison (n=200)

Source: `results/iteration2_compare.json` (name retained; regenerate via `compare_modes.py`)

| Mode | Edges | Strict (union) | Strict (design) | A | B | C |
|------|------:|---------------:|----------------:|--:|--:|--:|
| threshold | 4988 | 0 | 0 | 0.606 | 0.694 | 0.664 |
| mutual_knn k=5 | 281 | 3268 | 386 | 0.606 | 0.694 | **0.679** |

At n=200 mutual_knn, C still trails B slightly at bonus 0.05; ablation best bonus **0.0** → C=0.699.

## Frozen earlier runs

| Freeze | n | A/B/C | Path |
|--------|---|-------|------|
| Iteration 1 | 25 | 0.384 / 0.400 / 0.392 | `iteration1_n25/` |
| Iteration 2 | 50 | knn 0.524 / 0.564 / 0.556 | `iteration2_n50/` |
| Iteration 3 elevation | 200 | knn 0.606 / 0.694 / 0.679 | `iteration3_n200/` |

## N2 latency (n=200)

`latency_n2.json` — warm TestClient p95 ~48 ms, pass (&lt;800). Not network / cold SBERT.

## Manual labels

Live n=200 (`manual_eval_macros.json`, with 100-row strict audit overrides):

| System | P@5 | P@10 |
|--------|----:|-----:|
| A | 0.738 | 0.691 |
| B | **0.863** | 0.796 |
| C | 0.847 | 0.772 |

Primary success **met** (ΔB−A = +0.125). Manual ablation: C≈0.847 across bonuses (`ablation_manual.json`).
