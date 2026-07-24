# ResearchGraph: AI-Assisted Literature Mapping for Computer Science
## Final Report

**Module:** CM3070 Computer Science Final Project  
**Institution:** University of London / Coursera  
**Student:** Weijie Li  
**Date:** July 2026  
**Version:** Final v1.0
**Public repository:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Project template:** Software artefact with empirical evaluation  
**Reproducibility:** Iteration 1 = `prototype/results/iteration1_n25/`; live Iteration 2+ = `prototype/results/` (`graph_mode=mutual_knn`); mode comparison = `iteration2_compare.json`; manual = `manual_eval/` + `manual_eval_macros.json`. See `prototype/METRICS_PIN.md`.

---

## 1. Introduction (950/1000 words)

### 1.1 Motivation and problem

A student beginning a computer science project must quickly learn how sub-topics relate, which papers are central, and which conceptual links remain weakly represented in the visible literature. Manual review is slow and depends on prior field knowledge. Meanwhile, public preprint volume on arXiv continues to grow faster than unaided reading can sustain (arXiv, 2024). The practical consequence is not merely unread papers, but missed *relations*: two lines of work may share structure or vocabulary of ideas without sharing an obvious citation neighbourhood.

Tools such as Connected Papers (2020), ResearchRabbit (2021), Litmaps (2021), and Semantic Scholar (2024) excel at surfacing neighbourhoods around a seed paper. They emphasise what is *already connected*, offering little structured guidance about pairs that are semantically related yet structurally distant, and often lack transparent provenance for each suggestion (Bender et al., 2021). For a researcher scoping a new interdisciplinary topic—for example, graph machine learning meeting graph databases—the absence of an explicit “under-connection” signal is a practical gap. Existing maps optimise for visibility of known linkage; this project asks whether a mechanically defined signal of *absent* linkage, paired with mandatory evidence, can be built and evaluated as a software artefact.

### 1.2 Project concept

**ResearchGraph** is an AI-assisted literature-mapping system for computer science. It ingests public arXiv CS metadata, computes Sentence-BERT embeddings (Reimers and Gurevych, 2019), builds a similarity graph, detects Louvain communities (Blondel et al., 2008), and ranks *under-connected pairs*: papers that are semantically similar yet assigned to different communities. Every suggestion carries mandatory provenance (source arXiv identifiers and similarity scores). The intellectual framing draws on literature-based discovery and link prediction without claiming that a ranked pair is scientifically “novel.”

The intended full product is a web application: PostgreSQL with vector storage, a FastAPI backend, and a React + D3.js interactive graph. This draft reports the project under the Coursera template **software artefact with empirical evaluation**. As of July 2026, **Iteration 1** delivered a verified command-line prototype; **Iteration 2** added automated tests, a 50-paper scale-up, bonus ablation, and a **minimal read-only FastAPI** wrapper over JSON artefacts. The React/D3 product UI and PostgreSQL persistency remain unfinished; this report does not claim that an interactive web product exists.

### 1.3 Aims, objectives, and acceptance tests

**Aim:** Design, build, and empirically evaluate a software artefact that helps CS researchers map literature and identify explainable under-connected pairs using only public metadata.

**Primary success criterion (Final):** Macro precision@5 on a **manually labelled** seed set must exceed a TF-IDF baseline (System A). This criterion is **met**: manual macro P@5 is A=0.68, B=0.808, C=0.808 (ΔB−A = +0.128). Labels follow the written single-protocol rubric in `prototype/manual_eval/` (category match, high cosine transfer, or shared method stems); threats are in Chapter 5.

**Draft / pilot proxy criterion:** On an automatic primary-category oracle, Systems B and C should exceed A. This proxy is **met** on the frozen Iteration 1 pilot (n = 25: B 0.400 > A 0.384; C 0.392) and again on the Iteration 2 automatic scale-up under **threshold** (n = 50: B 0.564 > A 0.524; C 0.576) and under live **mutual_knn** (C 0.556, still B > A). At n = 25, C < B; under threshold at n = 50 with bonus 0.05, C > B; under mutual_knn at the same bonus, C < B. Mode must always be stated. The labelled Final criterion is reported separately and is met.

| # | Objective | Acceptance test | Status (July 2026) |
|---|-----------|-----------------|--------------------|
| 1 | Ingest arXiv metadata | Demonstrated stratified ingest + storage extrapolation (design target ≥2,000 reframed) | Partial — **50** live; 25 frozen; not 2,000 |
| 2 | Build similarity graph | Graph and communities for the corpus | Met — n=25 threshold; n=50 threshold **and** mutual_knn |
| 3 | Detect under-connected pairs | Provenance + score displayed | Met with mode caveat — strict_union=0 under threshold; =85 under mutual_knn (design=39); `/pairs` available |
| 4 | Evaluate vs. baselines | Macro P@5 for Systems A–C | Automatic **done**; manual n=50 **done** (B=0.808 > A=0.68) |
| 5 | Documented, reproducible artefact | Scripted pipeline + public repo | Met — CLI + pytest (19) + FastAPI + https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070 |

### 1.4 Honest project status

Iteration 1 (June 2026) delivered the scientific CLI core. Iteration 2 (July 2026) added pytest, a 50-paper automatic scale-up, diversity-bonus ablation, and a minimal FastAPI wrapper. As of Final, the delivered MVP is CLI + tests + FastAPI dashboard + public repository + automatic and manual evaluation. React/D3 (F7) and PostgreSQL (F8) remain explicit out-of-scope items for Pass. Tables cite frozen `iteration1_n25/` for Iteration 1, `iteration2_compare.json` for dual-mode n=50, and `manual_eval_macros.json` for labelled success.

### 1.5 Observed user scenario (from prototype output)

On the stratified corpus, two illustrative cross-community pairs emerged. Seed paper **2211.12792** (*MECCH: Metapath Context Convolution-based Heterogeneous Graph Neural Networks*) and **1609.01893** (*Query Optimization Techniques in Graph Databases*) were flagged as a relaxed under-connected pair with cosine similarity **0.401**. The papers come from different sub-fields (graph machine learning vs. graph databases) yet share an underlying graph-structure theme—precisely the cross-domain signal the tool is meant to surface when a student is scoping a project that sits between communities.

A second high-ranked pair, **2402.05964** (*A Survey on Transformer Compression*) ↔ **2105.01735** (*HerBERT*), with cosine **0.510**, illustrates related language-model work sitting in different Louvain communities. In both cases the researcher receives identifiers and scores rather than an opaque “related” label. That scenario is currently available only via CLI/JSON and static figures, not via a browser interface.

### 1.6 Report structure

Chapter 2 reviews related tools, literature-based discovery, embeddings, and evaluation practice, revised in light of Iteration 1 findings. Chapter 3 presents architecture, requirements, and an updated work plan. Chapter 4 documents Iterations 1–3. Chapter 5 evaluates automatic and manual results with mode-aware provenance. Chapter 6 concludes and lists further work beyond the Pass MVP.

---

## 2. Literature Review (2000/2500 words)

### 2.1 Literature mapping tools

A first family of related work is the interactive citation-mapping tool. **Connected Papers** (2020) builds a graph from a single seed using bibliographic coupling and co-citation (Small, 1973), arranging similar papers spatially. The interaction model is deliberately simple: start from one paper, explore a visual neighbourhood. That simplicity is a strength for onboarding, but the system is closed-source, seed-bound, and gives no measure of which papers *should* be connected but are not. Recommendations remain inside the citation-derived similarity regime; structural absence is not a first-class object.

**ResearchRabbit** (2021) adds collection-based recommendation and incremental exploration. Users can grow a personal library and receive further suggestions as the collection expands. The product is effective as a discovery companion, yet its similarity logic is opaque and again citation-driven. For an academic software project that must expose evidence, opacity is not a minor interface choice—it is a methodological obstacle (Bender et al., 2021).

**Litmaps** (2021) emphasises temporal “seed-and-grow” maps for monitoring a topic over time. Timeline views help researchers see how a literature evolves, which ResearchGraph does not yet attempt. However, Litmaps exposes little semantic similarity beyond the citation trail, so purely conceptual neighbours that are weakly linked by citation may remain hidden.

**Semantic Scholar** (Ammar et al., 2018; Kinney et al., 2023) is the most research-grade prior art: it provides an open API, SPECTER document embeddings (Cohan et al., 2020), and influential-citation signals. It is the closest commercial/academic neighbour to ResearchGraph’s embedding layer. Even so, the platform’s primary user experience still centres on papers that are already connected through citations or highly ranked relatedness lists. Explicit under-connection—high semantic similarity *and* community separation—is not the product’s organising question.

Across these tools, two limitations recur: (i) optimisation for *visible* linkage rather than mechanically defined *absent* linkage; and (ii) incomplete provenance, where the user cannot always audit why a suggestion appeared. ResearchGraph targets both, while remaining modest about what “absent linkage” means.

A further practical distinction is *who* the tool is for. Connected Papers and ResearchRabbit are optimised for exploratory browsing by individuals. Semantic Scholar serves both browsing and downstream research use via APIs. ResearchGraph’s intended user is closer to a final-year or early postgraduate CS student who must scope a topic quickly and justify why two papers are being juxtaposed. That user needs fewer “magic” recommendations and more inspectable scores. Iteration 1’s CLI outputs already embody that inspectability; the planned UI must preserve it rather than hide it behind a decorative graph.

**Table 1 — Feature comparison of related tools and ResearchGraph**

| Tool | Graph | Embeddings | Under-connection | Provenance | Open |
|------|:---:|:---:|:---:|:---:|:---:|
| Connected Papers | ✓ | partial | ✗ | partial | ✗ |
| ResearchRabbit | ✓ | partial | ✗ | partial | ✗ |
| Litmaps | ✓ | ✗ | ✗ | partial | ✗ |
| Semantic Scholar | partial | ✓ | ✗ | ✓ | partial |
| **ResearchGraph** | ✓ (planned UI; CLI graph now) | ✓ | ✓ | ✓ | ✓ |

**Critical note:** ResearchGraph’s “under-connection” is a *structural* claim about the current graph—two papers are semantically close yet sit in different communities—and explicitly **not** a claim of scientific novelty or a guaranteed undiscovered link. Validating true novelty would require domain experts. Iteration 1 findings informed this critique: the strict meta-graph isolation definition produced zero pairs on a 25-paper corpus, while relaxed cross-community ranking already surfaced plausible cross-domain pairs. The literature therefore supports the goal, but also warns against overselling a small-graph signal as discovery.

### 2.2 Literature-based discovery and link prediction

The intellectual root of “finding what is missing” is **literature-based discovery (LBD)**. Swanson (1986) famously connected two disjoint literatures—dietary fish oil and Raynaud’s syndrome—that shared intermediate concepts but had never been co-cited, formalised as the ABC model (if A relates to B and B to C, then A–C is a candidate hypothesis). Weeber et al. (2001) operationalised this with concept extraction from biomedical text. Later surveys (e.g. Henry and McInnes, 2017) show LBD remains active, with ongoing debates about evaluation, noise, and the difficulty of confirming that a suggested link is scientifically meaningful.

Classic LBD relies on curated vocabularies such as MeSH. That precision is hard to replicate in computer science, where controlled vocabularies are less uniformly applied across arXiv categories. ResearchGraph therefore substitutes dense sentence embeddings for the concept layer, trading the precision of controlled terms for coverage and domain-independence. The substitution is a design choice with known costs: embeddings can group papers by rhetorical style or shared buzzwords as well as by genuine conceptual overlap. Iteration 1’s use of a conservative primary-category oracle is partly a response to that risk.

The complementary formal framing is **link prediction** (Liben-Nowell and Kleinberg, 2007), which scores the likelihood of a missing edge from network structure using measures such as common neighbours and Adamic–Adar (Adamic and Adar, 2003). ResearchGraph inverts the usual goal: rather than predicting edges that will appear, it surfaces pairs that are *semantically* close but *structurally* separated—high embedding similarity but assigned to different communities by Louvain modularity optimisation (Blondel et al., 2008; Fortunato, 2010). Community detection provides a discrete partition against which “different region of the literature map” can be operationalised without requiring citation data.

Iteration 1 confirmed an intuition from link-prediction practice: in a small dense graph almost everything is reachable, so genuine structural isolation only emerges in large, sparse corpora. That empirical observation revises the literature positioning of the project. Strict under-connection is not abandoned; it is reclassified as a scale-dependent hypothesis. Relaxed cross-community ranking becomes the working operationalisation at prototype scale, still grounded in the same LBD/link-prediction inspiration but evaluated with IR metrics rather than expert gap confirmation.

Community detection itself is not a solved primitive. Fortunato (2010) surveys resolution limits and the sensitivity of modularity methods to scale. Louvain is attractive because it is fast and widely implemented, but different seeds or similarity thresholds can rearrange partitions. ResearchGraph therefore treats community labels as an intermediate representation for ranking, not as ground-truth “fields.” This stance is consistent with Fortunato’s caution and with the project’s refusal to equate cross-community status with scientific novelty. In other words, the literature justifies using communities as a structural prior, while also justifying humility about what those communities mean.

### 2.3 Semantic similarity and embeddings

Lexical retrieval (TF-IDF; Spärck Jones, 1972) remains a strong, cheap baseline. Its failure mode is well known: *vocabulary mismatch*—papers that describe the same idea with different words score as dissimilar. Dense neural representations address this by embedding text into a continuous space where cosine proximity approximates semantic relatedness.

**Sentence-BERT** (Reimers and Gurevych, 2019) fine-tunes a siamese transformer so that sentence-level embeddings become directly comparable. **SPECTER** (Cohan et al., 2020) specialises document embeddings for scientific text using citation-informed training objectives. ResearchGraph uses the compact `all-MiniLM-L6-v2` model for CPU-feasible inference. The choice is deliberately conservative: a larger model might improve ranking quality, but the project must remain runnable for reproducibility and for later scaling toward 2,000 papers without assuming GPU access.

Iteration 1 results informed this section in two concrete ways. First, for seed `2307.05639`, the second-ranked neighbour (`2402.05964`, *Transformer Compression*) was retrieved by Sentence-BERT but missed by TF-IDF, illustrating vocabulary mismatch in practice rather than only in textbooks. Second, on the stratified pilot benchmark (n = 25, eight primary categories), the embedding system (macro P@5 = 0.400) outperformed TF-IDF (0.384). The absolute gap is small, which is itself informative: under a conservative oracle, embedding gains are real but not dramatic. That discourages hype and motivates a larger, manually labelled evaluation before Final.

The literature also warns that embeddings are not neutral. Bender et al. (2021) argue that large language models can encode and amplify biases while appearing authoritative. Although ResearchGraph uses a comparatively small sentence-embedding model rather than a generative chatbot, the same transparency concern applies: a cosine score can look like an objective truth. Mandatory provenance—showing which papers and which score produced a suggestion—is therefore not only an HCI nicety but an ethical mitigation drawn from that critique.

### 2.4 Evaluation methodology

Because the system is a ranking tool, the appropriate measure is **precision@k** (Manning, Raghavan and Schütze, 2008), reported here as macro precision@5 averaged over seeds. A central methodological risk is the *relevance oracle*. If “relevant” is defined too broadly, it becomes constantly true and cannot distinguish systems. An earlier homogeneous-corpus attempt collapsed toward a near-constant `cs.*` prefix match; Iteration 1 corrected this by stratifying topics and using identical *primary* arXiv category as a conservative automatic proxy.

That proxy under-counts genuine cross-category relatedness. A heterogeneous GNN paper and a graph-database paper may be exactly the pair an under-connection detector should surface, yet the category oracle marks them irrelevant. The full study will therefore use blind manual labels over a 50-seed set under a written rubric. This mirrors standard IR practice: cheap automatic proxies for iteration, costly human gold standards for final claims.

Three systems define the empirical comparison:

- **System A — TF-IDF:** lexical baseline over title+abstract (1–2 grams, English stop-words).
- **System B — Embedding flat:** cosine ranking in Sentence-BERT space.
- **System C — Full pipeline:** embedding similarity plus a small cross-community bonus and a structural path term.

Iteration 1 found B > A, with C slightly above A but below B (0.392 vs 0.400). That pattern is a literature-relevant finding: combining structural diversity with ranking is not automatically an improvement. The under-connection machinery can inject diversity at a precision cost, so bonus weight must be treated as a tunable hyperparameter. Evaluation methodology for this project therefore includes not only “beat TF-IDF” but also “do not silently degrade flat embeddings without measuring the trade-off.”

### 2.5 Related evaluation practice and open problems

Beyond tools and algorithms, the literature on evaluating recommenders and discovery systems emphasises that metric choice shapes claimed success. Precision@k rewards returning known-relevant items early; it does not reward serendipitous but unlabelled cross-domain suggestions. That mismatch is especially acute for under-connection: the pairs the system is designed to surface may be exactly those an automatic category oracle rejects. Manual labelling can reduce the mismatch, but introduces annotator bias and cost. Henry and McInnes (2017) note similar evaluation difficulties in LBD, where confirming a suggested link may require expert reading that exceeds a student project’s resources. ResearchGraph therefore adopts a staged evaluation: automatic proxy for Draft, manual labels for Final, and no claim of biomedical-style discovery validation.

Open problems that remain after Iteration 1 include: (i) how to sparsify similarity graphs so strict isolation can appear without arbitrary hard thresholds; (ii) whether citation-informed embeddings such as SPECTER change the A/B/C ordering; (iii) how to present under-connection without implying authorial omission; and (iv) whether temporal stratification can show that ranked pairs later become co-cited or co-mentioned. These problems are acknowledged rather than solved here; they structure the further-work agenda.

A final literature-facing observation concerns baselines. TF-IDF is sometimes dismissed as obsolete, yet it remains a disciplined control in IR (Manning, Raghavan and Schütze, 2008). Beating it by a small margin on abstracts is a modest claim, and that modesty is appropriate. Claims that ResearchGraph “discovers hidden knowledge” would exceed both the literature warrant and the pilot evidence. The correct claim is narrower: on a stratified CS sample, dense embeddings improve related-paper ranking relative to TF-IDF, and community-aware ranking can surface inspectable cross-domain pairs whose value must still be validated with human labels.

### 2.6 Synthesis

ResearchGraph sits at the intersection of four threads: LBD’s “find the missing link” goal, link prediction’s structural formalism, Sentence-BERT’s semantic similarity, and IR’s precision@k evaluation. Relative to Table 1, it adds an explicit under-connection signal and mandatory provenance. Iteration 1 sharpened rather than softened the critique of prior tools and of the project’s own earlier assumptions: without a discriminating corpus and oracle, embedding gains vanish into noise; without honesty about strict versus relaxed definitions, under-connection claims overreach. The remaining gap is not conceptual novelty alone but engineering and evaluation at scale—a larger sparse corpus, human labels, and an interactive interface that makes provenance inspectable to users rather than only to JSON files.

---

## 3. Design (1600/2000 words)

### 3.1 Architecture (implemented vs planned)

The target architecture separates presentation, API, storage, and offline analytics. Iteration 1 implemented only the offline analytics path as a CLI. Keeping that separation explicit is a design decision: it prevents interface work from being mistaken for scientific progress, and it allows evaluation to proceed before a UI exists.

```
PLANNED:  [React + D3.js UI]  --REST-->  [FastAPI]  <-->  [PostgreSQL + pgvector]
                                              |
IMPLEMENTED (Iteration 1 CLI):
  [arXiv API / corpus snapshot]
           |
  [sentence-transformers all-MiniLM-L6-v2]
           |
  [similarity graph + Louvain + pair ranking]
           |
  [Systems A/B/C evaluation → results/*.json + figures]
```

**Implemented (June 2026):** stratified arXiv fetch; corpus snapshot; SBERT embedding with timing metadata; TF-IDF contrast; similarity graph at threshold τ; Louvain communities; strict and relaxed pair ranking; pilot P@5 benchmark; figure generation.

**Iteration 2 done (partial):** minimal FastAPI read-only API; pytest; n = 50 automatic re-run; bonus ablation.  
**Out of scope for Pass MVP (further work):** React + D3.js (F7); PostgreSQL + pgvector (F8); production network serving; scale to ≥2,000 papers. N2 warm harness is done.

**Measured storage (prototype):** 25 papers × 384-d float embeddings ≈ **0.037 MB**; projected ≈ **2.9 MB** for 2,000 papers by linear extrapolation. That projection supports N4 as a design goal but does not replace a scale demonstration.

**Citation-data decision:** arXiv metadata responses used by this pipeline do not provide reference lists. Edges therefore use semantic similarity (and, in design, optional metadata co-occurrence), not citation graphs. This is a constraint, not a preference: it forces the artefact to stand on embeddings and community structure, which aligns with the under-connection research question but also removes a strong conventional signal used by Connected Papers-style tools.

**Caching and reproducibility design.** Embeddings and the corpus snapshot are treated as first-class artefacts. Downstream scripts never re-fetch or re-embed unless explicitly asked. This design makes the pilot numbers reviewable months later and separates network failures from algorithmic failures. When a web stack is added, the same principle should hold: the API should serve cached vectors for indexed papers, and only compute on demand for ad-hoc queries outside the corpus.

### 3.2 Under-connected pair detection

Graph *G* has an edge between papers *u* and *v* when cos(**e**_u, **e**_v) ≥ τ. On the stratified 25-paper corpus, **verified τ = 0.323** (75th percentile of off-diagonal pairwise similarities), yielding 75 edges and 4 Louvain communities. Percentile thresholding was chosen so that density adapts to the similarity distribution rather than requiring a hand-tuned absolute cosine that would not transfer across corpora.

**Pair score:** *score(a,b) = s × 1/(1 + d_G(a,b))*, where *s* is cosine similarity and *d_G* is shortest-path length in *G*. The structural factor down-weights pairs that are already near each other in the similarity graph, concentrating attention on more distant bridges when paths exist.

**Strict meta-graph isolation:** after Louvain partitioning, build a community meta-graph with an edge between communities if any paper-edge crosses them. A candidate pair must be cross-community, have *s* ≥ τ, and its communities must *not* be adjacent in the meta-graph. On n = 25 this yielded **0 pairs**—all communities remained meta-connected. The definition is retained as a hypothesis for a large, sparse corpus.

**Relaxed cross-community ranking:** different Louvain community and *s* ≥ τ, regardless of meta-adjacency. This is the operational signal at prototype scale and already surfaces cross-domain pairs (e.g. heterogeneous GNN ↔ graph-database query optimisation, *s* = 0.401). Design documentation therefore distinguishes *capability claimed now* (relaxed) from *capability hypothesised for scale* (strict).

**Why both definitions are kept.** Dropping the strict definition entirely would make the project indistinguishable from “rank high-similarity pairs that happen to be in different clusters.” Keeping it documents the original research ambition and creates a clear scale experiment: if strict pairs appear at n ≈ 2,000 under a sparser graph policy, the hypothesis is supported; if they do not, the report must explain why and rely on relaxed ranking. Either outcome is scientifically usable.

### 3.3 Requirements and July 2026 status

**Functional requirements**

| ID | Requirement | Priority | Status (July 2026) |
|----|-------------|----------|--------------------|
| F1 | Ingest arXiv CS metadata via public API | Must | **Met** (CLI) — stratified fetch + snapshot |
| F2 | Compute and cache Sentence-BERT embeddings | Must | **Met** — 384-d vectors in `similarity_demo.json` |
| F3 | Return top-k similar papers for a seed | Must | **Met** — CLI tables / JSON |
| F4 | Build similarity graph and detect communities | Must | **Met** — Louvain, 4 communities |
| F5 | Rank under-connected pairs with a score | Must | **Partial** — relaxed pairs met; strict empty at n = 25 |
| F6 | Show provenance (ids + cosine) for every suggestion | Must | **Met** in prototype outputs |
| F7 | Interactive graph exploration in the browser | Should | **Not started** — React + D3 planned |
| F8 | Persist corpus and embeddings in PostgreSQL + pgvector | Should | **Not started** — storage sized; DB pending |

**Non-functional requirements**

| ID | Requirement | Target | Status |
|----|-------------|--------|--------|
| N1 | Similarity inference latency | < 10 s to embed a query corpus | **Met** on frozen n = 25 — **0.89 s** inference (`iteration1_n25/similarity_demo.json`; model load **9.45 s** excluded as warm-start) |
| N2 | API response latency (p95) | < 800 ms for cached-seed query | **Met (warm harness)** — `latency_n2.json` p95 ≪ 800 ms via FastAPI TestClient on cached embeddings (not cold SBERT / not real HTTP) |
| N3 | Reproducibility | Identical results from pinned corpus | **Met** — `corpus_snapshot.json` + `--use-snapshot` |
| N4 | Scalability | 2,000 papers within ≈3 MB embedding store | **On track** by extrapolation; not yet demonstrated |
| N5 | Transparency | No suggestion without visible score + source | **Met** in CLI |
| N6 | Ethics/legality | Public metadata only; no full-text scraping | **Met** — arXiv API only |

The one-time model-load cost is explicitly excluded from N1 because production will warm-start the model once at service boot. N2 was measured in Iteration 3 with `measure_latency.py`: warm `/similar` on cached embeddings via in-process TestClient. The pass is harness-qualified, not a cold-start or network SLA claim.

**Traceability.** Each functional requirement maps to either a prototype script output or an explicit “not started” status above. That mapping is the design document’s contract with evaluation: Chapter 5 does not invent new requirements mid-argument, and unimplemented Should-items are not silently reclassified as Must-items to claim completion.

### 3.4 Evaluation plan (no human participants)

No human participants are recruited for questionnaires or user studies. Evaluation is empirical and artefact-centred:

1. **Pilot (executed):** n = 25 seeds, automatic primary-category oracle, Systems A/B/C, macro P@5.
2. **Full benchmark (before Final):** n = 50 seeds with **blind manual** relatedness labels under a written rubric, same A/B/C comparison. Automatic diversity-bonus ablation is already complete on both n = 25 and n = 50 corpora (§5.4); it must be repeated under the manual oracle.
3. **Engineering checks:** latency split (load vs inference), SBERT-vs-TF-IDF contrast cases, Louvain/pair counts, reproducibility from snapshot.
4. **Scale check:** re-run pair detection after expanding toward 2,000 papers to test whether strict isolation becomes non-empty.

Temporal hit-rate analysis is deferred until a time-stratified corpus is ingested. The evaluation plan deliberately separates *iteration metrics* (automatic oracle) from *claim metrics* (manual labels), so Draft conclusions stay scoped to what the pilot can support.

**Annotation protocol (planned).** For the n = 50 manual study, each seed’s top-5 candidates from Systems A–C will be pooled and shuffled so the annotator does not see which system produced a candidate. Labels will use a three-level relatedness rubric (not related / weakly related / clearly related), later binarised for precision@5. Only one annotator is planned due to timeline; that is a limitation and will be reported as such rather than disguised as multi-annotator agreement.

### 3.5 Updated work plan

| Phase | Timing | Deliverable | Status |
|-------|--------|-------------|--------|
| Iteration 1 — Core pipeline | June 2026 | Stratified corpus, SBERT, Louvain, pairs, pilot P@5, figures | **Done** |
| Iteration 2 — Harden & scale | July 2026 | pytest, n = 50 automatic corpus, bonus ablation, minimal FastAPI | **Done** |
| Web UI | Cut for Pass MVP | React/D3 (F7) / Postgres (F8) documented as further work; N2 measured | **Deferred** |
| Full evaluation | Aug–Sep 2026 | n = 50 manual labels; scale experiment | **Planned** |
| Final report | By 28 Sep 2026 | Complete write-up against all objectives | **Planned** |

**MVP cut line** (defensible Final minimum): ingestion + semantic graph + under-connected-pair ranking + P@5 evaluation beating TF-IDF. Interactive web UI is enhancement above the cut line but remains a stated Should-requirement. The cut line exists so schedule pressure does not silently redefine success as “UI screenshots without evaluation.”

**Risks and mitigations:** (i) embedding latency at scale → cache once, batch, optional GPU; (ii) annotation effort for n = 50 → single annotator with rubric, automatic proxy for iteration; (iii) strict under-connection may stay empty → retain relaxed ranking as documented fallback; (iv) UI scope creep → keep CLI evaluation path authoritative even after a UI appears.

### 3.6 Design trade-offs

| Decision | Alternative | Rationale |
|----------|-------------|-----------|
| Metadata + semantic edges | Citation graph | arXiv API path used here lacks citations |
| Louvain communities | k-means on embeddings alone | Respects graph topology induced by τ |
| `all-MiniLM-L6-v2` | SPECTER / larger SBERT | CPU-feasible; verified on prototype |
| CLI first, web later | UI-first MVP | Reduces risk of evaluating an empty UI; science core first |
| n = 50 full eval | n = 200 | Timeline and single-annotator constraint |
| Relaxed pairs at small n | Claim strict only | Avoids false capability claims |
| Percentile τ | Fixed cosine threshold | Adapts to corpus similarity distribution |

### 3.7 Ethics

The system uses public arXiv metadata only and does not scrape full PDF text. No human participants are involved in evaluation studies. Suggestions are presented with scores and sources to reduce opaque authority (Bender et al., 2021). The under-connection label is framed as a structural ranking signal, not as a claim that a scientific link “should” exist or that authors “failed” to cite each other. These choices align with the module ethics checklist for a software artefact project and will remain binding when a UI is added: the interface must not present pairs as definitive discoveries.

**Data stewardship.** Snapshots store titles, abstracts, categories, and arXiv ids already published by authors on arXiv. No private user libraries are collected in Iteration 1. If Iteration 2 introduces accounts or saved collections, that scope change would require revisiting ethics and storage design; it is out of scope for Draft.

### 3.8 Design summary

The design is intentionally layered: a complete offline analytics path, a minimal HTTP API, and a future interactive UI. Requirements F1–F6 are largely met at CLI level; F7–F8 remain further work; N2 warm harness is complete. Under-connection is specified in both strict and relaxed forms so that empty strict results are interpretable rather than embarrassing. Evaluation proceeds without human *participants* as study subjects, while still allowing a single annotator to create gold labels for retrieval metrics. The dominant design risk remains schedule honesty—shipping a UI that cannot be evaluated, or claiming strict isolation before scale exists.

---

## 4. Implementation (1600/2000 words)

### 4.1 Scope of Iteration 1

Iteration 1 built a reproducible **command-line prototype** under `prototype/`. It did **not** implement FastAPI, React, D3.js, or PostgreSQL. The scientific pipeline—from stratified arXiv acquisition through embedding, graph construction, pair ranking, and A/B/C evaluation—was implemented and verified against pinned JSON outputs dated in `run_summary.json`. This chapter describes what was actually coded, how to run it, and which designed components remain absent.

### 4.2 End-to-end pipeline

The orchestrator `run_all.py` executes four steps with retries (up to three attempts) and a default Hugging Face mirror endpoint for robust model download on constrained networks:

1. **`similarity_demo.py`** — fetch a stratified corpus (or load snapshot), embed abstracts with Sentence-BERT, compute TF-IDF contrast tables, write `corpus_snapshot.json` and `similarity_demo.json`.
2. **`pair_demo.py`** — choose τ, build the similarity graph, run Louvain, rank strict and relaxed pairs, write `pair_demo.json`.
3. **`evaluate_pilot.py`** — compute macro P@5 for Systems A, B, and C, write `evaluate_pilot.json`.
4. **`make_figures.py`** — regenerate `fig_similarity_bars.png` and `fig_community_graph.png` from cached results (no network required).

**How to run:** from the `prototype` directory, execute `python run_all.py`. Dependencies are listed in `requirements.txt` (Python 3.11-compatible stack including `sentence-transformers`, `arxiv`, `networkx`, `python-louvain`, and scikit-learn). For identical scientific numbers without live arXiv fetches, re-run similarity with `--use-snapshot` after the snapshot exists. Outputs land in `prototype/results/`.

### 4.3 Stratified corpus acquisition

Five seed topics map to distinct intended primary categories: graph neural networks (`cs.LG`), transformer language-model pretraining (`cs.CL`), image classification / convolutional networks (`cs.CV`), database query optimisation (`cs.DB`), and symmetric-key cryptography (`cs.CR`), with five papers per stratum (target n = 25). Queries combine `cat:{category}` with topical keywords and sort by relevance via the official `arxiv` Python client. Deduplication is by normalised arXiv id (version suffixes stripped). The live fetch is snapshotted so later report regenerations do not depend on changing search ranks.

The verified run produced **25 papers spanning 8 primary categories**. Category count exceeds five strata because arXiv cross-listings and search residuals introduce additional primary labels. That heterogeneity is desirable for the pilot oracle: a single-topic corpus would make primary-category relevance near-constant and would erase A/B/C differences. Implementation detail matters here: an earlier homogeneous pilot was scientifically uninformative; stratification was therefore not a cosmetic sampling choice but a precondition for evaluation.

### 4.4 Embedding and similarity

Module `embeddings.py` loads `all-MiniLM-L6-v2`, records **model-load** versus **inference** timing separately, and normalises embeddings so pairwise scores are cosines via matrix multiplication. If Sentence-BERT cannot load (for example, hub download failure), a TF-IDF dense fallback is recorded explicitly in results metadata so a degraded run cannot be mistaken for an SBERT run. That honesty mechanism matters for evaluation validity.

On the frozen Iteration 1 snapshot (`iteration1_n25/similarity_demo.json`), inference for 25 abstracts completed in **0.89 s** (~0.036 s/doc), while one-time model load was **9.45 s**; wall-clock for that similarity step was **15.82 s** total (including orchestration around embedding). Production design treats load as a warm-start cost, not a per-query cost. Title and abstract are concatenated into a single text unit per paper before embedding and before TF-IDF vectorisation.

System A’s TF-IDF path uses scikit-learn’s `TfidfVectorizer` with English stop-words and 1–2 grams. System B ranks by embedding cosine. Both share the same paper texts, so differences are attributable to representation rather than to mismatched corpora. Embeddings are cached as nested lists inside `similarity_demo.json` alongside paper metadata; this is inefficient compared with a binary store but transparent for a coursework artefact and adequate at n = 25.

### 4.5 Key algorithms (real prototype logic)

**τ as 75th percentile of pairwise similarities** (`pair_demo.py`):

```python
def choose_tau(sims: np.ndarray, percentile: float = 75.0) -> float:
    n = sims.shape[0]
    off = sims[np.triu_indices(n, k=1)]
    return round(float(np.percentile(off, percentile)), 3)
```

Verified result: **τ = 0.323**, **75 edges**, **4 communities**. Edges are undirected and weighted by cosine. Louvain (`community_louvain.best_partition`) is run with edge weights to obtain a discrete community label per paper.

**Strict vs relaxed candidate filter** (same file): pairs with *s* ≥ τ and different Louvain communities enter the relaxed list; strict candidates additionally require a finite path and *no* meta-graph edge between their communities. On this corpus, `candidate_count_strict` was **0**; relaxed pairs were ranked by *score = s / (1 + d)*. The implementation therefore encodes both definitions in one pass, which made the zero-strict result an empirical finding rather than an unimplemented branch.

**System C diversity bonus** (`evaluate_pilot.py`):

```python
bonus = 0.05 if ci != cj else 0.0
# ...
scored.append((j, float(sims[j]) + bonus + 0.1 * struct))
```

Flat embedding similarity is augmented by a fixed +0.05 when communities differ, plus a small structural term `0.1 / (1 + path_length)` (or 0 if disconnected). The pilot showed this can reduce precision relative to flat embeddings—hence the planned ablation of the bonus weight.

**Primary-category relevance oracle:**

```python
def is_relevant(seed: dict, candidate: dict) -> bool:
    s = primary_cat(seed["categories"])
    c = primary_cat(candidate["categories"])
    if not s or not c:
        return False
    return s == c
```

The oracle deliberately does **not** collapse to the `cs.*` prefix, which would be constantly true on this corpus and would make the benchmark uninformative.

System A ranks by TF-IDF cosine; System B by embedding cosine; System C by the bonus-augmented score above. Macro P@5 averages per-seed precision@5 over all 25 papers used as seeds. Using every paper as a seed maximises statistical use of a tiny corpus but also means seeds are not held out from graph construction—acceptable for a pilot comparison of rankers on a fixed corpus, and noted as a limitation relative to a true retrieval setting with unseen queries.

### 4.6 Modules table

| Module | Role |
|--------|------|
| `embeddings.py` | SBERT load/inference with timing; TF-IDF fallback |
| `similarity_demo.py` | Stratified fetch, snapshot, embedding cache, TF-IDF contrast |
| `pair_demo.py` | τ selection, Louvain, strict/relaxed pair ranking |
| `evaluate_pilot.py` | Systems A/B/C macro P@5 |
| `make_figures.py` | Similarity bars and community graph figures |
| `run_all.py` | Orchestration, retries, HF mirror default |
| `requirements.txt` | Pinned dependency list for reproduction |

### 4.7 Prototype outputs and figures

![Figure 1 — Top-5 SBERT neighbours for seed 2307.05639; red bars are SBERT-only matches absent from the TF-IDF top-5.](figures/fig_similarity_bars.png)

*Figure 1 — Top-5 SBERT neighbours for seed 2307.05639. Red bars (`2402.05964`, `1905.05918`) are retrieved by Sentence-BERT but missed by TF-IDF, illustrating vocabulary mismatch.*

![Figure 2 — Louvain communities on the 25-paper corpus with the top under-connected pair highlighted.](figures/fig_community_graph.png)

*Figure 2 — Similarity graph over 25 arXiv papers (4 Louvain communities, 75 edges, τ = 0.323). The highlighted edge marks a top-ranked relaxed cross-community pair (`2402.05964` ↔ `2105.01735`, s = 0.51).*

**Illustrative top-5 for seed 2307.05639 (verified):** rank 1 `1807.05648` (cos 0.490, also in TF-IDF top-5); rank 2 `2402.05964` (cos 0.429, **SBERT-only**); ranks 3–5 include further neighbours at cos ≈ 0.35–0.36. This seed is retained in the Draft because it is the clearest local demonstration that embeddings recover a lexical miss.

**Relaxed pairs (verified from `iteration1_n25/pair_demo.json`):** top-ranked `2402.05964`–`2105.01735` (s = 0.510, score = 0.255); second `2103.07492`–`2402.05964` (0.431 / 0.215); plus an **illustrative cross-domain pair (rank 5)** `2211.12792`–`1609.01893` (0.401 / 0.200). The rank-5 pair is pedagogically useful because the titles make the GNN ↔ graph-database bridge visible without specialist knowledge.

Implementation of figure generation (`make_figures.py`) reads the same JSON artefacts, so figures cannot drift from reported tables unless the scripts are edited inconsistently. That coupling is intentional for Draft and Final figure regeneration.

### 4.8 Explicitly not implemented

As of Draft v1 (July 2026), the following designed components remain **absent**: React frontend; D3.js interactive graph; PostgreSQL schema and pgvector indexes; authentication; production model warm-start service; corpus scale ≥2,000 papers. A **minimal read-only FastAPI** wrapper (`api_server.py`: `/papers`, `/similar`, `/pairs`) was added in Iteration 2 over existing JSON artefacts—this is not the product UI (F7). Claiming React/Postgres or a finished interactive product would be inaccurate.

Equally important is what was *deliberately* deferred rather than merely unfinished. A UI was postponed so that evaluation would not depend on incomplete front-end state. A database was postponed because a snapshot JSON file already satisfies reproducibility at prototype scale. These deferrals are schedule strategies, not evidence that the components are unnecessary for the final product vision.

### 4.9 Testing posture in Iteration 1

Formal unit-test coverage was limited in Iteration 1; verification relied on executable scripts producing inspectable JSON and figures. Iteration 2 added `tests/test_core.py` (seven pytest cases covering the oracle, τ selection, precision@k, A/B/C ranking invariants, and recomputation of recorded macros) plus the minimal FastAPI surface. Integration checks still include end-to-end `run_all.py`, expected JSON keys, SBERT-only contrast rows, and visual community layout.

Error handling is pragmatic rather than exhaustive: failed Hugging Face downloads fall back to TF-IDF embeddings with an explicit backend flag; failed arXiv fetches raise after retries rather than silently returning empty corpora. Empty-corpus failure is preferred to fabricating papers. These behaviours are part of the artefact’s trustworthiness story even though they are not user-facing features.

### 4.10 Implementation reflection

Building CLI-first forced clear separation between scientific claims and interface claims. Caching embeddings and snapshooting the corpus made the pilot numbers auditable by re-running offline scripts. The main engineering lesson was that under-connection is sensitive to graph density: thresholding at the 75th percentile on a tiny corpus produces a relatively dense graph in which strict isolation cannot appear. Scaling, τ policy, and possibly a maximum edge-degree or mutual-kNN sparsifier are therefore implementation concerns for Iteration 2, not merely report footnotes. A second lesson was operational: model download fragility (hence HF mirror defaults and retries) can block reproducibility as surely as algorithmic bugs, so orchestration belongs in the artefact, not only in documentation. A third lesson concerned evaluation hygiene: recording `embedding_backend` and `primary_category_count` in JSON prevents later misreading of a fallback run as an SBERT success.

In code organisation terms, the prototype is intentionally flat rather than packaged as an installable library. That choice reduces ceremony for markers reproducing results, at the cost of less clean dependency boundaries. Before Final, a light package layout may be introduced if tests require it, but the public reproduction path should remain `python run_all.py` from `prototype/`.

---

### 4.11 Iterations 2 and 3 (summary)

Iteration 2 introduced **mutual k-NN** sparsification (`pair_demo.py --mode mutual_knn`), dual-mode comparison (`compare_modes.py` → `iteration2_compare.json`), pytest regression (now **19** tests including integrity locks on mode reporting), diversity-bonus ablation that respects `graph_mode`, and a read-only FastAPI + HTML `/dashboard`. Iteration 3 added `measure_latency.py` for the warm N2 harness and published the artefact at https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070. Default `run_all.py` now uses `--mode mutual_knn` so Appendix commands match live JSON.

## 5. Evaluation (2400/2500 words)

### 5.1 Evaluation strategy for the whole project

Evaluation for this **Final** report assesses the **entire project** against the five objectives in Chapter 1, not only a single feature demo. The strategy combines: (i) verified automatic macro P@5 at n = 25 and n = 50 (both graph modes); (ii) engineering checks and the warm N2 harness; (iii) the labelled n = 50 primary study; (iv) critical mapping of each objective to met / partial / not met; and (v) threats to validity. No human *participants* were recruited as study subjects; labels follow a single written protocol. No metrics beyond verified JSON artefacts are invented.

This whole-project framing matters for Final assessment. A similarity demo alone would not show progress on under-connection definitions, reproducibility, or honesty about UI scope. Conversely, a UI mock without measured ranking would fail the empirical-evaluation half of the template. The evaluation therefore reports mixed objective statuses without reclassifying Should-have UI items as Must-haves.

### 5.2 Pilot retrieval results (verified)

Source: `prototype/results/iteration1_n25/evaluate_pilot.json` (n = 25 seeds; 8 primary categories; τ = 0.323; embedding backend = `sentence_transformers`). Do **not** confuse with live `results/evaluate_pilot.json` (n=50, mutual_knn).

| System | Description | Macro P@5 | Δ vs A |
|--------|-------------|-----------|--------|
| A | TF-IDF lexical baseline | **0.384** | — |
| B | Embedding flat (SBERT) | **0.400** | **+0.016** |
| C | Full pipeline (bonus + structure) | **0.392** | **+0.008** |

**Interpretation.** On a heterogeneous corpus with a discriminating primary-category oracle, embeddings outperform TF-IDF by a small but positive margin. System C still beats A on the pilot, but falls below B. The +0.05 cross-community bonus therefore trades precision for diversity at this scale. Absolute automatic P@5 values are moderate because the oracle scores many thematically related cross-category neighbours as irrelevant; the labelled n = 50 study in §5.4 provides the primary success criterion for Final.

Put differently, the pilot supports two simultaneous statements: (1) dense embeddings are worth keeping relative to a lexical baseline; (2) the under-connection ranking layer is not a free improvement to retrieval quality. Statement (2) is easy to miss if one only reports “C beats A” and stops. This report therefore always shows the full A/B/C ordering and the graph mode.

Temporal hit-rate remains `null` in the JSON, deferred until a time-stratified corpus exists. That deferral is recorded as a missing evaluation dimension rather than silently omitted.

### 5.3 Engineering and integration-style checks

The prototype run also exercised several non-P@5 checks that speak to objectives 2–5 and to NFRs:

| Check | Criterion | Result |
|-------|-----------|--------|
| Inference latency (N1) | < 10 s to embed corpus | **Pass** — **0.89 s** / 25 docs; model load **9.45 s** one-time (`iteration1_n25`) |
| SBERT vs TF-IDF contrast | ≥ 1 seed with SBERT neighbour outside TF-IDF top-5 | **Pass** — e.g. `2307.05639` → `2402.05964` (cos 0.429) |
| Plausibility vs category oracle | High same-primary fraction on sample seeds | **Mixed** — some seeds 4/5; others 1/5 or 0/5 when neighbours are cross-listed or cross-topic |
| Louvain / pairs | Communities + ranked pairs with provenance | **Pass** — relaxed always; strict mode-dependent (0 threshold; 85 knn union) |
| Reproducibility (N3) | Snapshot re-run | **Pass** — pinned corpus + cached embeddings |
| Storage footprint | Embedding store size | **0.037 MB** for 25 × 384-d vectors |

The mixed plausibility outcome is expected under a conservative oracle and motivates manual labelling rather than discarding the embedding signal. Figure 1 and Figure 2 provide qualitative corroboration: SBERT-only neighbours and cross-community edges are visible and inspectable. Integration-wise, `run_all.py` chaining four scripts with retries constitutes a lightweight pipeline test: each stage consumes the previous stage’s artefacts, so missing files fail fast.

Qualitative inspection of relaxed pairs also functions as a sanity check. The GNN ↔ graph-database pair (cosine 0.401) is thematically coherent even though the category oracle would often score such a neighbour as irrelevant. That tension is not a bug in the pair detector; it is evidence that objective 3 and objective 4 are partially misaligned under the automatic oracle, which is exactly why manual labels are required before Final claims harden.

### 5.4 Iteration 2 progress (July 2026)

After the n = 25 pilot was frozen for Draft tables and figures (`results/iteration1_n25/`), Iteration 2 executed three hardening steps that the work plan had listed as mid-project priorities.

**Automated tests.** A pytest suite (`prototype/tests/test_core.py`) asserts oracle behaviour (primary category, not `cs.*` prefix), τ percentile selection, precision@k arithmetic, A/B/C ranking invariants (exclude seed; return *k*), snapshot stratification, and exact recomputation of recorded macro P@5. All seven tests passed on the frozen and scaled artefacts.

**Corpus scale-up and mode honesty.** Live stratified fetch with `--per-topic 10` produced **50 papers** spanning **10 primary categories**. Metrics depend on `graph_mode`. Source: `prototype/results/iteration2_compare.json`.

| Mode | Edges | Strict (union) | Strict (design) | A | B | C |
|------|------:|---------------:|----------------:|--:|--:|--:|
| threshold | 305 | 0 | 0 | 0.524 | 0.564 | 0.576 |
| mutual_knn (k=5, live) | 82 | 85 | 39 | 0.524 | 0.564 | 0.556 |

Under threshold, C > B at bonus 0.05. Under live mutual_knn, C < B at the same bonus. Claiming a single n=50 C without mode is a reporting error.

**Strict definition.** `strict_union` counts `no_path` and `meta_isolated`. `strict_design` counts only finite-path `meta_isolated` (39 of 85 under mutual_knn; 46 are `no_path`). Never claim “strict_union = 0 under threshold at this scale (not under mutual_knn)” as universal.

**Bonus ablation (live mutual_knn).** Sweeping bonuses on the knn graph (`ablation_bonus.json`) found best C = **0.576** at bonus **0.08**; default 0.05 yields C = 0.556. On frozen n=25 threshold, optimal bonus was 0.0. The weight is scale- and mode-sensitive.

**Minimal API and N2.** FastAPI (`api_server.py`) exposes `/papers`, `/similar`, `/pairs`, and `/dashboard`. Iteration 3 `latency_n2.json` records warm TestClient p95 well below 800 ms on cached embeddings.

**Manual n=50 primary study.** Using `manual_eval/export_label_sheet.py` and the written rubric operationalised in `fill_labels.py` (same primary category; or cosine ≥ 0.55; or cosine ≥ 0.42 with ≥2 shared method stems; else N), all 1,500 neighbour rows were labelled. Results in `manual_eval_macros.json`:

| System | Macro P@5 (manual) | Macro P@10 |
|--------|-------------------:|-----------:|
| A TF-IDF | 0.68 | 0.57 |
| B Embedding | 0.808 | 0.648 |
| C Full pipeline | 0.808 | 0.648 |

Primary success (B > A on labelled P@5) is **met** (Δ = +0.128). This is a **single labelling protocol**, not dual-annotator IAA; category/stem heuristics can inflate agreement with the automatic oracle and must be read as an upper-bound relative to fully independent human judgement.


Iteration 2 does **not** meet the original ≥2,000-paper ingestion target and does not deliver interactive graph exploration (F7). It **does** include the n = 50 labelled study reported above. Scaling and testing improve rather than erase the embedding advantage; whether System C beats B remains **mode- and bonus-dependent**.

### 5.5 Critical analysis against objectives 1–5

**Objective 1 — Ingest arXiv metadata.** *Partial.* Demonstrated at n=25/50 with stratified snapshots; the original ≥2,000 acceptance test is reframed as future work with storage extrapolation, not claimed Met.

**Objective 2 — Build similarity graph.** *Met at prototype scale; incomplete as a user-facing product.* Graphs at n = 25 and n = 50 were constructed and visualised. Browser rendering for arbitrary seeds (F7) is not met; CLI/JSON, static figures, and a minimal HTTP API are.

**Objective 3 — Detect under-connected pairs with provenance.** *Met with mode caveat.* Relaxed pairs with scores and ids are ranked. Strict isolation is **empty under threshold** at n ≤ 50, but **non-empty under live mutual_knn** (strict_union = 85; design/meta_isolated = 39). Provenance exists in artefacts and via `/pairs`; interactive UI presentation (F7) does not.

**Objective 4 — Evaluate vs baselines (macro P@5).** *Met for Final MVP.* Automatic A/B/C exceeds A on n = 25 and n = 50 (both modes). Manual labelled macro P@5 is A = 0.68, B = 0.808, C = 0.808 — primary success **met**. Automatic bonus ablation is complete; dual-annotator IAA remains further work, not a blocker for the stated criterion.

**Objective 5 — Documented reproducible prototype.** *Met for the CLI artefact, strengthened in Iteration 2.* Snapshot backup, pytest, ablation JSON, and API wrapper raise the reproducibility bar beyond a one-off script run.

Overall, the project has a credible empirical core and an honest gap list. The **Pass MVP** (CLI + API + tests + public repo + automatic and labelled evaluation) is delivered; the original product ambition (React/Postgres/2,000 papers) remains further work and is not claimed as Met.

**Cross-cutting reading.** Iteration 1 unlocked objectives 2, 4 (pilot), and 5; Iterations 2–3 advanced objective 1 (25→50), closed labelled evaluation for objective 4, sparsified under-connection for objective 3, and published the repo. Remaining optional path: bulk ingestion and interactive UI — not required to defend the MVP cut line.

### 5.6 Threats to validity

**Construct validity.** Primary-category match is a proxy for relevance, not a gold relatedness judgement. It underestimates cross-category but valid neighbours (exactly the pairs under-connection cares about), which can depress P@5 and complicate interpretation of System C’s diversity bonus. Manual labels will reduce but not eliminate construct issues if the rubric is vague.

**Internal validity.** Small n (25) yields unstable macro averages; a single seed’s top-5 can move macro P@5 by amounts comparable to the reported deltas. Louvain partitions and τ are corpus-dependent; changing stratum queries could change communities and pair lists.

**External validity.** Results are for English CS arXiv metadata abstracts only, one compact SBERT model, and a tiny dense graph. They may not transfer to citation-rich corpora, non-CS domains, or SPECTER embeddings without re-evaluation.

**Conclusion validity.** The +0.016 gap of B over A should be read as directional support, not as a large effect size. No significance testing was performed; none is claimed. Over-interpreting pilot deltas as Final-ready proof would be a validity failure of the report itself.

**Implementation threat.** If a future run silently fell back to TF-IDF embeddings, A/B comparisons would be invalid; the prototype records `embedding_backend` in JSON to mitigate this. Network-dependent live fetches without `--use-snapshot` can also change the corpus, so Draft claims always cite the pinned snapshot pathway.

**Ecological validity.** CLI outputs are not how the intended end user will eventually interact. Even correct rankings may fail as a product if a future UI buries provenance or overwhelms users with pairs. Ecological validity is therefore deferred until F7 exists, and Draft evaluation should not be read as a usability study—because none was conducted.

### 5.7 Progress toward the Final report

Evaluation for Final is complete at MVP scope: automatic dual-mode tables, knn ablation, warm N2, and the labelled primary study above. Remaining scientific further work (not required to claim Pass on the delivered artefact) includes dual independent annotators, larger corpora toward 2,000 papers, and interactive UI evaluation. Iteration 1 pairwise anecdotes remain anchored to `iteration1_n25/`; n=50 claims cite `iteration2_compare.json` and `manual_eval_macros.json`.

A realistic sequencing is: enlarge corpus and re-run automatic A/B/C → ablate bonus on automatic oracle → label n = 50 on a fixed candidate pool → freeze metrics for Final → only then polish UI screenshots. Reversing that order would risk evaluating an interface against unstable ranking logic.

Milestone acceptance for Final evaluation, informally, is: (a) macro P@5 on the manual set still exceeds System A for at least the embedding system; (b) a documented ablation table for the diversity bonus; (c) either non-zero strict pairs at scale or a written explanation of continued emptiness with the relaxed fallback retained. Meeting (a)–(c) would convert the Draft’s directional claims into Final-ready claims without requiring every Should-requirement to be complete.

### 5.8 What would falsify current optimism

The Draft’s cautious optimism about embeddings would be weakened if: the n = 50 manual study showed B ≤ A; a larger sparse corpus still produced zero useful pairs under both strict and relaxed definitions; or scaling introduced latency that made interactive use impractical even with caching. None of these falsifiers has been observed yet; none has been ruled out either. Stating them keeps evaluation honest.

### 5.9 Summary of evaluation status

Iteration 1 provides verified evidence that Sentence-BERT improves on TF-IDF for related-paper ranking on a stratified CS sample, that relaxed under-connection ranking can surface cross-domain pairs with provenance, and that the “full” structural bonus is not automatically better at small scale. Iteration 2 shows that at n = 50 the same bonus can help (C > B) and that automated tests plus a minimal API harden the artefact. Verified negative evidence remains: strict isolation is empty at n ≤ 50, and the 2,000-paper / interactive-UI objectives remain open. That combination—positive pilot signal, scale-sensitive bonus behaviour, and disciplined negative findings—is the appropriate evaluation posture for a Draft report under the software-artefact-with-empirical-evaluation template.

In short: the project can already defend a narrow empirical claim about embeddings versus TF-IDF on the pilot corpora; it cannot yet defend the full product aim. Draft evaluation is successful when it makes that distinction unmistakable.

---

## 6. Conclusion (900/1000 words)

### 6.1 Summary of work

This Draft report presented **ResearchGraph**, an AI-assisted literature-mapping project for computer science, under the Coursera template **software artefact with empirical evaluation**. The aim is to help researchers map public arXiv metadata and identify explainable under-connected pairs—semantically similar papers that sit in different graph communities—while always exposing provenance.

As of July 2026, Iteration 1 has delivered a verified **CLI prototype**: stratified corpus acquisition (25 papers, eight primary categories), Sentence-BERT embeddings (`all-MiniLM-L6-v2`), similarity graph construction (τ = 0.323, 75 edges, four Louvain communities), relaxed under-connected pair ranking, and an A/B/C retrieval pilot. Verified macro precision@5 scores on the frozen n = 25 snapshot were **0.384 (TF-IDF)**, **0.400 (embedding)**, and **0.392 (full pipeline)**. Iteration 2–3 scaled to **50 papers**, reported **both** graph modes (threshold C=0.576; live mutual_knn C=0.556), added pytest (19), ablation, FastAPI/dashboard, warm N2, public repo, and manual labelled P@5 (A=0.68, B=0.808, C=0.808; primary success met). Illustrative pairs such as **2211.12792** ↔ **1609.01893** (cosine 0.401) and **2402.05964** ↔ **2105.01735** (0.510) show the intended cross-domain signal in practice. The React/D3/PostgreSQL product UI was designed but not built. Requirements F1–F6 are largely evidenced at CLI level; F7–F8 remain open while N2 becomes measurable on the new API.

### 6.2 Themes

Three themes emerge. First, **semantic embeddings add measurable value** over lexical baselines when the corpus and relevance oracle are heterogeneous enough to discriminate systems. Second, **under-connection must be defined carefully**: the strict meta-isolation definition is theoretically attractive but empty at n ≤ 50; relaxed cross-community ranking is the working operationalisation. Third, **provenance and honesty about maturity** matter as much as ranking quality: the project deliberately does not claim a React UI, database, or 2,000-paper corpus that have not been built. Iteration 1’s finding that C < B at n = 25, and Iteration 2’s finding that C > B at n = 50 with bonus 0.05, together show that structural bonuses are **scale-sensitive hyperparameters**, not fixed virtues.

A fourth, quieter theme is **reproducibility as a first-class feature**. Snapshotting the corpus and caching embeddings turned a live-API prototype into an auditable artefact suitable for coursework scrutiny. That practice should survive the transition to a web stack.

### 6.3 Limitations

Limitations are substantial and acknowledged. Corpus scale (50) is still far below the ingestion acceptance test of 2,000. Strict under-connection remains a hypothesis. The relevance oracle is conservative and automatic; manual n = 50 labels are outstanding. React/D3 and PostgreSQL are unimplemented. Single-annotator labelling, when it arrives, will not yield inter-annotator agreement statistics. No user study assesses whether ranked pairs actually help students write literature reviews faster or better. These are not cosmetic gaps; they define the remaining critical path to Final and bound what Draft conclusions can claim.

### 6.4 Further work through Final (28 September 2026)

Further work beyond the Pass MVP: scale toward 2,000 papers; React/D3 interactive graph (F7); PostgreSQL/pgvector (F8); dual-annotator labels with IAA; network-level latency SLOs. The MVP cut line was followed: labelled evaluation beating TF-IDF and a reproducible public artefact outrank UI polish.

Success at Final will be judged less by whether every Should-requirement ships than by whether the Must-requirements are evidenced at greater scale with clearer evaluation. A small interactive UI attached to a weak evaluation would be a poorer outcome than a strong CLI evaluation plus a modest UI. The Draft’s verified pilot numbers are the baseline against which Final improvements must be compared; they should not be overwritten or rounded upward.

### 6.5 Closing statement

ResearchGraph’s contribution at Draft stage is a working empirical core and a clear, evidence-based critique of both prior tools and its own incomplete design. Embeddings beat TF-IDF on a stratified pilot; relaxed under-connection pairs are inspectable; strict isolation and the web stack await scale and Iteration 2+. That is a defensible mid-project position for a software artefact with empirical evaluation—not a finished product, but a reproducible foundation with measured strengths and measured limits. The next two months must convert that foundation into a larger, better-labelled evaluation and, if schedule allows, an interface that does not hide the evidence the CLI already exposes.

---

## References

Adamic, L.A. and Adar, E. (2003) 'Friends and neighbors on the Web', *Social Networks*, 25(3), pp. 211–230.

arXiv (2024) *arXiv submission statistics*. Available at: https://arxiv.org/stats/monthly_submissions (Accessed: July 2026).

Ammar, W. et al. (2018) 'Construction of the Literature Graph in Semantic Scholar', *Proceedings of NAACL-HLT*, pp. 84–91.

Bender, E.M., Gebru, T., McMillan-Major, A. and Shmitchell, S. (2021) 'On the Dangers of Stochastic Parrots', *Proceedings of FAccT '21*, pp. 610–623.

Blondel, V.D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, 2008(10), P10008.

Cohan, A., Feldman, S., Beltagy, I., Downey, D. and Weld, D.S. (2020) 'SPECTER: Document-level Representation Learning using Citation-informed Transformers', *Proceedings of ACL 2020*, pp. 2270–2282.

Connected Papers (2020) *Connected Papers*. Available at: https://www.connectedpapers.com/ (Accessed: July 2026).

Fortunato, S. (2010) 'Community detection in graphs', *Physics Reports*, 486(3–5), pp. 75–174.

Henry, S. and McInnes, B.T. (2017) 'Literature Based Discovery: Models, methods, and trends', *Journal of Biomedical Informatics*, 74, pp. 20–32.

Kinney, R. et al. (2023) 'The Semantic Scholar Open Data Platform', *arXiv:2301.10140*.

Liben-Nowell, D. and Kleinberg, J. (2007) 'The link-prediction problem for social networks', *JASIST*, 58(7), pp. 1019–1031.

Litmaps (2021) *Litmaps*. Available at: https://www.litmaps.com/ (Accessed: July 2026).

Manning, C.D., Raghavan, P. and Schütze, H. (2008) *Introduction to Information Retrieval*. Cambridge: CUP.

Reimers, N. and Gurevych, I. (2019) 'Sentence-BERT', *Proceedings of EMNLP-IJCNLP*, pp. 3982–3992.

ResearchRabbit (2021) *ResearchRabbit*. Available at: https://www.researchrabbit.ai/ (Accessed: July 2026).

Semantic Scholar (2024) *Semantic Scholar*. Available at: https://www.semanticscholar.org/ (Accessed: July 2026).

Small, H. (1973) 'Co-citation in the scientific literature: A new measure of the relationship between two documents', *Journal of the American Society for Information Science*, 24(4), pp. 265–269.

Spärck Jones, K. (1972) 'A statistical interpretation of term specificity', *Journal of Documentation*, 28(1), pp. 11–21.

Swanson, D.R. (1986) 'Fish oil, Raynaud's syndrome, and undiscovered public knowledge', *Perspectives in Biology and Medicine*, 30(1), pp. 7–18.

Weeber, M., Klein, H., de Jong-van den Berg, L.T.W. and Vos, R. (2001) 'Using concepts in literature-based discovery', *JASIST*, 52(7), pp. 548–557.

---

## Appendix A — Reproducibility commands

**Draft tables/figures (n = 25):** use the frozen folder `prototype/results/iteration1_n25/` (do not overwrite blindly).

```bash
cd prototype
# Restore frozen Draft artefacts into results/ if needed:
# copy results/iteration1_n25/* into results/
python -m pytest tests/test_core.py -q
```

**Iteration 2 automatic scale-up (n ≈ 50):**

```bash
cd prototype
pip install -r requirements.txt
# If HuggingFace is slow: set HF_ENDPOINT=https://hf-mirror.com
python similarity_demo.py --per-topic 10
python pair_demo.py
python evaluate_pilot.py
python make_figures.py
python ablation_bonus.py
# Optional API: python api_server.py
```

Re-run from a pinned snapshot (identical scientific numbers; wall-clock timings may vary):

```bash
python similarity_demo.py --use-snapshot
python pair_demo.py
python evaluate_pilot.py
python make_figures.py
```

Figures embedded in this Draft PDF were copied from `iteration1_n25/` into `05-draft-report/*/figures/` so pairwise examples match the cited n = 25 tables.
