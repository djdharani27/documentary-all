"""Synthesize or ingest narration and estimate word timings with faster_whisper.
Usage:
  python tts_align.py --script script.txt --out-dir voice/ --engine colab-qwen3
  python tts_align.py --script script.txt --out-dir voice/ --engine colab-f5 --ref-audio approved.wav
  python tts_align.py --script script.txt --out-dir voice/ --engine kokoro
  python tts_align.py --script script.txt --out-dir voice/ --engine edge-tts
  python tts_align.py --audio existing.wav --out-dir voice/
"""
import argparse
import asyncio
import json
import re
import subprocess
from pathlib import Path

from captions import generate
from timeline import file_hash, read_json
import wave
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


def normalize_for_tts(text: str) -> str:
    """Normalize currency symbols, percentages, and dense numbers for natural TTS pronunciation."""
    text = re.sub(r"₹\s*([0-9,]+(?:\.[0-9]+)?)\s*(?:Cr|crore)\b", r"\1 crore rupees", text, flags=re.I)
    text = re.sub(r"₹\s*([0-9,]+(?:\.[0-9]+)?)", r"\1 rupees", text)
    text = re.sub(r"\$\s*([0-9,]+(?:\.[0-9]+)?)\s*B\b", r"\1 billion dollars", text)
    text = re.sub(r"\$\s*([0-9,]+(?:\.[0-9]+)?)\s*M\b", r"\1 million dollars", text)
    text = re.sub(r"([0-9]+(?:\.[0-9]+)?)\s*%", r"\1 per cent", text)
    return text


def strip_script_tags(raw: str, default_pause_ms: int = 500) -> tuple[list[str], list[int]]:
    """Strip [VISUAL: ...], [LOOP: ...], and [PAUSE: Xs] tags from script.md; return clean paragraphs and per-gap ms."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", raw) if b.strip()]
    paragraphs: list[str] = []
    gaps_ms: list[int] = []
    for block in blocks:
        pause_match = re.findall(r"\[PAUSE:\s*([0-9]+(?:\.[0-9]+)?)\s*s?\]", block, re.I)
        cleaned = re.sub(r"\[(?:VISUAL|LOOP|PAUSE):[^\]]*\]", "", block, flags=re.I)
        cleaned = normalize_for_tts(re.sub(r"\s+", " ", cleaned).strip())
        if cleaned:
            if paragraphs:
                gap = int(round(float(pause_match[-1]) * 1000)) if pause_match else default_pause_ms
                gaps_ms.append(gap)
            paragraphs.append(cleaned)
        elif pause_match and paragraphs and gaps_ms:
            gaps_ms[-1] = int(round(float(pause_match[-1]) * 1000))
    return paragraphs, gaps_ms


def transcribe_ref_audio(ref_audio: Path, model_size: str = "base") -> str:
    """Auto-transcribe reference audio via faster_whisper when --ref-text is omitted."""
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    audio_np = load_audio_16k_mono(ref_audio)
    segments, _ = model.transcribe(audio_np, language="en")
    return " ".join(seg.text.strip() for seg in segments).strip()


def stitch_wavs_with_pauses(wav_paths: list[Path], pause_ms: int | list, tmp_dir: Path, out_wav: Path) -> None:
    """Keep a single speaker across takes. Let the director vary the gaps at paragraph boundaries."""
    gaps = pause_ms if isinstance(pause_ms, list) else [pause_ms] * (len(wav_paths) - 1)
    if len(gaps) != len(wav_paths) - 1 or any(type(ms) is not int or ms < 0 for ms in gaps):
        raise ValueError("Give one non-negative integer gap in ms between each pair of paragraphs")
    with wave.open(str(out_wav), "wb") as output:
        output.setparams((1, 2, 24000, 0, "NONE", ""))
        for i, src in enumerate(wav_paths):
            data = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(src), "-ar", "24000",
                                            "-ac", "1", "-f", "s16le", "-"])
            if not data:
                raise ValueError(f"Empty voice file: {src}")
            output.writeframes(data)
            if i < len(gaps):
                output.writeframes(b"\0" * (48 * gaps[i]))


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
    """Use a designed voice unless an authorized anchor and its transcript are explicit."""
    tmp_dir.mkdir(parents=True, exist_ok=True)
    use_anchor = anchor_wav and anchor_wav.is_file()
    runner_py = tmp_dir / "run_qwen3_chunks.py"
    if use_anchor:
        runner_src = "\n".join([
            "import soundfile as sf, torch",
            "from qwen_tts import Qwen3TTSModel",
            f"ref_text = {json.dumps(anchor_text)}",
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


def synth_local(paragraphs, voice, speed, pause_ms, tmp_dir, out_wav):
    import numpy as np
    import soundfile as sf
    from kokoro import KPipeline

    tmp_dir.mkdir(parents=True, exist_ok=True)
    pipeline = KPipeline(lang_code=voice[0], repo_id="hexgrad/Kokoro-82M")
    paths = []
    for i, text in enumerate(paragraphs):
        data = [x.audio.cpu().numpy() for x in pipeline(text, voice=voice, speed=speed)]
        if not data:
            raise ValueError(f"No narration for paragraph {i+1}")
        dest = tmp_dir / f"local_{i:03d}.wav"
        sf.write(dest, np.concatenate(data), 24000)
        paths.append(dest)
    stitch_wavs_with_pauses(paths, pause_ms, tmp_dir, out_wav)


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

    if not words:
        raise ValueError("No speech recognized. Check the input and language")
    (out_dir / "timings.json").write_text(
        json.dumps({"duration": round(info.duration, 3), "words": words, "pauses": pauses,
                    "voice_sha256": file_hash(wav_path), "cues": cues}, indent=2),
        encoding="utf-8",
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", help="Plain narration text file (paragraphs separated by blank lines)")
    ap.add_argument("--audio", help="Optional existing voiceover audio file")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--engine", choices=("colab-qwen3", "colab-f5", "edge-tts", "kokoro"))
    ap.add_argument("--instruct", help="VoiceDesign prompt for colab-qwen3")
    ap.add_argument("--anchor-wav", help="Explicit authorized reference for colab-qwen3")
    ap.add_argument("--anchor-text", help="Exact transcript of the supplied reference")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--ref-audio")
    ap.add_argument("--ref-text", default=None, help="Exact transcript of --ref-audio (auto-transcribed if omitted)")
    ap.add_argument("--colab-session", default="tts")
    ap.add_argument("--voice", default="en-US-AndrewMultilingualNeural")
    ap.add_argument("--rate", default="+0%")
    ap.add_argument("--local-voice", default="bm_george")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--pause-ms", type=int, default=500)
    ap.add_argument("--pauses", type=Path, help="JSON list of gap lengths in ms between paragraphs")
    ap.add_argument("--whisper-model", default="base")
    args = ap.parse_args()
    if args.audio and args.engine:
        ap.error("Use --audio to align a take, or --engine to synthesize one")
    if not args.audio and (not args.engine or not args.script):
        ap.error("Supply --audio or both --script and --engine")
    if args.anchor_wav or args.anchor_text:
        if (args.engine != "colab-qwen3" or args.instruct or not args.anchor_wav
                or not args.anchor_text or not Path(args.anchor_wav).is_file()):
            ap.error("Use a valid --anchor-wav and --anchor-text for colab-qwen3 without --instruct")
    if args.engine == "colab-f5" and not args.ref_audio:
        ap.error("colab-f5 requires an explicit authorized --ref-audio")
    if args.pause_ms < 0 or args.speed <= 0:
        ap.error("Invalid pause or speed")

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
        raw = Path(args.script).read_text(encoding="utf-8-sig")
        paragraphs, auto_gaps = strip_script_tags(raw, args.pause_ms)
        if not paragraphs:
            ap.error("Script is empty")
        if args.pauses:
            gaps = read_json(args.pauses)
            if (not isinstance(gaps, list) or len(gaps) != len(paragraphs) - 1
                    or any(type(n) is not int or n < 0 for n in gaps)):
                ap.error("Give one non-negative integer gap in ms between each pair of paragraphs")
            args.pause_ms = gaps
        elif len(auto_gaps) == len(paragraphs) - 1 and any(g != args.pause_ms for g in auto_gaps):
            args.pause_ms = auto_gaps
        if args.engine == "colab-qwen3":
            aw = Path(args.anchor_wav) if args.anchor_wav else None
            synth_colab_qwen3(paragraphs, args.instruct or DEFAULT_QWEN_INSTRUCT, args.pause_ms, out_dir / "_tmp", out_wav, args.colab_session, args.seed, aw, args.anchor_text)
        elif args.engine == "kokoro":
            synth_local(paragraphs, args.local_voice, args.speed, args.pause_ms, out_dir / "_tmp", out_wav)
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
    generate(out_dir, Path(args.script) if args.script else None)
    print(f"Check {out_dir}/draft.vtt against the audio before saving narration.vtt")


if __name__ == "__main__":
    main()
