#!/usr/bin/env python3
"""Validate documentary project artifacts against all/references/contracts.md."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

VALID_ROLES = {"show", "orient", "prove", "contrast", "consequence", "tension"}
VALID_MEDIUMS = {"broll", "archival", "still", "plate", "doc_capture", "2d", "3d"}
VALID_SHOT_SIZES = {"ECU", "CU", "MCU", "MS", "FS", "WS"}
VALID_ARCHETYPES = {
    "none",
    "annotated_map",
    "split_proof",
    "object_chart",
    "pictogram",
    "single_curve",
    "kinetic_stat",
    "zoomed_doc",
    "chapter_card",
}
VALID_DATA_SHAPES = {
    "none",
    "time_series",
    "ratio",
    "geography",
    "mechanism",
    "hero_stat",
    "document",
    "narrative",
}
VALID_AUDIO_MODES = {"narrated", "archival_lead", "silent_beat"}
VALID_TRANSITIONS = {
    "cut",
    "dissolve",
    "blur",
    "dip_black",
    "dip_white",
    "flash",
    "wipe",
    "slide",
    "whip_pan",
    "zoom",
    "fade",
}


def is_specific_url(raw: str) -> bool:
    parsed = urlparse(raw.strip())
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc) and parsed.path not in {"", "/"}


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def strip_script_tags(text: str) -> str:
    cleaned = re.sub(r"\[(?:VISUAL|LOOP|PAUSE|ARCHIVAL_CLIP):[^\]]*\]", " ", text)
    cleaned = re.sub(r"^#+\s+.*$", " ", cleaned, flags=re.MULTILINE)
    return " ".join(cleaned.split())


def validate_phase1(root: Path, errors: list[str], warnings: list[str]) -> None:
    for rel in ("ideas.md", "brief-ledger.md", "research/findings.md", "research/sources.csv", "research/claims.csv"):
        if not (root / rel).exists():
            errors.append(f"Missing Phase 1 file: {rel}")
    sources_path = root / "research/sources.csv"
    claims_path = root / "research/claims.csv"
    source_ids: set[str] = set()
    if sources_path.exists():
        rows = load_csv(sources_path)
        if not rows:
            errors.append("research/sources.csv has 0 rows")
        for idx, row in enumerate(rows, 1):
            sid = (row.get("source_id") or "").strip()
            url = (row.get("url") or "").strip()
            if not sid:
                errors.append(f"sources.csv row {idx}: empty source_id")
            source_ids.add(sid)
            if not is_specific_url(url):
                errors.append(f"sources.csv row {idx} ({sid}): URL must not be empty or bare domain root: {url!r}")
    if claims_path.exists():
        rows = load_csv(claims_path)
        if not rows:
            errors.append("research/claims.csv has 0 rows")
        for idx, row in enumerate(rows, 1):
            sid = (row.get("source_id") or "").strip()
            status = (row.get("status") or "").strip()
            if sid and source_ids and sid not in source_ids:
                errors.append(f"claims.csv row {idx}: unknown source_id {sid!r}")
            if status not in {"verified", "disputed", "gap"}:
                errors.append(f"claims.csv row {idx}: invalid status {status!r}")
    ideas_path = root / "ideas.md"
    if ideas_path.exists():
        text = ideas_path.read_text(encoding="utf-8")
        angle_count = len(re.findall(r"(?im)^#{2,3}\s+.*angle|^.*Angle Title", text))
        if angle_count < 5:
            warnings.append(f"ideas.md appears to have {angle_count} angles (< 5 expected)")


def validate_phase2(root: Path, errors: list[str], warnings: list[str], check_timing: bool = False) -> None:
    for rel in ("story-architecture.md", "script.md", "shots.json", "retention-map.json", "storyboard-plan.html"):
        if not (root / rel).exists():
            errors.append(f"Missing Phase 2 file: {rel}")

    script_path = root / "script.md"
    if script_path.exists():
        spoken = strip_script_tags(script_path.read_text(encoding="utf-8"))
        wc = len(spoken.split())
        if wc < 200:
            warnings.append(f"script.md spoken word count is very low ({wc} words)")

    shots_path = root / "shots.json"
    if not shots_path.exists():
        return
    try:
        shots = json.loads(shots_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"shots.json invalid JSON: {exc}")
        return
    if not isinstance(shots, list) or not shots:
        errors.append("shots.json must be a non-empty array")
        return

    prev_arch = None
    prev_end = 0.0
    for idx, s in enumerate(shots):
        sid = s.get("shot_id", f"index_{idx}")
        for req in ("shot_id", "beat_id", "act", "role", "medium", "shot_size", "layout_archetype", "visual_intent", "transition"):
            if req not in s:
                errors.append(f"{sid}: missing required field {req!r}")
        if s.get("role") not in VALID_ROLES:
            errors.append(f"{sid}: invalid role {s.get('role')!r}")
        if s.get("medium") not in VALID_MEDIUMS:
            errors.append(f"{sid}: invalid medium {s.get('medium')!r}")
        if s.get("shot_size") not in VALID_SHOT_SIZES:
            errors.append(f"{sid}: invalid shot_size {s.get('shot_size')!r}")
        arch = s.get("layout_archetype")
        if arch not in VALID_ARCHETYPES:
            errors.append(f"{sid}: invalid layout_archetype {arch!r}")
        if s.get("data_shape", "none") not in VALID_DATA_SHAPES:
            errors.append(f"{sid}: invalid data_shape {s.get('data_shape')!r}")
        if s.get("audio_mode", "narrated") not in VALID_AUDIO_MODES:
            errors.append(f"{sid}: invalid audio_mode {s.get('audio_mode')!r}")
        if s.get("transition") not in VALID_TRANSITIONS:
            errors.append(f"{sid}: invalid transition {s.get('transition')!r}")
        if arch != "none" and arch == prev_arch and s.get("medium") in {"2d", "doc_capture"}:
            warnings.append(f"{sid}: consecutive duplicate layout_archetype {arch!r}")
        prev_arch = arch

        dur = float(s.get("duration_s", s.get("target_duration_s", 0.0)) or 0.0)
        if dur <= 0:
            errors.append(f"{sid}: duration must be > 0")
        if s.get("medium") in {"broll", "still"} and s.get("audio_mode", "narrated") == "narrated" and dur > 6.5:
            errors.append(f"{sid}: unmotivated static {s.get('medium')} hold {dur:.2f}s > 6.5s")

        if check_timing:
            for k in ("start_s", "end_s", "duration_s"):
                if k not in s:
                    errors.append(f"{sid}: missing locked timing field {k!r}")
            st = float(s.get("start_s", -1))
            en = float(s.get("end_s", -1))
            if abs(st - prev_end) > 0.05:
                errors.append(f"{sid}: non-contiguous start_s={st:.3f} vs prev end_s={prev_end:.3f}")
            if abs((en - st) - float(s.get("duration_s", 0))) > 0.05:
                errors.append(f"{sid}: duration_s mismatch ({en - st:.3f} vs {s.get('duration_s')})")
            prev_end = en


def validate_phase3(root: Path, errors: list[str], warnings: list[str]) -> None:
    for rel in ("voice/narration.wav", "voice/narration.vtt", "voice/timings.json"):
        if not (root / rel).exists():
            errors.append(f"Missing Phase 3 file: {rel}")
    validate_phase2(root, errors, warnings, check_timing=True)


def validate_phase4(root: Path, errors: list[str], warnings: list[str]) -> None:
    if not (root / "media/licenses.csv").exists():
        errors.append("Missing media/licenses.csv")
    shots_path = root / "shots.json"
    if not shots_path.exists():
        return
    shots = json.loads(shots_path.read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    for s in shots:
        if s.get("medium") in {"broll", "archival", "still", "plate", "doc_capture"}:
            clip = s.get("source_clip") or ""
            if not clip or not (root / clip).exists():
                errors.append(f"{s.get('shot_id')}: missing source_clip file {clip!r}")
            else:
                counts[clip] = counts.get(clip, 0) + 1
            if s.get("medium") in {"broll", "still"} and float(s.get("relevance_score", 0)) < 7.0:
                errors.append(f"{s.get('shot_id')}: relevance_score {s.get('relevance_score')} < 7.0")
    for clip, n in counts.items():
        if n > 2:
            errors.append(f"Clip reused {n} times (> 2 max): {clip}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate documentary project contracts.")
    parser.add_argument("--project", default=".", help="Project root directory")
    parser.add_argument("--phase", type=int, required=True, choices=range(1, 8))
    args = parser.parse_args()

    root = Path(args.project).resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if args.phase >= 1:
        validate_phase1(root, errors, warnings)
    if args.phase >= 2:
        validate_phase2(root, errors, warnings, check_timing=(args.phase >= 3))
    if args.phase >= 3:
        validate_phase3(root, errors, warnings)
    if args.phase >= 4:
        validate_phase4(root, errors, warnings)
    if args.phase >= 6:
        for rel in ("storyboard.html", "storyboard.jpg", "storyboard-review.md"):
            if not (root / rel).exists():
                errors.append(f"Missing Phase 6 file: {rel}")
    if args.phase >= 7:
        for rel in ("audio/master_mix.wav", "audio/sfx_cues.json", "audio/music_cues.json", "packaging.md"):
            if not (root / rel).exists():
                errors.append(f"Missing Phase 7 file: {rel}")

    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")
    if errors:
        return 1
    print(f"[PASS] Phase {args.phase} validation passed ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
