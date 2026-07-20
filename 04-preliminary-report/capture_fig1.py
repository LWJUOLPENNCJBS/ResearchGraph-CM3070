#!/usr/bin/env python3
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML = Path(__file__).resolve().parent / "final" / "preliminary-report.html"
OUT = Path(__file__).resolve().parent / "final" / "review" / "04b_figure1_bars.png"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 900, "height": 1200})
    page.goto(HTML.resolve().as_uri(), wait_until="networkidle")
    el = page.locator("img[alt*='Top-5 SBERT']").first
    if el.count():
        el.scroll_into_view_if_needed()
        page.wait_for_timeout(400)
        box = el.bounding_box()
        page.screenshot(
            path=str(OUT),
            clip={
                "x": max(0, box["x"] - 20),
                "y": max(0, box["y"] - 80),
                "width": min(860, box["width"] + 40),
                "height": min(700, box["height"] + 160),
            },
        )
        print(f"Wrote {OUT}")
    else:
        print("Figure 1 img not found")
    browser.close()
