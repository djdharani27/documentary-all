# Phase 7: Full Scene Encode, ColdFusion Stereo Mix, Sync-Safe Render & Visual QA

- **Subagent Role:** Post-Production & QA Engineer
- **Inputs:** Approved `brief-ledger.md` (`storyboard_approved: true`), `shots.json`, `scenes/*.html`, `voice/narration.wav`, `voice/narration.vtt`, `media/*`
- **Skills & References:** [Audio Skill](../skills/audio.md), [VFX Skill](../skills/vfx.md), [Engineering & QA](../references/engineering-and-qa.md), [Review Procedure](../references/review.md), [Contracts](../references/contracts.md)
- **Outputs:** `scenes/renders/*`, `audio/master_mix.wav`, `audio/music_cues.json`, `audio/sfx_cues.json`, `build/candidate.mp4`, `qa/final_mp4_strip.jpg`, `qa/visual_audit.json`, `qa/qa_routing.json`, `qa/report.md`, `final.mp4`, `packaging.md`
- **Next:** Delivery

## Execution Instructions

1. **Approval Pre-Check:**
   - Abort immediately if `brief-ledger.md` does not record `storyboard_approved: true` (unless pre-authorized).

2. **Full Frame Render of Approved Scenes (`scenes/renders/*`):**
   - Render every approved HTML/JS/3D scene via Playwright (`1920×1080`, `30 fps`, pre-padded by `post_transition_pad_s` for any outgoing `xfade` overlap). Encode opaque scenes as H.264 `.mp4` (`crf 16`) and `overlay_alpha: true` scenes as RGBA ProRes 4444 `.mov`.

3. **Scout Music/SFX via `/ask` & Mix ColdFusion Stereo Soundscape (`audio/master_mix.wav`):**
   - Use `/ask` (`mode: scout`) or verified CC0/royalty-free sources to gather **distinct multi-act electronic/chillstep & atmospheric stems** (`~100 BPM`, never reusing 1 MP3 across all cues) plus clean micro-SFX (`whoosh`, `pop`, `ding`, `paper`, `shutter`, `low_hit`, radio static, ambient drones—zero `math.sin` tones).
   - Mix in **stereo (`-ac 2`)**:
     - Narrator VO (`voice/narration.wav`),
     - Foreground `archival_lead` audio at `0 dB` speech parity,
     - B-roll environmental ambience (`-24 to -18 dB`),
     - Distinct per-act music cues (`audio/music_cues.json`) ducked `-18 to -24 dB` under both narrator and archival speech (`sidechaincompress`), with **intentional silence drop-outs (`< -35 dB`)** before major climax turns,
     - Event-bound SFX (`audio/sfx_cues.json`, bound strictly via `shot_id` + `offset_s`, never unanchored `time_s`).
   - Normalize `audio/master_mix.wav` to **`-15.5 ± 1.5 LUFS`** (`-13.5 to -18.5` accepted; **`TP <= -1.5 dBTP`**).

4. **Sync-Safe Video Assembly (`build/candidate.mp4`):**
   - Assemble in cut-bounded batches via FFmpeg:
     - **Mandatory `xfade` Pre-Padding:** Extend every clip with an outgoing overlap transition (`dissolve`, `fade`, `dip_black`, `blur`, `wipe`) by `transition_dur_s` so total video duration **exactly matches `audio/master_mix.wav`** (`|video_dur - audio_dur| <= 0.15s`).
     - Composite `overlay_alpha: true` scenes cleanly over darkened/graded B-roll, apply `2.5D` parallax on `plate_25d` and Ken Burns (`1.0→1.07`) on stills, add subtle filmic grain/vignette + configurable bottom-left corner watermark, and encode `1920×1080` H.264 `crf 16–18`, stereo AAC `256k`, `48000 Hz`.

5. **Hard-Fail Technical + Visual Audit QA (`qa/visual_audit.json` + `qa/qa_routing.json`):**
   - Run `ffprobe`, `ebur128`, `silencedetect`, `cropdetect` (black-bar check), and `select='gt(scene,0.12)'` directly on `build/candidate.mp4`; extract **`qa/final_mp4_strip.jpg`** covering every shot.
   - **Honest Per-Shot Visual Audit (`qa/visual_audit.json`):** Inspect `qa/final_mp4_strip.jpg` via `read_file` and record explicit boolean checks for **every shot**: `chrome_free`, `no_watermark`, `no_pillarbox`, `subject_matches_narration`, `not_powerpoint_card`, `numbers_match_claims`.
   - **Never promote to `final.mp4` on FAIL:** If any technical check or any shot in `qa/visual_audit.json` fails, trace back via [Review Procedure](../references/review.md) and fix upstream first.

6. **Finalize Packaging (`packaging.md`):**
   - Write 3 ColdFusion curiosity/crisis YouTube titles, final `1280×720` thumbnail brief (`<= 4` words) + optional rendered `thumbnail.png`, and chapter timestamps from `shots.json`.

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, `packaging.md`, `qa/visual_audit.json`, and `qa/report.md` ONLY after every technical and visual gate passes with `|video_dur - audio_dur| <= 0.15s` and `channels == 2`.
