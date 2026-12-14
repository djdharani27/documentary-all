"""Capture authentic primary-source webpages or social posts via Playwright for Phase 4.
Usage:
  python capture_doc.py --url https://example.gov/release --out media/docs/release.png [--selector article] [--wait-ms 1500]
"""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--selector", default=None, help="Optional CSS selector to frame/capture")
    ap.add_argument("--wait-ms", type=int, default=1500)
    args = ap.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
        page.goto(args.url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(args.wait_ms)
        if args.selector:
            loc = page.locator(args.selector).first
            loc.scroll_into_view_if_needed()
            loc.screenshot(path=str(out))
        else:
            page.screenshot(path=str(out), full_page=False)
        browser.close()
    print(f"Captured primary source: {out}")


if __name__ == "__main__":
    main()
