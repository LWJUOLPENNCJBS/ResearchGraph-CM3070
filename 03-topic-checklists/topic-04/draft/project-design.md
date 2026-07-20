# Project Design (Draft)

**Project:** ResearchGraph

---

## 1. Architecture

```
[React UI] ←REST→ [FastAPI] ←→ [PostgreSQL]
                      ↓
              [Embedding service]
              (sentence-transformers)
                      ↓
              [arXiv API client]
```

## 2. Modules

| Module | Responsibility |
|--------|----------------|
| IngestionService | Fetch arXiv metadata; normalise authors, categories, abstracts |
| GraphBuilder | Nodes = papers; edges = citation + semantic similarity (> threshold) |
| SimilarityEngine | Compute embeddings; cosine similarity |
| GapSuggester | Find low-density bridges between clusters; rank by novelty score |
| APILayer | `/search`, `/graph/{seed}`, `/gaps/{seed}` |

## 3. Data model (simplified)

- **Paper:** id, arxiv_id, title, abstract, categories, published_date
- **Edge:** source_id, target_id, weight, type (citation | semantic)

## 4. UI views

1. Search bar (topic / arXiv ID)
2. Force-directed graph (D3.js)
3. Side panel: gap suggestions with links to papers

## 5. Non-functional requirements

- Response time < 3s for 20-node graph
- Cache embeddings in DB
- Rate-limit arXiv API calls

## 6. Risks

| Risk | Mitigation |
|------|------------|
| API rate limits | Cache + batch requests |
| Graph clutter | Max nodes slider; filter by year |
| Embedding drift | Pin model version in config |
