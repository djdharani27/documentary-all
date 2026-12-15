"""Draft timed captions and validate an edited sidecar against the real speech clock."""
from __future__ import annotations

import argparse
import difflib
from pathlib import Path
import re
import textwrap

from timeline import read_json, stamp, write_json

TIMECODE = re.compile(r"(?:(\d{2,}):)?([0-5]\d):([0-5]\d)\.(\d{3})")


def seconds(text: str):
    found = TIMECODE.fullmatch(text.strip())
    if not found:
        raise ValueError(f"Bad WebVTT time {text!r}")
    h, m, s, ms = (int(x or 0) for x in found.groups())
    return h * 3600 + m * 60 + s + ms / 1000


def parse_vtt(text: str):
    chunks = re.split(r"\n[ \t]*\n+", text.replace("\r", "").strip().lstrip("\ufeff"))
    if not chunks or chunks[0].strip() != "WEBVTT":
        raise ValueError("Expected a WEBVTT header and a blank line")
    cues = []
    for i, chunk in enumerate(chunks[1:], 1):
        lines = chunk.strip().split("\n")
        if lines[0].startswith(("NOTE ", "STYLE", "REGION")):
            continue
        if "-->" not in lines[0]:
            lines.pop(0)
        if len(lines) < 2 or lines[0].count("-->") != 1:
            raise ValueError(f"Malformed cue {i}")
        left, right = lines[0].split("-->")
        a = seconds(left)
        b = seconds(right.split()[0] if right.split() else "")
        body = "\n".join(lines[1:]).strip()
        if b <= a or (cues and a < cues[-1]["end"]) or not body:
            raise ValueError(f"Overlapping, empty or reversed cue {i}")
        cues.append({"start": a, "end": b, "text": body})
    if not cues:
        raise ValueError("No readable captions")
    return cues


def validate_captions(text: str, seconds_total: float, words: list, fps: int):
    cues = parse_vtt(text)
    if cues[-1]["end"] > seconds_total + 1 / fps:
        raise ValueError("Captions extend past the encoded program")
    if words:
        if cues[0]["start"] > words[0]["start"] + .25 or cues[-1]["end"] < words[-1]["end"] - .25:
            raise ValueError("Captions omit the first or last spoken phrase")
        i = 0
        for w in words:
            mid = (w["start"] + w["end"]) / 2
            while i < len(cues) and cues[i]["end"] + .2 < mid:
                i += 1
            if i >= len(cues) or cues[i]["start"] > mid + .2:
                raise ValueError(f"Missing caption coverage near {stamp(mid)}")
    warnings = []
    for i, c in enumerate(cues, 1):
        lines = c["text"].splitlines()
        if len(lines) > 2 or max(map(len, lines)) > 42 or len(c["text"]) / (c["end"] - c["start"]) > 21:
            warnings.append(i)
    return warnings


def join_words(parts):
    text = " ".join(parts)
    text = re.sub(r"\s+([.,?!%:;’'\-])", r"\1", text)
    return re.sub(r"(?<=\d[.,]) (?=\d)|(?<=-) (?=\w)", "", text)


def draft(words, duration):
    if not words:
        raise ValueError("Transcription returned no words")
    blocks, group = [], []

    def flush():
        if not group:
            return
        wrapped = textwrap.wrap(join_words([w["word"] for w in group]), 40,
                                break_on_hyphens=False, break_long_words=False)
        blocks.append({"start": group[0]["start"], "end": group[-1]["end"],
                       "text": "\n".join(wrapped)})
        group.clear()

    for w in words:
        if group:
            span = w["end"] - group[0]["start"]
            last = group[-1]
            parts = [x["word"] for x in group] + [w["word"]]
            if (span > 5.8 or w["start"] - last["end"] >= .5
                    or len(textwrap.wrap(join_words(parts), 40)) > 2
                    or (span > 2 and last["word"].endswith((".", "!", "?", ",")))):
                flush()
        group.append(w)
    flush()
    lines = ["WEBVTT", ""]
    for i, c in enumerate(blocks):
        stop = blocks[i + 1]["start"] if i + 1 < len(blocks) else duration
        end = min(stop, max(c["start"] + 1, c["end"] + .12))
        if end <= c["start"]:
            raise ValueError("Caption has zero duration. Check the word boundaries")
        lines += [str(i + 1), f"{stamp(c['start'])} --> {stamp(end)}", c["text"], ""]
    return "\n".join(lines)


def differences(script, words):
    """Expose likely misreads. A transcription mismatch is evidence to listen, not a correction."""
    target = re.findall(r"[\w'’]+", script.casefold())
    heard, indexes = [], []
    for i, word in enumerate(words):
        for token in re.findall(r"[\w'’]+", word["word"].casefold()):
            heard.append(token)
            indexes.append(i)
    matcher = difflib.SequenceMatcher(a=target, b=heard, autojunk=False)
    return [{"at_s": words[indexes[min(j, len(indexes) - 1)]]["start"] if indexes else 0,
             "script": " ".join(target[a:b]), "recognized": " ".join(heard[j:k])}
            for op, a, b, j, k in matcher.get_opcodes() if op != "equal"]


def _ass_time(sec: float) -> str:
    cs = int(round(max(0.0, sec) * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def highlight_keywords_ass(text: str) -> str:
    """Highlight numbers, percentages, currencies, and acronyms in amber (#F4D03F -> BGR &H003FD0F4&) for ASS."""
    def _repl(m):
        return r"{\c&H003FD0F4&}" + m.group(0) + r"{\c&H00FFFFFF&}"
    return re.sub(r"(?:[$₹€£]?\d+(?:[.,]\d+)?%?|\b[A-Z]{2,6}\b)", _repl, text).replace("\n", r"\N")


def draft_ass(words, duration: float) -> str:
    """Generate styled 1080p ASS captions with safe margins (MarginV=60 -> y<=1020px) and keyword highlighting."""
    vtt_text = draft(words, duration)
    cues = parse_vtt(vtt_text)
    header = "\n".join([
        "[Script Info]",
        "ScriptType: v4.00+",
        "PlayResX: 1920",
        "PlayResY: 1080",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Default,Inter,50,&H00FFFFFF,&H003FD0F4,&H0012171E,&H9612171E,-1,0,0,0,100,100,0,0,1,3,1,2,120,120,64,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ])
    lines = [header]
    for c in cues:
        lines.append(f"Dialogue: 0,{_ass_time(c['start'])},{_ass_time(c['end'])},Default,,0,0,0,,{highlight_keywords_ass(c['text'])}")
    return "\n".join(lines) + "\n"


def generate(folder: Path, script: Path | None = None):
    data = read_json(folder / "timings.json")
    words = data["words"]
    (folder / "draft.vtt").write_text(draft(words, data["duration"]), encoding="utf-8")
    (folder / "draft.ass").write_text(draft_ass(words, data["duration"]), encoding="utf-8")
    if script is not None:
        raw_script = script.read_text(encoding="utf-8-sig")
        clean_script = re.sub(r"\[(?:VISUAL|LOOP|PAUSE):[^\]]*\]", "", raw_script, flags=re.I)
        write_json(folder / "check-words.json", differences(clean_script, words))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project-dir", type=Path, default=Path("."))
    args = ap.parse_args()
    generate(args.project_dir / "voice", args.project_dir / "script.md")
    print("Check voice/draft.vtt and voice/check-words.json against playback, then save voice/narration.vtt")
