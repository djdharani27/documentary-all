#!/usr/bin/env python3
"""Render deterministic HTML/JS scenes exposing window.renderAt(tSeconds)."""

from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def render_scene(
    html_path: Path,
    out_path: Path,
    fps: int = 30,
    width: int = 1920,
    height: int = 1080,
    alpha: bool = False,
    qa_dir: Path | None = None,
    duration_override: float | None = None,
) -> None:
    if not html_path.exists():
        raise FileNotFoundError(f"HTML scene not found: {html_path}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_dir = Path(tempfile.mkdtemp(prefix="render_scene_"))
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
            page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
            page.wait_for_function("() => window.ready === true && typeof window.renderAt === 'function'", timeout=30000)

            scene_dur = duration_override or float(page.evaluate("() => Number(window.sceneDuration || 0)"))
            if scene_dur <= 0:
                raise ValueError(f"Invalid window.sceneDuration={scene_dur} in {html_path}")

            # Backward-seek determinism check: T1 -> T2 -> T1
            t1 = min(0.5, scene_dur * 0.25)
            t2 = min(scene_dur * 0.75, max(t1 + 0.2, scene_dur - 0.1))
            page.evaluate("(t) => window.renderAt(t)", t1)
            hash_fresh = sha256_bytes(page.screenshot(omit_background=alpha))
            page.evaluate("(t) => window.renderAt(t)", t2)
            page.evaluate("(t) => window.renderAt(t)", t1)
            hash_back = sha256_bytes(page.screenshot(omit_background=alpha))
            if hash_fresh != hash_back:
                raise RuntimeError(
                    f"Determinism check FAILED for {html_path.name}: renderAt({t1}) != renderAt({t2})->renderAt({t1})"
                )

            total_frames = max(1, int(round(scene_dur * fps)))
            for frame_idx in range(total_frames):
                t = frame_idx / fps
                page.evaluate("(t) => window.renderAt(t)", t)
                page.screenshot(path=str(tmp_dir / f"frame_{frame_idx:06d}.png"), omit_background=alpha)

            # Export 1080p and 640x360 QA PNGs at midpoint
            if qa_dir is not None:
                qa_dir.mkdir(parents=True, exist_ok=True)
                mid_t = scene_dur * 0.5
                page.evaluate("(t) => window.renderAt(t)", mid_t)
                qa_1080 = qa_dir / f"{html_path.stem}_1080p.png"
                qa_360 = qa_dir / f"{html_path.stem}_640x360.png"
                page.screenshot(path=str(qa_1080), omit_background=alpha)
                subprocess.run(
                    ["ffmpeg", "-y", "-i", str(qa_1080), "-vf", "scale=640:360:flags=lanczos", str(qa_360)],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
            browser.close()

        pattern = str(tmp_dir / "frame_%06d.png")
        if alpha:
            # ProRes 4444 .mov preserves crisp RGBA alpha channel for FFmpeg overlay compositing
            cmd = [
                "ffmpeg", "-y", "-framerate", str(fps), "-i", pattern,
                "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
                str(out_path),
            ]
        else:
            cmd = [
                "ffmpeg", "-y", "-framerate", str(fps), "-i", pattern,
                "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
                str(out_path),
            ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"[OK] Rendered {html_path.name} ({total_frames} frames @ {fps}fps, alpha={alpha}) -> {out_path}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render deterministic HTML scene to MP4 or alpha MOV.")
    parser.add_argument("--html", required=True, help="Path to HTML scene")
    parser.add_argument("--out", required=True, help="Output .mp4 or .mov path")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--alpha", action="store_true", help="Render RGBA transparent overlay (.mov)")
    parser.add_argument("--qa-dir", default="", help="Optional QA PNG output directory")
    parser.add_argument("--duration", type=float, default=0.0, help="Override window.sceneDuration")
    args = parser.parse_args()

    render_scene(
        html_path=Path(args.html),
        out_path=Path(args.out),
        fps=args.fps,
        width=args.width,
        height=args.height,
        alpha=args.alpha,
        qa_dir=Path(args.qa_dir) if args.qa_dir else None,
        duration_override=args.duration if args.duration > 0 else None,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
