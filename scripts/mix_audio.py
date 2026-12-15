"""Mix dialogue, intentional location sound, score and effects on the locked clock."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from timeline import (AUDIO_RATE, DEFAULT_FPS, digest, duration, edit, file_hash, local,
                      matching_length, number, read_json, write_json)

FF = ["ffmpeg", "-v", "error", "-nostdin", "-y"]
FORMAT = f"aresample={AUDIO_RATE},aformat=sample_fmts=fltp:channel_layouts=stereo"


def load_events(root, cut, music, fx):
    """Use absolute program time for beds and shot-relative time for spot effects."""
    starts = {s["shot_id"]: s["start_s"] for s in cut}
    events = []
    for kind, rows in (("music", music), ("fx", fx)):
        if not isinstance(rows, list):
            raise ValueError(f"{kind} cue list must be a JSON array")
        for i, item in enumerate(rows):
            name = f"{kind} cue {i + 1}"
            if not isinstance(item, dict):
                raise ValueError(f"{name} must be an object")
            if kind == "music" and ("start_s" not in item or "end_s" not in item):
                raise ValueError(f"{name} needs start_s and end_s")
            if "shot_id" in item:
                if (kind != "fx" or item["shot_id"] not in starts or
                        "time_s" in item or "start_s" in item):
                    raise ValueError(f"{name} needs a known shot_id and offset_s only")
                start = starts[item["shot_id"]] + number(item.get("offset_s", 0), name)
            else:
                if "offset_s" in item:
                    raise ValueError(f"{name}: use offset_s with a shot_id")
                start = number(item.get("time_s" if kind == "fx" else "start_s"), name)
            events.append(dict(item, kind=kind, name=name, start_s=start))
    for s in cut:
        if s["medium"] != "broll" or not s.get("preserve_audio", False):
            continue
        events.append({"name": f"{s['shot_id']} ambience", "kind": "ambience",
                       "path": s["media_path"], "start_s": s["start_s"], "end_s": s["end_s"],
                       "trim_start_s": s.get("trim_start_s", 0), "gain_db": s.get("ambient_db", -22),
                       "fade_in_s": .04, "fade_out_s": .06})
    return events


def arrange(root, voice, seconds, events):
    """One decoder per file, one explicit split per use and an independent sidechain key."""
    inputs = ["-i", str(voice)]
    total = round(seconds * AUDIO_RATE)
    groups = defaultdict(list)
    for n, ev in enumerate(events):
        path = local(root, ev.get("path"))
        groups[path].append((n, ev))
    use_bed = any(ev["kind"] == "music" for ev in events)
    filters = [f"[0:a:0]{FORMAT},asetpts=PTS-STARTPTS" +
               (",asplit=2[voice][key]" if use_bed else "[voice]")]
    music, others = [], []
    receipt = []
    for idx, (path, uses) in enumerate(groups.items(), 1):
        inputs += ["-i", str(path)]
        length = duration(path)
        split = "".join(f"[src{n}]" for n, ev in uses)
        filters.append(f"[{idx}:a:0]{FORMAT},asetpts=PTS-STARTPTS,asplit={len(uses)}{split}")
        for n, ev in uses:
            name = ev["name"]
            start = ev["start_s"]
            trim = number(ev.get("trim_start_s", 0), name)
            if not 0 <= trim < length or not 0 <= start < seconds:
                raise ValueError(f"{name}: cue or source trim outside available media")
            end = number(ev.get("end_s", start + length - trim), name)
            if end <= start or end > seconds + .001:
                raise ValueError(f"{name}: end_s {end:.3f} falls outside the mix. Trim or move it")
            end = min(end, seconds)
            span = end - start
            loop = ev.get("loop", False)
            if span > length - trim + .002 and not loop:
                raise ValueError(f"{name}: source too short. Select a longer region or an intentional loop")
            if loop and (trim or ev["kind"] != "music"):
                raise ValueError(f"{name}: loop only a prepared music file from its start")
            gain = number(ev.get("gain_db", -19 if ev["kind"] == "music" else -12), name)
            fi = number(ev.get("fade_in_s", min(.7, span / 4) if ev["kind"] == "music" else 0), name)
            fo = number(ev.get("fade_out_s", min(1.2, span / 3) if ev["kind"] == "music" else 0), name)
            if min(fi, fo) < 0 or fi + fo > span + .0001:
                raise ValueError(f"{name}: fades exceed the cue")
            chain = []
            if loop:
                chain.append(f"aloop=loop=-1:size={round(length*AUDIO_RATE)}")
            chain += [f"atrim=start={trim:.8f}:duration={span:.8f}", "asetpts=PTS-STARTPTS",
                      f"volume={gain:.3f}dB"]
            if fi:
                chain.append(f"afade=t=in:st=0:d={fi:.6f}")
            if fo:
                chain.append(f"afade=t=out:st={max(0,span-fo):.6f}:d={fo:.6f}")
            chain.append(f"adelay={round(start*AUDIO_RATE)}S:all=1")
            filters.append(f"[src{n}]" + ",".join(chain) + f"[snd{n}]")
            (music if ev["kind"] == "music" else others).append(f"[snd{n}]")
            receipt.append(dict(ev, end_s=end, gain_db=gain, fade_in_s=fi, fade_out_s=fo))
    if use_bed:
        filters.append("".join(music) + f"amix=inputs={len(music)}:normalize=0:duration=longest,"
                       f"apad=whole_len={total},atrim=end_sample={total}[score]")
        filters.append("[score][key]sidechaincompress=threshold=0.035:ratio=3:attack=35:release=350[duck]")
        others.insert(0, "[duck]")
    filters.append("[voice]" + "".join(others)
                   + f"amix=inputs={1+len(others)}:duration=first:normalize=0,atrim=end_sample={total}[sum]")
    return inputs, ";\n".join(filters), sorted(receipt, key=lambda c: c["start_s"]), groups

def master(premix, output, seconds):
    """Measure the combined mix before normalizing, reserving space for AAC overshoot."""
    target = "loudnorm=I=-15:LRA=11:TP=-2.2"
    stats = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(premix),
                            "-af", target + ":print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True, errors="replace", check=True).stderr
    report = json.loads(stats[stats.rfind("{"):stats.rfind("}")+1])
    params = {"measured_I": "input_i", "measured_TP": "input_tp", "measured_LRA": "input_lra",
              "measured_thresh": "input_thresh", "offset": "target_offset"}
    if not all(math.isfinite(float(report[k])) for k in params.values()):
        raise ValueError("No measurable mix. Check the stems for silence")
    filt = target + ":linear=true" + "".join(f":{k}={report[v]}" for k, v in params.items())
    filt += f",aresample={AUDIO_RATE},atrim=end_sample={round(seconds*AUDIO_RATE)}"
    subprocess.run(FF + ["-i", str(premix), "-af", filt, "-ar", str(AUDIO_RATE),
                         "-ac", "2", "-c:a", "pcm_s24le", str(output)], check=True)
    if abs(duration(output) - seconds) > .001:
        raise ValueError("Mastering changed the duration")


def mix(root, voice, output, shots, music, fx, fps=DEFAULT_FPS):
    cut = edit(shots, fps) if shots else []
    seconds = duration(voice)
    if cut:
        matching_length(cut, seconds, "voice")
    if voice.resolve() == output.resolve():
        raise ValueError("Keep the narration separate from the mixed master")
    events = load_events(root, cut, music, fx)
    inputs, graph, receipt, files = arrange(root, voice, seconds, events)
    if output.resolve() in files:
        raise ValueError("Master would overwrite a source file")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="mix-", dir=output.parent) as work:
        script = Path(work) / "graph.ffgraph"
        script.write_text(graph, encoding="utf-8")
        raw = Path(work) / "premix.wav"
        tmp = Path(work) / "master.wav"
        subprocess.run(FF + inputs + ["-/filter_complex", str(script), "-map", "[sum]",
                                      "-ar", str(AUDIO_RATE), "-ac", "2", "-c:a", "pcm_f32le", str(raw)],
                       check=True)
        master(raw, tmp, seconds)
        tmp.replace(output)
    record = {"narration": file_hash(voice), "master": file_hash(output), "shots": digest(shots),
              "music": digest(music), "fx": digest(fx), "seconds": seconds,
              "files": {f.relative_to(root.resolve()).as_posix(): file_hash(f) for f in files},
              "events": receipt}
    write_json(output.with_suffix(".mix.json"), record)
    return record


def cue_files(root):
    return tuple(read_json(p) if p.is_file() else [] for p in
                 (root / "audio/music_cues.json", root / "audio/sfx_cues.json"))


def verify_mix(root, shots):
    path = root / "audio/master_mix.wav"
    music, fx = cue_files(root)
    rec = read_json(path.with_suffix(".mix.json"))
    actual = {"narration": file_hash(root / "voice/narration.wav"), "master": file_hash(path),
              "shots": digest(shots), "music": digest(music), "fx": digest(fx)}
    for name, value in actual.items():
        if rec.get(name) != value:
            raise ValueError(f"Stale audio mix ({name}). Rebuild the mix")
    for name, value in rec["files"].items():
        if file_hash(local(root, name)) != value:
            raise ValueError(f"Audio changed after mixing: {name}")
    return rec


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project-dir", type=Path, default=Path("."))
    ap.add_argument("--voice", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--shots", type=Path)
    ap.add_argument("--fps", type=int, default=DEFAULT_FPS)
    music_opts = ap.add_mutually_exclusive_group()
    music_opts.add_argument("--music-cues", type=Path)
    music_opts.add_argument("--music", type=Path)
    ap.add_argument("--music-db", type=float, default=-19.0)
    ap.add_argument("--sfx-json", type=Path)
    args = ap.parse_args()
    proj = args.project_dir.resolve()
    try:
        vo = args.voice or proj / "voice/narration.wav"
        dest = args.out or proj / "audio/master_mix.wav"
        plan = args.shots or proj / "shots.json"
        shots = read_json(plan) if args.shots or plan.is_file() else []
        music, fx = cue_files(proj)
        if args.music_cues:
            music = read_json(args.music_cues)
        elif args.music:
            music = [{"path": args.music.resolve().relative_to(proj).as_posix(),
                      "start_s": 0, "end_s": duration(vo), "gain_db": args.music_db}]
        if args.sfx_json:
            fx = read_json(args.sfx_json)
        rec = mix(proj, vo, dest, shots, music, fx, args.fps)
        print(f"Mixed {dest} ({rec['seconds']:.3f}s, {len(rec['events'])} events)")
    except (OSError, ValueError, KeyError) as exc:
        ap.error(str(exc))
