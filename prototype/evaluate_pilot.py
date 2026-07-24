#!/usr/bin/env python3
"""Pilot retrieval benchmark (Systems A/B/C) on prototype corpus."""

from __future__ import annotations

import json
from pathlib import Path

import community as community_louvain
import networkx as nx
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

RESULTS_DIR = Path(__file__).resolve().parent / "results"


def primary_cat(categories: list[str]) -> str:
    return categories[0] if categories else ""


def is_relevant(seed: dict, candidate: dict) -> bool:
    """Relevance oracle: identical *primary* arXiv category (e.g. cs.LG == cs.LG).

    We deliberately do NOT collapse to the top-level "cs" prefix: every paper in
    the corpus is cs.*, so a prefix match would be constantly true and make the
    benchmark uninformative.
    """
    s = primary_cat(seed["categories"])
    c = primary_cat(candidate["categories"])
    if not s or not c:
        return False
    return s == c


def precision_at_k(ranked_indices: list[int], papers: list[dict], seed_idx: int, k: int = 5) -> float:
    seed = papers[seed_idx]
    hits = sum(
        1
        for j in ranked_indices[:k]
        if j != seed_idx and is_relevant(seed, papers[j])
    )
    return hits / k


def build_graph(sims: np.ndarray, tau: float) -> nx.Graph:
    g = nx.Graph()
    n = sims.shape[0]
    for i in range(n):
        g.add_node(i)
    for i in range(n):
        for j in range(i + 1, n):
            if sims[i, j] >= tau:
                g.add_edge(i, j, weight=float(sims[i, j]))
    return g


def system_a_rank(seed_idx: int, tfidf_matrix, k: int = 5) -> list[int]:
    sims = cosine_similarity(tfidf_matrix[seed_idx], tfidf_matrix).flatten()
    sims[seed_idx] = -1.0
    return np.argsort(sims)[::-1][:k].tolist()


def system_b_rank(seed_idx: int, embeddings, k: int = 5) -> list[int]:
    sims = embeddings @ embeddings[seed_idx]
    sims[seed_idx] = -1.0
    return np.argsort(sims)[::-1][:k].tolist()


def system_c_rank(
    seed_idx: int,
    embeddings,
    g: nx.Graph,
    partition: dict,
    k: int = 5,
    bonus: float = 0.05,
) -> list[int]:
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


def run_pilot(
    similarity_json: Path,
    pair_json: Path,
    *,
    diversity_bonus: float = 0.05,
) -> dict:
    from pair_demo import build_similarity_graph

    sim_data = json.loads(similarity_json.read_text(encoding="utf-8"))
    pair_data = json.loads(pair_json.read_text(encoding="utf-8"))
    papers = sim_data["papers"]
    texts = [f"{p['title']}. {p['abstract']}" for p in papers]
    embeddings = np.asarray(sim_data["embeddings"], dtype=float)
    sims = embeddings @ embeddings.T

    tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
    tfidf_matrix = tfidf.fit_transform(texts)

    tau = pair_data["tau"]
    mode = pair_data.get("graph_mode", "threshold")
    knn_k = pair_data.get("knn_k") or 5
    if mode == "mutual_knn":
        g, _ = build_similarity_graph(sims, mode="mutual_knn", tau=None, knn_k=knn_k)
        if g.number_of_edges() == 0:
            g = build_graph(sims, tau)
            mode = "threshold_fallback"
    else:
        g = build_graph(sims, tau)
    partition = community_louvain.best_partition(g, weight='weight', random_state=42)

    seeds = list(range(len(papers)))
    p5_a, p5_b, p5_c = [], [], []
    for seed_idx in seeds:
        p5_a.append(precision_at_k(system_a_rank(seed_idx, tfidf_matrix), papers, seed_idx))
        p5_b.append(precision_at_k(system_b_rank(seed_idx, embeddings), papers, seed_idx))
        p5_c.append(
            precision_at_k(
                system_c_rank(seed_idx, embeddings, g, partition, bonus=diversity_bonus),
                papers,
                seed_idx,
            )
        )

    macro_a = round(float(np.mean(p5_a)), 3)
    macro_b = round(float(np.mean(p5_b)), 3)
    macro_c = round(float(np.mean(p5_c)), 3)

    return {
        "note": (
            f"Pilot benchmark on n={len(seeds)} seeds from a stratified arXiv corpus "
            f"({sim_data.get('primary_category_count', '?')} primary categories). "
            "Relevance oracle = identical primary arXiv category (not the cs.* prefix, "
            "which would be constantly true). Full n=50 manual benchmark scheduled for "
            "evaluation sprint."
        ),
        "primary_category_count": sim_data.get("primary_category_count"),
        "corpus_source": sim_data.get("corpus_source"),
        "embedding_backend": sim_data.get("embedding_backend"),
        "seed_count": len(seeds),
        "tau": tau,
        "graph_mode": mode,
        "diversity_bonus": diversity_bonus,
        "edge_count": g.number_of_edges(),
        "macro_p5": {
            "A_tfidf": macro_a,
            "B_embedding_flat": macro_b,
            "C_full_pipeline": macro_c,
            "delta_C_vs_A": round(macro_c - macro_a, 3),
            "delta_B_vs_A": round(macro_b - macro_a, 3),
        },
        "temporal_hit_rate": None,
        "temporal_note": "Deferred until time-stratified corpus ingested.",
    }


def main() -> None:
    sim_path = RESULTS_DIR / "similarity_demo.json"
    pair_path = RESULTS_DIR / "pair_demo.json"
    out_path = RESULTS_DIR / "evaluate_pilot.json"

    if not sim_path.exists() or not pair_path.exists():
        raise SystemExit("Run similarity_demo.py and pair_demo.py first.")

    result = run_pilot(sim_path, pair_path)
    out_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result["macro_p5"], indent=2))
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
