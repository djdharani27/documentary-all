# Phase 4: Topic-Specific Media & Chrome-Stripped Captures

- **Subagent Role:** Archival Media Producer
- **Inputs:** `shots.json`, `research/sources.csv`, `research/claims.csv`
- **Skills & References:** [VFX Skill](../skills/vfx.md), [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `media/broll/*`, `media/stills/*`, `media/docs/*.png`, `media/inspect/*.jpg`, `media/licenses.csv`, updated `shots.json`
- **Next:** [05 — Graphics & 3D](05-graphics-and-3d.md)

## Execution Instructions

1. **Scout Topic-Specific Footage & Stills (`scripts/scout_media.py` + `/ask` `mode: scout`):**
   - Run `python scripts/scout_media.py --shots shots.json --project-dir . --threshold 7.0` to build search queries from each line's **`visual_intent`** (never the bare topic word), query **Pexels, Pixabay, Wikimedia Commons, Internet Archive, and YouTube CC** independently (one source failure never blocks the rest), and cache results in `.media_cache/`.
   - **Vision Relevance Gate:** Sample 3 frames (`sample_candidate_frames`) from each candidate, score relevance (`0–10`) against `visual_intent`, and reject anything `< 7.0`.
   - **Best 2–4s Segment Selection:** Use `pick_best_segment()` to select the strongest 2–4s window (never default `trim=0` intro slates).
   - **No-Match Fallback:** If no candidate passes `>= 7.0`, convert the shot to an animated `2d` infographic or evidence card—**never pad with generic stock filler**.
   - Source at least **`12+` distinct clips/stills** (`2–5m`) or **`25+` distinct clips/stills** (`6m+`). Cap reuse of any single source file at **`<= 2` shots** (zero back-to-back repeats).
2. **Capture Chrome-Stripped Primary Documents (`scripts/capture_doc.py`):**
   - For `doc_capture` shots, run `capture_doc.py` with `--clean-chrome` and `--selector` to strip navbars/sidebars/ads and crop tightly to the masthead + target paragraph. Apply static contrast-gating (`--dim-context`) or DOM-measured `<mark>` highlights per `vfx.md`.
3. **Mandatory Post-Crop Visual Inspection (`scripts/inspect_media.py`):**
   - Calculate exact crop/zoom (`1.12–1.25×` or edge-offset) to remove corner watermarks/tickers, generate post-crop 5-frame contact strips (`media/inspect/*_strip.jpg`), and inspect visually (`read_file`).
4. **Log Rights (`media/licenses.csv`):**
   - 10-column schema: `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes`.

## Handoff Gate

Confirm every `broll`, `still`, and `doc_capture` shot points to a local file, distinct media count meets `>= 12` (`2–5m`) or `>= 25` (`6m+`), max reuse `<= 2`, zero corner watermarks or raw browser chrome appear in `media/inspect/*_strip.jpg` / `media/docs/*.png`, and `media/licenses.csv` is complete.
