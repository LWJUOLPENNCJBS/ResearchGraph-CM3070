# Iteration 2 Write-up (Topic 7)

**Date:** 2026-07-20  
**Goal:** Appropriately test Iteration 1; deliver a second iteration that changes graph behaviour.

## Testing Iteration 1

| Suite | Result |
|-------|--------|
| `tests/test_core.py` | 7 passed |
| `tests/test_iteration2.py` | 6 passed |
| **Total** | **13 passed** |

Frozen Draft numbers (`iteration1_n25/`) remain reproducible: macro P@5 A/B/C = 0.384 / 0.400 / 0.392; strict = 0 under threshold graph.

## Iteration 2 changes

1. **`pair_demo.py --mode mutual_knn`** — mutual k-NN sparsification (default k=5).
2. **`evaluate_pilot.py`** — respects `graph_mode` from pair JSON; configurable diversity bonus.
3. **`api_server.py /dashboard`** — HTML view of metrics, pairs, corpus communities.
4. **`results/iteration2_compare.json`** — threshold vs k-NN comparison on n=50.

### Measured effect (n=50)

| | threshold (Iter 1 style) | mutual_knn k=5 (Iter 2) |
|--|--------------------------|-------------------------|
| Edges | 305 | 82 |
| Communities | 4 | 11 |
| Strict pairs | 0 | **85** |
| Macro P@5 A/B/C | 0.524 / 0.564 / 0.576 | 0.524 / 0.564 / 0.556 |

## How to run

```powershell
cd prototype
python -m pytest tests/ -q
python pair_demo.py --mode mutual_knn --knn-k 5
python evaluate_pilot.py
python api_server.py
# open http://127.0.0.1:8000/dashboard
```
