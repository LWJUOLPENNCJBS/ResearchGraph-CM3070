# Ethics Checklist — Draft Answers

> **NOT SUBMITTED.** Review every answer before copying to Coursera.  
> Project: **ResearchGraph** (see `notes/PROJECT_BRIEF.md`)

---

## Q1 — Exceptional ethical issues?

**Answer: No**

This is a desk-based software project using publicly available academic metadata (arXiv). It does not involve dangerous environments, illegal conduct, or extremist groups.

---

## Q2 — Human participants (free text)

**Answer:**

This project does **not** involve human participants. Evaluation uses:

- Publicly available paper metadata from the arXiv API (no personal data).
- A fixed test corpus of 50 paper abstracts with labels created by the developer for offline metric calculation (precision@k, F1). This is not participant recruitment; it is standard test-set evaluation.
- Automated usability checks against a predefined checklist (e.g. WCAG-oriented UI checks, response-time benchmarks).

Therefore: no recruitment, rewards, consent forms, covert observation, or deception apply. If future informal feedback is sought from peers, it would be optional, anonymised, and covered by a separate consent note — not planned for the current evaluation phase.

---

## Q3 — Participants not properly informed?

**Answer: No**

---

## Q4 — Participants without explicit consent?

**Answer: No**

---

## Q5 — Participants under 18?

**Answer: No**

---

## Q6 — Participants with learning difficulties / severe cognitive disability?

**Answer: No**

---

## Q7 — Participants in a care home?

**Answer: No**

---

## Q8 — Participants in legal custody?

**Answer: No**

---

## Q9 — Other vulnerable participants?

**Answer: No**

---

## Q10 — Ethical concerns (animals / AI / bystanders / environment)?

**Answer: Yes**

**Scope:** The product uses machine learning (sentence embeddings) and may affect how users interpret research landscapes. Considerations:

- **AI:** Model outputs are suggestions, not authoritative claims; UI includes disclaimers. Training/inference uses public text only; no private user uploads required for core demo.
- **Bystanders/society:** Low risk — tool supports academic discovery; mitigated by not presenting automated suggestions as peer-reviewed fact.
- **Animals / environment:** Not applicable. Minimal cloud compute; local development preferred where possible.

---

## Q11 — Harm beyond normal life risks?

**Answer: No**

No physical or psychological harm to participants. Worst case is misleading graph layout — mitigated by showing source papers and confidence scores.

---

## Q12 — Conflicts of interest?

**Answer: No**

Independent academic project; no commercial sponsor or financial incentive tied to outcomes.

---

## Q13 — Explain any Yes answers (free text)

**Answer:**

See Q10. AI ethics mitigations:

1. Transparency: every suggested “gap” links to source papers.
2. Limitation statements in UI and report.
3. No automated decisions affecting individuals’ rights or employment.
4. Public-data-only pipeline documented in design spec.
5. Bias awareness: arXiv CS subset may under-represent certain regions/topics — noted as limitation in evaluation section.

---

## Q14 — Personal data confirmation

**Answer: Yes**

I confirm I have read the personal data notes. Any developer test accounts use password-protected storage; no participant recordings; no images/videos of individuals collected.

---

## Pre-submit checklist

- [ ] User reviewed all answers
- [ ] Copy to Coursera manually
- [ ] Tick honor code checkbox
- [ ] Submit (user only)
