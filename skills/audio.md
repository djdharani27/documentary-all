# Specialist Skill: Documentary Audio & Sound Design (`audio`)

**Role:** Sound Designer & Re-Recording Mixer. Match the exact acoustic authority of the 7 `/REA` reference channels—never a single flat looped track with sparse clicks.

## 1. Voiceover Pipeline (Google Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign` Primary)
Default narration uses **`Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign`** on a free Colab T4 GPU (`--engine colab-qwen3` in `scripts/tts_align.py`) with the locked **Prompt B** narrator profile:

> *"A charismatic male documentary narrator in his early thirties with a distinctly authentic General Australian accent, warm slightly textured baritone, natural non-rhotic pronunciation, Australian vowel shifts and relaxed connected speech. An exceptionally engaging investigative storyteller with quiet confidence, intellectual curiosity, subtle dry wit and understated suspense. Speak as though sharing a fascinating discovery with an intelligent friend. Use dynamic conversational pacing around 160 words per minute, varied pitch, natural breathing, selective emphasis and purposeful micro-pauses. Accelerate through background information, slow down before revelations, express subtle disbelief at contradictions and let important facts land with calm authority. Every thought should naturally invite the next. Maintain emotional restraint, genuine curiosity and an intimate human presence throughout. Never sound like a salesman, advertisement, motivational speaker, dramatic movie trailer or scripted newsreader. No sugary enthusiasm, forced excitement or repetitive AI cadence."*

1. Start session: `colab new -s tts --gpu T4` and `colab install -s tts qwen-tts soundfile`.
2. **Chunk by beat/paragraph** (`~1–3` sentences per chunk) with a fixed `torch.manual_seed` inside one Colab execution so voice timbre stays consistent across the full documentary. `tts_align.py` automatically strips `[VISUAL]`/`[LOOP]` tags, normalizes symbols (`₹`, `$`, `%`) via `normalize_for_tts()`, and honors `[PAUSE: Xs]` markers.
3. Download chunks, stitch with varied beat pauses (`0.40–0.75s`), pre-reveal breath pauses (`1.2–2.2s`), and act breaks (`1.5–2.5s`) to preserve **`19%–53%` unvoiced visual/SFX breathing space** (`/REA` range), and **immediately run `colab stop -s tts`**.
4. Run `faster_whisper` (`word_timestamps=True`) to generate `voice/timings.json` and `voice/narration.vtt`.
*(Secondary options: `--engine colab-f5` for `F5-TTS` voice cloning, `--audio` for human VO, or `--engine edge-tts` fallback.)*

## 2. Tone-Matched Music Strategy (Inspired by `/REA`)
Choose one of two proven `/REA` architectures in `brief-ledger.md`—never loop one flat track mindlessly from `2.5s` to the end, and **never reuse the exact same audio file across all act cues**:
- **Dynamic Multi-Cue Bed (`ColdFusion`, `CaspianReport`, `fern`, `hiddenindustrialgeo`):** Enter after the opening `~3s` hook line, shift to **distinct music files/stems** at major act/tone turns (e.g., mystery → mechanism → crisis → resolution), duck **`-18 to -24 dB`** under voice (`sidechaincompress`), and carve `1–3` brief **dry drop-outs (`< -35 dB`)** right before key revelations.
- **Sparse Editorial Cues + Dry Stretches (`Wendover`, `Micro-Econ-YT`, `neueconomics`):** Let `30%–55%` of analytical explanation run **dry** (`< -35 dB` or sub-audible room tone) so voice authority and foley SFX hit harder, bringing music in only for openings, montages, and chapter transitions.

## 3. High-Density Foley & Event-Bound SFX (`6–13 SFX/min`)
- Target **`6–13` real foley/UI accents per minute** (e.g., `36–75` cues in a 6-minute film)—never `2/min` of repetitive clicks.
- **Event-Bound Only:** Every SFX cue in `audio/sfx_cues.json` MUST bind to an on-screen event via **`shot_id` + `offset_s`** (on cut `offset_s: 0.0`, on sticker/callout pop-in, or on highlight sweep)—never unanchored `time_s` timestamps that drift on re-cuts.
- Match sound to visual physics:
  - **Map/Camera/Transition:** `whoosh`, `air_swish`, `riser`
  - **Data/Pin/Highlight Reveal:** `pop`, `soft_ding`, `tick`, `marker_sweep`
  - **Document/Archival Snap:** `paper_rustle`, `shutter`, `typewriter_tap`
  - **Chapter/Crisis Impact:** `sub_hit`, `low_boom`
- Scout missing CC0/royalty-free SFX via **`/ask`** (`mode: scout`). **Hard ban:** zero `math.sin` / raw oscillator tones.

## 4. B-Roll Ambience & Mastering
- Preserve subtle environmental B-roll audio (**`-24 to -18 dB`**) wherever real footage adds physical proof (engines, tarmac, crowd, courtrooms, machinery).
- Master final mix (`audio/master_mix.wav`) to **`-14 to -16 LUFS`** with **`TP <= -1.5 dB`**.
