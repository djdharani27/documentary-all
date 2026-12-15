# Phase 5: Bespoke Light-Canvas Blueprints, Maps, 3D & Storyboard Previews

- **Subagent Role:** Motion Graphics & 3D Technical Artist
- **Inputs:** `brief-ledger.md`, `shots.json`, `voice/timings.json`, `media/docs/*.png`, `media/plates/*.png`, `media/models/*.glb`, `research/claims.csv`
- **Skills & References:** [Infographics](../skills/infographics.md), [Motion & 3D](../skills/motion.md), [VFX](../skills/vfx.md), [Palette & Layout](../references/palette-and-layout.md), [Contracts](../references/contracts.md)
- **Outputs:** Bespoke HTML/JS scenes (`scenes/*.html`), determinism checks, preview keyframes (`qa/*_1080p.png`, `qa/*_640x360.png`)
- **Next:** [06 — Storyboard & Approval](06-storyboard.md)

## Execution Instructions

1. **Design Every Scene Originally (Zero Template Slop):**
   - **Never copy-paste one shared CSS card/`pill` template across the film.** Design each scene cleanly for its exact information need using ColdFusion's **3 coordinated visual registers** ([Palette & Layout](../references/palette-and-layout.md)):
     - **Light-Canvas Technical Blueprint (`shot_272` style):** Clean white/warm-paper ground (`#F7F8FA` / `#FAF7F2`), crisp dark ink technical line-art (`#1A232E`), muted blue (`#3B7A8C`) & coral/pink (`#D94E41` / `#E06B6B`) failure fills, thin leader arrows, progressive pointer reveals, `NOT TO SCALE` / telemetry annotations.
     - **Tilted/Highlighted Newsprint & Filings:** Composite chrome-stripped `.png` + `.meta.json` `<mark>` box on a warm paper/archival surface with gentle `2.5D` drift and amber `#F4D03F` marker sweep (`Le Monde` style).
     - **Dark Chapter Cards & Spatial 3D:** Condensed uppercase italic white display type (`THE MISSION`, `THE IMPOSSIBLE CHALLENGE`, `AFTERMATH`) on subtle grain/dark ground, or unified-material `.glb` 3D scenes with `PCFSoftShadowMap` + 3-point lighting + varied camera sweeps.
   - **Real Maps & Real Charts (Offline Libraries):** Download/vendor `d3`, `topojson-client`, Natural Earth country TopoJSON, `gsap`, and `three.min.js` + `GLTFLoader` locally inside the **project's** `scenes/vendor/` directory so maps always show real coastlines/borders and charts always show real axes, ticks, and `tabular-nums` (never 4 dots on a blank grid or bare Bezier lines).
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
