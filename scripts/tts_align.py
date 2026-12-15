"""Synthesize narration (Colab Qwen3-TTS primary, Colab F5-TTS / edge-tts fallback) and align with faster_whisper.
Usage:
  python tts_align.py --script script.txt --out-dir voice/ --engine colab-qwen3
  python tts_align.py --script script.txt --out-dir voice/ --engine colab-f5 --ref-audio C:/Users/gearz/OneDrive/Desktop/video/narrator_9s.mp3
  python tts_align.py --script script.txt --out-dir voice/ --engine edge-tts
  python tts_align.py --audio existing.wav --out-dir voice/
"""
import argparse
import asyncio
import json
import re
import shlex
import subprocess
from pathlib import Path

DEFAULT_REF_AUDIO = r"C:\Users\gearz\OneDrive\Desktop\video\narrator_9s.mp3"
DEFAULT_QWEN_ANCHOR = str(Path(__file__).resolve().parents[1] / "assets" / "qwen3_promptB_anchor.wav")
DEFAULT_QWEN_ANCHOR_TEXT = (
    "Imagine, for a moment, that you own a company worth a hundred billion dollars. "
    "You've got millions of customers. Your competitors are struggling. "
    "And you've just recorded the most profitable year in your company's history. "
    "Sounds like a fairly good position to be in, doesn't it?"
)
DEFAULT_QWEN_INSTRUCT = (
    "A charismatic male documentary narrator in his early thirties with a distinctly authentic General Australian accent, "
    "warm slightly textured baritone, natural non-rhotic pronunciation, Australian vowel shifts and relaxed connected speech. "
    "An exceptionally engaging investigative storyteller with quiet confidence, intellectual curiosity, subtle dry wit and understated suspense. "
    "Speak as though sharing a fascinating discovery with an intelligent friend. "
    "Use dynamic conversational pacing around 160 words per minute, varied pitch, natural breathing, selective emphasis and purposeful micro-pauses. "
    "Accelerate through background information, slow down before revelations, express subtle disbelief at contradictions and let important facts land with calm authority. "
    "Every thought should naturally invite the next. Maintain emotional restraint, genuine curiosity and an intimate human presence throughout. "
    "Never sound like a salesman, advertisement, motivational speaker, dramatic movie trailer or scripted newsreader. No sugary enthusiasm, forced excitement or repetitive AI cadence."
)


def clean_caption_text(text: str) -> str:
    """Normalize unspaced em-dashes so VTT/libass never wraps mid-word."""
    text = re.sub(r"(\S)—(\S)", r"\1, \2", text)
    text = text.replace("—", " - ")
    return re.sub(r"\s+", " ", text).strip()


def fmt_vtt(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, rem = divmod(ms, 3600000)
    m, rem = divmod(rem, 60000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def transcribe_ref_audio(ref_audio: Path, model_size: str = "base") -> str:
    """Auto-transcribe reference audio via faster_whisper when --ref-text is omitted."""
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    audio_np = load_audio_16k_mono(ref_audio)
    segments, _ = model.transcribe(audio_np, language="en")
    return " ".join(seg.text.strip() for seg in segments).strip()


def stitch_wavs_with_pauses(wav_paths: list[Path], pause_ms: int, tmp_dir: Path, out_wav: Path) -> None:
    silence_wav = tmp_dir / "silence.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
            "-t", f"{pause_ms / 1000.0:.3f}", str(silence_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    norm_parts = []
    for idx, src in enumerate(wav_paths):
        norm = tmp_dir / f"norm_{idx:03d}.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(src), "-ar", "24000", "-ac", "1", str(norm)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        norm_parts.append(norm)
        if idx < len(wav_paths) - 1:
            norm_parts.append(silence_wav)

    list_file = tmp_dir / "concat.txt"
    list_file.write_text(
        "\n".join(f"file '{p.resolve().as_posix()}'" for p in norm_parts),
        encoding="utf-8",
    )
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c", "copy", str(out_wav)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def synth_colab_qwen3(
    paragraphs: list[str],
    instruct: str,
    pause_ms: int,
    tmp_dir: Path,
    out_wav: Path,
    session: str = "tts",
    seed: int = 42,
    anchor_wav: Path | None = None,
    anchor_text: str | None = None,
) -> None:
    """Synthesize consistent narration on Colab T4 using Qwen3-TTS-12Hz-1.7B-Base voice cloning from a locked Prompt B anchor."""
    tmp_dir.mkdir(parents=True, exist_ok=True)
    use_anchor = anchor_wav and anchor_wav.is_file()
    runner_py = tmp_dir / "run_qwen3_chunks.py"
    if use_anchor:
        runner_src = "\n".join([
            "import soundfile as sf, torch",
            "from qwen_tts import Qwen3TTSModel",
            f"ref_text = {json.dumps(anchor_text or DEFAULT_QWEN_ANCHOR_TEXT)}",
            f"paragraphs = {json.dumps(paragraphs)}",
            "model = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base', device_map='cuda:0', dtype=torch.float16, attn_implementation='sdpa')",
            "prompt = model.create_voice_clone_prompt(ref_audio='/content/anchor.wav', ref_text=ref_text, x_vector_only_mode=False)",
            "for b in range(0, len(paragraphs), 4):",
            "    batch = paragraphs[b:b+4]",
            f"    torch.manual_seed({seed})",
            "    wavs, sr = model.generate_voice_clone(text=batch, language=['English']*len(batch), voice_clone_prompt=prompt)",
            "    for j, w in enumerate(wavs):",
            "        sf.write(f'/content/q3_{b+j:03d}.wav', w, sr)",
        ])
    else:
        runner_src = "\n".join([
            "import soundfile as sf, torch",
            "from qwen_tts import Qwen3TTSModel",
            f"instruct = {json.dumps(instruct)}",
            f"paragraphs = {json.dumps(paragraphs)}",
            "vd = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign', device_map='cuda:0', dtype=torch.float16, attn_implementation='sdpa')",
            f"torch.manual_seed({seed})",
            "aw, asr = vd.generate_voice_design(text=paragraphs[0], language='English', instruct=instruct)",
            "sf.write('/content/q3_000.wav', aw[0], asr)",
            "del vd; torch.cuda.empty_cache()",
            "if len(paragraphs) > 1:",
            "    base = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base', device_map='cuda:0', dtype=torch.float16, attn_implementation='sdpa')",
            "    prompt = base.create_voice_clone_prompt(ref_audio='/content/q3_000.wav', ref_text=paragraphs[0], x_vector_only_mode=False)",
            "    for b in range(1, len(paragraphs), 4):",
            "        batch = paragraphs[b:b+4]",
            "        wavs, sr = base.generate_voice_clone(text=batch, language=['English']*len(batch), voice_clone_prompt=prompt)",
            "        for j, w in enumerate(wavs):",
            "            sf.write(f'/content/q3_{b+j:03d}.wav', w, sr)",
        ])
    runner_py.write_text(runner_src, encoding="utf-8")

    subprocess.run(["colab", "new", "-s", session, "--gpu", "T4"], check=True)
    try:
        subprocess.run(["colab", "install", "-s", session, "qwen-tts", "soundfile"], check=True)
        if use_anchor:
            subprocess.run(["colab", "upload", "-s", session, str(anchor_wav), "/content/anchor.wav"], check=True)
        subprocess.run(["colab", "exec", "-s", session, "--timeout", "0", "-f", str(runner_py)], check=True)
        chunk_wavs: list[Path] = []
        for idx in range(len(paragraphs)):
            local_wav = tmp_dir / f"q3_{idx:03d}.wav"
            subprocess.run(
                ["colab", "download", "-s", session, f"/content/q3_{idx:03d}.wav", str(local_wav)],
                check=True,
            )
            chunk_wavs.append(local_wav)
        stitch_wavs_with_pauses(chunk_wavs, pause_ms, tmp_dir, out_wav)
    finally:
        subprocess.run(["colab", "stop", "-s", session], check=False)


def synth_colab_f5(
    paragraphs: list[str],
    ref_audio: Path,
    ref_text: str,
    pause_ms: int,
    tmp_dir: Path,
    out_wav: Path,
    session: str = "tts",
) -> None:
    """Clone voice on a free Colab T4 GPU using F5-TTS, chunked by paragraph, then stop VM."""
    tmp_dir.mkdir(parents=True, exist_ok=True)
    remote_ref = f"/content/{ref_audio.name}"
    runner_py = tmp_dir / "run_f5_chunks.py"
    runner_src = "\n".join([
        "import json, subprocess",
        f"ref_audio = {json.dumps(remote_ref)}",
        f"ref_text = {json.dumps(ref_text)}",
        f"paragraphs = {json.dumps(paragraphs)}",
        "for idx, para in enumerate(paragraphs):",
        "    subprocess.run([",
        "        'f5-tts_infer-cli', '--model', 'F5TTS_v1_Base',",
        "        '--ref_audio', ref_audio, '--ref_text', ref_text,",
        "        '--gen_text', para, '--output_dir', f'/content/out_{idx:03d}',",
        "    ], check=True)",
    ])
    runner_py.write_text(runner_src, encoding="utf-8")

    subprocess.run(["colab", "new", "-s", session, "--gpu", "T4"], check=True)
    try:
        subprocess.run(["colab", "install", "-s", session, "f5-tts"], check=True)
        subprocess.run(["colab", "upload", "-s", session, str(ref_audio), remote_ref], check=True)
        subprocess.run(["colab", "exec", "-s", session, "--timeout", "0", "-f", str(runner_py)], check=True)
        chunk_wavs: list[Path] = []
        for idx in range(len(paragraphs)):
            local_wav = tmp_dir / f"f5_{idx:03d}.wav"
            subprocess.run(
                ["colab", "download", "-s", session, f"/content/out_{idx:03d}/infer_cli_basic.wav", str(local_wav)],
                check=True,
            )
            chunk_wavs.append(local_wav)
        stitch_wavs_with_pauses(chunk_wavs, pause_ms, tmp_dir, out_wav)
    finally:
        subprocess.run(["colab", "stop", "-s", session], check=False)


async def synth_edge_tts(paragraphs: list[str], voice: str, rate: str, pause_ms: int, tmp_dir: Path, out_wav: Path):
    import edge_tts

    tmp_dir.mkdir(parents=True, exist_ok=True)
    wav_paths = []
    for idx, para in enumerate(paragraphs):
        mp3_path = tmp_dir / f"p_{idx:03d}.mp3"
        comm = edge_tts.Communicate(para, voice=voice, rate=rate)
        await comm.save(str(mp3_path))
        wav_paths.append(mp3_path)
    stitch_wavs_with_pauses(wav_paths, pause_ms, tmp_dir, out_wav)


def load_audio_16k_mono(audio_path: Path):
    import numpy as np
    pcm = subprocess.check_output(
        ["ffmpeg", "-y", "-i", str(audio_path), "-f", "f32le", "-acodec", "pcm_f32le", "-ac", "1", "-ar", "16000", "-"],
        stderr=subprocess.DEVNULL,
    )
    return np.frombuffer(pcm, dtype=np.float32).copy()


def align_audio(wav_path: Path, out_dir: Path, model_size: str = "base"):
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    audio_np = load_audio_16k_mono(wav_path)
    segments, info = model.transcribe(audio_np, word_timestamps=True, language="en")
    words, cues = [], []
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
        vtt_lines.extend([str(idx), f"{fmt_vtt(c['start'])} --> {fmt_vtt(c['end'])}", c["text"], ""])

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
    ap.add_argument("--engine", choices=("colab-qwen3", "colab-f5", "edge-tts"), default="colab-qwen3")
    ap.add_argument("--instruct", default=DEFAULT_QWEN_INSTRUCT, help="VoiceDesign prompt for colab-qwen3")
    ap.add_argument("--anchor-wav", default=DEFAULT_QWEN_ANCHOR, help="Locked Prompt B anchor WAV for Qwen3-TTS-Base cloning")
    ap.add_argument("--anchor-text", default=DEFAULT_QWEN_ANCHOR_TEXT)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--ref-audio", default=DEFAULT_REF_AUDIO)
    ap.add_argument("--ref-text", default=None, help="Exact transcript of --ref-audio (auto-transcribed if omitted)")
    ap.add_argument("--colab-session", default="tts")
    ap.add_argument("--voice", default="en-US-AndrewMultilingualNeural")
    ap.add_argument("--rate", default="+0%")
    ap.add_argument("--pause-ms", type=int, default=500)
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
        if args.engine == "colab-qwen3":
            aw = Path(args.anchor_wav) if args.anchor_wav else None
            synth_colab_qwen3(paragraphs, args.instruct, args.pause_ms, out_dir / "_tmp", out_wav, args.colab_session, args.seed, aw, args.anchor_text)
        elif args.engine == "colab-f5":
            ref_path = Path(args.ref_audio)
            if not ref_path.is_file():
                raise FileNotFoundError(f"Reference audio not found for colab-f5: {ref_path}")
            ref_txt = args.ref_text or transcribe_ref_audio(ref_path, args.whisper_model)
            synth_colab_f5(paragraphs, ref_path, ref_txt, args.pause_ms, out_dir / "_tmp", out_wav, args.colab_session)
        else:
            asyncio.run(synth_edge_tts(paragraphs, args.voice, args.rate, args.pause_ms, out_dir / "_tmp", out_wav))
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
