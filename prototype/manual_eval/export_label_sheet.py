#!/usr/bin/env python3
"""Export a blind labelling sheet: top-10 neighbours per seed × system, shuffled."""

from __future__ import annotations

import csv
import json
import random
import sys
from pathlib import Path

import community as community_louvain
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
RESULTS = ROOT / "results"
OUT_DIR = Path(__file__).resolve().parent
SHEET = OUT_DIR / "label_sheet.csv"

from evaluate_pilot import (  # noqa: E402
    build_graph,
    is_relevant,
    system_a_rank,
    system_b_rank,
    system_c_rank,
)
from pair_demo import build_similarity_graph  # noqa: E402


def main() -> None:
    sim = json.loads((RESULTS / "similarity_demo.json").read_text(encoding="utf-8"))
    pair = json.loads((RESULTS / "pair_demo.json").read_text(encoding="utf-8"))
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
    else:
        g = build_graph(sims, tau)
    partition = community_louvain.best_partition(g, weight='weight', random_state=42)

    rng = random.Random(42)
    rows = []
    key_rows = []
    for seed_idx, seed in enumerate(papers):
        ranked = {
            "A": system_a_rank(seed_idx, matrix, k=10),
            "B": system_b_rank(seed_idx, emb, k=10),
            "C": system_c_rank(seed_idx, emb, g, partition, k=10),
        }
        for system, indices in ranked.items():
            for rank, j in enumerate(indices, start=1):
                cand = papers[j]
                row_id = f"{seed['arxiv_id']}|{system}|{rank}|{cand['arxiv_id']}"
                rows.append(
                    {
                        "row_id": row_id,
                        "seed_arxiv_id": seed["arxiv_id"],
                        "seed_title": seed["title"][:120],
                        "seed_abstract": seed["abstract"][:400],
                        "cand_arxiv_id": cand["arxiv_id"],
                        "cand_title": cand["title"][:120],
                        "cand_abstract": cand["abstract"][:400],
                        "blind_block": "",  # filled after shuffle group
                        "oracle_suggest": "R" if is_relevant(seed, cand) else "N",
                        "label": "",  # annotator: R or N (do not copy oracle blindly)
                    }
                )
                key_rows.append({"row_id": row_id, "system": system, "rank": rank})

    # Shuffle within each seed so system identity is not sequential
    by_seed: dict[str, list[dict]] = {}
    for r in rows:
        by_seed.setdefault(r["seed_arxiv_id"], []).append(r)
    ordered = []
    for seed_id, group in by_seed.items():
        rng.shuffle(group)
        for i, r in enumerate(group, start=1):
            r["blind_block"] = f"{seed_id}#{i:02d}"
            ordered.append(r)

    fieldnames = [
        "blind_block",
        "seed_arxiv_id",
        "seed_title",
        "seed_abstract",
        "cand_arxiv_id",
        "cand_title",
        "cand_abstract",
        "oracle_suggest",
        "label",
        "row_id",
    ]
    with SHEET.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(ordered)

    key_path = OUT_DIR / "label_key.json"
    key_path.write_text(json.dumps(key_rows, indent=2), encoding="utf-8")
    meta = {
        "n_seeds": len(papers),
        "rows": len(ordered),
        "graph_mode": mode,
        "systems": ["A", "B", "C"],
        "k": 10,
        "sheet": str(SHEET.name),
        "key": str(key_path.name),
        "instruction": "Fill label with R (relevant) or N (not). Do not edit row_id.",
    }
    (OUT_DIR / "export_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"Wrote {SHEET} ({len(ordered)} rows) and {key_path}")
    print("Annotate `label` column, then run score_labels.py")


if __name__ == "__main__":
    main()
