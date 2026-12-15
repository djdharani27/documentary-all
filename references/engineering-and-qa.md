# Engineering, Tooling & Acceptance Reference

## 1. Local + Colab Production Toolchain

- **Voice Synthesis & Word Alignment:**
  - **Primary (Google Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign`):** `colab new -s tts --gpu T4`, install `qwen-tts soundfile`, strip `[VISUAL]`/`[LOOP]` tags, normalize symbols (`₹`, `$`, `%`) into spoken words, synthesize chunked by beat/paragraph (`float16`, `sdpa`, fixed seed, locked Prompt B from `audio.md`), stitch honoring `[PAUSE: Xs]` markers (`0.40–0.75s` beat pauses, `1.2–2.2s` pre-reveal pauses, `1.5–2.5s` act breaks), and **immediately run `colab stop -s tts`**.
  - **Secondary / Fallback:** `F5-TTS` cloning, `Kokoro`, `edge-tts`, or human VO.
  - **Alignment & Captions:** Run `faster_whisper` (`word_timestamps=True`) to produce `voice/timings.json` (words + pauses `>= 0.25s`), `voice/narration.vtt`, and styled `voice/narration.ass` (`PlayResY=1080`, `MarginV=64`, `#F4D03F` keyword highlights). Anchor `shots.json` cuts to exact words or `>= 0.25s` pauses.
- **Multi-Source B-Roll Scout & Primary-Source Captures:**
  - Query **Pexels, Pixabay, Wikimedia Commons, Internet Archive, and YouTube CC (`yt-dlp`)** from each line's `visual_intent` in parallel (one failure never blocks the rest); cache in `.media_cache/`, sample 3 frames (`20%`, `50%`, `80%`) for vision relevance (`>= 7.0`), pick best `2–4s` window (never `trim=0` slates), fall back to `2d` infographic if unmatched, and log `media/licenses.csv`.
  - **Playwright Document Captures (`1920×1080`, `device_scale_factor=2`):** Hide `header`, `nav`, `aside`, `footer`, `.ad`, cookie/login modals; fail loudly on HTTP `>= 400`, `< 120` chars, or missing target phrase; dim context (`~32%`); export `<mark>` `getBoundingClientRect()` to `.meta.json`; animate zoom-to-line + highlight sweep + `<= 6`-word callout.
- **Deterministic 2D & 3D Scene Rendering:**
  - Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric arg, zero `requestAnimationFrame` drift, offline-safe). Render via Playwright/Chromium (or Colab T4 GPU for heavy WebGL).
  - **3D Craft (`motion.md`):** Use **Sculta**, CC0 `.glb`/`.gltf` models (`GLTFLoader`), or multi-part Three.js geometry with `PCFSoftShadowMap` and varied camera choreography.
- **Multi-Cue Stereo Mixing & Video Assembly (FFmpeg):**
  - Distinct music stems per act + `sidechaincompress` ducking (`-18 to -24 dB`) + `shot_id`-bound SFX (`6–13/min`, zero `math.sin`) + stereo (`-ac 2`) `loudnorm` (`-14 to -16 LUFS`, `TP <= -1.5 dBTP`).
  - `1920×1080`, H.264 `crf 16–18`, stereo AAC `256k`, color-grade match, default eased push-ins (`1.0→1.07`) on stills, `speed`/`punch_in` accents, `overlay_badge` tags (`8–26`), transitions (`dissolve`, `blur`, `slide`, `whip_pan`, `zoom`, `wipe`, `flash`, `dip_black`, `<= 0.45s`).
- **Hard-Fail MP4 QA (FFmpeg + `ffprobe`):**
  - Run directly on `build/candidate.mp4` (`select='gt(scene,0.22)'`, `ebur128=peak=true`, `silencedetect=noise=-35dB:d=0.4`, `ffprobe`), extract `qa/final_mp4_strip.jpg`, and emit `qa/qa_routing.json` + `qa/report.md` routing failures back to the owning phase before promoting to `final.mp4`.

---

## 2. Quantitative Acceptance Gates (Hard Pass/Fail)

1. **Pacing & Actual MP4 Cut Density:** Actual MP4 detected cuts `>= 7.5/min` (planned `8.0–18.0/min`); max gap between scene cuts `<= 12.0s`; zero static `broll`/`still` holds `> 6.5s`; median shot duration `<= 6.0s`.
2. **Topic-Specific Real Media & Relevance:** Real `broll` + `still` + `doc_capture` cover `25%–60%` of runtime; **`>= 25` distinct clips/stills** (`6m+`) or `>= 12` (`2–5m`); **max `2×` reuse**; all `broll`/`still` `relevance_score >= 7.0`; zero corner watermarks.
3. **Anti-PowerPoint Layout & Contrast:** Zero multi-box summary slides; max `<= 6`-word callout labels; zero consecutive duplicate `layout_archetype` cards; zero uncropped browser chrome on `doc_capture`.
4. **Determinism & Phone-Size (`640×360`) Readability:** Backward seek `renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)`; `0.5–1.5s` intra-shot visual changes; zero colliding labels.
5. **Audio Integrity:** Stereo (`channels == 2`); zero `math.sin` tones; `sfx_per_min >= 5.0` (`shot_id`-bound); integrated loudness `-13.5 to -16.5 LUFS`, true peak `<= -1.0 dBTP`.
6. **Post-Encode MP4 Check:** `qa/report.md` PASS and visual inspection of `qa/final_mp4_strip.jpg` clean before promoting `final.mp4`.
