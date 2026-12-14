# Phase 5: Bespoke 2D, Maps & 3D Scene Engineering

- **Subagent Role:** Motion Graphics & 3D Engineer
- **Inputs:** `brief-ledger.md`, `shots.json`, `voice/timings.json`, `media/docs/*.png`, `research/claims.csv`
- **References:** [Palette & Layout](../references/palette-and-layout.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `graphics/2d/*.html`, `graphics/3d/*.html`, `scenes/renders/*.mp4` + `qa/*_1080p.png` + `qa/*_640x360.png`
- **Next:** [06 — Storyboard Gate](06-storyboard.md)

## Execution Instructions

1. **Deterministic Contract (1-arg `window.renderAt`):**
   - Model scenes on the 60/30/10 layouts in `assets/scene-kit.html`. Every scene MUST expose `window.ready`, `window.sceneDuration`, and **`window.renderAt(tSeconds)`** (single numeric argument), using local vendored libraries only.
2. **2D & Cartography Craft:**
   - Give every Cream (`#E9E1D6`) canvas its matching surface texture (studio radial vignette, topographic contours, or graph grid). Keep 2D analytical cameras locked (`0 px/s`) while internal elements animate every `1.5–4.0s` synced to `voice/timings.json`.
   - Use opacity-dimming (`~35%`) to shift attention on dense diagrams (`hiddenindustrialgeo` `#18/#23`), DOM `getBoundingClientRect()` sizing for any `<mark>` highlights, and `y <= 900px` safe bounds if `brief-ledger.md` requests burned captions.
   - Vary layouts across consecutive shots (maps, 50/50 split-screens, object-as-chart silhouettes, cutaways, pictograms, 2.5D counterfactual desks, real doc captures).
3. **3D Spatial Craft (`Three.js`):**
   - Build recognizable multi-part geometry (`ExtrudeGeometry`, `LatheGeometry`, tapered parts, or `.glb` assets) with `DirectionalLight` + soft `AmbientLight` + `PCFSoftShadowMap` in matte Cream/Gold/Aubergine (`fern` clarity). Keep `y <= 140px` clear of HUD collisions.
4. **Render & Seek Check (`scripts/render_scenes.py`):**
   - Run `scripts/render_scenes.py` to verify backward-seek determinism, export `1080p` and `640×360` keyframe PNGs, and render lossless/high-bitrate scene clips to `scenes/renders/`. Inspect the `640×360` PNGs (`read_file`) and fix any label overlap, text overflow, or unreadable micro-type before Stage 6.

## Handoff Gate

Confirm every `2d` and `3d` shot in `shots.json` has a rendered `.mp4` in `scenes/renders/`, matching `1080p` and `640×360` QA PNGs, verified backward-seek determinism, and zero layout/text collisions.
