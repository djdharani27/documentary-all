# Phase 4: Media & Primary Captures

- **Subagent Role:** Archival Media Producer
- **Inputs:** `shots.json`, `research/sources.csv`, `research/claims.csv`
- **References:** [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `media/broll/*`, `media/docs/*.png`, `media/inspect/*.jpg`, `media/licenses.csv`, updated `shots.json`
- **Next:** [05 — Graphics & 3D](05-graphics-and-3d.md)

## Execution Instructions

1. **Scout Diverse, Action-Matched Footage (`/ask` `mode: scout`):**
   - Source at least `8–12` distinct clips (`2–5m`) or `18+` distinct clips (`8m+`), plus high-res archival stills for Ken Burns (`2–7%` zoom). Cap reuse of any single source file at **`<= 2` shots**.
   - Verify literal action match (e.g., parked/grounded subject when narration describes grounding, active motion when narration describes operations).
2. **Capture Authentic Primary Documents (`scripts/capture_doc.py`):**
   - For `doc_capture` shots, capture the real canonical URL/PDF/post via Playwright (`1920×1080`, `device_scale_factor=2`) and apply either **static contrast-gating** (`fern` style) or **DOM-measured Gold `<mark>` highlights** (`neueconomics` style). Never fabricate rounded-box mock documents.
3. **Mandatory Post-Crop Visual Inspection (`scripts/inspect_media.py`):**
   - Calculate exact crop/zoom (`1.12–1.22×` or asymmetric edge crop when needed—never blind `1.04×`) to remove corner watermarks/tickers, then run `scripts/inspect_media.py` to generate **post-crop 5-frame contact strips** (`media/inspect/*_strip.jpg`).
   - Visually inspect every strip (`read_file`) to confirm clean corners, high resolution, and exact action match. Reject or re-crop any failing clip; if a shot remains unavailable after 2 targeted `/ask` rounds, pivot to an honest archival still, document capture, or labeled reconstruction.
4. **Log Rights (`media/licenses.csv`):**
   - Use the exact 10-column schema: `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes`.

## Handoff Gate

Confirm every `broll`, `still`, and `doc_capture` shot in `shots.json` points to an existing local file, every `broll`/`still` has an inspected `media/inspect/*_strip.jpg` showing zero corner watermarks after cropping, max reuse per source is `<= 2`, and `media/licenses.csv` has all 10 columns populated.
