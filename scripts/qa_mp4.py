#!/usr/bin/env python3
"""Post-encode hard-fail QA on build/candidate.mp4 (or final.mp4) emitting qa/qa_routing.json and qa/report.md."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return proc.returncode, proc.stdout, proc.stderr


def main() -> int:
    parser = argparse.ArgumentParser(description="Run FFmpeg/ffprobe QA on encoded MP4.")
    parser.add_argument("--project", default=".")
    parser.add_argument("--video", default="build/candidate.mp4")
    args = parser.parse_args()

    root = Path(args.project).resolve()
    mp4 = root / args.video
    qa_dir = root / "qa"
    qa_dir.mkdir(parents=True, exist_ok=True)
    if not mp4.exists():
        print(f"[FAIL] Video not found: {mp4}")
        return 1

    _, probe_out, _ = run_cmd([
        "ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,channels,duration",
        "-show_entries", "format=duration", "-of", "json", str(mp4),
    ])
    info = json.loads(probe_out)
    v_streams = [s for s in info.get("streams", []) if s.get("codec_type") == "video"]
    a_streams = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
    v_dur = float(v_streams[0].get("duration") or info["format"]["duration"]) if v_streams else 0.0
    a_dur = float(a_streams[0].get("duration") or info["format"]["duration"]) if a_streams else 0.0
    channels = int(a_streams[0].get("channels", 0)) if a_streams else 0
    drift = abs(v_dur - a_dur)

    # Loudness measurement
    _, _, eb_err = run_cmd(["ffmpeg", "-i", str(mp4), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    lufs_matches = re.findall(r"I:\s+(-?\d+\.\d+)\s+LUFS", eb_err)
    tp_matches = re.findall(r"Peak:\s+(-?\d+\.\d+)\s+dBFS", eb_err)
    lufs = float(lufs_matches[-1]) if lufs_matches else -99.0
    tp = float(tp_matches[-1]) if tp_matches else 0.0

    # Scene change check (uses 0.12 sensitivity so smooth dissolves are not falsely dropped)
    _, _, sc_err = run_cmd([
        "ffmpeg", "-i", str(mp4), "-vf", "select='gt(scene,0.12)',showinfo", "-f", "null", "-",
    ])
    pts_times = [float(x) for x in re.findall(r"pts_time:(\d+(?:\.\d+)?)", sc_err)]
    actual_cpm = (len(pts_times) / (v_dur / 60.0)) if v_dur > 0 else 0.0

    # Contact strip (up to 24 evenly spaced frames)
    step = max(v_dur / 24.0, 0.5)
    run_cmd([
        "ffmpeg", "-y", "-i", str(mp4),
        "-vf", f"fps=1/{step:.3f},scale=320:180,tile=6x4",
        "-frames:v", "1", str(qa_dir / "final_mp4_strip.jpg"),
    ])

    sfx_cues = json.loads((root / "audio/sfx_cues.json").read_text(encoding="utf-8")) if (root / "audio/sfx_cues.json").exists() else []
    sfx_per_min = (len(sfx_cues) / (v_dur / 60.0)) if v_dur > 0 else 0.0

    failures: list[str] = []
    routes: set[int] = set()
    if channels != 2:
        failures.append(f"Audio channels == {channels}, expected 2 (stereo)")
        routes.add(7)
    if drift > 0.15:
        failures.append(f"A/V duration drift {drift:.3f}s > 0.15s (video={v_dur:.3f}s, audio={a_dur:.3f}s)")
        routes.add(7)
    if not (-16.5 <= lufs <= -13.5):
        failures.append(f"Integrated loudness {lufs:.2f} LUFS outside [-16.5, -13.5]")
        routes.add(7)
    if tp > -1.5:
        failures.append(f"True peak {tp:.2f} dBTP > -1.5 dBTP")
        routes.add(7)
    if sfx_per_min < 2.0:
        failures.append(f"SFX density {sfx_per_min:.2f}/min < 2.0/min floor")
        routes.add(7)
    if actual_cpm < 5.5 and v_dur >= 30.0:
        failures.append(f"Detected visual change rate {actual_cpm:.2f}/min < 5.5/min")
        routes.update({2, 5})

    status = "PASS" if not failures else "FAIL"
    routing = {
        "status": status,
        "route_back_to": sorted(routes),
        "metrics": {
            "video_dur_s": round(v_dur, 3),
            "audio_dur_s": round(a_dur, 3),
            "av_drift_s": round(drift, 3),
            "channels": channels,
            "lufs": lufs,
            "true_peak_dbtp": tp,
            "sfx_per_min": round(sfx_per_min, 2),
            "detected_visual_changes_per_min": round(actual_cpm, 2),
        },
        "failures": failures,
    }
    (qa_dir / "qa_routing.json").write_text(json.dumps(routing, indent=2), encoding="utf-8")

    lines = [
        f"# MP4 QA Report — {status}",
        "",
        f"- **Video:** `{mp4.name}` ({v_dur:.2f}s) | **Audio:** {a_dur:.2f}s | **Drift:** {drift:.3f}s",
        f"- **Loudness:** {lufs:.2f} LUFS | **Peak:** {tp:.2f} dBTP | **Channels:** {channels}",
        f"- **SFX Density:** {sfx_per_min:.2f}/min | **Visual Changes:** {actual_cpm:.2f}/min",
        "",
    ]
    if failures:
        lines.append("## Failures")
        lines.extend(f"- {f}" for f in failures)
        lines.append(f"\nRoute back to phases: {sorted(routes)}")
    (qa_dir / "report.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[{status}] QA complete -> {qa_dir / 'report.md'}")
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
