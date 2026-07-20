# Manual evaluation (n=50)

Primary Final success criterion: **macro P@5 on student-labelled relevance** for Systems A/B/C.

## Rubric (written)

Label a neighbour **Relevant** if either:

1. Same research problem / task as the seed (not merely same broad field), **or**
2. Clear methodological transfer that a literature mapper should surface.

Otherwise **Not relevant**. When unsure → **Not relevant** (conservative).

Threats: single annotator, English CS abstracts only, no IAA.

## Steps

```bash
cd prototype
python manual_eval/export_label_sheet.py   # writes manual_eval/label_sheet.csv
# Fill column `label` with R or N (or Relevant / Not)
python manual_eval/score_labels.py         # writes results/manual_eval_macros.json
```

Do **not** look at system identity when labelling: the sheet shuffles A/B/C neighbours and hides scores.
