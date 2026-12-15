# Phase 7: Audio Mix, Final Render & Hard-Fail MP4 QA

- **Subagent Role:** Post-Production & QA Engineer
- **Inputs:** Approved `shots.json`, `storyboard-review.md`, `voice/narration.wav`, `voice/narration.vtt`, `scenes/renders/*`, `media/broll/*`, `media/stills/*`, `media/docs/*.png`
- **Skills & References:** [Audio Skill](../skills/audio.md), [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `audio/master_mix.wav`, `final.mp4`, `qa/final_mp4_strip.jpg`, `qa/report.md`
- **Next:** Delivery

## Execution Instructions

1. **Source Multi-Cue Music & High-Density Foley (`audio.md`):**
   - Follow the `brief-ledger.md` music strategy (either dynamic multi-cue bed with act shifts + `< -35 dB` drop-outs, OR sparse editorial cues + dry analytical stretches).
   - Source `6–13` real foley/UI SFX per minute (`whoosh`, `pop`, `ding`, `paper`, `shutter`, `sub_hit`, `riser`) via `/ask` (`mode: scout`) or verified CC0 libraries—zero `math.sin` synthesis.
2. **Mix Audio (`scripts/mix_audio.py`):**
   - Pass `--music-cues audio/music_cues.json` (or `--music`) and `--sfx-json audio/sfx_cues.json`; duck music `-18 to -24 dB` under voice via `sidechaincompress`; normalize to `-14 to -16 LUFS` (`TP <= -1.5 dB`).
3. **Assemble & Encode (`scripts/assemble_video.py`):**
   - Apply exact trims, watermark crops, color-grade matching (`grade`), Ken Burns (`2–7%`), brisk dissolves/blurs (`<= 0.45s`), and B-roll ambient pockets (`-24 to -18 dB`). Encode `final.mp4` (`1920×1080`, H.264 `crf 16–18`, AAC `192k+`).
4. **Hard-Fail Post-Encode MP4 QA (`scripts/qa_mp4.py`):**
   - Run `qa_mp4.py` directly on `final.mp4` to extract `qa/final_mp4_strip.jpg`, enforce all quantitative gates (`cuts_per_min >= 8.0`, max static hold `<= 6.5s`, distinct media count, `sfx_per_min >= 5.0`, LUFS/TP bounds), and inspect `qa/final_mp4_strip.jpg` (`read_file`).

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, and `qa/report.md` ONLY after `qa_mp4.py` exits `0` and visual inspection of `qa/final_mp4_strip.jpg` confirms every gate passes.
