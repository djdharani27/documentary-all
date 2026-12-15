# Audit & Upstream Repair Procedure (`review`)

When auditing an existing film (`final.mp4`), storyboard, or failed QA run, inspect the actual rendered video frames and audio streams directly—never trust a summary `PASS` file without verifying the pixels and waveform.

## 1. Inspect the Export First
1. Run `ffprobe`, `ebur128`, `silencedetect`, `cropdetect`, and `select='gt(scene,0.12)'` directly on `build/candidate.mp4` (or `final.mp4`), extract `qa/final_mp4_strip.jpg` covering every shot, and populate `qa/visual_audit.json`, `qa/qa_routing.json`, and `qa/report.md`.
2. Compare measured metrics (`av_drift_s`, `actual_cpm`, `channels`, `lufs`, `true_peak_dbtp`, `unvoiced_ratio`, `light_register_ratio`) against ColdFusion benchmarks in [Craft Grammar](craft-grammar.md).

## 2. Route Failures Back to the Owning Phase

| Symptom / Failed Gate | Owning Phase | Upstream Repair |
|---|---|---|
| Bare domain URLs, weak ColdFusion angle, missing title/thumbnail lock | **Phase 1** ([01-research.md](../phases/01-research.md)) | Re-run searches, fix `research/sources.csv` to full specific URLs, extract tactile analogies and archival audio leads. |
| Generic 10s filler intro, vague quantifiers, numbers disagree with `claims.csv` | **Phase 2** ([02-story-and-shots.md](../phases/02-story-and-shots.md)) | Rewrite around ColdFusion's 6-stage arc, enforce exact claim numbers + analogies, add `[ARCHIVAL_CLIP]` silences, re-scout cuts via `/ask`. |
| Chunk seams, mispronounced names, uniform `~5.4s` cuts, missing archival captions | **Phase 3** ([03-voice-and-timing.md](../phases/03-voice-and-timing.md)) | Re-synthesize with `15–30 ms` chunk crossfades, align against `script.md` words, snap cuts to breaths & archival clips. |
| Off-topic stock (`wrong logo`), pillarbox bars, raw navbars, bare URLs in `licenses.csv` | **Phase 4** ([04-media-and-proof.md](../phases/04-media-and-proof.md)) | Reject mismatched B-roll, generate cohesive `2.5D` plates (`image-generator`), strip DOM chrome properly (or use PDF render fallback). |
| Identical `.pill` slides, toy `BoxGeometry` 3D, missing map coastlines, dark monotony | **Phase 5** ([05-graphics-and-3d.md](../phases/05-graphics-and-3d.md)) | Rebuild using Natural Earth GeoJSON maps, light-canvas `shot_272` blueprints, real-axes charts, or `.glb` 3D; re-check `640×360`. |
| Missing user approval or unbalanced storyboard flow | **Phase 6** ([06-storyboard.md](../phases/06-storyboard.md)) | Regenerate visual `storyboard.html` + `storyboard.jpg` with real frame previews and obtain explicit user approval before rendering. |
| A/V sync drift (`> 0.15s`), mono audio, single looped music MP3, unbound `time_s` SFX | **Phase 7** ([07-mix-and-render.md](../phases/07-mix-and-render.md)) | Re-mix stereo (`-ac 2`) with distinct act stems + `shot_id` SFX, pre-pad outgoing `xfade` clips, re-encode, and complete `qa/visual_audit.json`. |
