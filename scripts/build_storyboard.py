#!/usr/bin/env python3
"""Build pre-production storyboard-plan.html (Phase 2) or full visual storyboard (Phase 6)."""

from __future__ import annotations

import argparse
import html
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def resolve_preview_image(root: Path, shot: dict) -> Path | None:
    sid = shot["shot_id"]
    candidates = [
        root / "qa" / f"{sid}_640x360.png",
        root / "qa" / f"{sid}_1080p.png",
        root / "media" / "inspect" / f"{sid}_strip.jpg",
    ]
    clip = shot.get("source_clip") or ""
    if clip and Path(clip).suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
        candidates.append(root / clip)
    for c in candidates:
        if c.exists():
            return c
    return None


def extract_fallback_thumb(root: Path, shot: dict, thumb_dir: Path) -> Path | None:
    clip = shot.get("source_clip") or ""
    if not clip or not (root / clip).exists():
        return None
    src = root / clip
    if src.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
        return src
    out = thumb_dir / f"{shot['shot_id']}.jpg"
    trim = float(shot.get("trim_start_s", 0.0) or 0.0)
    subprocess.run(
        ["ffmpeg", "-y", "-ss", f"{trim + 0.5:.2f}", "-i", str(src), "-vframes", "1", "-vf", "scale=480:270", str(out)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return out if out.exists() else None


def render_html(shots: list[dict], mode: str, thumbs: dict[str, str]) -> str:
    total_dur = sum(float(s.get("duration_s", s.get("target_duration_s", 0.0)) or 0.0) for s in shots)
    cpm = (len(shots) / (total_dur / 60.0)) if total_dur > 0 else 0.0
    cards: list[str] = []
    for s in shots:
        sid = html.escape(str(s.get("shot_id", "")))
        dur = float(s.get("duration_s", s.get("target_duration_s", 0.0)) or 0.0)
        med = html.escape(str(s.get("medium", "")))
        size = html.escape(str(s.get("shot_size", "")))
        arch = html.escape(str(s.get("layout_archetype", "")))
        amode = html.escape(str(s.get("audio_mode", "narrated")))
        intent = html.escape(str(s.get("visual_intent", "")))
        narr = html.escape(str(s.get("narration_text", "")))
        trans = html.escape(str(s.get("transition", "cut")))
        thumb_rel = thumbs.get(s.get("shot_id", ""), "")
        img_tag = f'<img src="{html.escape(thumb_rel)}" alt="{sid}">' if thumb_rel else f'<div class="placeholder">{med} · {arch}</div>'
        cards.append(
            f"""<article class="card" data-act="{s.get('act', 1)}">
  <div class="thumb">{img_tag}<span class="badge">{sid} · {dur:.1f}s</span></div>
  <div class="meta"><b>{med}</b> · {size} · {arch} · {trans} · <i>{amode}</i></div>
  <p class="intent"><b>Visual:</b> {intent}</p>
  <p class="narr"><b>Audio/VO:</b> {narr}</p>
</article>"""
        )
    title = "Pre-Production Storyboard Plan" if mode == "plan" else "Full Visual Storyboard"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<style>
body{{font-family:Inter,system-ui,sans-serif;background:#0f141a;color:#e8edf2;margin:0;padding:24px}}
header{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid #26313d;padding-bottom:12px;margin-bottom:20px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}}
.card{{background:#171f28;border:1px solid #2a3644;border-radius:10px;overflow:hidden}}
.thumb{{position:relative;aspect-ratio:16/9;background:#0b0f14;display:flex;align-items:center;justify-content:center}}
.thumb img{{width:100%;height:100%;object-fit:cover}}
.placeholder{{color:#8fa3b8;font-size:13px;font-weight:600}}
.badge{{position:absolute;top:8px;left:8px;background:rgba(10,14,18,.82);padding:3px 8px;border-radius:5px;font-size:12px;font-weight:700}}
.meta{{padding:8px 12px 0;font-size:12px;color:#93c5fd}}
.intent,.narr{{padding:6px 12px;margin:0;font-size:13px;line-height:1.4}}
.narr{{padding-bottom:12px;color:#cbd5e1}}
</style></head><body>
<header><h1>{title}</h1><div>{len(shots)} shots · {total_dur/60:.1f} min · {cpm:.1f} shots/min</div></header>
<main class="grid">{"".join(cards)}</main></body></html>"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build HTML storyboard and optional JPEG contact sheet.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--mode", choices=["plan", "full"], required=True)
    args = parser.parse_args()

    root = Path(args.project).resolve()
    shots = json.loads((root / "shots.json").read_text(encoding="utf-8"))
    thumbs: dict[str, str] = {}

    if args.mode == "full":
        thumb_cache = root / "qa" / "_sb_thumbs"
        thumb_cache.mkdir(parents=True, exist_ok=True)
        ordered_imgs: list[Path] = []
        for s in shots:
            img = resolve_preview_image(root, s) or extract_fallback_thumb(root, s, thumb_cache)
            if img is not None:
                thumbs[s["shot_id"]] = img.relative_to(root).as_posix()
                ordered_imgs.append(img)
        if ordered_imgs:
            with tempfile.TemporaryDirectory() as tmp:
                lst = Path(tmp) / "files.txt"
                # Build contact sheet grid (6 columns)
                inputs: list[str] = []
                filters: list[str] = []
                for idx, p in enumerate(ordered_imgs[:120]):
                    inputs.extend(["-i", str(p)])
                    filters.append(f"[{idx}:v]scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2[v{idx}]")
                n = min(len(ordered_imgs), 120)
                cols = 6
                rows = (n + cols - 1) // cols
                stack = "".join(f"[v{i}]" for i in range(n))
                fc = ";".join(filters) + f";{stack}xstack=inputs={n}:layout=" + "|".join(
                    f"{(i % cols) * 320}_{(i // cols) * 180}" for i in range(n)
                )
                subprocess.run(
                    ["ffmpeg", "-y", *inputs, "-filter_complex", fc, "-frames:v", "1", str(root / "storyboard.jpg")],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )

    out_html = root / ("storyboard-plan.html" if args.mode == "plan" else "storyboard.html")
    out_html.write_text(render_html(shots, args.mode, thumbs), encoding="utf-8")
    print(f"[OK] Wrote {out_html}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
