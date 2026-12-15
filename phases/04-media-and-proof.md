# Phase 4: Multi-Source Footage, Archival Audio-Video & Chrome-Stripped Captures

- **Subagent Role:** Archival Media Producer
- **Inputs:** `shots.json`, `brief-ledger.md`, `research/sources.csv`, `research/claims.csv`
- **Skills & References:** [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md), [Contracts](../references/contracts.md)
- **Outputs:** `media/broll/*`, `media/archival/*`, `media/stills/*`, `media/plates/*`, `media/docs/*.png`, `media/inspect/*.jpg`, `media/licenses.csv`, updated `shots.json`
- **Next:** [05 — Graphics & 3D](05-graphics-and-3d.md)

## Execution Instructions

1. **Scout Topic-Specific Footage, Archival Audio-Video & Stills (Multi-Source + `/ask` `mode: scout`):**
   - Build search queries from each shot's **`visual_intent`** (never the bare topic word). Query **Pexels, Pixabay, Wikimedia Commons, Internet Archive, NASA/NOAA/public-domain archives, and YouTube CC / attributed fair-use news excerpts (`yt-dlp`)** in parallel and independently; cache candidates in `.media_cache/`.
   - **Archival Lead Clips (`audio_mode: "archival_lead"`):** For `cinematic`/`hybrid` films (`ColdFusion`, `fern` style), extract the exact historical broadcast, mission audio, speech, or news clip (`media/archival/*`) with **clean original audio preserved** (`trim_start_s` matched to exact spoken phrase).
   - **Vision Relevance Gate:** Sample 3 frames (`20%`, `50%`, `80%`) from each candidate via `ffmpeg`, inspect/score relevance (`0–10`) against `visual_intent`, and reject anything `< 7.0`.
   - **Best 2–5s Segment Selection:** Pick the strongest active segment (skipping intro slates/fades—never default `trim_start_s=0` blindly).
   - **Stylized Plate / Image-Gen / 2D Fallback (Never Generic Stock Filler):** When free stock/archival footage does not exist for a specific historical, technical, or interior scene, generate a **topic-matched stylized plate or editorial illustration** (`media/plates/*`, matching `palette-and-layout.md` lighting/grade and paired with `2.5D` parallax/motion in Phase 5/7) OR convert the shot to an animated `2d`/`3d` scene. Never pad with unrelated generic office/handshake stock.
   - **Topic-Adaptive Real-Media Target:** Aim for `>= 12` distinct visual clips/stills/plates (`2–5m`) or `>= 20–25` (`6m+`, or `>= 12` for diagram-heavy `hiddenindustrialgeo`-style films where `2d`/`3d` carry `60%+` of runtime). Cap reuse of any single source clip at `<= 2` shots (zero back-to-back repeats unless continuing an intentional visual spine).
2. **Capture Chrome-Stripped Primary Documents (`doc_capture`):**
   - Capture web pages via Playwright (`1920×1080`, `device_scale_factor=2`) stripping `header`, `nav`, `aside`, `footer`, ads, and cookie modals; fail loudly on HTTP `>= 400`, `< 120` chars (bot-blocks), or missing target phrase.
   - **Bot-Block / PDF Fallback:** If a target site blocks Playwright (`403`/Cloudflare), download the official PDF filing/archive snapshot (`curl`/Playwright PDF or Wayback URL) and render the exact page at high DPI (`pypdfium2`/`pdftoppm`)—never ship a broken/blocked capture.
   - Dim surrounding context (`~32%` opacity), export `<mark>` `getBoundingClientRect()` coordinates to `.meta.json`, and animate zoom-to-line + highlight sweep + `<= 6`-word callout per `vfx.md`.
3. **Mandatory Post-Crop Visual Inspection:**
   - Calculate exact crop/zoom (`1.12–1.25×` or edge-offset) to remove corner watermarks/tickers, generate post-crop 5-frame contact strips (`media/inspect/*_strip.jpg`), and visually inspect (`read_file`).
4. **Log Rights (`media/licenses.csv`):**
   - 10-column schema: `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes` (log `CC0`/`CC-BY`/`Public Domain`/`Editorial Fair Use - Brief Excerpt`/`Generated Plate` explicitly).

## Handoff Gate

Run `python scripts/validate_project.py --phase 4` to confirm every `broll`, `archival`, `still`, `plate`, and `doc_capture` shot points to an existing local file, max reuse `<= 2`, zero corner watermarks or raw browser chrome appear in `media/inspect/*_strip.jpg` / `media/docs/*.png`, and `media/licenses.csv` is complete.
