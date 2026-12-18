# Phase 3: ColdFusion Narration TTS, Archival Timing & Alignment

- **Subagent Role:** Voice & Timing Engineer
- **Inputs:** `brief-ledger.md`, `script.md`, `shots.json`
- **Skills & References:** [Audio Skill](../skills/audio.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md), [Ask Protocol](../references/ask.md)
- **Outputs:** `voice/narration.wav`, `voice/narration.mp3`, `voice/narration.vtt`, `voice/narration.ass`, `voice/timings.json`, updated `shots.json`
- **Next:** [04 — Media & Proof](04-media-and-proof.md)

## Execution Instructions

1. **Synthesize or Ingest Narration (`voice/narration.wav`):**
   - If human narration was supplied, normalize and inspect it.
   - Otherwise, strip `[VISUAL]`/`[LOOP]`/`[PAUSE]` tags, normalize symbols (`$`, `₹`, `%`, years, acronyms) into naturally spoken text, and **split cleanly around `[ARCHIVAL_CLIP]` windows** so the narrator pauses completely during foreground archival broadcasts/interviews.
   - Synthesize using **ColdFusion Warm Reflective Voice** via **one consistent voice-clone anchor** (`Qwen/Qwen3-TTS-12Hz-1.7B-Base` cloning `channel_voice_ref.wav`, `F5-TTS`, or `Chatterbox` on Colab T4 when a GPU slot is free, or local `Kokoro` / `edge-tts` if Colab is busy/unavailable—use `/ask` `mode: unstick` if a TTS runtime hits issues). **Never** call `Qwen3-TTS-12Hz-1.7B-VoiceDesign` per chunk or mix a `VoiceDesign` `C01` with `1.7B-Base` `C02+` chunks, as `VoiceDesign` samples a new voice on every call.
   - **Seamless Chunk Joins, Voice Lock & Voice Polish:** Synthesize **all** `1–2` sentence beat chunks (including `C01`) from the same permanent `channel_voice_ref.wav` + `channel_voice_ref.txt` using `create_voice_clone_prompt` once and low-temperature sampling (`do_sample=True, temperature=0.4, top_p=0.85`, fixed `seed=42`—avoid `do_sample=False`, which flattens prosody) inside one session. Join adjacent chunks with **15–30 ms crossfades**, trim dead air/metallic tail artifacts, apply a **warm voice EQ & compression chain** (gentle `+2 dB` warmth around `130 Hz`, `3.5 kHz` presence clarity, de-ess, light `2:1` compression—never raw dry robotic TTS), inspect proper-noun pronunciation, honor `[PAUSE: Xs]`, and **immediately run `colab stop -s tts`**. If Colab is unavailable and fallback (`Kokoro` / `edge-tts`) is used, state explicitly in `qa/report.md` that fallback TTS was used rather than human/VoiceDesign VO.

2. **Ground-Truth Forced Alignment & Captions:**
   - Run `faster_whisper` (`word_timestamps=True`) and reconcile timestamps against **`script.md`'s exact ground-truth words** so proper nouns (`Apollo`, `Theranos`, `NCLT`, etc.) never drop or shift cut timing.
   - Emit `voice/timings.json` (word timestamps, archival windows, pauses `>= 0.25s`), `voice/narration.vtt`, and `voice/narration.ass` (including **italic white bottom captions** for grainy archival speech clips).

3. **Frame-Lock `shots.json` to Voice, Pauses & Archival Clips:**
   - Anchor `start_s`, `end_s`, `duration_s` (`[start_s, end_s)` contiguous) to exact words, `>= 0.25s` spoken pauses (`55%–83%` of cuts inside breaths/pauses), and `[ARCHIVAL_CLIP]` spans—never uniform intervals.
   - Set `transition_dur_s` (`0.0` for `cut`; `0.3–0.9s` for `dissolve`/`fade`/`dip_black`).

## Handoff Gate

Confirm `voice/narration.wav`, `voice/narration.vtt`, and `voice/timings.json` exist, Colab session is stopped, `shots[-1].end_s` matches the expected runtime, and spot-listening confirms natural pronunciation without chunk seams.
