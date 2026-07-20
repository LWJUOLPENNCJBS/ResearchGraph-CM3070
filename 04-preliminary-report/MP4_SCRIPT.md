# MP4 演示旁白稿 — ResearchGraph Feature Prototype (Q2)

**目标时长：** 3 分 45 秒 – 4 分 15 秒（Coursera 要求 3–5 分钟）  
**语言：** 英文（面向 tutor marker）  
**录制建议：** 全屏终端 + 偶尔切到 `final/review/` 里的图或本地打开 PDF 的 Part 4；不要读稿，自然说话即可。

---

## 录制前准备（30 秒）

```powershell
cd D:\UOL_finalProject\prototype
python run_all.py
```

确保终端里已出现 `Pipeline complete.` 和 pass_criteria JSON。  
旁边打开：`04-preliminary-report/final/preliminary-report.pdf` 翻到 Part 4，或打开 `final/review/04b_figure1_bars.png` 与 `05_figure2_tables.png`。

---

## 分镜脚本

### [0:00 – 0:35] 开场 — 问题与原型范围

> Hi, I'm Weijie Li. This is the feature prototype for **ResearchGraph** — a tool that helps CS researchers map arXiv literature and surface **under-connected pairs**: papers that are semantically similar but sit in different communities on a similarity graph.
>
> For this preliminary milestone I implemented the **core uncertain feature** — not the full web UI — using a Python pipeline: fetch papers from arXiv, embed abstracts with Sentence-BERT, build a Louvain community graph, and benchmark retrieval against a TF-IDF baseline.

**画面：** 终端 idle，或项目文件夹结构一闪而过。

---

### [0:35 – 1:25] 运行流水线

> I'll run the full pipeline with one command.

**画面：** 输入并执行：

```powershell
cd D:\UOL_finalProject\prototype
python run_all.py
```

> This fetches a **stratified corpus** — twenty-five papers across five topics like graph neural networks, language models, and computer vision — embeds them, detects communities, and runs a pilot precision-at-five benchmark. The corpus is snapshotted so the numbers are reproducible.

**画面：** 滚动终端输出，停在这些行上：
- `plausibility_ge_4_of_5_all_seeds`
- `inference_under_10s: true`
- `A_tfidf / B_embedding_flat / C_full_pipeline` 数值
- `Pipeline complete.`

---

### [1:25 – 2:20] Figure 1 — SBERT 优于 TF-IDF

> The first evaluation question is: does semantic embedding add value over lexical TF-IDF?
>
> Here is seed paper **2307.05639**. Sentence-BERT's top-five neighbours are shown in this chart. The **red bars** are papers SBERT found but TF-IDF missed — for example **2402.05964**, a survey on transformer compression, with cosine similarity **0.429**.
>
> That's vocabulary mismatch: the two papers use different words but similar ideas. On the pilot benchmark, System B — flat embeddings — beats TF-IDF by **plus zero point zero one six** in macro precision-at-five.

**画面：** 展示 `fig_similarity_bars.png` 或 PDF 里的 Figure 1；鼠标指红色柱 `2402.05964`。

---

### [2:20 – 3:15] Figure 2 — 跨社区 under-connected pair

> The second feature is under-connected pair detection. This Louvain graph has **four communities** and **seventy-five edges** at threshold tau equals **0.323**.
>
> The dashed red edge highlights a cross-community pair: a transformer-compression survey and a language-model paper — similar in embedding space but in different Louvain communities.
>
> A more interesting cross-domain example in the report is a **heterogeneous GNN paper** linked to a **graph-database query optimisation** paper — cosine **0.401** — which is exactly the kind of link a researcher might miss when reading only within one sub-field.

**画面：** 展示 `fig_community_graph.png` 或 PDF Figure 2；可顺带指 Table 4 第三行。

---

### [3:15 – 4:00] 评估结果与诚实结论

> The pilot benchmark uses twenty-five seeds and a conservative oracle: identical primary arXiv category. Macro precision-at-five is **0.384** for TF-IDF, **0.400** for embeddings, and **0.392** for the full pipeline with a diversity bonus.
>
> Two honest findings: first, embeddings help; second, the diversity bonus currently **hurts** precision compared to flat embeddings — so the weight needs tuning in the final system. Strict meta-graph isolation found **zero pairs** at this scale; that's deferred to the planned two-thousand-paper corpus.
>
> Inference is fast — **under one second** for twenty-five abstracts once the model is loaded.

**画面：** PDF §3.4 表格或终端里的 `evaluate_pilot.json` 摘要。

---

### [4:00 – 4:15] 收尾 — 与完整系统的关系

> This prototype validates the technical core. The remaining work is a FastAPI and React front-end, larger ingestion, and a fifty-seed manual benchmark. Thank you.

**画面：** 回到终端 `Pipeline complete.` 或项目 README。

---

## 检查清单（录完自查）

- [ ] 时长 3:00 – 5:00
- [ ] 文件格式 **MP4**
- [ ] 展示了**可运行的代码**（不是静态 PPT）
- [ ] 提到了 **SBERT vs TF-IDF** 和 **Louvain / under-connected pairs**
- [ ] 至少一个**实测数字**（P@5 或 cosine similarity）
- [ ] 声音清晰，屏幕文字可读

---

## 可选备用句（若某步失败）

若 `run_all.py` 网络失败：

> I already ran this earlier; here are the cached results in `prototype/results/`, and I'm re-running with `--use-snapshot` to show reproducibility.

```powershell
python similarity_demo.py --use-snapshot
python pair_demo.py
python evaluate_pilot.py
```
