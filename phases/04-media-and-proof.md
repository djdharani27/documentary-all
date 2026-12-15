# Phase 4: Archival Footage, Newsprint Captures & Editorial Plates

- **Subagent Role:** Archival Media Producer
- **Inputs:** `shots.json`, `brief-ledger.md`, `research/sources.csv`, `research/claims.csv`
- **Skills & References:** [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Ask Protocol](../references/ask.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `media/archival/*`, `media/broll/*`, `media/stills/*`, `media/plates/*`, `media/docs/*.png`, `media/models/*.glb`, `media/inspect/*_strip.jpg`, `media/licenses.csv`, updated `shots.json`
- **Next:** [05 — Design & Preview](05-graphics-and-3d.md)

## Execution Instructions

1. **Scout Authentic Archival Video, Audio & Photography (`/ask` `mode: scout`):**
   - **Never pad with off-topic Pexels/Pixabay stock.** Query **Internet Archive, Wikimedia Commons, NASA/NOAA/public-domain archives, and attributed YouTube news/documentary excerpts (`yt-dlp`)** specifically from each shot's `visual_intent`.
   - **Archival Lead Audio (`audio_mode: "archival_lead"`):** Extract exact historical news broadcasts, mission control audio, interviews, or court/press hearings (`media/archival/*`) with **clean original speech preserved** and `trim_start_s` locked to the exact quote.
   - **Strict Visual Inspection & Auto-Rejection:** Extract 3–5 frames per candidate (`media/inspect/*_strip.jpg`) and inspect them (`read_file`). **Hard reject** any candidate with:
     - Wrong airline/company/person/location logo,
     - Black pillarbox/letterbox bars,
     - Baked-in camera date stamps (`2009 4 25`) or corner stock watermarks,
     - `< 720p` source clips **OR** clips whose **post-crop effective resolution** drops below `1280×720` (e.g., cropping/zooming `1.5×` on an `800×450` clip yields an upscaled `533×300` image), or static blank frames,
     - Relevance score `< 7.0` against `visual_intent`.

2. **Avoid Static Stills — Use AI Video Clips or Multi-Layer `2.5D` Plates (`media/plates/*`):**
   - **Real Motion Over Stills:** Prefer authentic moving archival video or AI video generation (`Flow`, `Runway`, `Kling`, `Veo` when available) for dramatic historical/atmospheric shots instead of flat Ken Burns zoom on a JPEG.
   - **Layered Cinematic Plates:** When using `image-generator` for dramatic inside-room tension or physical metaphors without real footage (e.g., astronauts in a dark freezing cabin, an engineer's notepad on a desk), generate cohesive **ColdFusion-grade editorial illustrations / cinematic plates** matching the Series & Visual Bible, paired with depth separation + particle assets so Phase 5 renders true `2.5D` motion—never a static single-plane zoom.

3. **Capture Clean Unhighlighted Newsprint & Primary Documents (`media/docs/*.png`):**
   - Capture via Playwright (`1920×1080`, `device_scale_factor=2`): **strip ALL `header`, `nav`, `aside`, `footer`, `.ad`, and cookie banners**, verify `< 400` HTTP status + target phrase present, and crop tightly to the masthead + decisive paragraph.
   - **PDF / Bot-Block Fallback:** On `403` / Cloudflare blocks, render the official PDF filing or archived snapshot page at high DPI (`pypdfium2`/`fitz`)—never ship a broken screen or unreadable full-page thumbnail.
   - **Keep Document Captures Clean for Live Phase 5 Sweep:** Save the clean dim-surrounding document PNG + `<mark>` `getBoundingClientRect()` coordinates to `.meta.json` **WITHOUT baking static yellow boxes** into the PNG so Phase 5/7 animates a tilted highlighter brush sweep live over the paper with soft edge depth-of-field blur.

4. **Source Real CC0 `.glb` 3D Assets (`media/models/*.glb`):**
   - For `spatial_3d` shots, scout real `.glb`/`.gltf` models (NASA 3D, Sketchfab CC0, Poly Pizza, Wikimedia) via `/ask` (`mode: scout`). If no clean `.glb` exists for an object, convert that shot to a **light-canvas 2D blueprint cutaway (`shot_272` style)** or **`2.5D` plate**—never ship toy primitive 3D boxes/cylinders.

5. **Log Every Asset Honestly (`media/licenses.csv`):**
   - 10-column schema with **specific item URLs** (never bare domain roots like `https://commons.wikimedia.org`), exact creator, license basis (`CC0`, `CC-BY`, `Public Domain`, `Brief Fair-Use Excerpt`, `Generated Plate`), and verified crop/trim notes.

## Handoff Gate

Confirm every `archival_footage`, `broll`, `archival_doc`, `plate_25d`, and `spatial_3d` asset exists locally, contact strips in `media/inspect/*_strip.jpg` pass visual inspection with zero navbars/logos/bars/watermarks, and `media/licenses.csv` contains specific item URLs.
