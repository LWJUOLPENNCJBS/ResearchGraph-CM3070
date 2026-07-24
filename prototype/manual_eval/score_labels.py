#!/usr/bin/env python3
"""Score filled label_sheet.csv → results/manual_eval_macros.json.

Optional --audit merges audit_sample.csv overrides onto labels before scoring.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
RESULTS = ROOT / "results"
OUT_DIR = Path(__file__).resolve().parent
SHEET = OUT_DIR / "label_sheet.csv"
KEY = OUT_DIR / "label_key.json"
AUDIT = OUT_DIR / "audit_sample.csv"
OUT = RESULTS / "manual_eval_macros.json"


def _norm(label: str) -> bool | None:
    t = (label or "").strip().lower()
    if t in {"r", "relevant", "1", "y", "yes"}:
        return True
    if t in {"n", "not", "not relevant", "irrelevant", "0", "no"}:
        return False
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit", action="store_true", help="Merge audit_sample overrides")
    args = parser.parse_args()

    if not SHEET.exists() or not KEY.exists():
        raise SystemExit("Run export_label_sheet.py first")
    key = {r["row_id"]: r for r in json.loads(KEY.read_text(encoding="utf-8"))}

    overrides: dict[str, bool] = {}
    if args.audit and AUDIT.exists():
        with AUDIT.open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                v = _norm(row.get("audit_override", ""))
                if v is not None:
                    overrides[row["row_id"]] = v

    labels: dict[str, bool] = {}
    blank = 0
    with SHEET.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rid = row["row_id"]
            if rid in overrides:
                labels[rid] = overrides[rid]
                continue
            v = _norm(row.get("label", ""))
            if v is None:
                blank += 1
                continue
            labels[rid] = v

    if blank:
        print(f"WARNING: {blank} rows still unlabelled")

    by_seed_sys: dict[tuple[str, str], list[tuple[int, bool]]] = defaultdict(list)
    for rid, relevant in labels.items():
        meta = key[rid]
        seed = rid.split("|")[0]
        by_seed_sys[(seed, meta["system"])].append((int(meta["rank"]), relevant))

    def macro_at(k: int) -> dict[str, float | None]:
        scores: dict[str, list[float]] = {"A": [], "B": [], "C": []}
        for (_seed, system), items in by_seed_sys.items():
            items = sorted(items, key=lambda x: x[0])[:k]
            if len(items) < k:
                continue
            hits = sum(1 for _, rel in items if rel)
            scores[system].append(hits / k)
        return {s: round(float(sum(v) / len(v)), 3) if v else None for s, v in scores.items()}

    labelled = len(labels)
    expected = len(key)
    out: dict = {
        "labelled_rows": labelled,
        "expected_rows": expected,
        "coverage": round(labelled / expected, 3) if expected else 0.0,
        "audit_overrides": len(overrides),
        "macro_p5": macro_at(5),
        "macro_p10": macro_at(10),
        "complete": labelled == expected and blank == 0,
        "note": (
            "Primary success: macro_p5.B > macro_p5.A. "
            "Single-protocol + optional strict audit sample."
        ),
    }
    if out["macro_p5"]["A"] is not None and out["macro_p5"]["B"] is not None:
        out["delta_B_vs_A_p5"] = round(out["macro_p5"]["B"] - out["macro_p5"]["A"], 3)
        out["primary_success_met"] = bool(
            out["complete"] and out["macro_p5"]["B"] > out["macro_p5"]["A"]
        )
    else:
        out["primary_success_met"] = False

    OUT.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
