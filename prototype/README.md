# ResearchGraph Prototype (CM3070)

Software artefact with empirical evaluation for University of London CM3070.

## Setup

```bash
cd prototype
pip install -r requirements.txt
```

## Canonical pipeline (live default = `mutual_knn`, n≈200)

```bash
# Reuse frozen corpus
python run_all.py --use-snapshot

# Or fetch stratified corpus (10 topics × N)
python run_all.py --per-topic 20
```

## Interactive dashboard

```bash
uvicorn api_server:app --app-dir . --port 8000
# http://127.0.0.1:8000/dashboard  — D3 force graph
# http://127.0.0.1:8000/graph      — JSON nodes/links
```

## Manual evaluation

```bash
python manual_eval/export_label_sheet.py
python manual_eval/fill_labels.py
python manual_eval/export_audit_sample.py
python manual_eval/apply_strict_audit.py
python manual_eval/score_labels.py --audit
python manual_eval/ablation_manual.py
```

See [`METRICS_PIN.md`](METRICS_PIN.md).

## Out of scope

PostgreSQL/pgvector remain further work. Interactive graph is delivered via D3-in-FastAPI (not a separate React SPA).
