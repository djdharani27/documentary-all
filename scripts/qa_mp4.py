"""Phase 7 Post-Encode MP4 QA: extract frames from final MP4, audit density/reuse/audio, write qa/report.md.
Usage:
  python qa_mp4.py --mp4 final.mp4 --shots shots.json --project-dir .
"""
import argparse
import json
import subprocess
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mp4", required=True)
    ap.add_argument("--shots", required=True)
    ap.add_argument("--project-dir", default=".")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    mp4 = Path(args.mp4).resolve()
    shots = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    qa_dir = proj / "qa"
    qa_frames = qa_dir / "mp4_frames"
    qa_frames.mkdir(parents=True, exist_ok=True)

    probe_json = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(mp4)],
            text=True,
        )
    )
    dur = float(probe_json["format"]["duration"])
    v_stream = next(s for s in probe_json["streams"] if s["codec_type"] == "video")
    w, h = int(v_stream["width"]), int(v_stream["height"])

    # Extract 1 midpoint frame per shot directly from the encoded MP4.
    sampled = []
    for s in shots:
        sid = s["shot_id"]
        t0 = float(s.get("start_s", 0.0))
        t1 = float(s.get("end_s", t0 + float(s.get("duration_s", 4.0))))
        mid = min(max(0.05, (t0 + t1) * 0.5), max(0.05, dur - 0.1))
        out_png = qa_frames / f"{sid}.png"
        subprocess.run(
            ["ffmpeg", "-y", "-ss", f"{mid:.3f}", "-i", str(mp4), "-frames:v", "1", str(out_png)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        sampled.append((s, out_png))

    cols = 4
    rows = max(1, (len(sampled) + cols - 1) // cols)
    strip = Image.new("RGB", (cols * 480, rows * 290), (233, 225, 214))
    draw = ImageDraw.Draw(strip)
    font = ImageFont.load_default()
    for idx, (s, p) in enumerate(sampled):
        r, c = divmod(idx, cols)
        im = Image.open(p).convert("RGB").resize((464, 261), Image.LANCZOS)
        strip.paste(im, (c * 480 + 8, r * 290 + 6))
        draw.text((c * 480 + 10, r * 290 + 271), f"{s['shot_id']} ({s.get('medium')})", fill=(35, 20, 51), font=font)
    strip_path = qa_dir / "final_mp4_strip.jpg"
    strip.save(strip_path, quality=90)

    cuts_per_min = len(shots) / (dur / 60.0) if dur > 0 else 0.0
    real_dur = sum(float(s.get("duration_s", 0.0)) for s in shots if s.get("medium") in ("broll", "still", "doc_capture"))
    real_pct = (real_dur / dur * 100.0) if dur > 0 else 0.0
    sources = Counter(s.get("source_clip") or s.get("media_path") for s in shots if s.get("medium") in ("broll", "still"))
    max_reuse = max(sources.values()) if sources else 0

    consec_dups = []
    prev_arch = None
    for s in shots:
        if s.get("medium") in ("2d", "3d"):
            arch = s.get("layout_archetype")
            if arch and arch == prev_arch:
                consec_dups.append(s["shot_id"])
            prev_arch = arch
        else:
            prev_arch = None

    report = [
        "# Post-Encode MP4 QA Report",
        "",
        f"- **File:** `{mp4.name}` ({w}x{h}, {dur:.2f}s / {dur/60:.2f} min)",
        f"- **Shot Count & Density:** {len(shots)} shots ({cuts_per_min:.2f} cuts/min)",
        f"- **Real Visual Share (`broll`/`still`/`doc_capture`):** {real_pct:.1f}%",
        f"- **Distinct B-roll/Still Sources:** {len(sources)} | **Max Reuse:** {max_reuse}x (limit <= 2x)",
        f"- **Consecutive Duplicate Graphic Layouts:** {consec_dups or 'None'}",
        f"- **Extracted MP4 Contact Sheet:** `{strip_path.name}`",
        "",
        "## Manual Visual Inspection Checklist (Inspect `qa/final_mp4_strip.jpg`)",
        "- [ ] Zero corner watermarks or tickers on any B-roll frame",
        "- [ ] Literal action match between B-roll and narration",
        "- [ ] Zero burned-in subtitle overlaps with chart axes/cards",
        "- [ ] Crisp 640x360 mobile legibility and 60/30/10 palette balance",
        "- [ ] Real music/silence + foley SFX + ambient B-roll audio (zero sine tones)",
    ]
    (qa_dir / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"QA report written to {qa_dir / 'report.md'}")


if __name__ == "__main__":
    main()
