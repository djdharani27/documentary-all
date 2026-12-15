# ColdFusion Visual Registers, Typography & Layout System (`palette-and-layout`)

Never lock an entire ColdFusion documentary into repetitive dark cards or one copied CSS `.pill` grid template. ColdFusion creates visual rhythm by alternating across **three coordinated canvas registers** matched to what each shot needs:

## 1. Three Coordinated ColdFusion Visual Registers

| Register | When to Use | Ground (60%) | Ink / Subject (30%) | Accent / Highlight (10%) |
|---|---|---|---|---|
| **1. Light Technical Blueprint (`shot_272` style)** | Mechanical cutaways, system architecture, root-cause diagrams, clean data charts, vector maps | Clean White / Warm Paper `#F7F8FA` / `#FAF7F2` | Crisp Dark Ink `#1A232E`, Technical Slate `#4A5A6A` | Muted Steel Blue `#3B7A8C` (nominal) + Coral/Salmon `#D94E41` / `#E06B6B` (fault/alert) |
| **2. Warm Archival & Newsprint (`Le Monde` style)** | Primary filings, newspaper headlines, SEC exhibits, historical stills & `2.5D` plates | Warm Newsprint `#EFEAE0` / `#E6DFD1` + subtle 2–4% paper grain | Charcoal Ink `#181A1F`, Archival Sepia/B&W | Amber Highlighter `#F4D03F` / `#E89C31` |
| **3. Dark Spatial & Chapter Canvas** | Space/night/crisis 3D reconstructions, atmospheric overlays (`overlay_alpha: true`), and chapter title cards | Deep Obsidian/Charcoal `#0D1015` (radial luminance falloff + subtle grain) | Crisp White `#F3F5F8`, Cool Silver `#9AA8B8` | Amber Glow `#E08E36` / Signal Coral `#D94E41` |

### Light-First Balance & Polarity Rules
- **Light-First Discipline:** At least **35%–55%** of non-archival graphic/diagram frames should use bright **Light Blueprint** or **Warm Archival** surfaces paired with bright daylight footage—never turn a 20-minute film into a monotonous dark-mode deck.
- **Zero Cookie-Cutter Boilerplate:** Vary layout geometry (`diagram_cutaway`, `tilted_newsprint`, `geo_map`, `single_axis_chart`, `alpha_overlay_over_broll`, `chapter_card`, `spatial_3d`). **Never** stamp out 10 identical `#EEF1F4` grid cards with `.pill` tags.
- **Color-Matched Footage:** Grade archival & generated plates gently toward cool-filmic (`ColdFusion` space/tech) or warm-archival (`historical/corporate`) tones with `2%–4%` subtle vignette/grain so cuts feel unified.

---

## 2. Typography & Anti-PowerPoint Text Budget

Use clean editorial typography (`tabular-nums` on all numbers/telemetry):
- **Primary Sans (Diagrams, Telemetry, UI):** `"Inter", "Segoe UI", system-ui, sans-serif` (weights `500`, `700`, `800`).
- **Chapter Display (`THE MISSION`, `AFTERMATH`):** Condensed uppercase bold/italic sans (`"Oswald", "Barlow Condensed", "Arial Narrow", sans-serif`) with wide tracking.
- **Editorial Serif (Newspaper headlines & quotes only):** `"Georgia", "Times New Roman", serif`.

| Element | 1080p Size | ColdFusion Placement & Rule |
|---|---|---|
| **Chapter Title Card** | `64–96 px` condensed italic | Centered on dark radial/grain canvas (`2–4` words max) |
| **Hero Stat / Telemetry** | `64–120 px` bold `tabular-nums` | Composite directly over darkened/blurred B-roll (`overlay_alpha: true`) or clean blueprint |
| **Blueprint Callout Labels** | `26–36 px` crisp ink | Connected via thin leader lines (`1.5–2px`) directly to the part (`<= 5` words) |
| **Telemetry Corner Note** | `22–26 px` mono/sans | Discreet `NOT TO SCALE`, `GET: 137:35`, or watermark inside safe zone (`16:9`: `x: 96–1824, y: 86–972`; `9:16`: bottom `>= 20%` clear) |
| **Archival & Hook Captions** | `40–48 px` italic / bold | Bottom-safe (`16:9`: `y = 860–960 px`, zero overlap with channel badge; `9:16`: middle-lower band above bottom 20% & clear of right 15% edge) |

---

## 3. Six ColdFusion Visual Archetypes (Zero Boxed Decks)

1. **Light-Canvas Technical Cutaway (`shot_272`):** White/warm-paper engineering line-art with radial/gradient surface shading, animated signal/thrust particles, color-coded subsystems (blue normal vs. coral fault), rolling `tabular-nums` counters, and word-synced callouts.
2. **Tilted / Highlighted Newsprint & Filing (`archival_doc`):** Clean unhighlighted article or PDF court exhibit on warm textured paper with subtle tilt + soft drop shadow, slow `2.5D` pan/zoom, soft DoF blur on surrounding context (`~32%` dimmed), and **live animated** amber highlighter sweep.
3. **Real-Border Vector Map (`geo_map`):** Built from Natural Earth GeoJSON + `d3-geo` (real coastlines/borders, region highlight, curved flight/shipping paths—never dots on a blank grid).
4. **Real-Axis Chart (`single_axis_chart`):** Proper labeled X/Y axes, tick marks, `tabular-nums`, progressive `stroke-dashoffset` curve, shock marker, and direct end-labels.
5. **Alpha Overlay Over Motion (`overlay_alpha: true`):** Handwritten math notes, trajectory vectors, or stark numbers composited transparently directly over darkened/blurred archival video or `2.5D` plates.
6. **Unified 3D Spatial Cutaway & Condensed Chapter Cards:** Verified `.glb` 3D scenes with 3-point rim lighting and shadows (no toy `BoxGeometry` primitives), alternated with dark condensed chapter cards (`THE IMPOSSIBLE CHALLENGE`) at major act pivots.
