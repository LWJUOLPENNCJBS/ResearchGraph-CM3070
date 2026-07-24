#!/usr/bin/env python3
"""Ablate System-C cross-community diversity bonus on the pinned snapshot.

Respects `graph_mode` from pair_demo.json (threshold or mutual_knn).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import community as community_louvain
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from evaluate_pilot import (
    build_graph,
    precision_at_k,
    system_a_rank,
    system_b_rank,
)
from pair_demo import build_similarity_graph

RESULTS = Path(__file__).resolve().parent / "results"
BONUSES = [0.0, 0.02, 0.05, 0.08, 0.10, 0.15]


def system_c_with_bonus(seed_idx, embeddings, g, partition, bonus: float, k: int = 5):
    """Copy of system_c_rank with configurable diversity bonus."""
    import networkx as nx

    n = embeddings.shape[0]
    sims = embeddings @ embeddings[seed_idx]
    sims[seed_idx] = -1.0
    scored = []
    for j in range(n):
        if j == seed_idx:
            continue
        ci, cj = partition[seed_idx], partition[j]
        b = bonus if ci != cj else 0.0
        try:
            d = nx.shortest_path_length(g, seed_idx, j)
            struct = 1.0 / (1.0 + d)
        except nx.NetworkXNoPath:
            struct = 0.0
        scored.append((j, float(sims[j]) + b + 0.1 * struct))
    scored.sort(key=lambda x: x[1], reverse=True)
    return [j for j, _ in scored[:k]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Ablate System-C diversity bonus")
    parser.add_argument("--pair", type=Path, default=RESULTS / "pair_demo.json")
    parser.add_argument("--similarity", type=Path, default=RESULTS / "similarity_demo.json")
    parser.add_argument("--output", type=Path, default=RESULTS / "ablation_bonus.json")
    args = parser.parse_args()

    sim = json.loads(args.similarity.read_text(encoding="utf-8"))
    pair = json.loads(args.pair.read_text(encoding="utf-8"))
    papers = sim["papers"]
    texts = [f"{p['title']}. {p['abstract']}" for p in papers]
    emb = np.asarray(sim["embeddings"], dtype=float)
    sims = emb @ emb.T
    tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
    matrix = tfidf.fit_transform(texts)
    tau = pair["tau"]
    mode = pair.get("graph_mode", "threshold")
    knn_k = pair.get("knn_k") or 5
    if mode == "mutual_knn":
        g, _ = build_similarity_graph(sims, mode="mutual_knn", tau=None, knn_k=knn_k)
        if g.number_of_edges() == 0:
            g = build_graph(sims, tau)
            mode = "threshold_fallback"
    else:
        g = build_graph(sims, tau)
    partition = community_louvain.best_partition(g, weight='weight', random_state=42)

    seeds = list(range(len(papers)))
    p5_a = [precision_at_k(system_a_rank(i, matrix), papers, i) for i in seeds]
    p5_b = [precision_at_k(system_b_rank(i, emb), papers, i) for i in seeds]
    macro_a = round(float(np.mean(p5_a)), 3)
    macro_b = round(float(np.mean(p5_b)), 3)

    rows = []
    for bonus in BONUSES:
        p5_c = [
            precision_at_k(system_c_with_bonus(i, emb, g, partition, bonus), papers, i)
            for i in seeds
        ]
        macro_c = round(float(np.mean(p5_c)), 3)
        rows.append(
            {
                "diversity_bonus": bonus,
                "macro_p5_C": macro_c,
                "delta_C_vs_A": round(macro_c - macro_a, 3),
                "delta_C_vs_B": round(macro_c - macro_b, 3),
            }
        )

    best = max(rows, key=lambda r: r["macro_p5_C"])
    out = {
        "seed_count": len(seeds),
        "tau": tau,
        "graph_mode": mode,
        "knn_k": knn_k if mode == "mutual_knn" else None,
        "edge_count": g.number_of_edges(),
        "macro_p5_A": macro_a,
        "macro_p5_B": macro_b,
        "default_bonus_in_evaluate_pilot": 0.05,
        "best_bonus": best["diversity_bonus"],
        "best_macro_p5_C": best["macro_p5_C"],
        "ablation": rows,
        "note": (
            "Ablation uses the same graph_mode as pair_demo.json. "
            "Do not compare best C across modes without stating mode."
        ),
    }
    args.output.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
