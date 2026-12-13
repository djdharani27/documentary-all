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
Build deterministic window.renderAt(seconds) + window.ready SVG/Canvas/GSAP scenes (object-as-chart, counterfactual wedges, split-screen legends, highlighter sweeps) in the 60/30/10 palette.

## Handoff Gate
Do not pass to the next step until `graphics/2d/*.html` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
