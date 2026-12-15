# Specialist Skill: ColdFusion Audio & Soundscape (`audio`)

**Role:** Sound Designer & Re-Recording Mixer. Replicate the exact acoustic atmosphere of `5OLtteIwwNs.mp4` (`ColdFusion`): intimate, calm Australian documentary narration woven with real archival audio, electronic/chillstep scoring, and restrained cinematic sound design.

## 1. ColdFusion Narrator Voice (`warm_reflective`)
Synthesize via Google Colab (`Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` or `F5-TTS` voice clone from `brief-ledger.md`'s `voice_ref`), or local `Kokoro` / `edge-tts` / human VO if Colab is unavailable:

> **VoiceDesign Prompt:** *"A charismatic male documentary narrator in his early thirties with an authentic General Australian accent, warm slightly textured baritone (~120–130 Hz), natural non-rhotic pronunciation and relaxed connected speech. Calm, grounded investigative storyteller speaking like a knowledgeable friend late at night—quiet confidence, subtle wonder, gentle gravity, never theatrical or rushed. Speak around 145–155 words per minute with natural breathing and unhurried pauses before revelations. Never sound like an ad, news anchor, trailer voice, or hyped YouTuber."*

1. **Chunking, Warm EQ & Seamless Crossfades:** Strip `[VISUAL]`/`[LOOP]`/`[PAUSE]` tags, normalize symbols (`$`, `₹`, `%`, years), and **stop narration completely across `[ARCHIVAL_CLIP]` windows**. Synthesize `1–3` sentence chunks with a fixed seed in one Colab run, join with **`15–30 ms` crossfades**, verify RMS parity + proper-noun pronunciation, honor `[PAUSE: Xs]` (`0.4–1.2s` beat pauses, `1.5–4.0s` dramatic/re-entry silences), and **immediately run `colab stop -s tts`**. Apply ColdFusion vocal finish (`highpass 100 Hz`, `+2 dB` warmth @ `130 Hz`, `+2 dB` presence @ `3.5 kHz`, gentle de-ess, `2:1` compression) and disclose any local TTS fallback loudly in `qa/report.md`.
2. **Ground-Truth Forced Alignment:** Run `faster_whisper` (`word_timestamps=True`) aligned against **`script.md`'s exact words** so proper nouns never break `cut_word` matching or word-synced callouts. Generate `voice/timings.json`, `voice/narration.vtt`, and `voice/narration.ass` (italic white bottom captions kept inside safe margins).

## 2. Foreground Archival Audio (`audio_mode: "archival_lead"`)
- ColdFusion's signature is **giving historical broadcasts, radio comms, and human testimony room (`~44%` unvoiced runtime)**.
- Foreground `archival_lead` clips run at **`0 dB` speech parity** while the narrator pauses and music ducks `-18 to -24 dB` (or drops to silence). Add subtle radio/archival EQ filtering only when matching real broadcast texture.

## 3. Melodic Electronic / Chillstep Score (`~100 BPM`)
- **Multi-Cue Stem Progression (Never Flat Ambient Drone Wallpaper):** Use **distinct melodic electronic / synth-pulse / chillstep stems** across story stages (`curiosity synth pulse` → `warm melodic setup` → `driving bass/arp escalation` → `tense sub-pulse climax` → `reflective piano/pad resolution`). Never stretch one flat ambient drone pad across the film. Scout clean royalty-free/CC0 stems via `/ask` (`mode: scout`) across **FreePD (Electronic/Ambient), Incompetech, Pixabay Music, Mixkit, or user-supplied/Epidemic stems** (or generate clean instrumental stems on Colab if GPU is free).
- **Intentional Silence Drop-Outs (`< -35 dB`):** Cut the score completely right before shocking turns, switch failures, or climax waits (`shot_258` parachute wait) so silence and real sound hit with maximum weight.
- Duck score **`-18 to -24 dB`** under both narrator and `archival_lead` speech via FFmpeg `sidechaincompress`.

## 4. Restrained Micro-SFX, J/L Cuts & Mastering
- Bind every cue in `audio/sfx_cues.json` strictly via **`shot_id` + `offset_s`** (never unanchored `time_s`).
- Mix **diegetic ambience & foley** (thruster rumble, radio static, room tone, keyboard click, paper rustle) with **motivated transition & reveal SFX** (risers feeding climax turns, bass/sub drops on reveals, crisp pops on callout appearances, subtle whooshes on transitions). Target `4–10` cues/min (`>= 2.0/min` hard floor). Zero `math.sin` oscillator tones.
- Use **`0.2–0.5s` J-cuts / L-cuts** where next-scene room tone, archival audio, or synth tails bridge visual cuts seamlessly.
- Preserve physical B-roll ambience (`-24 to -18 dB`) and master final stereo (`-ac 2`) `audio/master_mix.wav` to **`-14.0 to -16.5 LUFS`** (`-13.5 to -18.5` accepted, **`TP <= -1.5 dBTP`**).
