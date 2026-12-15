# File & Schema Contracts (`contracts`)

Every phase reads and writes deterministic machine-checked files inside the project directory.

## 1. Phase 1–2 Contracts
- **`ideas.md`:** Markdown with `>= 5` distinct ColdFusion angles (`Angle Title`, `ColdFusion Working Title`, `Hook Paradox`, `Human/Sensory Core`, `What Competitors Missed`, full specific `Source URLs`).
- **`brief-ledger.md`:** Must record `topic`, `central_question`, `audience`, `target_minutes` (`12–22 min` default), `working_title`, `thumbnail_concept` (`<= 4` words), `brand_name` / `watermark_text` (optional configurable brand slot), `voice_profile` (`warm_reflective`), `voice_ref` (optional), `caption_mode`, and **`storyboard_approved: false`** (flipped to `true` only after Phase 6 user approval).
- **`research/sources.csv`:** `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (**full specific item URLs only**—zero bare domain roots).
- **`research/claims.csv`:** `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`verified | disputed | gap`).
- **`script.md`:** Spoken narration with inline `[VISUAL: visual_register | what must be shown | why]`, `[LOOP: OPEN|PAYOFF|RE-OPEN]`, `[PAUSE: Xs]`, and `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]` tags (stripped before TTS synthesis).

## 2. Phase 2–7 Unified Shot Schema (`shots.json`)
`shots.json` uses one canonical schema across all phases. Phase 2 fills planning fields; Phase 3 locks exact `[start_s, end_s)` half-open intervals; Phase 4–5 fill `source_clip`, `trim_start_s`, `overlay_scene`, and `relevance_score`.

```json
{
  "shot_id": "S01",
  "beat_id": "B01",
  "stage": "hook | setup | escalation | turn | climax | outro",
  "role": "hook | show | orient | prove | contrast | consequence | tension | climax_wait | payoff",
  "visual_register": "light_blueprint | archival_doc | archival_footage | plate_25d | spatial_3d | chapter_card | alpha_overlay",
  "shot_size": "ECU | CU | MCU | MS | FS | WS",
  "layout_archetype": "none | blueprint_cutaway | tilted_newsprint | geo_map | single_axis_chart | alpha_stat | spatial_3d | chapter_card",
  "overlay_alpha": false,
  "overlay_scene": "scenes/renders/S01_overlay.mov",
  "audio_mode": "narrated | archival_lead | silent_beat",
  "narration_text": "Exact spoken line or foreground archival quote",
  "visual_intent": "Exact physical subject, archival clip, diagram, or 3D moment to show",
  "source_clip": "media/archival/example.mp4",
  "trim_start_s": 2.4,
  "speed": 1.0,
  "punch_in": 1.0,
  "overlay_badge": "GET: 137:35",
  "relevance_score": 8.5,
  "transition": "cut | dissolve | fade | dip_black | blur | wipe | slide | whip_pan | zoom | flash",
  "transition_dur_s": 0.0,
  "target_duration_s": 3.4,
  "start_s": 0.0,
  "end_s": 3.4,
  "duration_s": 3.4
}
```
- **`media/licenses.csv`:** `asset_id,local_path,source_url,creator,license_basis,allowed_use,attribution,retrieval_date,evidence_path,crop_and_trim_notes` (**specific item URLs only**, zero bare homepages).

## 3. Phase 6–7 Contracts
- **`retention-map.json`:** Verifies `hook_0_20s_shots`, `crisis_burst_cpm`, `explanation_valley_cpm`, `light_register_ratio`, `unvoiced_ratio`, `midpoint_turn_shots`, `climax_wait_shots`, and `loop_opens` / `loop_payoffs`.
- **`audio/sfx_cues.json`:** JSON array of `{shot_id, offset_s, path, gain_db}` (never unanchored `time_s`).
- **`audio/music_cues.json`:** JSON array of `{path, start_s, end_s, gain_db, fade_in_s, fade_out_s}` (distinct stem file paths across acts).
- **`qa/visual_audit.json`:** Per-shot inspection log created in Phase 7 after inspecting `qa/final_mp4_strip.jpg`:
  ```json
  [
    {
      "shot_id": "S01",
      "chrome_free": true,
      "no_watermark": true,
      "no_pillarbox": true,
      "subject_matches_narration": true,
      "not_powerpoint_card": true,
      "numbers_match_claims": true,
      "notes": "Verified clean archival frame"
    }
  ]
  ```
- **`qa/qa_routing.json`:** Post-encode MP4 QA output recording `status` (`PASS | FAIL`), `route_back_to`, measured metrics (`video_dur_s`, `audio_dur_s`, `av_drift_s`, `lufs`, `true_peak_dbtp`, `channels`, `sfx_per_min`, `actual_cpm`, `visual_audit_passed`), and failure reasons.
- **`packaging.md`:** 3 ColdFusion titles, `1280×720` thumbnail visual brief (`<= 4` words) + optional `thumbnail.png`, and chapter timestamps.
