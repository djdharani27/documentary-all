"""Render deterministic HTML/SVG/Three.js scenes (window.ready + 1-arg window.renderAt(t)) to MP4 + QA PNGs.
Usage:
  python render_scenes.py --shots shots.json --project-dir . [--fps 30] [--skip-existing] [--colab]
"""
import argparse
import json
import shutil
import subprocess
import zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def render_via_colab(proj: Path, shots_path: Path, fps: int, skip_existing: bool, session: str = "render") -> None:
    """Offload heavy 3D/WebGL/Playwright scene rendering to a free Google Colab T4 GPU."""
    bundle = proj / "build" / "colab_render_bundle.zip"
    out_zip = proj / "build" / "colab_render_out.zip"
    bundle.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(shots_path, "shots.json")
        for p in (proj / "scenes").rglob("*"):
            if p.is_file() and "renders" not in p.parts:
                zf.write(p, str(p.relative_to(proj)).replace("\\", "/"))

    runner = proj / "build" / "colab_render_runner.py"
    inner_script = f"""
import json, subprocess, zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

proj = Path('/content/render_proj')
proj.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile('/content/colab_render_bundle.zip') as zf:
    zf.extractall(proj)

shots = json.loads((proj / 'shots.json').read_text(encoding='utf-8'))
renders_dir = proj / 'scenes' / 'renders'
qa_dir = proj / 'qa'
frames_root = proj / 'build' / 'scene_frames'
renders_dir.mkdir(parents=True, exist_ok=True)
qa_dir.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(args=['--no-sandbox', '--use-gl=angle', '--use-angle=vulkan', '--enable-webgl', '--ignore-gpu-blocklist'])
    page = browser.new_page(viewport={{'width': 1920, 'height': 1080}})
    for s in shots:
        if s.get('medium') not in ('2d', '3d'):
            continue
        sid = s['shot_id']
        out_mp4 = renders_dir / f'{{sid}}.mp4'
        dur = float(s.get('duration_s') or s.get('target_duration_s', 5.0))
        n_frames = max(2, int(round(dur * {fps})))
        s_frames = frames_root / sid
        s_frames.mkdir(parents=True, exist_ok=True)
        page.goto((proj / s['html_path']).resolve().as_uri(), wait_until='load')
        page.evaluate('() => window.ready')
        stage = page.locator('#stage, #stage-wrap, svg#scene, canvas').first
        qa_idx = int(n_frames * 0.65)
        for f in range(n_frames):
            page.evaluate(f'window.renderAt({{f / {fps}:.4f}})')
            png_path = s_frames / f'f_{{f:05d}}.png'
            stage.screenshot(path=str(png_path))
            if f == qa_idx:
                img = Image.open(png_path).convert('RGB')
                img.resize((1920, 1080), Image.LANCZOS).save(qa_dir / f'{{sid}}_1080p.png')
                img.resize((640, 360), Image.LANCZOS).save(qa_dir / f'{{sid}}_640x360.png')
        subprocess.run([
            'ffmpeg', '-y', '-framerate', '{fps}', '-i', str(s_frames / 'f_%05d.png'),
            '-vf', 'scale=1920:1080:flags=lanczos,format=yuv420p',
            '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', str(out_mp4),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f'COLAB_RENDERED {{sid}}', flush=True)
    browser.close()

with zipfile.ZipFile('/content/colab_render_out.zip', 'w', zipfile.ZIP_DEFLATED) as zf:
    for d in (renders_dir, qa_dir):
        for p in d.glob('*'):
            if p.is_file():
                zf.write(p, str(p.relative_to(proj)).replace('\\\\', '/'))
"""
    runner.write_text(
        f"import subprocess\nopen('/content/do_render.py','w').write({inner_script!r})\nsubprocess.run(['python3','/content/do_render.py'], check=True)\n",
        encoding="utf-8",
    )

    subprocess.run(["colab", "new", "-s", session, "--gpu", "T4"], check=True)
    try:
        subprocess.run(["colab", "install", "-s", session, "playwright", "pillow"], check=True)
        setup_py = proj / "build" / "colab_pw_setup.py"
        setup_py.write_text("import subprocess; subprocess.run(['playwright','install','--with-deps','chromium'], check=True)", encoding="utf-8")
        subprocess.run(["colab", "exec", "-s", session, "--timeout", "0", "-f", str(setup_py)], check=True)
        subprocess.run(["colab", "upload", "-s", session, str(bundle), "/content/colab_render_bundle.zip"], check=True)
        subprocess.run(["colab", "exec", "-s", session, "--timeout", "0", "-f", str(runner)], check=True)
        subprocess.run(["colab", "download", "-s", session, "/content/colab_render_out.zip", str(out_zip)], check=True)
        with zipfile.ZipFile(out_zip) as zf:
            zf.extractall(proj)
    finally:
        subprocess.run(["colab", "stop", "-s", session], check=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    ap.add_argument("--project-dir", default=".")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--colab", action="store_true", help="Offload WebGL/3D rendering to a free Colab T4 GPU")
    ap.add_argument("--colab-session", default="render")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    if args.colab:
        render_via_colab(proj, Path(args.shots).resolve(), args.fps, args.skip_existing, args.colab_session)
        return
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
            if args.skip_existing and (renders_dir / f"{sid}.mp4").is_file() and (qa_dir / f"{sid}_640x360.png").is_file():
                continue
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
