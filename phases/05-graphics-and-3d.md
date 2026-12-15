# Phase 5: Bespoke Light-Canvas Blueprints, Maps, 3D & Storyboard Previews

- **Subagent Role:** Motion Graphics & 3D Technical Artist
- **Inputs:** `brief-ledger.md`, `shots.json`, `voice/timings.json`, `media/docs/*.png`, `media/plates/*.png`, `media/models/*.glb`, `research/claims.csv`
- **Skills & References:** [Infographics](../skills/infographics.md), [Motion & 3D](../skills/motion.md), [VFX](../skills/vfx.md), [Palette & Layout](../references/palette-and-layout.md), [Contracts](../references/contracts.md)
- **Outputs:** Bespoke HTML/JS scenes (`scenes/*.html`), determinism checks, preview keyframes (`qa/*_1080p.png`, `qa/*_640x360.png`)
- **Next:** [06 — Storyboard & Approval](06-storyboard.md)

## Execution Instructions

1. **Design Every Scene Originally with Depth, Motion & VFX Polish (Zero Flat Templates):**
   - **Never copy-paste one shared CSS card/`pill` template across the film.** Design each scene cleanly using ColdFusion's **3 coordinated visual registers** ([Palette & Layout](../references/palette-and-layout.md)):
     - **Shaded Light-Canvas Blueprints (`shot_272` style):** Clean white/warm-paper ground (`#F7F8FA` / `#FAF7F2`), crisp dark ink technical line-art (`#1A232E`), layered panel shading/depth, muted blue (`#3B7A8C`) & coral (`#D94E41` / `#E06B6B`) failure fills, **animated particle flow / thruster pulses**, **rolling `tabular-nums` counters**, and **word-synced callouts (circles, underlines, leader arrows)** timed to `emphasis_words` in `voice/timings.json`.
     - **Live-Animated Tilted Newsprint (`Le Monde` style):** Composite clean cropped document `.png` + `.meta.json` `<mark>` coordinates on warm textured paper with subtle **depth-of-field tilt blur** (sharp on target line, soft edges), **animated amber `#F4D03F` highlighter sweep**, and animated red underline/circle callouts.
     - **Dark Chapter Cards, Atmospheric VFX & Spatial 3D:** Condensed uppercase italic white display type on dark radial grain with **subtle bloom/glow**, **dust/ember particles**, **light leaks** on transitions, **camera micro-shake / axial punch-in zooms** on crisis impacts, or unified-material `.glb` 3D scenes with `PCFSoftShadowMap` + 3-point lighting + varied camera sweeps.
   - **Safe Zones (`10%` Title/HUD, Bottom `15–20%` Clear):** Keep all watermarks, corner badges, lower thirds, and callouts inside `x: 96–1824 px`, `y: 86–900 px` (`16:9`)—never `3%` from screen edges.
   - **Real Maps & Real Charts (Offline Libraries):** Vendor `d3`, `topojson-client`, Natural Earth country TopoJSON, `gsap`, and `three.min.js` + `GLTFLoader` locally in `scenes/vendor/`.
   - **Exact Number Parity:** Every number rendered inside any HTML/SVG scene MUST match `research/claims.csv` and `script.md` verbatim.

2. **Deterministic Contract & Pre-Padding:**
   - Every HTML scene MUST expose `window.ready = true`, `window.sceneDuration` (`shot.duration_s + post_transition_pad_s` for outgoing dissolves/fades), and **`window.renderAt(tSeconds)`** (zero `requestAnimationFrame`/`setInterval` drift).
   - Support transparent backgrounds (`background: transparent`) whenever `overlay_alpha: true` is used to float diagrams, handwritten notes, or telemetry over archival/B-roll video.

3. **Fast Preview Pass & Determinism Verification (Before Full Video Render):**
   - To deliver a complete visual storyboard quickly **before** committing to full multi-thousand-frame video rendering:
     - Run Playwright on every scene to verify `window.ready === true` and **backward-seek determinism** (`renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)`).
     - Export **preview keyframes** (`t=mid`, plus `t=end` for reveals) at `1080p` and `640×360` (`qa/<shot_id>_1080p.png`, `qa/<shot_id>_640x360.png`).
     - Visually inspect **every `640×360` PNG** via `read_file` to verify zero label collisions, zero toy primitives, zero PowerPoint pill-lists, and crisp phone-size readability.
   - *(Full frame-by-frame `.mp4` / alpha `.mov` encoding of HTML scenes runs in Phase 7 **after** the user approves the Phase 6 storyboard.)*

## Handoff Gate

Confirm every `light_blueprint`, `archival_doc`, `plate_25d`, `spatial_3d`, and `chapter_card` scene passes determinism checks, matches `research/claims.csv` numbers verbatim, and has inspected `1080p` + `640×360` preview PNGs in `qa/`.
