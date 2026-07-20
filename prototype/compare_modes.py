#!/usr/bin/env python3
"""Write iteration2_compare.json: threshold vs mutual_knn on the same similarity snapshot."""

from __future__ import annotations

import argparse
import json
import tempfile
from pathlib import Path

from evaluate_pilot import run_pilot
from pair_demo import run_pair_demo

RESULTS = Path(__file__).resolve().parent / "results"


def _macro_block(eval_out: dict) -> dict:
    return dict(eval_out["macro_p5"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--similarity", type=Path, default=RESULTS / "similarity_demo.json")
    parser.add_argument("--output", type=Path, default=RESULTS / "iteration2_compare.json")
    parser.add_argument("--knn-k", type=int, default=5)
    args = parser.parse_args()

    if not args.similarity.exists():
        raise SystemExit(f"Missing {args.similarity}")

    thr = run_pair_demo(args.similarity, mode="threshold")
    knn = run_pair_demo(args.similarity, mode="mutual_knn", knn_k=args.knn_k)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        thr_pair = tmp_path / "pair_thr.json"
        knn_pair = tmp_path / "pair_knn.json"
        thr_pair.write_text(json.dumps(thr), encoding="utf-8")
        knn_pair.write_text(json.dumps(knn), encoding="utf-8")
        eval_thr = run_pilot(args.similarity, thr_pair)
        eval_knn = run_pilot(args.similarity, knn_pair)

    out = {
        "paper_count": thr["paper_count"],
        "threshold": {
            "edges": thr["edge_count"],
            "strict_union": thr["candidate_count_strict"],
            "strict_design": thr["candidate_count_strict_design"],
            "strict_no_path": thr["candidate_count_no_path"],
            "strict_meta_isolated": thr["candidate_count_meta_isolated"],
            "communities": thr["community_count"],
            "macro": _macro_block(eval_thr),
        },
        "mutual_knn_k5": {
            "edges": knn["edge_count"],
            "strict_union": knn["candidate_count_strict"],
            "strict_design": knn["candidate_count_strict_design"],
            "strict_no_path": knn["candidate_count_no_path"],
            "strict_meta_isolated": knn["candidate_count_meta_isolated"],
            "communities": knn["community_count"],
            "macro": _macro_block(eval_knn),
            "top_strict": knn["table4_top_pairs"][:3],
        },
        "reporting_rule": (
            "Always cite graph_mode. Live Iteration-2 default artefacts use mutual_knn. "
            "threshold C>B and strict_union=0 do NOT transfer to mutual_knn."
        ),
    }
    # Backward-compatible keys used by older docs
    out["threshold"]["strict"] = out["threshold"]["strict_union"]
    out["mutual_knn_k5"]["strict"] = out["mutual_knn_k5"]["strict_union"]

    args.output.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
