"""Capture chrome-stripped, contrast-gated primary-source webpages via Playwright for Phase 4.
Usage:
  python capture_doc.py --url https://example.gov/release --out media/docs/release.png [--selector article] [--clean-chrome] [--dim-context] [--highlight-text "key phrase"]
"""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright

CLEAN_CHROME_JS = """() => {
  const selectors = [
    'header', 'nav', 'aside', 'footer',
    '[role="banner"]', '[role="navigation"]', '[role="complementary"]',
    '.ad', '.ads', '.sidebar', '.cookie-banner', '#onetrust-banner-sdk',
    '[class*="cookie"]', '[class*="newsletter"]', '[class*="popup"]', '[class*="modal"]'
  ];
  for (const sel of selectors) {
    document.querySelectorAll(sel).forEach(el => { el.style.display = 'none'; });
  }
}"""

HIGHLIGHT_AND_DIM_JS = """([phrase, dimContext]) => {
  if (dimContext) {
    document.querySelectorAll('p, li').forEach(el => { el.style.opacity = '0.32'; });
  }
  if (!phrase) return;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const n of nodes) {
    const idx = n.nodeValue.indexOf(phrase);
    if (idx !== -1 && n.parentElement) {
      const span = document.createElement('span');
      const before = n.nodeValue.slice(0, idx);
      const after = n.nodeValue.slice(idx + phrase.length);
      span.innerHTML = `${before}<mark style="background:#F4D03F;color:#111;padding:2px 6px;border-radius:3px;">${phrase}</mark>${after}`;
      n.parentElement.style.opacity = '1';
      n.parentElement.replaceChild(span, n);
      span.scrollIntoView({ block: 'center' });
      break;
    }
  }
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--selector", default=None, help="CSS selector to tightly crop (e.g. article, main)")
    ap.add_argument("--clean-chrome", action="store_true", help="Strip navbars, sidebars, ads, and cookie modals")
    ap.add_argument("--dim-context", action="store_true", help="Dim surrounding paragraphs to ~32% opacity")
    ap.add_argument("--highlight-text", default=None, help="Exact phrase to highlight with <mark>")
    ap.add_argument("--wait-ms", type=int, default=1500)
    args = ap.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
        page.goto(args.url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(args.wait_ms)
        if args.clean_chrome:
            page.evaluate(CLEAN_CHROME_JS)
        if args.highlight_text or args.dim_context:
            page.evaluate(HIGHLIGHT_AND_DIM_JS, [args.highlight_text, args.dim_context])
            page.wait_for_timeout(200)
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
