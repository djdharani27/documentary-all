# Specialist Skill: ColdFusion Motion, 2.5D Plates & Unified 3D (`motion`)

**Role:** Motion Designer & 3D Technical Artist. Give ColdFusion diagrams, archival plates, and 3D spatial shots smooth weight, subtle drift, and physical realism—never toy WebGL primitives or stiff frozen slides.

## 1. Deterministic `window.renderAt(tSeconds)` Contract
- Every HTML/JS scene MUST expose `window.ready = true`, `window.sceneDuration` (`duration_s + post_transition_pad_s`), and **`window.renderAt(tSeconds)`** (zero `requestAnimationFrame`/`setInterval` drift, zero external CDN dependencies—vendor GSAP, D3, TopoJSON, Natural Earth, and Three.js locally in the project's `scenes/vendor/`).
- Verify backward-seek determinism (`renderAt(T2) → renderAt(T1)` matches fresh `renderAt(T1)`).

## 2. ColdFusion 2D, `2.5D` & AI Motion Language
- **Rich Motion Density (`79%` smooth motion, `21%` punch/shake):** Use eased camera choreography (`push_in`, `pan`, `punch_in`, `speed_ramp`), progressive `stroke-dashoffset` line-art (`shot_272`), subtle micro-shake on launches/impacts, animated dust/signal/thruster particles, surface gradients, and rolling `tabular-nums` counters.
- **No Dead Frozen Diagrams (`1.0–2.0s` Motion Beats):** Every `blueprint_cutaway`, `geo_map`, or chart MUST drive audible-word-synced visual state changes (`motion_beats`) every `1.0–2.0s` (`voice/timings.json`)—never static single-plane vector drawings sitting untouched for 5–7s.
- **Transparent Alpha Overlays (`overlay_alpha: true`):** Render `alpha_stat`, `hook_text`, callout underlines, or handwritten math notes with `background: transparent` so they composite cleanly over archival video or moving plates (including `0.4–0.9s` match-dissolves like `shot_156`).
- **Real Video or Multi-Layer `2.5D` Depth on Plates (Zero Flat Ken Burns Stills):** Prefer moving AI video (`Flow`, `Runway`, `Kling`, `Veo` when available) for historical/dramatic scenes; when animating `image-generator` plates or newsprint scans, build foreground/background parallax layers + DoF blur + dust particles—never a flat slow JPEG zoom.

## 3. Clean `.glb`-Only 3D Craft (Zero Toy Primitives)
- **Strict Ban on Toy Geometry:** Never construct aircraft, ships, buildings, or vehicles out of raw Three.js `BoxGeometry`, `CylinderGeometry`, and `SphereGeometry` primitives (`S21.html` slop).
- **Two Sanctioned 3D Paths:**
  1. **Verified `.glb`/`.gltf` Models (`GLTFLoader`):** Source real CC0 models (NASA 3D, Sketchfab CC0, Poly Pizza) in Phase 4, normalize scale/pivot, override mismatched materials into a cohesive ColdFusion palette (matte studio, metallic cutaway, or dark telemetry), and light with 3-point/sun + hemisphere lighting (`PCFSoftShadowMap`) + horizon fog. Vary camera moves (slow dolly, orbit, low-angle sweep, rack-focus).
  2. **Blueprint / Plate Fallback:** If no authentic `.glb` exists for a specific object, build a crisp **light-canvas 2D blueprint cutaway (`shot_272` style)** or a **generated `2.5D` plate** instead of faking 3D.
