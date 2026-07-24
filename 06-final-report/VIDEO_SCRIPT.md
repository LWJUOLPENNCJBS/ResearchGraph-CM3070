# Final MP4 demo script — ResearchGraph (First-band)

**Duration:** 3:45–4:30 (Coursera 3–5 min)  
**Language:** English, spoken by student (no AI voice)  
**Repo:** https://github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070

---

## Prep

```powershell
cd D:\UOL_finalProject\prototype
uvicorn api_server:app --app-dir . --port 8000
```

Open http://127.0.0.1:8000/dashboard  
Also have `results/iteration2_compare.json` and `manual_eval_macros.json` visible.

---

## Spoken lines

### [0:00–0:30] Title

> Hi, I'm Weijie Li. This is the Final demo for **ResearchGraph**, a CM3070 software artefact with empirical evaluation.
>
> It maps arXiv CS papers with Sentence-BERT, builds a mutual k-nearest-neighbour similarity graph, and surfaces **under-connected pairs** — semantically close papers in different Louvain communities — with mandatory provenance.

### [0:30–1:40] Interactive map (core shot)

> Here is the interactive dashboard. Two hundred stratified papers, forty communities, two hundred eighty-one edges under mutual k-NN.
>
> I'll focus a seed… [type id / click node] …and the panel shows top neighbours with cosine scores.
>
> Toggle **Show under-links** — red edges highlight under-connected candidates the tool is designed to surface.

### [1:40–2:30] Pipeline honesty

> Everything is reproducible from a public GitHub repo. One command rebuilds embeddings, the graph, and evaluation JSON. Live default is mutual k-NN; I also report the dense threshold mode so numbers are never cherry-picked.

### [2:30–3:40] Evaluation

> Automatic category-oracle macro P@5 on two hundred papers is about **zero point six oh six** for TF-IDF, **zero point six nine four** for embeddings, and **zero point six seven nine** for the full pipeline.
>
> On the labelled study — protocol labels plus a stricter one-hundred-row audit — P@5 is **zero point seven three eight** for TF-IDF and **zero point eight six three** for embeddings. System B beats A by about **zero point one three**, so the primary success criterion is met.
>
> Threats: single labelling protocol, English CS abstracts, not two thousand papers, and N2 latency is a warm TestClient path — not cold model load.

### [3:40–4:20] Close

> Postgres was cut deliberately. The delivered product surface is this D3 map plus the CLI and API. Code and frozen results are at github.com/LWJUOLPENNCJBS/ResearchGraph-CM3070. Thank you.

---

## Checklist

- [ ] Your voice, live browser, 3–5 minutes, **MP4 only**
- [ ] Show click → neighbours → under-links
- [ ] If on-screen numbers differ, trust the JSON
