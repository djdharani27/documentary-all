# File & Schema Contracts (`contracts`)

Every phase reads and writes deterministic machine-checked files inside the project directory.

## 1. Phase 1–2 Contracts
- **`ideas.md`:** Markdown with `>= 5` distinct angles (`Angle Title`, `Hook Premise`, `Viewer Pain Point`, `What Competitors Missed`, full specific `Source URLs`).
- **`research/sources.csv`:** `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (full URLs only; zero bare domain roots).
- **`research/claims.csv`:** `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`verified | disputed | gap`).
- **`script.md`:** Spoken narration with inline `[VISUAL: medium | on-screen intent | why]`, `[LOOP: OPEN|PAYOFF|RE-OPEN]`, and `[PAUSE: Xs]` tags (stripped automatically by `tts_align.py` and `captions.py`).

## 2. Phase 3–4 Contracts (`plan.json` & `shots.json`)
Each shot object in `shots.json` uses `[start_s, end_s)` half-open intervals:
```json
{
  "shot_id": "S01",
  "beat_id": "B01",
  "act": 1,
  "role": "show | orient | prove | contrast | consequence",
  "medium": "broll | still | doc_capture | 2d | 3d",
  "shot_size": "CU | MCU | MS | FS | WS",
  "layout_archetype": "annotated_map | split_proof | object_chart | pictogram | single_curve | kinetic_stat | zoomed_doc",
  "visual_intent": "Exact physical subject/action or evidence to show",
  "source_clip": "media/broll/example.mp4",
  "trim_start_s": 2.4,
  "speed": 1.0,
  "punch_in": 1.0,
  "overlay_badge": "DGCA · DEC 2026",
  "relevance_score": 8.5,
  "transition": "cut | dissolve | blur | dip_black | dip_white | flash | wipe | slide | whip_pan | zoom",
  "start_s": 0.0,
  "end_s": 3.4,
  "duration_s": 3.4
}
```
- **`media/licenses.csv`:** `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes`.

## 3. Phase 6–7 Contracts
- **`retention-map.json`:** Emitted by `scripts/retention_map.py`; tracks `first_5s_shots`, `cold_open_45s_shots`, `pattern_interrupt_count`, `max_interrupt_gap_s`, `midpoint_shots`, and `loop_opens_and_reopens` / `loop_payoffs`.
- **`audio/sfx_cues.json`:** JSON array of `{shot_id, offset_s, path, gain_db}` (never unanchored `time_s` for shot-linked events).
- **`audio/music_cues.json`:** JSON array of `{path, start_s, end_s, gain_db, fade_in_s, fade_out_s}` (distinct stem paths across acts when using multi-cue bed).
- **`qa/qa_routing.json`:** Emitted by `scripts/qa_mp4.py`; records `status` (`PASS | FAIL`), `route_back_to` (list of failing phases), measured MP4 metrics, and failure reasons.
- **`packaging.md`:** Final YouTube title options (`3` curiosity-gap titles), thumbnail visual brief + target text (`<= 4` words), and chapter timestamps.
