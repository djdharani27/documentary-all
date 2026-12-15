"""Mix voiceover, multi-cue or sparse music, and high-density foley SFX (6-13/min).
Usage:
  python mix_audio.py --voice voice/narration.wav --out audio/master_mix.wav [--music-cues audio/music_cues.json] [--music audio/bgm.mp3] [--sfx-json audio/sfx_cues.json]
"""
import argparse
import json
import subprocess
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--music", default=None, help="Single licensed/CC0 music bed fallback")
    ap.add_argument("--music-cues", default=None, help="JSON list of {path, start_s, end_s, gain_db, fade_in_s, fade_out_s}")
    ap.add_argument("--music-db", type=float, default=-19.0)
    ap.add_argument("--sfx-json", default=None, help="JSON list of {time_s, path, gain_db}")
    args = ap.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    probe = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", args.voice],
        text=True,
    ).strip()
    dur = float(probe)

    inputs = ["-i", args.voice]
    filters = ["[0:a]aresample=48000,aformat=channel_layouts=stereo[vo]"]
    bed_inputs = []

    if args.music_cues and Path(args.music_cues).is_file():
        cues = json.loads(Path(args.music_cues).read_text(encoding="utf-8"))
        cue_labels = []
        for i, c in enumerate(cues):
            c_path = Path(c["path"])
            if not c_path.is_file():
                continue
            inputs += ["-stream_loop", "-1", "-i", str(c_path)]
            idx = sum(1 for tok in inputs if tok == "-i") - 1
            st = max(0.0, float(c.get("start_s", 0.0)))
            en = min(dur, float(c.get("end_s", dur)))
            span = max(0.1, en - st)
            gain = float(c.get("gain_db", args.music_db))
            fi = float(c.get("fade_in_s", 1.0))
            fo = float(c.get("fade_out_s", 1.5))
            delay_ms = int(round(st * 1000))
            filters.append(
                f"[{idx}:a]atrim=0:{span:.3f},aresample=48000,aformat=channel_layouts=stereo,"
                f"volume={gain}dB,afade=t=in:st=0:d={fi:.2f},afade=t=out:st={max(0.0, span - fo):.3f}:d={fo:.2f},"
                f"adelay={delay_ms}|{delay_ms}[mc{i}]"
            )
            cue_labels.append(f"[mc{i}]")
        if cue_labels:
            if len(cue_labels) > 1:
                filters.append(f"{''.join(cue_labels)}amix=inputs={len(cue_labels)}:duration=longest:normalize=0[m_raw]")
            else:
                filters.append(f"{cue_labels[0]}anull[m_raw]")
            filters.append("[m_raw][vo]sidechaincompress=threshold=0.02:ratio=4:attack=40:release=450[m_duck]")
            bed_inputs.append("[m_duck]")
    elif args.music and Path(args.music).is_file():
        inputs += ["-stream_loop", "-1", "-i", args.music]
        m_idx = sum(1 for tok in inputs if tok == "-i") - 1
        fade_out = max(0.0, dur - 2.5)
        filters.append(
            f"[{m_idx}:a]atrim=0:{dur:.3f},aresample=48000,aformat=channel_layouts=stereo,"
            f"volume={args.music_db}dB,afade=t=in:st=2.5:d=1.2,afade=t=out:st={fade_out:.3f}:d=2.5[m_raw]"
        )
        filters.append("[m_raw][vo]sidechaincompress=threshold=0.02:ratio=4:attack=40:release=450[m_duck]")
        bed_inputs.append("[m_duck]")

    if args.sfx_json and Path(args.sfx_json).is_file():
        events = json.loads(Path(args.sfx_json).read_text(encoding="utf-8"))
        for i, ev in enumerate(events):
            sfx_path = Path(ev["path"])
            if not sfx_path.is_file():
                continue
            inputs += ["-i", str(sfx_path)]
            idx = sum(1 for tok in inputs if tok == "-i") - 1
            delay_ms = max(0, int(round(float(ev["time_s"]) * 1000)))
            gain = float(ev.get("gain_db", -10.0))
            filters.append(
                f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"volume={gain}dB,adelay={delay_ms}|{delay_ms}[sfx{i}]"
            )
            bed_inputs.append(f"[sfx{i}]")

    all_mix = ["[vo]"] + bed_inputs
    if len(all_mix) > 1:
        filters.append(
            f"{''.join(all_mix)}amix=inputs={len(all_mix)}:duration=first:normalize=0,"
            "loudnorm=I=-15:TP=-1.5:LRA=11[outa]"
        )
    else:
        filters.append("[vo]loudnorm=I=-15:TP=-1.5:LRA=11[outa]")

    subprocess.run(
        ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[outa]", "-c:a", "pcm_s16le", str(out)],
        check=True,
    )
    print(f"Mixed audio -> {out} ({dur:.2f}s)")


if __name__ == "__main__":
    main()
