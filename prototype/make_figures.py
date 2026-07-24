#!/usr/bin/env python3
"""Render prototype output figures from results JSON for the report / video.

Produces:
  results/fig_community_graph.png  — Louvain community graph with the cross-domain
                                     under-connected pair highlighted.
  results/fig_similarity_bars.png  — Top-5 SBERT neighbours for one seed, with the
                                     SBERT-only (TF-IDF-missed) match marked.

No network or model needed; reads the cached embeddings/snapshot only.
"""

from __future__ import annotations

import json
from pathlib import Path

import community as community_louvain
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

RESULTS = Path(__file__).resolve().parent / "results"


def _load():
    sim = json.loads((RESULTS / "similarity_demo.json").read_text(encoding="utf-8"))
    pair = json.loads((RESULTS / "pair_demo.json").read_text(encoding="utf-8"))
    return sim, pair


def community_graph(sim: dict, pair: dict) -> None:
    papers = sim["papers"]
    emb = np.asarray(sim["embeddings"], dtype=float)
    sims = emb @ emb.T
    tau = pair["tau"]
    n = len(papers)

    g = nx.Graph()
    for i, p in enumerate(papers):
        g.add_node(i, label=p["arxiv_id"])
    for i in range(n):
        for j in range(i + 1, n):
            if sims[i, j] >= tau:
                g.add_edge(i, j, weight=float(sims[i, j]))

    partition = community_louvain.best_partition(g, weight='weight', random_state=42)
    pos = nx.spring_layout(g, seed=42, k=0.6)
    comms = sorted(set(partition.values()))
    cmap = plt.cm.get_cmap("tab10", max(len(comms), 1))
    colours = [cmap(comms.index(partition[i])) for i in g.nodes()]

    fig, ax = plt.subplots(figsize=(8, 6))
    nx.draw_networkx_edges(g, pos, alpha=0.25, ax=ax)
    nx.draw_networkx_nodes(g, pos, node_color=colours, node_size=260, ax=ax)

    id_to_idx = {p["arxiv_id"]: i for i, p in enumerate(papers)}
    highlight = None
    for rp in pair.get("table4_relaxed_pairs", []):
        a, b = rp["paper_a_id"], rp["paper_b_id"]
        if a in id_to_idx and b in id_to_idx and rp["community_a"] != rp["community_b"]:
            highlight = (id_to_idx[a], id_to_idx[b], rp["s"])
            break
    if highlight:
        ia, ib, s = highlight
        nx.draw_networkx_edges(
            g, pos, edgelist=[(ia, ib)], edge_color="red", width=2.5, style="dashed", ax=ax
        )
        for idx in (ia, ib):
            ax.annotate(
                papers[idx]["arxiv_id"],
                pos[idx],
                fontsize=8,
                fontweight="bold",
                ha="center",
                va="bottom",
            )
        ax.plot([], [], color="red", linestyle="dashed", label=f"under-connected pair (s={s})")

    ax.set_title(
        f"Louvain communities on {n} arXiv papers "
        f"({pair['community_count']} communities, {pair['edge_count']} edges, τ={tau})"
    )
    ax.legend(loc="lower right", fontsize=8)
    ax.axis("off")
    fig.tight_layout()
    out = RESULTS / "fig_community_graph.png"
    fig.savefig(out, dpi=140)
    plt.close(fig)
    print(f"Wrote {out}")


def similarity_bars(sim: dict) -> None:
    rows = sim["table3_rows"]
    if not rows:
        return
    seed = rows[0]["seed_arxiv_id"]
    seed_rows = [r for r in rows if r["seed_arxiv_id"] == seed][:5]
    labels = [f"{r['match_arxiv_id']}\n({r['match_topic'][:14]})" for r in seed_rows]
    vals = [r["cos_sim"] for r in seed_rows]
    colours = ["#d62728" if not r["in_tfidf_top5"] else "#1f77b4" for r in seed_rows]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(range(len(vals)), vals, color=colours)
    ax.set_xticks(range(len(vals)))
    ax.set_xticklabels(labels, fontsize=7)
    ax.set_ylabel("cosine similarity (SBERT)")
    ax.set_title(f"Top-5 SBERT neighbours for seed {seed}")
    ax.bar_label(bars, fmt="%.3f", fontsize=8)
    from matplotlib.patches import Patch

    ax.legend(
        handles=[
            Patch(color="#1f77b4", label="also in TF-IDF top-5"),
            Patch(color="#d62728", label="SBERT-only (TF-IDF missed)"),
        ],
        fontsize=8,
    )
    fig.tight_layout()
    out = RESULTS / "fig_similarity_bars.png"
    fig.savefig(out, dpi=140)
    plt.close(fig)
    print(f"Wrote {out}")


def main() -> None:
    sim, pair = _load()
    community_graph(sim, pair)
    similarity_bars(sim)


if __name__ == "__main__":
    main()
