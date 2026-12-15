# Engineering, Tooling & Acceptance Reference

## 1. Local + Colab Production Toolchain

- **Voice Synthesis & Word Alignment (`scripts/tts_align.py`):**
  - **Primary (Google Colab `Qwen3-TTS-12Hz-1.7B-VoiceDesign`):** Use `colab new -s tts --gpu T4`, `colab install -s tts qwen-tts soundfile`, run `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` (`float16`, `sdpa`, fixed seed, locked Prompt B from `audio.md`) **chunked by beat/paragraph**, download WAVs, stitch with exact beat pauses (`0.40–0.75s`), and **immediately run `colab stop -s tts`**.
  - **Secondary / Fallback:** `--engine colab-f5` (`F5-TTS` cloning), `--engine edge-tts`, or `--audio` for human narration.
  - **Alignment:** Run **`faster_whisper`** (`word_timestamps=True`) to produce `voice/timings.json`, clean `voice/narration.vtt`, and pause intervals (`>= 0.25s`).
- **Chrome-Stripped Primary-Source Captures (`scripts/capture_doc.py`):**
  - Playwright (`1920×1080`, `device_scale_factor=2`) with automatic DOM chrome removal (`nav`, `header`, `aside`, `footer`, cookie/login modals), tight element/paragraph cropping, optional contrast-gating (`--dim-context`), and DOM-measured `<mark>` highlight support.
- **Deterministic 2D & 3D Scene Rendering (`scripts/render_scenes.py`):**
  - Every HTML scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(seconds)`** (1-arg deterministic setter, local vendored GSAP/Three.js in `scenes/vendor/`).
  - Pass **`--colab`** (`colab new -s render --gpu T4`) to offload heavy Three.js / WebGL / Sculta / FFmpeg rendering to a free Colab T4 GPU when local rendering is slow, stopping the session automatically in `finally:`.
  - **3D Craft (`motion.md`):** Use **Sculta** (`https://github.com/wrong-nebula/sculta`) or web-sourced CC0 `.glb`/`.gltf` assets (loaded via `GLTFLoader`) or detailed multi-part Three.js geometry with varied camera choreography and `PCFSoftShadowMap`.
- **Media Inspection & Watermark Cropping (`scripts/inspect_media.py`):**
  - Calculate exact crop/zoom (`1.12–1.25×` or edge-offset) to remove corner watermarks/tickers, render post-crop 5-frame contact strips, and inspect visually.
- **Multi-Cue Audio Mixing (`scripts/mix_audio.py`):**
  - Support **multi-cue music timelines** (`--music-cues audio/music_cues.json` with act/tone segments and intentional dry stretches) or single-bed fallback, `sidechaincompress` ducking under voice, `6–13 SFX/min` via `--sfx-json`, and `-14 to -16 LUFS` (`TP <= -1.5 dB`) normalization. Zero `math.sin` synthesis.
- **Video Assembly & Hard-Fail MP4 QA (`scripts/assemble_video.py`, `scripts/qa_mp4.py`):**
  - `assemble_video.py` supports subtle color-grade matching (`grade`), B&W archival (`bw`), Ken Burns (`2–7%`), brisk dissolves/blurs (`<= 0.45s`), and optional `.vtt` burning (`y >= 920px`).
  - `qa_mp4.py` extracts midpoint frames directly from `final.mp4` into `qa/final_mp4_strip.jpg` and **exits non-zero** if any quantitative gate fails.

---

## 2. Quantitative Acceptance Gates (Hard Pass/Fail)

1. **Pacing & Cut Density:** `cuts_per_min` between **`8.0` and `18.0`**; zero static `broll`/`still` shots `> 6.5s`; median shot duration `<= 6.0s`.
2. **Topic-Specific Real Media:** Real `broll` + `still` + `doc_capture` cover `25%–60%` of runtime; **`>= 25` distinct clips/stills** for `6m+` films (`>= 12` for `2–5m`); **max `2×` reuse** per source; zero corner watermarks.
3. **Anti-PowerPoint Layout & Contrast:** Zero multi-box summary slides; max `<= 6`-word callout labels; zero consecutive duplicate `layout_archetype` cards; zero uncropped browser chrome on `doc_capture`.
4. **Determinism & Phone-Size (`640×360`) Readability:** Backward seek `renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)`; zero colliding labels or HUD overlaps.
5. **Audio Integrity:** Zero `math.sin` tones; `sfx_per_min >= 5.0` (target `6–13/min`); integrated loudness `-13.5 to -16.5 LUFS`, true peak `<= -1.0 dBTP`.
6. **Post-Encode MP4 Check:** Visual inspection of `qa/final_mp4_strip.jpg` + `qa/report.md` passing with exit code `0`.
