# Phase 7: Full Scene Encode, ColdFusion Stereo Mix, Sync-Safe Render & Visual QA

- **Subagent Role:** Post-Production & QA Engineer
- **Inputs:** Approved `brief-ledger.md` (`storyboard_approved: true`), `shots.json`, `scenes/*.html`, `voice/narration.wav`, `voice/narration.vtt`, `media/*`
- **Skills & References:** [Audio Skill](../skills/audio.md), [VFX Skill](../skills/vfx.md), [Engineering & QA](../references/engineering-and-qa.md), [Review Procedure](../references/review.md), [Contracts](../references/contracts.md)
- **Outputs:** `scenes/renders/*`, `audio/master_mix.wav`, `audio/music_cues.json`, `audio/sfx_cues.json`, `build/candidate.mp4`, `qa/final_mp4_strip.jpg`, `qa/visual_audit.json`, `qa/qa_routing.json`, `qa/report.md`, `final.mp4`, `packaging.md`
- **Next:** [08 — Publish & Iterate](08-publish-and-iterate.md)

## Execution Instructions

1. **Approval Pre-Check:**
   - Abort immediately if `brief-ledger.md` does not record `storyboard_approved: true` (unless pre-authorized).

2. **Full Frame Render of Approved Scenes (`scenes/renders/*`):**
   - Render every approved HTML/JS/3D scene via Playwright (`1920×1080` or `1080×1920` if brief requested `9:16`, `30` or `60` fps, pre-padded for outgoing `xfade` overlaps). Encode opaque scenes as H.264 `.mp4` (`crf 14–16`) and `overlay_alpha: true` scenes as RGBA ProRes 4444 `.mov`.

3. **Scout Melodic Electronic Score & Layered Foley via `/ask` → Stereo Mix (`audio/master_mix.wav`):**
   - Source **melodic electronic / chillstep stems** (`~100 BPM`, distinct music files across stages—never flat ambient drone wallpaper or 1 looped MP3) plus **layered SFX** (`risers` before reveals, `sub_hit`/`impacts` on chapter cards, tactile `foley`, `whoosh`/`swoosh` on moves, `pop`/`click` on word-synced callouts, room tone/ambience—zero `math.sin` tones).
   - Mix in **stereo (`-ac 2`, `48000 Hz`)** with **J-cuts / L-cuts (`0.2–0.5s`)** across dramatic turns:
     - Warm EQ'd narrator VO (`voice/narration.wav`),
     - Foreground `archival_lead` audio at `0 dB` speech parity,
     - B-roll environmental ambience (`-24 to -18 dB`),
     - Distinct per-act music cues (`audio/music_cues.json`) ducked `-18 to -24 dB` under both narrator and archival speech (`sidechaincompress`), with **intentional silence drop-outs (`< -35 dB`)** before major climax turns,
     - Event-bound SFX (`audio/sfx_cues.json`, bound strictly via `shot_id` + `offset_s`).
   - Normalize `audio/master_mix.wav` to **`-14.5 ± 1.0 LUFS`** (`-13.5 to -16.5` accepted; **`TP <= -1.5 dBTP`**).

4. **Sync-Safe Video Assembly, Beat-Synced Cuts & Film Color Grade (`build/candidate.mp4`):**
   - **Pacing Trim Audit:** Trim any dead lead-in frames or sluggish pauses before locking cuts; align major visual turns to musical beats/transients where possible.
   - Assemble in cut-bounded batches via FFmpeg:
     - **Mandatory `xfade` Pre-Padding:** Extend every clip with an outgoing overlap transition (`dissolve`, `fade`, `dip_black`, `blur`, `wipe`, `zoom`, `whip_pan`, `flash`) by `transition_dur_s` so total video duration **exactly matches `audio/master_mix.wav`** (`|video_dur - audio_dur| <= 0.15s`).
     - Composite `overlay_alpha: true` scenes over darkened/graded B-roll, apply `2.5D` multi-layer parallax + particles/glow on plates, apply **consistent ColdFusion film grade/LUT + subtle `2–4%` grain**, and encode high-bitrate H.264 (`crf 14–16`, stereo AAC `256k`, `48000 Hz`).

5. **Hard-Fail Technical + Visual Audit QA (`qa/visual_audit.json` + `qa/qa_routing.json`):**
   - Run `ffprobe`, `ebur128`, `silencedetect`, `cropdetect` (black-bar check), and `select='gt(scene,0.12)'` directly on `build/candidate.mp4`; extract **`qa/final_mp4_strip.jpg`** covering every shot.
   - Verify **effective source resolution `>= 720p` post-crop**, **safe-zone compliance**, and **phone-screen readability (`640×360` + playback spot-check)**.
   - **Honest Per-Shot Visual Audit (`qa/visual_audit.json`):** Inspect `qa/final_mp4_strip.jpg` via `read_file` and record explicit boolean checks for **every shot**: `chrome_free`, `no_watermark`, `no_pillarbox`, `hd_source_ok`, `safe_zone_ok`, `subject_matches_narration`, `not_powerpoint_card`, `numbers_match_claims`.
   - **Never promote to `final.mp4` on FAIL:** If any technical check or any shot in `qa/visual_audit.json` fails, trace back via [Review Procedure](../references/review.md) and fix upstream first.

6. **Finalize Packaging (`packaging.md` & Thumbnail Asset):**
   - Write 3 ColdFusion titles (+ A/B hook/cover variants), render `1280×720` `thumbnail.png` (`<= 4` words, tested at phone scale), chapter timestamps, SEO description, and a pinned comment question before moving to Phase 8.

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, `packaging.md`, `thumbnail.png`, `qa/visual_audit.json`, and `qa/report.md` ONLY after every technical and visual gate passes with `|video_dur - audio_dur| <= 0.15s` and `channels == 2`.
