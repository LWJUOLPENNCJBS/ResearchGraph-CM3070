# Draft Report — Approximate Word Counts

**File:** `draft/draft-report.md` (mirrored to `final/draft-report.md`)  
**Counted:** 2026-07-20  
**Method:** Chapter body prose only; excludes title page/metadata, References, Appendix, markdown image lines, italic figure captions, and fenced code blocks. Table cell text is included. A verifier script may recount with a slightly different tokeniser.

| Chapter | Heading marker | Approx. words | Section max | Status |
|---------|----------------|---------------|-------------|--------|
| 1. Introduction | 900/1000 | **902** | 1000 | OK |
| 2. Literature review | 2000/2500 | **1992** | 2500 | OK |
| 3. Design | 1600/2000 | **1626** | 2000 | OK |
| 4. Implementation | 1600/2000 | **1582** | 2000 | OK |
| 5. Evaluation | 1750/2500 | **1764** | 2500 | OK |
| 6. Conclusion | 700/1000 | **688** | 1000 | OK |
| **Total body** | — | **~8554** | **≤9500** | **In band (8500–9200 target)** |

## Notes

- Headroom to hard max: ≈950 words.
- Verified pilot metrics cited: A 0.384, B 0.400, C 0.392, τ=0.323, n=25, 8 categories (`prototype/results/evaluate_pilot.json`).
- No FastAPI/React/Postgres claimed; Iteration 1 = CLI prototype only.
- Helper recount script: `draft/_count_words.py`.
