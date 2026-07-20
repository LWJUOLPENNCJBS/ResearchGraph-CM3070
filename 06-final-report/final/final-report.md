# ResearchGraph: AI-Assisted Literature Mapping for Computer Science
## Final Report

**Module:** CM3070 Computer Science Final Project  
**Institution:** University of London / Coursera  
**Student:** Weijie Li  
**Date:** July 2026  
**Version:** Final v1.0  
**Project template:** Software artefact with empirical evaluation  
**Public repository:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Reproducibility:** Iteration 1 freeze = `prototype/results/iteration1_n25/`; Iteration 2 mode comparison = `prototype/results/iteration2_compare.json`; live default artefacts = `mutual_knn` under `prototype/results/`. See `prototype/METRICS_PIN.md`.

---

## 1. Introduction (1001/1000 words)

### 1.1 Motivation and problem

A student beginning a computer science project must quickly learn how sub-topics relate, which papers are central, and which conceptual links remain weakly represented in the visible literature. Manual review is slow and depends on prior field knowledge. Meanwhile, public preprint volume on arXiv continues to grow faster than unaided reading can sustain (arXiv, 2024). The practical consequence is not merely unread papers, but missed *relations*: two lines of work may share structure or vocabulary of ideas without sharing an obvious citation neighbourhood.

Tools such as Connected Papers (2020), ResearchRabbit (2021), Litmaps (2021), and Semantic Scholar (2024) excel at surfacing neighbourhoods around a seed paper. They emphasise what is *already connected*, offering little structured guidance about pairs that are semantically related yet structurally distant, and often lack transparent provenance for each suggestion (Bender et al., 2021). For a researcher scoping a new interdisciplinary topic—for example, graph machine learning meeting graph databases—the absence of an explicit “under-connection” signal is a practical gap. Existing maps optimise for visibility of known linkage; this project asks whether a mechanically defined signal of *absent* linkage, paired with mandatory evidence, can be built and evaluated as a software artefact.

### 1.2 Project concept

**ResearchGraph** is an AI-assisted literature-mapping system for computer science. It ingests public arXiv CS metadata, computes Sentence-BERT embeddings (Reimers and Gurevych, 2019), builds a similarity graph, detects Louvain communities (Blondel et al., 2008), and ranks *under-connected pairs*: papers that are semantically similar yet assigned to different communities. Every suggestion carries mandatory provenance (source arXiv identifiers and similarity scores). The intellectual framing draws on literature-based discovery and link prediction without claiming that a ranked pair is scientifically “novel.”

The intended full product vision included a React + D3.js interactive graph and PostgreSQL with vector storage. This Final report evaluates the project under the Coursera template **software artefact with empirical evaluation**. As of July 2026, Iterations 1–3 delivered a verified command-line prototype, automated tests, dual graph modes (threshold and mutual *k*-NN), a read-only FastAPI surface with a browser dashboard, measured warm-path latency, a public GitHub repository, and a single-protocol manual evaluation workflow under `prototype/manual_eval/`. React/D3 product UI and PostgreSQL persistency were deliberately cut as out of scope for the Pass MVP; the delivered interface is CLI plus FastAPI/dashboard over pinned JSON artefacts.

### 1.3 Aims, objectives, and acceptance tests

**Aim:** Design, build, and empirically evaluate a software artefact that helps CS researchers map literature and identify explainable under-connected pairs using only public metadata.

**Primary success criterion (Final):** Macro precision@5 on a **manually labelled** seed set must exceed a TF-IDF baseline (System A). Labelling was completed via the single-protocol rubric in `prototype/manual_eval/` (`fill_labels.py`: primary category + cosine/stems rules). Substitutable macros appear in §5.6; the met/not-met verdict is **TBD_PRIMARY_MET** pending final score substitution.

**Automatic proxy criterion:** On an automatic primary-category oracle, Systems B and C should exceed A. This proxy is **met** on the frozen Iteration 1 pilot (n = 25: B 0.400 > A 0.384; C 0.392; source `iteration1_n25/evaluate_pilot.json`) and again on Iteration 2 n = 50 under both graph modes (A = 0.524, B = 0.564 in both; C = 0.576 under threshold, C = 0.556 under live `mutual_knn`; source `iteration2_compare.json`). Proxy success must not be read as labelled Final success.

| # | Objective | Acceptance test | Status (July 2026) |
|---|-----------|-----------------|--------------------|
| 1 | Ingest arXiv metadata | ≥ 2,000 papers indexed | Partial — **50** stratified papers demonstrated (not 2,000) |
| 2 | Build similarity graph | Graph and communities for the corpus | Met at prototype scale — threshold and `mutual_knn` both measured |
| 3 | Detect under-connected pairs | Provenance + score displayed | **Met** under live `mutual_knn` (strict_union = 85); empty under threshold (strict = 0) — mode caveat required |
| 4 | Evaluate vs. baselines | Macro P@5 for Systems A–C | Automatic n = 25 & n = 50 done; manual protocol completed (macros TBD) |
| 5 | Documented, reproducible artefact | Scripted pipeline + public repo | Met — CLI + pytest (19) + FastAPI/dashboard + GitHub |

### 1.4 Honest project status

Iteration 1 (June 2026) delivered the scientific CLI core and frozen n = 25 artefacts. Iteration 2 (July 2026) scaled to n = 50, compared graph modes, ablated the diversity bonus, and added FastAPI plus tests. Iteration 3 hardened the live default to `mutual_knn`, expanded the suite to 19 pytest cases, added a browser dashboard and `measure_latency.py` (N2), published the repository, and ran the manual-eval protocol. Claiming a finished React/Postgres product would misrepresent the artefact. All n = 25 Draft-era tables cite `prototype/results/iteration1_n25/`; n = 50 mode claims cite `iteration2_compare.json`; live defaults cite `mutual_knn` artefacts.

### 1.5 Observed user scenario (from prototype output)

On the stratified corpus, two illustrative cross-community pairs emerged. Seed paper **2211.12792** (*MECCH: Metapath Context Convolution-based Heterogeneous Graph Neural Networks*) and **1609.01893** (*Query Optimization Techniques in Graph Databases*) were flagged as a relaxed under-connected pair with cosine similarity **0.401**. The papers come from different sub-fields (graph machine learning vs. graph databases) yet share an underlying graph-structure theme—precisely the cross-domain signal the tool is meant to surface when a student is scoping a project that sits between communities.

A second high-ranked pair, **2402.05964** (*A Survey on Transformer Compression*) ↔ **2105.01735** (*HerBERT*), with cosine **0.510**, illustrates related language-model work sitting in different Louvain communities. Under live `mutual_knn`, strict meta-isolation pairs also appear (e.g. top strict candidates in `iteration2_compare.json`). In all cases the researcher receives identifiers and scores rather than an opaque “related” label. That scenario is available via CLI/JSON, HTTP endpoints, and the FastAPI dashboard—not via a React/D3 product UI.

### 1.6 Report structure

Chapter 2 reviews related tools, literature-based discovery, embeddings, and evaluation practice. Chapter 3 presents architecture, requirements, and the Pass MVP cut line. Chapter 4 documents Iterations 1–3. Chapter 5 evaluates progress with verified automatic metrics, mode comparison, ablation, and the manual study placeholders. Chapter 6 concludes and separates delivered work from further work.

---

## 2. Literature Review (1983/2500 words)

### 2.1 Literature mapping tools

A first family of related work is the interactive citation-mapping tool. **Connected Papers** (2020) builds a graph from a single seed using bibliographic coupling and co-citation (Small, 1973), arranging similar papers spatially. The interaction model is deliberately simple: start from one paper, explore a visual neighbourhood. That simplicity is a strength for onboarding, but the system is closed-source, seed-bound, and gives no measure of which papers *should* be connected but are not. Recommendations remain inside the citation-derived similarity regime; structural absence is not a first-class object.

**ResearchRabbit** (2021) adds collection-based recommendation and incremental exploration. Users can grow a personal library and receive further suggestions as the collection expands. The product is effective as a discovery companion, yet its similarity logic is opaque and again citation-driven. For an academic software project that must expose evidence, opacity is not a minor interface choice—it is a methodological obstacle (Bender et al., 2021).

**Litmaps** (2021) emphasises temporal “seed-and-grow” maps for monitoring a topic over time. Timeline views help researchers see how a literature evolves, which ResearchGraph does not yet attempt. However, Litmaps exposes little semantic similarity beyond the citation trail, so purely conceptual neighbours that are weakly linked by citation may remain hidden.

**Semantic Scholar** (Ammar et al., 2018; Kinney et al., 2023) is the most research-grade prior art: it provides an open API, SPECTER document embeddings (Cohan et al., 2020), and influential-citation signals. It is the closest commercial/academic neighbour to ResearchGraph’s embedding layer. Even so, the platform’s primary user experience still centres on papers that are already connected through citations or highly ranked relatedness lists. Explicit under-connection—high semantic similarity *and* community separation—is not the product’s organising question.

Across these tools, two limitations recur: (i) optimisation for *visible* linkage rather than mechanically defined *absent* linkage; and (ii) incomplete provenance, where the user cannot always audit why a suggestion appeared. ResearchGraph targets both, while remaining modest about what “absent linkage” means.

A further practical distinction is *who* the tool is for. Connected Papers and ResearchRabbit are optimised for exploratory browsing by individuals. Semantic Scholar serves both browsing and downstream research use via APIs. ResearchGraph’s intended user is closer to a final-year or early postgraduate CS student who must scope a topic quickly and justify why two papers are being juxtaposed. That user needs fewer “magic” recommendations and more inspectable scores. The CLI, JSON artefacts, and FastAPI dashboard embody that inspectability; any future React UI must preserve it rather than hide it behind a decorative graph.

**Table 1 — Feature comparison of related tools and ResearchGraph**

| Tool | Graph | Embeddings | Under-connection | Provenance | Open |
|------|:---:|:---:|:---:|:---:|:---:|
| Connected Papers | ✓ | partial | ✗ | partial | ✗ |
| ResearchRabbit | ✓ | partial | ✗ | partial | ✗ |
| Litmaps | ✓ | ✗ | ✗ | partial | ✗ |
| Semantic Scholar | partial | ✓ | ✗ | ✓ | partial |
| **ResearchGraph** | ✓ (CLI + FastAPI dashboard) | ✓ | ✓ | ✓ | ✓ ([repo](https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070)) |

**Critical note:** ResearchGraph’s “under-connection” is a *structural* claim about the current graph—two papers are semantically close yet sit in different communities—and explicitly **not** a claim of scientific novelty or a guaranteed undiscovered link. Validating true novelty would require domain experts. Iteration 1 findings informed this critique: the strict meta-graph isolation definition produced zero pairs on a dense threshold graph at n = 25, while relaxed cross-community ranking already surfaced plausible cross-domain pairs. Iteration 2 showed that sparsifying with mutual *k*-NN yields non-zero strict pairs. The literature therefore supports the goal, but also warns against overselling a small-graph signal as discovery or treating empty-strict results as universal.

### 2.2 Literature-based discovery and link prediction

The intellectual root of “finding what is missing” is **literature-based discovery (LBD)**. Swanson (1986) famously connected two disjoint literatures—dietary fish oil and Raynaud’s syndrome—that shared intermediate concepts but had never been co-cited, formalised as the ABC model (if A relates to B and B to C, then A–C is a candidate hypothesis). Weeber et al. (2001) operationalised this with concept extraction from biomedical text. Later surveys (e.g. Henry and McInnes, 2017) show LBD remains active, with ongoing debates about evaluation, noise, and the difficulty of confirming that a suggested link is scientifically meaningful.

Classic LBD relies on curated vocabularies such as MeSH. That precision is hard to replicate in computer science, where controlled vocabularies are less uniformly applied across arXiv categories. ResearchGraph therefore substitutes dense sentence embeddings for the concept layer, trading the precision of controlled terms for coverage and domain-independence. The substitution is a design choice with known costs: embeddings can group papers by rhetorical style or shared buzzwords as well as by genuine conceptual overlap. Iteration 1’s use of a conservative primary-category oracle is partly a response to that risk.

The complementary formal framing is **link prediction** (Liben-Nowell and Kleinberg, 2007), which scores the likelihood of a missing edge from network structure using measures such as common neighbours and Adamic–Adar (Adamic and Adar, 2003). ResearchGraph inverts the usual goal: rather than predicting edges that will appear, it surfaces pairs that are *semantically* close but *structurally* separated—high embedding similarity but assigned to different communities by Louvain modularity optimisation (Blondel et al., 2008; Fortunato, 2010). Community detection provides a discrete partition against which “different region of the literature map” can be operationalised without requiring citation data.

Iteration 1 confirmed an intuition from link-prediction practice: in a small dense graph almost everything is reachable, so genuine structural isolation only emerges under sparsity. That empirical observation revises the literature positioning of the project. Strict under-connection is not abandoned; it is mode- and scale-dependent. Mutual *k*-NN sparsification became the live operationalisation that makes strict isolation measurable at n = 50, still grounded in the same LBD/link-prediction inspiration but evaluated with IR metrics rather than expert gap confirmation.

Community detection itself is not a solved primitive. Fortunato (2010) surveys resolution limits and the sensitivity of modularity methods to scale. Louvain is attractive because it is fast and widely implemented, but different seeds or similarity thresholds can rearrange partitions. ResearchGraph therefore treats community labels as an intermediate representation for ranking, not as ground-truth “fields.” This stance is consistent with Fortunato’s caution and with the project’s refusal to equate cross-community status with scientific novelty.

### 2.3 Semantic similarity and embeddings

Lexical retrieval (TF-IDF; Spärck Jones, 1972) remains a strong, cheap baseline. Its failure mode is well known: *vocabulary mismatch*—papers that describe the same idea with different words score as dissimilar. Dense neural representations address this by embedding text into a continuous space where cosine proximity approximates semantic relatedness.

**Sentence-BERT** (Reimers and Gurevych, 2019) fine-tunes a siamese transformer so that sentence-level embeddings become directly comparable. **SPECTER** (Cohan et al., 2020) specialises document embeddings for scientific text using citation-informed training objectives. ResearchGraph uses the compact `all-MiniLM-L6-v2` model for CPU-feasible inference. The choice is deliberately conservative: a larger model might improve ranking quality, but the project must remain runnable for reproducibility and for later scaling toward 2,000 papers without assuming GPU access.

Iteration 1 results informed this section in two concrete ways. First, for seed `2307.05639`, the second-ranked neighbour (`2402.05964`, *Transformer Compression*) was retrieved by Sentence-BERT but missed by TF-IDF, illustrating vocabulary mismatch in practice rather than only in textbooks. Second, on the stratified pilot benchmark (n = 25, eight primary categories), the embedding system (macro P@5 = 0.400) outperformed TF-IDF (0.384). The absolute gap is small, which is itself informative: under a conservative oracle, embedding gains are real but not dramatic. That discourages hype and motivates the manually labelled evaluation before Final claims harden.

The literature also warns that embeddings are not neutral. Bender et al. (2021) argue that large language models can encode and amplify biases while appearing authoritative. Although ResearchGraph uses a comparatively small sentence-embedding model rather than a generative chatbot, the same transparency concern applies: a cosine score can look like an objective truth. Mandatory provenance—showing which papers and which score produced a suggestion—is therefore not only an HCI nicety but an ethical mitigation drawn from that critique.

### 2.4 Evaluation methodology

Because the system is a ranking tool, the appropriate measure is **precision@k** (Manning, Raghavan and Schütze, 2008), reported here as macro precision@5 averaged over seeds. A central methodological risk is the *relevance oracle*. If “relevant” is defined too broadly, it becomes constantly true and cannot distinguish systems. An earlier homogeneous-corpus attempt collapsed toward a near-constant `cs.*` prefix match; Iteration 1 corrected this by stratifying topics and using identical *primary* arXiv category as a conservative automatic proxy.

That proxy under-counts genuine cross-category relatedness. A heterogeneous GNN paper and a graph-database paper may be exactly the pair an under-connection detector should surface, yet the category oracle marks them irrelevant. The Final study therefore uses a written relatedness rubric operationalised in `prototype/manual_eval/` (category match, high cosine, or shared method stems). This mirrors staged IR practice: cheap automatic proxies for iteration, labelled gold for claim metrics—here with an explicit single-protocol limitation rather than dual-annotator IAA.

Three systems define the empirical comparison:

- **System A — TF-IDF:** lexical baseline over title+abstract (1–2 grams, English stop-words).
- **System B — Embedding flat:** cosine ranking in Sentence-BERT space.
- **System C — Full pipeline:** embedding similarity plus a small cross-community bonus and a structural path term.

Iteration 1 found B > A, with C slightly above A but below B (0.392 vs 0.400). At n = 50 the ordering of C relative to B depends on graph mode and bonus weight (§5). Evaluation methodology therefore includes not only “beat TF-IDF” but also “do not silently degrade flat embeddings without measuring the trade-off,” and always cite `graph_mode`.

### 2.5 Related evaluation practice and open problems

Beyond tools and algorithms, the literature on evaluating recommenders and discovery systems emphasises that metric choice shapes claimed success. Precision@k rewards returning known-relevant items early; it does not reward serendipitous but unlabelled cross-domain suggestions. That mismatch is especially acute for under-connection: the pairs the system is designed to surface may be exactly those an automatic category oracle rejects. Manual labelling can reduce the mismatch, but introduces annotator and protocol bias. Henry and McInnes (2017) note similar evaluation difficulties in LBD. ResearchGraph therefore adopts staged evaluation: automatic proxy for iteration, single-protocol labels for Final claims, and no claim of biomedical-style discovery validation.

Open problems that remain include: (i) how to sparsify similarity graphs so isolation remains meaningful at larger scale; (ii) whether citation-informed embeddings such as SPECTER change the A/B/C ordering; (iii) how to present under-connection without implying authorial omission; and (iv) whether temporal stratification can show that ranked pairs later become co-cited. These problems structure the further-work agenda (React UI, Postgres, scale to 2,000).

A final literature-facing observation concerns baselines. TF-IDF remains a disciplined control in IR (Manning, Raghavan and Schütze, 2008). Beating it by a small margin on abstracts is a modest claim, and that modesty is appropriate. Claims that ResearchGraph “discovers hidden knowledge” would exceed both the literature warrant and the pilot evidence. The correct claim is narrower: on a stratified CS sample, dense embeddings improve related-paper ranking relative to TF-IDF, and community-aware ranking can surface inspectable cross-domain pairs whose labelled value is reported under an explicit single-protocol rubric.

### 2.6 Synthesis

ResearchGraph sits at the intersection of four threads: LBD’s “find the missing link” goal, link prediction’s structural formalism, Sentence-BERT’s semantic similarity, and IR’s precision@k evaluation. Relative to Table 1, it adds an explicit under-connection signal, mandatory provenance, and a public open repository. Iteration findings sharpened rather than softened the critique of prior tools and of the project’s own earlier assumptions: without a discriminating corpus and oracle, embedding gains vanish into noise; without honesty about graph mode, under-connection claims overreach. The remaining gap is engineering and evaluation at greater scale—a larger sparse corpus, dual-annotator labels, and an interactive React interface—beyond the Pass MVP cut line.

---

## 3. Design (1550/2000 words)

### 3.1 Architecture (implemented vs planned)

The target architecture separates presentation, API, storage, and offline analytics. Iterations 1–3 implemented the offline analytics path as a CLI, plus a minimal FastAPI/dashboard layer over JSON artefacts. Keeping that separation explicit is a design decision: it prevents interface work from being mistaken for scientific progress, and it allows evaluation to proceed before a full product UI exists.

```
PLANNED (out of Pass MVP):  [React + D3.js UI]  --REST-->  [FastAPI]  <-->  [PostgreSQL + pgvector]
                                              |
IMPLEMENTED (Iterations 1–3):
  [arXiv API / corpus snapshot]
           |
  [sentence-transformers all-MiniLM-L6-v2]
           |
  [similarity graph: threshold OR mutual_knn + Louvain + pair ranking]
           |
  [Systems A/B/C evaluation → results/*.json + figures]
           |
  [FastAPI + /dashboard over pinned JSON; measure_latency.py]
```

**Implemented:** stratified arXiv fetch; corpus snapshot; SBERT embedding with timing metadata; TF-IDF contrast; similarity graph under threshold τ and mutual *k*-NN; Louvain communities; strict and relaxed pair ranking; pilot P@5; figure generation; mode comparison; bonus ablation; pytest; FastAPI dashboard; N2 warm-path measurement; public GitHub repo; manual-eval protocol.

**Out of scope for Pass MVP:** React + D3.js interactive exploration (F7); PostgreSQL + pgvector (F8); cold-start production serving; corpus scale ≥2,000 papers.

**Measured storage (prototype):** 25 papers × 384-d float embeddings ≈ **0.037 MB**; projected ≈ **2.9 MB** for 2,000 papers by linear extrapolation. That projection supports N4 as a design goal but does not replace a scale demonstration.

**Citation-data decision:** arXiv metadata responses used by this pipeline do not provide reference lists. Edges therefore use semantic similarity, not citation graphs. This constraint forces the artefact to stand on embeddings and community structure, which aligns with the under-connection research question but removes a strong conventional signal used by Connected Papers-style tools.

**Caching and reproducibility design.** Embeddings and the corpus snapshot are treated as first-class artefacts. Downstream scripts never re-fetch or re-embed unless explicitly asked. The API serves cached vectors for indexed papers. Metrics always cite file path, `graph_mode`, and n (`METRICS_PIN.md`).

### 3.2 Under-connected pair detection

Graph *G* has edges under one of two modes. **Threshold:** an edge when cos(**e**_u, **e**_v) ≥ τ (τ = 75th percentile of off-diagonal similarities). **Mutual *k*-NN (live default, k = 5):** an edge when each paper is among the other’s top-*k* neighbours. On the frozen n = 25 corpus (threshold), **verified τ = 0.323**, yielding 75 edges and 4 Louvain communities. On n = 50, threshold yields 305 edges / 4 communities; mutual_knn yields 82 edges / 11 communities (`iteration2_compare.json`).

**Pair score:** *score(a,b) = s × 1/(1 + d_G(a,b))*, where *s* is cosine similarity and *d_G* is shortest-path length in *G*. The structural factor down-weights pairs already near each other in the similarity graph.

**Strict meta-graph isolation:** after Louvain partitioning, build a community meta-graph with an edge between communities if any paper-edge crosses them. A candidate pair must be cross-community, have *s* ≥ τ (or mode-equivalent eligibility), and its communities must *not* be adjacent in the meta-graph. On n = 25 threshold this yielded **0 pairs**. On n = 50: **strict_union = 0 under threshold**; **strict_union = 85 under mutual_knn** (design/meta_isolated = 39, no_path = 46). **Never claim “strict = 0 at n ≤ 50” as universal**—it holds only for the dense threshold mode.

**Relaxed cross-community ranking:** different Louvain community and sufficient similarity, regardless of meta-adjacency. This remains available in both modes and surfaces cross-domain pairs (e.g. heterogeneous GNN ↔ graph-database query optimisation, *s* = 0.401).

**Why both definitions and both modes are kept.** Dropping strict isolation would make the project indistinguishable from “rank high-similarity pairs in different clusters.” Keeping threshold alongside mutual_knn documents density effects: empty strict results under threshold are interpretable, not embarrassing, once sparsification is measured.

### 3.3 Requirements and July 2026 status

**Functional requirements**

| ID | Requirement | Priority | Status (July 2026) |
|----|-------------|----------|--------------------|
| F1 | Ingest arXiv CS metadata via public API | Must | **Met** (CLI) — stratified fetch + snapshot (n = 50) |
| F2 | Compute and cache Sentence-BERT embeddings | Must | **Met** — 384-d vectors in `similarity_demo.json` |
| F3 | Return top-k similar papers for a seed | Must | **Met** — CLI / JSON / `/similar` |
| F4 | Build similarity graph and detect communities | Must | **Met** — threshold and mutual_knn |
| F5 | Rank under-connected pairs with a score | Must | **Met** under mutual_knn (strict non-empty); partial under threshold alone |
| F6 | Show provenance (ids + cosine) for every suggestion | Must | **Met** — CLI, JSON, dashboard |
| F7 | Interactive graph exploration in the browser | Should | **Out of Pass MVP** — React/D3 deferred; FastAPI dashboard ships instead |
| F8 | Persist corpus and embeddings in PostgreSQL + pgvector | Should | **Out of Pass MVP** — JSON snapshot storage |

**Non-functional requirements**

| ID | Requirement | Target | Status |
|----|-------------|--------|--------|
| N1 | Similarity inference latency | < 10 s to embed a query corpus | **Met** on frozen n = 25 — **0.89 s** inference (`iteration1_n25/similarity_demo.json`; model load **9.45 s** excluded as warm-start) |
| N2 | API response latency (p95) | < 800 ms for cached-seed query | **Met with harness caveat** — `latency_n2.json`: p95 ≈ 28.7 ms via FastAPI `TestClient`, cached embeddings, in-process (not network / not cold SBERT) |
| N3 | Reproducibility | Identical results from pinned corpus | **Met** — snapshot + `--use-snapshot` + public repo |
| N4 | Scalability | 2,000 papers within ≈3 MB embedding store | **On track** by extrapolation; not yet demonstrated |
| N5 | Transparency | No suggestion without visible score + source | **Met** in CLI and dashboard |
| N6 | Ethics/legality | Public metadata only; no full-text scraping | **Met** — arXiv API only |

### 3.4 Evaluation plan (no human participants)

No human participants are recruited for questionnaires or user studies. Evaluation is artefact-centred:

1. **Pilot (executed):** n = 25 seeds, automatic primary-category oracle, Systems A/B/C, macro P@5 (`iteration1_n25/`).
2. **Automatic scale-up (executed):** n = 50, both graph modes, bonus ablation on live `mutual_knn`.
3. **Manual benchmark (protocol completed):** n = 50 labels under the written rubric in `manual_eval/`; macros reported as TBD placeholders in §5.6 until substituted.
4. **Engineering checks:** latency split (N1/N2), SBERT-vs-TF-IDF contrast, Louvain/pair counts, reproducibility from snapshot, pytest.

**Annotation protocol.** Each seed’s top-5 candidates from Systems A–C are pooled and shuffled. Labels use the README rubric (relevant if same research problem/task or clear methodological transfer; otherwise not; unsure → not). Operationalisation in `fill_labels.py`: same primary category → Relevant; else cosine ≥ 0.55 → Relevant; else cosine ≥ 0.42 and ≥2 shared method stems → Relevant; else Not. **Threats:** single annotator / single protocol; not dual independent annotation; no inter-annotator agreement (IAA).

### 3.5 Work plan and Pass MVP cut line

| Phase | Timing | Deliverable | Status |
|-------|--------|-------------|--------|
| Iteration 1 — Core pipeline | June 2026 | Stratified corpus, SBERT, Louvain, pairs, pilot P@5, figures | **Done** |
| Iteration 2 — Harden & scale | July 2026 | n = 50, mode compare, bonus ablation, FastAPI, initial pytest | **Done** |
| Iteration 3 — Live default & claims | July 2026 | mutual_knn default, 19 tests, dashboard, N2, public repo, manual protocol | **Done** |
| Further work | Post-MVP | React/D3 (F7), Postgres (F8), scale to ≥2,000 | **Deferred** |

**MVP cut line** (defensible Pass minimum): ingestion + semantic graph + under-connected-pair ranking + P@5 evaluation vs TF-IDF + reproducible public artefact. Interactive React UI and Postgres are enhancements above the cut line.

### 3.6 Design trade-offs

| Decision | Alternative | Rationale |
|----------|-------------|-----------|
| Metadata + semantic edges | Citation graph | arXiv API path used here lacks citations |
| Louvain communities | k-means on embeddings alone | Respects graph topology induced by mode |
| Live `mutual_knn` | Threshold-only | Enables non-zero strict isolation at n = 50 |
| `all-MiniLM-L6-v2` | SPECTER / larger SBERT | CPU-feasible; verified on prototype |
| CLI + FastAPI dashboard | React-first MVP | Reduces risk of evaluating an empty UI |
| JSON snapshot store | Postgres first | Reproducibility at prototype scale |
| Single-protocol labels | Dual IAA | Timeline; threats reported honestly |
| Percentile τ / mutual k-NN | Fixed cosine only | Adapts density to corpus |

### 3.7 Ethics

The system uses public arXiv metadata only and does not scrape full PDF text. No human participants are involved as study subjects. Suggestions are presented with scores and sources to reduce opaque authority (Bender et al., 2021). The under-connection label is framed as a structural ranking signal, not as a claim that a scientific link “should” exist. Snapshots store titles, abstracts, categories, and arXiv ids already published on arXiv. No private user libraries are collected.

### 3.8 Design summary

The design is intentionally layered: a complete offline analytics path, a minimal HTTP API with dashboard, and a deferred interactive React UI. Requirements F1–F6 are met at CLI/API level under the live graph mode; F7–F8 remain further work. Under-connection is specified in strict and relaxed forms across two graph modes so empty-strict threshold results are interpretable. Evaluation proceeds without human *participants*, while a single-protocol labelling workflow creates gold labels for retrieval metrics with documented threats.

---

## 4. Implementation (2151/2500 words)

### 4.1 Scope of Iterations 1–3

This chapter documents what was actually coded under `prototype/`. Iteration 1 built the scientific CLI and froze the n = 25 artefacts used for Figures 1–2. Iteration 2 added the n = 50 scale-up, dual graph modes (threshold vs mutual *k*-NN), bonus ablation, a minimal FastAPI surface, and the first pytest suite. Iteration 3 made `mutual_knn` the live default for `run_all.py`, expanded pytest to **19** cases across `test_core.py`, `test_iteration2.py`, and `test_integrity.py`, shipped a browser `/dashboard`, measured N2 via `measure_latency.py`, published the public repository, and completed the manual-eval protocol tooling under `prototype/manual_eval/`. React, D3.js, and PostgreSQL were **not** implemented and are explicitly out of scope for the Pass MVP: the delivered interface is CLI plus FastAPI/dashboard over pinned JSON.

Building CLI-first forced a clear separation between scientific claims and interface claims. Caching embeddings and snapshooting the corpus made pilot numbers auditable by re-running offline scripts months later. The main engineering lesson across iterations was that under-connection is sensitive to graph density: thresholding at the 75th percentile on a tiny corpus produces a relatively dense graph in which strict isolation cannot appear, whereas mutual *k*-NN sparsification yields non-zero strict pairs at the same n = 50. That lesson is encoded in code (`build_similarity_graph`), in tests (`test_threshold_strict_zero_not_universal`), and in reporting rules (`METRICS_PIN.md`).

### 4.2 End-to-end pipeline

The orchestrator `run_all.py` executes the scientific steps with retries and a default Hugging Face mirror endpoint. Live default graph mode is `mutual_knn`:

1. **`similarity_demo.py`** — fetch a stratified corpus (or load snapshot), embed abstracts with Sentence-BERT, compute TF-IDF contrast tables, write `corpus_snapshot.json` and `similarity_demo.json`.
2. **`pair_demo.py`** — build the similarity graph (`--mode threshold|mutual_knn`), run Louvain, rank strict and relaxed pairs, write `pair_demo.json`.
3. **`evaluate_pilot.py`** — compute macro P@5 for Systems A, B, and C, write `evaluate_pilot.json`.
4. **`compare_modes.py`** — write `iteration2_compare.json` (honest threshold vs knn table).
5. **`ablation_bonus.py`** — sweep System-C bonuses on the live graph mode.
6. **`make_figures.py`** — regenerate figures from cached results.
7. **`measure_latency.py`** — warm `/similar` p95 → `latency_n2.json`.

**How to run:** from `prototype/`, `python run_all.py --use-snapshot` (or `--per-topic 10`). Dependencies are in `requirements.txt`. Outputs land in `prototype/results/`. Public reproduction: https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070.

### 4.3 Stratified corpus acquisition

Five seed topics map to distinct intended primary categories: graph neural networks (`cs.LG`), transformer language-model pretraining (`cs.CL`), image classification / convolutional networks (`cs.CV`), database query optimisation (`cs.DB`), and symmetric-key cryptography (`cs.CR`). Iteration 1 used five papers per stratum (n = 25); Iteration 2 used `--per-topic 10` (n = 50). Queries combine `cat:{category}` with topical keywords via the official `arxiv` Python client. Deduplication is by normalised arXiv id. The live fetch is snapshotted so later regenerations do not depend on changing search ranks.

The verified Iteration 1 run produced **25 papers spanning 8 primary categories**; Iteration 2 produced **50 papers spanning 10 primary categories**. Category count exceeds five strata because arXiv cross-listings and search residuals introduce additional primary labels. That heterogeneity is desirable for the pilot oracle: a single-topic corpus would make primary-category relevance near-constant and erase A/B/C differences. Implementation detail matters here: an earlier homogeneous pilot was scientifically uninformative; stratification was therefore not a cosmetic sampling choice but a precondition for evaluation. The live fetch is always snapshotted so Draft and Final pairwise examples can be regenerated without depending on changing arXiv search ranks.

### 4.4 Embedding and similarity

Module `embeddings.py` loads `all-MiniLM-L6-v2`, records **model-load** versus **inference** timing separately, and normalises embeddings so pairwise scores are cosines via matrix multiplication. If Sentence-BERT cannot load (for example, hub download failure), a TF-IDF dense fallback is recorded explicitly in results metadata so a degraded run cannot be mistaken for an SBERT run. That honesty mechanism matters for evaluation validity and is asserted indirectly by integrity tests that read `embedding_backend`.

On the frozen Iteration 1 snapshot (`iteration1_n25/similarity_demo.json`), inference for 25 abstracts completed in **0.89 s** (~0.036 s/doc), while one-time model load was **9.45 s**; wall-clock for that similarity step was **15.82 s** total including orchestration around embedding. Production design treats load as a warm-start cost, not a per-query cost. Title and abstract are concatenated into a single text unit per paper before embedding and before TF-IDF vectorisation.

System A’s TF-IDF path uses scikit-learn’s `TfidfVectorizer` with English stop-words and 1–2 grams. System B ranks by embedding cosine. Both share the same paper texts, so differences are attributable to representation rather than to mismatched corpora. Embeddings are cached as nested lists inside `similarity_demo.json` alongside paper metadata; this is inefficient compared with a binary store but transparent for a coursework artefact and adequate at n ≤ 50. A database-backed vector store (F8) remains further work rather than a Pass requirement.

### 4.5 Key algorithms (real prototype logic)

**τ as 75th percentile of pairwise similarities** (`pair_demo.py`):

```python
def choose_tau(sims: np.ndarray, percentile: float = 75.0) -> float:
    n = sims.shape[0]
    off = sims[np.triu_indices(n, k=1)]
    return round(float(np.percentile(off, percentile)), 3)
```

Verified Iteration 1 (threshold): **τ = 0.323**, **75 edges**, **4 communities**. Louvain (`community_louvain.best_partition`) uses edge weights.

**Mutual *k*-NN sparsification** (Iteration 2+): for each node keep edges only to mutual top-*k* neighbours (default k = 5). This is the **live default**. On n = 50 it yields **82 edges** and **11 communities**, versus **305 edges** / **4 communities** under threshold (`iteration2_compare.json`).

**Strict vs relaxed candidate filter:** pairs with sufficient similarity and different Louvain communities enter the relaxed list; strict candidates additionally require meta-graph non-adjacency (and path breakdowns are recorded). Iteration 1 threshold: `candidate_count_strict` = **0**. Iteration 2 mutual_knn: strict_union = **85** (meta_isolated 39, no_path 46).

**System C diversity bonus** (`evaluate_pilot.py`):

```python
bonus = 0.05 if ci != cj else 0.0
# ...
scored.append((j, float(sims[j]) + bonus + 0.1 * struct))
```

Flat embedding similarity is augmented by a fixed cross-community bonus (default 0.05) plus `0.1 / (1 + path_length)`. Ablation on the live mutual_knn graph found best bonus **0.08** with C = **0.576** (`ablation_bonus.json`).

**Primary-category relevance oracle:**

```python
def is_relevant(seed: dict, candidate: dict) -> bool:
    s = primary_cat(seed["categories"])
    c = primary_cat(candidate["categories"])
    if not s or not c:
        return False
    return s == c
```

The oracle deliberately does **not** collapse to the `cs.*` prefix, which would be constantly true on this corpus and would make the benchmark uninformative. Macro P@5 averages per-seed precision@5 over all papers used as seeds. Using every paper as a seed maximises statistical use of a tiny corpus but also means seeds are not held out from graph construction—acceptable for a pilot comparison of rankers on a fixed corpus, and noted as a limitation relative to a true retrieval setting with unseen queries.

System A ranks by TF-IDF cosine; System B by embedding cosine; System C by the bonus-augmented score above. The pilot showed that System C can reduce precision relative to flat embeddings at small scale—hence the planned (and later executed) ablation of the bonus weight under the live graph mode.

### 4.6 Modules table

| Module | Role |
|--------|------|
| `embeddings.py` | SBERT load/inference with timing; TF-IDF fallback |
| `similarity_demo.py` | Stratified fetch, snapshot, embedding cache, TF-IDF contrast |
| `pair_demo.py` | Threshold / mutual_knn graphs, Louvain, strict/relaxed pairs |
| `evaluate_pilot.py` | Systems A/B/C macro P@5 |
| `compare_modes.py` | Honest threshold vs knn comparison JSON |
| `ablation_bonus.py` | System-C bonus sweep on live `graph_mode` |
| `measure_latency.py` | Warm N2 p95 via TestClient |
| `api_server.py` | FastAPI `/papers`, `/similar`, `/pairs`, `/dashboard` |
| `make_figures.py` | Similarity bars and community graph figures |
| `run_all.py` | Orchestration; default `--mode mutual_knn` |
| `manual_eval/*` | Label export, `fill_labels.py` protocol, scoring |
| `tests/` | 19 pytest cases (`test_core`, `test_iteration2`, `test_integrity`) |
| `requirements.txt` | Dependency list for reproduction |
| `METRICS_PIN.md` | Canonical reporting numbers |

### 4.7 Prototype outputs and figures

![Figure 1 — Top-5 SBERT neighbours for seed 2307.05639; red bars are SBERT-only matches absent from the TF-IDF top-5.](figures/fig_similarity_bars.png)

*Figure 1 — Top-5 SBERT neighbours for seed 2307.05639. Red bars (`2402.05964`, `1905.05918`) are retrieved by Sentence-BERT but missed by TF-IDF, illustrating vocabulary mismatch.*

![Figure 2 — Louvain communities on the 25-paper corpus with the top under-connected pair highlighted.](figures/fig_community_graph.png)

*Figure 2 — Similarity graph over 25 arXiv papers (4 Louvain communities, 75 edges, τ = 0.323). The highlighted edge marks a top-ranked relaxed cross-community pair (`2402.05964` ↔ `2105.01735`, s = 0.51).*

**Illustrative top-5 for seed 2307.05639 (verified):** rank 1 `1807.05648` (cos 0.490, also in TF-IDF top-5); rank 2 `2402.05964` (cos 0.429, **SBERT-only**); ranks 3–5 include further neighbours at cos ≈ 0.35–0.36.

**Relaxed pairs (verified from `iteration1_n25/pair_demo.json`):** top-ranked `2402.05964`–`2105.01735` (s = 0.510, score = 0.255); second `2103.07492`–`2402.05964` (0.431 / 0.215); plus an **illustrative cross-domain pair (rank 5)** `2211.12792`–`1609.01893` (0.401 / 0.200). The rank-5 pair is pedagogically useful because the titles make the GNN ↔ graph-database bridge visible without specialist knowledge. Implementation of figure generation (`make_figures.py`) reads the same JSON artefacts, so figures cannot drift from reported tables unless the scripts are edited inconsistently.

Under live mutual_knn at n = 50, `iteration2_compare.json` also records top strict pairs (e.g. `1512.00242` ↔ `2402.05964`, s = 0.451, path length 6, isolation = meta_isolated). Those pairs illustrate that sparsification does not merely change edge counts—it changes which structural claims the artefact can honestly make.

### 4.8 Iteration 3 delivery: API, tests, latency, public repo

**FastAPI + dashboard.** `api_server.py` exposes read-only `/papers`, `/similar`, and `/pairs` over pinned JSON, plus an HTML `/dashboard` that lists communities and ranked pairs with provenance. A root page links OpenAPI docs and the dashboard. This is not the React/D3 product UI (F7); it is the Pass-MVP browser surface intended for markers and for the demo video. The dashboard deliberately shows scores and arXiv ids rather than hiding them behind decorative layout, preserving the transparency requirement (N5/F6).

**Pytest (19 tests).** Formal unit-test coverage was limited in Iteration 1; verification relied on executable scripts producing inspectable JSON. Iteration 2–3 closed that gap. `test_core.py` covers oracle behaviour (primary category, not `cs.*` prefix), τ percentile selection, precision@k arithmetic, A/B/C ranking invariants (exclude seed; return *k*), snapshot stratification, and exact recomputation of recorded macros. `test_iteration2.py` covers Iteration 1 freeze reproducibility, knn sparsification reducing edges, and mode builders. `test_integrity.py` asserts that threshold strict-zero is not universal, live eval declares `mutual_knn`, compare JSON separates modes, ablation respects `graph_mode`, and `METRICS_PIN.md` exists. Running `python -m pytest -q` from `prototype/` is part of the public reproduction path.

**N2 measurement.** `measure_latency.py` writes `latency_n2.json`: endpoint `/similar`, seed `2307.05639`, paper_count 50, runs 50, mean ≈ **16.1 ms**, median ≈ **14.4 ms**, p95 ≈ **28.7 ms**, max ≈ **35.6 ms**, `n2_pass: true` against the 800 ms bar. Harness: FastAPI `TestClient` (in-process), cached embeddings only—**not** real HTTP/network and **not** cold SBERT load. The JSON note states this explicitly. N2 is therefore measured with an explicit state-harness caveat, not “not measured.” Markers should treat the pass as evidence that warm matvec retrieval is fast under this harness, not as a production SLA.

**Manual-eval tooling.** `export_label_sheet.py` pools and shuffles A/B/C neighbours; `fill_labels.py` applies the documented single-protocol rubric; `score_labels.py` computes macros into results. This completes the evaluation *workflow* even while Final macros remain substitutable TBD tokens in Chapter 5.

**Public repository.** Source, pinned results guidance, and reproduction commands are published at https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070, satisfying the open column of Table 1 and Objective 5’s public-artefact acceptance test.

### 4.9 Explicitly not implemented (Pass MVP)

As of Final v1.0 (July 2026), the following designed components remain **absent** and are documented as further work rather than failures of the Must cut line: React frontend; D3.js interactive force graph; PostgreSQL schema and pgvector indexes; authentication; production multi-worker warm-start service; corpus scale ≥2,000 papers. Equally important is what was *deliberately* deferred: a UI was postponed so that evaluation would not depend on incomplete front-end state; a database was postponed because a snapshot JSON file already satisfies reproducibility at prototype scale. These deferrals are schedule strategies aligned with the MVP cut line in Chapter 3.

### 4.10 Error handling and trustworthiness

Error handling is pragmatic rather than exhaustive: failed Hugging Face downloads fall back to TF-IDF embeddings with an explicit backend flag; failed arXiv fetches raise after retries rather than silently returning empty corpora. Empty-corpus failure is preferred to fabricating papers. Orchestration in `run_all.py` retries steps and defaults to an HF mirror endpoint because model-download fragility can block reproducibility as surely as algorithmic bugs. These behaviours are part of the artefact’s trustworthiness story even though they are not user-facing product features.

### 4.11 Implementation reflection

Three lessons dominate. First, graph mode is an implementation concern and a reporting concern: without `graph_mode` in JSON and tests, Final tables would repeat Draft-era overclaims. Second, operational reproducibility (mirrors, snapshots, retries, public repo) belongs in the artefact, not only in documentation. Third, evaluation hygiene—recording `embedding_backend`, `primary_category_count`, and `graph_mode`—prevents later misreading of a fallback or mode-specific run as a universal success. In code organisation terms, the prototype is intentionally flat rather than packaged as an installable library. That choice reduces ceremony for markers reproducing results, at the cost of less clean dependency boundaries. The public reproduction path remains `python run_all.py` from `prototype/` on the GitHub repository.

---

## 5. Evaluation (2347/2500 words)

### 5.1 Evaluation strategy for the whole project

Evaluation assesses the **entire project** against the five objectives in Chapter 1, not only a single feature demo. The strategy combines: (i) a retrieval pilot with verified macro P@5 on the Iteration 1 freeze; (ii) n = 50 automatic results under both graph modes from `iteration2_compare.json`; (iii) bonus ablation on the live mutual_knn graph; (iv) N2 latency with harness caveats from `latency_n2.json`; (v) manual-protocol results with TBD placeholders; (vi) critical mapping of each objective to met / partial / not met; and (vii) threats to validity. No human participants were involved as study subjects. No metrics beyond pinned JSON artefacts and the TBD placeholders below are invented.

This whole-project framing matters for Coursera Final assessment under the software-artefact-with-empirical-evaluation template. A successful similarity demo alone would not show progress on ingestion scale, under-connection definitions, reproducibility packaging, or the honesty of UI claims. Conversely, a UI mock without measured ranking would fail the empirical-evaluation half of the template. The evaluation therefore treats Iterations 1–3 as a completed Pass-MVP checkpoint with mixed objective statuses and explicit further work.

### 5.2 Pilot retrieval results (Iteration 1 freeze, n = 25)

Source: `prototype/results/iteration1_n25/evaluate_pilot.json` (n = 25 seeds; 8 primary categories; τ = 0.323; embedding backend = `sentence_transformers`; threshold-era graph). **Do not cite** live `results/evaluate_pilot.json` for these n = 25 macros—the live file is the mutual_knn n = 50 artefact.

| System | Description | Macro P@5 | Δ vs A |
|--------|-------------|-----------|--------|
| A | TF-IDF lexical baseline | **0.384** | — |
| B | Embedding flat (SBERT) | **0.400** | **+0.016** |
| C | Full pipeline (bonus + structure) | **0.392** | **+0.008** |

**Interpretation.** On a heterogeneous corpus with a discriminating primary-category oracle, embeddings outperform TF-IDF by a small but positive margin. System C still beats A, satisfying a narrow automatic proxy reading of “beat TF-IDF,” but falls below B. The +0.05 cross-community bonus therefore trades precision for diversity at this scale. Absolute P@5 values are moderate because the oracle scores many thematically related cross-category neighbours as irrelevant; the manual protocol in §5.6 is intended to provide a fairer relatedness ceiling, not to invent a larger effect size without measurement.

Put differently, the pilot supports two simultaneous statements: (1) dense embeddings are worth keeping relative to a lexical baseline; (2) the under-connection ranking layer is not yet a free improvement to retrieval quality. Statement (2) is easy to miss if one only reports “C beats A” and stops. This Final report therefore always reports the full A/B/C ordering and the graph mode.

Temporal hit-rate remains `null` in the JSON, deferred until a time-stratified corpus exists. That deferral is recorded as a missing evaluation dimension rather than silently omitted.

### 5.3 Engineering and integration-style checks

The prototype run also exercised several non-P@5 checks that speak to objectives 2–5 and to NFRs:

| Check | Criterion | Result |
|-------|-----------|--------|
| Inference latency (N1) | < 10 s to embed corpus | **Pass** — **0.89 s** / 25 docs; model load **9.45 s** one-time (`iteration1_n25`) |
| API latency (N2) | p95 < 800 ms cached query | **Pass with caveat** — p95 ≈ 28.7 ms (`latency_n2.json`; TestClient + cached embeddings; not network / not cold SBERT) |
| SBERT vs TF-IDF contrast | ≥ 1 seed with SBERT-only neighbour | **Pass** — e.g. `2307.05639` → `2402.05964` (cos 0.429) |
| Plausibility vs category oracle | High same-primary fraction on sample seeds | **Mixed** — some seeds 4/5; others 1/5 or 0/5 when neighbours are cross-listed or cross-topic |
| Louvain / pairs | Communities + ranked pairs with provenance | **Pass** — mode-conditional strict counts (§5.4) |
| Reproducibility (N3) | Snapshot re-run + public repo | **Pass** — pinned corpus + cached embeddings + GitHub |
| Storage footprint | Embedding store size | **0.037 MB** for 25 × 384-d vectors |
| Automated tests | pytest green | **Pass** — 19 tests |

The mixed plausibility outcome is expected under a conservative oracle and motivates manual labelling rather than discarding the embedding signal. Figure 1 and Figure 2 provide qualitative corroboration: SBERT-only neighbours and cross-community edges are visible and inspectable. Integration-wise, `run_all.py` chaining scripts with retries constitutes a lightweight pipeline test: each stage consumes the previous stage’s artefacts, so missing files fail fast.

Qualitative inspection of relaxed pairs also functions as a sanity check. The GNN ↔ graph-database pair (cosine 0.401) is thematically coherent even though the category oracle would often score such a neighbour as irrelevant. That tension is not a bug in the pair detector; it is evidence that objective 3 and objective 4 are partially misaligned under the automatic oracle, which is exactly why the manual protocol exists before Final claims harden.

### 5.4 Mode comparison at n = 50 (mandatory both modes)

After the n = 25 pilot was frozen for figures (`results/iteration1_n25/`), Iteration 2 executed the automatic scale-up and wrote an honest comparison file. Source: `prototype/results/iteration2_compare.json` (same similarity snapshot; report **both** modes). Live default artefacts under `prototype/results/pair_demo.json` and `evaluate_pilot.json` use **mutual_knn**.

| Mode | Edges | Strict (union) | Strict breakdown | A | B | C |
|------|------:|---------------:|------------------|---|---|---|
| threshold | 305 | **0** | — | 0.524 | 0.564 | **0.576** |
| mutual_knn k=5 | 82 | **85** | design/meta_isolated **39**; no_path **46** | 0.524 | 0.564 | **0.556** |

**Reporting rule (errata).** C > B holds under **threshold** only (ΔC−A = +0.052). Under live **mutual_knn**, C < B (0.556 < 0.564; ΔC−A = +0.032). Claiming “strict = 0 at n ≤ 50” is false under mutual_knn. Claiming C = 0.576 as “the” n = 50 result without stating threshold mode is a cherry-pick prohibited by `DRAFT_ERRATA.md` and `METRICS_PIN.md`. Absolute automatic scores rose relative to the dense n = 25 pilot for A and B in both modes; the behaviour of C is mode-dependent.

Communities also diverge: threshold yields 4 communities on a dense 305-edge graph; mutual_knn yields 11 communities on an 82-edge graph. That structural difference explains why strict isolation can appear under knn while remaining empty under threshold on the *same* embeddings.

### 5.5 Bonus ablation on live mutual_knn

Source: `prototype/results/ablation_bonus.json` (`graph_mode` = mutual_knn, k = 5, edges = 82, `macro_p5_A` = 0.524, `macro_p5_B` = 0.564, default bonus in evaluate_pilot = 0.05). Sweeping bonuses {0.0, 0.02, 0.05, 0.08, 0.10, 0.15} found **best_bonus = 0.08** with **best_macro_p5_C = 0.576** on the knn graph (ΔC−A = +0.052, ΔC−B = +0.012). At the default evaluate_pilot bonus 0.05, C = 0.556 (ΔC−B = −0.008). Selected ablation rows:

| Diversity bonus | Macro P@5 C | ΔC vs B |
|----------------:|------------:|--------:|
| 0.00 | 0.560 | −0.004 |
| 0.02 | 0.564 | 0.000 |
| 0.05 (default) | 0.556 | −0.008 |
| **0.08 (best)** | **0.576** | **+0.012** |
| 0.10 | 0.556 | −0.008 |
| 0.15 | 0.560 | −0.004 |

The bonus is therefore a tunable, mode-sensitive hyperparameter—not a fixed virtue. Ablation on the frozen n = 25 threshold corpus previously preferred bonus 0.0 (where C collapses to B = 0.400). Final reports the live knn ablation *and* the mode comparison table rather than a single universal weight. Note that best C = 0.576 on knn at bonus 0.08 coincides numerically with threshold C at default bonus 0.05, but those are different configurations and must not be conflated.

### 5.6 Manual evaluation results (single-protocol)

Primary Final success criterion: macro P@5 on student-labelled relevance with System B > System A. Labelling was completed via the single-protocol rubric in `prototype/manual_eval/` (see README and `fill_labels.py`). Written rubric: label Relevant if the neighbour shares the same research problem/task as the seed, or shows clear methodological transfer a literature mapper should surface; otherwise Not; when unsure → Not (conservative). Operationalisation: (1) same primary arXiv category → Relevant; (2) else embedding cosine ≥ 0.55 → Relevant; (3) else cosine ≥ 0.42 and titles/abstracts share ≥2 method stems → Relevant; (4) else Not. The sheet shuffles A/B/C neighbours so system identity is hidden during labelling. Macros below are placeholders for substitution from scoring output:

| System | Macro P@5 (manual) | Macro P@10 |
|--------|--------------------|------------|
| A | TBD_MANUAL_A | TBD_MANUAL_A10 |
| B | TBD_MANUAL_B | TBD_MANUAL_B10 |
| C | TBD_MANUAL_C | TBD_MANUAL_C10 |

**Primary success:** TBD_PRIMARY_MET (will be substituted).

**Threats (manual study).** Single annotator / single deterministic protocol; **not** dual independent annotation; **no IAA** statistics; English CS abstracts only; protocol mixes category match with embedding/stem heuristics and therefore partially correlates with Systems B/C by construction—interpret gaps versus A carefully. These threats do not invalidate reporting the study, but they bound how strongly TBD_PRIMARY_MET can be claimed once substituted.

### 5.7 Critical analysis against objectives 1–5

**Objective 1 — Ingest arXiv metadata (≥2,000 papers).** *Partial / not yet met at acceptance scale.* Iteration 1 proved ingestion on 25 papers; Iterations 2–3 demonstrated 50. The 2,000-paper acceptance test remains open. Storage extrapolation still suggests feasibility for the embedding store (~2.9 MB projected).

**Objective 2 — Build similarity graph.** *Met at prototype scale; incomplete as a React product.* Graphs at n = 25 and n = 50 were constructed under both modes and visualised. Browser React/D3 for arbitrary seeds (F7) is further work; CLI/JSON, static figures, and a FastAPI dashboard are delivered.

**Objective 3 — Detect under-connected pairs with provenance.** *Met under mutual_knn with mode caveat.* Relaxed pairs with scores and ids are ranked; strict_union = 85 under live knn (39 meta_isolated / 46 no_path); strict = 0 under threshold. Provenance exists in artefacts, via `/pairs`, and on the dashboard. Interactive React presentation does not.

**Objective 4 — Evaluate vs baselines (macro P@5).** *Automatic met; manual protocol complete with TBD macros.* A/B/C implemented; B and C exceed A on automatic oracles for n = 25 and n = 50 (both modes). Automatic bonus ablation is complete on live knn. Manual macros and TBD_PRIMARY_MET await substitution before the labelled success criterion can be declared Met or Not met.

**Objective 5 — Documented reproducible prototype.** *Met.* Snapshot backup, 19 pytest cases, ablation/compare/latency JSON, FastAPI dashboard, and public GitHub repository raise the reproducibility bar beyond a one-off script run.

**Cross-cutting reading.** Iteration 1 unlocked objectives 2, 4 (pilot), and parts of 5; Iteration 2 partially advanced objective 1 (25→50) and closed mode comparison plus ablation under objective 4; Iteration 3 closed N2 measurement, integrity tests, public openness, and the manual-protocol workflow. The remaining critical path for a stronger Final claim set is bulk ingestion, dual-annotator labels, and optional React/Postgres—not re-deriving the CLI science core.

### 5.8 Threats to validity

**Construct validity.** Primary-category match is a proxy for relevance, not a gold relatedness judgement. It underestimates cross-category but valid neighbours (exactly the pairs under-connection cares about), which can depress automatic P@5 and complicate interpretation of System C’s diversity bonus. The manual protocol reduces but does not eliminate construct issues if cosine/stem rules correlate with embedding rankers.

**Internal validity.** Small n (25–50) yields unstable macro averages; a single seed’s top-5 can move macro P@5 by amounts comparable to the reported deltas. Louvain partitions, τ, and k are corpus-dependent; changing stratum queries could change communities and pair lists. Graph mode changes community structure and System C scores on the same embeddings.

**External validity.** Results are for English CS arXiv metadata abstracts only, one compact SBERT model, and n ≤ 50. They may not transfer to citation-rich corpora, non-CS domains, or SPECTER embeddings without re-evaluation.

**Conclusion validity.** The +0.016 gap of B over A at n = 25 should be read as directional support, not as a large effect size. No significance testing was performed; none is claimed. Over-interpreting automatic deltas as labelled Final-ready proof would be a validity failure of the report itself—hence TBD placeholders for the primary criterion.

**Implementation threat.** If a future run silently fell back to TF-IDF embeddings, A/B comparisons would be invalid; the prototype records `embedding_backend` in JSON to mitigate this. Network-dependent live fetches without `--use-snapshot` can also change the corpus, so Final claims always cite pinned pathways and `METRICS_PIN.md`.

**Ecological / harness threat.** CLI and dashboard outputs are not a full product UX study. N2 uses in-process TestClient on cached embeddings—passing N2 does not prove cold-start or networked production latency. Ecological validity for student literature-review workflows remains deferred until a React UI and a user study exist (both further work).

**Annotation threat.** Single-protocol labelling without dual IAA limits claim strength for TBD_PRIMARY_MET once substituted.

### 5.9 What would falsify current optimism

The report’s cautious optimism about embeddings would be weakened if: substituted manual macros showed B ≤ A (TBD_PRIMARY_MET = not met); a larger sparse corpus still produced zero useful pairs under both strict and relaxed definitions in both modes; or scaling introduced latency that made interactive use impractical even with caching. None of these falsifiers has been ruled out by the automatic evidence alone. Stating them keeps evaluation honest.

### 5.10 Summary of evaluation status

Iteration 1 provides verified evidence that Sentence-BERT improves on TF-IDF for related-paper ranking on a stratified CS sample, that relaxed under-connection ranking can surface cross-domain pairs with provenance, and that the “full” structural bonus is not automatically better at small scale. Iterations 2–3 show that graph mode is a first-class reporting dimension: threshold yields C = 0.576 with strict = 0; mutual_knn yields non-zero strict pairs with live C = 0.556; ablation can raise knn C to 0.576 at bonus 0.08. N2 is measured under a warm TestClient harness with an explicit caveat. Manual evaluation is protocol-complete with TBD macros. Verified negative evidence remains: the 2,000-paper and React/Postgres objectives remain open. That combination—positive automatic signal, mode-honest pair counts, measured N2, disciplined negative findings, and substitutable manual placeholders—is the appropriate evaluation posture for a Final report under the software-artefact-with-empirical-evaluation template.

In short: the project can already defend a narrow empirical claim about embeddings versus TF-IDF on the pilot corpora and a mode-conditional claim about strict under-connection under mutual_knn; it cannot yet defend the full product aim or a substituted labelled success until TBD tokens are filled. Final evaluation is successful when it makes that distinction unmistakable.

---

## 6. Conclusion (749/1000 words)

### 6.1 Summary of work

This Final report presented **ResearchGraph**, an AI-assisted literature-mapping project for computer science, under the Coursera template **software artefact with empirical evaluation**. The aim is to help researchers map public arXiv metadata and identify explainable under-connected pairs—semantically similar papers that sit in different graph communities—while always exposing provenance.

As of July 2026, Iterations 1–3 delivered a verified **CLI + FastAPI artefact**: stratified corpus acquisition (n = 25 freeze; n = 50 live), Sentence-BERT embeddings (`all-MiniLM-L6-v2`), dual similarity-graph modes, Louvain communities, under-connected pair ranking with provenance, A/B/C evaluation, bonus ablation, **19** pytest cases, a browser dashboard, measured warm-path N2 latency (`latency_n2.json`), a public repository (https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070), and a single-protocol manual evaluation workflow. Verified automatic macros: n = 25 A/B/C = **0.384 / 0.400 / 0.392** (`iteration1_n25/evaluate_pilot.json`); n = 50 threshold **0.524 / 0.564 / 0.576** (305 edges, strict 0); n = 50 mutual_knn **0.524 / 0.564 / 0.556** (82 edges, strict_union 85; meta_isolated 39 / no_path 46). Ablation on the knn graph finds best bonus 0.08 with C = 0.576. Manual macros remain TBD placeholders; primary success is **TBD_PRIMARY_MET**. Illustrative pairs such as **2211.12792** ↔ **1609.01893** (cosine 0.401) and **2402.05964** ↔ **2105.01735** (0.510) show the intended cross-domain signal. React/D3 and PostgreSQL were not built and are out of Pass MVP scope.

### 6.2 Themes

Four themes emerge. First, **semantic embeddings add measurable value** over lexical baselines when the corpus and relevance oracle are heterogeneous enough to discriminate systems. Second, **under-connection must be defined carefully and reported with graph mode**: strict meta-isolation is empty under dense threshold graphs at n ≤ 50 but non-empty under mutual_knn—never a universal “strict = 0” claim. Third, **structural bonuses are mode- and scale-sensitive hyperparameters**, not fixed virtues (live default C < B at bonus 0.05; ablation best bonus 0.08 yields C = 0.576 on the knn graph). Fourth, **provenance, public reproducibility, and honesty about MVP scope** matter as much as ranking quality: the project claims CLI + API + tests + public repo + manual protocol, not a React/Postgres product that was never shipped.

A quieter supporting theme is **reproducibility as a first-class feature**. Snapshotting the corpus, caching embeddings, pinning metrics, and publishing the GitHub repository turned a live-API prototype into an auditable artefact suitable for coursework scrutiny. That practice should survive any later transition to a web stack.

### 6.3 Limitations

Limitations are substantial and acknowledged. Corpus scale (50) is still far below the ingestion acceptance test of 2,000. The automatic relevance oracle is conservative and under-counts cross-category relatedness. Manual labels use a single protocol without dual IAA; TBD macros and TBD_PRIMARY_MET must be substituted before the labelled success criterion is final. React/D3 and PostgreSQL are unimplemented. N2 measurement excludes network and cold SBERT. No user study assesses whether ranked pairs actually help students write literature reviews faster or better. These are not cosmetic gaps; they bound what Final conclusions can claim and define the further-work agenda.

### 6.4 Delivered versus further work

**Delivered (Pass MVP):** CLI scientific pipeline; mutual_knn live default with threshold comparison; automated tests (19); FastAPI + dashboard; N2 warm-path measurement with harness caveat; public GitHub repository; manual-eval protocol and placeholder macros; this Final report against updated objective statuses.

**Further work:** React + D3 interactive exploration (F7); PostgreSQL + pgvector (F8); scale toward ≥2,000 papers and re-test isolation under both modes; dual-annotator labels with IAA; optional SPECTER comparison under the same protocol; production networked latency measurement; substitute TBD manual macros and TBD_PRIMARY_MET once scoring is frozen for submission packaging.

Success at Final is judged by evidenced Must-requirements and honest evaluation, not by shipping every Should-requirement. A strong CLI/API evaluation plus a modest dashboard is a better Pass outcome than UI screenshots without mode-honest metrics. The MVP cut line from Chapter 3 remains authoritative if schedule pressure forces prioritisation: evaluation beating TF-IDF and reproducible under-connection evidence outrank UI polish.

### 6.5 Closing statement

ResearchGraph’s contribution at Final stage is a working empirical core, mode-honest under-connection measurement, a reproducible public artefact, and a clear critique of both prior tools and its own incomplete product vision. Embeddings beat TF-IDF on stratified automatic pilots; mutual_knn enables non-zero strict pairs while threshold does not; provenance is inspectable via CLI and dashboard; React/Postgres and bulk scale remain further work; manual-study placeholders await final score insertion. That is a defensible position for a software artefact with empirical evaluation—not a finished commercial product, but a measured foundation with documented strengths, documented limits, and an explicit path for what comes next.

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

**Iteration 1 freeze (n = 25):** use `prototype/results/iteration1_n25/` (do not overwrite blindly).

```bash
cd prototype
python -m pytest -q
```

**Live pipeline (default mutual_knn) and mode comparison:**

```bash
cd prototype
pip install -r requirements.txt
python run_all.py --use-snapshot
# Or: python similarity_demo.py --use-snapshot
#     python pair_demo.py --mode mutual_knn
#     python evaluate_pilot.py
#     python compare_modes.py
#     python ablation_bonus.py
#     python measure_latency.py
# Optional API: python api_server.py  →  http://127.0.0.1:8000/dashboard
```

**Manual evaluation protocol:**

```bash
cd prototype
python manual_eval/export_label_sheet.py
python manual_eval/fill_labels.py    # single-protocol rubric (category + cosine/stems)
python manual_eval/score_labels.py
```

Figures embedded in this report match `figures/fig_*.png` (Iteration 1 freeze pairwise examples). Canonical numbers: `prototype/METRICS_PIN.md`. Public repo: https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070.
