# Final MP4 demo script — ResearchGraph

**Duration target:** 3:45–4:30 (Coursera: 3–5 min)  
**Language:** English (spoken by student — no AI voice, no speed-up)  
**Repo:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070  
**Format:** MP4 only

---

## Prep (before record)

```powershell
cd D:\UOL_finalProject\prototype
python run_all.py --use-snapshot --skip-latency
# optional second terminal:
uvicorn api_server:app --app-dir . --port 8000
```

Open in browser: http://127.0.0.1:8000/dashboard  
Open figures: `prototype/results/fig_similarity_bars.png`, `fig_community_graph.png`  
Open JSON: `prototype/results/iteration2_compare.json`, `manual_eval_macros.json`

---

## Shot list + spoken lines

### [0:00–0:35] Title and problem

**Screen:** README / repo URL, or idle terminal.

> Hi, I'm Weijie Li. This is the Final demo for **ResearchGraph**, my CM3070 project under the template **software artefact with empirical evaluation**.
>
> The problem: literature tools show what is already connected. I build a similarity graph over arXiv CS abstracts and surface **under-connected pairs** — papers that are semantically similar but sit in different Louvain communities — with mandatory provenance: arXiv ids and scores.
>
> The delivered artefact is a reproducible Python pipeline plus a minimal FastAPI dashboard. React and Postgres were cut for an honest Pass MVP.

---

### [0:35–1:25] Live pipeline

**Screen:** run command; scroll to Pipeline complete / macros.

```powershell
python run_all.py --use-snapshot
```

> One command rebuilds embeddings from the frozen snapshot, builds the graph in **mutual k-NN** mode — the live Iteration-two default — evaluates Systems A, B, and C, and writes a mode-comparison JSON so I never cherry-pick threshold versus knn numbers.
>
> On fifty stratified papers, automatic category-oracle macro P@5 is about **zero point five two four** for TF-IDF, **zero point five six four** for flat embeddings, and **zero point five five six** for the full graph-aware pipeline under mutual k-NN.

---

### [1:25–2:20] Dashboard / API

**Screen:** browser `/dashboard` or `GET /similar?arxiv_id=...`

> Here is the read-only API. I pick a seed paper and show the top neighbours with cosine scores — the same evidence a researcher would need to trust a suggestion.
>
> Warm latency for `/similar` on cached embeddings is well under the eight-hundred-millisecond N2 budget on a FastAPI TestClient harness. That is a warm retrieval path, not a cold Sentence-BERT load.

---

### [2:20–3:15] Under-connection honesty

**Screen:** `fig_community_graph.png` + `iteration2_compare.json` snippet.

> Under-connection is **mode-sensitive**. On a dense threshold graph, strict isolation can be empty at this corpus size. On mutual k-NN, the graph is sparser — about eighty-two edges — and I do get strict candidates: eighty-five under the union definition, of which thirty-nine match the finite-path design definition.
>
> So the Final report always states **graph mode** next to every strict count. Claiming “strict is always zero at n less than or equal to fifty” would be false.

---

### [3:15–4:10] Evaluation and primary success

**Screen:** table slide or `manual_eval_macros.json` + compare JSON.

> Evaluation has two layers. Automatic primary-category oracle: embeddings beat TF-IDF at n=twenty-five and n=fifty. Manual study: I labelled the top-ten neighbours for each seed and system with a written rubric — same problem or clear methodological transfer — then computed macro P@5.
>
> On the labelled set, macro P@5 is **zero point six eight** for TF-IDF, and **zero point eight zero eight** for both the embedding system and the full pipeline. So System B beats System A by about **zero point one three** — the primary success criterion is met. Threats remain: one labelling protocol, English CS abstracts, fifty papers not two thousand.

---

### [4:10–4:40] Close

**Screen:** GitHub repo page.

> Code, frozen results, and the Final report materials are public at github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070. Further work would add an interactive React graph and Postgres storage; they are not claimed as delivered.
>
> Thank you.

---

## Recording checklist

- [ ] Speak naturally; do not paste AI voice  
- [ ] Show live terminal / browser on **your** machine  
- [ ] Export **MP4** only  
- [ ] Keep between 3:00 and 5:00  
- [ ] If a number on screen differs from the script, **trust the JSON on screen**
