#!/usr/bin/env python3
"""Minimal FastAPI + browser dashboard for Iteration 2 (Topic 7).

Run: python api_server.py  →  http://127.0.0.1:8000/dashboard
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse

RESULTS = Path(__file__).resolve().parent / "results"
SIM_PATH = RESULTS / "similarity_demo.json"
PAIR_PATH = RESULTS / "pair_demo.json"
EVAL_PATH = RESULTS / "evaluate_pilot.json"

app = FastAPI(
    title="ResearchGraph API (Iteration 2)",
    description="Read-only API + simple dashboard over CLI artefacts.",
    version="0.2.1",
)


def _load_sim() -> dict:
    if not SIM_PATH.exists():
        raise HTTPException(503, "similarity_demo.json missing; run run_all.py first")
    return json.loads(SIM_PATH.read_text(encoding="utf-8"))


def _load_pairs() -> dict:
    if not PAIR_PATH.exists():
        raise HTTPException(503, "pair_demo.json missing; run pair_demo.py first")
    return json.loads(PAIR_PATH.read_text(encoding="utf-8"))


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return """
    <html><body style="font-family:Georgia,serif;max-width:720px;margin:2rem auto;line-height:1.5">
    <h1>ResearchGraph — Iteration 2</h1>
    <p>CLI core + sparsified graph + read-only API. React/D3 product UI still planned for Final.</p>
    <ul>
      <li><a href="/dashboard">Dashboard</a> (browser view of communities &amp; pairs)</li>
      <li><a href="/docs">OpenAPI docs</a></li>
      <li><a href="/health">/health</a></li>
      <li><a href="/papers">/papers</a></li>
      <li><a href="/similar?arxiv_id=">/similar?arxiv_id=…</a></li>
      <li><a href="/pairs">/pairs</a></li>
      <li><a href="/metrics">/metrics</a></li>
    </ul>
    </body></html>
    """


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard() -> str:
    sim = _load_sim()
    pairs = _load_pairs()
    metrics = {}
    if EVAL_PATH.exists():
        metrics = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    papers = sim["papers"]
    communities = pairs.get("communities") or {}
    relaxed = pairs.get("table4_relaxed_pairs") or []
    strict = pairs.get("table4_top_pairs") or []
    macro = metrics.get("macro_p5") or {}

    def esc(s: str) -> str:
        return (
            s.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
        )

    rows = []
    for i, p in enumerate(papers):
        comm = communities.get(str(i), "?")
        rows.append(
            f"<tr><td>{esc(p['arxiv_id'])}</td><td>{esc(p['title'][:80])}</td>"
            f"<td>{esc(','.join(p.get('categories', [])[:2]))}</td><td>{comm}</td></tr>"
        )

    pair_rows = []
    for pr in relaxed[:8]:
        pair_rows.append(
            f"<tr><td>{esc(pr['paper_a_id'])}</td><td>{esc(pr['paper_b_id'])}</td>"
            f"<td>{pr.get('s')}</td><td>{pr.get('score')}</td>"
            f"<td>{pr.get('community_a')}↔{pr.get('community_b')}</td></tr>"
        )

    strict_note = (
        f"{pairs.get('candidate_count_strict', 0)} strict candidates"
        if pairs.get("candidate_count_strict")
        else "0 strict (see note in JSON)"
    )

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<title>ResearchGraph Dashboard</title>
<style>
body{{font-family:Georgia,serif;margin:0;background:#f6f3ee;color:#1a1a1a}}
header{{background:#1c2b3a;color:#f6f3ee;padding:1.5rem 2rem}}
main{{max-width:960px;margin:0 auto;padding:1.5rem}}
.card{{background:#fff;border:1px solid #ddd;padding:1rem 1.25rem;margin:1rem 0}}
table{{width:100%;border-collapse:collapse;font-size:0.9rem}}
th,td{{border-bottom:1px solid #e5e5e5;padding:0.4rem 0.5rem;text-align:left;vertical-align:top}}
th{{font-size:0.8rem;text-transform:uppercase;letter-spacing:0.04em;color:#555}}
.metrics span{{display:inline-block;margin-right:1.2rem}}
a{{color:#0b5fff}}
</style></head><body>
<header>
  <h1 style="margin:0">ResearchGraph Dashboard</h1>
  <p style="margin:0.4rem 0 0;opacity:0.85">Iteration 2 · mode={esc(str(pairs.get('graph_mode','?')))} · n={sim.get('paper_count')} · edges={pairs.get('edge_count')}</p>
</header>
<main>
  <div class="card metrics">
    <h2>Pilot metrics</h2>
    <p>
      <span><strong>A</strong> {macro.get('A_tfidf','—')}</span>
      <span><strong>B</strong> {macro.get('B_embedding_flat','—')}</span>
      <span><strong>C</strong> {macro.get('C_full_pipeline','—')}</span>
      <span>τ={pairs.get('tau')} · communities={pairs.get('community_count')} · {esc(strict_note)}</span>
    </p>
  </div>
  <div class="card">
    <h2>Top relaxed under-connected pairs</h2>
    <table><thead><tr><th>Paper A</th><th>Paper B</th><th>s</th><th>score</th><th>comms</th></tr></thead>
    <tbody>{''.join(pair_rows) or '<tr><td colspan=5>No pairs</td></tr>'}</tbody></table>
  </div>
  <div class="card">
    <h2>Corpus ({len(papers)})</h2>
    <table><thead><tr><th>arXiv</th><th>Title</th><th>Categories</th><th>Comm</th></tr></thead>
    <tbody>{''.join(rows)}</tbody></table>
  </div>
  <p><a href="/docs">API docs</a> · <a href="/">Home</a></p>
</main>
</body></html>"""


@app.get("/health")
def health() -> dict:
    sim_ok = SIM_PATH.exists()
    pair_ok = PAIR_PATH.exists()
    n = 0
    mode = None
    if sim_ok:
        n = json.loads(SIM_PATH.read_text(encoding="utf-8")).get("paper_count", 0)
    if pair_ok:
        mode = json.loads(PAIR_PATH.read_text(encoding="utf-8")).get("graph_mode")
    return {"status": "ok" if sim_ok and pair_ok else "degraded", "paper_count": n, "graph_mode": mode}


@app.get("/metrics")
def metrics() -> dict:
    if not EVAL_PATH.exists():
        raise HTTPException(503, "evaluate_pilot.json missing")
    return json.loads(EVAL_PATH.read_text(encoding="utf-8"))


@app.get("/papers")
def papers() -> dict:
    data = _load_sim()
    pair = _load_pairs() if PAIR_PATH.exists() else {}
    communities = pair.get("communities") or {}
    slim = [
        {
            "arxiv_id": p["arxiv_id"],
            "title": p["title"],
            "categories": p["categories"],
            "topic": p.get("topic"),
            "community": communities.get(str(i)),
        }
        for i, p in enumerate(data["papers"])
    ]
    return {"paper_count": len(slim), "papers": slim}


@app.get("/similar")
def similar(
    arxiv_id: str = Query(..., description="Seed arXiv id, e.g. 2307.05639"),
    k: int = Query(5, ge=1, le=20),
) -> dict:
    data = _load_sim()
    papers = data["papers"]
    ids = [p["arxiv_id"] for p in papers]
    if arxiv_id not in ids:
        raise HTTPException(404, f"arxiv_id {arxiv_id} not in corpus")
    seed = ids.index(arxiv_id)
    emb = np.asarray(data["embeddings"], dtype=float)
    sims = emb @ emb[seed]
    sims[seed] = -1.0
    top = np.argsort(sims)[::-1][:k]
    return {
        "seed": {"arxiv_id": arxiv_id, "title": papers[seed]["title"]},
        "neighbours": [
            {
                "rank": r,
                "arxiv_id": papers[j]["arxiv_id"],
                "title": papers[j]["title"],
                "cos_sim": round(float(sims[j]), 3),
                "categories": papers[j]["categories"],
            }
            for r, j in enumerate(top, start=1)
        ],
    }


@app.get("/pairs")
def pairs(limit: int = Query(10, ge=1, le=50)) -> dict:
    data = _load_pairs()
    relaxed = data.get("table4_relaxed_pairs") or data.get("table4_top_pairs") or []
    return {
        "tau": data.get("tau"),
        "graph_mode": data.get("graph_mode"),
        "knn_k": data.get("knn_k"),
        "edge_count": data.get("edge_count"),
        "strict_count": data.get("candidate_count_strict"),
        "community_count": data.get("community_count"),
        "strict_pairs": (data.get("table4_top_pairs") or [])[:limit],
        "pairs": relaxed[:limit],
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
