# Specialist Skill: ColdFusion Archival VFX, Grading & Compositing (`vfx`)

**Role:** Finishing & Compositing Artist. Unify archival broadcasts, newsprint scans, generated plates, light-canvas blueprints, and 3D renders into one atmospheric ColdFusion film—never raw browser screenshots or mismatched stock clips.

## 1. Tilted & Highlighted Newsprint / Primary Documents
Never drop a full-browser screenshot (`navbars`, `sidebars`, `cookie banners`, `ads`) or tiny illegible full-page PDF onto the timeline:
1. **Strict Chrome Stripping (or PDF Render Fallback):** Hide `header`, `nav`, `aside`, `footer`, `.ad`, `[role="banner"]`, `[role="navigation"]`, and popups before Playwright capture (`1920×1080`, `device_scale_factor=2`). On `403` / bot-blocks, render the exact official PDF or archive page via `pypdfium2`/`fitz` and crop tightly to the masthead + decisive quote. **Keep PNG captures unhighlighted** (export `<mark>` rects to `.meta.json`) rather than baking static yellow boxes.
2. **ColdFusion Live Newsprint Treatment (`Le Monde` style):** Mount the clean document over warm textured paper (`#EFEAE0`) with subtle 3D tilt + soft drop shadow, apply **edge depth-of-field tilt blur** + `~32%` dimmed context, push camera smoothly onto the target sentence, and sweep an **animated amber brush highlighter (`#F4D03F`)** synced to narration (`timings.json`).

## 2. Match-Dissolves, Optical Polish & Atmospheric Overlays
- **Prop-to-3D Match-Dissolve (`shot_156`):** Bridge a physical prop or handwritten calculation (`plate_25d` / `archival_doc`) smoothly (`0.5–0.9s` `dissolve`) into a matching 3D spatial angle.
- **Atmospheric VFX Stack:** Apply restrained optical finish (`bloom` on amber/coral warnings and telemetry, subtle `dust` / `spark` / `thruster` particles, gentle `light_leak` across archival cuts, optional `rgb_split` on telemetry faults, and `handheld_micro_shake` / axial `punch_in` on launch & impact beats).
- **Transparent Telemetry & Hook Notes (`overlay_alpha: true`):** Composite crisp `hook_text`, animated underlines/callouts, or handwritten math directly over darkened (`-10% to -25%` brightness) footage inside strict safe margins (`10%` in `16:9`; `15–20%` bottom/right in `9:16`).

## 3. Filmic Cohesion, HD Sources & Safe Branding
- **Unified Color Grading & Grain:** Apply a cohesive filmic LUT curve across archival clips, AI plates, and 3D renders (`cool-obsidian` space/tech or `warm-archival` history) + subtle `2%–4%` grain & soft vignette so every cut feels shot from one world.
- **No Low-Res Post-Crop Upscaling:** Never crop into `< 1280×720` footage if post-crop effective resolution falls below `720p`. Scale portrait assets onto blurred/vignetted backdrops (never black pillarbox bars), and reject baked-in date stamps or corner stock watermarks.
- **Configurable Safe-Zone Watermark:** Place the discreet channel badge from `brief-ledger.md` (`watermark_text`, `~30%` opacity) cleanly inside the `>= 10%` safe zone (`x >= 96, y <= 972` at `1080p`) so it never hugs the outer bezel or collides with captions.
