# Specialist Skill: ColdFusion Archival VFX, Grading & Compositing (`vfx`)

**Role:** Finishing & Compositing Artist. Unify archival broadcasts, newsprint scans, generated plates, light-canvas blueprints, and 3D renders into one atmospheric ColdFusion film—never raw browser screenshots or mismatched stock clips.

## 1. Tilted & Highlighted Newsprint / Primary Documents
Never drop a full-browser screenshot (`navbars`, `sidebars`, `cookie banners`, `ads`) or tiny illegible full-page PDF onto the timeline:
1. **Strict Chrome Stripping (or PDF Render Fallback):** Hide `header`, `nav`, `aside`, `footer`, `.ad`, `[role="banner"]`, `[role="navigation"]`, and popups before Playwright capture (`1920×1080`, `device_scale_factor=2`). On `403` / bot-blocks, render the exact official PDF or archive page via `pypdfium2`/`fitz` and crop tightly to the masthead + decisive quote.
2. **ColdFusion Newsprint Treatment (`Le Monde` style):** Dim surrounding lines to `~32%` opacity, export `<mark>` `getBoundingClientRect()` to `.meta.json`, mount the clipped document on warm textured paper (`#EFEAE0`) with subtle tilt + soft drop shadow, animate an eased zoom/pan onto the key sentence, and sweep an amber highlighter (`#F4D03F`).

## 2. Match-Dissolves & Alpha Compositing Over Motion
- **Prop-to-3D Match-Dissolve (`shot_156`):** Bridge a physical prop or handwritten calculation (`plate_25d` / `archival_doc`) smoothly (`0.5–0.9s` `dissolve`) into a matching 3D spatial angle.
- **Transparent Telemetry & Notes (`overlay_alpha: true`):** Composite crisp white/amber telemetry, handwritten math overlays, or subtle trajectories directly over darkened (`-10% to -25%` brightness) archival footage.

## 3. Filmic Cohesion, Grain & Branding
- **Grade Matching:** Unify archival clips and `2.5D` plates toward cohesive archival film tones (cool-steel/space contrast or warm historical patina) with subtle `2%–4%` film grain and soft edge vignette.
- **Zero Bad Crops or Stamps:** Crop out any corner watermarks (`1.12–1.25×` verified on `media/inspect/*_strip.jpg`), scale portrait photos onto blurred/vignetted backdrops (never black pillarbox bars), and reject baked-in camera date stamps (`2009 4 25`).
- **Configurable Subtle Watermark:** Render a discreet bottom-left channel tag from `brief-ledger.md` (`watermark_text`, e.g., `~35%` opacity)—never hardcode `"ColdFusion TV"`.
