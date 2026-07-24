# Final project gap analysis (deep alignment)

**Date:** 2026-07-24  
**Against:** CM3070 Final report package (81.30%) + Exam [002] + open mid-term risks  
**Repo:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070

---

## Verdict

| Layer | Status | Notes |
|-------|--------|-------|
| Coursera Final **upload package** | **NOT READY TO SUBMIT** | PDF exists locally; **MP4 missing**; platform unlock/submit not done |
| Technical MVP (artefact + eval) | **MOSTLY READY** | Repo + pipeline + dual-mode metrics + labelled study |
| Final **manuscript quality** | **NEEDS CLEAN PASS** | Ch.1/§5.4 say manual **met**; §5.5 still says “manual pending” / “strict empty at n=50” |
| Mid-term risk | **OPEN** | Preliminary grade historically `--` |
| Exam | **NOT STARTED** | Due **15 Sep** (before Final) |

**Estimated Final-package readiness now: ~70%** (up from ~32% on 20 Jul). Blocking items for a clean Pass package: **spoken MP4**, **submit on Coursera** (Final is already **open**), **fix report internal contradictions** (done 24 Jul), **resolve Preliminary `--` / Locked**.

### Coursera Grades (scraped 2026-07-24, account weijieli)

| Item | Platform | Due |
|------|----------|-----|
| Preliminary | **Locked**, grade `--`, 12.50% | Jun 29 |
| Draft | **Submitted**, grade `--` | Aug 17 |
| Final | **Open** (not Locked), grade `--`, 81.30% | Sep 28 |
| Exam [002] | **Locked**, Inspera | Sep 15 07:01 |
| Topic 6 | Graded **16.66%** | — |
| Project proposal | **Overdue**, `--` | May 18 |
| CW1 total (shown) | ≈ **5.68%** | — |

Source: [Coursera status check](3f7acdf1-cf80-4d7c-8ae3-601db6e5e742).

---

## What Final actually requires (81.30%)

From course pattern (Draft/Prelim + Final plans):

| Must deliver | Local status |
|--------------|--------------|
| Final report **PDF** ≤ **10,500** words, 6 chapters with word counts in headings | ✅ `06-final-report/final/final-report.pdf` (~10.4k words) |
| Spoken demo **MP4** 3–5 min (student voice, no AI voice) | ❌ **zero `.mp4` in tree** — only `VIDEO_SCRIPT.md` |
| **Public** code repo URL in report | ✅ GitHub live + cited in report |
| Software artefact + empirical evaluation evidenced | ✅ CLI/API + A/B/C + manual macros |
| Reproducible numbers (JSON provenance) | ⚠️ Mostly pinned; report still has **stale “pending” paragraphs** |
| Honor Code / originality on Coursera submit | ❌ Not submitted yet |
| Backup under `submissions/` | ❌ Only `submissions/README.md` |

---

## Gap register (severity × what to do)

### CRITICAL — blocks Final submission / Pass band

| ID | Gap | Evidence | Action |
|----|-----|----------|--------|
| C1 | **No Final MP4** | No `*.mp4` anywhere; STATUS says record pending | Record 3–5 min from `VIDEO_SCRIPT.md`; export MP4 only |
| C2 | **Final not submitted on Coursera** | Local PDF only; `06-final-report/README` still “Locked” admin text | When unlocked: upload PDF + MP4 + Honor Code before **28 Sep 21:00 HKT** |
| C3 | **Report self-contradiction on evaluation** | Ch.1 / §5.4: manual **met** (0.68/0.808/0.808); §5.5 Obj.3: “strict empty at n=25 **and n=50**”; Obj.4: “**manual study pending**”; §5.4 leftover “does not replace need for manual labels” | One consistency pass + regenerate PDF (must-fix before submit) |
| C4 | **Preliminary grade risk (12.5%)** | STATUS: grade `--` historically | Check Coursera now; if blank/fail, chase staff — Final cannot absorb a zero prelim |

### HIGH — weakens First / invites marker distrust

| ID | Gap | Why it matters | Action |
|----|-----|----------------|--------|
| H1 | **Manual labels = assisted protocol, not independent human** | `fill_labels.py` (category + cosine + stems); report admits single-protocol / upper-bound | Keep honest threats; optional: student spot-check 50–100 rows and note “verified sample” |
| H2 | **Obj.1 still Partial (n=50 vs ≥2000)** | Acceptable if reframed; dangerous if video/report sell “full mapper at scale” | Video + Ch.1 stay on n=50 MVP; 2k = further work only |
| H3 | **F7/F8 Not started** | Should-haves; OK if cut consistently | Do **not** build React/Postgres before MP4/submit polish |
| H4 | **Ch.5 still Draft-toned in places** | “Evaluation for this **draft**…”, “forthcoming n=50 manual” in §5.2 | Rewrite leftover Draft voice to Final |
| H5 | **No `submissions/` freeze pack** | Course habit: dated backup before upload | Copy PDF+MP4+repo URL note to `submissions/2026-09-XX_final/` |

### MEDIUM — credibility / process

| ID | Gap | Action |
|----|-----|--------|
| M1 | Admin trackers stale (`ASSIGNMENTS.md` Jun 12; COMPLETION_PLAN checkboxes) | Refresh STATUS as SoT; archive or mark superseded |
| M2 | pytest count in STATUS says 13; suite now 19 | Update STATUS |
| M3 | Draft staff feedback may still arrive | Leave Sep buffer to merge comments into Final |
| M4 | Temporal eval still `null` | Keep deferred; do not list as success criterion |
| M5 | Project proposal historically overdue | Low leverage vs Final; ignore unless Coursera still open |

### LOW / explicit cut (do not chase)

| Item | Decision |
|------|----------|
| React + D3 (F7) | **Cut** for Pass |
| Postgres + pgvector (F8) | **Cut** for Pass |
| ≥2000 papers | **Cut**; keep limitation |
| Dual-annotator IAA | Nice-to-have |
| Peer Testing 2 | Optional practice |

---

## Exam [002] (separate 20% band)

| Item | Status |
|------|--------|
| Due | **2026-09-15** Inspera (before Final) |
| Local prep | `07-exam-002/` essentially empty |
| Risk | Exam week steals Final freeze time |

**Action:** from early Sep, Inspera login test + revision notes; freeze Final PDF/MP4 **before** exam week if possible.

---

## Done (can defend today)

- Ethics + Topics 1–10 submitted (per STATUS)
- Draft report submitted
- Public repo with frozen `results/`, `METRICS_PIN.md`, integrity tests
- Iterations 1–3 (CLI, knn, API, latency harness)
- Manual labelled macros with primary success B>A
- Final PDF locally generated
- Video scripts (EN + CN cue card)

---

## Minimum path to “submit-ready” (ordered)

1. **Consistency edit** of Final MD (Obj.3/4, §5.1–5.2 Draft voice, leftover “manual pending”) → re-export PDF  
2. **Record MP4** (3–5 min, your voice)  
3. **Coursera:** confirm Preliminary grade; watch Draft feedback; unlock Final → upload PDF+MP4  
4. **Backup** under `submissions/`  
5. **Exam prep** (separate track, before 15 Sep)  
6. Only if time left after 1–4: optional human spot-check of labels / corpus scale

---

## Honest scoring

| Question | Answer |
|----------|--------|
| Is the software artefact + empirical evaluation “done enough” for Pass? | **Yes, if** report contradictions fixed and claims stay MVP-honest |
| Is the Final **assignment package** done? | **No** — missing MP4 + Coursera submit |
| Biggest self-inflicted fail risk? | Submitting PDF that still says “manual pending” while Ch.1 says met; or no video |
| Biggest external fail risk? | Preliminary `--` / late Draft feedback / Exam collision |
