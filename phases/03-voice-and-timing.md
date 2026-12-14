# Phase 3: Voice & Pause Alignment

- **Subagent Role:** Voice & Timing Engineer
- **Inputs:** `brief-ledger.md`, `script.md`, `shots.json`
- **References:** [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `voice/narration.wav`, `voice/narration.mp3`, `voice/narration.vtt`, `voice/timings.json`
- **Next:** [04 — Media & Proof](04-media-and-proof.md)

## Execution Instructions

1. **Produce Expressive Narration:**
   - If the user supplied recorded narration, inspect and normalize it to `voice/narration.wav`.
   - Otherwise, run `scripts/tts_align.py` using **`edge-tts`** with clean sentence punctuation and deliberate silence padding (`0.45–0.85s` between paragraphs/turns, `1.2–2.0s` at major act breaks) so delivery breathes like human narration rather than a rushed readout.
2. **Word-Level Forced Alignment & Pause Detection:**
   - Run **`faster_whisper`** (`word_timestamps=True`) via `scripts/tts_align.py` to generate `voice/timings.json` (word list + detected pauses `>= 0.25s`) and clean `voice/narration.vtt` (normalized ASCII punctuation—replace unspaced em-dashes `—` with spaced `, ` or ` — ` so captions never wrap mid-word).
3. **Lock Shot Boundaries to Spoken Pauses:**
   - Update `shots.json` with exact `start_s`, `end_s`, and `duration_s` anchored to speech pauses (`50%–83%` of cuts landing inside `>= 0.25s` pauses).

## Handoff Gate

Confirm `voice/narration.wav`, `voice/narration.vtt`, and `voice/timings.json` exist, total spoken duration matches `brief-ledger.md` target, and every shot in `shots.json` has non-overlapping `start_s`/`end_s` matching `timings.json`.
