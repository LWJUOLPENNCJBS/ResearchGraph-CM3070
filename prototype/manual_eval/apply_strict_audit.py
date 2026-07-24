#!/usr/bin/env python3
"""Apply a stricter second-pass audit on audit_sample.csv overrides.

Stricter rule (elevation): Relevant only if same primary category OR cosine ≥ 0.55.
Drops method-stem soft matches used in the first protocol pass.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
OUT_DIR = Path(__file__).resolve().parent
AUDIT = OUT_DIR / "audit_sample.csv"
META = OUT_DIR / "audit_apply_meta.json"


def primary(cats: list[str]) -> str:
    return cats[0] if cats else ""


def main() -> None:
    if not AUDIT.exists():
        raise SystemExit("Run export_audit_sample.py first")
    sim = json.loads((RESULTS / "similarity_demo.json").read_text(encoding="utf-8"))
    papers = sim["papers"]
    emb = np.asarray(sim["embeddings"], dtype=float)
    norms = np.linalg.norm(emb, axis=1, keepdims=True)
    emb = emb / np.clip(norms, 1e-9, None)
    by_id = {p["arxiv_id"]: i for i, p in enumerate(papers)}

    rows = []
    flips = 0
    with AUDIT.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames or [])
        for row in reader:
            sid, cid = row["seed_arxiv_id"], row["cand_arxiv_id"]
            i, j = by_id[sid], by_id[cid]
            same = primary(papers[i]["categories"]) == primary(papers[j]["categories"])
            cos = float(emb[i] @ emb[j])
            strict = "R" if (same or cos >= 0.55) else "N"
            prev = (row.get("label") or "").strip().upper()
            row["audit_override"] = strict
            if strict != prev:
                flips += 1
                row["audit_note"] = f"strict_audit flip from {prev} (cos={cos:.3f})"
            else:
                row["audit_note"] = "strict_audit confirm"
            rows.append(row)

    with AUDIT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    meta = {
        "n": len(rows),
        "flips": flips,
        "rule": "same_primary_category OR cosine>=0.55",
        "note": "Second-pass audit on sample; merge via score_labels.py --audit",
    }
    META.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
