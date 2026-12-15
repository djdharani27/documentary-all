# Phase 3: Voice Synthesis & Pause Alignment

- **Subagent Role:** Voice & Timing Engineer
- **Inputs:** `brief-ledger.md`, `script.md`, `shots.json`
- **Skills & References:** [Audio Skill](../skills/audio.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `voice/narration.wav`, `voice/narration.mp3`, `voice/narration.vtt`, `voice/timings.json`
- **Next:** [04 — Media & Proof](04-media-and-proof.md)

## Execution Instructions

1. **Synthesize Narration via Google Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign` (Primary):**
   - If human narration was supplied, normalize it to `voice/narration.wav`.
   - Otherwise, strip `[VISUAL]`/`[LOOP]` tags, normalize symbols (`₹`, `$`, `%`) into spoken words, and synthesize on Colab T4 (`colab new -s tts --gpu T4`, `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`, `float16`, `sdpa`, fixed seed, locked **Prompt B** from `audio.md`) **chunked by beat/paragraph** (`~1–3` sentences per chunk). Stitch chunks honoring `[PAUSE: Xs]` markers (`0.40–0.75s` beat pauses, `1.2–2.2s` pre-reveal pauses, `1.5–2.5s` act breaks) and **immediately run `colab stop -s tts`**.
   - *(Secondary options: `F5-TTS` voice cloning, `Kokoro`, or `edge-tts` fallback.)*
2. **Word-Level Forced Alignment & Pause Detection:**
   - Run **`faster_whisper`** (`word_timestamps=True`) to generate `voice/timings.json` (word list + pauses `>= 0.25s`), `voice/narration.vtt`, and styled keyword-highlighted `voice/narration.ass` (`PlayResY=1080`, `MarginV=64`, amber `#F4D03F` highlights on numbers/acronyms).
3. **Lock Shot Boundaries to Spoken Words & Pauses:**
   - Anchor `shots.json` (`start_s`, `end_s`, `duration_s`) to exact word timestamps or nearest `>= 0.25s` spoken pauses (`50%–83%` of cuts inside pauses)—never uniform fixed intervals like `5.41s`.

## Handoff Gate

Confirm `voice/narration.wav`, `voice/narration.vtt`, and `voice/timings.json` exist, Colab `tts` session is stopped, spoken duration matches `brief-ledger.md`, and `shots.json` has non-overlapping `start_s`/`end_s` with `8–15 cuts/min`.
