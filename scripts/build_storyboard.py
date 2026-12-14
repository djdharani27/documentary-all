"""Phase 6 Pre-Render Storyboard Gate: build storyboard.html + storyboard.jpg before final MP4 render.
Usage:
  python build_storyboard.py --shots shots.json --project-dir .
"""
import argparse
import html
import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def extract_thumb(shot: dict, proj: Path, thumb_dir: Path) -> Path:
    sid = shot["shot_id"]
    out = thumb_dir / f"{sid}.jpg"
    medium = shot.get("medium")
    if medium in ("2d", "3d"):
        qa_png = proj / "qa" / f"{sid}_640x360.png"
        if qa_png.is_file():
            Image.open(qa_png).convert("RGB").save(out, quality=88)
            return out
    elif medium == "doc_capture" and shot.get("media_path"):
        src = proj / shot["media_path"]
        if src.is_file():
            Image.open(src).convert("RGB").resize((640, 360), Image.LANCZOS).save(out, quality=88)
            return out
    elif medium in ("broll", "still") and shot.get("media_path"):
        src = proj / shot["media_path"]
        if src.is_file():
            if src.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
                Image.open(src).convert("RGB").resize((640, 360), Image.LANCZOS).save(out, quality=88)
                return out
            subprocess.run(
                [
                    "ffmpeg", "-y", "-ss", "0.5", "-i", str(src),
                    "-frames:v", "1", "-vf", "scale=640:360", str(out),
                ],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            return out

    # Placeholder if missing so gaps are immediately visible in the storyboard.
    img = Image.new("RGB", (640, 360), (35, 20, 51))
    d = ImageDraw.Draw(img)
    d.text((24, 165), f"MISSING PREVIEW: {sid} ({medium})", fill=(210, 162, 76))
    img.save(out, quality=85)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    ap.add_argument("--project-dir", default=".")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    shots = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    thumb_dir = proj / "build" / "storyboard_thumbs"
    thumb_dir.mkdir(parents=True, exist_ok=True)

    cards_html = []
    thumbs = []
    for s in shots:
        thumb = extract_thumb(s, proj, thumb_dir)
        thumbs.append((s, thumb))
        rel = thumb.relative_to(proj).as_posix()
        t0 = float(s.get("start_s", 0.0))
        t1 = float(s.get("end_s", t0 + float(s.get("duration_s", 4.0))))
        sfx = ", ".join((c.get("type") or Path(c.get("file", "")).stem) for c in s.get("sfx_cues", []) if isinstance(c, dict)) or "none"
        tr_raw = s.get("transition_in", "cut")
        tr_str = f"{tr_raw.get('type', 'cut')} ({tr_raw.get('duration_s', 0)}s)" if isinstance(tr_raw, dict) else str(tr_raw)
        cards_html.append(
            f"""<article class="card">
  <img src="{html.escape(rel)}" alt="{html.escape(s['shot_id'])}" />
  <div class="meta">
    <div class="top"><strong>{html.escape(s['shot_id'])}</strong> · {t0:.1f}s–{t1:.1f}s · <span>{html.escape(s.get('medium',''))}</span> · <span>{html.escape(s.get('layout_archetype',''))}</span></div>
    <div class="role">Role: {html.escape(s.get('role',''))} | Transition: {html.escape(tr_str)} | SFX: {html.escape(sfx)}</div>
    <p class="vo">{html.escape(s.get('narration_text',''))}</p>
  </div>
</article>"""
        )

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Pre-Render Storyboard</title>
<style>
  body {{ margin:0; padding:28px; background:#E9E1D6; color:#231433; font-family:system-ui,sans-serif; }}
  h1 {{ margin:0 0 8px; font-size:28px; }}
  p.sub {{ margin:0 0 22px; opacity:.75; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(360px,1fr)); gap:18px; }}
  .card {{ background:#F4EFE6; border:2px solid #231433; border-radius:6px; overflow:hidden; }}
  .card img {{ width:100%; display:block; aspect-ratio:16/9; object-fit:cover; }}
  .meta {{ padding:12px 14px; font-size:13px; }}
  .top {{ margin-bottom:4px; }}
  .top span {{ background:#D2A24C; color:#231433; padding:1px 6px; border-radius:3px; font-weight:700; font-size:11px; }}
  .role {{ opacity:.75; margin-bottom:6px; font-size:12px; }}
  .vo {{ margin:0; line-height:1.4; }}
</style></head><body>
<h1>Complete Pre-Render Storyboard ({len(shots)} shots)</h1>
<p class="sub">Verify visual variety, zero corner watermarks, action match, and caption clearance before final MP4 render.</p>
<div class="grid">{''.join(cards_html)}</div>
</body></html>"""
    (proj / "storyboard.html").write_text(page, encoding="utf-8")

    # Build contact sheet storyboard.jpg (4 columns)
    cols = 4
    rows = max(1, math.ceil(len(thumbs) / cols))
    tw, th = 480, 310
    sheet = Image.new("RGB", (cols * tw, rows * th), (233, 225, 214))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()
    for idx, (s, tpath) in enumerate(thumbs):
        r, c = divmod(idx, cols)
        x0, y0 = c * tw, r * th
        im = Image.open(tpath).convert("RGB").resize((460, 258), Image.LANCZOS)
        sheet.paste(im, (x0 + 10, y0 + 8))
        t0 = float(s.get("start_s", 0.0))
        t1 = float(s.get("end_s", t0 + float(s.get("duration_s", 4.0))))
        label = f"{s['shot_id']} {t0:.1f}-{t1:.1f}s [{s.get('medium')}] {s.get('layout_archetype','')}"
        draw.text((x0 + 12, y0 + 272), label[:62], fill=(35, 20, 51), font=font)
    sheet.save(proj / "storyboard.jpg", quality=90)
    print(f"Generated storyboard.html and storyboard.jpg ({len(thumbs)} shots)")


if __name__ == "__main__":
    main()
