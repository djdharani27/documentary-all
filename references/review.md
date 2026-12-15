# Audit & Upstream Repair Procedure (`review`)

When auditing an existing film (`final.mp4`), storyboard, or failed QA run, trace every symptom back to its owning phase instead of patching only the surface.

## 1. Inspect the Export First
1. Run `python scripts/qa_mp4.py` directly on `build/candidate.mp4` (or `final.mp4`) to measure `av_drift_s`, `actual_cpm`, `max_static_hold_s`, `silence_pct`, `channels`, `lufs`, `true_peak_dbtp`, and `sfx_per_min`, extract `qa/final_mp4_strip.jpg`, and write `qa/qa_routing.json` + `qa/report.md`.
2. Compare measured metrics against the `/REA` benchmarks in [Craft Grammar](craft-grammar.md) and the `narrative_mode` targets in `brief-ledger.md`.

## 2. Route Failures Back to the Owning Phase

| Symptom / Failed Gate | Owning Phase | Upstream Repair |
|---|---|---|
| Bare domain URLs, missing `ideas.md`, weak angle, no title/thumb lock | **Phase 1** ([01-research.md](../phases/01-research.md)) | Re-run concrete search queries (`youtube`, `reddit`, `news`, `filings`) and populate `ideas.md`, `brief-ledger.md`, and `research/sources.csv`. |
| Weak opening, vague figures, missing `[VISUAL]` / `[LOOP]` / `[ARCHIVAL_CLIP]` tags, word-budget overrun | **Phase 2** ([02-story-and-shots.md](../phases/02-story-and-shots.md)) | Rewrite opening to match `narrative_mode`, fix `target_words` budget, inject concrete comparisons, and refresh `storyboard-plan.html`. |
| Uniform cut durations, mispronounced words, broken Whisper alignment | **Phase 3** ([03-voice-and-timing.md](../phases/03-voice-and-timing.md)) | Re-synthesize honoring `[PAUSE: Xs]` and `[ARCHIVAL_CLIP]`, crossfade chunk joins, run ground-truth alignment, and snap cuts to pauses. |
| Unverified B-roll (`<7.0`), `trim=0`, bot-blocked doc PNGs, duplicates | **Phase 4** ([04-media-and-proof.md](../phases/04-media-and-proof.md)) | Re-scout with intent queries + 3-frame VLM score + stylized `plate`/`2d` fallback; use PDF/archive fallback for blocked docs. |
| Flat text slides, frozen `> 3.5s` anchors, mismatched 3D materials, clipped alpha overlays | **Phase 5** ([05-graphics-and-3d.md](../phases/05-graphics-and-3d.md)) | Map data via `infographics.md`, stage `1.0–3.5s` anchor progression, normalize 3D materials, pre-pad `window.sceneDuration`, and re-render with `render_scene.py`. |
| Missing midpoint re-hook, missing Act-3 bookend, >15s dead hold | **Phase 6** ([06-storyboard.md](../phases/06-storyboard.md)) | Rebuild `retention-map.json` and `storyboard.html` / `storyboard.jpg`, splitting dead holds before rendering. |
| A/V sync drift (`> 0.15s`), mono audio, unbound SFX, LUFS/TP out of bounds | **Phase 7** ([07-mix-and-render.md](../phases/07-mix-and-render.md)) | Re-run `assemble_video.py` with `xfade` pre-padding, re-bind `sfx_cues.json` via `shot_id`, duck music under both narrator & archival lead, and re-mix stereo (`-ac 2`). |
