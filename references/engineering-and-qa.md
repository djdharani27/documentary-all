# Engineering, Tooling & Acceptance Reference

Keep `/all` pure Markdown—write any temporary per-project render/build helpers inside the **project's** own `build/` directory, never inside `/all`.

## 1. Local + Colab ColdFusion Production Workflow

- **Narration & Ground-Truth Alignment (Phase 3):**
  - **Voice:** Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign` / `F5-TTS` (`colab new -s tts --gpu T4` → synthesize `1–3` sentence chunks with fixed seed → `15–30 ms` crossfade joins → `colab stop -s tts`), or local `Kokoro` / `edge-tts` / human VO.
  - **Alignment:** Run `faster_whisper` (`word_timestamps=True`) and reconcile timestamps against `script.md` ground-truth words so proper nouns/acronyms never break `cut_word` matching. Generate `voice/timings.json`, `voice/narration.vtt`, and `voice/narration.ass` (with italic bottom captions for archival broadcasts).
- **Archival Media, Plates & Chrome-Stripped Docs (Phase 4):**
  - **Archival Scouting:** Use `/ask` (`mode: scout`), `yt-dlp`, Wikimedia, Internet Archive, and NASA/public archives. Extract 3–5 frame contact strips (`media/inspect/*_strip.jpg`) and reject black pillarbox bars, baked-in date stamps, corner watermarks, `< 720p` upscales, or wrong-subject logos.
  - **Generated Plates (`media/plates/*`):** Use `image-generator` for dramatic/historical scenes where real footage doesn't exist.
  - **Playwright Document Captures (`1920×1080`, `device_scale_factor=2`):** Hide `header`, `nav`, `aside`, `footer`, `.ad`, `[role="banner"]`, `[role="navigation"]`, and cookie/login modals; fail loudly on HTTP `>= 400`, `< 120` chars, or missing phrase (use `pypdfium2` PDF / archive render fallback on `403` bot-blocks); export `<mark>` `getBoundingClientRect()` to `.meta.json`.
- **Bespoke Light-Canvas Blueprints, Maps & 3D (Phase 5 & 7):**
  - Vendor offline JS/GIS assets (`d3`, `topojson-client`, Natural Earth `countries-110m.json`, `gsap`, `three.min.js`, `GLTFLoader`) inside the **project's** `scenes/vendor/` via `npm` so scenes never fail offline and maps always have real borders/relief.
  - Every HTML scene MUST expose `window.ready`, `window.sceneDuration` (`duration_s + post_transition_pad_s`), and `window.renderAt(tSeconds)` (zero `requestAnimationFrame` drift).
  - **Two-Pass Render Split:** Phase 5 verifies backward-seek determinism (`renderAt(T2) → renderAt(T1)`) and exports fast `1080p` + `640×360` preview PNGs for Phase 6 storyboard approval; full multi-frame `.mp4` / alpha ProRes 4444 `.mov` encoding happens in Phase 7 **after** `storyboard_approved: true`.
- **Stereo ColdFusion Mix & Sync-Safe FFmpeg Assembly (Phase 7):**
  - Combine narrator VO + `0 dB` `archival_lead` speech + B-roll ambience (`-24 to -18 dB`) + distinct per-act electronic score cues (`sidechaincompress` ducked `-18 to -24 dB` under speech, with dry climax silence drops `< -35 dB`) + `shot_id`-bound micro-SFX → stereo (`-ac 2`) `loudnorm` (`-15.5 ± 1.5 LUFS`, `TP <= -1.5 dBTP`).
  - **Mandatory `xfade` Pre-Padding:** Extend outgoing clips by `transition_dur_s` before chaining FFmpeg `xfade` (process in cut-bounded batches so FFmpeg memory stays bounded) and encode `1920×1080` H.264 `crf 16–18`, stereo AAC `256k`, `48000 Hz`.
- **Direct MP4 Diagnostics + Per-Shot Visual Audit (Phase 7):**
  - Run `ffprobe`, `ebur128`, `silencedetect`, `cropdetect`, and `select='gt(scene,0.12)'` directly on `build/candidate.mp4`, extract `qa/final_mp4_strip.jpg`, inspect every shot visually into `qa/visual_audit.json`, and write `qa/qa_routing.json` + `qa/report.md`.

---

## 2. Quantitative & Visual Acceptance Gates (Hard Pass/Fail)

1. **Approval Lock:** `brief-ledger.md` MUST have `storyboard_approved: true` before Phase 7 executes (unless pre-authorized).
2. **ColdFusion Two-Speed Pacing:** `10–16` shots/min overall (`15–19/min` in crisis bursts; `8–11/min` in explanation/emotional valleys); zero unmotivated static holds `> 6.5s` (unless `archival_lead` / `silent_beat` or evolving `light_blueprint` / `spatial_3d` changing every `1.0–3.5s`).
3. **Light-First & Anti-Slop Quality:** `>= 35%` bright archival/newsprint/light-blueprint frames; zero toy primitive 3D vehicles/buildings; zero 4-dots-no-map graphics; zero multi-box PowerPoint `.pill` slides; zero consecutive duplicate static layouts.
4. **Verbatim Data Parity:** Every figure/date/name in `script.md` and HTML scenes matches `research/claims.csv` verbatim.
5. **Audio Integrity & Sync:** Stereo (`channels == 2`); distinct music stem paths across acts; zero `math.sin` tones; `shot_id`-bound SFX (`>= 2.0/min`); integrated loudness **`-13.5 to -18.5 LUFS`**, true peak **`<= -1.5 dBTP`**; **`|video_dur - audio_dur| <= 0.15s`**.
6. **Per-Shot Visual Audit (`qa/visual_audit.json`):** 100% of shots inspected on `qa/final_mp4_strip.jpg` and marked `true` across `chrome_free`, `no_watermark`, `no_pillarbox`, `subject_matches_narration`, `not_powerpoint_card`, and `numbers_match_claims` before promoting `build/candidate.mp4` to `final.mp4`.
