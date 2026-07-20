# ResearchGraph Prototype — Iteration 2 (Topic 7)

## Summary (2026-07-20)

| Item | Status |
|------|--------|
| pytest | **13 passed** (core + iteration2) |
| Iteration 1 regression | frozen `iteration1_n25/` macros reproduced |
| mutual k-NN graph | `pair_demo.py --mode mutual_knn --knn-k 5` |
| Comparison | `results/iteration2_compare.json` |
| Dashboard | `python api_server.py` → http://127.0.0.1:8000/dashboard |
| Write-up | `ITERATION2_WRITEUP.md` |

## Key result (n=50)

| | threshold | mutual_knn k=5 |
|--|-----------|----------------|
| Edges | 305 | **82** |
| Communities | 4 | **11** |
| Strict pairs | 0 | **85** |
| Macro P@5 A/B/C | 0.524 / 0.564 / 0.576 | 0.524 / 0.564 / 0.556 |

## Commands

```powershell
cd prototype
python -m pytest tests/ -q
python pair_demo.py --mode mutual_knn --knn-k 5
python evaluate_pilot.py
python api_server.py
```
