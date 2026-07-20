# Final evaluation plan (Topic 10)

## Goal

On a **manually labelled** 50-seed set, macro P@5 for System B (and preferably C) exceeds TF-IDF System A.

## Protocol

1. Freeze corpus snapshot (target ≥200 papers if time; else n=50 automatic set + extra seeds).  
2. For each seed, list top-10 by Systems A/B/C without scores shown to annotator.  
3. Annotator labels each neighbour: Relevant / Not (written rubric: same research problem or clear methodological transfer).  
4. Compute macro P@5; report also P@10.  
5. Re-run diversity-bonus ablation {0, 0.02, 0.05, 0.08, 0.10} under manual oracle.  
6. Report threats: single annotator, English CS only, abstract-only text.

## Already done (automatic oracles)

| Corpus | A | B | C |
|--------|---|---|---|
| n=25 frozen | 0.384 | 0.400 | 0.392 |
| n=50 threshold | 0.524 | 0.564 | 0.576 |
| n=50 mutual_knn | 0.524 | 0.564 | 0.556 |

## Pass bar for Final write-up

- Manual study completed OR explicit limitation if incomplete  
- Tables match JSON in `prototype/results/`  
- No fabricated metrics
