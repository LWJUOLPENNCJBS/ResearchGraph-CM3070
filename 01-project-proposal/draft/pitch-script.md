# Pitch Script (~90 seconds)

**Project:** ResearchGraph — AI-Assisted Literature Mapping for Computer Science

---

Hi, I'm Weijie Li. My final-year project is **ResearchGraph**.

**Problem:** When starting research in a new CS area, it's hard to see how papers connect. Tools like Connected Papers help, but they don't clearly highlight *gaps* — topics that are under-linked and worth exploring.

**Solution:** ResearchGraph is a web app that pulls public metadata from arXiv, builds an interactive graph of papers and concepts, and uses NLP embeddings to suggest research gaps — always linking back to source papers so suggestions are explainable.

**Tech:** React frontend, FastAPI backend, PostgreSQL, and sentence-transformers for similarity.

**Evaluation:** I'll use a fixed test set of 50 abstracts and measure precision@k and F1 — no human participants, keeping ethics straightforward.

**Demo vision:** Search "graph neural networks" → see a live graph → click a suggested gap → jump to supporting papers.

Thank you.
