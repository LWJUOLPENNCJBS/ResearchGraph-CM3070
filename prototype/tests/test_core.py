"""Unit tests for ResearchGraph Iteration 2 core logic (snapshot-based, no network)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evaluate_pilot import (  # noqa: E402
    is_relevant,
    precision_at_k,
    primary_cat,
    system_a_rank,
    system_b_rank,
    system_c_rank,
    build_graph,
)
from pair_demo import choose_tau  # noqa: E402
from sklearn.feature_extraction.text import TfidfVectorizer
import community as community_louvain

RESULTS = ROOT / "results"
SIM_JSON = RESULTS / "similarity_demo.json"
PAIR_JSON = RESULTS / "pair_demo.json"
EVAL_JSON = RESULTS / "evaluate_pilot.json"


@pytest.fixture(scope="module")
def sim_data():
    if not SIM_JSON.exists():
        pytest.skip("similarity_demo.json missing — run prototype/run_all.py first")
    return json.loads(SIM_JSON.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def pair_data():
    if not PAIR_JSON.exists():
        pytest.skip("pair_demo.json missing — run prototype/run_all.py first")
    return json.loads(PAIR_JSON.read_text(encoding="utf-8"))


def test_primary_cat_uses_first_category():
    assert primary_cat(["cs.LG", "cs.AI"]) == "cs.LG"
    assert primary_cat([]) == ""


def test_oracle_rejects_cs_prefix_collapse():
    """Prefix-only match must NOT count as relevant (would be constantly true)."""
    seed = {"categories": ["cs.LG"]}
    other = {"categories": ["cs.CV"]}
    assert is_relevant(seed, other) is False
    assert is_relevant(seed, {"categories": ["cs.LG"]}) is True


def test_choose_tau_is_percentile():
    sims = np.array(
        [
            [1.0, 0.2, 0.8],
            [0.2, 1.0, 0.5],
            [0.8, 0.5, 1.0],
        ]
    )
    tau = choose_tau(sims, percentile=50.0)
    off = [0.2, 0.8, 0.5]
    assert tau == round(float(np.percentile(off, 50.0)), 3)


def test_precision_at_k_basic():
    papers = [
        {"categories": ["cs.LG"]},
        {"categories": ["cs.LG"]},
        {"categories": ["cs.CV"]},
        {"categories": ["cs.LG"]},
        {"categories": ["cs.DB"]},
        {"categories": ["cs.LG"]},
    ]
    # ranks: 1,2,3,4,5 relative to seed 0 → relevant are 1,3,5 → 3/5
    ranked = [1, 2, 3, 4, 5]
    assert precision_at_k(ranked, papers, seed_idx=0, k=5) == pytest.approx(0.6)


def test_systems_return_k_and_exclude_seed(sim_data, pair_data):
    from pair_demo import build_similarity_graph

    papers = sim_data["papers"]
    texts = [f"{p['title']}. {p['abstract']}" for p in papers]
    emb = np.asarray(sim_data["embeddings"], dtype=float)
    tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=1)
    matrix = tfidf.fit_transform(texts)
    sims = emb @ emb.T
    tau = pair_data["tau"]
    mode = pair_data.get("graph_mode", "threshold")
    knn_k = pair_data.get("knn_k") or 5
    if mode == "mutual_knn":
        g, _ = build_similarity_graph(sims, mode="mutual_knn", tau=None, knn_k=knn_k)
    else:
        g = build_graph(sims, tau)
    partition = community_louvain.best_partition(g, weight='weight', random_state=42)

    seed = 0
    for ranked in (
        system_a_rank(seed, matrix, k=5),
        system_b_rank(seed, emb, k=5),
        system_c_rank(seed, emb, g, partition, k=5),
    ):
        assert len(ranked) == 5
        assert seed not in ranked
        assert len(set(ranked)) == 5


def test_pilot_json_matches_recomputed_macros(sim_data, pair_data):
    if not EVAL_JSON.exists():
        pytest.skip("evaluate_pilot.json missing")
    recorded = json.loads(EVAL_JSON.read_text(encoding="utf-8"))
    from evaluate_pilot import run_pilot

    recomputed = run_pilot(SIM_JSON, PAIR_JSON)
    assert recomputed["macro_p5"] == recorded["macro_p5"]
    assert recomputed["seed_count"] == sim_data["paper_count"]
    assert recomputed["tau"] == pair_data["tau"]


def test_snapshot_has_multiple_primary_categories(sim_data):
    cats = {p["categories"][0] for p in sim_data["papers"] if p.get("categories")}
    assert len(cats) >= 5, f"expected stratified categories, got {cats}"
