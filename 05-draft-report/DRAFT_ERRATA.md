# Draft report errata (post adversarial review 2026-07-20)

Submitted Draft PDF remains historical. **Final must incorporate these corrections.**

| Location (draft) | Issue | Correct statement |
|------------------|-------|-------------------|
| §5.2 source path for n=25 macros | Cites `results/evaluate_pilot.json` | Use `results/iteration1_n25/evaluate_pilot.json` |
| §1 / §5.4 / §6.1 n=50 C=0.576 as “the” result | Threshold-only cherry-pick | Report **both** modes via `iteration2_compare.json`; live default C=**0.556** (`mutual_knn`) |
| Obj.3 / §5.9 / §6.2 “strict = 0 at n ≤ 50” | False under mutual_knn (85) | “strict_union = 0 under **threshold**; = 85 under **mutual_knn**” |
| N2 “not measured” | Stale | `latency_n2.json` exists; state TestClient + cached-embedding limitation |
| Table 1 ResearchGraph “Open ✓” | No public repo at Draft time | Tick only after GitHub URL live |
| Success criterion “manual n=50” | Still unmet at Draft | Complete labels or demote criterion before claiming Met |

See also: `prototype/METRICS_PIN.md`, `00-admin/ADVERSARIAL_REVIEW_3ROUNDS.md`.
