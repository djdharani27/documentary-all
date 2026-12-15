# Specialist Skill: ColdFusion Audio & Soundscape (`audio`)

**Role:** Sound Designer & Re-Recording Mixer. Replicate the exact acoustic atmosphere of `5OLtteIwwNs.mp4` (`ColdFusion`): intimate, calm Australian documentary narration woven with real archival audio, electronic/chillstep scoring, and restrained cinematic sound design.

## 1. ColdFusion Narrator Voice (`warm_reflective`)
Synthesize via Google Colab (`Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` or `F5-TTS` voice clone from `brief-ledger.md`'s `voice_ref`), or local `Kokoro` / `edge-tts` / human VO if Colab is unavailable:

> **VoiceDesign Prompt:** *"A charismatic male documentary narrator in his early thirties with an authentic General Australian accent, warm slightly textured baritone (~120–130 Hz), natural non-rhotic pronunciation and relaxed connected speech. Calm, grounded investigative storyteller speaking like a knowledgeable friend late at night—quiet confidence, subtle wonder, gentle gravity, never theatrical or rushed. Speak around 145–155 words per minute with natural breathing and unhurried pauses before revelations. Never sound like an ad, news anchor, trailer voice, or hyped YouTuber."*

1. **Chunking & Seamless Crossfades:** Strip `[VISUAL]`/`[LOOP]`/`[PAUSE]` tags, normalize symbols (`$`, `₹`, `%`, years), and **stop narration completely across `[ARCHIVAL_CLIP]` windows**. Synthesize `1–3` sentence chunks with a fixed seed in one Colab run, join with **`15–30 ms` crossfades**, verify RMS parity + proper-noun pronunciation, honor `[PAUSE: Xs]` (`0.4–1.2s` beat pauses, `1.5–4.0s` dramatic/re-entry silences), and **immediately run `colab stop -s tts`**.
2. **Ground-Truth Forced Alignment:** Run `faster_whisper` (`word_timestamps=True`) aligned against **`script.md`'s exact words** so proper nouns never break `cut_word` anchoring. Generate `voice/timings.json`, `voice/narration.vtt`, and `voice/narration.ass` (using **italic white bottom captions** for grainy archival speech).

## 2. Foreground Archival Audio (`audio_mode: "archival_lead"`)
- ColdFusion's signature is **giving historical broadcasts, radio comms, and human testimony room (`~44%` unvoiced runtime)**.
- Foreground `archival_lead` clips run at **`0 dB` speech parity** while the narrator pauses and music ducks `-18 to -24 dB` (or drops to silence). Add subtle radio/archival EQ filtering only when matching real broadcast texture.

## 3. Atmospheric Electronic / Chillstep Score (`~100 BPM`)
- **Multi-Cue Stem Progression (Never Loop 1 MP3):** Use **distinct music files/stems** across story stages (`curiosity mystery` → `warm archival setup` → `tense electronic pulse` → `dark sub-drone climax` → `reflective resolution`). Use `/ask` (`mode: scout`) to find clean royalty-free/CC0 ambient electronic & chillstep stems.
- **Intentional Silence Drop-Outs (`< -35 dB`):** Cut the score completely right before shocking turns, switch failures, or climax waits (`shot_258` parachute wait) so silence and real sound hit with maximum weight.
- Duck score **`-18 to -24 dB`** under both narrator and `archival_lead` speech via FFmpeg `sidechaincompress`.

## 4. Restrained Micro-SFX & Mastering
- Bind every cue in `audio/sfx_cues.json` strictly via **`shot_id` + `offset_s`** (never unanchored `time_s`).
- Mix **diegetic sound** (mechanical switch click, thruster rumble, radio static, crowd murmur, paper rustle) with **clean micro-SFX** (`soft whoosh` on dissolves/blueprints, `subtle pop/ding` on callout arrows, `low sub_hit` on dark chapter cards). Target `3–9` motivated cues/min (`>= 2.0/min` hard floor). Zero `math.sin` oscillator tones.
- Preserve physical B-roll ambience (`-24 to -18 dB`) and master final stereo (`-ac 2`) `audio/master_mix.wav` to **`-15.5 ± 1.5 LUFS`** (`-13.5 to -18.5` accepted, **`TP <= -1.5 dBTP`**).
