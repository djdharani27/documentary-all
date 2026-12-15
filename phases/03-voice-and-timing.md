# Phase 3: Voice Synthesis, Archival Lead Audio & Pause Alignment

- **Subagent Role:** Voice & Timing Engineer
- **Inputs:** `brief-ledger.md`, `script.md`, `shots.json`
- **Skills & References:** [Audio Skill](../skills/audio.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md), [Contracts](../references/contracts.md)
- **Outputs:** `voice/narration.wav`, `voice/narration.mp3`, `voice/narration.vtt`, `voice/narration.ass`, `voice/timings.json`, updated `shots.json`
- **Next:** [04 — Media & Proof](04-media-and-proof.md)

## Execution Instructions

1. **Synthesize or Ingest Narration (`voice/narration.wav`):**
   - **If human VO was supplied:** Normalize to `-18 LUFS` mono/stereo, trim dead air, and inspect for clicks.
   - **If synthesizing via Google Colab (`Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` or `F5-TTS`):**
     - Check Colab CLI availability first (`colab --help`); if unavailable or GPU quota blocked, use local `Kokoro`, `edge-tts`, or inform the user before falling back.
     - Strip `[VISUAL]`, `[LOOP]`, and `[PAUSE]` tags; split around `[ARCHIVAL_CLIP: ...]` markers so narrator stays silent during foreground archival audio windows.
     - Normalize symbols (`₹`, `$`, `%`, acronyms) into naturally pronounceable spoken text.
     - Select the **genre-matched Voice Profile** from `audio.md` (`warm_reflective` for `ColdFusion`-style `cinematic`, `crisp_analytical` for `Wendover`/`Micro-Econ`, `measured_forensic` for `fern`/`CaspianReport`) or clone from `brief-ledger.md`'s `voice_ref`.
     - Synthesize in beat/paragraph chunks (`1–3` sentences) with a fixed seed inside one session, apply **15–30 ms crossfades** or clean zero-crossing joins between chunks, **spot-listen / check waveform RMS consistency & mispronunciations**, stitch honoring `[PAUSE: Xs]` and `[ARCHIVAL_CLIP]` windows, and **immediately run `colab stop -s tts`**.
2. **Ground-Truth Forced Alignment & Pause Detection:**
   - Run `faster_whisper` (`word_timestamps=True`) **anchored/reconciled against `script.md` ground-truth words** (fuzzy token alignment so proper nouns/acronyms never drop or shift `cut_word` matches).
   - Emit `voice/timings.json` (aligned word list, `[ARCHIVAL_CLIP]` windows, and pauses `>= 0.25s`), `voice/narration.vtt` (combining narrator + foreground archival captions), and optional styled `voice/narration.ass` (`PlayResY=1080`, `MarginV=64`).
3. **Lock Shot Boundaries to Spoken Words, Pauses & Archival Clips:**
   - Anchor `shots.json` (`start_s`, `end_s`, `duration_s`) to exact word timestamps, nearest `>= 0.25s` spoken pauses (`40%–83%` of cuts inside pauses), or `[ARCHIVAL_CLIP]` boundaries—never uniform fixed intervals.
   - Compute `transition_dur_s` (`0.0` for hard `cut`; `0.25–0.45s` for `dissolve`/`blur`/`wipe`/`slide`, `0.30–0.60s` for `dip_black`/`fade`).

## Handoff Gate

Confirm `voice/narration.wav`, `voice/narration.vtt`, and `voice/timings.json` exist, any Colab session is stopped, total timeline duration matches `brief-ledger.md`, zero pronunciation/chunk-seam defects exist, and `python scripts/validate_project.py --phase 3` passes.
