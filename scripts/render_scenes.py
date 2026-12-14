"""Render deterministic HTML/SVG/Three.js scenes (window.ready + 1-arg window.renderAt(t)) to MP4 + QA PNGs.
Usage:
  python render_scenes.py --shots shots.json --project-dir . [--fps 30]
"""
import argparse
import json
import subprocess
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    ap.add_argument("--project-dir", default=".")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    shots = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    renders_dir = proj / "scenes" / "renders"
    qa_dir = proj / "qa"
    frames_root = proj / "build" / "scene_frames"
    renders_dir.mkdir(parents=True, exist_ok=True)
    qa_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader"])
        page = browser.new_page(viewport={"width": 1920, "height": 1080})

        for s in shots:
            if s.get("medium") not in ("2d", "3d"):
                continue
            sid = s["shot_id"]
            html_path = (proj / s["html_path"]).resolve()
            dur = float(s.get("duration_s") or s.get("target_duration_s", 5.0))
            n_frames = max(2, int(round(dur * args.fps)))
            s_frames = frames_root / sid
            s_frames.mkdir(parents=True, exist_ok=True)

            page.goto(html_path.as_uri(), wait_until="load")
            page.evaluate("() => window.ready")
            stage = page.locator("#stage, #stage-wrap, svg#scene, canvas").first

            # Determinism check: render 75% then seek back to 35% and compare fresh 35%.
            t1, t2 = dur * 0.35, dur * 0.75
            page.evaluate(f"window.renderAt({t1:.4f})")
            fresh_bytes = stage.screenshot()
            page.evaluate(f"window.renderAt({t2:.4f})")
            page.evaluate(f"window.renderAt({t1:.4f})")
            back_bytes = stage.screenshot()
            if fresh_bytes != back_bytes:
                import io, numpy as np
                a = np.asarray(Image.open(io.BytesIO(fresh_bytes)).convert("RGB"), dtype=np.int16)
                b = np.asarray(Image.open(io.BytesIO(back_bytes)).convert("RGB"), dtype=np.int16)
                if float(np.mean(np.abs(a - b))) > 0.5:
                    raise RuntimeError(f"Determinism check failed on {sid}: backward seek mismatch")

            qa_idx = int(n_frames * 0.65)
            for f in range(n_frames):
                t = f / args.fps
                page.evaluate(f"window.renderAt({t:.4f})")
                png_path = s_frames / f"f_{f:05d}.png"
                stage.screenshot(path=str(png_path))
                if f == qa_idx:
                    p1080 = qa_dir / f"{sid}_1080p.png"
                    p360 = qa_dir / f"{sid}_640x360.png"
                    img = Image.open(png_path).convert("RGB")
                    img.resize((1920, 1080), Image.LANCZOS).save(p1080)
                    img.resize((640, 360), Image.LANCZOS).save(p360)

            out_mp4 = renders_dir / f"{sid}.mp4"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-framerate", str(args.fps),
                    "-i", str(s_frames / "f_%05d.png"),
                    "-vf", "scale=1920:1080:flags=lanczos,format=yuv420p",
                    "-c:v", "libx264", "-crf", "16", str(out_mp4),
                ],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            print(f"Rendered {sid} ({dur:.2f}s, {n_frames}f) -> {out_mp4.name}")

        browser.close()


if __name__ == "__main__":
    main()
