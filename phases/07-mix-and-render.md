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
2. **Mix Stereo Audio (`audio/master_mix.wav`):**
   - Use distinct music files/stems across acts (`audio/music_cues.json`) and `shot_id`-bound SFX (`audio/sfx_cues.json`); duck music `-18 to -24 dB` under voice via FFmpeg `sidechaincompress`; normalize **stereo** (`-ac 2`) output to `-14 to -16 LUFS` (`TP <= -1.5 dBTP`).
3. **Assemble & Encode (`build/candidate.mp4`):**
   - Apply exact `2–4s` best trims, watermark crops, color-grade matching, default eased push-ins (`1.0→1.07`) on stills, optional `speed`/`punch_in` accents, persistent `overlay_badge` tags (`8–26` per film), varied transitions (`dissolve`, `blur`, `slide`, `whip_pan`, `zoom`, `wipe`, `flash`, `dip_black`, `<= 0.45s`), and B-roll ambient pockets (`-24 to -18 dB`). Encode `1920×1080` H.264 `crf 16–18`, stereo AAC `256k`, optional `.ass`/`.vtt` burn (`MarginV >= 56`).
4. **Hard-Fail Post-Encode MP4 QA & Stage Routing:**
   - Run FFmpeg directly on `build/candidate.mp4` (`select='gt(scene,0.22)'`, `ebur128`, `silencedetect`, `ffprobe`) to extract `qa/final_mp4_strip.jpg` and measure actual MP4 scene cuts (`>= 7.5/min`, max hold `<= 12s`), B-roll `relevance_score >= 7.0`, stereo audio (`channels == 2`), SFX density (`>= 5.0/min`), and LUFS/TP bounds, writing `qa/qa_routing.json` and `qa/report.md`.
   - **Never export `final.mp4` on FAIL:** If any gate fails, route back to the failing phase listed in `qa/qa_routing.json` (`route_back_to`) and fix upstream before promoting `build/candidate.mp4` to `final.mp4`.
5. **Packaging (`packaging.md`):**
   - Write `packaging.md` with 3 curiosity-gap YouTube titles, a high-contrast thumbnail visual brief (`<= 4` words matching the Style Profile), and chapter timestamps from `shots.json`.

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, `packaging.md`, and `qa/report.md` ONLY after every actual-MP4 QA gate passes and visual inspection of `qa/final_mp4_strip.jpg` confirms zero defects.
