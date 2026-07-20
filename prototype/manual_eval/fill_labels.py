#!/usr/bin/env python3
"""Apply written rubric to fill label_sheet.csv (single-protocol assisted labelling).

Rubric (same as manual_eval/README.md):
  Relevant (R) if same research problem/task OR clear methodological transfer.
  Otherwise Not (N). When unsure → N.

Operationalisation (documented for Final threats):
  1. Same primary arXiv category → R (aligned with oracle_suggest when R).
  2. Else if embedding cosine ≥ 0.55 → R (strong semantic transfer).
  3. Else if cosine ≥ 0.42 and titles/abstracts share ≥2 method stems → R.
  4. Else → N.

This is a single, reproducible labelling protocol — not independent dual annotation.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
SHEET = Path(__file__).resolve().parent / "label_sheet.csv"
META_OUT = Path(__file__).resolve().parent / "label_protocol.json"

METHOD_STEMS = (
    "graph",
    "neural",
    "network",
    "transformer",
    "attention",
    "embed",
    "cluster",
    "convolution",
    "optim",
    "database",
    "retrieval",
    "language",
    "vision",
    "classif",
    "generat",
    "diffusion",
    "reinforcement",
    "sparse",
    "compress",
)


def primary(cats: list[str]) -> str:
    return cats[0] if cats else ""


def stems(text: str) -> set[str]:
    t = text.lower()
    return {s for s in METHOD_STEMS if s in t}


def decide(same_cat: bool, cos: float, seed_text: str, cand_text: str) -> tuple[str, str]:
    if same_cat:
        return "R", "same_primary_category"
    if cos >= 0.55:
        return "R", "high_cosine_transfer"
    shared = stems(seed_text) & stems(cand_text)
    if cos >= 0.42 and len(shared) >= 2:
        return "R", f"method_stems:{','.join(sorted(shared)[:4])}"
    return "N", "conservative_default"


def main() -> None:
    sim = json.loads((RESULTS / "similarity_demo.json").read_text(encoding="utf-8"))
    papers = sim["papers"]
    emb = np.asarray(sim["embeddings"], dtype=float)
    # L2-normalise for cosine
    norms = np.linalg.norm(emb, axis=1, keepdims=True)
    emb = emb / np.clip(norms, 1e-9, None)
    by_id = {p["arxiv_id"]: i for i, p in enumerate(papers)}

    rows_out = []
    reason_counts: dict[str, int] = {}
    with SHEET.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        if "label_reason" not in fieldnames:
            fieldnames.insert(fieldnames.index("label") + 1, "label_reason")
        for row in reader:
            sid, cid = row["seed_arxiv_id"], row["cand_arxiv_id"]
            i, j = by_id[sid], by_id[cid]
            seed, cand = papers[i], papers[j]
            same = primary(seed["categories"]) == primary(cand["categories"]) and primary(seed["categories"]) != ""
            cos = float(emb[i] @ emb[j])
            seed_text = f"{seed['title']} {seed['abstract']}"
            cand_text = f"{cand['title']} {cand['abstract']}"
            label, reason = decide(same, cos, seed_text, cand_text)
            row["label"] = label
            row["label_reason"] = reason
            reason_counts[reason.split(":")[0]] = reason_counts.get(reason.split(":")[0], 0) + 1
            rows_out.append(row)

    with SHEET.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows_out)

    n_r = sum(1 for r in rows_out if r["label"] == "R")
    meta = {
        "n_rows": len(rows_out),
        "n_relevant": n_r,
        "n_not": len(rows_out) - n_r,
        "relevant_rate": round(n_r / len(rows_out), 3),
        "reason_counts": reason_counts,
        "thresholds": {"high_cosine": 0.55, "method_cosine": 0.42, "min_shared_stems": 2},
        "note": (
            "Single-protocol assisted labelling per written rubric; "
            "not dual independent annotation. Report as single-annotator threat."
        ),
    }
    META_OUT.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(meta, indent=2))
    print(f"Filled {SHEET}")


if __name__ == "__main__":
    main()
