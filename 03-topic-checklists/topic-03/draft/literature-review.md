# Literature Review (Draft)

**Project:** ResearchGraph  
**Word count:** ~800 (expand for preliminary report)

---

## 1. Introduction

Literature review is foundational in CS research but time-consuming. Digital tools now map citation networks automatically. This review covers existing systems, NLP techniques for document similarity, and evaluation approaches relevant to ResearchGraph.

## 2. Literature mapping tools

**Connected Papers** (Smalheiser & Swanson, 2020; product 2020–present) visualises paper neighbourhoods from seed articles. Strength: intuitive graphs. Limitation: limited explicit “gap” explanation.

**ResearchRabbit** and **Litmaps** offer discovery via citations and timelines. They prioritise exploration over quantified gap detection.

**Semantic Scholar** (Ammar et al., 2018) provides large-scale academic search with influential citation metrics — strong retrieval, less custom graph analytics for student researchers.

**Gap for ResearchGraph:** Combine interactive graphs with embedding-based gap hints and mandatory source-paper provenance for each suggestion.

## 3. NLP and knowledge graphs

Sentence embeddings (Reimers & Gurevych, 2019 — Sentence-BERT) enable semantic similarity beyond keyword overlap — suitable for linking abstracts with shared concepts.

Knowledge graphs in academia (Paulheim, 2018) survey methods for structured representation; our scope is lighter-weight: dynamic graphs from metadata rather than full ontology engineering.

## 4. Evaluation in information retrieval

Manning, Raghavan & Schütze (2008) define precision@k and F1 for ranked results — applicable to evaluating whether suggested related papers match a labelled relevance set.

## 5. Ethics of AI-assisted research tools

Bender et al. (2021) warn of stochastic parrots — over-trusting LLM-style outputs. ResearchGraph mitigates by not generating prose summaries as fact; it surfaces structural links with citations.

## 6. Conclusion

Prior work validates graph-based discovery and embedding similarity. ResearchGraph contributes a student-focused, explainable gap-suggestion layer with offline IR metrics for evaluation.

---

## Reference list (Harvard)

- Ammar, W. et al. (2018) 'Construction of the Literature Graph in Semantic Scholar', *NAACL*.
- Bender, E.M. et al. (2021) 'On the Dangers of Stochastic Parrots', *FAccT*.
- Connected Papers (2020) *Available at:* https://www.connectedpapers.com/
- Manning, C.D., Raghavan, P. and Schütze, H. (2008) *Introduction to Information Retrieval*. Cambridge: CUP.
- Paulheim, H. (2018) 'Knowledge graph refinement: A survey of approaches and evaluation methods', *Semantic Web*, 9(3).
- Reimers, N. and Gurevych, I. (2019) 'Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks', *EMNLP*.
- ResearchRabbit (2021) *Available at:* https://www.researchrabbit.ai/
- Semantic Scholar (2024) *Available at:* https://www.semanticscholar.org/
- Smalheiser, N.R. and Swanson, D.R. (2020) 'Arrowsmith 2000: Overview and evaluation', *Library Trends* (historical basis for graph discovery tools).
