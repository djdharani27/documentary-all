"""Print the real word clock, then conform the plan to the approved voice without stretching it."""
import argparse
import csv
import re
from pathlib import Path
from timeline import (anchor_time, check_anchors, check_voice, DEFAULT_FPS, digest,
                      duration, edit, file_hash, frame, number, read_json, shot_ids, write_json)


def spoken(words, a, b):
    text = " ".join(w["word"].strip() for w in words if a <= (w["start"] + w["end"]) / 2 < b)
    return re.sub(r" (?=[.,?!%:])|(?<=\d[.,]) (?=\d)", "", text)


def conform(plan, timings, voice_length, fps=DEFAULT_FPS):
    shot_ids(plan)
    check_voice(timings, voice_length, fps)
    words = timings["words"]
    cuts = []
    for i, s in enumerate(plan):
        sid = s["shot_id"]
        idx = s.get("cut_word")
        if idx is not None:
            if "cut_s" in s or type(idx) is not int or not 0 <= idx < len(words):
                raise ValueError(f"{sid}: specify one valid cut_word or cut_s")
            t = words[idx]["start"] + number(s.get("offset_s", 0), f"{sid} offset_s")
        elif "cut_s" in s:
            if "offset_s" in s:
                raise ValueError(f"{sid}: offset_s only applies to cut_word")
            t = number(s["cut_s"], f"{sid} cut_s")
            # Snap unanchored cut_s to nearest >=0.25s spoken pause within +-0.45s so cuts avoid mid-word chops
            pauses = timings.get("pauses", [])
            if pauses and i > 0:
                nearest = min(pauses, key=lambda p: abs(((p["start"] + p["end"]) * 0.5) - t))
                mid_p = (nearest["start"] + nearest["end"]) * 0.5
                if abs(mid_p - t) <= 0.45:
                    t = mid_p
        elif i == 0:
            t = 0
        else:
            raise ValueError(f"{sid}: supply cut_word with optional offset_s, or an explicit cut_s")
        if t < 0:
            raise ValueError(f"{sid}: negative cut time")
        cuts.append(frame(t, fps))
    cuts.append(frame(voice_length, fps))
    shots = []
    for i, src in enumerate(plan):
        a, b = cuts[i] / fps, cuts[i + 1] / fps
        s = dict(src, start_s=a, end_s=b, duration_s=b - a, fps=fps,
                 spoken_text=spoken(words, a, b))
        t = anchor_time(s, words)
        if t is not None:
            s["reveal_s"] = max(0.0, t - a)
        shots.append(s)
    result = edit(shots, fps)
    check_anchors(result, timings)
    return shots


def inputs(proj, plan, timings, voice, shots, fps):
    """Only timing choices are editable in the plan. Add production paths to that same plan."""
    return {"plan": digest(plan), "timings": digest(timings), "narration": file_hash(voice),
            "shots": digest(shots), "fps": fps,
            "script": file_hash(proj / "script.md") if (proj / "script.md").is_file() else None}


def lock(proj: Path, fps=DEFAULT_FPS, words_only=False):
    voice = proj / "voice/narration.wav"
    timing = read_json(proj / "voice/timings.json")
    if timing.get("voice_sha256") and timing["voice_sha256"] != file_hash(voice):
        raise ValueError("This narration changed after transcription. Realign it")
    seconds = duration(voice)
    check_voice(timing, seconds, fps)
    with (proj / "voice/words.tsv").open("w", encoding="utf-8", newline="") as fp:
        rows = csv.writer(fp, delimiter="\t")
        rows.writerow(["index", "start_s", "end_s", "word"])
        for i, w in enumerate(timing["words"]):
            rows.writerow([i, w["start"], w["end"], w["word"]])
    if words_only:
        return
    plan = read_json(proj / "plan.json")
    shots = conform(plan, timing, seconds, fps)
    write_json(proj / "shots.json", shots)
    write_json(proj / "build/cut-lock.json", inputs(proj, plan, timing, voice, shots, fps))


def verify_lock(proj: Path, shots, fps):
    voice = proj / "voice/narration.wav"
    plan = read_json(proj / "plan.json")
    timings = read_json(proj / "voice/timings.json")
    rec = read_json(proj / "build/cut-lock.json")
    expected = inputs(proj, plan, timings, voice, shots, fps)
    changed = [key for key, val in expected.items() if rec.get(key) != val]
    if changed:
        raise ValueError(f"Stale cut ({', '.join(changed)}). Check the voice, then run lock_timeline.py")
    if timings.get("voice_sha256") and timings["voice_sha256"] != rec["narration"]:
        raise ValueError("Realign the new voice before locking")
    check_voice(timings, duration(voice), fps)
    check_anchors(edit(shots, fps), timings)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project-dir", type=Path, default=Path("."))
    ap.add_argument("--fps", type=int, default=DEFAULT_FPS)
    ap.add_argument("--words-only", action="store_true", help="Only export indexed voice/words.tsv")
    args = ap.parse_args()
    try:
        lock(args.project_dir.resolve(), args.fps, args.words_only)
    except (ValueError, OSError, KeyError) as e:
        ap.error(str(e))
    print("Indexed voice/words.tsv" if args.words_only else "Locked shots.json to voice/narration.wav")
