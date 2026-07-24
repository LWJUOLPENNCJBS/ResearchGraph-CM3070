#!/usr/bin/env python3
"""Louvain-based under-connected pair detection on prototype corpus.

Iteration 2 adds optional mutual-kNN sparsification so the similarity graph is
less dense and strict meta-isolation has a chance to appear at small n.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import community as community_louvain
import networkx as nx
import numpy as np

RESULTS_DIR = Path(__file__).resolve().parent / "results"


def choose_tau(sims: np.ndarray, percentile: float = 75.0) -> float:
    n = sims.shape[0]
    off = sims[np.triu_indices(n, k=1)]
    return round(float(np.percentile(off, percentile)), 3)


def build_similarity_graph(
    sims: np.ndarray,
    *,
    mode: str = "threshold",
    tau: float | None = None,
    knn_k: int = 5,
) -> tuple[nx.Graph, dict]:
    """Build an undirected weighted similarity graph.

    mode='threshold': edge if cos >= tau (Iteration 1 default).
    mode='mutual_knn': edge if each node is among the other's top-k neighbours.
    """
    n = sims.shape[0]
    g = nx.Graph()
    g.add_nodes_from(range(n))
    meta = {"mode": mode, "tau": tau, "knn_k": knn_k if mode == "mutual_knn" else None}

    if mode == "threshold":
        if tau is None:
            raise ValueError("tau required for threshold mode")
        for i in range(n):
            for j in range(i + 1, n):
                if sims[i, j] >= tau:
                    g.add_edge(i, j, weight=float(sims[i, j]))
        return g, meta

    if mode == "mutual_knn":
        work = sims.copy()
        np.fill_diagonal(work, -1.0)
        knn = {i: set(np.argsort(work[i])[::-1][:knn_k].tolist()) for i in range(n)}
        for i in range(n):
            for j in knn[i]:
                if i >= j:
                    continue
                if i not in knn[j]:
                    continue
                if tau is not None and sims[i, j] < tau:
                    continue
                g.add_edge(i, j, weight=float(sims[i, j]))
        return g, meta

    raise ValueError(f"unknown graph mode: {mode}")


def run_pair_demo(
    similarity_json: Path,
    *,
    mode: str = "threshold",
    knn_k: int = 5,
    tau_percentile: float = 75.0,
) -> dict:
    data = json.loads(similarity_json.read_text(encoding="utf-8"))
    papers = data["papers"]
    emb = np.asarray(data["embeddings"], dtype=float)
    sims = emb @ emb.T
    tau = choose_tau(sims, percentile=tau_percentile)

    if mode == "threshold":
        g, graph_meta = build_similarity_graph(sims, mode="threshold", tau=tau)
    else:
        g, graph_meta = build_similarity_graph(sims, mode="mutual_knn", tau=None, knn_k=knn_k)
        if g.number_of_edges() == 0:
            g, graph_meta = build_similarity_graph(sims, mode="threshold", tau=tau)
            graph_meta["fallback"] = "threshold_because_knn_empty"

    for i, p in enumerate(papers):
        g.nodes[i]["arxiv_id"] = p["arxiv_id"]
        g.nodes[i]["title"] = p["title"]

    n = len(papers)
    partition = community_louvain.best_partition(g, weight='weight', random_state=42)
    meta = nx.Graph()
    for comm in set(partition.values()):
        meta.add_node(comm)
    for u, v in g.edges():
        cu, cv = partition[u], partition[v]
        if cu != cv:
            meta.add_edge(cu, cv)

    candidates = []
    relaxed = []
    for i in range(n):
        for j in range(i + 1, n):
            if sims[i, j] < tau:
                continue
            ci, cj = partition[i], partition[j]
            if ci == cj:
                continue
            try:
                d = nx.shortest_path_length(g, i, j)
            except nx.NetworkXNoPath:
                d = 999
            s = float(sims[i, j])
            score = s * (1.0 / (1.0 + d))
            pair = {
                "paper_a_id": papers[i]["arxiv_id"],
                "paper_b_id": papers[j]["arxiv_id"],
                "paper_a_title": papers[i]["title"][:60],
                "paper_b_title": papers[j]["title"][:60],
                "s": round(s, 3),
                "community_a": int(ci),
                "community_b": int(cj),
                "path_length": int(d) if d != 999 else None,
                "score": round(score, 3),
            }
            relaxed.append(pair)
            if d == 999:
                candidates.append({**pair, "isolation": "no_path"})
                continue
            if meta.has_edge(ci, cj):
                continue
            candidates.append({**pair, "isolation": "meta_isolated"})

    candidates.sort(key=lambda x: x["score"], reverse=True)
    relaxed.sort(key=lambda x: x["score"], reverse=True)
    storage_mb = round(len(papers) * emb.shape[1] * 4 / (1024 * 1024), 3)
    n_no_path = sum(1 for c in candidates if c.get("isolation") == "no_path")
    n_meta = sum(1 for c in candidates if c.get("isolation") == "meta_isolated")

    return {
        "tau": tau,
        "tau_percentile": tau_percentile,
        "graph_mode": mode,
        "knn_k": knn_k if mode == "mutual_knn" else None,
        "graph_meta": graph_meta,
        "edge_count": g.number_of_edges(),
        "community_count": len(set(partition.values())),
        # Union count (legacy key): no_path + meta_isolated.
        "candidate_count_strict": len(candidates),
        "candidate_count_no_path": n_no_path,
        "candidate_count_meta_isolated": n_meta,
        # Design text (finite path + no meta-edge): meta_isolated only.
        "candidate_count_strict_design": n_meta,
        "strict_definition": (
            "strict_union = no_path | meta_isolated; "
            "strict_design = meta_isolated only (finite path, no community meta-edge). "
            "Never claim 'strict=0' without stating graph_mode."
        ),
        "table4_top_pairs": candidates[:5],
        "table4_relaxed_pairs": relaxed[:5],
        "communities": {str(i): int(partition[i]) for i in range(n)},
        "note_strict_zero": (
            f"Strict isolation yielded 0 pairs on this {n}-paper corpus "
            f"(mode={mode}, edges={g.number_of_edges()}); "
            "relaxed cross-community pairs shown instead."
            if not candidates
            else None
        ),
        "storage_estimate_mb": storage_mb,
        "embedding_backend": data.get("embedding_backend"),
        "paper_count": n,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Under-connected pair detection")
    parser.add_argument(
        "--mode",
        choices=("threshold", "mutual_knn"),
        default="threshold",
        help="Iteration 1 = threshold; Iteration 2 = mutual_knn sparsification",
    )
    parser.add_argument("--knn-k", type=int, default=5)
    parser.add_argument("--tau-percentile", type=float, default=75.0)
    parser.add_argument("--input", type=Path, default=RESULTS_DIR / "similarity_demo.json")
    parser.add_argument("--output", type=Path, default=RESULTS_DIR / "pair_demo.json")
    args = parser.parse_args()

    if not args.input.exists():
        raise SystemExit(f"Run similarity_demo.py first ({args.input} missing)")

    result = run_pair_demo(
        args.input,
        mode=args.mode,
        knn_k=args.knn_k,
        tau_percentile=args.tau_percentile,
    )
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {
                "mode": result["graph_mode"],
                "tau": result["tau"],
                "edges": result["edge_count"],
                "strict": result["candidate_count_strict"],
                "relaxed_top": len(result["table4_relaxed_pairs"]),
            },
            indent=2,
        )
    )
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
