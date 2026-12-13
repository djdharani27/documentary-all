# Step 18: 2D Infographic & Map Engineering

- **Phase:** Phase 4: Creative Graphics & Engineering
- **Subagent Role:** 2D Motion Engineer
- **Previous:** [Art Direction & 60/30/10 Mapping](17-art-direction-mapping.md)
- **Next:** [3D Spatial Scene Engineering (Three.js)](19-3d-spatial-scenes.md)

## Inputs
- graphics/spec.md, research/claims.csv, beat-timings.json

## Output
- `graphics/2d/*.html`

## Required References
- [animation-engineering.md](../references/animation-engineering.md)
- [art-direction.md](../references/art-direction.md)

## Execution Instructions
Build deterministic `window.renderAt(seconds)` + `window.ready` SVG/Canvas/GSAP scenes modeled on the 6 distinct editorial layouts in `assets/scene-kit.html` (full-bleed map, 50/50 split-screen legend, authentic primary-source clipping with inline `<mark>` sweep, object-as-chart silhouette, 2.5D tilted counterfactual desk, kinetic escalation) in the 60/30/10 palette. **Enforce `0.8–1.8s` intra-shot micro-motion/reveals** (camera drift, progressive data points, callout pins) so no graphic sits static, ban repeating any single card template across consecutive shots, and keep all chart axes/cards above `y = 920px` if burned-in captions are requested.

## Handoff Gate
Do not pass to the next step until `graphics/2d/*.html` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
