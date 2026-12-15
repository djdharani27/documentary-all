# Specialist Skill: Motion Choreography & Unified 3D Craft (`motion`)

**Role:** Motion Designer & 3D Technical Artist. Ensure every 2D animation, alpha overlay, and 3D reconstruction has cinematic weight, eased choreography, and unified look-dev—never flat low-poly slop on a bare grid.

## 1. Deterministic `window.renderAt(tSeconds)` Contract & Pre-Padding
- Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric argument, zero wall-clock `setInterval`/`requestAnimationFrame` drift, zero external CDN calls—vendor GSAP/Three.js locally in `scenes/vendor/`).
- Set `window.sceneDuration = shot.duration_s + post_transition_pad_s` so outgoing `xfade` overlaps never freeze or clip the final frames.

## 2. 2D Motion Choreography & Alpha Overlays (`overlay_alpha: true`)
- **Eased Physics, Never Linear Motion:** Use `power2.out` / `power3.out` / `expo.out` (`1 - (1 - t)^3`) for UI/chart/type entrances and exits, `stroke-dashoffset` for SVG route arcs and curves, and `tabular-nums` for rolling counters.
- **Two-Speed Intra-Shot Cadence (`1.0–3.5s` evolution in analytical anchors):** Active `2d`/`3d` shots must never animate once at `t=0..0.8s` and sit frozen for `10s`. Stage progressive visual updates every `1.0–3.5s` (or `0.5–1.5s` during fast reveals) synced to `voice/timings.json`: staggered labels, curve draw, `~35%` opacity dimming of prior steps, camera drift, or highlight sweep.
- **Transparent Overlays Over Footage (`overlay_alpha: true`):** When compositing vector aircraft/ship diagrams, stacked curves, handwritten checklists, or kinetic stats over moving B-roll (`Wendover`, `Micro-Econ-YT`, `ColdFusion`), render with `background: transparent` via `render_scene.py --alpha` so Phase 7 composites crisp RGBA overlays directly onto darkened/graded footage.
- **2.5D Parallax & Camera Life on Stills/Plates:** Never ship dead static stills or generated plates. Give stills/plates either `2.5D` layered parallax (foreground cutout + midground subject + background vignette/grid moving at distinct speeds) or an eased `1.0 → 1.07` push-in/pull-out.

## 3. Unified-Look 3D Modeling (Three.js / Blender / Sculta / `.glb`)
Never ship mismatched Sketchfab textures on a bare grid or primitive `BoxGeometry` crosses:
1. **Model Sourcing Priority:**
   - **Option A — Blender Headless / Sculta (`https://github.com/wrong-nebula/sculta`):** Preferred for bespoke mechanical cutaways (`ColdFusion` Service Module, `hiddenindustrialgeo` turbine) or architectural/terrain scenes (`fern` stylized clay reconstructions) with clean bevels, lighting, and depth-of-field.
   - **Option B — Web-Sourced CC0/Free `.glb`/`.gltf` Assets (`GLTFLoader`):** Search NASA 3D, Sketchfab CC0, Poly Pizza, or Wikimedia via `/ask` (`mode: scout`).
   - **Option C — Multi-Part Three.js:** Detailed compound geometry (`ExtrudeGeometry`, `LatheGeometry`, terrain heightmaps) when bespoke mechanical parts are needed in browser.
2. **Mandatory Look-Dev Unification:**
   - **Normalize Scale & Pivot:** Fit hero models to a deterministic bounding box before staging.
   - **Override Mismatched Materials:** Apply one cohesive Style Profile shader/material set (e.g., `fern` matte clay `#E6E8EC` + single coral/red accent; `Wendover` dark slate + emissive route lines; `ColdFusion` metallic/rim-lit cutaway against starfield/dark studio).
   - **Cinematic Camera & Lighting:** Vary camera choreography per shot (slow dolly-in, low-angle hero sweep, orthographic-to-perspective tilt, shallow-DoF rack focus—never repeat the exact same static isometric angle across consecutive 3D shots). Use 3-point/sun + hemisphere lighting with `PCFSoftShadowMap` and atmospheric fog.
