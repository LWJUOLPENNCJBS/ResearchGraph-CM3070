# Adversarial review — Final project completeness (3-agent team)

**Date:** 2026-07-20  
**Method:** Parallel adversarial subagent team (3 roles) + parent synthesis  
**Agents:** [Examiner](62ae5e92-e1c1-4b4e-a6f2-07a042e38d74) · [Technical](d5489758-4111-48b6-90fb-3c35daabed88) · [Completeness](296a8f23-195a-4be3-9842-b1823abe8c8d)

---

## Executive verdict

| Round | Role | Verdict |
|-------|------|---------|
| 1 | Strict CM3070 examiner | **PASS_IF_FIXED** |
| 2 | Hostile metrics / reproducibility | **FAIL** (fixable → PASS_IF_FIXED) |
| 3 | Completeness / timeline | **AT_RISK** (~**32%** Final-ready now) |

**Overall (parent synthesis): AT_RISK + PASS_IF_FIXED for Final — not “done.”**  
Admin/checklists look early; Final package and metric honesty are the real blockers. Draft + Iter 1–3 are scaffolding, not the 81.3% artefact.

---

## Cross-cutting CRITICAL (all rounds agree)

1. **Final package empty:** no Final PDF/MD body, no MP4, no public repo (no remote). Due **28 Sep 2026**.
2. **Self-declared success criterion unmet:** macro P@5 on **manual** n=50 labels still missing; only auto category-oracle.
3. **Metrics / provenance integrity failure:** Draft cites threshold C=0.576 + “strict=0” while live `prototype/results/` are `mutual_knn` (C=0.556, strict=85); §5.2 cites wrong path for n=25.
4. **Preliminary grade still `--`:** 12.5% unresolved — chase Coursera now.
5. **Exam 15 Sep** sits before Final; `07-exam-002` empty → schedule risk.

---

## Round 1 — Examiner (PASS_IF_FIXED)

**Must fix:** public repo + MP4 + PDF; manual eval or formal rewrite of success criterion; pin every Final number to frozen JSON + `graph_mode`; rewrite objectives to match n=50 / CLI+API (not 2000 / React); resolve Preliminary.

**Pass-band already:** honest CLI-first story; A/B/C + frozen n25; Iter 2/3 artefacts; threats language; Draft word budget reusable.

---

## Round 2 — Technical integrity (FAIL)

**Headline:** not fabricated numbers — **mode cherry-pick**.

| Claim | Reality | Match |
|-------|---------|-------|
| n25 A/B/C 0.384/0.400/0.392 | `iteration1_n25/evaluate_pilot.json` | YES |
| cited from `results/evaluate_pilot.json` | live = n50 knn C=0.556 | **NO** |
| n50 C=0.576 / C>B | threshold only in `iteration2_compare.json` | PARTIAL |
| live evaluate_pilot | 0.524/0.564/**0.556** knn | Report **NO** |
| strict=0 at n≤50 | knn strict=**85** | **NO** |
| N2 “not measured” | `latency_n2.json` p95≈15.6 ms (TestClient, cached) | STALE / overclaim risk |
| N1 0.89s / 9.45s | freeze similarity_demo | YES |

**Extra defects:** strict count includes `no_path` (~46/85) vs design “finite path”; ablation always threshold; `run_all`/Appendix default ≠ knn; tests don’t pin report claims; VERIFICATION.md stale.

**Reproducibility: 4/10** — code runnable; claimed story not single-path.

---

## Round 3 — Completeness (AT_RISK, ~32%)

**Done:** Topics/Draft submitted; Iter 1–3 code; Final *plans* only.  
**Must-have missing:** Final body, MP4, public repo, manual labels, Preliminary resolve, Exam prep.  
**Cut:** F7 React/D3, F8 Postgres, 2k corpus chase.

**6-week MVP:** repo → manual n50 → Final Ch.1–6 → Exam week → MP4 + upload.

---

## Priority fix order (now → Final)

1. **Pick one canonical `graph_mode` for Final** (recommend: report *both* via `iteration2_compare.json`; declare live default; never claim “strict=0” as universal).
2. **Rewrite Draft→Final Ch.5** with pinned paths; fix §5.2 to `iteration1_n25/`; document N2 as cached TestClient.
3. **Start public git remote** + freeze `results/` folders.
4. **Manual n=50 labels** (or demote criterion in Ch.1 before claiming Met).
5. **Coursera:** why Preliminary `--`.
6. **Final PDF** from Draft + Iter 2/3 + manual results.
7. **Spoken MP4** last week; Exam prep before 15 Sep.
8. **Do not** start F7/F8 until 1–7 gated.

---

## Teams note

This run used a **3-subagent adversarial team** in parallel (examiner / technical / completeness). Formal Cursor **Agent Teams** (multi-agent room UI) is a product feature the user can open separately if they want a live multi-agent workspace; subagent team already completed the three-round review.

---

## Remediation progress (2026-07-20 → 2026-07-25)

| Finding | Status |
|---------|--------|
| Public repo | **Done** — https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070 |
| Mode cherry-pick / dual truth | **Done** — `compare_modes.py`, `METRICS_PIN.md`, `run_all` default `mutual_knn`, ablation respects mode |
| Strict definition | **Done** — union vs design counts in `pair_demo` / compare JSON |
| Draft wrong paths / N2 stale | **Done** — `DRAFT_ERRATA.md` + VERIFICATION + Final pins |
| Manual labels | **Done (elevated)** — n=200 protocol + 100-row audit; primary B>A met (`manual_eval_macros.json`) |
| Final PDF | **Done locally** — `06-final-report/final/final-report.pdf` (+ pack); Coursera upload pending |
| Interactive F7 | **Done (elevated)** — D3 `/dashboard` (Postgres/React SPA still cut) |
| Exam prep stub | **Done** — `07-exam-002/PREP.md` |
| Spoken MP4 | **Not done** — student records from `VIDEO_SCRIPT.md` |
| Preliminary `--` | **Chased** — Tutor Group 21 forum 2026-07-25; grade still `--` / Results pending |

**Parent re-verdict (2026-07-25):** adversarial *technical* defects are remediated; remaining blockers are **spoken MP4 + Coursera Final upload** (+ staff marking of Preliminary).
