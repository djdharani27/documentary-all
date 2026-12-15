# Phase 5: Bespoke 2D, Maps & No-Slop 3D Scenes

- **Subagent Role:** Motion Graphics & 3D Engineer
- **Inputs:** `brief-ledger.md`, `shots.json`, `voice/timings.json`, `media/docs/*.png`, `research/claims.csv`
- **Skills & References:** [Motion & 3D Skill](../skills/motion.md), [Infographics Skill](../skills/infographics.md), [Palette & Layout](../references/palette-and-layout.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `graphics/2d/*.html`, `graphics/3d/*.html`, `scenes/renders/*.mp4` + `qa/*_1080p.png` + `qa/*_640x360.png`
- **Next:** [06 — Storyboard Gate](06-storyboard.md)

## Execution Instructions

1. **Deterministic Contract & Topic Theme:**
   - Design bespoke scenes modeled on the topic's chosen Style Profile in `brief-ledger.md` and `palette-and-layout.md`—no locked boilerplate template. Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric argument, zero wall-clock `requestAnimationFrame`/`setInterval` drift).
2. **Anti-PowerPoint 2D & Cartography (`infographics.md` + `motion.md`):**
   - **1 focal idea per cut**, max `1–2` short callouts (`<= 6` words each), **zero multi-box summary slides**.
   - Use eased GSAP/SVG motion (`power2.out`/`expo.out`, `stroke-dashoffset`, `tabular-nums`, `~35%` opacity-dimming on prior steps) synced to `voice/timings.json`. Stage an internal visual change every **`0.5–1.5s`** (`/REA` cadence) so no graphic sits frozen.
3. **No-Slop 3D Craft (`motion.md`):**
   - Source hero 3D models via **Sculta** (`https://github.com/wrong-nebula/sculta`) or web-searched CC0 `.glb`/`.gltf` assets (via `/ask`), or build detailed multi-part Three.js geometry with distinct materials, 3-point/directional lighting (`PCFSoftShadowMap`), and varied camera choreography (dolly, orbit, low-angle sweep, rack-focus)—never identical flat isometric grids.
4. **Render & Backward-Seek Determinism Check:**
   - Render scenes with Playwright/Chromium (or offload heavy WebGL to a Colab T4 GPU), verify backward seek `renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)`, export `1080p` + `640×360` PNGs, inspect `640×360` PNGs (`read_file`), and encode `.mp4` clips to `scenes/renders/`.

## Handoff Gate

Confirm every `2d` and `3d` shot has a rendered `.mp4` in `scenes/renders/`, matching `1080p` and `640×360` QA PNGs, verified backward-seek determinism, zero boxed PowerPoint slides, and zero label collisions at `640×360`.
