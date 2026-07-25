"""API / graph dashboard tests (no network)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from api_server import app  # noqa: E402

RESULTS = ROOT / "results"


@pytest.fixture(scope="module")
def client():
    if not (RESULTS / "similarity_demo.json").exists():
        pytest.skip("similarity_demo.json missing")
    return TestClient(app)


def test_health_ok(client):
    r = client.get("/health")
    assert r.status_code == 200
    body = r.json()
    assert body["paper_count"] >= 25
    assert body["status"] in {"ok", "degraded"}


def test_graph_payload_shape(client):
    r = client.get("/graph")
    assert r.status_code == 200
    g = r.json()
    assert g["paper_count"] == len(g["nodes"])
    assert g["edge_count"] == len(g["links"])
    assert g["edge_count"] > 0
    assert "graph_mode" in g
    node_ids = {n["id"] for n in g["nodes"]}
    for link in g["links"][:20]:
        assert link["source"] in node_ids
        assert link["target"] in node_ids


def test_dashboard_html(client):
    r = client.get("/dashboard")
    assert r.status_code == 200
    assert "text/html" in r.headers.get("content-type", "")
    assert b"d3" in r.content.lower() or b"D3" in r.content
    assert b"/graph" in r.content
    # Metrics strip must surface pinned macros when JSON artefacts exist
    body = r.text
    assert "Automatic P@5" in body
    assert "Manual P@5" in body
    if (RESULTS / "manual_eval_macros.json").exists():
        assert "0.738" in body or "0.863" in body


def test_similar_seed(client):
    papers = client.get("/papers").json()["papers"]
    seed = papers[0]["arxiv_id"]
    r = client.get("/similar", params={"arxiv_id": seed, "k": 5})
    assert r.status_code == 200
    assert len(r.json()["neighbours"]) == 5
