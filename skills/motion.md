# Specialist Skill: Motion Choreography & 3D Modeling (`motion`)

**Role:** Motion Designer & 3D Technical Artist. Ensure every 2D animation and 3D reconstruction has cinematic weight, eased choreography, and high-craft geometry—never flat low-poly slop on a bare grid.

## 1. Deterministic `window.renderAt(tSeconds)` Contract
Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric argument, zero wall-clock `setInterval`/`requestAnimationFrame` drift, zero external CDN calls—vendor GSAP/Three.js locally in `scenes/vendor/`).

## 2. 2D Motion Choreography (GSAP + SVG)
- **Eased Physics, Never Linear Motion:** Use `power2.out` / `power3.out` / `expo.out` (`1 - (1 - t)^3`) for all UI/chart/type entrances and exits, `stroke-dashoffset` for SVG route arcs and chart curves, and `tabular-nums` for rolling counters. Linear interpolation is banned except for continuous slow camera drifts.
- **REA Intra-Shot Cadence (`0.5s–1.5s`, zero frozen holds):** `/REA` channels average a visual change every `0.48–0.50s` inside active motion shots. Every 2D/3D shot—regardless of length—MUST stage micro-beats every `0.5–1.5s` synced to `voice/timings.json` (staggered label pops, curve draw, `~35%` opacity-dimming of prior steps, camera drift, or highlight sweep). Never animate once at `t=0..0.8s` and freeze for the rest of the shot.
- **2.5D Parallax & Camera Life on Stills/Flat Footage:** Never ship dead static stills or flat tripod clips. Give stills and archival photos either a `2.5D` layered parallax (foreground cutout + midground subject + background vignette/grid moving at distinct speeds) or an eased `1.0 → 1.07` push-in/pull-out (`assemble_video.py` enforces default push-in on all stills and supports `ken_burns` crop-push on flat `broll`).

## 3. High-Craft 3D Modeling (`Three.js` + Sculta + Web-Sourced `.glb`)
Never ship identical flat grid planes with primitive `BoxGeometry` crosses:
1. **Model Sourcing Priority (No-Slop 3D):**
   - **Option A — Sculta (`https://github.com/wrong-nebula/sculta`):** Use Sculta when generating bespoke procedural/sculpted 3D models so assets have clean silhouette, bevels, and topology.
   - **Option B — Web-Sourced CC0/Free `.glb`/`.gltf` Assets:** Search Sketchfab/Poly Pizza/Wikimedia/NASA 3D via `/ask` (`mode: scout`) for authentic hero props (specific aircraft, ships, buildings, terrain) and load locally via `GLTFLoader`.
   - **Option C — Custom Multi-Part Three.js:** If neither satisfies, craft detailed multi-part geometry (`ExtrudeGeometry`, `LatheGeometry`, compound silhouettes, terrain heightmaps, architectural blocks) with distinct materials.
2. **Cinematic 3D Camera & Lighting:**
   - Vary camera choreography per shot: slow dolly-in, low-angle hero sweep, orthographic top-down-to-perspective tilt, or rack-focus—never repeat the exact same static isometric angle across consecutive 3D shots.
   - Use 3-point or directional sun + hemisphere/ambient lighting with `PCFSoftShadowMap`, atmospheric fog/horizon depth, and topic-matched materials (matte clay like `fern`, dark slate/glowing vectors like `wendover`, or clean studio light like `hiddenindustrialgeo`).
