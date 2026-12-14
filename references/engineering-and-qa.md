# Engineering, Tooling & Acceptance Reference

## 1. Local Production Toolchain

Use the installed, verified local pipeline (all commands must run cleanly offline once research/media are collected):

- **Voice & Word Alignment (`scripts/tts_align.py`):**
  - When no human voiceover is supplied, synthesize narration with **`edge-tts`** (explicit voice, natural clause breaks via clean sentence punctuation and timed silence segments between beats—never cram sentences edge-to-edge).
  - Run **`faster_whisper`** (`word_timestamps=True`) on the rendered WAV/MP3 to produce exact word timestamps (`voice/timings.json`), clean `.vtt`/`.srt` cues (normalized ASCII spacing, zero unspaced em-dashes that trigger mid-word wraps), and pause intervals (`>= 0.25s`) for Stage 2/7 cut alignment.
- **Primary-Source & Social Captures (`scripts/capture_doc.py`):**
  - Use **Playwright** to capture authentic live web articles, press releases, PDFs, or social posts at `1920×1080` (`device_scale_factor=2`), then apply static contrast-gating or measured `getBoundingClientRect()` Gold `<mark>` highlights so highlighted text never overflows or clips.
- **Deterministic 2D & 3D Scene Rendering (`scripts/render_scenes.py`):**
  - Every authored HTML scene MUST expose:
    - `window.ready` (boolean or Promise resolving after fonts, textures, and 3D meshes finish loading)
    - `window.sceneDuration` (seconds)
    - **`window.renderAt(seconds)`** — strict **1-argument** deterministic frame setter (freezes `Math.random`, disables wall-clock timers/CSS transitions, derives 100% of state from `seconds`).
  - Bundle Three.js/GSAP locally inside the project (`scenes/vendor/`)—zero external network calls at capture time.
  - **Three.js Craft:** Build recognizable multi-part silhouettes (`ExtrudeGeometry`, `LatheGeometry`, tapered cylinders/wings, `.glb` assets) with `DirectionalLight` + soft `AmbientLight` + `PCFSoftShadowMap`, never primitive `BoxGeometry` crosses. Keep top `y <= 140px` clear of HUD overlap.
- **Media Inspection & Watermark Cropping (`scripts/inspect_media.py`):**
  - Crop out corner watermarks/tickers with deliberate zoom/asymmetric crop (`ffmpeg` `crop`/`scale` calculated from the watermark's actual pixel box—typically `1.12–1.22×` or edge-offset crop, never blind `1.04×`), then **render a post-crop contact strip** (`5` frames across the trimmed span) and inspect visually before clearing any clip.
- **Audio Mixing (`scripts/mix_audio.py`):**
  - Layer sourced royalty-free/CC0 music (or deliberate quiet stretches per [Craft Grammar](craft-grammar.md)) smoothly ducked (`sidechaincompress`) under narration, real foley SFX (`pop/ding/whoosh/paper/hit`) aligned to exact intra-shot visual event timestamps, and ambient B-roll audio pockets (`-24 to -18 dB` on clips where natural sound adds proof—never strip `-an` everywhere). Normalize master mix to `-14 to -16 LUFS` (`TP <= -1.5 dB`).
  - **Hard prohibition:** Zero `math.sin` / raw oscillator synthesized music loops or sine-chirp SFX.
- **Pre-Render Storyboard (`scripts/build_storyboard.py`) & Post-Encode QA (`scripts/qa_mp4.py`):**
  - Stage 6 builds `storyboard.html` + `storyboard.jpg` from rendered keyframe PNGs + cropped B-roll strips + narration cues + SFX tags **before** full video assembly.
  - Stage 7 exports `final.mp4` (`1920×1080`, `30fps` or `25fps`, H.264 `crf 16–18`, AAC `192k+`) and runs `qa_mp4.py` to extract frames directly from the encoded `.mp4`, verify `1080p` & `640×360` readability, verify zero audio clipping/silence errors, and write `qa/report.md`.

---

## 2. Quantitative Acceptance Gates (Pass/Fail)

Every finished documentary must pass ALL gates before delivery:

1. **Duration & Depth:** Matches user target (`8–12 min` default, `>= 1,100` words unless explicitly overridden as a short piece).
2. **Real-Media Diversity & Action Match:** Real moving footage + Ken Burns archival stills cover `24%–60%` of runtime; at least `8–12` distinct clips (`2–5m`) or `18+` distinct clips (`8m+`); **max `2×` reuse** per source clip; zero visible corner watermarks post-crop; 100% literal action match.
3. **Layout Diversity & Contrast:** Zero consecutive graphic shots sharing the same card/header template; zero unstyled flat Cream voids; zero `getBoundingClientRect()` highlight overflows; Aubergine text on Cream/Gold everywhere.
4. **Determinism & Phone-Size (`640×360`) Readability:** Backward seek `renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)` pixel-for-pixel; zero colliding labels, HUD overlaps, or mid-word caption wraps.
5. **Caption Clearance:** Sidecar `.vtt`/`.srt` by default; if burned, every chart axis, card border, and label sits above `y = 900px` with zero opaque box overlap.
6. **Audio Integrity:** Zero `math.sin` oscillator tones; voice clear (`-14 to -18 LUFS` range), smooth music ducks/fades, real foley SFX only on visible events, B-roll ambience preserved where appropriate.
7. **Post-Encode MP4 Check:** Final acceptance is based on frames extracted **from the final encoded `.mp4`**, recorded in `qa/report.md` alongside `storyboard.jpg` sign-off.
