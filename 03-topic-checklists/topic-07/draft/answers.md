# Topic 7 Checklist — Draft Answers

> Project: ResearchGraph · Topic 7 = test Iteration 1 + ship Iteration 2  
> URL: https://www.coursera.org/learn/uol-cm3070-computer-science-final-project/assignment-submission/XwQmk/topic-7-checklist

| # | Question | Answer |
|---|----------|--------|
| 1 | Appropriately tested first iteration? | **Yes** — pytest regression on frozen n=25 + live suite (13 tests) |
| 2 | Developed a second iteration? | **Yes** — mutual-kNN sparsified graph + dashboard API |
| 3 | Submitted prototype for peer testing? | **No** — not submitted to peer-testing assignment yet |
| 4 | What achieved this week? | See below |
| 5 | What plan next week? | See below |

---

## Q4 — What have you achieved this week?

**Testing Iteration 1.** I treated the frozen Draft corpus (`results/iteration1_n25/`) as a regression baseline and expanded automated tests to 13 pytest cases covering: primary-category oracle (not `cs.*` prefix), τ percentile selection, precision@k, A/B/C ranking invariants, exact recomputation of n=25 macros (A/B/C = 0.384/0.400/0.392), and live artefact integrity. All 13 tests pass.

**Iteration 2 development.** On the n=50 corpus I replaced the dense threshold graph with **mutual k-NN sparsification** (`pair_demo.py --mode mutual_knn --knn-k 5`):

| Graph | Edges | Communities | Strict under-connected pairs | Macro P@5 C |
|-------|-------|-------------|------------------------------|-------------|
| Iteration 1 style (threshold) | 305 | 4 | **0** | 0.576 |
| Iteration 2 (mutual k-NN) | **82** | **11** | **85** | 0.556 |

Strict isolation is now non-empty at n=50 (hypothesis from the Draft confirmed under sparsification). Embeddings still beat TF-IDF (B 0.564 > A 0.524). I also shipped a browser **dashboard** (`/dashboard` on the FastAPI server) listing communities and ranked pairs with provenance.

Evidence: `results/iteration2_compare.json`, `tests/test_iteration2.py`, `api_server.py`.

---

## Q5 — What do you plan to do next week?

1. Topic 8: keep developing; fold any Draft-report staff feedback into the evolving Final manuscript.
2. Optionally submit the Iteration 2 dashboard/CLI package to the peer-testing practice assignment if required.
3. Begin a third increment toward Final: larger corpus and/or React/D3 interactive graph (F7), plus the manual n=50 labelling rubric.
4. Measure API latency (N2) on `/similar` with a warm-started model.
