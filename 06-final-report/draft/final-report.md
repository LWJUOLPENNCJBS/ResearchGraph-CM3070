# ResearchGraph: AI-Assisted Literature Mapping for Computer Science
## Final Report

**Module:** CM3070 Computer Science Final Project  
**Institution:** University of London / Coursera  
**Student:** Weijie Li  
**Date:** July 2026  
**Version:** Final v2.0 (First-band elevation)
**Public repository:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Project template:** Software artefact with empirical evaluation  
**Reproducibility:** n=25=`iteration1_n25/`; n=50=`iteration2_n50/`; live n=200=`iteration3_n200/` + `results/`. Compare=`iteration2_compare.json`. Manual=`manual_eval_macros.json`. UI=`/dashboard`. See `METRICS_PIN.md`.

---

## 1. Introduction (936/1000 words)

### 1.1 Motivation and problem

A student beginning a computer science project must quickly learn how sub-topics relate, which papers are central, and which conceptual links remain weakly represented in the visible literature. Manual review is slow and depends on prior field knowledge. Meanwhile, public preprint volume on arXiv continues to grow faster than unaided reading can sustain (arXiv, 2024). The practical consequence is not merely unread papers, but missed *relations*: two lines of work may share structure or vocabulary of ideas without sharing an obvious citation neighbourhood.

Tools such as Connected Papers (2020), ResearchRabbit (2021), Litmaps (2021), and Semantic Scholar (2024) excel at surfacing neighbourhoods around a seed paper. They emphasise what is *already connected*, offering little structured guidance about pairs that are semantically related yet structurally distant, and often lack transparent provenance for each suggestion (Bender et al., 2021). For a researcher scoping a new interdisciplinary topic—for example, graph machine learning meeting graph databases—the absence of an explicit “under-connection” signal is a practical gap. Existing maps optimise for visibility of known linkage; this project asks whether a mechanically defined signal of *absent* linkage, paired with mandatory evidence, can be built and evaluated as a software artefact.

### 1.2 Project concept

**ResearchGraph** is an AI-assisted literature-mapping system for computer science. It ingests public arXiv CS metadata, computes Sentence-BERT embeddings (Reimers and Gurevych, 2019), builds a similarity graph, detects Louvain communities (Blondel et al., 2008), and ranks *under-connected pairs*: papers that are semantically similar yet assigned to different communities. Every suggestion carries mandatory provenance (source arXiv identifiers and similarity scores). The intellectual framing draws on literature-based discovery and link prediction without claiming that a ranked pair is scientifically “novel.”

The intended full product was a web application: PostgreSQL with vector storage, a FastAPI backend, and a React + D3.js interactive graph. This Final report uses the Coursera template **software artefact with empirical evaluation**. As of July 2026, Iterations 1–4 delivered a verified CLI core, pytest, FastAPI, an interactive **D3 `/dashboard`**, a frozen **n=200** corpus, and labelled primary-success metrics. PostgreSQL persistency and a separate React SPA remain deferred; the report claims interactive exploration via D3-in-FastAPI, not a production React/Postgres stack.

### 1.3 Aims, objectives, and acceptance tests

**Aim:** Design, build, and empirically evaluate a software artefact that helps CS researchers map literature and identify explainable under-connected pairs using only public metadata.

**Primary success criterion (Final):** Macro P@5 on a **manually labelled** set must exceed TF-IDF (System A). **Met** on n=200: A=0.738, B=0.863, C=0.847 (ΔB−A=+0.125). Protocol labels + stricter 100-row audit (7 flips). Threats: single protocol, not dual IAA.

**Draft / pilot proxy criterion:** On an automatic primary-category oracle, Systems B and C should exceed A. This proxy is **met** on the frozen Iteration 1 pilot (n = 25: B 0.400 > A 0.384; C 0.392) and on the n=200 automatic run under live mutual_knn (B 0.694 > A 0.606; C 0.679). Labelled Final success is met with Δ=+0.125. Always state graph mode.

| # | Objective | Acceptance test | Status (July 2026) |
|---|-----------|-----------------|--------------------|
| 1 | Ingest arXiv metadata | Stratified ingest + storage extrapolation (2,000 reframed) | **Partial→strong** — live **n=200**; not 2,000 |
| 2 | Build similarity graph | Graph + communities + interactive map | **Met** — n=200 knn (281 edges, 40 communities) + D3 `/dashboard` |
| 3 | Detect under-connected pairs | Provenance + score + UI highlight | **Met** — strict_design=386; `/pairs` + dashboard |
| 4 | Evaluate vs. baselines | Macro P@5 A–C | **Met** — auto B>A; manual B=0.863>A=0.738; dual ablations |
| 5 | Documented, reproducible artefact | Pipeline + public repo + interactive UI | **Met** — pytest 23; GitHub; D3 dashboard |

### 1.4 Honest project status

Iteration 1 (June 2026) delivered the scientific CLI core. Iteration 2 (July 2026) added pytest, a 50-paper automatic scale-up, diversity-bonus ablation, and a minimal FastAPI wrapper. As of Final v2.0, the artefact is CLI + tests + FastAPI + **interactive D3 map**, public repo, automatic eval at n=200, and labelled primary success. Postgres remains further work. Snapshots cover n=25/50/200.

### 1.5 Observed user scenario (from prototype output)

On the stratified corpus, two illustrative cross-community pairs emerged. Seed paper **2211.12792** (*MECCH: Metapath Context Convolution-based Heterogeneous Graph Neural Networks*) and **1609.01893** (*Query Optimization Techniques in Graph Databases*) were flagged as a relaxed under-connected pair with cosine similarity **0.401**. The papers come from different sub-fields (graph machine learning vs. graph databases) yet share an underlying graph-structure theme—precisely the cross-domain signal the tool is meant to surface when a student is scoping a project that sits between communities.

A second high-ranked pair, **2402.05964** (*A Survey on Transformer Compression*) ↔ **2105.01735** (*HerBERT*), with cosine **0.510**, illustrates related language-model work sitting in different Louvain communities. In both cases the researcher receives identifiers and scores rather than an opaque “related” label. At Final, the same provenance-first scenario is available in three forms: CLI/JSON artefacts for audit, static figures for the written report, and the interactive D3 `/dashboard` for seed-focused exploration with under-link highlighting. The browser path does not replace the frozen metrics; it makes the same evidence inspectable without opening raw JSON.

### 1.6 Report structure

Chapter 2 reviews related tools, literature-based discovery, embeddings, and evaluation practice, revised in light of Iteration 1 findings and the n=200 elevation. Chapter 3 presents architecture, requirements, and an updated work plan that distinguishes delivered D3 exploration from deferred Postgres. Chapter 4 documents Iterations 1–4 (including the interactive map). Chapter 5 evaluates automatic and labelled results at n=200 with threats to validity. Chapter 6 concludes with limitations and further work.

---

## 2. Literature Review (2188/2500 words)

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
| **ResearchGraph** | ✓ (CLI + D3 `/dashboard`) | ✓ | ✓ | ✓ | ✓ |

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

That proxy under-counts genuine cross-category relatedness. A heterogeneous GNN paper and a graph-database paper may be exactly the pair an under-connection detector should surface, yet the category oracle marks them irrelevant. The Final study therefore used protocol-assisted relatedness labels over the n=200 seed set, with a stricter 100-row audit sample, rather than relying on the automatic oracle alone. This mirrors standard IR practice: cheap automatic proxies for iteration, costly human-style gold standards for final claims. Dual-annotator inter-annotator agreement remains further work; the report therefore treats labels as protocol-bound rather than as an unassailable gold standard.

Three systems define the empirical comparison:

- **System A — TF-IDF:** lexical baseline over title+abstract (1–2 grams, English stop-words).
- **System B — Embedding flat:** cosine ranking in Sentence-BERT space.
- **System C — Full pipeline:** embedding similarity plus a small cross-community bonus and a structural path term.

Iteration 1 found B > A, with C slightly above A but below B (0.392 vs 0.400). At Final scale (n=200, mutual k-NN), the automatic ordering remains B > C > A (0.694 / 0.679 / 0.606), and the labelled ordering is likewise B > C > A (0.863 / 0.847 / 0.738). That pattern is a literature-relevant finding: combining structural diversity with ranking is not automatically an improvement. The under-connection machinery can inject diversity at a precision cost, so bonus weight must be treated as a tunable hyperparameter. Evaluation methodology for this project therefore includes not only “beat TF-IDF” but also “do not silently degrade flat embeddings without measuring the trade-off.” Ablation JSON artefacts (`ablation_bonus.json`, `ablation_manual.json`) make that trade-off auditable rather than rhetorical.

### 2.5 Related evaluation practice and open problems

Beyond tools and algorithms, the literature on evaluating recommenders and discovery systems emphasises that metric choice shapes claimed success. Precision@k rewards returning known-relevant items early; it does not reward serendipitous but unlabelled cross-domain suggestions. That mismatch is especially acute for under-connection: the pairs the system is designed to surface may be exactly those an automatic category oracle rejects. Manual labelling can reduce the mismatch, but introduces annotator bias and cost. Henry and McInnes (2017) note similar evaluation difficulties in LBD, where confirming a suggested link may require expert reading that exceeds a student project’s resources. ResearchGraph therefore adopts a staged evaluation: automatic proxy for Draft, manual labels for Final, and no claim of biomedical-style discovery validation.

Open problems that remain after the elevated MVP include: (i) how to sparsify similarity graphs so strict isolation remains meaningful without arbitrary hard thresholds—mutual k-NN helps at n=200 but is itself a hyperparameter; (ii) whether citation-informed embeddings such as SPECTER change the A/B/C ordering on the same frozen corpus; (iii) how to present under-connection without implying authorial omission or “missed citations”; (iv) whether temporal stratification can show that ranked pairs later become co-cited or co-mentioned; and (v) whether dual-annotator labels would shrink or reverse the labelled ΔB−A. These problems are acknowledged rather than solved here; they structure the further-work agenda without undermining the measured Final claims.

A final literature-facing observation concerns baselines. TF-IDF is sometimes dismissed as obsolete, yet it remains a disciplined control in IR (Manning, Raghavan and Schütze, 2008). Beating it by a small margin on abstracts at n=25 was a modest claim; beating it by a larger margin on labelled n=200 (Δ=+0.125 for B over A) is stronger but still bounded to English CS arXiv metadata and one compact embedding model. Claims that ResearchGraph “discovers hidden knowledge” would exceed both the literature warrant and the evidence. The correct claim is narrower: on stratified CS samples, dense embeddings improve related-paper ranking relative to TF-IDF under both automatic and protocol-assisted oracles, and community-aware ranking can surface inspectable cross-domain pairs whose value is evidenced by scores and UI provenance rather than by novelty rhetoric.

### 2.6 Synthesis

ResearchGraph sits at the intersection of four threads: LBD’s “find the missing link” goal, link prediction’s structural formalism, Sentence-BERT’s semantic similarity, and IR’s precision@k evaluation. Relative to Table 1, it adds an explicit under-connection signal and mandatory provenance, now inspectable in both CLI artefacts and the D3 `/dashboard`. Iteration 1 sharpened rather than softened the critique of prior tools and of the project’s own earlier assumptions: without a discriminating corpus and oracle, embedding gains vanish into noise; without honesty about strict versus relaxed definitions, under-connection claims overreach. Iterations 2–4 closed the most urgent evaluation and interface gaps at n=200 while leaving Postgres, dual IAA, and ≥2,000-paper ingest as further work. The remaining gap is therefore less “is the idea coherent?” than “how far can the same evidence-first design scale under stronger annotation and storage discipline?”

---

## 3. Design (1903/2000 words)

### 3.1 Architecture (implemented vs planned)

The target architecture separates presentation, API, storage, and offline analytics. Iteration 1 implemented only the offline analytics path as a CLI. Keeping that separation explicit is a design decision: it prevents interface work from being mistaken for scientific progress, and it allows evaluation to proceed before a UI exists.

```
ELEVATED MVP:  [D3 force graph in FastAPI `/dashboard`]  --REST-->  [FastAPI]
                         |                                         |
                         +---- /graph /similar /pairs /metrics ----+
                                              |
                   [cached embeddings + corpus snapshots (JSON)]
                                              |
PLANNED FURTHER:  [React SPA]  /  [PostgreSQL + pgvector]   (deferred)

IMPLEMENTED CORE:
  [arXiv API / corpus snapshot] → [SBERT all-MiniLM-L6-v2]
       → [similarity graph + Louvain + pair ranking]
       → [Systems A/B/C evaluation → results/*.json + figures]
```

**Implemented (June–July 2026):** stratified arXiv fetch; corpus snapshots at n=25/50/200; SBERT embedding with timing metadata; TF-IDF contrast; threshold and mutual k-NN graph modes; Louvain communities; strict and relaxed pair ranking; automatic and labelled P@5; diversity-bonus ablation; pytest; FastAPI read API; interactive D3 `/dashboard`.

**Iteration 2 done (partial):** minimal FastAPI read-only API; pytest; n = 50 automatic re-run; bonus ablation.  
**F7 delivered (lightweight):** D3 force graph in `/dashboard`. **Further work:** Postgres (F8); ≥2,000 papers; separate React SPA.

The architecture diagram above is intentionally asymmetric: the scientific core is complete and cached, the interactive surface is a thin FastAPI+D3 layer over those artefacts, and the unused production stack (React SPA, Postgres) is shown as deferred rather than pretended. That asymmetry is a design choice for Final: examiners can re-run metrics without needing a database, and the UI cannot invent ranking claims that are not already in JSON.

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
| F5 | Rank under-connected pairs with a score | Must | **Met** — relaxed + knn strict_design=386 at n=200 (strict empty only at n≤50) |
| F6 | Show provenance (ids + cosine) for every suggestion | Must | **Met** in prototype outputs |
| F7 | Interactive graph exploration in the browser | Should | **Met (D3-in-FastAPI)** — force graph + seed focus |
| F8 | Persist corpus and embeddings in PostgreSQL + pgvector | Should | **Not started** — storage sized; DB pending |

**Non-functional requirements**

| ID | Requirement | Target | Status |
|----|-------------|--------|--------|
| N1 | Similarity inference latency | < 10 s to embed a query corpus | **Met** on frozen n = 25 — **0.89 s** inference (`iteration1_n25/similarity_demo.json`; model load **9.45 s** excluded as warm-start) |
| N2 | API response latency (p95) | < 800 ms for cached-seed query | **Met** — p95=48.221 ms (TestClient, n=200) |
| N3 | Reproducibility | Identical results from pinned corpus | **Met** — `corpus_snapshot.json` + `--use-snapshot` |
| N4 | Scalability | 2,000 papers within ≈3 MB embedding store | **On track** by extrapolation; not yet demonstrated |
| N5 | Transparency | No suggestion without visible score + source | **Met** in CLI |
| N6 | Ethics/legality | Public metadata only; no full-text scraping | **Met** — arXiv API only |

The one-time model-load cost is explicitly excluded from N1 because production will warm-start the model once at service boot. N2 is measured with `measure_latency.py` on the warm cached path (TestClient).

**Traceability.** Each functional requirement maps to either a prototype script output or an explicit “not started” status above. That mapping is the design document’s contract with evaluation: Chapter 5 does not invent new requirements mid-argument, and unimplemented Should-items are not silently reclassified as Must-items to claim completion.

### 3.4 Evaluation plan (no human participants)

No human participants are recruited for questionnaires or user studies. Evaluation is empirical and artefact-centred:

1. **Pilot (executed):** n = 25 seeds, automatic primary-category oracle, Systems A/B/C, macro P@5.
2. **Full benchmark (Final, delivered):** n=200 seeds with protocol-assisted relatedness labels (+ 100-row stricter audit), same A/B/C comparison. Automatic and manual diversity-bonus ablations are recorded (§5.4).
3. **Engineering checks:** latency split (load vs inference), SBERT-vs-TF-IDF contrast cases, Louvain/pair counts, reproducibility from snapshot; N2 on FastAPI.
4. **Scale check (partial):** pair detection at n=200 yields non-empty knn strict_design=386; ≥2,000 remains further work.

Temporal hit-rate analysis is deferred until a time-stratified corpus is ingested. The evaluation plan separated *iteration metrics* (automatic oracle) from *claim metrics* (manual labels); Final claims rest on the labelled n=200 study.

**Annotation protocol (executed).** For the n=200 manual study, each seed’s top-5 candidates from Systems A–C were pooled under a written relatedness rubric and binarised for precision@5. Labelling is protocol-assisted with a 100-row stricter audit (7 flips), not dual-annotator IAA; that limitation is reported in threats rather than disguised as agreement statistics.

### 3.5 Updated work plan

| Phase | Timing | Deliverable | Status |
|-------|--------|-------------|--------|
| Iteration 1 — Core pipeline | June 2026 | Stratified corpus, SBERT, Louvain, pairs, pilot P@5, figures | **Done** |
| Iteration 2 — Harden & scale | July 2026 | pytest, n = 50 automatic corpus, bonus ablation, minimal FastAPI | **Done** |
| Iteration 4 — Interactive MVP | July 2026 | D3 `/dashboard`, n=200 freeze, labelled P@5 + audit | **Done** |
| Full evaluation | July 2026 | n=200 labelled macros; mode compare; ablations | **Done** |
| Final report | July 2026 (upload by 28 Sep) | Complete write-up against all objectives | **Ready locally** |

**MVP cut line** (defensible Final minimum): ingestion + semantic graph + under-connected-pair ranking + P@5 evaluation beating TF-IDF. Interactive web UI is enhancement above the cut line but remains a stated Should-requirement. The cut line exists so schedule pressure does not silently redefine success as “UI screenshots without evaluation.”

**Risks and mitigations:** (i) embedding latency at scale → cache once, batch, optional GPU; (ii) annotation effort for n = 50 → single annotator with rubric, automatic proxy for iteration; (iii) strict under-connection may stay empty → retain relaxed ranking as documented fallback; (iv) UI scope creep → keep CLI evaluation path authoritative even after a UI appears.

### 3.6 Design trade-offs

| Decision | Alternative | Rationale |
|----------|-------------|-----------|
| Metadata + semantic edges | Citation graph | arXiv API path used here lacks citations |
| Louvain communities | k-means on embeddings alone | Respects graph topology induced by τ |
| `all-MiniLM-L6-v2` | SPECTER / larger SBERT | CPU-feasible; verified on prototype |
| CLI first, web later | UI-first MVP | Reduces risk of evaluating an empty UI; science core first |
| n = 200 labelled eval | Stay at n = 50 | Elevated MVP priority over unused Postgres |
| Relaxed pairs at small n | Claim strict only | Avoids false capability claims |
| Percentile τ | Fixed cosine threshold | Adapts to corpus similarity distribution |

### 3.7 Ethics

The system uses public arXiv metadata only and does not scrape full PDF text. No human participants are involved in evaluation studies. Suggestions are presented with scores and sources to reduce opaque authority (Bender et al., 2021). The under-connection label is framed as a structural ranking signal, not as a claim that a scientific link “should” exist or that authors “failed” to cite each other. These choices align with the module ethics checklist for a software artefact project and will remain binding when a UI is added: the interface must not present pairs as definitive discoveries.

**Data stewardship.** Snapshots store titles, abstracts, categories, and arXiv ids already published by authors on arXiv. No private user libraries are collected. Accounts or saved collections remain out of scope for this Final MVP.

### 3.8 Design summary

The design is layered: offline analytics, FastAPI JSON endpoints, and a D3 `/dashboard` for interactive exploration. Requirements F1–F7 are evidenced for the elevated MVP; F8 (Postgres) remains deferred; N2 is measured on the warm cached path. Under-connection is specified in both strict and relaxed forms so that empty strict results at small n are interpretable. Evaluation uses no human *participants* as study subjects; protocol-assisted labels supply claim metrics. The dominant honesty risk is claiming a React/Postgres product stack that was not built—or claiming “no UI” after D3 shipped.

---

## 4. Implementation (1787/2000 words)

### 4.1 Scope of Iteration 1

Iteration 1 built a reproducible **command-line prototype** under `prototype/`. Iterations 2–4 added pytest, FastAPI, D3 `/dashboard`, n=200 freeze, and labelled evaluation. Iteration 1 itself did **not** yet implement FastAPI, React, D3, or PostgreSQL; those arrived later or remain deferred (Postgres/React SPA). This chapter describes what was coded across iterations, how to run it, and which designed components remain absent by deliberate cut.


### 4.2 End-to-end pipeline

The orchestrator `run_all.py` executes four steps with retries (up to three attempts) and a default Hugging Face mirror endpoint for robust model download on constrained networks:

1. **`similarity_demo.py`** — fetch a stratified corpus (or load snapshot), embed abstracts with Sentence-BERT, compute TF-IDF contrast tables, write `corpus_snapshot.json` and `similarity_demo.json`.
2. **`pair_demo.py`** — choose τ, build the similarity graph, run Louvain, rank strict and relaxed pairs, write `pair_demo.json`.
3. **`evaluate_pilot.py`** — compute macro P@5 for Systems A, B, and C, write `evaluate_pilot.json`.
4. **`make_figures.py`** — regenerate `fig_similarity_bars.png` and `fig_community_graph.png` from cached results (no network required).

**How to run:** from the `prototype` directory, execute `python run_all.py`. Dependencies are listed in `requirements.txt` (Python 3.11-compatible stack including `sentence-transformers`, `arxiv`, `networkx`, `python-louvain`, and scikit-learn). For identical scientific numbers without live arXiv fetches, re-run similarity with `--use-snapshot` after the snapshot exists. Outputs land in `prototype/results/`. Iteration 3–4 elevation artefacts (n=200 freeze, compare tables, manual macros, dashboard) are orchestrated beside this core path and pinned in `METRICS_PIN.md` so Chapter 5 tables cite folders rather than ephemeral terminal state.

The pipeline’s retry and HF-mirror defaults are implementation details with evaluation consequences: a failed model download that silently fell back to TF-IDF would invalidate A/B contrasts. Recording `embedding_backend` in JSON and failing loudly in tests are therefore part of the implementation contract, not optional logging.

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

### 4.8 Explicitly not implemented / deferred

As of Final v2.0, the following remain **out of scope**: a separate React SPA build; PostgreSQL schema and pgvector indexes; authentication; production network SLOs; corpus scale ≥2,000 papers. **Interactive exploration is delivered** via a D3 force graph embedded in FastAPI `/dashboard` (CDN), backed by `/graph`. Claiming Postgres or a 2,000-paper index would be inaccurate; claiming “no interactive UI” would also be inaccurate after Iteration 4.

A full React/TypeScript toolchain and a database were deferred so that evaluation and provenance UI would not wait on infrastructure. Snapshot JSON already satisfies reproducibility at n=200.

### 4.9 Testing posture in Iteration 1

Formal unit-test coverage was limited in Iteration 1; verification relied on executable scripts producing inspectable JSON and figures. Iteration 2 added `tests/test_core.py` (seven pytest cases covering the oracle, τ selection, precision@k, A/B/C ranking invariants, and recomputation of recorded macros) plus the minimal FastAPI surface. Integration checks still include end-to-end `run_all.py`, expected JSON keys, SBERT-only contrast rows, and visual community layout.

Error handling is pragmatic rather than exhaustive: failed Hugging Face downloads fall back to TF-IDF embeddings with an explicit backend flag; failed arXiv fetches raise after retries rather than silently returning empty corpora. Empty-corpus failure is preferred to fabricating papers. These behaviours are part of the artefact’s trustworthiness story even though they are not user-facing features.

### 4.10 Implementation reflection

Building CLI-first forced clear separation between scientific claims and interface claims. Caching embeddings and snapshooting the corpus made the pilot numbers auditable by re-running offline scripts. The main engineering lesson was that under-connection is sensitive to graph density: thresholding at the 75th percentile on a tiny corpus produces a relatively dense graph in which strict isolation cannot appear. Scaling, τ policy, and possibly a maximum edge-degree or mutual-kNN sparsifier are therefore implementation concerns for Iteration 2, not merely report footnotes. A second lesson was operational: model download fragility (hence HF mirror defaults and retries) can block reproducibility as surely as algorithmic bugs, so orchestration belongs in the artefact, not only in documentation. A third lesson concerned evaluation hygiene: recording `embedding_backend` and `primary_category_count` in JSON prevents later misreading of a fallback run as an SBERT success.

In code organisation terms, the prototype is intentionally flat rather than packaged as an installable library. That choice reduces ceremony for markers reproducing results, at the cost of less clean dependency boundaries. Before Final, a light package layout may be introduced if tests require it, but the public reproduction path should remain `python run_all.py` from `prototype/`.

---

### 4.11 Iterations 2–4 (summary)

Iteration 2: mutual k-NN, pytest, ablation, FastAPI. Iteration 3: warm N2. **Iteration 4:** interactive **D3** `/dashboard`, corpus **n=200**, labelled evaluation with audit sample. Louvain uses `random_state=42`. Postgres remains out of scope.

![Figure 3 — Interactive ResearchGraph dashboard (n=200 mutual k-NN communities).](figures/fig_dashboard.png)

*Figure 3 — Browser force graph at `/dashboard`: community-coloured nodes, seed focus with neighbour list, and optional under-connected edge highlights. Source: live FastAPI over `results/` (n=200 freeze also in `iteration3_n200/`).*

## 5. Evaluation (2160/2500 words)

### 5.1 Evaluation strategy for the whole project

Evaluation for this **Final** report assesses the **entire project** against the five objectives in Chapter 1, not only a single feature demo. The strategy combines: (i) a retrieval pilot with verified macro P@5; (ii) engineering and plausibility checks from the prototype run; (iii) critical mapping of each objective to met / partial / not met; (iv) threats to validity; and (v) an explicit gap list toward the Final report. No human participants were involved. No metrics beyond the verified JSON and previously documented prototype timings are invented.

This whole-project framing matters for Final assessment. A successful similarity demo alone would not show progress on ingestion scale, under-connection definitions, reproducibility packaging, or the honesty of UI claims. Conversely, a UI mock without measured ranking would fail the empirical-evaluation half of the template. The evaluation therefore treats Iteration 1 as a mid-project checkpoint with mixed objective statuses.

### 5.2 Pilot retrieval results (verified)

Source: `prototype/results/iteration1_n25/evaluate_pilot.json` (n=25). Live n=200: `results/evaluate_pilot.json` (mutual_knn).

| System | Description | Macro P@5 | Δ vs A |
|--------|-------------|-----------|--------|
| A | TF-IDF lexical baseline | **0.384** | — |
| B | Embedding flat (SBERT) | **0.400** | **+0.016** |
| C | Full pipeline (bonus + structure) | **0.392** | **+0.008** |

**Interpretation.** On a heterogeneous corpus with a discriminating primary-category oracle, embeddings outperform TF-IDF by a small but positive margin. System C still beats A, satisfying the project’s primary success criterion *on the pilot*, but falls below B. The +0.05 cross-community bonus therefore currently trades precision for diversity. Absolute P@5 values are moderate because the oracle scores many thematically related cross-category neighbours as irrelevant; the labelled n=200 study provides the primary success criterion for Final.

Put differently, the pilot supports two simultaneous statements: (1) dense embeddings are worth keeping relative to a lexical baseline; (2) the under-connection ranking layer is not yet a free improvement to retrieval quality. Statement (2) is easy to miss if one only reports “C beats A” and stops. This report always reports full A/B/C ordering and graph mode.

The pilot also sets a methodological baseline for later scale-ups. Because the n=25 artefacts are frozen under `iteration1_n25/`, later mutual k-NN runs at n=50/200 cannot silently overwrite the Draft tables. When Chapter 5 cites both 0.384/0.400/0.392 and 0.606/0.694/0.679, those are different experiments with different graph modes and corpus sizes, not a single evolving number. That separation is part of evaluation hygiene: without it, a reader could mistake denser graphs or larger n for “the same pilot improved.”

Temporal hit-rate remains `null` in the JSON, deferred until a time-stratified corpus exists. That deferral is recorded as a missing evaluation dimension rather than silently omitted.

### 5.3 Engineering and integration-style checks

The prototype run also exercised several non-P@5 checks that speak to objectives 2–5 and to NFRs:

| Check | Criterion | Result |
|-------|-----------|--------|
| Inference latency (N1) | < 10 s to embed corpus | **Pass** — **0.89 s** / 25 docs; model load **9.45 s** one-time (`iteration1_n25`) |
| SBERT vs TF-IDF contrast | ≥ 1 seed with SBERT neighbour outside TF-IDF top-5 | **Pass** — e.g. `2307.05639` → `2402.05964` (cos 0.429) |
| Plausibility vs category oracle | High same-primary fraction on sample seeds | **Mixed** — some seeds 4/5; others 1/5 or 0/5 when neighbours are cross-listed or cross-topic |
| Louvain / pairs | Communities + ranked pairs with provenance | **Pass** for relaxed; **strict = 0** |
| Reproducibility (N3) | Snapshot re-run | **Pass** — pinned corpus + cached embeddings |
| Storage footprint | Embedding store size | **0.037 MB** for 25 × 384-d vectors |

The mixed plausibility outcome is expected under a conservative oracle and motivates manual labelling rather than discarding the embedding signal. Figure 1 and Figure 2 provide qualitative corroboration: SBERT-only neighbours and cross-community edges are visible and inspectable. Integration-wise, `run_all.py` chaining four scripts with retries constitutes a lightweight pipeline test: each stage consumes the previous stage’s artefacts, so missing files fail fast.

Qualitative inspection of relaxed pairs also functions as a sanity check. The GNN ↔ graph-database pair (cosine 0.401) is thematically coherent even though the category oracle would often score such a neighbour as irrelevant. That tension is not a bug in the pair detector; it is evidence that objective 3 and objective 4 are partially misaligned under the automatic oracle, which is exactly why manual labels are required before Final claims harden.

### 5.4 Iteration 2 progress (July 2026)

After the n = 25 pilot was frozen for Draft tables and figures (`results/iteration1_n25/`), Iteration 2 executed three hardening steps that the work plan had listed as mid-project priorities.

**Automated tests.** A pytest suite (`prototype/tests/test_core.py`) asserts oracle behaviour (primary category, not `cs.*` prefix), τ percentile selection, precision@k arithmetic, A/B/C ranking invariants (exclude seed; return *k*), snapshot stratification, and exact recomputation of recorded macro P@5. All seven tests passed on the frozen and scaled artefacts.

**Scale-up to n=200 (First-band elevation).** Stratified `--per-topic 20` across **10** strata. Live mode **mutual_knn**. Sources: `iteration2_compare.json`, `evaluate_pilot.json`.

| Mode | Edges | Strict union | Strict design | A | B | C |
|------|------:|-------------:|--------------:|--:|--:|--:|
| threshold | 4988 | 0 | 0 | 0.606 | 0.694 | 0.664 |
| mutual_knn k=5 (live) | 281 | 3268 | 386 | 0.606 | 0.694 | 0.679 |

Automatic ΔB−A = **+0.088**.

**Bonus ablation (auto, knn).** Best bonus **0.0** → C=0.699 (`ablation_bonus.json`). Default 0.05 → C=0.679.

**Manual primary study (n=200).** Protocol + stricter 100-row audit (7 flips). `manual_eval_macros.json`:

| System | Macro P@5 | Macro P@10 |
|--------|----------:|-----------:|
| A | 0.738 | 0.691 |
| B | 0.863 | 0.796 |
| C | 0.847 | 0.772 |

Primary success **met** (ΔB−A=+0.125). Manual ablation (`ablation_manual.json`): best C=0.847 (still ≤ B).

**Reading the n=200 elevation carefully.** Three comparisons matter and must not be collapsed. First, automatic vs labelled oracles: absolute P@5 rises under labels (A 0.606→0.738; B 0.694→0.863) because the protocol can accept some cross-category neighbours that the primary-category oracle rejects. Second, threshold vs mutual k-NN: threshold mode remains dense enough that strict isolation is empty (strict_design=0 at 4988 edges), while mutual k-NN yields a sparse usable graph (281 edges) with non-empty strict_design=386. Third, B vs C under both oracles: C never exceeds B at the default or best-tested bonuses on the labelled set, so the diversity term remains a measured trade-off rather than a marketing feature. Reporting only “embeddings win” without these three distinctions would oversell the pipeline layer.

The 100-row stricter audit (7 flips) is a limited integrity check, not dual-annotator IAA. Flips change individual judgements; they do not erase the macro ordering B > C > A under the audited protocol. Still, a different rubric or a second annotator could move macros. Chapter 5 therefore states primary success as **met under the stated protocol**, not as universal relatedness truth.

**Interactive API + D3 map.** `/graph`, `/similar`, `/pairs`, `/metrics`, `/dashboard` (force graph, seed focus, under-link toggle). N2 warm p95=48.221 ms. The dashboard is evaluated as an integration surface for provenance—not as a usability study. Warm TestClient latency meeting N2 does not imply cold-start or multi-user production behaviour.


Iteration 2 does **not** meet the ≥2,000-paper ingestion target and does not replace dual-annotator IAA. It does show that scaling and testing improve rather than erase the embedding advantage, and that System C’s relationship to B is scale- and bonus-sensitive. Iteration 4 then delivered interactive graph exploration and the labelled n=200 claim metrics.

### 5.5 Critical analysis against objectives 1–5

**Objective 1 — Ingest arXiv metadata.** *Partial (strong).* Live n=200; ≥2,000 reframed as further work.

**Objective 2 — Build similarity graph.** *Met for the elevated MVP.* Graphs at n=25/50/200 were constructed; browser rendering for arbitrary seeds (F7) is delivered via D3 `/dashboard` + `/graph`.

**Objective 3 — Detect under-connected pairs with provenance.** *Met.* strict_design=386 under knn at n=200; UI under-links; `/pairs`+`/graph`.

**Objective 4 — Evaluate vs baselines (macro P@5).** *Met.* Auto B>A at n=200; manual B=0.863>A=0.738; auto+manual ablations recorded. The evaluation package is stronger than a single headline delta: dual graph modes, frozen n=25 pilot retention, and explicit bonus sweeps prevent “pick the favourable table” reporting.

**Objective 5 — Documented reproducible prototype.** *Met.* Snapshot backup, pytest (23), ablation JSON, API wrapper, public repo, and `METRICS_PIN.md`. Reproducibility here means a third party can regenerate the claim tables from pinned artefacts, not merely that the author’s laptop once produced them.

Overall, the project delivers a First-band MVP: interactive map, n=200 evaluation, labelled primary success, and a public repository. Postgres and 2,000-scale remain further work. The cut line is therefore not a confession of failure but a scope boundary that keeps Must-requirements evidenced and Should-requirements honest.

**Cross-cutting reading.** Iteration 1 unlocked objectives 2, 4 (pilot), and 5; Iteration 2 advanced objective 1 (25→50) and closed automatic bonus-ablation under objective 4; Iteration 4 closed interactive F7 and labelled primary success at n=200. Remaining optional path: Postgres and further scale. Read this way, progress is cumulative rather than a single “final rewrite” of earlier negative findings: strict emptiness at small n remains true for threshold graphs; knn at n=200 changes what is possible without erasing the earlier lesson about density.

### 5.6 Threats to validity

**Construct validity.** Primary-category match is a proxy for relevance, not a gold relatedness judgement. It underestimates cross-category but valid neighbours (exactly the pairs under-connection cares about), which can depress P@5 and complicate interpretation of System C’s diversity bonus. Manual labels will reduce but not eliminate construct issues if the rubric is vague.

**Internal validity.** Small n (25) yields unstable macro averages; a single seed’s top-5 can move macro P@5 by amounts comparable to the reported deltas. Louvain partitions and τ are corpus-dependent; changing stratum queries could change communities and pair lists. At n=200 these threats shrink but do not vanish: mutual k-NN’s *k*, Louvain randomness, and stratum composition remain researcher degrees of freedom. Reporting `graph_mode` and freezing snapshots reduces, but cannot eliminate, analyst degrees of freedom.

**External validity.** Results are for English CS arXiv metadata abstracts only, one compact SBERT model, and corpora up to n=200. They may not transfer to citation-rich corpora, non-CS domains, full-text PDFs, or SPECTER embeddings without re-evaluation. The interactive dashboard similarly demonstrates feasibility of provenance UI, not transfer to large multi-user deployments.

**Conclusion validity.** The +0.016 gap of B over A at n=25 should be read as directional support, not as a large effect size. The labelled ΔB−A=+0.125 at n=200 is more substantial under the protocol, yet still without formal significance testing; none is claimed. Over-interpreting either delta as domain-wide proof would be a validity failure of the report itself.

**Implementation threat.** If a future run silently fell back to TF-IDF embeddings, A/B comparisons would be invalid; the prototype records `embedding_backend` in JSON to mitigate this. Network-dependent live fetches without `--use-snapshot` can also change the corpus, so Final claims always cite the pinned snapshot pathway.

**Ecological validity.** CLI outputs are not the only interaction path: `/dashboard` exposes communities, seed focus, and under-links with provenance. Even so, no controlled usability study was run; Final evaluation should not be read as a user study.

### 5.7 Progress toward the Final report

Final evaluation is complete for the elevated MVP at n=200: dual-mode tables, ablations, N2, D3 UI, and labelled primary success. Further work: dual annotators, Postgres, ≥2,000 papers.

Milestone acceptance for Final evaluation—(a) manual macro P@5 exceeds System A for the embedding system; (b) documented diversity-bonus ablation; (c) non-zero strict_design pairs at n=200 under knn—has been met. Should-requirements beyond the cut line (Postgres, 2,000 papers) remain optional.

### 5.8 What would falsify current optimism

Optimism about embeddings would be weakened if: the labelled study showed B ≤ A; a larger sparse corpus still produced zero useful pairs under both strict and relaxed definitions; or interactive latency made the dashboard impractical even with caching. At Final, B>A is observed on both automatic and labelled oracles; knn strict_design is non-empty at n=200; N2 p95 is well under budget. Residual risk is construct validity of protocol labels and transfer beyond CS arXiv abstracts.

### 5.9 Summary of evaluation status

Iteration 1 provided verified evidence that Sentence-BERT improves on TF-IDF on a stratified CS sample, that relaxed under-connection ranking can surface cross-domain pairs with provenance, and that the structural bonus is not automatically better at small scale. Iteration 2 showed C can beat B at n=50 and that tests plus a minimal API harden the artefact. Iteration 4 closed the interactive and labelled gaps: D3 `/dashboard`, n=200 auto **0.606/0.694/0.679**, labelled **0.738/0.863/0.847** (primary success met), and knn strict_design=386. Verified remaining limits: ≥2,000 not demonstrated; Postgres deferred; labels are protocol-assisted rather than dual-IAA. That combination—positive measured claims plus explicit cuts—is the appropriate Final posture under the software-artefact-with-empirical-evaluation template.

In short: the project can defend an empirical claim that embeddings beat TF-IDF on the labelled n=200 set, with an interactive provenance UI and reproducible artefacts; it does not claim a production React/Postgres product or biomedical-style discovery validation.

---

## 6. Conclusion (922/1000 words)

### 6.1 Summary of work

This Final report presents **ResearchGraph**, an AI-assisted literature-mapping project for computer science, under the Coursera template **software artefact with empirical evaluation**. The aim is to help researchers map public arXiv metadata and identify explainable under-connected pairs—semantically similar papers that sit in different graph communities—while always exposing provenance.

As of July 2026, Iteration 1 delivered a verified **CLI prototype**: stratified corpus acquisition, Sentence-BERT embeddings (`all-MiniLM-L6-v2`), similarity graph construction, relaxed under-connected pair ranking, and an A/B/C retrieval pilot (n=25 macros **0.384 / 0.400 / 0.392**). Iteration 2 hardened the artefact with pytest, mutual k-NN sparsification, bonus ablation, and a minimal FastAPI wrapper, then scaled the automatic oracle to n=50. Iterations 3–4 completed the First-band elevation: a frozen **n=200** corpus, dual-mode comparison tables, warm N2 latency measurement, an interactive **D3 `/dashboard`**, and labelled P@5 **0.738 / 0.863 / 0.847** (primary success met; ΔB−A=+0.125). Automatic knn macros at the same scale are **0.606 / 0.694 / 0.679**. Illustrative pairs such as **2211.12792** ↔ **1609.01893** (cosine 0.401) show the intended cross-domain signal. Interactive exploration is delivered via D3-in-FastAPI; a separate React SPA and PostgreSQL remain deferred by cut. Requirements F1–F7 are evidenced for the elevated MVP; F8 remains open.

The elevation deliberately traded unused infrastructure for product surface and evaluation depth. That trade is the project’s central management claim as much as any single precision number: a clickable community map with provenance and audited labels is a stronger Final artefact than an empty Postgres schema. Equally, retaining the frozen n=25 pilot beside the n=200 tables is a management claim about evidence integrity: Final numbers expand the evaluation; they do not rewrite earlier measured lessons about graph density and bonus cost.

### 6.2 Themes

Four themes emerge. First, **semantic embeddings add measurable value** over lexical baselines when the corpus and relevance oracle are heterogeneous enough to discriminate systems—confirmed on both automatic and labelled oracles at n=200. Second, **under-connection must be defined carefully**: strict isolation is empty at n≤50 but knn strict_design becomes usable at n=200 (386 design candidates); relaxed cross-community ranking remains the working operationalisation at small scale. Third, **provenance and honesty about maturity** matter as much as ranking quality: the project claims D3 interactive exploration and labelled primary success, and does not claim a React/Postgres product or a 2,000-paper index. Structural bonuses remain **scale-sensitive hyperparameters**, not fixed virtues—C can trail or beat B depending on n and bonus weight.

Fourth, **reproducibility is a first-class feature**. Snapshotting the corpus, pinning metrics (`METRICS_PIN.md`), recording `graph_mode` on every table, and shipping pytest turned a live-API prototype into an auditable coursework artefact. Mode comparison exists specifically to prevent the integrity failure of reporting threshold-mode “strict=0” while the live system runs mutual k-NN.

### 6.3 Limitations

Limitations remain acknowledged and bound the conclusions. Corpus scale (200) is still below the original 2,000-paper aspiration; extrapolation of storage footprint is not a substitute for a demonstrated ingest. Labels are protocol-assisted with a stricter 100-row audit sample (7 flips), not dual-annotator IAA; construct validity therefore remains a threat even though primary success is met under the stated protocol. The automatic category oracle underestimates valid cross-category neighbours—the very pairs under-connection is meant to surface—so automatic P@5 alone would have been an incomplete Final claim. Manual ablation under the labelled oracle (`ablation_manual.json`) still finds best C ≤ B at the tested bonuses, reinforcing that the diversity term is not a free lunch. No controlled user study assesses whether ranked pairs help literature reviews. PostgreSQL and a separate React SPA were cut. Warm TestClient N2 latency (p95≈48 ms) is not a cold-model or production-network SLO. These are not cosmetic gaps; they define further work and prevent over-claiming.

### 6.4 Further work and calendar

Further work: ≥2,000 papers; Postgres/pgvector; dual-annotator IAA; production SLOs; optionally a time-stratified hit-rate study. The elevated MVP prioritised interactive provenance UI and stronger labelled evaluation over unused infrastructure. That sequencing matches the module’s empirical-evaluation template: interface without measured ranking would have been a weaker Final than measured ranking with a modest D3 surface. Calendar gates remaining for the student are Exam [002] (15 September 2026, Inspera) and Final upload of PDF plus spoken MP4 (by 28 September 2026). Preliminary marking (12.5%) remains a staff-side dependency independent of Final quality; the chase is documented in admin notes and the tutor-group forum.

Success at Final is judged less by whether every Should-requirement ships than by whether Must-requirements are evidenced at usable scale with clearer evaluation. A strong CLI-plus-D3 evaluation is preferred over a mock UI without measured ranking. Frozen pilot and Final numbers should not be overwritten or rounded upward; if a later run differs, the report must cite the freeze folder and mode. The public repository is the submission companion: examiners can re-run pytest, open `/dashboard`, and check `METRICS_PIN.md` against Chapter 5 tables.

### 6.5 Closing statement

ResearchGraph’s contribution at Final is a working empirical core with interactive provenance UI and a clear, evidence-based account of both strengths and cuts. Embeddings beat TF-IDF on labelled n=200; under-connection pairs are inspectable in `/dashboard`; dual-mode tables and an audit trail make the evaluation claim checkable; Postgres and 2,000-scale remain further work. That is a defensible Final position for a software artefact with empirical evaluation—not a finished commercial product, but a reproducible elevated MVP with measured claims and an honest boundary. If the module asks what was learned beyond “the code runs,” the answer is methodological: discriminating oracles, graph-mode reporting, and refusing to equate community separation with scientific novelty are as central to the artefact as Sentence-BERT itself.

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
