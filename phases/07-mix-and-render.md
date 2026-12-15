# Phase 7: Audio Mix, Final Render & Hard-Fail MP4 QA

- **Subagent Role:** Post-Production & QA Engineer
- **Inputs:** Approved `shots.json`, `storyboard-review.md`, `voice/narration.wav`, `voice/narration.vtt`, `scenes/renders/*`, `media/broll/*`, `media/stills/*`, `media/docs/*.png`
- **Skills & References:** [Audio Skill](../skills/audio.md), [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `audio/master_mix.wav`, `final.mp4`, `qa/final_mp4_strip.jpg`, `qa/report.md`, `qa/qa_routing.json`, `packaging.md`
- **Next:** Delivery

## Execution Instructions

1. **Source Multi-Cue Music & High-Density Foley (`audio.md`):**
   - Follow the `brief-ledger.md` music strategy (either dynamic multi-cue bed with distinct act cues + `< -35 dB` drop-outs, OR sparse editorial cues + dry analytical stretches).
   - Source `6–13` real foley/UI SFX per minute (`whoosh`, `pop`, `ding`, `paper`, `shutter`, `sub_hit`, `riser`) bound via `shot_id` + `offset_s`—zero `math.sin` synthesis.
2. **Mix Audio (`scripts/mix_audio.py`):**
   - Pass `--music-cues audio/music_cues.json` (or `--music`) and `--sfx-json audio/sfx_cues.json`; duck music `-18 to -24 dB` under voice via `sidechaincompress`; normalize stereo output to `-14 to -16 LUFS` (`TP <= -1.5 dB`).
3. **Assemble & Encode (`scripts/assemble_video.py`):**
   - Apply exact trims, watermark crops, color-grade matching (`grade`), Ken Burns (`2–7%`), persistent `overlay_badge` tags (`8–26` per film), brisk transitions (`<= 0.45s`), and B-roll ambient pockets (`-24 to -18 dB`). Encode `build/candidate.mp4` (`1920×1080`, H.264 `crf 16–18`, stereo AAC `256k`, optional `.ass`/`.vtt` burn).
4. **Hard-Fail Post-Encode MP4 QA & Stage Routing (`scripts/qa_mp4.py`):**
   - Assemble to `build/candidate.mp4` first, then run `qa_mp4.py` directly on it to extract `qa/final_mp4_strip.jpg`, re-measure actual MP4 scene cuts (`>= 7.5/min`, max hold `<= 12s`), B-roll `relevance_score >= 7.0`, stereo audio (`channels == 2`), SFX density (`>= 5.0/min`), and LUFS/TP bounds, writing `qa/qa_routing.json`.
   - **Never export `final.mp4` on FAIL:** If `qa_mp4.py` exits non-zero, route immediately back to the failing phase listed in `qa/qa_routing.json` (`route_back_to`) and fix upstream before promoting `build/candidate.mp4` to `final.mp4`.
5. **Packaging (`packaging.md`):**
   - Write `packaging.md` with 3 curiosity-gap YouTube titles, a high-contrast thumbnail visual brief (`<= 4` words matching the Style Profile), and chapter timestamps from `shots.json`.

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, `packaging.md`, and `qa/report.md` ONLY after `qa_mp4.py` exits `0` and visual inspection of `qa/final_mp4_strip.jpg` confirms every gate passes.
