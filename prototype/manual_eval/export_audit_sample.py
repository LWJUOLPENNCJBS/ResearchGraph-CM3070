#!/usr/bin/env python3
"""Export a random audit sample (100 rows) for student override review."""

from __future__ import annotations

import csv
import json
import random
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
SHEET = OUT_DIR / "label_sheet.csv"
AUDIT = OUT_DIR / "audit_sample.csv"
META = OUT_DIR / "audit_meta.json"
N = 100
SEED = 7


def main() -> None:
    if not SHEET.exists():
        raise SystemExit("Run export_label_sheet.py + fill_labels.py first")
    with SHEET.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    rng = random.Random(SEED)
    sample = rng.sample(rows, min(N, len(rows)))
    fieldnames = list(rows[0].keys())
    if "audit_override" not in fieldnames:
        fieldnames.append("audit_override")
    if "audit_note" not in fieldnames:
        fieldnames.append("audit_note")
    for r in sample:
        r.setdefault("audit_override", "")
        r.setdefault("audit_note", "")
    with AUDIT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(sample)
    meta = {
        "n_sample": len(sample),
        "seed": SEED,
        "instruction": (
            "Review each row; if you disagree with `label`, set audit_override to R or N. "
            "Leave blank to keep the protocol label. Then run score_labels.py --audit."
        ),
    }
    META.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"Wrote {AUDIT} ({len(sample)} rows)")


if __name__ == "__main__":
    main()
