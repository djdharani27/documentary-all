# Phase 5: Bespoke 2D, Alpha Overlays, Maps & Unified-Look 3D Scenes

- **Subagent Role:** Motion Graphics & 3D Engineer
- **Inputs:** `brief-ledger.md`, `shots.json`, `voice/timings.json`, `media/docs/*.png`, `media/plates/*.png`, `research/claims.csv`
- **Skills & References:** [Motion & 3D Skill](../skills/motion.md), [Infographics Skill](../skills/infographics.md), [Palette & Layout](../references/palette-and-layout.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `graphics/2d/*.html`, `graphics/3d/*.html`, `scenes/renders/*.mp4` (or alpha `.mov`/`.webm` overlays), `qa/*_1080p.png`, `qa/*_640x360.png`
- **Next:** [06 — Storyboard Gate](06-storyboard.md)

## Execution Instructions

1. **Deterministic Contract & Topic Theme:**
   - Design bespoke scenes modeled on the chosen Style Profile in `brief-ledger.md` and `palette-and-layout.md`. Every HTML/JS scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric argument, zero wall-clock `requestAnimationFrame`/`setInterval` drift, vendored offline dependencies in `scenes/vendor/`).
   - **Pre-Pad for Transitions:** Set `window.sceneDuration` = `shot.duration_s + post_transition_pad_s` (for any outgoing `xfade`) so Phase 7 overlap never truncates the end of an animation!
2. **Opaque Canvas vs. Transparent Alpha Overlays (`overlay_alpha: true`):**
   - **Opaque (`overlay_alpha: false`):** Full-screen maps, analytical diagrams, 3D reconstructions, `doc_capture` highlights, and atmospheric chapter cards (`THE MISSION`, `RE-ENTRY`).
   - **Alpha Overlay (`overlay_alpha: true`):** Diagrams, stacked charts, route lines, handwritten checklists, or hero stats designed to float *directly over* moving `broll` or `archival` footage (`Wendover` / `Micro-Econ-YT` / `ColdFusion` signature look). Render with `transparent` body background via `render_scene.py --alpha` (preserving crisp RGBA transparency for Phase 7 compositing).
3. **Anti-PowerPoint 2D & Cartography (`infographics.md` + `motion.md`):**
   - **1 focal idea per cut**, max `1–2` short callouts (`<= 6` words each), **zero multi-box summary slides**.
   - Use eased GSAP/SVG motion (`power2.out`/`expo.out`, `stroke-dashoffset`, `tabular-nums`, `~35%` opacity-dimming on prior steps) synced to `voice/timings.json`. In active analytical shots (`7–30s`), stage a visual evolution every **`1.0–3.5s`** so no explainer sits frozen.
4. **Unified-Look 3D Craft (`motion.md`):**
   - Source hero 3D models via **Blender headless**, **Sculta**, CC0 `.glb`/`.gltf` assets (`GLTFLoader`), or multi-part Three.js geometry.
   - **Mandatory Look-Dev Unification:** Normalize imported model scale, override mismatched PBR textures with a cohesive Style Profile material palette (e.g., `fern` matte clay + single accent, `Wendover` dark slate + glowing vectors, `ColdFusion` metallic/rim-lit studio), use `PCFSoftShadowMap` + 3-point lighting + horizon fog, and vary camera moves across consecutive 3D shots.
5. **Render & Backward-Seek Determinism Check:**
   - Run `python scripts/render_scene.py` (which verifies `renderAt(T2) → renderAt(T1)` backward-seek determinism, exports `1080p` + `640×360` QA PNGs, and encodes `.mp4` or alpha `.mov`/`.webm` clips into `scenes/renders/`). Visually inspect `640×360` PNGs via `read_file`.

## Handoff Gate

Confirm every `2d`, `3d`, and `doc_capture` animated shot has a rendered clip in `scenes/renders/` (pre-padded for any outgoing `xfade`), matching `1080p` and `640×360` QA PNGs, verified backward-seek determinism, zero boxed PowerPoint slides, and zero label collisions at `640×360`.
