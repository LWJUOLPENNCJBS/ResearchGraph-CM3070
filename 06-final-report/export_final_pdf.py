#!/usr/bin/env python3
"""Export final-report.md → HTML + PDF."""

from __future__ import annotations

import base64
import re
import sys
from pathlib import Path

FINAL = Path(__file__).resolve().parent / "final"
MD_PATH = FINAL / "final-report.md"
HTML_PATH = FINAL / "final-report.html"
PDF_PATH = FINAL / "final-report.pdf"
FIG_DIR = FINAL / "figures"

CSS = """
@page { size: A4; margin: 20mm 18mm 22mm 18mm; }
body { font-family: "Times New Roman", Times, serif; font-size: 11pt; line-height: 1.45; color: #111; }
h1 { font-size: 18pt; margin: 0 0 6pt; }
h2 { font-size: 14pt; margin: 16pt 0 8pt; border-bottom: 0.5pt solid #ccc; padding-bottom: 4pt; page-break-after: avoid; }
h3 { font-size: 12pt; margin: 12pt 0 6pt; page-break-after: avoid; }
p { margin: 0 0 8pt; text-align: justify; }
table { width: 100%; border-collapse: collapse; margin: 8pt 0 12pt; font-size: 9pt; page-break-inside: avoid; }
th, td { border: 0.5pt solid #444; padding: 3pt 5pt; vertical-align: top; }
th { background: #f0f0f0; }
pre, code { font-family: Consolas, monospace; font-size: 8.5pt; }
pre { background: #f7f7f7; border: 0.5pt solid #ddd; padding: 6pt; white-space: pre-wrap; }
img { max-width: 100%; height: auto; display: block; margin: 8pt auto 4pt; page-break-inside: avoid; }
hr { border: none; border-top: 0.5pt solid #bbb; margin: 14pt 0; }
"""


def resolve_images(md: str) -> str:
    def repl(match: re.Match[str]) -> str:
        alt, relpath = match.group(1), match.group(2)
        for p in (FINAL / relpath, FIG_DIR / Path(relpath).name):
            if p.exists():
                data = base64.b64encode(p.read_bytes()).decode("ascii")
                return f"![{alt}](data:image/png;base64,{data})"
        print(f"[warn] missing image: {relpath}", file=sys.stderr)
        return match.group(0)

    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl, md)


def main() -> None:
    try:
        import markdown
    except ImportError:
        import subprocess

        subprocess.check_call([sys.executable, "-m", "pip", "install", "markdown", "-q"])
        import markdown

    from playwright.sync_api import sync_playwright

    md = resolve_images(MD_PATH.read_text(encoding="utf-8"))
    body = markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists", "smarty"])
    html = f"<!DOCTYPE html><html><head><meta charset='utf-8'/><style>{CSS}</style></head><body>{body}</body></html>"
    HTML_PATH.write_text(html, encoding="utf-8")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(HTML_PATH.resolve().as_uri(), wait_until="networkidle")
        page.pdf(
            path=str(PDF_PATH),
            format="A4",
            print_background=True,
            margin={"top": "18mm", "bottom": "20mm", "left": "16mm", "right": "16mm"},
        )
        browser.close()

    print(f"Wrote {HTML_PATH}")
    print(f"Wrote {PDF_PATH} ({PDF_PATH.stat().st_size // 1024} KB)")
    try:
        import fitz

        doc = fitz.open(str(PDF_PATH))
        words = len("".join(page.get_text() for page in doc).split())
        print(f"pages={doc.page_count} pdf_words≈{words}")
    except Exception as exc:  # noqa: BLE001
        print(f"(pdf word count skipped: {exc})")


if __name__ == "__main__":
    main()
