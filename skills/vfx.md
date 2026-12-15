# Specialist Skill: Compositing, Grading & Document VFX (`vfx`)

**Role:** Finishing & Compositing Artist. Eliminate the "raw webpage screenshot + mismatched stock clip" look by unifying footage, documents, and graphics into one cohesive filmic space.

## 1. Authentic Primary-Source Document VFX (`capture_doc.py`)
Never drop an uncropped full-browser screenshot (`navbars`, `sidebars`, `cookie banners`, `ads`) onto the timeline:
1. **DOM Chrome Stripping:** Automatically hide `header`, `nav`, `aside`, `footer`, `.ad`, `[role="banner"]`, `[role="navigation"]`, and cookie/login modals before capture, and crop tightly to the article/filing masthead + target paragraph.
2. **Two `/REA`-Proven Visual Treatments (Never Static Flat Screenshots):**
   - **Static Contrast-Gating (`fern`):** Wash surrounding paragraphs/images to `~30%–35%` opacity so the decisive sentence commands 100% attention.
   - **Animated Zoom-to-Line + Highlight Sweep (`neueconomics`, `CaspianReport`, `ColdFusion`):** Run `capture_doc.py --highlight-text "..." --animate-html scenes/doc_*.html --callout "..."` to export `<out>.meta.json` (`highlight_box`) and a deterministic `window.renderAt(t)` scene that composites the crop on a dark/textured grid, eases a zoom/pan onto the exact key line, sweeps the marker highlight, and pops a `<= 6`-word callout. Never drop an un-animated flat screenshot onto the timeline.

## 2. B-Roll & Archival Cohesion
- **Color-Grade Matching:** Apply subtle contrast/saturation/temperature alignment in `assemble_video.py` so heterogeneous stock/archival clips match the chosen topic style profile (e.g., slightly desaturated cool analytical for `Micro-Econ-YT`/`neueconomics`, crisp neutral for `hiddenindustrialgeo`, high-contrast archival B&W for historical flashbacks).
- **Subtle Film/Paper Texture & Vignette:** Add ultra-light (`2%–4%`) paper/grain texture on graphic canvases and gentle edge vignette on archival stills so nothing looks like sterile MS Paint.
- **Persistent Context Overlays (`8–26` per film):** Add clean, compact corner/lower-third badges (location, date, `[n] Source`, or entity tag) over B-roll so footage always carries journalistic context.

## 3. Hybrid Transitions & Match-Cut VFX
- **Prop-to-Footage Bridges (`neueconomics`):** Hold a 2D silhouette/cutout opaque while the background dissolves from editorial canvas into live B-roll (`0.35–0.45s`).
- **Photo-to-3D Match Cuts (`fern`):** Align camera angle and subject scale between a real archival photo and its 3D spatial reconstruction for a seamless cut.
- **Zero Corner Watermarks:** Calculate exact asymmetric/zoom crops (`1.12–1.25×`) from the watermark's bounding box and verify on post-crop contact strips.
