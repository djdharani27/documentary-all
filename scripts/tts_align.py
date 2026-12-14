"""Synthesize narration with edge-tts (with natural pause padding) and align words with faster_whisper.
Usage:
  python tts_align.py --script script.txt --out-dir voice/ [--voice en-US-AndrewMultilingualNeural] [--rate +0%] [--pause-ms 550]
  python tts_align.py --audio existing.wav --out-dir voice/   # align supplied human voiceover
"""
import argparse
import asyncio
import json
import re
import subprocess
from pathlib import Path


def clean_caption_text(text: str) -> str:
    # Normalize unspaced em-dashes so libass/VTT never wraps mid-word (e.g. grounde/d).
    text = re.sub(r"(\S)—(\S)", r"\1, \2", text)
    text = text.replace("—", " - ")
    return re.sub(r"\s+", " ", text).strip()


def fmt_vtt(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


async def synth_paragraphs(paragraphs, voice, rate, pause_ms, tmp_dir: Path, out_wav: Path):
    import edge_tts

    tmp_dir.mkdir(parents=True, exist_ok=True)
    silence_wav = tmp_dir / "silence.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
            "-t", f"{pause_ms / 1000.0:.3f}", str(silence_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    concat_parts = []
    for idx, para in enumerate(paragraphs):
        mp3_path = tmp_dir / f"p_{idx:03d}.mp3"
        wav_path = tmp_dir / f"p_{idx:03d}.wav"
        comm = edge_tts.Communicate(para, voice=voice, rate=rate)
        await comm.save(str(mp3_path))
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(mp3_path), "-ar", "24000", "-ac", "1", str(wav_path)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        concat_parts.append(wav_path)
        if idx < len(paragraphs) - 1:
            concat_parts.append(silence_wav)

    list_file = tmp_dir / "concat.txt"
    list_file.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in concat_parts),
        encoding="utf-8",
    )
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c", "copy", str(out_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def load_audio_16k_mono(wav_path: Path):
    import numpy as np
    pcm = subprocess.check_output(
        ["ffmpeg", "-y", "-i", str(wav_path), "-f", "f32le", "-acodec", "pcm_f32le", "-ac", "1", "-ar", "16000", "-"],
        stderr=subprocess.DEVNULL,
    )
    return np.frombuffer(pcm, dtype=np.float32).copy()


def align_audio(wav_path: Path, out_dir: Path, model_size: str = "base"):
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    audio_np = load_audio_16k_mono(wav_path)
    segments, info = model.transcribe(audio_np, word_timestamps=True, language="en")
    words = []
    cues = []
    for seg in segments:
        seg_text = clean_caption_text(seg.text)
        cues.append({"start": round(seg.start, 3), "end": round(seg.end, 3), "text": seg_text})
        for w in seg.words or []:
            words.append({"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})

    pauses = []
    for i in range(len(words) - 1):
        gap = words[i + 1]["start"] - words[i]["end"]
        if gap >= 0.25:
            pauses.append({
                "start": words[i]["end"],
                "end": words[i + 1]["start"],
                "duration": round(gap, 3),
                "after_word": words[i]["word"],
            })

    vtt_lines = ["WEBVTT", ""]
    for idx, c in enumerate(cues, 1):
        vtt_lines.append(f"{idx}")
        vtt_lines.append(f"{fmt_vtt(c['start'])} --> {fmt_vtt(c['end'])}")
        vtt_lines.append(c["text"])
        vtt_lines.append("")

    (out_dir / "narration.vtt").write_text("\n".join(vtt_lines), encoding="utf-8")
    (out_dir / "timings.json").write_text(
        json.dumps({"duration": round(info.duration, 3), "words": words, "pauses": pauses, "cues": cues}, indent=2),
        encoding="utf-8",
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", help="Plain narration text file (paragraphs separated by blank lines)")
    ap.add_argument("--audio", help="Optional existing voiceover audio file")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--voice", default="en-US-AndrewMultilingualNeural")
    ap.add_argument("--rate", default="+0%")
    ap.add_argument("--pause-ms", type=int, default=550)
    ap.add_argument("--whisper-model", default="base")
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_wav = out_dir / "narration.wav"
    out_mp3 = out_dir / "narration.mp3"

    if args.audio:
        if Path(args.audio).resolve() != out_wav.resolve():
            subprocess.run(
                ["ffmpeg", "-y", "-i", args.audio, "-ar", "24000", "-ac", "1", str(out_wav)],
                check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
    elif args.script:
        raw = Path(args.script).read_text(encoding="utf-8")
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", raw) if p.strip()]
        asyncio.run(synth_paragraphs(paragraphs, args.voice, args.rate, args.pause_ms, out_dir / "_tmp", out_wav))
    else:
        raise SystemExit("Provide either --script or --audio")

    subprocess.run(
        ["ffmpeg", "-y", "-i", str(out_wav), "-b:a", "192k", str(out_mp3)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    align_audio(out_wav, out_dir, args.whisper_model)
    print(f"Aligned narration written to {out_dir}")


if __name__ == "__main__":
    main()
