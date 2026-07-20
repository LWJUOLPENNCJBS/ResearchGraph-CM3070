"""Topic 7 tests: Iteration-1 regression + Iteration-2 sparsification helpers."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pair_demo import choose_tau, build_similarity_graph, run_pair_demo  # noqa: E402
from evaluate_pilot import is_relevant, precision_at_k, run_pilot  # noqa: E402

RESULTS = ROOT / "results"
ITER1 = RESULTS / "iteration1_n25"
SIM = RESULTS / "similarity_demo.json"
PAIR = RESULTS / "pair_demo.json"
EVAL = RESULTS / "evaluate_pilot.json"


@pytest.fixture(scope="module")
def iter1_sim():
    path = ITER1 / "similarity_demo.json"
    if not path.exists():
        pytest.skip("iteration1_n25 snapshot missing")
    return path


def test_iteration1_macros_reproducible(iter1_sim):
    pair_path = ITER1 / "pair_demo.json"
    eval_path = ITER1 / "evaluate_pilot.json"
    if not pair_path.exists() or not eval_path.exists():
        pytest.skip("iteration1_n25 pair/eval missing")
    recorded = json.loads(eval_path.read_text(encoding="utf-8"))
    recomputed = run_pilot(iter1_sim, pair_path)
    assert recomputed["macro_p5"] == recorded["macro_p5"]
    assert recomputed["seed_count"] == 25


def test_iteration1_tau_and_strict_zero(iter1_sim):
    pair_path = ITER1 / "pair_demo.json"
    recorded = json.loads(pair_path.read_text(encoding="utf-8"))
    result = run_pair_demo(iter1_sim, mode="threshold")
    assert result["tau"] == recorded["tau"]
    assert result["candidate_count_strict"] == 0
    assert result["edge_count"] == recorded["edge_count"]


def test_knn_sparsification_reduces_edges(iter1_sim):
    dense = run_pair_demo(iter1_sim, mode="threshold")
    sparse = run_pair_demo(iter1_sim, mode="mutual_knn", knn_k=3)
    assert sparse["edge_count"] < dense["edge_count"]
    assert sparse["graph_mode"] == "mutual_knn"
    assert sparse["knn_k"] == 3


def test_build_similarity_graph_modes():
    sims = np.array(
        [
            [1.0, 0.9, 0.1, 0.05],
            [0.9, 1.0, 0.2, 0.08],
            [0.1, 0.2, 1.0, 0.85],
            [0.05, 0.08, 0.85, 1.0],
        ]
    )
    g_thr, _ = build_similarity_graph(sims, mode="threshold", tau=0.5)
    g_knn, _ = build_similarity_graph(sims, mode="mutual_knn", knn_k=1)
    assert g_thr.number_of_edges() >= 2
    assert g_knn.number_of_edges() >= 1
    # mutual 1-NN should keep reciprocal top neighbours only
    assert g_knn.number_of_edges() <= g_thr.number_of_edges()


def test_oracle_still_primary_category_only():
    assert is_relevant({"categories": ["cs.LG"]}, {"categories": ["cs.CV"]}) is False
    papers = [
        {"categories": ["cs.LG"]},
        {"categories": ["cs.CV"]},
        {"categories": ["cs.DB"]},
        {"categories": ["cs.CL"]},
        {"categories": ["cs.CR"]},
        {"categories": ["cs.IR"]},
    ]
    assert precision_at_k([1, 2, 3, 4, 5], papers, 0) == 0.0


def test_live_results_exist_and_have_backend():
    if not SIM.exists():
        pytest.skip("live similarity_demo.json missing")
    data = json.loads(SIM.read_text(encoding="utf-8"))
    assert data.get("embedding_backend") in {"sentence_transformers", "tfidf_fallback"}
    assert data["paper_count"] >= 25
