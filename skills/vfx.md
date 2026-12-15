# Specialist Skill: Compositing, Grading & Document VFX (`vfx`)

**Role:** Finishing & Compositing Artist. Eliminate the "raw webpage screenshot + mismatched stock clip" look by unifying footage, documents, and graphics into one cohesive filmic space.

## 1. Authentic Primary-Source Document VFX
Never drop an uncropped full-browser screenshot (`navbars`, `sidebars`, `cookie banners`, `ads`) onto the timeline, and abort loudly on HTTP `>= 400`, `< 120` chars (bot-blocks), or missing target text:
1. **DOM Chrome Stripping:** Automatically hide `header`, `nav`, `aside`, `footer`, `.ad`, `[role="banner"]`, `[role="navigation"]`, and cookie/login modals before capture, and crop tightly to the article/filing masthead + target paragraph.
2. **Two `/REA`-Proven Visual Treatments (Never Static Flat Screenshots):**
   - **Static Contrast-Gating (`fern`):** Wash surrounding paragraphs/images to `~30%–35%` opacity so the decisive sentence commands 100% attention.
   - **Animated Zoom-to-Line + Highlight Sweep (`neueconomics`, `CaspianReport`, `ColdFusion`):** Measure `<mark>` `getBoundingClientRect()` coordinates into `.meta.json`, composite the crop on a dark/textured grid inside a `window.renderAt(t)` scene, ease a zoom/pan onto the exact key line, sweep the marker highlight, and pop a `<= 6`-word callout.
3. **Color-Grade Matching & Context Badges:** Align contrast/saturation/temperature to the chosen Style Profile (`cool-analytical`, `industrial-muted`, `warm-editorial`, `high-contrast`), add `2%–4%` paper/grain vignette, and composite `8–26` compact persistent corner badges (`overlay_badge`) across B-roll.
4. **Hybrid Transitions & Zero Watermarks:** Use prop-to-footage bridges (`0.35–0.45s`), photo-to-3D match cuts, and `1.12–1.25×` crops verified on post-crop contact strips.
