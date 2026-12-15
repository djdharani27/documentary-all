"""Shared media probes and frame arithmetic. All edit intervals are [start, end)."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
from typing import Any

GRAPHICS = {"2d", "3d"}
MEDIA = GRAPHICS | {"still", "doc_capture", "broll"}
FADES = {
    "dissolve": "fade",
    "blur": "hblur",
    "dip_black": "fadeblack",
    "dip_white": "fadewhite",
    "flash": "fadewhite",
    "wipe": "wipeleft",
    "slide": "slideleft",
    "slide_right": "slideright",
    "whip_pan": "smoothleft",
    "whip_right": "smoothright",
    "zoom": "zoomin",
}
DEFAULT_FPS = 30
AUDIO_RATE = 48000
LOUDNESS = (-16.0, -14.0)
PEAK_MAX = -1.5


def read_json(path: Path) -> Any:
    return path_value(path, json.loads)


def path_value(path: Path, parser):
    try:
        return parser(Path(path).read_text(encoding="utf-8-sig"))
    except (ValueError, OSError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def write_json(path: Path, data: Any):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2) + "\n",
                    encoding="utf-8")


def digest(data: Any) -> str:
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False,
                                     allow_nan=False, separators=(",", ":")).encode()).hexdigest()


def file_hash(path: Path) -> str:
    with Path(path).open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def local(root: Path, relative: str, *, exists=True) -> Path:
    """Confine manifest paths to one portable project, including symlink targets."""
    if not isinstance(relative, str) or not relative.strip():
        raise ValueError("Expected a project-relative file path")
    rel = Path(relative.replace("\\", "/"))
    path = (root / rel).resolve()
    if rel.is_absolute() or rel.drive or not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path outside project: {relative}")
    if exists and not path.is_file():
        raise ValueError(f"Missing file: {relative}")
    return path


def probe(path: Path) -> dict:
    proc = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                           "-of", "json", str(path)], capture_output=True, encoding="utf-8",
                          errors="replace")
    if proc.returncode:
        raise ValueError(f"Cannot read {path}: {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def stream(info: dict, kind: str) -> dict:
    found = next((s for s in info["streams"] if s["codec_type"] == kind
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not found:
        raise ValueError(f"Missing {kind} stream")
    return found


def duration(path: Path, kind="audio") -> float:
    info = probe(path)
    track = stream(info, kind)
    return number(track.get("duration", info.get("format", {}).get("duration")), f"{path} duration")


def number(value, name: str) -> float:
    if isinstance(value, bool):
        raise ValueError(f"{name} needs a finite number")
    try:
        x = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} needs a finite number") from None
    if not math.isfinite(x):
        raise ValueError(f"{name} needs a finite number")
    return x


def frame(seconds, fps=DEFAULT_FPS):
    return math.floor(number(seconds, "seconds") * fps + 0.5)


def stamp(t: float) -> str:
    mm, ms = divmod(round(t * 1000), 60000)
    hh, mm = divmod(mm, 60)
    return f"{hh:02d}:{mm:02d}:{ms // 1000:02d}.{ms % 1000:03d}"


def shot_ids(shots):
    if not isinstance(shots, list) or not shots:
        raise ValueError("The edit needs a nonempty list of shots")
    seen = set()
    for s in shots:
        sid = s.get("shot_id") if isinstance(s, dict) else None
        if not isinstance(sid, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", sid):
            raise ValueError(f"Missing or invalid shot_id {sid!r}")
        if sid.casefold() in seen:
            raise ValueError(f"Duplicate shot_id {sid}")
        seen.add(sid.casefold())
        if s.get("medium") not in MEDIA:
            raise ValueError(f"{sid}: unknown medium {s.get('medium')!r}")


def edit(shots: list[dict], fps: int = DEFAULT_FPS) -> list[dict]:
    """Quantize absolute boundaries once. Transitions live inside the incoming interval."""
    shot_ids(shots)
    if type(fps) is not int or not 1 <= fps <= 120:
        raise ValueError("Use the same positive integer frame rate (1–120) throughout")
    result = []
    last = 0
    for s in shots:
        sid = s["shot_id"]
        if s.get("fps", fps) != fps:
            raise ValueError(f"{sid}: fps changed since the edit was locked")
        a = number(s.get("start_s"), f"{sid} start_s")
        b = number(s.get("end_s"), f"{sid} end_s")
        start, end = frame(a, fps), frame(b, fps)
        if start != last or a < 0 or end <= start:
            raise ValueError(f"{sid}: expected contiguous interval starting at frame {last}, got {start}..{end}")
        if "duration_s" in s and abs(number(s["duration_s"], sid) - (b - a)) > 0.51 / fps:
            raise ValueError(f"{sid}: duration_s conflicts with its cut points")
        tr = s.get("transition_in") or {"type": "cut"}
        if not isinstance(tr, dict):
            raise ValueError(f"{sid}: transition_in needs type and duration_s")
        typ = tr.get("type", "cut")
        if typ not in FADES and typ != "cut":
            raise ValueError(f"{sid}: unsupported transition {typ}")
        seconds = number(tr.get("duration_s", 0), f"{sid} transition")
        count = frame(seconds, fps)
        if seconds < 0 or (typ == "cut" and seconds) or (typ != "cut" and count < 2):
            raise ValueError(f"{sid}: invalid transition duration for {typ}")
        if count and (not result or count >= end - start or count >= result[-1]["frames"]):
            raise ValueError(f"{sid}: transition must fit both adjacent shots")
        if count:
            result[-1]["tail_frames"] = count
        result.append(dict(s, start_frame=start, end_frame=end, frames=end - start, fps=fps,
                           transition_frames=count, tail_frames=0, transition=typ,
                           start_s=start / fps, end_s=end / fps, duration_s=(end - start) / fps))
        last = end
    return result


def check_voice(timings: dict, voice_length: float, fps=DEFAULT_FPS):
    words = timings.get("words")
    if not isinstance(words, list) or not words:
        raise ValueError("No spoken words in timings.json. Transcribe the actual narration first")
    if abs(number(timings.get("duration"), "timings duration") - voice_length) > 1 / fps:
        raise ValueError("Timing file and voice lengths disagree. Realign the current take")
    prev = 0
    for i, w in enumerate(words):
        start = number(w.get("start"), f"word {i} start")
        end = number(w.get("end"), f"word {i} end")
        if (not str(w.get("word", "")).strip() or start < 0 or end < start
                or start < prev - 0.001 or end > voice_length + 1 / fps):
            raise ValueError(f"Invalid or out-of-order timing for word {i}")
        prev = end


def anchor_time(shot: dict, words: list) -> float | None:
    sid = shot["shot_id"]
    idx = shot.get("anchor_word")
    if idx is None:
        if not str(shot.get("timing_note", "")).strip():
            raise ValueError(f"{sid}: choose an anchor_word or explain the unvoiced beat in timing_note")
        return None
    if type(idx) is not int or not 0 <= idx < len(words):
        raise ValueError(f"{sid}: unknown anchor_word {idx}")
    text = str(words[idx]["word"])
    if text.strip().casefold() != str(shot.get("anchor_text", "")).strip().casefold():
        raise ValueError(f"{sid}: anchor_text disagrees with word {idx} ({text})")
    return float(words[idx]["start"])


def check_anchors(cut: list[dict], timings: dict):
    words = timings["words"]
    for s in cut:
        t = anchor_time(s, words)
        if t is None:
            continue
        sid = s["shot_id"]
        landed = frame(t, s["fps"])
        if not s["start_frame"] <= landed < s["end_frame"]:
            raise ValueError(f"{sid}: anchor {s['anchor_text']} at {t:.3f}s falls outside the picture")
        if "reveal_s" in s:
            reveal = number(s["reveal_s"], f"{sid} reveal_s")
            if reveal < 0 or reveal >= s["duration_s"] or abs(s["start_s"] + reveal - t) > 1 / s["fps"]:
                raise ValueError(f"{sid}: reveal_s must point to the spoken anchor in local scene seconds")
        if landed < s["start_frame"] + s["transition_frames"]:
            raise ValueError(f"{sid}: incoming transition covers the anchor. Move the cut earlier")


def matching_length(cut, seconds: float, label: str):
    final = cut[-1]
    if abs(final["end_frame"] / final["fps"] - seconds) > 0.51 / final["fps"]:
        raise ValueError(f"{label} {seconds:.3f}s and timeline {final['end_s']:.3f}s differ. Re-lock the edit")


def scene_path(proj: Path, s: dict) -> Path:
    if s["medium"] in GRAPHICS:
        return local(proj, f"scenes/renders/{s['shot_id']}.mp4")
    return local(proj, s.get("media_path"))
