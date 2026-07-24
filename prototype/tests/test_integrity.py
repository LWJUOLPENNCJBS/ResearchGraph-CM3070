"""Integrity tests: mode reporting, compare_modes, ablation respects graph_mode."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pair_demo import run_pair_demo  # noqa: E402

RESULTS = ROOT / "results"
SIM = RESULTS / "similarity_demo.json"
COMPARE = RESULTS / "iteration2_compare.json"
EVAL = RESULTS / "evaluate_pilot.json"
PAIR = RESULTS / "pair_demo.json"
METRICS_PIN = ROOT / "METRICS_PIN.md"


@pytest.fixture(scope="module")
def sim_path():
    if not SIM.exists():
        pytest.skip("similarity_demo.json missing")
    return SIM


def test_strict_breakdown_counts(sim_path):
    knn = run_pair_demo(sim_path, mode="mutual_knn", knn_k=5)
    assert knn["candidate_count_strict"] == (
        knn["candidate_count_no_path"] + knn["candidate_count_meta_isolated"]
    )
    assert knn["candidate_count_strict_design"] == knn["candidate_count_meta_isolated"]
    assert "strict_definition" in knn


def test_threshold_strict_zero_not_universal(sim_path):
    thr = run_pair_demo(sim_path, mode="threshold")
    knn = run_pair_demo(sim_path, mode="mutual_knn", knn_k=5)
    assert thr["candidate_count_strict"] == 0
    assert knn["candidate_count_strict"] > 0


def test_live_eval_declares_mutual_knn():
    if not EVAL.exists() or not PAIR.exists():
        pytest.skip("live eval/pair missing")
    eval_data = json.loads(EVAL.read_text(encoding="utf-8"))
    pair_data = json.loads(PAIR.read_text(encoding="utf-8"))
    assert pair_data.get("graph_mode") == "mutual_knn"
    assert eval_data.get("graph_mode") == "mutual_knn"
    # Live C must not silently equal the threshold-only cherry-pick without compare file
    if COMPARE.exists():
        cmp = json.loads(COMPARE.read_text(encoding="utf-8"))
        assert eval_data["macro_p5"] == cmp["mutual_knn_k5"]["macro"]


def test_compare_json_separates_modes():
    if not COMPARE.exists():
        pytest.skip("iteration2_compare.json missing")
    data = json.loads(COMPARE.read_text(encoding="utf-8"))
    assert data["threshold"]["strict"] == 0
    assert data["mutual_knn_k5"]["strict"] > 0
    thr_b = data["threshold"]["macro"]["B_embedding_flat"]
    knn_b = data["mutual_knn_k5"]["macro"]["B_embedding_flat"]
    assert thr_b == knn_b  # A/B independent of graph mode
    assert "C_full_pipeline" in data["threshold"]["macro"]
    assert "C_full_pipeline" in data["mutual_knn_k5"]["macro"]
    assert "reporting_rule" in data


def test_ablation_respects_graph_mode(tmp_path, sim_path):
    from ablation_bonus import main as _unused  # noqa: F401
    import ablation_bonus as ab
    import subprocess

    pair = run_pair_demo(sim_path, mode="mutual_knn", knn_k=5)
    pair_path = tmp_path / "pair.json"
    out_path = tmp_path / "ablation.json"
    pair_path.write_text(json.dumps(pair), encoding="utf-8")
    # Call module main via subprocess-like argv
    old = sys.argv
    try:
        sys.argv = [
            "ablation_bonus.py",
            "--pair",
            str(pair_path),
            "--similarity",
            str(sim_path),
            "--output",
            str(out_path),
        ]
        ab.main()
    finally:
        sys.argv = old
    data = json.loads(out_path.read_text(encoding="utf-8"))
    assert data["graph_mode"] == "mutual_knn"
    assert "best_macro_p5_C" in data


def test_metrics_pin_exists():
    assert METRICS_PIN.exists()
    text = METRICS_PIN.read_text(encoding="utf-8")
    assert "mutual_knn" in text
    assert "200" in text
    assert "0.694" in text
    assert "0.606" in text
