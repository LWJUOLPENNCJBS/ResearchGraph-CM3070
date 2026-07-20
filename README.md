# CM3070 Computer Science Final Project — ResearchGraph

**Course:** CM3070 Computer Science Final Project (University of London / Coursera)  
**Artefact:** AI-assisted literature mapping (software + empirical evaluation)  
**Public repo:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Status:** Draft submitted; Final due **2026-09-28** (PDF + spoken MP4 + this public repo)

## Quick start (prototype)

```bash
cd prototype
pip install -r requirements.txt
python run_all.py --use-snapshot
python -m pytest -q
```

Canonical metrics: [`prototype/METRICS_PIN.md`](prototype/METRICS_PIN.md)  
Adversarial review (Jul 2026): [`00-admin/ADVERSARIAL_REVIEW_3ROUNDS.md`](00-admin/ADVERSARIAL_REVIEW_3ROUNDS.md)  
Draft errata for Final: [`05-draft-report/DRAFT_ERRATA.md`](05-draft-report/DRAFT_ERRATA.md)

## What is in scope

- Stratified arXiv corpus (n=25 freeze + n=50 live)
- SBERT similarity, Louvain communities, under-connected pairs
- Systems A (TF-IDF) / B (embedding) / C (graph-aware) with macro P@5
- Iteration 2: mutual k-NN sparsification + mode comparison
- Iteration 3: FastAPI `/dashboard` + warm latency harness
- pytest regression suite

## Explicitly out of scope for Pass MVP

React/D3 and PostgreSQL/pgvector (documented as future work).

## Directory layout

```
prototype/                 # runnable artefact
05-draft-report/           # submitted Draft + DRAFT_ERRATA
06-final-report/           # Final plans → manuscript
00-admin/                  # status, gap analysis, reviews
04-preliminary-report/     # Preliminary materials + VERIFICATION
```

## Integrity rule

Every reported number must cite **JSON path + `graph_mode` + n**.  
Do not claim “strict = 0 at n ≤ 50” without stating **threshold** mode.
