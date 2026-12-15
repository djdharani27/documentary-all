# Topic-Adaptive Visual Styles, Typography & Layout System

Never lock every documentary into one fixed color palette. In Phase 1 (`brief-ledger.md`), select the **Style Profile** that best fits the topic's tone and visual evidence, modeled directly on the 7 `/REA` reference channels:

## 1. Four `/REA`-Modeled Style Profiles (Choose by Topic)

| Profile | Modeled On | Ground (60%) | Subject / Data (30%) | Accent / Contrast (10%) | Best For |
|---|---|---|---|---|---|
| **1. Clean Editorial & Forensic 3D** | `hiddenindustrialgeo`, `fern` | Cool Off-White `#EEF1F4` / `#F5F6F8` | Slate `#2C3A47`, Muted Teal `#3B7A8C` | Coral/Red `#D94E41` or Warm Amber `#D2A24C` | Aviation, engineering, forensic timelines, supply chains |
| **2. Dark Analytical** | `CaspianReport`, `Wendover` | Deep Charcoal/Navy `#12171E` / `#18202B` | Cool Steel `#8FA3B8`, Satellite Relief | Cyan `#38BDF8` / Signal Red `#E5484D` | Geopolitics, macroeconomics, flight/shipping networks |
| **3. Archival & Industrial** | `ColdFusion`, `neueconomics` | Deep Ink `#101216` or Desaturated Concrete `#DCE0E2` | Archival B&W / Sepia, Steel Blue `#4A6572` | Amber Alert `#E08E36` / Highlighter `#F4D03F` | Corporate collapses, disasters, heavy industry, history |
| **4. Warm Editorial** | `Micro-Econ-YT` | Warm Paper `#E9E1D6` | Deep Ink `#231433` | Ochre Gold `#D2A24C` | Policy, legal/economic history, institutional case studies |

### Contrast & Polarity Rules
- Maintain `>= 7:1` contrast for all primary labels and chart axes.
- Express **Baseline vs. Active Focus vs. Failure** through **opacity (`35%` vs `100%`), stroke weight, and single accent fills**—never rainbow neon gradients or 4-color PowerPoint legends.
- Preserve authentic documentary footage and primary-source screenshot colors when they carry evidentiary value; apply subtle matching grade/vignette so cuts feel unified.

---

## 2. Semantic Canvas Surfaces & Camera Rules

Never render a flat, unstyled rectangle. Match the surface treatment to the profile:
1. **Studio Radial Vignette:** Subtle center-to-edge luminance falloff for mechanical cutaways, pictograms, and 3D stages.
2. **Topographic Contour Field:** Faint `2.5%–4%` opacity contour lines for geography, supply chains, and spatial comparisons.
3. **Architectural Graph Grid / Dark Telemetry Grid:** Faint `24–32px` grid on light or dark ground for primary-source clippings, policy extracts, and curves.

---

## 3. Typography & Anti-PowerPoint Text Budget

Use at most two font families:
- **Primary UI / Data Sans:** `"Inter", "Segoe UI", system-ui, sans-serif` (weights `500`, `700`, `800`) with `font-variant-numeric: tabular-nums` on all counters and axes.
- **Editorial Serif (quotes / archival headlines only):** `"Georgia", "Times New Roman", serif`.
- **Motion Language:** All entrances/exits use eased curves (`power2.out` / `cubic-bezier(0.22, 1, 0.36, 1)`), never linear slides; stage micro-changes every `0.5–1.5s`.

- **1 Focal Idea Per Cut:** Max `1–2` short callout labels (`<= 6` words each) per graphic shot. **Zero multi-box summary slides** or paragraph walls duplicating narration.
- **Composite Type & Vectors Over Motion:** For hero stats (`$10B`, `0.6%`), handwritten checklists, route lines, or chapter titles, prefer compositing crisp transparent-background HTML/SVG (`overlay_alpha: true`) directly over darkened/blurred B-roll or 3D renders (`ColdFusion`, `Wendover`, `Micro-Econ-YT`, `fern`) rather than isolated opaque text cards.
- **Moody Chapter Title Cards (`cinematic` mode):** Full-screen dark radial/archival canvas (`ColdFusion` style: `THE MISSION`, `HOUSTON, WE HAVE A PROBLEM`, `RE-ENTRY`) with subtle grain, `2–4` uppercase tracked words (`56–84 px`), and a `0.4–0.6s` `fade`/`dissolve` entry.

| Element | 1080p Size | Placement & Rule |
|---|---|---|
| **Hero Stat / Chapter Display** | `72–128 px` bold | Isolated numbers or `2–4` word chapter turns |
| **Chart Axes / Direct Labels** | `36–52 px` | Place directly beside curves/bars; zero distant legend boxes |
| **In-Diagram Micro-Pills** | `26–34 px` bold | Compact `2–5` word tags; must stay crisp at `640×360` |
| **Persistent Corner Tag / Citation** | `24–28 px` | Discreet corner badge (`<= 4` words, e.g. `DGCA · OCT 2026`) |
| **Burned Captions (only if requested)** | `42–50 px` | Strictly confined to `y = 920–1040 px`; keep graphics `<= y = 900 px` |

---

## 4. Six Card-Free Editorial Visual Archetypes

1. **Annotated Vector / Satellite Map:** Focal region highlighted in profile accent, animated curved route arcs, compact direct labels.
2. **50/50 Split-Screen Proof:** Left panel shows clean icon/role focus; right panel runs live cropped B-roll demonstrating that exact action.
3. **Object-as-Chart / Cutaway:** Iconic domain silhouette (fuselage, hull, turbine, ledger) with proportional fill, particle flow, or `~35%` dimmed inactive parts.
4. **Pictogram / Fleet Array:** Uniform grid of `25–100` domain icons (`1 icon = N units`) progressively tinting to make ratios visceral.
5. **Clean Single-Axis Curve / Counterfactual:** Bold baseline curve → shock marker → dashed projection → shaded gap area, with direct end-labels.
6. **Zoomed Primary Document & Matte 3D Reconstruction:** Chrome-stripped, contrast-gated real webpage/PDF with DOM-measured `<mark>` sweep, paired with Sculta / `.glb` / multi-part Three.js spatial scenes.
