#!/usr/bin/env python3
"""Sync-safe FFmpeg video assembler with xfade pre-padding, cut-batching, and alpha overlays."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
XFADE_MAP = {
    "dissolve": "fade",
    "fade": "fade",
    "blur": "smoothleft",
    "wipe": "wipeleft",
    "slide": "slideleft",
    "whip_pan": "slideleft",
    "zoom": "circleopen",
    "dip_black": "fadeblack",
    "dip_white": "fadewhite",
    "flash": "fadewhite",
}


def render_shot_clip(root: Path, shot: dict, next_shot: dict | None, out_clip: Path, fps: int) -> float:
    dur = float(shot["duration_s"])
    # Pre-pad outgoing clip by next shot's incoming xfade duration so xfade never shortens timeline
    pad_out = 0.0
    if next_shot and next_shot.get("transition", "cut") != "cut":
        pad_out = float(next_shot.get("transition_dur_s", 0.35) or 0.35)
    clip_dur = dur + pad_out

    medium = shot["medium"]
    sid = shot["shot_id"]
    if medium in {"2d", "3d"} and not shot.get("overlay_alpha"):
        src = root / (shot.get("source_clip") or f"scenes/renders/{sid}.mp4")
        trim_s = 0.0
    else:
        src = root / shot["source_clip"]
        trim_s = float(shot.get("trim_start_s", 0.0) or 0.0)

    is_image = src.suffix.lower() in IMAGE_EXTS
    speed = float(shot.get("speed", 1.0) or 1.0)
    punch = float(shot.get("punch_in", 1.0) or 1.0)

    inputs = ["-loop", "1", "-t", f"{clip_dur:.4f}", "-i", str(src)] if is_image else ["-ss", f"{trim_s:.4f}", "-i", str(src)]
    vf_parts = []
    if is_image:
        frames = max(1, int(round(clip_dur * fps)))
        vf_parts.append(f"scale=2200:-1,zoompan=z='min(zoom+0.0008,1.07)':d={frames}:s=1920x1080:fps={fps}")
    else:
        if abs(speed - 1.0) > 0.01:
            vf_parts.append(f"setpts=PTS/{speed:.4f}")
        scale_w = int(round(1920 * punch))
        scale_h = int(round(1080 * punch))
        vf_parts.append(
            f"scale={scale_w}:{scale_h}:force_original_aspect_ratio=increase,"
            f"crop=1920:1080,fps={fps},format=yuv420p"
        )

    overlay_scene = shot.get("overlay_scene")
    if shot.get("overlay_alpha") and overlay_scene and (root / overlay_scene).exists():
        inputs.extend(["-i", str(root / overlay_scene)])
        base_chain = ",".join(vf_parts)
        fc = f"[0:v]{base_chain},eq=brightness=-0.08[bg];[1:v]fps={fps},scale=1920:1080[fg];[bg][fg]overlay=0:0:shortest=1[v]"
        cmd = [
            "ffmpeg", "-y", *inputs, "-filter_complex", fc, "-map", "[v]",
            "-t", f"{clip_dur:.4f}", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(out_clip),
        ]
    else:
        cmd = [
            "ffmpeg", "-y", *inputs, "-vf", ",".join(vf_parts),
            "-t", f"{clip_dur:.4f}", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(out_clip),
        ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return clip_dur


def assemble_batch(batch_shots: list[dict], batch_clips: list[Path], out_seg: Path) -> None:
    if len(batch_clips) == 1:
        shutil.copyfile(batch_clips[0], out_seg)
        return
    inputs: list[str] = []
    for c in batch_clips:
        inputs.extend(["-i", str(c)])
    filters: list[str] = []
    cur_label = "[0:v]"
    cursor = float(batch_shots[0]["duration_s"])
    for idx in range(1, len(batch_clips)):
        shot = batch_shots[idx]
        tr = shot.get("transition", "cut")
        tr_dur = float(shot.get("transition_dur_s", 0.35) or 0.35) if tr != "cut" else 0.0
        out_label = "[vout]" if idx == len(batch_clips) - 1 else f"[vx{idx}]"
        if tr_dur > 0:
            xf_name = XFADE_MAP.get(tr, "fade")
            filters.append(f"{cur_label}[{idx}:v]xfade=transition={xf_name}:duration={tr_dur:.4f}:offset={cursor:.4f}{out_label}")
        else:
            filters.append(f"{cur_label}[{idx}:v]concat=n=2:v=1:a=0{out_label}")
        cur_label = out_label
        cursor += float(shot["duration_s"])
    subprocess.run(
        [
            "ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters),
            "-map", "[vout]", "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(out_seg),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble sync-safe candidate MP4 from shots.json + master_mix.wav.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--out", default="build/candidate.mp4")
    args = parser.parse_args()

    root = Path(args.project).resolve()
    shots = json.loads((root / "shots.json").read_text(encoding="utf-8"))
    audio_path = root / "audio/master_mix.wav"
    out_path = root / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tmp_dir = Path(tempfile.mkdtemp(prefix="assemble_"))
    try:
        clips: list[Path] = []
        for idx, shot in enumerate(shots):
            nxt = shots[idx + 1] if idx + 1 < len(shots) else None
            cpath = tmp_dir / f"clip_{idx:04d}.mp4"
            render_shot_clip(root, shot, nxt, cpath, args.fps)
            clips.append(cpath)

        # Split into batches on hard-cut boundaries (>= 12 shots per batch) so FFmpeg stays bounded in RAM
        batches: list[tuple[list[dict], list[Path]]] = []
        cur_s: list[dict] = []
        cur_c: list[Path] = []
        for shot, clip in zip(shots, clips):
            if cur_s and len(cur_s) >= 12 and shot.get("transition", "cut") == "cut":
                batches.append((cur_s, cur_c))
                cur_s, cur_c = [], []
            cur_s.append(shot)
            cur_c.append(clip)
        if cur_s:
            batches.append((cur_s, cur_c))

        seg_paths: list[Path] = []
        for b_idx, (b_shots, b_clips) in enumerate(batches):
            seg = tmp_dir / f"seg_{b_idx:03d}.mp4"
            assemble_batch(b_shots, b_clips, seg)
            seg_paths.append(seg)

        concat_list = tmp_dir / "concat.txt"
        concat_list.write_text("\n".join(f"file '{p.as_posix()}'" for p in seg_paths), encoding="utf-8")
        video_only = tmp_dir / "video_only.mp4"
        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(video_only)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(video_only), "-i", str(audio_path),
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                str(out_path),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print(f"[OK] Assembled sync-safe candidate video ({len(batches)} batch(es)) -> {out_path}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
