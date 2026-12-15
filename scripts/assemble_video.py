"""Assemble an exact-frame preview or delivery file. Transition handles never shorten the voice."""
from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from timeline import (AUDIO_RATE, DEFAULT_FPS, FADES, GRAPHICS, digest, duration, edit,
                      file_hash, matching_length, number, probe, read_json, scene_path,
                      stream, write_json)

FF = ["ffmpeg", "-v", "error", "-nostdin", "-xerror", "-y"]
GRADES = {
    "cool-analytical": "eq=contrast=1.05:saturation=0.88,colorbalance=bs=0.04:bm=0.02",
    "industrial-muted": "eq=contrast=0.96:saturation=0.72:brightness=0.02",
    "warm-editorial": "eq=contrast=1.03:saturation=0.92,colorbalance=rs=0.03:gs=0.01",
    "high-contrast": "eq=contrast=1.12:saturation=0.90",
}


def dimension_filter(s, w, h):
    fit = s.get("fit", "cover" if s["medium"] == "broll" else "contain")
    if fit == "cover":
        return f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}"
    if fit == "contain":
        import re
        pad = s.get("pad_color", "#111617")
        if not re.fullmatch("#[a-fA-F0-9]{6}", pad):
            raise ValueError("Use a six-digit hex pad_color")
        return (f"scale={w}:{h}:force_original_aspect_ratio=decrease:flags=lanczos,"
                f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color={pad}")
    raise ValueError(f"{s['shot_id']}: choose contain or cover")


def prepare(proj, s, size):
    """A source recipe and a filter chain at an integer fps. No filename-only caches."""
    w, h = size
    src = scene_path(proj, s)
    sid, fps = s["shot_id"], s["fps"]
    frames, tail = s["frames"], s["tail_frames"]
    args, filters = [], []
    crop = s.get("crop", {})
    if crop:
        z = number(crop.get("zoom", 1), sid)
        x = int(crop.get("offset_x", 0))
        y = int(crop.get("offset_y", 0))
        if z < 1:
            raise ValueError(f"{sid}: crop zoom must be at least one")
        filters.append(f"crop=iw/{z}:ih/{z}:(iw-ow)/2+({x}):(ih-oh)/2+({y})")
    grade = s.get("grade")
    if grade and grade != "neutral":
        if grade not in GRADES:
            raise ValueError(f"{sid}: unknown grade {grade}. Bake a custom grade into the source")
        filters.append(GRADES[grade])
    if s.get("bw"):
        filters.append("hue=s=0")
    if s["medium"] in ("still", "doc_capture"):
        kb = s.get("ken_burns")
        if kb is None and s["medium"] == "still":
            kb = {"zoom_start": 1.0, "zoom_end": 1.07, "focus_x": 0.5, "focus_y": 0.45}
        if kb:
            z0 = number(kb.get("zoom_start", 1), sid)
            z1 = number(kb.get("zoom_end", z0), sid)
            x = number(kb.get("focus_x", .5), sid)
            y = number(kb.get("focus_y", .5), sid)
            if min(z0, z1) < 1 or max(z0, z1) > 10 or min(x, y) < 0 or max(x, y) > 1:
                raise ValueError(f"{sid}: invalid move or focus")
            # Work above delivery resolution to reduce integer rounding jitter on a slow move.
            denom = max(1, frames + tail - 1)
            curve = f"(1-cos(PI*on/{denom}))/2"
            filters.extend([dimension_filter(s, w * 2, h * 2),
                            f"zoompan=z='{z0}+({z1-z0})*{curve}':x='(iw-iw/zoom)*{x}':"
                            f"y='(ih-ih/zoom)*{y}':d={frames+tail}:s={w}x{h}:fps={fps}"])
        else:
            filters.extend([dimension_filter(s, w, h),
                            f"loop=loop={max(0,frames+tail-1)}:size=1:start=0"])
    elif s["medium"] in GRAPHICS:
        v = stream(probe(src), "video")
        if (int(v.get("nb_frames", 0)) != frames
                or Fraction(v["avg_frame_rate"]) != fps):
            raise ValueError(f"{sid}: graphic does not fit the current edit. Render it again")
        filters += [dimension_filter(s, w, h)]
        if tail:
            filters.append(f"tpad=stop_mode=clone:stop={tail}")
    else:
        start = number(s.get("trim_start_s", 0), sid)
        if start < 0 or start + (frames + tail) / fps > duration(src, "video") + .001:
            raise ValueError(f"{sid}: insufficient footage including {tail} outgoing handle frames. "
                             "Choose another trim or a cut")
        args += ["-ss", str(start)]
        speed = number(s.get("speed", 1.0), sid)
        if speed <= 0 or speed > 4.0:
            raise ValueError(f"{sid}: speed must be in (0, 4.0]")
        if speed != 1.0:
            filters.append(f"setpts=PTS/{speed:.4f}")
        punch = number(s.get("punch_in", 1.0), sid)
        if punch > 1.0:
            filters.append(f"crop=iw/{punch:.3f}:ih/{punch:.3f}:(iw-ow)/2:(ih-oh)/2")
        kb = s.get("ken_burns") or {}
        if kb:
            z0 = number(kb.get("zoom_start", 1.0), sid)
            z1 = number(kb.get("zoom_end", 1.06), sid)
            denom = max(1, frames + tail - 1)
            curve = f"(1-cos(PI*on/{denom}))/2"
            filters += [f"fps={fps}", dimension_filter(s, w * 2, h * 2),
                        f"crop=iw/({z0}+({z1}-{z0})*{curve}):ih/({z0}+({z1}-{z0})*{curve}),scale={w}:{h}:flags=lanczos"]
        else:
            filters += [f"fps={fps}", dimension_filter(s, w, h)]
    if s.get("overlay_badge"):
        badge = str(s["overlay_badge"]).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
        filters.append(
            f"drawtext=text='{badge}':x=56:y=52:fontsize=26:fontcolor=white@0.92:"
            f"box=1:boxcolor=0x12171E@0.78:boxborderw=10"
        )
    filters += [f"trim=end_frame={frames+tail}", "setsar=1", "format=yuv420p",
                f"settb=1/{fps}", "setpts=N"]
    return args + ["-i", str(src)], ",".join(filters)


def segment(cut, sources, i):
    """Blend the previous tail over the incoming head, emitting the incoming shot's exact length."""
    s = cut[i]
    fade = s["transition_frames"]
    args, vf = sources[i]
    n, rate = s["frames"], s["fps"]
    if not fade:
        graph = f"[0:v:0]{vf},trim=end_frame={n}[v]"
    else:
        prev_args, prev_vf = sources[i - 1]
        prev_n = cut[i - 1]["frames"]
        args = prev_args + args
        transition = FADES[s["transition"]]
        graph = (f"[0:v:0]{prev_vf},trim=start_frame={prev_n},setpts=N[left];"
                 f"[1:v:0]{vf},setpts=N[right];"
                 f"[left][right]xfade=transition={transition}:duration={fade/rate:.9f}:offset=0,"
                 f"trim=end_frame={n},format=yuv420p[v]")
    return FF + ["-filter_complex_threads", "2", *args, "-filter_complex", graph, "-map", "[v]",
                 "-an", "-frames:v", str(n), "-fps_mode", "passthrough",
                 "-pix_fmt", "yuv420p", "-f", "rawvideo", "pipe:1"]


def push_segment(cmd, sink, expected, sid):
    sent = 0
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as process:
        try:
            while chunk := process.stdout.read(1024 * 1024):
                sink.write(chunk)
                sent += len(chunk)
        except BaseException:
            process.kill()
            raise
        if process.wait() or sent != expected:
            raise ValueError(f"{sid}: segment emitted {sent} bytes, expected {expected}. "
                             "Inspect trims, frame rate and transition handles")


def encode(proj, cut, audio, dest, size, preview, burn=None):
    w, h = size
    rate = cut[0]["fps"]
    sources = [prepare(proj, s, size) for s in cut]
    cmd = FF + ["-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{w}x{h}", "-r", str(rate),
                "-i", "pipe:0", "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0"]
    if burn:
        # Use a simple local name to avoid Windows drive and subtitle filter escaping issues.
        if burn.suffix.lower() == ".ass":
            (dest.parent / "captions.ass").write_bytes(burn.read_bytes())
            cmd += ["-vf", "ass=captions.ass"]
        else:
            (dest.parent / "captions.vtt").write_bytes(burn.read_bytes())
            cmd += ["-vf", "subtitles=captions.vtt:force_style='FontName=Inter,FontSize=22,"
                    "Bold=1,Outline=2,Shadow=1,Alignment=2,MarginV=56'"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast" if preview else "medium",
            "-crf", "21" if preview else "16", "-pix_fmt", "yuv420p", "-color_range", "tv",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-ar", str(AUDIO_RATE), "-ac", "2", "-b:a", "256k",
            "-movflags", "+faststart", str(dest)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, cwd=dest.parent) as encoder:
        try:
            for i, s in enumerate(cut):
                push_segment(segment(cut, sources, i), encoder.stdin, w*h*3//2*s["frames"], s["shot_id"])
            encoder.stdin.close()
        except BaseException:
            encoder.kill()
            raise
        if encoder.wait():
            raise ValueError("Final encoder failed")
    info = probe(dest)
    if int(stream(info, "video").get("nb_frames", 0)) != cut[-1]["end_frame"]:
        raise ValueError("Encoder lost or duplicated frames")
    if abs(float(stream(info, "audio")["duration"]) - duration(audio)) > .023:
        raise ValueError("Encoder changed audio duration")

def material_record(proj, cut, audio, shots, burn):
    unique = {scene_path(proj, s) for s in cut}
    return {"shots": digest(shots), "audio": file_hash(audio),
            "burn": file_hash(burn) if burn else None, "fps": cut[0]["fps"],
            "sources": {p.relative_to(proj).as_posix(): file_hash(p) for p in sorted(unique)}}


def assemble(proj, shots, audio, out, fps=DEFAULT_FPS, preview=False, burn=None, size=None):
    proj, out, audio = proj.resolve(), out.resolve(), audio.resolve()
    cut = edit(shots, fps)
    matching_length(cut, duration(audio), "mixed audio")
    size = size or ((960, 540) if preview else (1920, 1080))
    record = material_record(proj, cut, audio, shots, burn)
    if out in {audio, *(scene_path(proj, s) for s in cut)} or out.suffix.lower() != ".mp4":
        raise ValueError("Choose a distinct MP4 output path")
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="assembly-", dir=out.parent) as work:
        tmp = Path(work) / "output.mp4"
        encode(proj, cut, audio, tmp, size, preview, burn)
        tmp.replace(out)
    record.update({"output": file_hash(out), "preview": preview, "size": size,
                   "frames": cut[-1]["end_frame"]})
    write_json(out.with_suffix(".edit.json"), record)
    return record


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project-dir", type=Path, default=Path("."))
    ap.add_argument("--shots", type=Path)
    ap.add_argument("--audio", type=Path)
    ap.add_argument("--fps", type=int, default=DEFAULT_FPS)
    ap.add_argument("--preview", action="store_true", help="Make the review encode before final assembly")
    ap.add_argument("--out", type=Path, help="Relative paths are resolved in the project")
    ap.add_argument("--burn-vtt", type=Path, help="Include captions when requested")
    args = ap.parse_args()
    root = args.project_dir.resolve()
    try:
        from check_project import require
        shots = read_json(args.shots or root / "shots.json")
        audio = args.audio or root / "audio/master_mix.wav"
        target = root / (args.out or ("preview.mp4" if args.preview else "final.mp4"))
        if target.resolve() == (root / ("final.mp4" if args.preview else "preview.mp4")).resolve():
            raise ValueError("Preview and final must use different paths")
        if shots != read_json(root / "shots.json") or audio.resolve() != (root / "audio/master_mix.wav").resolve():
            raise ValueError("Use the project's locked shots.json and audio/master_mix.wav")
        require(root, "preview" if args.preview else "encode", args.fps, args.burn_vtt)
        result = assemble(root, shots, audio, target, args.fps, args.preview, args.burn_vtt)
        print(f"Encoded {target} ({result['frames']} frames). Playback review pending")
    except (OSError, ValueError, KeyError) as exc:
        ap.error(str(exc))
