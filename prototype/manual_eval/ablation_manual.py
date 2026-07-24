#!/usr/bin/env python3
"""Ablate System-C bonus using manual labels as the relevance oracle (top-5)."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import community as community_louvain
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluate_pilot import build_graph, system_a_rank, system_b_rank  # noqa: E402
from pair_demo import build_similarity_graph  # noqa: E402

RESULTS = ROOT / "results"
MANUAL = Path(__file__).resolve().parent
BONUSES = [0.0, 0.02, 0.05, 0.08, 0.10, 0.15]


def system_c_with_bonus(seed_idx, embeddings, g, partition, bonus: float, k: int = 5):
    import networkx as nx

    n = embeddings.shape[0]
    sims = embeddings @ embeddings[seed_idx]
    sims[seed_idx] = -1.0
    scored = []
    for j in range(n):
        if j == seed_idx:
            continue
        b = bonus if partition[seed_idx] != partition[j] else 0.0
        try:
            d = nx.shortest_path_length(g, seed_idx, j)
            struct = 1.0 / (1.0 + d)
        except nx.NetworkXNoPath:
            struct = 0.0
        scored.append((j, float(sims[j]) + b + 0.1 * struct))
    scored.sort(key=lambda x: x[1], reverse=True)
    return [j for j, _ in scored[:k]]


def load_relevance(sheet: Path, key: Path) -> dict[tuple[str, str, int], bool]:
    """Map (seed_id, system, rank) -> relevant."""
    meta = {r["row_id"]: r for r in json.loads(key.read_text(encoding="utf-8"))}
    out: dict[tuple[str, str, int], bool] = {}
    with sheet.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rid = row["row_id"]
            lab = (row.get("label") or "").strip().upper()
            if lab not in {"R", "N"}:
                continue
            m = meta[rid]
            seed = rid.split("|")[0]
            out[(seed, m["system"], int(m["rank"]))] = lab == "R"
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sheet", type=Path, default=MANUAL / "label_sheet.csv")
    parser.add_argument("--key", type=Path, default=MANUAL / "label_key.json")
    parser.add_argument("--output", type=Path, default=RESULTS / "ablation_manual.json")
    args = parser.parse_args()

    sim = json.loads((RESULTS / "similarity_demo.json").read_text(encoding="utf-8"))
    pair = json.loads((RESULTS / "pair_demo.json").read_text(encoding="utf-8"))
    papers = sim["papers"]
    id_to_i = {p["arxiv_id"]: i for i, p in enumerate(papers)}
    emb = np.asarray(sim["embeddings"], dtype=float)
    sims = emb @ emb.T
    texts = [f"{p['title']}. {p['abstract']}" for p in papers]
    matrix = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1).fit_transform(texts)
    tau = pair["tau"]
    mode = pair.get("graph_mode", "threshold")
    knn_k = pair.get("knn_k") or 5
    if mode == "mutual_knn":
        g, _ = build_similarity_graph(sims, mode="mutual_knn", tau=None, knn_k=knn_k)
    else:
        g = build_graph(sims, tau)
    partition = community_louvain.best_partition(g, weight="weight", random_state=42)

    rel = load_relevance(args.sheet, args.key)
    if not rel:
        raise SystemExit("No labels found — run fill_labels.py first")

    # For each seed, we only have labelled ranks for A/B/C top-10 from export.
    # Compute P@5 using those labels when rank<=5 present.
    seeds = sorted({sid for sid, _, _ in rel})

    def p5_for_system(system: str, ranked_fn) -> float:
        scores = []
        for seed_id in seeds:
            if seed_id not in id_to_i:
                continue
            i = id_to_i[seed_id]
            ranked = ranked_fn(i)
            hits = 0
            ok = True
            for rank, j in enumerate(ranked[:5], start=1):
                key = (seed_id, system, rank)
                if key not in rel:
                    # Ranked list may differ from export sheet after corpus change —
                    # fall back: skip seed
                    ok = False
                    break
                hits += int(rel[key])
            if ok:
                scores.append(hits / 5)
        return round(float(np.mean(scores)), 3) if scores else None

    # Note: after n changes, export sheet must match current rankings.
    macro_a = p5_for_system("A", lambda i: system_a_rank(i, matrix, k=5))
    macro_b = p5_for_system("B", lambda i: system_b_rank(i, emb, k=5))

    rows = []
    for bonus in BONUSES:
        macro_c = p5_for_system(
            "C",
            lambda i, b=bonus: system_c_with_bonus(i, emb, g, partition, b, k=5),
        )
        rows.append(
            {
                "diversity_bonus": bonus,
                "macro_p5_C": macro_c,
                "delta_C_vs_A": None if macro_c is None or macro_a is None else round(macro_c - macro_a, 3),
                "delta_C_vs_B": None if macro_c is None or macro_b is None else round(macro_c - macro_b, 3),
            }
        )

    valid = [r for r in rows if r["macro_p5_C"] is not None]
    best = max(valid, key=lambda r: r["macro_p5_C"]) if valid else None
    out = {
        "seed_count_scored": len(seeds),
        "graph_mode": mode,
        "macro_p5_A": macro_a,
        "macro_p5_B": macro_b,
        "ablation": rows,
        "best_bonus": None if not best else best["diversity_bonus"],
        "best_macro_p5_C": None if not best else best["macro_p5_C"],
        "note": (
            "Uses label_sheet ranks as oracle. Re-export+fill labels after corpus changes "
            "so ranks align with current Systems A/B/C."
        ),
    }
    args.output.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
