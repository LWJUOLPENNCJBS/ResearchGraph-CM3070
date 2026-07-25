# CM3070 Computer Science Final Project — ResearchGraph

**Course:** CM3070 Computer Science Final Project (University of London / Coursera)  
**Artefact:** AI-assisted literature mapping (software + empirical evaluation)  
**Public repo:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Status:** First-band elevated MVP locally complete; Final due **2026-09-28** (PDF + spoken MP4 + this public repo)

## Quick start (prototype)

```bash
cd prototype
pip install -r requirements.txt
python run_all.py --use-snapshot          # or live: --per-topic 20 --mode mutual_knn
python -m pytest -q
uvicorn api_server:app --app-dir . --port 8000
# open http://127.0.0.1:8000/dashboard
```

Canonical metrics: [`prototype/METRICS_PIN.md`](prototype/METRICS_PIN.md)  
Final pack: [`submissions/2026-07-25_final-pack/`](submissions/2026-07-25_final-pack/)  
Video script: [`06-final-report/VIDEO_SCRIPT.md`](06-final-report/VIDEO_SCRIPT.md)

## What is delivered (First-band elevation)

- Stratified arXiv corpus freezes: **n=25 / 50 / 200** (`results/iteration*_*/`)
- SBERT similarity, Louvain communities, under-connected pairs (strict + relaxed)
- Systems A (TF-IDF) / B (embedding) / C (graph-aware) with macro P@5
- Live default **mutual k-NN** + dual-mode comparison tables
- Interactive **D3 force graph** in FastAPI `/dashboard` + `/graph` JSON
- Protocol labels + 100-row stricter audit; primary success **met** (manual B>A)
- pytest regression suite (23)

Pinned live macros (n=200 knn): auto **0.606 / 0.694 / 0.679**; manual **0.738 / 0.863 / 0.847**.

## Explicitly deferred

- PostgreSQL / pgvector
- Separate React SPA / TypeScript build
- Dual independent annotators (IAA)
- Claiming ≥2,000 papers Met

## Directory layout

```
prototype/                 # runnable artefact + API/dashboard
05-draft-report/           # submitted Draft + DRAFT_ERRATA
06-final-report/           # Final manuscript + VIDEO_SCRIPT
00-admin/                  # status, gap analysis, reviews
04-preliminary-report/     # Preliminary materials + VERIFICATION
submissions/               # pre-upload Final pack
```

## Integrity rule

Every reported number must cite **JSON path + `graph_mode` + n**.  
Do not claim “strict = 0 at n ≤ 50” without stating **threshold** mode.
