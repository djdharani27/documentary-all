# Phase 7: Soundscape Mix, Sync-Safe Assembly & Hard-Fail MP4 QA

- **Subagent Role:** Post-Production & QA Engineer
- **Inputs:** Approved `shots.json`, `storyboard-review.md`, `voice/narration.wav`, `voice/narration.vtt`, `scenes/renders/*`, `media/*`
- **Skills & References:** [Audio Skill](../skills/audio.md), [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md), [Contracts](../references/contracts.md)
- **Outputs:** `audio/master_mix.wav`, `final.mp4`, `qa/final_mp4_strip.jpg`, `qa/report.md`, `qa/qa_routing.json`, `packaging.md`
- **Next:** Delivery

## Execution Instructions

1. **Source Multi-Cue Music & Motivated Soundscape (`audio.md`):**
   - Follow the `brief-ledger.md` music strategy (*Dynamic Multi-Cue Bed*, *Cinematic Score + Diegetic Drops*, or *Sparse Editorial Cues + Dry Stretches*).
   - Layer **motivated sound design** (`3–8/min` typical; hard floor `>= 2.0/min`):
     - **Diegetic / Environmental Foley:** Mechanical clicks, radio static, ship/aircraft/room ambience, tension drones (`shot_id` + `offset_s`).
     - **Editorial UI / Transition Accents:** Subtle `whoosh`, `pop`, `marker_sweep`, `sub_hit` bound to exact visual arrivals (`shot_id` + `offset_s`). Zero `math.sin` oscillator tones.
2. **Mix Stereo Audio (`audio/master_mix.wav`):**
   - Combine: (a) `voice/narration.wav`, (b) foreground `archival_lead` clip audio at `0 dB` speech parity, (c) `broll` ambient pockets (`-24 to -18 dB`), (d) distinct music files/stems across acts (`audio/music_cues.json`) ducked `-18 to -24 dB` under **both** narrator and `archival_lead` speech (`sidechaincompress` + intentional `< -35 dB` dry drop-outs before major reveals), and (e) `shot_id`-bound SFX (`audio/sfx_cues.json`).
   - Normalize **stereo** (`-ac 2`) master to **`-14.5 ± 1.0 LUFS`** (`-13.5 to -16.5` accepted, **`TP <= -1.5 dBTP`**).
3. **Sync-Safe Video Assembly (`python scripts/assemble_video.py`):**
   - **Pre-Padded `xfade` Rule:** Whenever `transition` is an overlap transition (`dissolve`, `blur`, `slide`, `whip_pan`, `zoom`, `wipe`, `fade`), `assemble_video.py` extends the outgoing clip by `transition_dur_s` (using extra tail frames from `source_clip` or `scenes/renders/*`) so total video duration **exactly equals `shots[-1].end_s`** and never drifts out of sync with `audio/master_mix.wav`.
   - Composite `overlay_alpha: true` scenes directly over `broll`/`archival`/`plate` base layers with subtle background darkening/blur (`ColdFusion`/`Wendover`/`Micro-Econ-YT` style).
   - Apply watermark crops, color-grade matching, default eased push-ins (`1.0→1.07`) on stills, `2.5D` parallax on plates, `speed`/`punch_in` accents, persistent `overlay_badge` tags, and optional `.ass`/`.vtt` burn (`MarginV >= 56`). Encode `1920×1080` H.264 `crf 16–18`, stereo AAC `256k`.
4. **Hard-Fail Post-Encode MP4 QA & Stage Routing (`python scripts/qa_mp4.py`):**
   - Run directly on `build/candidate.mp4` (`ffprobe`, `ebur128`, `silencedetect`, A/V duration-drift check `|video_dur - audio_dur| <= 0.15s`, `select='gt(scene,0.12)'` + `shots.json` cadence check, `relevance_score >= 7.0`, stereo `channels == 2`, `sfx_per_min >= 2.0`, LUFS/TP bounds) to emit `qa/final_mp4_strip.jpg`, `qa/qa_routing.json`, and `qa/report.md`.
   - **Never export `final.mp4` on FAIL:** Route back to `route_back_to` and fix upstream before promoting `build/candidate.mp4` to `final.mp4`.
5. **Finalize Packaging (`packaging.md`) & Thumbnail Render:**
   - Finalize 3 curiosity-gap YouTube titles (refining the Phase 1 lock), a `1280×720` thumbnail visual brief (`<= 4` words matching the Style Profile) + rendered `thumbnail.png` if requested, and chapter timestamps from `shots.json`.

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, `packaging.md`, and `qa/report.md` ONLY after `qa_mp4.py` reports `PASS` (including `|video_dur - audio_dur| <= 0.15s`) and visual inspection of `qa/final_mp4_strip.jpg` confirms zero defects.
