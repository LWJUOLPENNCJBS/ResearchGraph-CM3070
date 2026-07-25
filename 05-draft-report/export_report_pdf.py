#!/usr/bin/env python3
"""Export draft-report.md to styled HTML + PDF (Coursera Draft PDF).

Embeds figure PNGs as base64 so PDF rendering is self-contained.
Requires: pip install markdown playwright && playwright install chromium
"""

from __future__ import annotations

import base64
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = ROOT / "final"
FIG_SRC = Path(__file__).resolve().parents[1] / "prototype" / "results"
FIG_DIR = FINAL / "figures"

CSS = """
@page { size: A4; margin: 22mm 20mm 24mm 20mm; }
* { box-sizing: border-box; }
body {
  font-family: "Times New Roman", Times, serif;
  font-size: 11pt;
  line-height: 1.45;
  color: #111;
  max-width: 100%;
  margin: 0;
  padding: 0;
}
h1 { font-size: 18pt; margin: 0 0 6pt; page-break-after: avoid; }
h2 { font-size: 14pt; margin: 18pt 0 8pt; page-break-after: avoid; border-bottom: 0.5pt solid #ccc; padding-bottom: 4pt; }
h3 { font-size: 12pt; margin: 14pt 0 6pt; page-break-after: avoid; }
p { margin: 0 0 8pt; text-align: justify; }
ul, ol { margin: 0 0 8pt 18pt; }
li { margin-bottom: 4pt; }
table {
  width: 100%;
  border-collapse: collapse;
  margin: 10pt 0 14pt;
  font-size: 9.5pt;
  page-break-inside: avoid;
}
th, td { border: 0.5pt solid #444; padding: 4pt 6pt; vertical-align: top; }
th { background: #f0f0f0; font-weight: bold; }
pre, code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 9pt;
}
pre {
  background: #f7f7f7;
  border: 0.5pt solid #ddd;
  padding: 8pt;
  white-space: pre-wrap;
  page-break-inside: avoid;
}
code { background: #f4f4f4; padding: 1pt 3pt; }
hr { border: none; border-top: 0.5pt solid #bbb; margin: 16pt 0; }
img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 10pt auto 4pt;
  page-break-inside: avoid;
}
em.caption { display: block; font-size: 9.5pt; font-style: italic; text-align: center; margin: 0 0 12pt; color: #333; }
.meta { font-size: 10pt; margin-bottom: 4pt; }
.title-block { margin-bottom: 16pt; }
.title-block h2 { border: none; font-size: 13pt; color: #333; margin-top: 4pt; }
"""


def ensure_figures() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for name in ("fig_community_graph.png", "fig_similarity_bars.png"):
        src = FIG_SRC / name
        dst = FIG_DIR / name
        if src.exists():
            dst.write_bytes(src.read_bytes())


def img_to_data_uri(path: Path) -> str:
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{data}"


def resolve_images(md: str, md_path: Path | None = None) -> str:
    def repl(match: re.Match[str]) -> str:
        alt, relpath = match.group(1), match.group(2)
        candidates = [
            FINAL / relpath,
            FIG_DIR / Path(relpath).name,
            FIG_SRC / Path(relpath).name,
        ]
        if md_path is not None:
            candidates.insert(0, md_path.parent / relpath)
            candidates.insert(1, md_path.parent / "figures" / Path(relpath).name)
        for p in candidates:
            if p.exists():
                return f"![{alt}]({img_to_data_uri(p)})"
        print(f"[warn] missing image: {relpath}", file=sys.stderr)
        return match.group(0)

    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl, md)


def italic_captions(html: str) -> str:
    return re.sub(
        r"<p><em>(Figure \d+ — [^<]+)</em></p>",
        r'<p class="caption"><em>\1</em></p>',
        html,
    )


def build_html(md: str, md_path: Path | None = None) -> str:
    try:
        import markdown
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "markdown", "-q"])
        import markdown

    md = resolve_images(md, md_path=md_path)
    body = markdown.markdown(
        md,
        extensions=["tables", "fenced_code", "sane_lists", "smarty"],
    )
    body = italic_captions(body)
    return body


def render_document(body: str, title: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
    <title>{title}</title>
  <style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>"""


def write_pdf(html_path: Path, pdf_path: Path) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "playwright", "-q"])
        subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
        from playwright.sync_api import sync_playwright
    try:
        from playwright._impl._errors import Error as PlaywrightError
    except ImportError:
        PlaywrightError = RuntimeError

    uri = html_path.resolve().as_uri()
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except PlaywrightError as exc:
            if "Executable doesn't exist" not in str(exc):
                raise
            subprocess.check_call([sys.executable, "-m", "playwright", "install", "chromium"])
            browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(uri, wait_until="networkidle")
        page.pdf(
            path=str(pdf_path),
            format="A4",
            print_background=True,
            margin={"top": "20mm", "bottom": "22mm", "left": "18mm", "right": "18mm"},
        )
        browser.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export a markdown file to styled HTML and PDF.")
    parser.add_argument(
        "source",
        nargs="?",
        default=str(FINAL / "draft-report.md"),
        help="Path to the markdown file to export.",
    )
    parser.add_argument(
        "--pdf",
        dest="pdf_path",
        help="Optional output PDF path. Defaults next to the source file.",
    )
    parser.add_argument(
        "--html",
        dest="html_path",
        help="Optional output HTML path. Defaults next to the source file.",
    )
    parser.add_argument(
        "--title",
        dest="title",
        help="Optional HTML/PDF document title.",
    )
    return parser.parse_args()


def derive_paths(args: argparse.Namespace) -> tuple[Path, Path, Path, str]:
    md_path = Path(args.source).resolve()
    html_path = Path(args.html_path).resolve() if args.html_path else md_path.with_suffix(".html")
    pdf_path = Path(args.pdf_path).resolve() if args.pdf_path else md_path.with_suffix(".pdf")
    title = args.title or md_path.stem.replace("-", " ").replace("_", " ").title()
    return md_path, html_path, pdf_path, title


def main() -> None:
    args = parse_args()
    md_path, html_path, pdf_path, title = derive_paths(args)
    ensure_figures()
    md = md_path.read_text(encoding="utf-8")
    body = build_html(md, md_path=md_path)
    html = render_document(body, title)
    html_path.write_text(html, encoding="utf-8")
    write_pdf(html_path, pdf_path)
    print(f"Wrote {html_path}")
    print(f"Wrote {pdf_path} ({pdf_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
