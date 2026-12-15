# Specialist Skill: Motion Choreography & 3D Modeling (`motion`)

**Role:** Motion Designer & 3D Technical Artist. Ensure every 2D animation and 3D reconstruction has cinematic weight, eased choreography, and high-craft geometry—never flat low-poly slop on a bare grid.

## 1. Deterministic `window.renderAt(tSeconds)` Contract
Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric argument, zero wall-clock `setInterval`/`requestAnimationFrame` drift, zero external CDN calls—vendor GSAP/Three.js locally in `scenes/vendor/`).

## 2. 2D Motion Choreography (GSAP + SVG)
- **Eased Physics, Never Linear Slides:** Use `power2.out` / `power3.out` / `expo.out` curves for entrances, `stroke-dashoffset` for SVG route arcs and chart curves, and `tabular-nums` for rolling counters.
- **Internal Beat Cadence (`1.5–3.5s`):** Any analytical shot held `> 6s` MUST evolve internally every `1.5–3.5s` synced to `voice/timings.json` (progressive reveal, `~35%` opacity-dimming of completed steps, camera push-in, or state flip).
- **2.5D Parallax & Camera Motion:** Give maps, charts, and document desks subtle depth separation (foreground callout vs. midground subject vs. background grid/contour) rather than flat 2D slides.

## 3. High-Craft 3D Modeling (`Three.js` + Sculta + Web-Sourced `.glb`)
Never ship identical flat grid planes with primitive `BoxGeometry` crosses:
1. **Model Sourcing Priority (No-Slop 3D):**
   - **Option A — Sculta (`https://github.com/wrong-nebula/sculta`):** Use Sculta when generating bespoke procedural/sculpted 3D models so assets have clean silhouette, bevels, and topology.
   - **Option B — Web-Sourced CC0/Free `.glb`/`.gltf` Assets:** Search Sketchfab/Poly Pizza/Wikimedia/NASA 3D via `/ask` (`mode: scout`) for authentic hero props (specific aircraft, ships, buildings, terrain) and load locally via `GLTFLoader`.
   - **Option C — Custom Multi-Part Three.js:** If neither satisfies, craft detailed multi-part geometry (`ExtrudeGeometry`, `LatheGeometry`, compound silhouettes, terrain heightmaps, architectural blocks) with distinct materials.
2. **Cinematic 3D Camera & Lighting:**
   - Vary camera choreography per shot: slow dolly-in, low-angle hero sweep, orthographic top-down-to-perspective tilt, or rack-focus—never repeat the exact same static isometric angle across consecutive 3D shots.
   - Use 3-point or directional sun + hemisphere/ambient lighting with `PCFSoftShadowMap`, atmospheric fog/horizon depth, and topic-matched materials (matte clay like `fern`, dark slate/glowing vectors like `wendover`, or clean studio light like `hiddenindustrialgeo`).
