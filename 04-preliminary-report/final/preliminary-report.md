# ResearchGraph: AI-Assisted Literature Mapping for Computer Science
## Preliminary Report

**Module:** CM3070 Computer Science Final Project  
**Student:** Weijie Li  
**Date:** June 2026  
**Version:** FINAL v8 (adversarial grade uplift, 2026-06-12)  
**Reproducibility:** `prototype/run_all.py` → `prototype/results/*.json`

---

## Abstract

Computer science literature on arXiv grows faster than manual review can sustain (arXiv, 2024). Existing mapping tools surface citation neighbourhoods effectively, yet they optimise for *visible* linkage rather than *absent* linkage and rarely expose the evidence behind each suggestion (Bender et al., 2021). **ResearchGraph** maps public arXiv metadata into an interactive graph and ranks *under-connected pairs* — semantically similar papers in different Louvain communities — with mandatory provenance. This report presents motivation, literature review, design, and **verified prototype results** from a live run on a **stratified corpus of 25 arXiv CS papers spanning 8 primary categories** (five seed topics: GNNs, language models, computer vision, databases, cryptography) using Sentence-BERT (`all-MiniLM-L6-v2`). A pilot retrieval benchmark (n = 25 seeds; relevance oracle = identical primary arXiv category) yielded macro precision@5 of **0.384 (TF-IDF, System A)**, **0.400 (embedding, System B)**, and **0.392 (full pipeline, System C)**: embeddings add value over TF-IDF (+0.016), while the cross-community diversity bonus in System C trades a little precision for diversity (C − A = +0.008, but C < B). Sentence-BERT inference was fast (0.63 s for 25 abstracts, ~0.025 s/doc); the latency cost is a one-time model load (≈9.9 s). The strict meta-graph under-connection definition produced 0 pairs at this scale, so the prototype reports **relaxed cross-community pairs** (e.g. a heterogeneous-GNN paper and a graph-database query-optimisation paper, cosine 0.401) and the strict definition is carried forward as a hypothesis for the planned large, sparse corpus. The automated category oracle is deliberately conservative and undercounts genuine cross-category relatedness; a full n = 50 manual evaluation is scheduled. No human participants were involved.

---

## Part 1 — Introduction

### 1.1 Motivation and problem

A student beginning a CS project must quickly learn how sub-topics relate, which papers are central, and which conceptual links remain weakly represented in the visible literature. Manual review is slow and depends on prior field knowledge.

Tools such as Connected Papers (2020), ResearchRabbit (2021), Litmaps (2021), and Semantic Scholar (2024) excel at surfacing neighbourhoods around a seed paper. However, they emphasise what is *already connected*, offering little structured guidance about pairs that are semantically related yet structurally distant, and often lack transparent provenance (Bender et al., 2021).

ResearchGraph targets both gaps through a mechanically defined under-connection signal and mandatory display of source papers and similarity scores.

### 1.2 Project concept

ResearchGraph ingests public arXiv CS metadata, stores records in PostgreSQL, computes Sentence-BERT embeddings (Reimers and Gurevych, 2019), and builds a graph with semantic and metadata edges. A FastAPI backend serves a React + D3.js frontend. The contribution is an operational under-connection detector grounded in community structure (Fortunato, 2010) and link-prediction theory (Liben-Nowell and Kleinberg, 2007).

### 1.3 Aims and objectives

**Aim:** Design, build, and empirically evaluate a web application that helps CS researchers map literature and identify explainable under-connected pairs using only public metadata.

**Success criterion:** Macro precision@5 on the 50-seed set must exceed the TF-IDF baseline (System A). *Pilot on n = 25 (§3.4): embedding System B beats A by +0.016 and the full pipeline C beats A by +0.008, so the criterion is met marginally; notably C < B, indicating the diversity bonus needs tuning. Full benchmark pending.*

| # | Objective | Acceptance test | Prototype status |
|---|-----------|-----------------|------------------|
| 1 | Ingest arXiv metadata | ≥ 2,000 papers indexed | 25 papers fetched, 8 primary categories (live API + snapshot) |
| 2 | Build similarity graph | Graph renders for any seed | Louvain on 25-node graph (75 edges, 4 communities) |
| 3 | Detect under-connected pairs | Provenance + score displayed | Relaxed cross-community pairs (Table 4); strict = hypothesis |
| 4 | Evaluate vs. baselines | Macro P@5 for A–C | Pilot n = 25 complete (B > A > —, C ≈ A) |
| 5 | Documented prototype | Reproducible script | `prototype/run_all.py` + corpus snapshot |

### 1.4 Report structure

Parts 2–4 cover literature, design, and the **executed** feature prototype (2026-06-12). All empirical numbers cite `prototype/results/`.

### 1.5 Observed user scenario (from prototype output)

On the stratified corpus, seed paper **2211.12792** (*MECCH: Metapath Context Convolution-based Heterogeneous Graph Neural Networks*, community 1) and **1609.01893** (*Query Optimization Techniques in Graph Databases*, community 3) were flagged as a cross-community pair with cosine similarity **0.401**. The two come from genuinely different sub-fields (graph machine learning vs. graph databases) yet share the underlying graph-structure theme — exactly the kind of cross-domain "under-connected pair" the tool is meant to surface for a researcher scoping a new project.

---

## Part 2 — Literature Review

### 2.1 Literature mapping tools

A first family of related work is the interactive citation-mapping tool. **Connected Papers** (2020) builds a graph from a single seed using bibliographic coupling and co-citation (Small, 1973), arranging similar papers spatially; it is intuitive but closed-source, seed-bound, and gives no measure of which papers *should* be connected but are not. **ResearchRabbit** (2021) adds collection-based recommendation and incremental exploration, yet its similarity logic is opaque and again citation-driven. **Litmaps** (2021) emphasises temporal "seed-and-grow" maps for monitoring a topic over time but exposes little semantic similarity. **Semantic Scholar** (Ammar et al., 2018; Kinney et al., 2023) is the most research-grade: it provides an open API, SPECTER document embeddings (Cohan et al., 2020), and influential-citation signals, and is the closest prior art. However, all four share two limitations relevant to this project: (i) they optimise for *visible* linkage — neighbourhoods of already-connected papers — rather than flagging semantically close but structurally distant pairs; and (ii) the basis of each recommendation is rarely surfaced as an auditable score plus source, which matters because uncritical trust in opaque recommenders is a documented risk (Bender et al., 2021).

**Table 1 — Feature comparison**

| Tool | Graph | Embeddings | Under-connection | Provenance | Open |
|------|:---:|:---:|:---:|:---:|:---:|
| Connected Papers | ✓ | partial | ✗ | partial | ✗ |
| ResearchRabbit | ✓ | partial | ✗ | partial | ✗ |
| Litmaps | ✓ | ✗ | ✗ | partial | ✗ |
| Semantic Scholar | partial | ✓ | ✗ | ✓ | partial |
| **ResearchGraph** | ✓ | ✓ | ✓ | ✓ | ✓ |

**Critical note:** ResearchGraph's "under-connection" is a *structural* claim about the current graph — two papers are semantically close yet sit in different communities — and explicitly **not** a claim of scientific novelty or a guaranteed undiscovered link. This framing is deliberately modest because validating true novelty would require domain experts; the project therefore evaluates the signal with information-retrieval metrics rather than expert gap-confirmation.

### 2.2 Literature-based discovery and link prediction

The intellectual root of "finding what is missing" is **literature-based discovery (LBD)**. Swanson (1986) famously connected two disjoint literatures — dietary fish oil and Raynaud's syndrome — that shared intermediate concepts but had never been co-cited, formalised as the ABC model (if A relates to B and B to C, then A–C is a candidate hypothesis). Weeber et al. (2001) operationalised this with concept extraction, and later surveys (e.g. Henry and McInnes, 2017) show LBD remains active in biomedicine. Classic LBD relies on curated vocabularies (e.g. MeSH); ResearchGraph instead substitutes dense sentence embeddings for the concept layer, trading precision of controlled terms for coverage and domain-independence.

The complementary formal framing is **link prediction** (Liben-Nowell and Kleinberg, 2007), which scores the likelihood of a missing edge from network structure using measures such as common neighbours and Adamic–Adar (Adamic and Adar, 2003). ResearchGraph inverts the usual goal: rather than predicting edges that will appear, it surfaces pairs that are *semantically* close but *structurally* separated — i.e. high embedding similarity but assigned to different communities by Louvain modularity optimisation (Blondel et al., 2008; Fortunato, 2010). The pilot result that the strict meta-graph-isolation definition yields no pairs at small scale (§3.4) is consistent with link-prediction intuition: in a small dense graph almost everything is reachable, so genuine structural isolation only emerges in large, sparse corpora.

### 2.3 Semantic similarity and embeddings

Lexical retrieval (TF-IDF; Spärck Jones, 1972) is a strong, cheap baseline but suffers from *vocabulary mismatch* — papers that describe the same idea with different words score as dissimilar. Dense neural representations address this: **Sentence-BERT** (Reimers and Gurevych, 2019) fine-tunes a siamese transformer so that cosine similarity in embedding space approximates semantic similarity, and **SPECTER** (Cohan et al., 2020) specialises this for scientific documents using citation-informed training. ResearchGraph uses the compact `all-MiniLM-L6-v2` model: the prototype confirms the expected benefit — for seed `2307.05639` the second-ranked neighbour (`2402.05964`, *Transformer Compression*) is retrieved by SBERT but missed by TF-IDF (Figure 1), and the embedding system outperforms TF-IDF on the pilot benchmark (§3.4). A larger model (e.g. SPECTER, `all-mpnet-base-v2`) is a candidate upgrade, traded off against CPU latency for the planned 2,000-paper corpus.

### 2.4 Evaluation methodology

Because the system is a ranking tool, the appropriate measure is **precision@k** (Manning, Raghavan and Schütze, 2008), reported here as macro precision@5 averaged over seeds. A central methodological risk — surfaced by the adversarial review of this very project (§3.4) — is the *relevance oracle*: if "relevant" is defined too broadly it becomes constantly true and cannot distinguish systems. The pilot therefore uses identical *primary* arXiv category as a conservative automatic proxy, while acknowledging it under-counts genuine cross-category relatedness; the full study will use blind manual labels over a 50-seed set. This mirrors standard IR practice of separating a cheap automatic proxy for iteration from a costly human gold standard for final claims, and it is why the report presents the pilot numbers as directional rather than definitive.

### 2.5 Synthesis

ResearchGraph sits at the intersection of these four threads: it borrows LBD's "find the missing link" goal, link prediction's structural formalism, Sentence-BERT's semantic similarity, and IR's precision@k evaluation, and adds the two features Table 1 shows are absent from existing tools — an explicit, tunable under-connection signal and mandatory per-suggestion provenance.

---

## Part 3 — Design Document

### 3.1 Architecture

```
[React + D3.js]  --REST-->  [FastAPI]  <-->  [PostgreSQL + pgvector]
                                  |
                    [sentence-transformers (cached embeddings)]
                                  |
                           [arXiv API client]
```

**Measured storage (prototype):** 25 papers × 384-d embeddings ≈ **0.037 MB**; projected **≈ 2.9 MB** for 2,000 papers (linear extrapolation from verified run).

**Citation-data decision:** arXiv provides no reference lists; edges use semantic similarity and metadata co-occurrence.

### 3.2 Under-connected pair detection

Graph *G* has edges where cos(**e**_u, **e**_v) ≥ τ. **Verified τ = 0.323** (75th percentile of pairwise similarities on the 25-paper stratified corpus; 75 edges, 4 communities).

**Score:** *score(a,b) = s × 1/(1 + d_G(a,b))*.

**Strict meta-graph isolation** yielded **0 pairs** on the 25-paper corpus (all Louvain communities remain meta-connected at this scale). The strict definition is therefore carried forward as a **hypothesis to validate on the planned large, sparse 2,000-paper corpus**, not a feature claimed as working at prototype scale. **Relaxed cross-community pairs** (different Louvain community, *s* ≥ τ) are reported in Table 4 as the operational signal at small scale.

### 3.3 Requirements

**Functional requirements**

| ID | Requirement | Priority | Prototype evidence |
|----|-------------|----------|--------------------|
| F1 | Ingest arXiv CS metadata (title, abstract, categories, id) via the public API | Must | `similarity_demo.py` fetches a live stratified corpus |
| F2 | Compute and cache Sentence-BERT embeddings per paper | Must | 384-d vectors cached in `similarity_demo.json` |
| F3 | Return top-k semantically similar papers for a seed | Must | Table 3 / Figure 1 |
| F4 | Build a similarity graph and detect communities | Must | Louvain, 4 communities (Figure 2) |
| F5 | Rank under-connected (cross-community) pairs with a score | Must | Table 4 relaxed pairs |
| F6 | Show provenance for every suggestion (source ids + cosine score) | Must | All scores reported with arXiv ids |
| F7 | Interactive graph exploration in the browser | Should | Planned (React + D3) |
| F8 | Persist corpus and embeddings in PostgreSQL + pgvector | Should | Storage measured (§3.1); DB pending |

**Non-functional requirements** (NFR; targets are *design goals*, not yet measured unless stated)

| ID | Requirement | Target | Status |
|----|-------------|--------|--------|
| N1 | Similarity inference latency | < 10 s to embed a query corpus | **Met** — 0.63 s / 25 docs (§4.3) |
| N2 | API response latency (p95) | < 800 ms for a cached-seed query | Design goal — measure after FastAPI MVP |
| N3 | Reproducibility | Identical results from a pinned corpus | **Met** — `corpus_snapshot.json` + `--use-snapshot` |
| N4 | Scalability | 2,000 papers within ≈3 MB embedding store | On track — 0.037 MB / 25 papers, linear (§3.1) |
| N5 | Transparency | No suggestion without a visible score + source | **Met** in prototype output |
| N6 | Ethics/legality | Public metadata only; no scraping of full text | **Met** — arXiv API only |

The one-time model-load cost (≈9.9 s, §4.3) is explicitly excluded from N1/N2 because production will warm-start the model once at service boot.

### 3.4 Evaluation plan

**Human participants: none.**

**Full benchmark (planned):** 50 seeds, blind manual labels, Systems A/B/C.

**Pilot benchmark (executed 2026-06-12):** n = 25 seeds from a **stratified** arXiv corpus (8 primary categories across 5 seed topics). Relevance oracle = **identical primary arXiv category** (e.g. `cs.LG` = `cs.LG`). We deliberately do *not* collapse to the `cs.*` prefix: every paper is `cs.*`, so a prefix oracle is constantly true and makes the benchmark uninformative — this was a flaw in the earlier homogeneous-corpus pilot, now corrected.

| System | Macro P@5 | Δ vs. A |
|--------|-----------|---------|
| A — TF-IDF | **0.384** | — |
| B — Embedding flat | **0.400** | +0.016 |
| C — Full pipeline | **0.392** | +0.008 |

*Interpretation:* With a heterogeneous corpus and a discriminating oracle, the systems now separate meaningfully. Embeddings (B) beat lexical TF-IDF (A) by +0.016, supporting the core hypothesis that semantic similarity helps. The full pipeline (C) still beats A (+0.008) but falls *below* B: its +0.05 cross-community bonus injects diversity at a small precision cost, so the bonus weight needs tuning in the full system. Absolute P@5 values are moderate because the category oracle is conservative (it scores a genuinely related cross-category neighbour as irrelevant); the n = 50 manual benchmark will give a fairer relatedness signal. Temporal hit-rate: deferred.

### 3.5 Work plan

Six phases with a 2-week contingency buffer. The **MVP cut line** (the minimum that still constitutes a defensible submission) is: ingestion + semantic graph + under-connected-pair ranking + a P@5 evaluation against the TF-IDF baseline. Everything above that line is enhancement.

| Phase | Weeks | Deliverable | MVP? |
|-------|-------|-------------|------|
| P1 Ingestion + storage | 1–2 | arXiv client, PostgreSQL + pgvector schema, ≥2,000 papers | MVP |
| P2 Embeddings + graph | 3–4 | Cached SBERT embeddings, similarity graph, Louvain communities | MVP |
| P3 Under-connection engine | 5–6 | Strict + relaxed pair ranking with provenance | MVP |
| P4 Evaluation | 7–8 | 50-seed manual benchmark, Systems A/B/C, ablation of diversity bonus | MVP |
| P5 Web app | 9–10 | FastAPI endpoints + React/D3 interactive graph | Enhancement |
| P6 Hardening + write-up | 11–12 | Latency tuning (N2), final report | Enhancement |
| Contingency | +2 | Risk buffer (model size, ingestion volume, annotation time) | — |

**Key risks and mitigations:** (i) embedding latency at scale → cache once, batch, optionally GPU; (ii) annotation effort for n = 50 → single annotator with a written rubric, automatic proxy for iteration; (iii) strict under-connection may stay empty even at scale → relaxed cross-community ranking is the documented fallback signal.

### 3.6 Design trade-offs

| Decision | Alternative | Rationale |
|----------|-------------|-----------|
| Metadata + semantic edges | Citation graph | arXiv has no citations |
| Louvain | k-means | Respects graph topology |
| `all-MiniLM-L6-v2` | Larger models | CPU-feasible; verified on prototype |
| n = 50 (full eval) | n = 200 | Timeline + single annotator |

### 3.7 Ethics

Public arXiv metadata only; no human participants. Consistent with ethics checklist.

---

## Part 4 — Feature Prototype (Verified)

### 4.1 Feature and scope

**Executed:** Sentence-BERT similarity engine + TF-IDF contrast on a **stratified corpus of 25 arXiv papers** spanning **8 primary categories** (five seed topics fetched from distinct arXiv categories: `cs.LG`, `cs.CL`, `cs.CV`, `cs.DB`, `cs.CR`). The corpus is snapshotted to `results/corpus_snapshot.json` for reproducibility.

**Command:** `python prototype/run_all.py` (or `python prototype/similarity_demo.py --use-snapshot`)

### 4.2 Implementation

Python 3.11, `sentence-transformers`, `arxiv`, scikit-learn, `networkx`, `python-louvain`. The corpus is fetched once and snapshotted (`results/corpus_snapshot.json`); embeddings are cached in `similarity_demo.json` for the downstream graph and benchmark scripts. `run_all.py` retries each step and defaults to the `hf-mirror.com` endpoint for robust model download.

### 4.3 Prototype evaluation results (2026-06-12)

| Check | Criterion | Result |
|-------|-----------|--------|
| Inference latency | < 10 s to embed the corpus | **Pass** — 0.63 s for 25 abstracts (~0.025 s/doc); model load ≈9.94 s is a one-time cost; end-to-end incl. arXiv fetch 35.68 s |
| SBERT vs TF-IDF | ≥ 1 seed with SBERT match outside TF-IDF top-5 | **Pass** — e.g. seed 2307.05639 → 2402.05964 (cos 0.429, **not** in TF-IDF top-5) |
| Plausibility (category oracle) | ≥ 4/5 same-primary-category per seed (3 seeds) | **Mixed/Fail** — 2307.05639: 4/5; 1807.05648: 1/5; 1303.0351: 0/5. The conservative oracle scores cross-category but topically related neighbours as unrelated (e.g. `eess.IV` medical-imaging cross-listings), motivating manual n = 50 labels |

**Table 3 — Top-5 for seed 2307.05639 (GNN topic; verified)**

| Rank | Match (arXiv ID) | Match topic | cos sim | In TF-IDF top-5? |
|------|------------------|-------------|---------|------------------|
| 1 | 1807.05648 | computer vision | 0.490 | Yes |
| 2 | 2402.05964 | language model | 0.429 | **No (SBERT-only)** |
| 3 | 2103.07492 | GNN | 0.363 | Yes |
| 4 | 1905.05918 | GNN | 0.363 | No |
| 5 | 2211.12792 | GNN | 0.353 | Yes |

**SBERT-only contrast:** Seed 2307.05639 rank 2 → 2402.05964 (*A Survey on Transformer Compression*, cos **0.429**), absent from the TF-IDF top-5 — embeddings bridge a lexical gap. Figure 1 visualises this seed's top-5, with the two SBERT-only matches (TF-IDF missed) in red.

![Figure 1 — Top-5 SBERT neighbours for seed 2307.05639; red bars are SBERT-only matches absent from the TF-IDF top-5.](figures/fig_similarity_bars.png)

*Figure 1 — Top-5 SBERT neighbours for seed 2307.05639. Red bars (`2402.05964`, `1905.05918`) are retrieved by Sentence-BERT but missed by TF-IDF, illustrating the vocabulary-mismatch advantage discussed in §2.3.*

**Table 4 — Relaxed cross-community pairs (verified; τ = 0.323, strict = 0)**

| Paper *a* | Paper *b* | *s* | *C(a)* | *C(b)* | path | *score* |
|-----------|-----------|-----|--------|--------|------|---------|
| 2402.05964 (transformer compression) | 2105.01735 (HerBERT LM) | 0.510 | 1 | 2 | 1 | 0.255 |
| 2103.07492 (continual RNN) | 2402.05964 (transformer compression) | 0.431 | 2 | 1 | 1 | 0.215 |
| 2211.12792 (heterogeneous GNN) | 1609.01893 (graph-DB query optimisation) | 0.401 | 1 | 3 | 1 | 0.200 |

Figure 2 shows the Louvain community structure of the corpus, with the top relaxed under-connected pair highlighted. Note the fully isolated community (upper-left): its papers connect to each other but to nothing else at τ = 0.323, exactly the kind of structural separation the project targets at scale.

![Figure 2 — Louvain communities on the 25-paper corpus with the top under-connected pair highlighted.](figures/fig_community_graph.png)

*Figure 2 — Similarity graph over 25 arXiv papers (4 Louvain communities, 75 edges, τ = 0.323). The red dashed edge marks the top-ranked relaxed cross-community pair (`2402.05964` ↔ `2105.01735`, s = 0.51). The upper-left community is structurally isolated at this threshold.*

**Implications:** (1) Embeddings are viable for related-paper ranking and bridge lexical gaps TF-IDF misses (Table 3 rank 2; Figure 1; pilot B > A). (2) **Inference is fast** (0.63 s / 25 docs); the only latency concern is one-time model load, addressable by caching/warm start — so the production p95 target (N2) is realistic. (3) The **strict** under-connection definition produced 0 pairs at n = 25, so it is treated as a hypothesis for the large sparse corpus; the **relaxed** cross-community signal already surfaces genuinely cross-domain pairs (e.g. heterogeneous GNN ↔ graph-database query optimisation, *s* = 0.401). (4) The full pipeline's diversity bonus needs tuning (pilot C < B), which becomes a concrete evaluation task (P4) — an ablation over the bonus weight.

### 4.4 Video demonstration (Q2)

Record 3–5 min MP4 showing: (1) `python prototype/run_all.py`; (2) the stratified corpus + Table 3 output; (3) the SBERT-only contrast row (rank 2 → 2402.05964); (4) the pilot P@5 table and the cross-domain pair in Table 4; (5) brief link to the planned full system. **To be uploaded separately on Coursera Q2.**

---

## Conclusion

ResearchGraph combines link-prediction framing with provenance-aware retrieval. The **verified prototype** (2026-06-12) confirms that Sentence-BERT bridges lexical gaps TF-IDF misses and that embeddings outperform the lexical baseline on a stratified pilot (macro P@5 0.400 vs. 0.384, n = 25, 8 categories). It also yields two honest negative findings that sharpen the design: the full pipeline's cross-community bonus currently *reduces* precision relative to flat embeddings (C 0.392 < B 0.400), and the strict meta-graph under-connection definition produces no pairs at small scale — so it is reframed as a hypothesis for the planned 2,000-paper corpus, with relaxed cross-community ranking as the working signal. Remaining work: FastAPI/React MVP, large sparse ingestion, full n = 50 manual benchmark, diversity-bonus tuning, MP4 upload, and warm-start model caching.

---

## References

Adamic, L.A. and Adar, E. (2003) 'Friends and neighbors on the Web', *Social Networks*, 25(3), pp. 211–230.

arXiv (2024) *arXiv submission statistics*. Available at: https://arxiv.org/stats/monthly_submissions (Accessed: June 2026).

Ammar, W. et al. (2018) 'Construction of the Literature Graph in Semantic Scholar', *Proceedings of NAACL-HLT*, pp. 84–91.

Bender, E.M., Gebru, T., McMillan-Major, A. and Shmitchell, S. (2021) 'On the Dangers of Stochastic Parrots', *Proceedings of FAccT '21*, pp. 610–623.

Blondel, V.D., Guillaume, J.-L., Lambiotte, R. and Lefebvre, E. (2008) 'Fast unfolding of communities in large networks', *Journal of Statistical Mechanics*, 2008(10), P10008.

Cohan, A., Feldman, S., Beltagy, I., Downey, D. and Weld, D.S. (2020) 'SPECTER: Document-level Representation Learning using Citation-informed Transformers', *Proceedings of ACL 2020*, pp. 2270–2282.

Connected Papers (2020) *Connected Papers*. Available at: https://www.connectedpapers.com/ (Accessed: June 2026).

Fortunato, S. (2010) 'Community detection in graphs', *Physics Reports*, 486(3–5), pp. 75–174.

Henry, S. and McInnes, B.T. (2017) 'Literature Based Discovery: Models, methods, and trends', *Journal of Biomedical Informatics*, 74, pp. 20–32.

Kinney, R. et al. (2023) 'The Semantic Scholar Open Data Platform', *arXiv:2301.10140*.

Liben-Nowell, D. and Kleinberg, J. (2007) 'The link-prediction problem for social networks', *JASIST*, 58(7), pp. 1019–1031.

Litmaps (2021) *Litmaps*. Available at: https://www.litmaps.com/ (Accessed: June 2026).

Manning, C.D., Raghavan, P. and Schütze, H. (2008) *Introduction to Information Retrieval*. Cambridge: CUP.

Reimers, N. and Gurevych, I. (2019) 'Sentence-BERT', *Proceedings of EMNLP-IJCNLP*, pp. 3982–3992.

ResearchRabbit (2021) *ResearchRabbit*. Available at: https://www.researchrabbit.ai/ (Accessed: June 2026).

Semantic Scholar (2024) *Semantic Scholar*. Available at: https://www.semanticscholar.org/ (Accessed: June 2026).

Small, H. (1973) 'Co-citation in the scientific literature: A new measure of the relationship between two documents', *Journal of the American Society for Information Science*, 24(4), pp. 265–269.

Spärck Jones, K. (1972) 'A statistical interpretation of term specificity', *Journal of Documentation*, 28(1), pp. 11–21.

Swanson, D.R. (1986) 'Fish oil, Raynaud's syndrome, and undiscovered public knowledge', *Perspectives in Biology and Medicine*, 30(1), pp. 7–18.

Weeber, M., Klein, H., de Jong-van den Berg, L.T.W. and Vos, R. (2001) 'Using concepts in literature-based discovery', *JASIST*, 52(7), pp. 548–557.

---

## Appendix A — Reproducibility

```bash
cd prototype
pip install -r requirements.txt
# If HuggingFace is slow: set HF_ENDPOINT=https://hf-mirror.com
python run_all.py
```

Outputs: `results/corpus_snapshot.json`, `similarity_demo.json`, `pair_demo.json`, `evaluate_pilot.json`, `run_summary.json`. Re-run from the pinned corpus with `python similarity_demo.py --use-snapshot` for identical numbers. Figures 1–2 are regenerated with `python make_figures.py` (reads the cached results; no network needed).
