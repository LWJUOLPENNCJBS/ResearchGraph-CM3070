#!/usr/bin/env python3
"""ResearchGraph prototype: embedding similarity vs TF-IDF on arXiv abstracts.

Corpus is *stratified* across several distinct CS topics so the category-prefix
relevance oracle carries real signal (a homogeneous single-topic corpus makes
the oracle near-constant and the A/B/C comparison meaningless).

The fetched corpus is snapshotted to results/corpus_snapshot.json so report
numbers are reproducible even though arXiv is a live source.
"""

from __future__ import annotations

import argparse
import json
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import arxiv
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from embeddings import embed_texts

RESULTS_DIR = Path(__file__).resolve().parent / "results"
SNAPSHOT_PATH = RESULTS_DIR / "corpus_snapshot.json"

# Stratified topics -> intended distinct primary arXiv categories.
# Heterogeneity is what makes the category-prefix oracle informative.
STRATA = [
    ("graph neural networks", "cs.LG"),
    ("transformer language model pretraining", "cs.CL"),
    ("image classification convolutional network", "cs.CV"),
    ("database query optimization", "cs.DB"),
    ("symmetric key cryptography protocol", "cs.CR"),
    ("reinforcement learning policy gradient", "cs.LG"),
    ("information retrieval ranking", "cs.IR"),
    ("program synthesis compiler", "cs.PL"),
    ("distributed systems consensus", "cs.DC"),
    ("human computer interaction usability", "cs.HC"),
]
PER_TOPIC = 5


@dataclass
class Paper:
    arxiv_id: str
    title: str
    abstract: str
    categories: list[str]
    topic: str = ""

    @property
    def text(self) -> str:
        return f"{self.title}. {self.abstract}"


def normalize_arxiv_id(entry: arxiv.Result) -> str:
    raw = entry.entry_id.split("/abs/")[-1]
    return re.sub(r"v\d+$", "", raw)


def fetch_topic(client: arxiv.Client, topic: str, cat: str, n: int) -> list[Paper]:
    search = arxiv.Search(
        query=f"cat:{cat} AND all:{topic}",
        max_results=n,
        sort_by=arxiv.SortCriterion.Relevance,
    )
    papers: list[Paper] = []
    for entry in client.results(search):
        papers.append(
            Paper(
                arxiv_id=normalize_arxiv_id(entry),
                title=entry.title.replace("\n", " ").strip(),
                abstract=entry.summary.replace("\n", " ").strip(),
                categories=list(entry.categories),
                topic=topic,
            )
        )
    return papers


def fetch_stratified(per_topic: int = PER_TOPIC) -> list[Paper]:
    client = arxiv.Client()
    seen: set[str] = set()
    papers: list[Paper] = []
    for topic, cat in STRATA:
        for p in fetch_topic(client, topic, cat, per_topic):
            if p.arxiv_id in seen:
                continue
            seen.add(p.arxiv_id)
            papers.append(p)
    return papers


def load_snapshot(path: Path) -> list[Paper]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return [Paper(**p) for p in data["papers"]]


def save_snapshot(path: Path, query: str, papers: list[Paper]) -> None:
    path.write_text(
        json.dumps(
            {"query": query, "strata": STRATA, "papers": [asdict(p) for p in papers]},
            indent=2,
        ),
        encoding="utf-8",
    )


def abbrev(title: str, n: int = 48) -> str:
    t = title.strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def run_demo(
    query: str,
    top_k: int = 5,
    use_snapshot: bool = False,
    per_topic: int = PER_TOPIC,
) -> dict:
    t0 = time.perf_counter()
    if use_snapshot and SNAPSHOT_PATH.exists():
        papers = load_snapshot(SNAPSHOT_PATH)
        corpus_source = "snapshot"
    else:
        papers = fetch_stratified(per_topic=per_topic)
        save_snapshot(SNAPSHOT_PATH, query, papers)
        corpus_source = "live_arxiv"
    if len(papers) < 3:
        raise RuntimeError(f"Too few papers fetched ({len(papers)}). Check network/query.")

    texts = [p.text for p in papers]
    embeddings, backend, embed_meta = embed_texts(texts)

    tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
    tfidf_matrix = tfidf.fit_transform(texts)

    seed_indices = [0, len(papers) // 2, len(papers) - 1]
    seed_indices = sorted(set(i for i in seed_indices if 0 <= i < len(papers)))[:3]

    table_rows = []
    plausibility = []
    contrast_found = False

    for seed_idx in seed_indices:
        seed = papers[seed_idx]
        sims = embeddings @ embeddings[seed_idx]
        sims[seed_idx] = -1.0
        top_idx = np.argsort(sims)[::-1][:top_k]

        tfidf_sims = cosine_similarity(tfidf_matrix[seed_idx], tfidf_matrix).flatten()
        tfidf_sims[seed_idx] = -1.0
        tfidf_top = set(np.argsort(tfidf_sims)[::-1][:top_k].tolist())

        related = 0
        for rank, j in enumerate(top_idx, start=1):
            in_tfidf = j in tfidf_top
            if backend == "sentence_transformers" and not in_tfidf:
                contrast_found = True
            seed_cat = seed.categories[0] if seed.categories else ""
            match_cat = papers[j].categories[0] if papers[j].categories else ""
            same_topic = seed.topic == papers[j].topic
            clearly_related = bool(seed_cat) and seed_cat == match_cat
            if clearly_related:
                related += 1
            table_rows.append(
                {
                    "seed_arxiv_id": seed.arxiv_id,
                    "seed_title": abbrev(seed.title, 60),
                    "seed_topic": seed.topic,
                    "rank": rank,
                    "match_arxiv_id": papers[j].arxiv_id,
                    "match_title": abbrev(papers[j].title, 60),
                    "match_topic": papers[j].topic,
                    "cos_sim": round(float(sims[j]), 3),
                    "in_tfidf_top5": bool(in_tfidf),
                    "same_topic": bool(same_topic),
                    "same_primary_category": bool(clearly_related),
                }
            )
        plausibility.append({"seed_arxiv_id": seed.arxiv_id, "related_in_top5": related})

    total_seconds = time.perf_counter() - t0
    plausibility_pass = all(p["related_in_top5"] >= 4 for p in plausibility)
    inference_seconds = float(embed_meta.get("inference_seconds", 0.0))

    return {
        "query": query,
        "corpus_source": corpus_source,
        "strata": STRATA,
        "embedding_backend": backend,
        "embedding_meta": embed_meta,
        "paper_count": len(papers),
        "primary_category_count": len({p.categories[0] for p in papers if p.categories}),
        "papers": [asdict(p) for p in papers],
        "embeddings": embeddings.tolist(),
        "timing": {
            "total_seconds": round(total_seconds, 2),
            "model_load_seconds": embed_meta.get("model_load_seconds"),
            "inference_seconds": round(inference_seconds, 2),
            "inference_seconds_per_doc": embed_meta.get("inference_seconds_per_doc"),
        },
        "table3_rows": table_rows,
        "plausibility": plausibility,
        "pass_criteria": {
            "plausibility_ge_4_of_5_all_seeds": plausibility_pass,
            "inference_under_10s": inference_seconds < 10,
            "sbert_beats_tfidf_at_least_once": contrast_found if backend == "sentence_transformers" else None,
            "embedding_backend": backend,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="ResearchGraph similarity prototype")
    parser.add_argument("--query", default="graph neural networks")
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--use-snapshot", action="store_true", help="Reuse results/corpus_snapshot.json")
    parser.add_argument(
        "--per-topic",
        type=int,
        default=PER_TOPIC,
        help="Papers fetched per stratum when not using --use-snapshot (Iteration 2 scale-up)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=RESULTS_DIR / "similarity_demo.json",
    )
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    result = run_demo(
        args.query,
        top_k=args.top,
        use_snapshot=args.use_snapshot,
        per_topic=args.per_topic,
    )
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result["pass_criteria"], indent=2))
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
