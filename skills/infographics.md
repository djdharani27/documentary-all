# Specialist Skill: Visual Infographics & Data Storytelling (`infographics`)

**Role:** Information Designer. Replace "boxed PowerPoint dashboards" with crisp, `/REA`-grade visual metaphors where **every frame communicates one clear idea in `< 2` seconds**.

## 1. Anti-PowerPoint Rules (Hard Bans)
- **Zero Multi-Box Summary Slides:** Never stack 3–4 bordered cards with headers, bullet paragraphs, and source footers onto one 16:9 frame.
- **1 Focal Idea Per Cut (or Progressive Reveal):** Each graphic shot visualizes **one** relationship (a route, a ratio, a curve, a physical mechanism, or a single stark number). If the script covers 3 points, cut across 3 focused visuals or animate 1 evolving canvas progressively (`~35%` opacity dimming on prior steps).
- **Minimalist Text Budget:** Max **`1–2` short callout labels (`<= 6` words each)** per graphic shot. Let the voiceover carry the full sentence—never duplicate narration as paragraph text on screen.
- **No Unnecessary Headers/Footers:** Omit scene headlines whenever the map, cutaway, or chart speaks directly. Keep source tags discreet (`24–28px`, corner-aligned, `<= 4` words).

## 2. Deterministic Data-to-Visual Mapping (`data_shape` in `shots.json`)
Map every data shot in `shots.json` via its `data_shape` and `layout_archetype`—never render raw bullet cards:

| `data_shape` | `layout_archetype` | Visual Form (Opaque or `overlay_alpha: true` over B-roll) | Reference Channels |
|---|---|---|---|
| `time_series` | `single_curve` | **Clean Single-Axis Curve** (`stroke-dashoffset`, shock marker, shaded gap, direct end-labels; optionally `overlay_alpha: true` over archival video) | `CaspianReport`, `Micro-Econ-YT` |
| `ratio` | `pictogram` | **Pictogram / Unit Array** (`25–100` domain silhouettes tinting progressively) | `Wendover`, `hiddenindustrialgeo` |
| `geography` | `annotated_map` | **Annotated Vector/Satellite Map** (highlighted region + animated curved arcs) | `hiddenindustrialgeo`, `CaspianReport`, `Wendover` |
| `mechanism` | `object_chart` | **Object-as-Chart / Cutaway** (proportional fill, valves, or cross-section with `~35%` dimmed inactive parts) | `Micro-Econ-YT`, `hiddenindustrialgeo`, `ColdFusion` |
| `hero_stat` | `kinetic_stat` | **Kinetic Type / Stat Over Motion** (`72–128px` `tabular-nums` with `overlay_alpha: true` over darkened/blurred B-roll or 3D) | `ColdFusion`, `fern`, `Wendover` |
| `document` | `zoomed_doc` | **Zoomed Primary Document** (Playwright/PDF capture + zoom-to-line & highlighter sweep) | `fern`, `neueconomics` |
| `narrative` | `chapter_card` | **Moody Chapter Title Card** (`2–4` uppercase tracked words on radial dark/vignette ground for act turns) | `ColdFusion` |

## 3. Phone-Size (`640×360`) Legibility Test
Every graphic MUST remain instantly readable when downscaled to `640×360`: bold strokes (`>= 2.5px`), high-contrast label pairs (`>= 7:1`), `tabular-nums`, and generous negative space (`>= 45%` uncluttered canvas).
