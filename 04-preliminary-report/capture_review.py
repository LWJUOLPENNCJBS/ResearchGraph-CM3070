#!/usr/bin/env python3
"""Capture review screenshots of the exported report HTML."""

from pathlib import Path

from playwright.sync_api import sync_playwright

HTML = Path(__file__).resolve().parent / "final" / "preliminary-report.html"
OUT = Path(__file__).resolve().parent / "final" / "review"
OUT.mkdir(exist_ok=True)

POSITIONS = [
    ("01_title_abstract", 0),
    ("02_part2_litreview", 1800),
    ("03_design_tables", 4200),
    ("04_figure1", 6800),
    ("05_figure2_tables", 8200),
    ("06_references", 11000),
]


def main() -> None:
    uri = HTML.resolve().as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 900, "height": 1200})
        page.goto(uri, wait_until="networkidle")
        total = page.evaluate("document.body.scrollHeight")
        for name, y in POSITIONS:
            page.evaluate(f"window.scrollTo(0, {min(y, total - 100)})")
            page.wait_for_timeout(300)
            path = OUT / f"{name}.png"
            page.screenshot(path=str(path), full_page=False)
            print(f"Wrote {path}")
        browser.close()


if __name__ == "__main__":
    main()
