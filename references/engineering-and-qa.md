# Engineering, Tooling & Acceptance Reference

## 1. Local + Colab Production Toolchain (`all/scripts/`)

- **Project Validation (`scripts/validate_project.py`):**
  - Run `python scripts/validate_project.py --phase <1..7>` at every handoff gate to enforce `contracts.md` schemas, URL specificity (`sources.csv`), claim linkage (`claims.csv`), spoken-word budget math, `shots.json` interval contiguity, and `licenses.csv` completeness.
- **Voice Synthesis & Ground-Truth Alignment:**
  - **Primary (Google Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign` or `F5-TTS`):** Check `colab --help` first; synthesize in beat/paragraph chunks (`float16`, `sdpa`, fixed seed, genre-matched Voice Profile from `audio.md`), crossfade chunk joins (`15–30 ms`), split cleanly around `[ARCHIVAL_CLIP]` windows, check waveform RMS & pronunciation, stitch honoring `[PAUSE: Xs]`, and **immediately run `colab stop -s tts`**.
  - **Secondary / Fallback:** Local `Kokoro`, `edge-tts`, or human VO.
  - **Forced Alignment:** Run `faster_whisper` (`word_timestamps=True`) aligned against `script.md` ground-truth words to produce `voice/timings.json` (words, archival windows, pauses `>= 0.25s`), `voice/narration.vtt`, and optional `voice/narration.ass` (`PlayResY=1080`, `MarginV=64`). Anchor `shots.json` cuts to exact words, `>= 0.25s` pauses, or archival audio boundaries.
- **Multi-Source Scout, Archival Clips & Document Captures:**
  - Query **Pexels, Pixabay, Wikimedia Commons, Internet Archive, NASA/public-domain archives, and YouTube (`yt-dlp`)** from `visual_intent` in parallel; cache in `.media_cache/`, inspect 3 frames (`20%`, `50%`, `80%`) for relevance (`>= 7.0`), pick best active trim, or fall back to stylized `plate` (`media/plates/*`) / `2d` / `3d`. Log `media/licenses.csv`.
  - **Playwright Document Captures (`1920×1080`, `device_scale_factor=2`):** Hide `header`, `nav`, `aside`, `footer`, `.ad`, cookie/login modals; fail loudly on HTTP `>= 400`, `< 120` chars, or missing target phrase (use official PDF/Wayback render fallback on `403` bot-blocks); dim context (`~32%`); export `<mark>` `getBoundingClientRect()` to `.meta.json`.
- **Deterministic 2D, Alpha Overlays & 3D Scene Rendering (`scripts/render_scene.py`):**
  - Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric arg, zero `requestAnimationFrame` drift, offline-safe in `scenes/vendor/`).
  - Run `python scripts/render_scene.py --html <scene.html> --out <out.mp4|mov> [--alpha]` to verify `renderAt(T2) → renderAt(T1)` backward-seek determinism, export `1080p` + `640×360` QA PNGs, and encode opaque `.mp4` or transparent `.mov` (`qtrle`/`prores_ks`) overlays.
- **Storyboard Generation (`scripts/build_storyboard.py`):**
  - Phase 2: `python scripts/build_storyboard.py --mode plan` → `storyboard-plan.html`.
  - Phase 6: `python scripts/build_storyboard.py --mode full` → `storyboard.html` + `storyboard.jpg`.
- **Sync-Safe Mixing & Video Assembly (`scripts/assemble_video.py`):**
  - Distinct music stems + `archival_lead` `0 dB` speech + `broll` ambient (`-24 to -18 dB`) + `shot_id`-bound SFX + `sidechaincompress` ducking (`-18 to -24 dB` under narrator & archival speech) + stereo (`-ac 2`) `loudnorm` (`-14.5 ± 1.0 LUFS`, `TP <= -1.5 dBTP`).
  - `assemble_video.py` **pre-pads outgoing clips by `transition_dur_s`** before FFmpeg `xfade` so total video duration matches `audio/master_mix.wav` (`|video_dur - audio_dur| <= 0.15s`), composites `overlay_alpha` layers cleanly, and encodes `1920×1080` H.264 `crf 16–18`, stereo AAC `256k`.
- **Hard-Fail MP4 QA (`scripts/qa_mp4.py`):**
  - Run `python scripts/qa_mp4.py` directly on `build/candidate.mp4` (`ffprobe` stream/duration sync, `ebur128`, `silencedetect`, `select='gt(scene,0.12)'` + `shots.json` pacing verification) to emit `qa/final_mp4_strip.jpg`, `qa/qa_routing.json`, and `qa/report.md`.

---

## 2. Quantitative Acceptance Gates (Hard Pass/Fail)

1. **Two-Speed Pacing & Cadence:** Planned shot cadence matches `narrative_mode` (`6.5–19.0` shots/min; `>= 6.5/min` actual visual change or planned shots/min). Static unmoving `broll`/`still` holds `<= 6.5s` (except explicit `archival_lead`/`silent_beat` moments); evolving `2d`/`3d`/overlay anchors (`7–30s`) stage visual progress every `<= 3.5s`.
2. **Topic-Specific Visual Proof & Relevance:** `broll` + `archival` + `still` + `plate` + `doc_capture` cover `20%–65%` of runtime (`10%–75%` allowed if `hiddenindustrialgeo`-style `2d`/`3d` diagrams carry the rest); `>= 12` distinct visual assets (`2–5m`) or `>= 15–25` (`6m+`); **max `2×` reuse**; all real footage `relevance_score >= 7.0`; zero corner watermarks.
3. **Anti-PowerPoint Layout & Contrast:** Zero multi-box summary slides; max `<= 6`-word callout labels; zero consecutive duplicate `layout_archetype` static cards; zero uncropped browser chrome on `doc_capture`.
4. **Determinism & Phone-Size (`640×360`) Readability:** Backward seek `renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)`; zero colliding labels at `640×360`.
5. **Audio Integrity & Sync:** Stereo (`channels == 2`); zero `math.sin` tones; `sfx_per_min >= 2.0` (`shot_id`-bound); integrated loudness **`-13.5 to -16.5 LUFS`**, true peak **`<= -1.5 dBTP`**; **`|video_dur - audio_dur| <= 0.15s`**.
6. **Post-Encode MP4 Check:** `qa/report.md` PASS and visual inspection of `qa/final_mp4_strip.jpg` clean before promoting `final.mp4`.
