# Implementing reliable documentary graphics

## Select the simplest adequate renderer

Use SVG/HTML for typography, direct-label charts, maps, document highlighter sweeps, and split-screen legends; Canvas when many primitives warrant it; GSAP for coordinated timing; Three.js for spatial mechanisms, cutaways, terrain, sightlines, or physical scale where depth clarifies. Do not add 3D merely to make a simple number look expensive. The chosen implementation is a proposed recreation technique, never a claim about which software a reference creator used.

## Proven non-slop graphic patterns (60/30/10 palette)

Build reusable, subject-specific primitives instead of generic dashboards:
- **Object-as-chart:** Outline a subject silhouette in Aubergine (`#231433`) on Cream (`#E9E1D6`) and fill the measured share in Gold (`#D2A24C`) so the object itself carries the proportion.
- **Contrast-gated document extract:** Set the extract on Cream, dim secondary lines, and sweep a Gold highlight bar behind the active claim with Aubergine text on top (`7.39:1` contrast).
- **Counterfactual gap wedge:** Draw the historical baseline in Aubergine, drop a vertical shock marker, extend a dashed counterfactual trendline, and fill the divergence gap in translucent Gold.
- **Split-screen legend:** Lock a 50/50 frame with Cream/Gold/Aubergine category cards on one side and matching live B-roll on the other so busy footage decodes without floating arrow clutter.
- **Spatial clay / wireframe 3D (Three.js):** Keep terrain, buildings, and surrounding mass in matte Cream (`#E9E1D6`), reserve Gold (`#D2A24C`) for the active mechanism/route/actor, and use Aubergine (`#231433`) for structural edges and projected HTML/SVG labels.

## Scene contract

Each scene exposes `window.renderAt(seconds)` and a readiness promise/flag. The scene duration and data sources are explicit. Derive the complete state from local time; calling renderAt(5), then renderAt(1), then renderAt(5) yields identical pixels at 5. Seed any randomness. Wait for fonts, textures and models before reporting ready. Pin package versions and avoid hidden live network dependencies in the final renderer.

Keep source values separate from presentation. Data records include units, denominator, time range, source and transformations. Unknown values remain unknown. A chart must not confuse volume with length or perspective with magnitude. Use common baselines and disclose nonzero/truncated scales where necessary. Maps retain geographic accuracy and state disputed boundaries neutrally where relevant.

For Three.js use stable camera framing, deliberate lighting and restrained materials in the required palette. **Enforce silhouette fidelity:** never represent complex subjects (aircraft, ships, turbines, buildings) with crude `BoxGeometry` crosses or primitive sticks; build recognizable multi-part silhouettes (`ExtrudeGeometry` fuselages/swept wings/nacelles, `LatheGeometry` shells, or verified low-poly `.glb` models) with soft shadows on matte Cream. Keep headlines and HUD legends in a clear top band (`y <= 140px`) or dedicated side panel so text **never** collides with 3D meshes. Prefer orthographic projection when comparing size. Anchor crisp labels to geometry using projected DOM/SVG overlays where appropriate; test clipping, collisions and occlusion. Match a camera move to a specific revelation. A model that cannot expose the mechanism is decoration, however detailed it is.

## Motion architecture

Use semantic cue names such as `establish`, `reveal_constraint`, `compare`, `resolve`, and `hold`. Tie these to narration cue words. Reveal axes/units and context before values; introduce the comparison in reading order; hold the resolved state for comprehension. Avoid unfinished transitions at cuts, perpetual idle motion and ease curves that overshoot quantitative values.

Prototype the static resolved frame first. If the still cannot explain the idea, animation will not repair it. Then animate only what helps the viewer see change, sequence, relationship or attention. Sound accents follow meaningful events; no obligatory whoosh on every cut.

## Verification

Inspect initial frame, each reveal boundary, busiest frame, settled state and final frame at 1920×1080 and reduced playback size. Test reverse seeking, replay, pause/resume, asset readiness, dropped frames and continuous playback with narration. Compare displayed values to the data record. Record checks actually run and unresolved issues. Export the same scene state used by the preview, rather than maintaining a separate approximate animation.
