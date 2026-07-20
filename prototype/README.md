# ResearchGraph Prototype (CM3070)

Software artefact with empirical evaluation for University of London CM3070.

## Setup

```bash
cd prototype
pip install -r requirements.txt
```

## Canonical pipeline (Iteration 2+ default = `mutual_knn`)

```bash
# Reuse frozen corpus (recommended for reproducibility)
python run_all.py --use-snapshot

# Or fetch stratified corpus (network + HF model)
python run_all.py --per-topic 10
```

Writes under `results/`:

| File | Role |
|------|------|
| `pair_demo.json` / `evaluate_pilot.json` | **Live** artefacts (`graph_mode` = mutual_knn) |
| `iteration2_compare.json` | Honest threshold vs knn table |
| `ablation_bonus.json` | System-C bonus sweep **on live graph_mode** |
| `latency_n2.json` | Warm `/similar` p95 (TestClient, cached embeddings) |
| `iteration1_n25/` | Frozen Draft Iteration-1 numbers |

**Reporting rule:** cite path + `graph_mode` + n. See [`METRICS_PIN.md`](METRICS_PIN.md).

## Single commands

```bash
python similarity_demo.py --use-snapshot
python pair_demo.py --mode mutual_knn
python evaluate_pilot.py
python compare_modes.py
python ablation_bonus.py
python measure_latency.py
python -m pytest -q
```

## API / dashboard

```bash
uvicorn api_server:app --reload --app-dir .
# open http://127.0.0.1:8000/dashboard
```

## Manual evaluation (Final success criterion)

```bash
python manual_eval/export_label_sheet.py
# fill label column (R/N)
python manual_eval/score_labels.py
```

See [`manual_eval/README.md`](manual_eval/README.md).

## Out of scope (honest MVP)

React/D3 UI and PostgreSQL/pgvector are **not** required for Pass; JSON snapshots + FastAPI + CLI are the delivered artefact.
