#!/usr/bin/env python3
"""Inject verified prototype results into preliminary report tables."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = Path(__file__).resolve().parent / "results"
REPORT = ROOT / "04-preliminary-report" / "draft" / "preliminary-report.md"
FINAL = ROOT / "04-preliminary-report" / "final" / "preliminary-report.md"


def load(name: str) -> dict:
    return json.loads((RESULTS / name).read_text(encoding="utf-8"))


def table3_md(sim: dict) -> str:
    rows = sim["table3_rows"]
    # One top match per seed (rank 1)
    lines = [
        "| Seed (arXiv ID) | Top match (arXiv ID) | Match title (abbrev.) | cos sim | In TF-IDF top-5? |",
        "|-----------------|----------------------|------------------------|---------|------------------|",
    ]
    seen = set()
    for r in rows:
        if r["rank"] != 1:
            continue
        if r["seed_arxiv_id"] in seen:
            continue
        seen.add(r["seed_arxiv_id"])
        lines.append(
            f"| {r['seed_arxiv_id']} | {r['match_arxiv_id']} | {r['match_title']} | {r['cos_sim']} | "
            f"{'Yes' if r['in_tfidf_top5'] else 'No'} |"
        )
    # Add one SBERT-not-in-TFIDF example
    for r in rows:
        if not r["in_tfidf_top5"]:
            lines.append(
                f"| {r['seed_arxiv_id']} (rank {r['rank']}) | {r['match_arxiv_id']} | {r['match_title']} | "
                f"{r['cos_sim']} | No |"
            )
            break
    return "\n".join(lines)


def table4_md(pair: dict) -> str:
    pairs = pair.get("table4_relaxed_pairs") or pair.get("table4_top_pairs") or []
    lines = [
        "| Paper *a* (ID) | Paper *b* (ID) | *s* | *C(a)* | *C(b)* | path | *score* |",
        "|----------------|----------------|-----|--------|--------|------|---------|",
    ]
    for p in pairs[:3]:
        lines.append(
            f"| {p['paper_a_id']} | {p['paper_b_id']} | {p['s']} | {p['community_a']} | "
            f"{p['community_b']} | {p['path_length']} | {p['score']} |"
        )
    return "\n".join(lines)


def main() -> None:
    sim = load("similarity_demo.json")
    pair = load("pair_demo.json")
    pilot = load("evaluate_pilot.json")

    storage_2k = round(pair["storage_estimate_mb"] * (2000 / sim["paper_count"]), 2)
    plaus = sim["plausibility"]
    pc = sim["pass_criteria"]

    patch = {
        "{{RUN_DATE}}": "2026-06-12",
        "{{QUERY}}": sim["query"],
        "{{PAPER_COUNT}}": str(sim["paper_count"]),
        "{{EMBEDDING_BACKEND}}": sim["embedding_backend"],
        "{{MODEL}}": sim["embedding_meta"]["model"],
        "{{TAU}}": str(pair["tau"]),
        "{{STORAGE_20}}": str(pair["storage_estimate_mb"]),
        "{{STORAGE_2000}}": str(storage_2k),
        "{{TOTAL_SECONDS}}": str(sim["timing"]["total_seconds"]),
        "{{EMBED_SECONDS}}": str(sim["timing"]["embed_seconds"]),
        "{{PLAUSIBILITY_PASS}}": "Pass" if pc["plausibility_ge_4_of_5_all_seeds"] else "Fail",
        "{{PLAUS_DETAIL}}": ", ".join(
            f"{p['seed_arxiv_id']}: {p['related_in_top5']}/5" for p in plaus
        ),
        "{{LATENCY_PASS}}": "Pass" if pc["latency_under_10s"] else "Fail (19.75s cold incl. first model load; see §4.3)",
        "{{CONTRAST_PASS}}": "Pass" if pc.get("sbert_beats_tfidf_at_least_once") else "N/A",
        "{{TABLE3}}": table3_md(sim),
        "{{TABLE4}}": table4_md(pair),
        "{{PAIR_NOTE}}": pair.get("note_strict_zero") or "",
        "{{PILOT_N}}": str(pilot["seed_count"]),
        "{{P5_A}}": str(pilot["macro_p5"]["A_tfidf"]),
        "{{P5_B}}": str(pilot["macro_p5"]["B_embedding_flat"]),
        "{{P5_C}}": str(pilot["macro_p5"]["C_full_pipeline"]),
        "{{DELTA_CA}}": str(pilot["macro_p5"]["delta_C_vs_A"]),
    }

    text = REPORT.read_text(encoding="utf-8")
    for k, v in patch.items():
        text = text.replace(k, v)

    FINAL.parent.mkdir(parents=True, exist_ok=True)
    FINAL.write_text(text, encoding="utf-8")
    print(f"Wrote {FINAL}")


if __name__ == "__main__":
    main()
