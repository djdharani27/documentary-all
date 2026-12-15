# Phase 4: Topic-Specific Media & Chrome-Stripped Captures

- **Subagent Role:** Archival Media Producer
- **Inputs:** `shots.json`, `research/sources.csv`, `research/claims.csv`
- **Skills & References:** [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `media/broll/*`, `media/stills/*`, `media/docs/*.png`, `media/inspect/*.jpg`, `media/licenses.csv`, updated `shots.json`
- **Next:** [05 — Graphics & 3D](05-graphics-and-3d.md)

## Execution Instructions

1. **Scout Topic-Specific Footage & Stills (Multi-Source + `/ask` `mode: scout`):**
   - Build search queries from each line's **`visual_intent`** (never the bare topic word). Query **Pexels, Pixabay, Wikimedia Commons, Internet Archive, and YouTube CC (`yt-dlp`)** in parallel and independently so one source failing never blocks the rest; cache candidate results in `.media_cache/`.
   - **Vision Relevance Gate:** Sample 3 frames (`20%`, `50%`, `80%`) from each candidate via `ffmpeg`, inspect/score relevance (`0–10`) against `visual_intent`, and reject anything `< 7.0`.
   - **Best 2–4s Segment Selection:** Pick the strongest active `2–4s` window (skipping intro slates/fades—never default `trim=0`).
   - **No-Match Fallback:** If no candidate passes `>= 7.0`, convert the shot to an animated `2d` infographic or evidence card—**never pad with generic stock filler**.
   - Source at least **`12+` distinct clips/stills** (`2–5m`) or **`25+` distinct clips/stills** (`6m+`). Cap reuse of any single source file at **`<= 2` shots** (zero back-to-back repeats).
2. **Capture Chrome-Stripped Primary Documents (Playwright):**
   - For `doc_capture` shots, capture via Playwright (`1920×1080`, `device_scale_factor=2`) stripping `header`, `nav`, `aside`, `footer`, ads, and cookie modals; fail loudly on HTTP `>= 400`, `< 120` chars (bot-blocks), or missing target phrase. Dim surrounding paragraphs (`~32%` opacity), export `<mark>` `getBoundingClientRect()` coordinates to `.meta.json`, and animate zoom-to-line + highlight sweep + `<= 6`-word callout per `vfx.md`.
3. **Mandatory Post-Crop Visual Inspection:**
   - Calculate exact crop/zoom (`1.12–1.25×` or edge-offset) to remove corner watermarks/tickers, generate post-crop 5-frame contact strips (`media/inspect/*_strip.jpg`), and inspect visually (`read_file`).
4. **Log Rights (`media/licenses.csv`):**
   - 10-column schema: `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes`.

## Handoff Gate

Confirm every `broll`, `still`, and `doc_capture` shot points to a local file, distinct media count meets `>= 12` (`2–5m`) or `>= 25` (`6m+`), max reuse `<= 2`, zero corner watermarks or raw browser chrome appear in `media/inspect/*_strip.jpg` / `media/docs/*.png`, and `media/licenses.csv` is complete.
