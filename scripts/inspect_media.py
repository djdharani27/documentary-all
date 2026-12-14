"""Trim, watermark-crop, and generate post-crop 5-frame contact strips for visual B-roll inspection.
Usage:
  python inspect_media.py --input raw.mp4 --out-clip media/broll/clip.mp4 --out-strip media/inspect/clip_strip.jpg \
    --start 12.0 --duration 4.5 --zoom 1.16 --offset-y -20
"""
import argparse
import subprocess
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--out-clip", required=True)
    ap.add_argument("--out-strip", required=True)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--zoom", type=float, default=1.0, help="e.g. 1.14-1.22 to crop corner watermarks")
    ap.add_argument("--offset-x", type=int, default=0, help="Horizontal crop shift in px (+ right, - left)")
    ap.add_argument("--offset-y", type=int, default=0, help="Vertical crop shift in px (+ down, - up to trim bottom marks)")
    args = ap.parse_args()

    out_clip = Path(args.out_clip)
    out_strip = Path(args.out_strip)
    out_clip.parent.mkdir(parents=True, exist_ok=True)
    out_strip.parent.mkdir(parents=True, exist_ok=True)

    sw = f"1920*{args.zoom:.3f}"
    sh = f"1080*{args.zoom:.3f}"
    cx = f"(iw-1920)/2+({args.offset_x})"
    cy = f"(ih-1080)/2+({args.offset_y})"
    vf = (
        f"scale={sw}:{sh}:force_original_aspect_ratio=increase,"
        f"crop=1920:1080:{cx}:{cy},setsar=1"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-ss", f"{args.start:.3f}", "-i", args.input,
            "-t", f"{args.duration:.3f}", "-vf", vf,
            "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "192k", str(out_clip),
        ],
        check=True,
    )

    # Extract 5 evenly spaced frames from the *cropped* clip so corner marks cannot hide.
    fps_sample = max(0.2, 5.0 / max(1.0, args.duration))
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(out_clip),
            "-vf", f"fps={fps_sample:.4f},scale=640:360,tile=5x1",
            "-frames:v", "1", str(out_strip),
        ],
        check=True,
    )
    print(f"Cropped clip: {out_clip} | Post-crop strip: {out_strip}")


if __name__ == "__main__":
    main()
