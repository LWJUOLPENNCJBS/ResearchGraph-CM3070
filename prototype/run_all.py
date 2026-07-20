#!/usr/bin/env python3
"""Run full prototype pipeline and write run_summary.json.

Default graph mode for live artefacts is mutual_knn (Iteration 2+).
Always refreshes iteration2_compare.json (threshold vs knn) for honest reporting.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# China / flaky networks: use HF mirror unless user already set an endpoint.
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
os.environ.setdefault("HF_HUB_DOWNLOAD_TIMEOUT", "120")

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
MAX_ATTEMPTS = 3


def _run_step(cmd: list[str], env: dict[str, str]) -> None:
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(">>", " ".join(cmd), f"(attempt {attempt}/{MAX_ATTEMPTS})")
        result = subprocess.run(cmd, cwd=ROOT, env=env)
        if result.returncode == 0:
            return
        if attempt < MAX_ATTEMPTS:
            wait = 5 * attempt
            print(f"[run_all] step failed (exit {result.returncode}); retrying in {wait}s...")
            time.sleep(wait)
    raise subprocess.CalledProcessError(result.returncode, cmd)


def main() -> None:
    parser = argparse.ArgumentParser(description="ResearchGraph end-to-end pipeline")
    parser.add_argument(
        "--mode",
        choices=("threshold", "mutual_knn"),
        default="mutual_knn",
        help="Canonical live pair/eval mode (default: mutual_knn)",
    )
    parser.add_argument("--knn-k", type=int, default=5)
    parser.add_argument("--use-snapshot", action="store_true", help="Reuse corpus_snapshot.json")
    parser.add_argument("--per-topic", type=int, default=None, help="Papers per topic when fetching")
    parser.add_argument("--skip-latency", action="store_true")
    parser.add_argument("--skip-ablation", action="store_true")
    args = parser.parse_args()

    RESULTS.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()

    sim_cmd = [sys.executable, str(ROOT / "similarity_demo.py"), "--query", "graph neural networks"]
    if args.use_snapshot:
        sim_cmd.append("--use-snapshot")
    if args.per_topic is not None:
        sim_cmd.extend(["--per-topic", str(args.per_topic)])

    steps = [
        sim_cmd,
        [
            sys.executable,
            str(ROOT / "pair_demo.py"),
            "--mode",
            args.mode,
            "--knn-k",
            str(args.knn_k),
        ],
        [sys.executable, str(ROOT / "evaluate_pilot.py")],
        [sys.executable, str(ROOT / "compare_modes.py")],
        [sys.executable, str(ROOT / "make_figures.py")],
    ]
    if not args.skip_ablation:
        steps.append([sys.executable, str(ROOT / "ablation_bonus.py")])
    if not args.skip_latency:
        steps.append([sys.executable, str(ROOT / "measure_latency.py")])

    for cmd in steps:
        _run_step(cmd, env)

    summary = {
        "completed_at": datetime.now(timezone.utc).isoformat(),
        "canonical_graph_mode": args.mode,
        "knn_k": args.knn_k if args.mode == "mutual_knn" else None,
        "files": [
            "corpus_snapshot.json",
            "similarity_demo.json",
            "pair_demo.json",
            "evaluate_pilot.json",
            "iteration2_compare.json",
            "ablation_bonus.json",
            "latency_n2.json",
            "fig_community_graph.png",
            "fig_similarity_bars.png",
        ],
        "reporting_rule": (
            "Cite graph_mode on every macro/strict table. "
            "See METRICS_PIN.md and iteration2_compare.json."
        ),
    }
    (RESULTS / "run_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("Pipeline complete.")
    print(f"Canonical live mode: {args.mode}")


if __name__ == "__main__":
    main()
