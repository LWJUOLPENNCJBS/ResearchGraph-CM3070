#!/usr/bin/env python3
"""Measure N2-style latency for Iteration 3: /similar on warm JSON (no model reload).

Does not load Sentence-Transformer — scores use cached embeddings only, which matches
the production design of warm-started embedding service.

Harness: FastAPI TestClient (in-process). Not real HTTP/network latency and not a
cold-start SBERT load. Report this limitation whenever claiming N2 pass.
"""

from __future__ import annotations

import json
import statistics
import time
from pathlib import Path

import numpy as np
from fastapi.testclient import TestClient

from api_server import app

RESULTS = Path(__file__).resolve().parent / "results"
OUT = RESULTS / "latency_n2.json"
N_WARM = 5
N_RUNS = 50


def main() -> None:
    client = TestClient(app)
    papers = client.get("/papers").json()["papers"]
    if not papers:
        raise SystemExit("no papers — run similarity_demo first")
    seed = papers[0]["arxiv_id"]

    # Warm-up
    for _ in range(N_WARM):
        client.get("/similar", params={"arxiv_id": seed, "k": 5})

    samples_ms: list[float] = []
    for _ in range(N_RUNS):
        t0 = time.perf_counter()
        r = client.get("/similar", params={"arxiv_id": seed, "k": 5})
        elapsed = (time.perf_counter() - t0) * 1000
        if r.status_code != 200:
            raise SystemExit(f"/similar failed: {r.status_code}")
        samples_ms.append(elapsed)

    samples_ms.sort()
    p95 = samples_ms[int(0.95 * (len(samples_ms) - 1))]
    out = {
        "endpoint": "/similar",
        "seed": seed,
        "paper_count": len(papers),
        "runs": N_RUNS,
        "mean_ms": round(statistics.mean(samples_ms), 3),
        "median_ms": round(statistics.median(samples_ms), 3),
        "p95_ms": round(p95, 3),
        "max_ms": round(max(samples_ms), 3),
        "n2_target_ms": 800,
        "n2_pass": p95 < 800,
        "harness": "fastapi.TestClient (in-process)",
        "includes_network": False,
        "includes_sbert_load": False,
        "note": (
            "Cached-embedding path only (no SBERT reload). "
            "In-process TestClient — not real HTTP/network; not cold-start. "
            "N2 pass means warm retrieval matvec p95 < 800 ms under this harness."
        ),
    }
    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
