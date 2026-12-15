# Phase 3: Voice Synthesis & Pause Alignment

- **Subagent Role:** Voice & Timing Engineer
- **Inputs:** `brief-ledger.md`, `script.md`, `shots.json`
- **Skills & References:** [Audio Skill](../skills/audio.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `voice/narration.wav`, `voice/narration.mp3`, `voice/narration.vtt`, `voice/timings.json`
- **Next:** [04 — Media & Proof](04-media-and-proof.md)

## Execution Instructions

1. **Synthesize Narration via Google Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign` (Primary):**
   - If human narration was supplied, normalize it to `voice/narration.wav`.
   - Otherwise, run `scripts/tts_align.py --engine colab-qwen3` using the locked **Prompt B** narrator profile from `audio.md` (or `--instruct` override from `brief-ledger.md`):
     1. `colab new -s tts --gpu T4` and `colab install -s tts qwen-tts soundfile`
     2. Run `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (`torch.float16`, `sdpa`, fixed seed) **chunked by beat/paragraph** (`~1–3` sentences per chunk) inside one Colab execution.
     3. Download chunks, stitch with controlled beat pauses (`0.40–0.75s`) and act breaks (`1.2–1.8s`), and **immediately run `colab stop -s tts`**.
   - *(Secondary options: `--engine colab-f5` for `F5-TTS` voice cloning, or `--engine edge-tts` fallback.)*
2. **Word-Level Forced Alignment & Pause Detection:**
   - Run **`faster_whisper`** (`word_timestamps=True`) via `scripts/tts_align.py` to generate `voice/timings.json` (word list + pauses `>= 0.25s`) and clean `voice/narration.vtt`.
3. **Lock Shot Boundaries to Spoken Pauses:**
   - Update `shots.json` with exact `start_s`, `end_s`, and `duration_s` anchored to speech pauses (`50%–83%` of cuts inside `>= 0.25s` pauses).

## Handoff Gate

Confirm `voice/narration.wav`, `voice/narration.vtt`, and `voice/timings.json` exist, Colab `tts` session is stopped, spoken duration matches `brief-ledger.md`, and `shots.json` has non-overlapping `start_s`/`end_s` with `8–15 cuts/min`.
