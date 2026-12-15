# Specialist Skill: Documentary Audio & Sound Design (`audio`)

**Role:** Sound Designer & Re-Recording Mixer. Match the acoustic authority of the 7 `/REA` reference channels—whether dry analytical clarity (`Wendover`, `Micro-Econ-YT`), intense multi-layer soundscapes (`fern`, `CaspianReport`), or cinematic narrative depth (`ColdFusion`).

## 1. Genre-Matched Voiceover Pipeline (Google Colab `Qwen3-TTS` / `F5-TTS` / Human VO)
Never force one narrator voice onto every documentary. Select the profile in `brief-ledger.md` matching `narrative_mode`:

- **`warm_reflective` (`ColdFusion` / `neueconomics` style — `cinematic` mode):** Warm, unhurried baritone (`~135–150 WPM`), reflective intimacy, longer pre-reveal silences (`1.5–4.0s`), soft connected phrasing, calm gravity.
- **`crisp_analytical` (`Wendover` / `Micro-Econ-YT` / `hiddenindustrialgeo` style — `analytical` mode):** Brisk, articulate investigative storyteller (`~160–175 WPM`), clear micro-pauses, sharp emphasis on causal turns (`But`, `Therefore`, `Except`).
- **`measured_forensic` (`fern` / `CaspianReport` style — `hybrid` / forensic mode):** Deadpan, understated, clinical authority (`~140–155 WPM`), zero theatrical excitement, letting facts and sound design carry suspense.

*(Optional Prompt B for Australian investigative baritone when desired:)*
> *"A charismatic male documentary narrator in his early thirties with an authentic General Australian accent, warm slightly textured baritone, natural non-rhotic pronunciation and relaxed connected speech. Quiet confidence, intellectual curiosity, subtle dry wit and understated suspense. Dynamic conversational pacing, natural breathing and purposeful pauses. Never sound like a salesman, trailer voice or scripted newsreader."*

1. **Preflight & Fallback:** Check `colab --help` before launching `colab new -s tts --gpu T4`; if Colab or GPU quota is unavailable, use local `Kokoro`, `edge-tts`, or human VO (never hardcode a user-specific absolute `voice_ref` path—read `brief-ledger.md`).
2. **Chunking & Seamless Joins:** Strip `[VISUAL]`, `[LOOP]`, and `[PAUSE]` tags; split cleanly around `[ARCHIVAL_CLIP]` windows so the narrator pauses completely while archival clips speak. Normalize symbols (`₹`, `$`, `%`, acronyms) into spoken words. Synthesize in beat/paragraph chunks (`1–3` sentences) with fixed seed inside one session, join chunks with **15–30 ms crossfades**, inspect RMS consistency + proper-noun pronunciation, honor `[PAUSE: Xs]` (`0.40–0.75s` beat, `1.2–2.2s` reveal, `1.5–3.5s` act/emotional breath), and **immediately run `colab stop -s tts`**.
3. **Ground-Truth Forced Alignment:** Run `faster_whisper` (`word_timestamps=True`) aligned/reconciled against `script.md` ground-truth words so misspelled ASR tokens never break `cut_word` anchoring. Emit `voice/timings.json`, `voice/narration.vtt`, and optional `voice/narration.ass` (`PlayResY=1080`, `MarginV=64`).

## 2. Foreground Archival Audio (`audio_mode: "archival_lead"`)
- In `cinematic` and `hybrid` films (`ColdFusion`, `fern`), historical radio transmissions, press clips, and testimony clips take the **audio foreground at `0 dB` speech parity** while the narrator stays silent and music ducks `-18 to -24 dB` (or drops out cleanly).
- Subtitle archival speech in `voice/narration.vtt` with speaker attribution (e.g., `[MISSION CONTROL]`) when audio quality is vintage/lo-fi.

## 3. Tone-Matched Music Strategy (Inspired by `/REA`)
Choose one of three `/REA`-proven architectures in `brief-ledger.md`—never loop one flat track mindlessly end-to-end:
- **Dynamic Multi-Cue Bed (`CaspianReport`, `fern`, `hiddenindustrialgeo`):** Enter after the opening hook, shift to **distinct music stems** at major act/tone turns, duck **`-18 to -24 dB`** under voice (`sidechaincompress`), and carve `1–3` dry drop-outs (`< -35 dB`) before major reveals.
- **Cinematic Score + Diegetic Drops (`ColdFusion`):** Reserve `35%–50%` unvoiced breathing space; pair emotional/tension cues with sub-bass drones, switch/mechanical foley, and **total score silence** during critical waiting/climax sequences (`0 dB` archival radio or silence before impact).
- **Sparse Editorial Cues + Dry Stretches (`Wendover`, `Micro-Econ-YT`, `neueconomics`):** Let **`50%–85%`** of analytical explanation run **dry** (`< -35 dB` or subtle room tone) so voice authority and crisp foley hit harder, bringing music in only for openings, montages, and act transitions.

## 4. Motivated Foley & Soundscape (`>= 2.0 SFX/min`, Target `3–8/min`)
- Every cue in `audio/sfx_cues.json` MUST bind to an on-screen event via **`shot_id` + `offset_s`** (never unanchored `time_s`).
- Distinguish **diegetic/environmental sound** (switches, radio static, ship/engine rumble, crowd air, paper rustle, shutter, sub-bass tension drone) from **UI/transition accents** (`whoosh`, `pop`, `soft_ding`, `marker_sweep`, `sub_hit`). Match density to genre—never spam UI pops over calm analytical explanations.
- **Hard ban:** zero `math.sin` / raw oscillator tones.

## 5. B-Roll Ambience & Mastering
- Preserve subtle environmental B-roll audio (**`-24 to -18 dB`**) wherever real footage adds physical proof.
- Master stereo (`-ac 2`) `audio/master_mix.wav` to **`-14.5 ± 1.0 LUFS`** (`-13.5 to -16.5` accepted) with **`TP <= -1.5 dBTP`**.
