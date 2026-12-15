"""Capture chrome-stripped, contrast-gated primary-source webpages via Playwright for Phase 4.
Outputs both the clean PNG and a <out>.meta.json with highlight bounding box, plus an optional
deterministic window.renderAt(t) HTML scene that zooms to the key line and sweeps the highlight.
Usage:
  python capture_doc.py --url https://example.gov/release --out media/docs/release.png \
    [--selector article] [--clean-chrome] [--dim-context] [--highlight-text "key phrase"] \
    [--callout "KEY RULING"] [--animate-html scenes/doc_release.html] [--duration 5.0]
"""
import argparse
import json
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
  if (!phrase) return { found: false, box: null };
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const n of nodes) {
    const idx = n.nodeValue.indexOf(phrase);
    if (idx !== -1 && n.parentElement) {
      const span = document.createElement('span');
      const before = n.nodeValue.slice(0, idx);
      const after = n.nodeValue.slice(idx + phrase.length);
      span.innerHTML = `${before}<mark id="ytall-hl" style="background:rgba(244,208,63,0.35);color:#111;padding:2px 6px;border-radius:3px;">${phrase}</mark>${after}`;
      n.parentElement.style.opacity = '1';
      n.parentElement.replaceChild(span, n);
      const mark = document.getElementById('ytall-hl');
      mark.scrollIntoView({ block: 'center' });
      const r = mark.getBoundingClientRect();
      return { found: true, box: { x: r.x, y: r.y, w: r.width, h: r.height } };
    }
  }
  return { found: false, box: null };
}"""


def build_animated_doc_html(png_rel: str, meta: dict, callout: str, duration: float) -> str:
    """Generate a deterministic window.renderAt(t) HTML scene that zooms to the key line and sweeps highlight."""
    box = meta.get("highlight_box") or {"x": 360, "y": 460, "w": 800, "h": 48}
    iw = meta.get("image_width", 1920)
    ih = meta.get("image_height", 1080)
    cx = (box["x"] + box["w"] * 0.5) / max(1, iw)
    cy = (box["y"] + box["h"] * 0.5) / max(1, ih)
    hx = (box["x"] / max(1, iw)) * 100.0
    hy = (box["y"] / max(1, ih)) * 100.0
    hw = (box["w"] / max(1, iw)) * 100.0
    hh = (box["h"] / max(1, ih)) * 100.0
    callout_html = f'<div id="callout">{callout}</div>' if callout else ""
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
  html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#12171E;font-family:system-ui,sans-serif;}}
  #bg-grid{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,0.06) 1px,transparent 1px);background-size:28px 28px;}}
  #stage{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;}}
  #doc-card{{position:relative;width:1540px;box-shadow:0 28px 80px rgba(0,0,0,0.65);border-radius:10px;overflow:hidden;transform-origin:{cx*100:.1f}% {cy*100:.1f}%;}}
  #doc-card img{{display:block;width:100%;height:auto;}}
  #sweep{{position:absolute;left:{hx:.2f}%;top:{hy:.2f}%;width:{hw:.2f}%;height:{hh:.2f}%;background:rgba(244,208,63,0.48);mix-blend-mode:multiply;transform-origin:left center;transform:scaleX(0);border-radius:3px;}}
  #callout{{position:absolute;right:80px;top:68px;background:#D94E41;color:#fff;font-weight:700;font-size:32px;padding:12px 24px;border-radius:8px;letter-spacing:0.03em;opacity:0;transform:translateY(16px);box-shadow:0 10px 28px rgba(0,0,0,0.45);}}
</style></head><body>
  <div id="bg-grid"></div>
  <div id="stage"><div id="doc-card"><img src="{png_rel}" alt="evidence"><div id="sweep"></div></div></div>
  {callout_html}
  <script>
    window.sceneDuration = {duration:.2f};
    const easeOut = t => 1 - Math.pow(1 - Math.max(0, Math.min(1, t)), 3);
    window.renderAt = function(t) {{
      const card = document.getElementById('doc-card');
      const sweep = document.getElementById('sweep');
      const callout = document.getElementById('callout');
      const zoomP = easeOut(t / 1.4);
      const scale = 0.94 + 0.34 * zoomP;
      const tilt = (1 - zoomP) * 1.5;
      card.style.transform = `scale(${{scale.toFixed(4)}}) perspective(1200px) rotateX(${{tilt.toFixed(2)}}deg)`;
      const sweepP = easeOut((t - 0.6) / 0.8);
      sweep.style.transform = `scaleX(${{sweepP.toFixed(4)}})`;
      if (callout) {{
        const cP = easeOut((t - 0.9) / 0.45);
        callout.style.opacity = cP.toFixed(3);
        callout.style.transform = `translateY(${{((1 - cP) * 16).toFixed(1)}}px)`;
      }}
    }};
    window.renderAt(0);
    window.ready = true;
  </script>
</body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--selector", default=None, help="CSS selector to tightly crop (e.g. article, main)")
    ap.add_argument("--clean-chrome", action="store_true", help="Strip navbars, sidebars, ads, and cookie modals")
    ap.add_argument("--dim-context", action="store_true", help="Dim surrounding paragraphs to ~32% opacity")
    ap.add_argument("--highlight-text", default=None, help="Exact phrase to highlight with <mark>")
    ap.add_argument("--callout", default="", help="Short <=6-word callout badge for animated HTML scene")
    ap.add_argument("--animate-html", default=None, help="Optional output HTML path for animated zoom+sweep scene")
    ap.add_argument("--duration", type=float, default=5.0)
    ap.add_argument("--wait-ms", type=int, default=1500)
    args = ap.parse_args()

    out = Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
        resp = page.goto(args.url, wait_until="domcontentloaded", timeout=45000)
        if resp and resp.status >= 400:
            raise RuntimeError(f"HTTP {resp.status} capturing {args.url} (blocked or missing)")
        page.wait_for_timeout(args.wait_ms)
        body_len = page.evaluate("() => (document.body && document.body.innerText || '').trim().length")
        if body_len < 120:
            raise RuntimeError(f"Captured page {args.url} has insufficient text ({body_len} chars); likely bot-gate/empty")
        if args.clean_chrome:
            page.evaluate(CLEAN_CHROME_JS)
        hl_res = {"found": False, "box": None}
        if args.highlight_text or args.dim_context:
            hl_res = page.evaluate(HIGHLIGHT_AND_DIM_JS, [args.highlight_text, args.dim_context])
            page.wait_for_timeout(200)
            if args.highlight_text and not hl_res.get("found"):
                raise RuntimeError(f"--highlight-text not found on page: {args.highlight_text!r}")

        clip_offset = {"x": 0.0, "y": 0.0, "w": 1920.0, "h": 1080.0}
        if args.selector:
            loc = page.locator(args.selector).first
            loc.scroll_into_view_if_needed()
            bb = loc.bounding_box()
            if bb:
                clip_offset = {"x": bb["x"], "y": bb["y"], "w": bb["width"], "h": bb["height"]}
            loc.screenshot(path=str(out))
        else:
            page.screenshot(path=str(out), full_page=False)
        title = page.title()
        browser.close()

    box = hl_res.get("box")
    if box:
        box = {
            "x": max(0.0, box["x"] - clip_offset["x"]),
            "y": max(0.0, box["y"] - clip_offset["y"]),
            "w": box["w"],
            "h": box["h"],
        }
    meta = {
        "url": args.url,
        "title": title,
        "image_width": clip_offset["w"],
        "image_height": clip_offset["h"],
        "highlight_text": args.highlight_text,
        "highlight_box": box,
    }
    meta_path = out.with_suffix(".meta.json")
    meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    if args.animate_html:
        html_path = Path(args.animate_html).resolve()
        html_path.parent.mkdir(parents=True, exist_ok=True)
        rel_png = out.relative_to(html_path.parent) if out.is_relative_to(html_path.parent) else out.as_uri()
        html_path.write_text(build_animated_doc_html(str(rel_png).replace("\\", "/"), meta, args.callout, args.duration), encoding="utf-8")
        print(f"Generated animated evidence scene: {html_path}")
    print(f"Captured primary source: {out} (meta: {meta_path})")


if __name__ == "__main__":
    main()
