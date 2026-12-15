# File & Schema Contracts (`contracts`)

Every phase reads and writes deterministic machine-checked files inside the project directory.

## 1. Phase 1–2 Contracts
- **`ideas.md`:** Markdown with `>= 5` distinct angles (`Angle Title`, `Hook Premise`, `Viewer Pain Point`, `What Competitors Missed`, full specific `Source URLs`).
- **`brief-ledger.md`:** Must lock `topic`, `central_question`, `audience`, `target_minutes`, `narrative_mode` (`analytical | cinematic | hybrid`), `style_profile`, `music_strategy`, `voice_profile`, `voice_ref` (optional), `working_title`, `thumbnail_concept`, and `caption_mode`.
- **`research/sources.csv`:** `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (full URLs only; zero bare domain roots).
- **`research/claims.csv`:** `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`verified | disputed | gap`).
- **`script.md`:** Spoken narration with inline `[VISUAL: medium | on-screen intent | why]`, `[LOOP: OPEN|PAYOFF|RE-OPEN]`, `[PAUSE: Xs]`, and `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]` tags (stripped automatically before TTS synthesis and caption diff checks).

## 2. Phase 2–7 Unified Shot Schema (`shots.json`)
`shots.json` uses one canonical schema across all phases. Phase 2 populates planning fields (`target_duration_s`, `narration_text`, `visual_intent`); Phase 3 locks exact `[start_s, end_s)` half-open intervals and `duration_s`; Phase 4–5 populate `source_clip`, `trim_start_s`, `overlay_scene`, and `relevance_score`.

```json
{
  "shot_id": "S01",
  "beat_id": "B01",
  "act": 1,
  "role": "show | orient | prove | contrast | consequence | tension",
  "medium": "broll | archival | still | plate | doc_capture | 2d | 3d",
  "shot_size": "ECU | CU | MCU | MS | FS | WS",
  "layout_archetype": "none | annotated_map | split_proof | object_chart | pictogram | single_curve | kinetic_stat | zoomed_doc | chapter_card",
  "data_shape": "none | time_series | ratio | geography | mechanism | hero_stat | document | narrative",
  "overlay_alpha": false,
  "overlay_scene": "scenes/renders/S01_overlay.mov",
  "audio_mode": "narrated | archival_lead | silent_beat",
  "narration_text": "Exact spoken line or archival clip excerpt for this shot",
  "visual_intent": "Exact physical subject/action, archival moment, or evidence to show",
  "source_clip": "media/broll/example.mp4",
  "trim_start_s": 2.4,
  "speed": 1.0,
  "punch_in": 1.0,
  "overlay_badge": "DGCA · DEC 2026",
  "relevance_score": 8.5,
  "transition": "cut | dissolve | blur | dip_black | dip_white | flash | wipe | slide | whip_pan | zoom | fade",
  "transition_dur_s": 0.0,
  "target_duration_s": 3.4,
  "start_s": 0.0,
  "end_s": 3.4,
  "duration_s": 3.4
}
```
- **`media/licenses.csv`:** `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes`.

## 3. Phase 6–7 Contracts
- **`retention-map.json`:** Pre-render audit tracking `first_5s_shots`, `cold_open_45s_shots`, `pattern_interrupt_count`, `max_interrupt_gap_s`, `midpoint_shots`, `act3_payoff_shots`, and `loop_opens_and_reopens` / `loop_payoffs`.
- **`audio/sfx_cues.json`:** JSON array of `{shot_id, offset_s, path, gain_db}` (never unanchored `time_s` for shot-linked events).
- **`audio/music_cues.json`:** JSON array of `{path, start_s, end_s, gain_db, fade_in_s, fade_out_s}` (distinct stem paths across acts when using multi-cue bed).
- **`qa/qa_routing.json`:** Post-encode MP4 QA output recording `status` (`PASS | FAIL`), `route_back_to` (list of failing phases), measured MP4 metrics (`video_dur_s`, `audio_dur_s`, `av_drift_s`, `lufs`, `true_peak_dbtp`, `channels`, `sfx_per_min`, `actual_cpm`, `max_static_hold_s`), and failure reasons.
- **`packaging.md`:** Final YouTube title options (`3` curiosity-gap titles), thumbnail visual brief + target text (`<= 4` words), optional `thumbnail.png`, and chapter timestamps.
