"""Phase 7 Video Assembly: normalize shots, apply transitions, mix B-roll ambience, encode final.mp4.
Usage:
  python assemble_video.py --shots shots.json --audio audio/master_mix.wav --out final.mp4 --project-dir .
  python assemble_video.py --shots shots.json --audio audio/master_mix.wav --out final.mp4 --burn-vtt voice/narration.vtt
"""
import argparse
import json
import subprocess
from pathlib import Path


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def has_audio(path: Path) -> bool:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-select_streams", "a:0",
            "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(path),
        ],
        text=True,
    ).strip()
    return bool(out)


def render_shot_clip(shot: dict, proj: Path, out_clip: Path, fps: int) -> None:
    sid = shot["shot_id"]
    medium = shot.get("medium", "2d")
    dur = float(shot.get("duration_s") or shot.get("target_duration_s") or 5.0)

    if medium in ("2d", "3d"):
        src = proj / "scenes" / "renders" / f"{sid}.mp4"
        if not src.is_file():
            raise FileNotFoundError(f"Missing rendered scene for {sid}: {src}")
        run([
            "ffmpeg", "-y", "-i", str(src),
            "-t", f"{dur:.3f}",
            "-vf", f"scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps={fps},format=yuv420p",
            "-an", "-c:v", "libx264", "-crf", "14", "-preset", "medium", str(out_clip),
        ])
        return

    media_rel = shot.get("media_path")
    if not media_rel:
        raise ValueError(f"Shot {sid} ({medium}) missing media_path")
    src = proj / media_rel
    if not src.is_file():
        raise FileNotFoundError(f"Missing media for {sid}: {src}")

    if medium in ("still", "doc_capture"):
        kb = shot.get("ken_burns") or {}
        z0 = float(kb.get("zoom_start", 1.00))
        z1 = float(kb.get("zoom_end", 1.06 if medium == "still" else 1.03))
        frames = max(1, int(round(dur * fps)))
        dz = (z1 - z0) / max(1, frames - 1)
        pad_col = shot.get("pad_color", "#12171E")
        bw_filter = ",hue=s=0" if shot.get("bw") else ""
        vf = (
            f"scale=1920:1080:force_original_aspect_ratio=decrease,"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color={pad_col}{bw_filter},"
            f"zoompan=z='{z0:.4f}+{dz:.6f}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1920x1080:fps={fps},"
            f"format=yuv420p"
        )
        run([
            "ffmpeg", "-y", "-i", str(src),
            "-vf", vf, "-frames:v", str(frames), "-an",
            "-c:v", "libx264", "-crf", "14", "-preset", "fast", str(out_clip),
        ])
        return

    # broll
    trim_start = float(shot.get("trim_start_s", 0.0))
    crop = shot.get("crop") or {}
    zoom = float(crop.get("zoom", 1.0))
    ox = int(crop.get("offset_x", 0))
    oy = int(crop.get("offset_y", 0))

    vf_parts = []
    if zoom > 1.0:
        vf_parts.append(
            f"crop=iw/{zoom:.4f}:ih/{zoom:.4f}:(iw-ow)/2+{ox}:(ih-oh)/2+{oy}"
        )
    vf_parts.append("scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080")
    if shot.get("bw"):
        vf_parts.append("hue=s=0")
    grade = shot.get("grade")
    if grade == "cool-analytical":
        vf_parts.append("eq=contrast=1.05:saturation=0.88,colorbalance=bs=0.04:bm=0.02")
    elif grade == "industrial-muted":
        vf_parts.append("eq=contrast=0.96:saturation=0.72:brightness=0.02")
    elif grade == "warm-editorial":
        vf_parts.append("eq=contrast=1.03:saturation=0.92,colorbalance=rs=0.03:gs=0.01")
    elif grade == "high-contrast":
        vf_parts.append("eq=contrast=1.12:saturation=0.90")
    vf_parts.append(f"fps={fps},format=yuv420p")

    cmd = [
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src),
        "-ss", f"{trim_start:.3f}", "-t", f"{dur:.3f}", "-vf", ",".join(vf_parts),
        "-c:v", "libx264", "-crf", "14", "-preset", "medium",
    ]
    if shot.get("preserve_audio", True) and has_audio(src):
        amb_db = float(shot.get("ambient_db", -22.0))
        cmd += ["-af", f"volume={amb_db:.1f}dB,aresample=48000", "-c:a", "aac", "-b:a", "192k"]
    else:
        cmd += ["-an"]
    cmd.append(str(out_clip))
    run(cmd)


def get_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def _stitch_small_run(clips: list[Path], shots: list[dict], out_video: Path, fps: int) -> None:
    if len(clips) == 1:
        run(["ffmpeg", "-y", "-i", str(clips[0]), "-c:v", "copy", "-an", str(out_video)])
        return

    inputs: list[str] = []
    for c in clips:
        inputs += ["-i", str(c)]

    filter_lines: list[str] = [
        f"[{i}:v]fps={fps},settb=1/30000,setpts=PTS-STARTPTS[s{i}]" for i in range(len(clips))
    ]
    durs = [get_duration(c) for c in clips]
    cur_label = "[s0]"
    offset = durs[0]

    for i in range(1, len(clips)):
        tr = shots[i].get("transition_in") or {}
        ttype = tr.get("type", "cut")
        tdur = min(0.5, max(0.0, float(tr.get("duration_s", 0.35))))
        nxt = f"[s{i}]"
        out_lbl = f"[v{i}]" if i < len(clips) - 1 else "[vout]"

        if ttype in ("dissolve", "blur", "dip_black", "dip_white", "wipe") and tdur > 0.05 and durs[i - 1] > tdur + 0.2 and durs[i] > tdur + 0.2:
            xfade_map = {
                "dissolve": "fade",
                "blur": "dissolve",
                "dip_black": "fadeblack",
                "dip_white": "fadewhite",
                "wipe": "wipeleft",
            }
            xfade_name = xfade_map[ttype]
            start_at = max(0.0, offset - tdur)
            filter_lines.append(
                f"{cur_label}{nxt}xfade=transition={xfade_name}:duration={tdur:.3f}:offset={start_at:.3f}{out_lbl}"
            )
            offset = start_at + durs[i]
        else:
            filter_lines.append(f"{cur_label}{nxt}concat=n=2:v=1:a=0,settb=1/30000{out_lbl}")
            offset += durs[i]
        cur_label = out_lbl

    run([
        "ffmpeg", "-y", *inputs,
        "-filter_complex", ";".join(filter_lines),
        "-map", "[vout]", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-pix_fmt", "yuv420p", str(out_video),
    ])


def stitch_video(clips: list[Path], shots: list[dict], out_video: Path, fps: int = 30) -> None:
    """Split at hard cuts into small xfade runs, then concat losslessly to avoid 50-input FFmpeg stalls."""
    runs: list[tuple[list[Path], list[dict]]] = [([clips[0]], [shots[0]])]
    for c, s in zip(clips[1:], shots[1:]):
        ttype = (s.get("transition_in") or {}).get("type", "cut")
        if ttype == "cut" or len(runs[-1][0]) >= 6:
            runs.append(([c], [s]))
        else:
            runs[-1][0].append(c)
            runs[-1][1].append(s)

    if len(runs) == 1:
        _stitch_small_run(runs[0][0], runs[0][1], out_video, fps)
        return

    seg_dir = out_video.parent / "runs"
    seg_dir.mkdir(parents=True, exist_ok=True)
    seg_paths: list[Path] = []
    for idx, (rc, rs) in enumerate(runs):
        sp = seg_dir / f"run_{idx:03d}.mp4"
        if not sp.is_file():
            _stitch_small_run(rc, rs, sp, fps)
        seg_paths.append(sp)

    concat_txt = seg_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve().as_posix()}'" for p in seg_paths), encoding="utf-8")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c:v", "copy", "-an", str(out_video)])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", default="final.mp4")
    ap.add_argument("--project-dir", default=".")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--burn-vtt", default="", help="Optional VTT only when burned captions are requested")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    shots = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    clip_dir = proj / "build" / "shots"
    clip_dir.mkdir(parents=True, exist_ok=True)

    for s in shots:
        clip_path = clip_dir / f"{s['shot_id']}.mp4"
        if not clip_path.is_file():
            render_shot_clip(s, proj, clip_path, args.fps)
    clips: list[Path] = [clip_dir / f"{s['shot_id']}.mp4" for s in shots]

    stitched = proj / "build" / "video_only.mp4"
    stitch_video(clips, shots, stitched)

    # Mix master audio with any B-roll ambient tracks positioned at their timeline offsets.
    amb_inputs: list[str] = []
    amb_filters: list[str] = ["[1:a]anull[a0]"]
    amb_labels: list[str] = ["[a0]"]
    t_cursor = 0.0
    input_idx = 2
    for i, (s, clip) in enumerate(zip(shots, clips)):
        dur = float(s.get("duration_s") or s.get("target_duration_s") or 5.0)
        if i > 0:
            tr = s.get("transition_in") or {}
            if tr.get("type") in ("dissolve", "blur"):
                t_cursor = max(0.0, t_cursor - min(0.5, float(tr.get("duration_s", 0.35))))
        if s.get("medium") == "broll" and has_audio(clip):
            delay_ms = int(round(t_cursor * 1000))
            amb_inputs += ["-i", str(clip)]
            lbl = f"[amb{input_idx}]"
            amb_filters.append(f"[{input_idx}:a]adelay={delay_ms}|{delay_ms},apad{lbl}")
            amb_labels.append(lbl)
            input_idx += 1
        t_cursor += dur

    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = proj / out_path

    vf_final = []
    if args.burn_vtt:
        vtt_esc = str(Path(args.burn_vtt).resolve()).replace("\\", "/").replace(":", "\\:")
        style = "FontName=Inter,FontSize=34,PrimaryColour=&H00E9E1D6,OutlineColour=&H00231433,BackColour=&H99231433,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=38"
        vf_final = ["-vf", f"subtitles='{vtt_esc}':force_style='{style}'"]

    if len(amb_labels) > 1:
        amb_filters.append(f"{''.join(amb_labels)}amix=inputs={len(amb_labels)}:duration=first:normalize=0[aout]")
        run([
            "ffmpeg", "-y", "-i", str(stitched), "-i", str(args.audio), *amb_inputs,
            "-filter_complex", ";".join(amb_filters),
            "-map", "0:v", "-map", "[aout]", *vf_final,
            "-c:v", "libx264" if vf_final else "copy",
            *(["-crf", "17", "-pix_fmt", "yuv420p"] if vf_final else []),
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(out_path),
        ])
    else:
        run([
            "ffmpeg", "-y", "-i", str(stitched), "-i", str(args.audio),
            "-map", "0:v", "-map", "1:a", *vf_final,
            "-c:v", "libx264" if vf_final else "copy",
            *(["-crf", "17", "-pix_fmt", "yuv420p"] if vf_final else []),
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(out_path),
        ])

    print(f"Assembled {out_path} ({len(clips)} shots)")


if __name__ == "__main__":
    main()
