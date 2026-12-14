# Palette, Typography & Visual Layout System

## 1. Fixed 60 / 30 / 10 Brand Palette

Apply this exact palette and visual balance across all authored 2D graphics, maps, diagrams, titles, overlays, and 3D environments (preserve authentic documentary footage and primary-source screenshot colors when they carry evidentiary value):

| Token | Hex | RGB | Visual Weight | Role |
|---|---|---|---|---|
| `cream` | `#E9E1D6` | `233, 225, 214` | **60%** | Dominant canvas, negative space, matte 3D terrain/base forms |
| `gold` | `#D2A24C` | `210, 162, 76` | **30%** | Active explanatory subject, route, selected region, counterfactual wedge, highlight sweep |
| `aubergine` | `#231433` | `35, 20, 51` | **10%** | Typography, vector linework, axes, structural contrast, active pins |

### Contrast & Polarity Rules
- **Aubergine on Cream (`13.29:1`):** Default for all reading text, chart axes, strokes, and map labels.
- **Aubergine on Gold (`7.39:1`):** Always label Gold pills, bars, highlighted text runs, and active regions in Aubergine.
- **Gold on Cream (`1.80:1`):** Low contrast—use Gold for broad fills, areas, and highlighter backdrops; outline Gold route lines or small marks in Aubergine (`>= 2px`) so they stay crisp at `640×360`.
- **Positive vs. Failure Polarity (within 3 colors):** Express contrasting states using **fill + line treatment** rather than inventing off-palette neon colors:
  - *Baseline / Inactive / Historical:* Pale Cream/tinted fill with muted Aubergine (`35%–55%` opacity) dashed or thin stroke.
  - *Positive / Active Focus / Resolution:* Solid **Gold (`#D2A24C`)** fill with bold **Aubergine** label/outline.
  - *Failure / Alert / Bottleneck:* Solid **Aubergine (`#231433`)** block with crisp **Cream** text + bold Gold indicator border/badge, or hatched Aubergine zone.
- **Dark Contrast Moments:** For rare chapter cards or dramatic legal statements (`CaspianReport` `#59`, `ColdFusion`, `fern` dark X posts), use `#231433` Deep Aubergine ground with Cream type and Gold accent rules, then return to the 60% Cream dominant balance.

---

## 2. Semantic Canvas Surfaces & Camera Rules

Never render a flat, unstyled `#E9E1D6` rectangle. Match the subtle surface treatment to the shot's job:
1. **Studio Radial Vignette (`hiddenindustrialgeo`):** Subtle warm-to-cool Cream radial gradient (`#EFE9E0` center → `#E3DACD` edge) for clean mechanical cutaways, pictograms, and multi-node schematics. **Lock 2D analytical cameras at `0 px/s`**—keep motion inside the subject geometry.
2. **Topographic Contour Field (`neueconomics`):** Faint `2.5%–4%` opacity contour lines on Cream for geography, supply chains, persistent hero props, and spatial comparisons.
3. **Architectural Graph Grid (`neueconomics`, `CaspianReport`):** Faint `24–32px` grid on Cream (or gently tilted 2.5D plane) for primary-source clippings, policy extracts, and counterfactual charts.

---

## 3. Typography & Mobile (`640×360`) Legibility

Use at most two font families (one clean neutral sans with bold/medium weights + optional serif solely for quoted editorial headlines/theses). Enable `tabular-nums` for aligned counters and axes.

| Element | 1080p Size | Placement & Rule |
|---|---|---|
| **Hero Stat / Chapter Display** | `68–120 px` bold | Isolated numbers (`$10B`, `~70%`) or dramatic title cards |
| **Scene Headline** | `56–76 px` bold | Omit completely when a diagram/map/clipping speaks directly |
| **Chart Axes / Primary Labels** | `36–52 px` | Place directly beside curves/bars; avoid distant legends |
| **In-Diagram Micro-Pills** | `24–32 px` bold | Sharp-cornered compact `2–6` word tags (`AIR IN`, `30–40%`); test crispness at `640×360` |
| **Source Attribution / B-Roll Citation** | `24–30 px` | Discreet bottom-left `[n] Source` or corner tag, high contrast |
| **Burned Captions (only if requested)** | `42–50 px` | Strictly confined to `y = 920–1040 px`; keep every chart/card `<= y = 900 px` |

---

## 4. Eight Distinct Editorial Layout Archetypes

Vary visual structure intentionally across explanatory jobs so consecutive graphic shots never look like repeated PowerPoint slides:

1. **Full-Bleed Vector / Contour Map (`hiddenindustrialgeo`, `Wendover`):** Ocean in muted Cream-grey (`#DFD7CB`), landmass in `#EFE9E0`, focal country/region in Gold (`#D2A24C`), crisp Aubergine borders, animated curved route arcs + compact pills.
2. **50/50 Split-Screen Legend (`Wendover` `#68`):** Left `45–50%` Cream/Aubergine panel showing color-coded role cards/icons; right `50–55%` live cropped B-roll demonstrating that exact role in motion.
3. **Object-as-Chart / Persistent Prop (`Micro-Econ-YT` `#19`, `neueconomics` `#06/#55`):** Reuse one iconic domain silhouette (hull, fuselage, factory, ledger) with proportional Gold/Aubergine fills, state flips, or flag/status swaps.
4. **Bespoke Cutaway / Mechanical Schematic (`hiddenindustrialgeo` `#18/#23`, `ColdFusion` `#271`):** Cross-section with particle/flow animation, sequential leader pills, and `~35%` opacity-dimming on completed steps.
5. **Pictogram / Fleet Array (`hiddenindustrialgeo` `#51`, `Wendover` `#72`):** Uniform grid of `25–60` domain icons (`1 icon = N units`) progressively tinting Gold/Aubergine to make ratios visceral.
6. **4-Step Counterfactual & 2.5D Tilted Desk (`CaspianReport` `#130`):** Baseline Aubergine curve → shock marker → dashed projection → translucent Gold gap wedge, with optional axial punch-in cut.
7. **Authentic Primary-Source Capture (`fern` `#50/#77`, `neueconomics` `#70`):** Real Playwright-captured webpage/PDF/post on graph grid—either **static contrast-gated** (`~35%` dimmed context) or **zoomed with DOM-measured Gold `<mark>` highlights** (`>= 12px` horizontal padding).
8. **Matte-Clay 3D Spatial Reconstruction (`fern`, `Micro-Econ-YT`):** Matte Cream terrain/structures, Gold active routes/targets, Aubergine structural actors, soft shadows, orthographic or stable perspective camera, and rack-focus or photo-to-3D match cuts.
