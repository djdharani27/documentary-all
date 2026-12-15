"""Phase 7 Hard-Fail Post-Encode MP4 QA: extract frames from final MP4, enforce quantitative gates, write qa/report.md.
Usage:
  python qa_mp4.py --mp4 final.mp4 --shots shots.json --project-dir . [--sfx-json audio/sfx_cues.json]
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def measure_audio_ebur128(mp4: Path) -> tuple[float | None, float | None]:
    """Measure integrated LUFS and true peak (dBTP) directly from final MP4."""
    proc = subprocess.run(
        ["ffmpeg", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    txt = proc.stderr
    lufs_m = re.findall(r"I:\s*(-?\d+\.\d+)\s*LUFS", txt)
    tp_m = re.findall(r"Peak:\s*(-?\d+\.\d+)\s*dBFS", txt)
    lufs = float(lufs_m[-1]) if lufs_m else None
    tp = float(tp_m[-1]) if tp_m else None
    return lufs, tp


def measure_video_cuts(mp4: Path, dur: float, thresh: float = 0.22) -> tuple[int, float, float]:
    """Measure actual scene cuts in the encoded MP4 (not shots.json)."""
    proc = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(mp4), "-vf", f"select='gt(scene,{thresh})',showinfo", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    pts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", proc.stderr)]
    pts = [t for t in pts if 0.05 < t < max(0.1, dur - 0.05)]
    marks = [0.0] + pts + [dur]
    gaps = [marks[i + 1] - marks[i] for i in range(len(marks) - 1)]
    cpm = (len(pts) + 1) / (dur / 60.0) if dur > 0 else 0.0
    return len(pts), cpm, (max(gaps) if gaps else dur)


def measure_silence_pct(mp4: Path, dur: float) -> float:
    proc = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "silencedetect=noise=-35dB:d=0.4", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    sil = sum(float(x) for x in re.findall(r"silence_duration: ([0-9.]+)", proc.stderr))
    return (sil / dur * 100.0) if dur > 0 else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mp4", required=True)
    ap.add_argument("--shots", required=True)
    ap.add_argument("--project-dir", default=".")
    ap.add_argument("--sfx-json", default=None)
    ap.add_argument("--qa-out-dir", default=None, help="Optional alternate directory for QA outputs")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    mp4 = Path(args.mp4).resolve()
    shots = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    if isinstance(shots, dict):
        shots = shots.get("shots", [])
    qa_dir = Path(args.qa_out_dir).resolve() if args.qa_out_dir else (proj / "qa")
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
    a_stream = next((s for s in probe_json["streams"] if s["codec_type"] == "audio"), {})
    w, h = int(v_stream["width"]), int(v_stream["height"])
    channels = int(a_stream.get("channels", 0))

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
    strip = Image.new("RGB", (cols * 480, rows * 290), (238, 241, 244))
    draw = ImageDraw.Draw(strip)
    font = ImageFont.load_default()
    for idx, (s, p) in enumerate(sampled):
        r, c = divmod(idx, cols)
        im = Image.open(p).convert("RGB").resize((464, 261), Image.LANCZOS)
        strip.paste(im, (c * 480 + 8, r * 290 + 6))
        draw.text((c * 480 + 10, r * 290 + 271), f"{s['shot_id']} ({s.get('medium')})", fill=(26, 35, 46), font=font)
    strip_path = qa_dir / "final_mp4_strip.jpg"
    strip.save(strip_path, quality=90)

    mins = dur / 60.0 if dur > 0 else 1.0
    cuts_per_min = len(shots) / mins
    durations = sorted(float(s.get("duration_s") or s.get("target_duration_s") or 0.0) for s in shots)
    median_dur = durations[len(durations) // 2] if durations else 0.0
    long_static = [
        s["shot_id"] for s in shots
        if s.get("medium") in ("broll", "still") and float(s.get("duration_s") or s.get("target_duration_s") or 0.0) > 6.5
    ]

    real_dur = sum(float(s.get("duration_s") or s.get("target_duration_s") or 0.0) for s in shots if s.get("medium") in ("broll", "still", "doc_capture"))
    real_pct = (real_dur / dur * 100.0) if dur > 0 else 0.0
    sources = Counter(s.get("source_clip") or s.get("media_path") for s in shots if s.get("medium") in ("broll", "still"))
    max_reuse = max(sources.values()) if sources else 0
    min_distinct = 25 if dur >= 300.0 else 12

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

    sfx_count = 0
    sfx_path = Path(args.sfx_json) if args.sfx_json else (proj / "audio" / "sfx_cues.json")
    if sfx_path.is_file():
        sfx_count = len(json.loads(sfx_path.read_text(encoding="utf-8")))
    sfx_per_min = sfx_count / mins

    lufs, tp = measure_audio_ebur128(mp4)
    actual_cuts, actual_cpm, max_actual_gap = measure_video_cuts(mp4, dur)
    silence_pct = measure_silence_pct(mp4, dur)
    low_rel = [
        s["shot_id"] for s in shots
        if s.get("medium") in ("broll", "still") and (s.get("relevance_score") is None or float(s.get("relevance_score", 0)) < 7.0)
    ]

    failures = []  # list of (phase, message)
    if cuts_per_min < 8.0 or cuts_per_min > 20.0:
        failures.append(("Phase 2", f"planned cuts_per_min={cuts_per_min:.2f} outside [8.0, 20.0]"))
    if actual_cpm < 7.5:
        failures.append(("Phase 7", f"actual MP4 scene_cuts={actual_cuts} ({actual_cpm:.2f} cuts/min < 7.5 min)"))
    if max_actual_gap > 12.0:
        failures.append(("Phase 6/7", f"actual MP4 max gap between scene cuts={max_actual_gap:.2f}s exceeds 12.0s"))
    if median_dur > 6.0:
        failures.append(("Phase 2", f"median_shot_dur={median_dur:.2f}s exceeds 6.0s"))
    if long_static:
        failures.append(("Phase 2/6", f"static broll/still > 6.5s: {long_static}"))
    if real_pct < 24.0 or real_pct > 65.0:
        failures.append(("Phase 2/4", f"real_visual_share={real_pct:.1f}% outside [24%, 65%]"))
    if len(sources) < min_distinct:
        failures.append(("Phase 4", f"distinct_media={len(sources)} below minimum {min_distinct}"))
    if max_reuse > 2:
        failures.append(("Phase 4", f"max_reuse={max_reuse}x exceeds 2x"))
    if low_rel:
        failures.append(("Phase 4", f"unverified/low-relevance broll/still shots (<7.0): {low_rel[:10]} (total {len(low_rel)})"))
    if consec_dups:
        failures.append(("Phase 2/5", f"consecutive duplicate graphic layouts: {consec_dups}"))
    if channels != 2:
        failures.append(("Phase 7", f"audio channels={channels} (must be 2 / stereo)"))
    if sfx_per_min < 5.0:
        failures.append(("Phase 7", f"sfx_per_min={sfx_per_min:.2f} below minimum 5.0/min"))
    if lufs is not None and (lufs < -17.0 or lufs > -13.0):
        failures.append(("Phase 7", f"integrated_lufs={lufs:.2f} outside [-17.0, -13.0]"))
    if tp is not None and tp > -1.0:
        failures.append(("Phase 7", f"true_peak={tp:.2f} dBTP exceeds -1.0 dBTP"))

    status = "PASS" if not failures else "FAIL"
    route_back = sorted({ph for ph, _ in failures})
    (qa_dir / "qa_routing.json").write_text(
        json.dumps({
            "status": status,
            "route_back_to": route_back,
            "metrics": {
                "planned_cpm": round(cuts_per_min, 2),
                "actual_cpm": round(actual_cpm, 2),
                "max_actual_gap_s": round(max_actual_gap, 2),
                "silence_pct": round(silence_pct, 2),
                "channels": channels,
                "lufs": lufs,
                "true_peak": tp,
                "unverified_broll_count": len(low_rel),
            },
            "failures": [{"phase": ph, "reason": msg} for ph, msg in failures],
        }, indent=2),
        encoding="utf-8",
    )
    report = [
        f"# Post-Encode MP4 QA Report ({status})",
        "",
        f"- **File:** `{mp4.name}` ({w}x{h}, {dur:.2f}s / {mins:.2f} min)",
        f"- **Planned Shots:** {len(shots)} shots ({cuts_per_min:.2f} cuts/min, median {median_dur:.2f}s)",
        f"- **Actual MP4 Scene Cuts:** {actual_cuts} cuts ({actual_cpm:.2f} cuts/min, max hold {max_actual_gap:.2f}s)",
        f"- **Static Holds > 6.5s:** {long_static or 'None'}",
        f"- **Real Visual Share (`broll`/`still`/`doc_capture`):** {real_pct:.1f}%",
        f"- **Distinct B-roll/Still Sources:** {len(sources)} (min {min_distinct}) | **Max Reuse:** {max_reuse}x | **Unverified Relevance:** {len(low_rel)}",
        f"- **Consecutive Duplicate Graphic Layouts:** {consec_dups or 'None'}",
        f"- **Audio:** channels={channels} | **Silence:** {silence_pct:.1f}% | **SFX:** {sfx_count} ({sfx_per_min:.2f}/min)",
        f"- **Loudness:** {f'{lufs:.2f} LUFS' if lufs is not None else 'N/A'} | **Peak:** {f'{tp:.2f} dBTP' if tp is not None else 'N/A'}",
        f"- **Extracted MP4 Contact Sheet:** `{strip_path.name}`",
        f"- **Route Back To:** {', '.join(route_back) if route_back else 'Ready for delivery'}",
        "",
        "## Hard-Fail Gate Results",
    ]
    if failures:
        report.extend(f"- FAIL [{ph}]: {msg}" for ph, msg in failures)
    else:
        report.append("- PASS: All quantitative pacing, media diversity, layout, relevance, and audio gates passed.")

    report.extend([
        "",
        "## Manual Visual Inspection Checklist (Inspect `qa/final_mp4_strip.jpg`)",
        "- [ ] Zero corner watermarks or raw browser chrome on any frame",
        "- [ ] Zero boxed PowerPoint summary cards or paragraph walls",
        "- [ ] Literal action match between B-roll and narration",
        "- [ ] Crisp 640x360 mobile legibility and topic-matched palette cohesion",
    ])
    (qa_dir / "report.md").write_text("\n".join(report), encoding="utf-8")
    print(f"QA report written to {qa_dir / 'report.md'} -> {status}")
    if failures:
        for ph, msg in failures:
            print(f"FAIL [{ph}]: {msg}")
        sys.exit(1)


if __name__ == "__main__":
    main()
