# Audit & Upstream Repair Procedure (`review`)

When auditing an existing film (`final.mp4`), storyboard, or failed QA run, inspect the actual rendered video frames and audio streams directly—never trust a summary `PASS` file without verifying the pixels and waveform.

## 1. Inspect the Export First
1. Run `ffprobe`, `ebur128`, `silencedetect`, `cropdetect`, and `select='gt(scene,0.12)'` directly on `build/candidate.mp4` (or `final.mp4`), extract `qa/final_mp4_strip.jpg` covering every shot, and populate `qa/visual_audit.json`, `qa/qa_routing.json`, and `qa/report.md`.
2. Compare measured metrics (`av_drift_s`, `actual_cpm`, `channels`, `lufs`, `true_peak_dbtp`, `unvoiced_ratio`, `light_register_ratio`) against ColdFusion benchmarks in [Craft Grammar](craft-grammar.md).

## 2. Route Failures Back to the Owning Phase

| Symptom / Failed Gate | Owning Phase | Upstream Repair |
|---|---|---|
| Bare domain URLs, weak ColdFusion angle, missing title/thumbnail A/B or Series Bible | **Phase 1** ([01-research.md](../phases/01-research.md)) | Re-run searches, fix `research/sources.csv` to full specific URLs, lock Series Bible, A/B covers, asset checklist, and archival audio leads. |
| Generic 10s filler intro, vague quantifiers, slow > 4.5s diagram holds, missing VFX/audio cues | **Phase 2** ([02-story-and-shots.md](../phases/02-story-and-shots.md)) | Rewrite around ColdFusion's 6-stage arc, add `hook_text` / `emphasis_words` / `motion_beats` / `vfx_stack` / `audio_plan`, split long holds, re-scout cuts via `/ask`. |
| Chunk seams, flat dry VO, mispronounced names, uniform `~5.4s` cuts | **Phase 3** ([03-voice-and-timing.md](../phases/03-voice-and-timing.md)) | Apply warm EQ + `2:1` compression, re-synthesize with `15–30 ms` chunk crossfades, align against `script.md` words, snap cuts & callouts to word timings. |
| Off-topic stock (`wrong logo`), pillarbox bars, `< 720p` post-crop upscale, baked yellow boxes, raw navbars | **Phase 4** ([04-media-and-proof.md](../phases/04-media-and-proof.md)) | Reject low-res/cropped upscales & mismatched B-roll, use moving AI video or layered `2.5D` plates, keep docs unhighlighted for live sweep, strip DOM chrome. |
| Identical `.pill` slides, flat unshaded SVG, safe-zone clip at bottom/edge, missing particles/bloom/DoF | **Phase 5** ([05-graphics-and-3d.md](../phases/05-graphics-and-3d.md)) | Add shaded depth, word-synced callouts, live highlighter sweep + DoF blur, bloom/particles/shake, `10%`/`15–20%` safe margins, and Natural Earth / `.glb` fidelity. |
| Missing user approval or unbalanced storyboard flow | **Phase 6** ([06-storyboard.md](../phases/06-storyboard.md)) | Regenerate visual `storyboard.html` + `storyboard.jpg` verifying safe zones, VFX/audio plan, and `>= 720p` sources before approval. |
| Flat ambient drone loop, hard gaps instead of J/L cuts, unmatched grades, A/V drift | **Phase 7** ([07-mix-and-render.md](../phases/07-mix-and-render.md)) | Replace with melodic electronic stems + risers/impacts/J-L cuts, beat-matched trims, cohesive LUT/grain, `crf 14–16` encode, and `qa/visual_audit.json`. |
| Weak `0–3s` retention, low CTR, missed engagement loop | **Phase 8** ([08-publish-and-iterate.md](../phases/08-publish-and-iterate.md)) | Update `packaging.md`, swap `thumbnail_b.png` / Title B, pin question comment, and feed findings in `iteration-log.md` back to Phase 1. |
