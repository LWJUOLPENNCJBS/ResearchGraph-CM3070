# Preliminary Report

| Field | Value |
|-------|-------|
| **Status** | ✅ FINAL v8 — grade uplift (requirements, figures, expanded lit review) |
| **Due** | 2026-06-29 21:00 HKT |
| **Weight** | **12.50%** (48+6 pts) |

## Deliverables

| Item | File / action |
|------|----------------|
| **Report (Q1 PDF)** | `final/preliminary-report.pdf` (auto-export) |
| **Prototype video (Q2 MP4)** | Script: `MP4_SCRIPT.md` |
| **Export PDF** | `python export_report_pdf.py` → HTML + PDF in `final/` |
| **Verification log** | `VERIFICATION.md` |
| **Raw results** | `../prototype/results/*.json` |

## Reproduce results

```bash
cd prototype
pip install -r requirements.txt
$env:HF_ENDPOINT="https://hf-mirror.com"   # if HuggingFace slow
python run_all.py
```

## Export PDF (automated)

```powershell
cd D:\UOL_finalProject\04-preliminary-report
python export_report_pdf.py
```

Output: `final/preliminary-report.pdf` (Coursera Q1 upload). Review screenshots: `final/review/*.png`.

## Your remaining steps

1. Upload **`final/preliminary-report.pdf`** to Coursera Q1
2. Record MP4 using **`MP4_SCRIPT.md`** (3–5 min)
3. Submit Ethics + Topics + Preliminary report with Honor Code
