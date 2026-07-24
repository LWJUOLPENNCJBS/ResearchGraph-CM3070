#!/usr/bin/env python3
"""ResearchGraph FastAPI + interactive D3 dashboard (First-band elevation).

Run: python api_server.py  →  http://127.0.0.1:8000/dashboard
"""

from __future__ import annotations

import json
from pathlib import Path

import community as community_louvain
import numpy as np
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse

from pair_demo import build_similarity_graph, choose_tau
from evaluate_pilot import build_graph

RESULTS = Path(__file__).resolve().parent / "results"
SIM_PATH = RESULTS / "similarity_demo.json"
PAIR_PATH = RESULTS / "pair_demo.json"
EVAL_PATH = RESULTS / "evaluate_pilot.json"
MANUAL_PATH = RESULTS / "manual_eval_macros.json"

app = FastAPI(
    title="ResearchGraph API",
    description="Read-only API + interactive D3 community graph over CLI artefacts.",
    version="0.4.0",
)


def _load_sim() -> dict:
    if not SIM_PATH.exists():
        raise HTTPException(503, "similarity_demo.json missing; run run_all.py first")
    return json.loads(SIM_PATH.read_text(encoding="utf-8"))


def _load_pairs() -> dict:
    if not PAIR_PATH.exists():
        raise HTTPException(503, "pair_demo.json missing; run pair_demo.py first")
    return json.loads(PAIR_PATH.read_text(encoding="utf-8"))


def _esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _build_nx(sim: dict, pair: dict):
    emb = np.asarray(sim["embeddings"], dtype=float)
    sims = emb @ emb.T
    tau = pair.get("tau") or choose_tau(sims)
    mode = pair.get("graph_mode", "threshold")
    knn_k = pair.get("knn_k") or 5
    if mode == "mutual_knn":
        g, _ = build_similarity_graph(sims, mode="mutual_knn", tau=None, knn_k=knn_k)
        if g.number_of_edges() == 0:
            g = build_graph(sims, tau)
            mode = "threshold_fallback"
    else:
        g = build_graph(sims, tau)
    communities = pair.get("communities") or {}
    if not communities:
        partition = community_louvain.best_partition(g, weight='weight', random_state=42)
        communities = {str(i): int(partition[i]) for i in range(len(sim["papers"]))}
    return g, sims, mode, communities, tau


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return """
    <html><body style="font-family:Georgia,serif;max-width:720px;margin:2rem auto;line-height:1.5">
    <h1>ResearchGraph</h1>
    <p>CLI core + mutual k-NN graph + interactive D3 dashboard + read-only API.</p>
    <ul>
      <li><a href="/dashboard"><strong>Interactive dashboard</strong></a> (force graph)</li>
      <li><a href="/docs">OpenAPI docs</a></li>
      <li><a href="/health">/health</a> · <a href="/graph">/graph</a> · <a href="/metrics">/metrics</a></li>
    </ul>
    </body></html>
    """


@app.get("/graph")
def graph_payload() -> dict:
    """Nodes + links for D3 force layout, plus under-connected pair highlights."""
    sim = _load_sim()
    pair = _load_pairs()
    papers = sim["papers"]
    g, _sims, mode, communities, tau = _build_nx(sim, pair)

    id_of = {i: papers[i]["arxiv_id"] for i in range(len(papers))}
    nodes = []
    for i, p in enumerate(papers):
        nodes.append(
            {
                "id": p["arxiv_id"],
                "index": i,
                "title": p["title"],
                "categories": p.get("categories", []),
                "topic": p.get("topic"),
                "community": int(communities.get(str(i), communities.get(i, 0))),
            }
        )

    links = []
    for u, v, data in g.edges(data=True):
        links.append(
            {
                "source": id_of[u],
                "target": id_of[v],
                "weight": round(float(data.get("weight", 1.0)), 3),
            }
        )

    def _pair_edges(rows: list, kind: str) -> list:
        out = []
        for pr in rows or []:
            out.append(
                {
                    "source": pr["paper_a_id"],
                    "target": pr["paper_b_id"],
                    "s": pr.get("s"),
                    "score": pr.get("score"),
                    "kind": kind,
                    "isolation": pr.get("isolation"),
                }
            )
        return out

    return {
        "paper_count": len(papers),
        "graph_mode": mode,
        "tau": tau,
        "knn_k": pair.get("knn_k"),
        "edge_count": g.number_of_edges(),
        "community_count": pair.get("community_count") or len({n["community"] for n in nodes}),
        "strict_union": pair.get("candidate_count_strict"),
        "strict_design": pair.get("candidate_count_strict_design"),
        "nodes": nodes,
        "links": links,
        "underconnected_relaxed": _pair_edges(pair.get("table4_relaxed_pairs"), "relaxed"),
        "underconnected_strict": _pair_edges(pair.get("table4_top_pairs"), "strict"),
    }


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard() -> str:
    sim = _load_sim()
    pair = _load_pairs()
    macro = {}
    if EVAL_PATH.exists():
        macro = json.loads(EVAL_PATH.read_text(encoding="utf-8")).get("macro_p5") or {}
    manual = {}
    if MANUAL_PATH.exists():
        manual = json.loads(MANUAL_PATH.read_text(encoding="utf-8")).get("macro_p5") or {}
    seed0 = sim["papers"][0]["arxiv_id"] if sim.get("papers") else ""

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<title>ResearchGraph — Interactive map</title>
<script src="https://cdn.jsdelivr.net/npm/d3@7"></script>
<style>
:root {{ --ink:#14212b; --paper:#f4f1ea; --card:#fff; --accent:#0b6e4f; --mute:#5c6670; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; font-family:"Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
  background: radial-gradient(1200px 600px at 10% -10%, #dfe8e3 0%, var(--paper) 55%);
  color:var(--ink); }}
header {{ padding:1.25rem 1.5rem 0.75rem; display:flex; flex-wrap:wrap; gap:1rem; align-items:flex-end;
  justify-content:space-between; border-bottom:1px solid #d5d0c6; }}
header h1 {{ margin:0; font-size:1.55rem; letter-spacing:-0.02em; }}
header .meta {{ color:var(--mute); font-size:0.92rem; }}
.badge {{ display:inline-block; background:#1c2b3a; color:#f4f1ea; padding:0.15rem 0.55rem;
  font-size:0.75rem; letter-spacing:0.04em; text-transform:uppercase; }}
main {{ display:grid; grid-template-columns: minmax(0,1fr) 320px; gap:1rem; padding:1rem 1.25rem 2rem; }}
@media (max-width:900px) {{ main {{ grid-template-columns:1fr; }} }}
#graph-wrap {{ background:var(--card); border:1px solid #d5d0c6; min-height:520px; position:relative; }}
svg {{ width:100%; height:560px; display:block; }}
.panel {{ background:var(--card); border:1px solid #d5d0c6; padding:0.9rem 1rem; }}
.panel h2 {{ margin:0 0 0.6rem; font-size:1rem; }}
.metrics span {{ display:inline-block; margin:0 0.75rem 0.35rem 0; }}
input[type=search], select, button {{ font:inherit; padding:0.4rem 0.55rem; }}
button {{ background:var(--accent); color:#fff; border:0; cursor:pointer; }}
button.secondary {{ background:#1c2b3a; }}
#detail {{ font-size:0.9rem; line-height:1.45; max-height:280px; overflow:auto; }}
#detail li {{ margin-bottom:0.35rem; }}
.link {{ stroke:#9aa3ab; stroke-opacity:0.55; }}
.link.uc {{ stroke:#b23a48; stroke-opacity:0.9; stroke-width:2.2px; }}
.node {{ cursor:pointer; stroke:#fff; stroke-width:1.2px; }}
.node.selected {{ stroke:#0b6e4f; stroke-width:3px; }}
.label {{ font-size:9px; pointer-events:none; fill:#333; }}
.hint {{ color:var(--mute); font-size:0.85rem; }}
footer {{ padding:0 1.25rem 1.5rem; color:var(--mute); font-size:0.85rem; }}
a {{ color:#0b5fff; }}
</style></head><body>
<header>
  <div>
    <div class="badge">ResearchGraph</div>
    <h1>Literature map</h1>
    <div class="meta" id="hdr-meta">Loading…</div>
  </div>
  <div>
    <label>Seed <input id="seed" type="search" placeholder="arxiv id" value="{_esc(seed0)}" list="seed-list" style="width:11rem"/></label>
    <datalist id="seed-list"></datalist>
    <button id="btn-focus" type="button">Focus</button>
    <button id="btn-uc" class="secondary" type="button">Show under-links</button>
  </div>
</header>
<main>
  <div id="graph-wrap"><svg id="viz"></svg></div>
  <aside>
    <div class="panel metrics">
      <h2>Automatic P@5</h2>
      <p>
        <span><strong>A</strong> {macro.get('A_tfidf','—')}</span>
        <span><strong>B</strong> {macro.get('B_embedding_flat','—')}</span>
        <span><strong>C</strong> {macro.get('C_full_pipeline','—')}</span>
      </p>
      <h2>Manual P@5</h2>
      <p>
        <span><strong>A</strong> {manual.get('A','—')}</span>
        <span><strong>B</strong> {manual.get('B','—')}</span>
        <span><strong>C</strong> {manual.get('C','—')}</span>
      </p>
    </div>
    <div class="panel">
      <h2>Selected paper</h2>
      <div id="detail" class="hint">Click a node or Focus a seed to see neighbours.</div>
    </div>
    <div class="panel">
      <h2>Controls</h2>
      <p class="hint">Drag nodes · scroll to zoom · red dashed edges = under-connected highlights when enabled.</p>
      <p><a href="/docs">API</a> · <a href="/graph">/graph JSON</a></p>
    </div>
  </aside>
</main>
<footer>Public artefact · mode-aware graph · provenance via cosine scores</footer>
<script>
const COLORS = d3.schemeTableau10;
let G = null, sim = null, showUC = false;
const svg = d3.select('#viz');
const width = () => document.getElementById('graph-wrap').clientWidth;
const height = () => 560;

async function load() {{
  G = await fetch('/graph').then(r => r.json());
  document.getElementById('hdr-meta').textContent =
    `mode=${{G.graph_mode}} · n=${{G.paper_count}} · edges=${{G.edge_count}} · communities=${{G.community_count}} · τ=${{G.tau}} · strict_union=${{G.strict_union ?? '—'}}`;
  const dl = document.getElementById('seed-list');
  G.nodes.forEach(n => {{
    const o = document.createElement('option');
    o.value = n.id;
    dl.appendChild(o);
  }});
  draw();
}}

function draw() {{
  svg.selectAll('*').remove();
  const w = width(), h = height();
  svg.attr('viewBox', [0,0,w,h]);
  const gRoot = svg.append('g');
  const zoom = d3.zoom().scaleExtent([0.3, 4]).on('zoom', (e) => gRoot.attr('transform', e.transform));
  svg.call(zoom);

  const ucKeys = new Set();
  if (showUC) {{
    [...(G.underconnected_relaxed||[]), ...(G.underconnected_strict||[])].forEach(e => {{
      ucKeys.add([e.source, e.target].sort().join('|'));
    }});
  }}

  const links = G.links.map(d => ({{...d}}));
  const nodes = G.nodes.map(d => ({{...d}}));
  const simulation = d3.forceSimulation(nodes)
    .force('link', d3.forceLink(links).id(d => d.id).distance(48).strength(0.4))
    .force('charge', d3.forceManyBody().strength(-120))
    .force('center', d3.forceCenter(w/2, h/2))
    .force('collide', d3.forceCollide(14));

  const link = gRoot.append('g').selectAll('line').data(links).join('line')
    .attr('class', d => {{
      const a = typeof d.source === 'object' ? d.source.id : d.source;
      const b = typeof d.target === 'object' ? d.target.id : d.target;
      return 'link' + (ucKeys.has([a, b].sort().join('|')) ? ' uc' : '');
    }})
    .attr('stroke-width', d => 0.8 + 2.5*(d.weight||0.2));

  const node = gRoot.append('g').selectAll('circle').data(nodes).join('circle')
    .attr('class', 'node')
    .attr('r', 7)
    .attr('fill', d => COLORS[d.community % COLORS.length])
    .call(d3.drag()
      .on('start', (e,d) => {{ if (!e.active) simulation.alphaTarget(0.3).restart(); d.fx=d.x; d.fy=d.y; }})
      .on('drag', (e,d) => {{ d.fx=e.x; d.fy=e.y; }})
      .on('end', (e,d) => {{ if (!e.active) simulation.alphaTarget(0); d.fx=null; d.fy=null; }}))
    .on('click', (e,d) => selectNode(d));

  node.append('title').text(d => d.id + '\\n' + d.title);

  const label = gRoot.append('g').selectAll('text').data(nodes).join('text')
    .attr('class','label').text(d => d.id.slice(0,8));

  simulation.on('tick', () => {{
    link.attr('x1', d => d.source.x).attr('y1', d => d.source.y)
        .attr('x2', d => d.target.x).attr('y2', d => d.target.y);
    node.attr('cx', d => d.x).attr('cy', d => d.y);
    label.attr('x', d => d.x + 9).attr('y', d => d.y + 3);
  }});
}}

async function selectNode(d) {{
  d3.selectAll('.node').classed('selected', n => n.id === d.id);
  document.getElementById('seed').value = d.id;
  const res = await fetch('/similar?arxiv_id=' + encodeURIComponent(d.id) + '&k=8').then(r => r.json());
  const html = `<p><strong>${{res.seed.arxiv_id}}</strong><br/>${{res.seed.title}}</p>
    <p class="hint">Community ${{d.community}} · ${{(d.categories||[]).join(', ')}}</p>
    <ol>${{res.neighbours.map(n => `<li><strong>${{n.arxiv_id}}</strong> (${{n.cos_sim}}) — ${{n.title.slice(0,90)}}</li>`).join('')}}</ol>`;
  document.getElementById('detail').innerHTML = html;
}}

document.getElementById('btn-focus').onclick = async () => {{
  const id = document.getElementById('seed').value.trim();
  const n = G.nodes.find(x => x.id === id);
  if (!n) {{ alert('Seed not in corpus'); return; }}
  await selectNode(n);
}};
document.getElementById('btn-uc').onclick = () => {{ showUC = !showUC; draw(); }};
load();
window.addEventListener('resize', () => {{ if (G) draw(); }});
</script>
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
    out: dict = {}
    if EVAL_PATH.exists():
        out["automatic"] = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    if MANUAL_PATH.exists():
        out["manual"] = json.loads(MANUAL_PATH.read_text(encoding="utf-8"))
    if not out:
        raise HTTPException(503, "no metrics JSON found")
    return out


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
