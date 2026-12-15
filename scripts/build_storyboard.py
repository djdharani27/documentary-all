"""Build an offline visual plan, then replace estimates with frames from the reviewed cut."""
from __future__ import annotations

import argparse
import base64
import csv
import json
from pathlib import Path
from urllib.parse import quote
import subprocess

from frames import landmarks, sheet
from timeline import (DEFAULT_FPS, digest, edit, file_hash, local, number,
                      probe, read_json, shot_ids, stream, write_json)

TEMPLATE = Path(__file__).resolve().parents[1] / "assets/storyboard.html"


def embed(raw, mime="image/jpeg"):
    return f"data:{mime};base64," + base64.b64encode(raw).decode("ascii")


def sketch(proj, s):
    src = local(proj, s.get("sketch_path") or s.get("media_path"))
    if src.suffix.lower() == ".svg":
        return embed(src.read_bytes(), "image/svg+xml")
    t = number(s.get("trim_start_s", 0), "trim_start_s")
    command = ["ffmpeg", "-v", "error"]
    if t:
        command += ["-ss", str(t)]
    command += ["-i", str(src), "-frames:v", "1", "-vf",
                "scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2",
                "-c:v", "mjpeg", "-q:v", "2", "-f", "image2pipe", "-"]
    data = subprocess.check_output(command)
    if not data:
        raise ValueError(f"{s['shot_id']}: no frame available at {t}s")
    return embed(data)


def as_rows(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fp:
        return list(csv.DictReader(fp))


def evidence(proj):
    sources = {s["source_id"]: s for s in as_rows(proj / "research/sources.csv")}
    result = {}
    for row in as_rows(proj / "research/claims.csv"):
        doc = sources.get(row["source_id"], {})
        result[row["claim_id"]] = {
            "name": doc.get("title") or row["source_id"], "url": doc.get("url", ""),
            "locator": row.get("locator", ""), "status": row.get("status", "pending")}
    return result


def build(proj, shots, title, subtitle="", video=None, fps=DEFAULT_FPS):
    shot_ids(shots)
    refs = evidence(proj)
    timed = video is not None
    data = {"title": title, "subtitle": subtitle, "timed": timed, "rows": [],
            "id": digest([title, [s["shot_id"] for s in shots]])[:18]}
    cursor = 0
    if timed:
        cut = edit(shots, fps)
        video = video.resolve()
        if not video.is_relative_to(proj.resolve()):
            raise ValueError("Keep the reviewed preview inside the project for portable playback")
        info = probe(video)
        v = stream(info, "video")
        stream(info, "audio")
        if (int(v.get("nb_frames", 0)) != cut[-1]["end_frame"]
                or abs(float(v["duration"]) - cut[-1]["end_s"]) > 1 / fps):
            raise ValueError("The preview has a different clock. Rebuild it before reviewing")
        data["preview"] = quote(video.relative_to(proj.resolve()).as_posix(), safe="/")
        frames, _ = sheet(video, cut, proj / "storyboard.jpg")
    else:
        cut = shots
    for s in cut:
        sid = s["shot_id"]
        if timed:
            start, end = s["start_s"], s["end_s"]
            images = [embed(frames[idx]) for idx in landmarks(s)]
        else:
            start = cursor
            end = cursor + number(s.get("target_duration_s", s.get("duration_s")), f"{sid} estimate")
            if end <= start:
                raise ValueError(f"{sid}: duration must be positive")
            try:
                images = [sketch(proj, s)]
            except ValueError as exc:
                raise ValueError(f"{sid}: draw or source a sketch before sharing the board. {exc}") from exc
        cursor = end
        for key in ("visual_spec", "sound", "role"):
            if not isinstance(s.get(key), str) or not s[key].strip():
                raise ValueError(f"{sid}: supply {key} for the board")
        tr = s.get("transition_in", {"type": "cut"})
        claims = [refs.get(key, {"name": key, "status": "pending"}) for key in s.get("claim_ids", [])]
        data["rows"].append({
            "id": sid, "a": start, "b": end, "images": images,
            "act": s.get("act", s.get("beat_id", "")), "role": s["role"], "medium": s["medium"],
            "name": s.get("title") or s.get("beat_id") or sid,
            "text": s.get("spoken_text", s.get("narration_text", "")) if timed else s.get("narration_text", ""),
            "shot": s["visual_spec"], "move": s.get("movement", ""), "sound": s["sound"],
            "transition": tr.get("type", "cut"), "purpose": s.get("purpose", ""),
            "cue": s.get("anchor_text", ""), "sources": claims,
            "label": s.get("evidence_kind", s.get("status", "")),
        })
    payload = (json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
               .replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026"))
    html = TEMPLATE.read_text(encoding="utf-8").replace("__BOARD_JSON__", payload)
    out = proj / "storyboard.html"
    out.write_text(html, encoding="utf-8")
    rec = {"stage": "timed" if timed else "plan", "shots": digest(shots), "html": file_hash(out),
           "preview": file_hash(video) if timed else None, "duration": cursor, "count": len(shots)}
    if not timed:
        (proj / "storyboard-plan.html").write_text(html, encoding="utf-8")
    write_json(proj / "build" / ("board-timed.json" if timed else "board-plan.json"), rec)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project-dir", type=Path, default=Path("."))
    ap.add_argument("--shots", type=Path, help="Defaults to plan.json or, with --video, shots.json")
    ap.add_argument("--title", help="Board title, defaults to the project folder name")
    ap.add_argument("--subtitle", default="", help="One-line audience promise")
    ap.add_argument("--video", type=Path, help="Actual preview with mixed sound for a timed board")
    ap.add_argument("--fps", type=int, default=DEFAULT_FPS)
    args = ap.parse_args()
    root = args.project_dir.resolve()
    manifest = args.shots or root / ("shots.json" if args.video else "plan.json")
    try:
        result = build(root, read_json(manifest), args.title or root.name,
                       args.subtitle, args.video, args.fps)
    except (ValueError, KeyError, OSError) as exc:
        ap.error(str(exc))
    print(f"Open {result}")
