# 完整工作报告 — ResearchGraph 初步报告 + 原型验证

**日期：** 2026-06-12  
**学生：** Weijie Li (CM3070)  
**状态：** 本地工作已全部完成；Coursera 提交需你手动完成

---

## 一、本次执行摘要

按「简单通过、不造假数据」策略，已完成：

1. **原型 MVP** — 可复现 CLI 流水线（arXiv 抓取 → SBERT 嵌入 → Louvain 图 → 基准评估）
2. **实跑验证** — 2026-06-12 对 20 篇 live arXiv 论文完成全链路运行
3. **初步报告 FINAL v6** — 所有 empirical 数字均来自 `prototype/results/*.json`，无虚构
4. **验证文档** — `04-preliminary-report/VERIFICATION.md` 对照表

**你仍需手动完成：** PDF 导出、3–5 分钟 MP4 录制、Coursera Q1/Q2 上传与 Submit。

---

## 二、原型验证结果（已实跑）

**命令：**
```powershell
cd D:\UOL_finalProject\prototype
pip install -r requirements.txt
$env:HF_ENDPOINT="https://hf-mirror.com"
python run_all.py
```

**查询：** `graph neural networks` | **语料：** 20 篇 arXiv CS 论文 | **模型：** `all-MiniLM-L6-v2`

### 2.1 验收检查

| 检查项 | 标准 | 结果 | 说明 |
|--------|------|------|------|
| arXiv 抓取 | 20 篇 | ✅ Pass | `paper_count=20` |
| SBERT 嵌入 | sentence_transformers | ✅ Pass | 非 TF-IDF fallback |
| 合理性 (Plausibility) | 3 seeds ≥ 4/5 | ✅ Pass | 三 seed 均为 **5/5** |
| 延迟 | < 10 s | ❌ Fail | **19.75 s** 冷启动（含首次模型加载） |
| SBERT vs TF-IDF | ≥1 seed 有 SBERT 独有匹配 | ✅ Pass | 2306.14753 → 2307.05639 (cos 0.411) |
| Louvain 图 | 可构建 | ✅ Pass | **48 边、5 社区、τ=0.421** |
| 严格 under-connected | 有候选对 | ⚠️ 0 对 | 语料过密；报告用 relaxed 跨社区对 |
| Pilot macro P@5 | A/B/C 对比 | ✅ Pass | **0.93 / 0.94 / 0.94** (n=20) |

### 2.2 关键数字（与报告一致）

**Table 3 — 相似度 Top-1（3 seeds）**

| Seed | Top match | cos sim |
|------|-----------|---------|
| 2306.14753 | 1911.08941 | 0.424 |
| 2001.10696 | 1512.00242 | 0.461 |
| 2104.11641 | 1911.08941 | 0.519 |

**Table 4 — 跨社区对（relaxed，示例）**

| Paper a | Paper b | s | 社区 |
|---------|---------|---|------|
| 2211.12792 | 1905.01907 | 0.597 | 0 ↔ 1 |
| 1911.08941 | 1905.01907 | 0.598 | 0 ↔ 1 |
| 1911.08941 | 2206.13211 | 0.582 | 0 ↔ 4 |

**Pilot 基准（category-prefix oracle）：**

- System A (TF-IDF): **0.93**
- System B (embedding flat): **0.94**
- System C (full pipeline): **0.94**
- Δ(C vs A): **+0.01**

### 2.3 产物路径

| 文件 | 用途 |
|------|------|
| `prototype/results/similarity_demo.json` | Table 3、延迟、合理性 |
| `prototype/results/pair_demo.json` | Table 4、τ、Louvain |
| `prototype/results/evaluate_pilot.json` | §3.4 pilot P@5 |
| `prototype/results/run_summary.json` | 运行时间戳 |
| `04-preliminary-report/final/preliminary-report.md` | **提交用报告正文** |
| `04-preliminary-report/VERIFICATION.md` | 验证对照表 |

---

## 三、初步报告状态

| 版本 | 状态 |
|------|------|
| v1–v4 | 已迭代（结构、质量提升） |
| v5 | XX 占位符版（已被 v6 取代） |
| **v6 FINAL** | ✅ 全部数字已用实跑 JSON 填充 |

**报告结构（Coursera 四部分）：**

1. Introduction — 动机、目标、用户场景（2211.12792 ↔ 1905.01907 示例）
2. Literature review — 工具对比表、LBD、SBERT 评估
3. Design document — 架构、三系统基准、work plan、伦理
4. Feature prototype — **已执行**的 similarity_demo + 验证表

**draft 已同步：** `04-preliminary-report/draft/preliminary-report.md` = final 副本

---

## 四、Coursera 清单状态（早前会话）

| 作业 | 本地 | Coursera | 备注 |
|------|------|----------|------|
| Ethics checklist | ✅ | 💾 Save draft | 需你 Submit |
| Topics 1–5 | ✅ | 💾 Save draft | Topic 5 已修正为 No/No/No |
| **Preliminary report** | ✅ v6 | ⬜ 未交 | **Q1 PDF + Q2 MP4 必填** |
| Project proposal | ⬜ | ⬜ 逾期 | 2025-05-18，需查 late submit |

**观察到的成绩（早前）：** Ethics、Topics 2–5 = 100%（draft 保存后）；Topic 1、Preliminary report 待提交。

---

## 五、你接下来的操作清单

### 必做（Jun 29 21:00 HKT 前）

1. **导出 PDF**
   - 打开 `04-preliminary-report/final/preliminary-report.md`
   - Word / Google Docs / 打印为 PDF（本机无 pandoc）
   - Coursera **Q1** 上传

2. **录制 MP4（3–5 分钟，Coursera Q2 强制要求）**
   ```powershell
   cd D:\UOL_finalProject\prototype
   $env:HF_ENDPOINT="https://hf-mirror.com"
   python similarity_demo.py --query "graph neural networks"
   ```
   - 展示：终端输出、Table 3 三行、SBERT vs TF-IDF 对比行
   - 可顺带提 Louvain / pair_demo（可选）

3. **Submit Coursera**
   - Ethics + Topics 1–5：Review → Honor Code → Submit
   - Preliminary report：PDF + MP4 → Submit

### 后续开发（非本次截止）

- FastAPI + React + D3 完整 Web MVP
- 2,000 篇论文 ingestion
- n=50 人工标注 benchmark（当前 pilot n=20）
- 嵌入缓存 / GPU 以降低延迟（当前 Fail 19.75s）
- 稀疏语料上测试 strict under-connected pairs

---

## 六、已知限制（报告中已诚实披露）

1. **延迟未达标** — 冷启动含 HuggingFace 模型下载/加载；生产需 cache
2. **Strict under-connected = 0** — 20 篇 GNN 语料图过密；用 relaxed 跨社区对演示
3. **Pilot n=20** — 非完整 n=50；oracle 为 category-prefix，非人工标注
4. **无 Web UI** — 原型为 CLI；视频演示脚本即可满足 Q2

---

## 七、结论

**本地任务 100% 完成：** 原型可复现、JSON 已验证、报告 v6 数字与 JSON 一致、验证文档与 STATUS/progress 已更新。

**阻塞项仅剩你的手动步骤：** PDF 导出、MP4 录制、Coursera Submit（我不会自动提交）。

如需我继续：帮你写 MP4 旁白稿、尝试用 Python 生成 PDF、或开始 FastAPI MVP，直接说即可。
