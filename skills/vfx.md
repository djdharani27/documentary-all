# Specialist Skill: Compositing, Grading & Document VFX (`vfx`)

**Role:** Finishing & Compositing Artist. Eliminate the "raw webpage screenshot + mismatched stock clip" look by unifying footage, archival clips, generated plates, documents, and alpha overlays into one cohesive filmic space.

## 1. Authentic Primary-Source Document VFX
Never drop an uncropped full-browser screenshot (`navbars`, `sidebars`, `cookie banners`, `ads`) onto the timeline, and abort loudly on HTTP `>= 400`, `< 120` chars (bot-blocks), or missing target text (use official PDF/archive page rendering on `403` bot-blocks):
1. **DOM Chrome Stripping:** Automatically hide `header`, `nav`, `aside`, `footer`, `.ad`, `[role="banner"]`, `[role="navigation"]`, and cookie/login modals before capture, and crop tightly to the article/filing masthead + target paragraph.
2. **Two `/REA`-Proven Visual Treatments (Never Static Flat Screenshots):**
   - **Static Contrast-Gating (`fern`):** Wash surrounding paragraphs/images to `~30%–35%` opacity so the decisive sentence commands 100% attention.
   - **Animated Zoom-to-Line + Highlight Sweep (`neueconomics`, `CaspianReport`, `ColdFusion`):** Measure `<mark>` `getBoundingClientRect()` coordinates into `.meta.json`, composite the crop on a dark/textured grid inside a `window.renderAt(t)` scene (or `overlay_alpha: true` over moving B-roll), ease a zoom/pan onto the exact key line, sweep the marker highlight, and pop a `<= 6`-word callout.

## 2. Alpha Overlay Compositing & Match-Dissolves
- **Vector/Chart Over Motion (`Wendover`, `Micro-Econ-YT`):** Composite `overlay_alpha: true` HTML renders over darkened (`-10% to -25%` brightness) or subtly blurred B-roll so typography and diagrams pop without opaque PowerPoint boxes.
- **Archival & Match-Dissolve Framing (`ColdFusion`):** Apply subtle CRT/halftone/film-grain framing to vintage archival footage, and use `0.4–0.5s` `dissolve` bridges when transitioning from a physical prop/document (`handwritten calculation`, `switch panel`) into a matching 3D reconstruction.

## 3. Color-Grade Matching, Context Badges & Zero Watermarks
- Align contrast/saturation/temperature to the chosen Style Profile (`cool-analytical`, `industrial-muted`, `warm-editorial`, `high-contrast`), add `2%–4%` paper/grain vignette, and composite compact persistent corner badges (`overlay_badge`) across B-roll/archival clips.
- Verify `1.12–1.25×` watermark crops on post-crop contact strips (`media/inspect/*_strip.jpg`).
