# Audit & Upstream Repair Procedure (`review`)

When auditing an existing film (`final.mp4`), storyboard, or failed QA run, trace every symptom back to its owning phase instead of patching only the surface.

## 1. Inspect the Export First
1. Run FFmpeg/ffprobe diagnostics (`select='gt(scene,0.22)'`, `ebur128`, `silencedetect`, `ffprobe`) directly on `build/candidate.mp4` (or `final.mp4`), extract `qa/final_mp4_strip.jpg`, and write `qa/qa_routing.json` + `qa/report.md`.
2. Compare measured metrics (`actual_cpm`, `max_actual_gap_s`, `silence_pct`, `channels`, `lufs`, `unverified_broll_count`) against the `/REA` benchmarks in [Craft Grammar](craft-grammar.md).

## 2. Route Failures Back to the Owning Phase

| Symptom / Failed Gate | Owning Phase | Upstream Repair |
|---|---|---|
| Bare domain URLs, missing `ideas.md`, weak angle | **Phase 1** ([01-research.md](../phases/01-research.md)) | Re-run concrete search queries (`youtube`, `reddit`, `news`, `filings`) and populate `ideas.md` + `research/sources.csv`. |
| Slow >5s intro, vague figures, missing `[VISUAL]` / `[LOOP]` tags | **Phase 2** ([02-story-and-shots.md](../phases/02-story-and-shots.md)) | Rewrite hook (`<=5s` stakes + open loop), inject concrete comparisons, and declare `[VISUAL]` + `[LOOP]` per line. |
| Uniform cut durations (`~5.4s`), missing pauses, mispronounced numbers | **Phase 3** ([03-voice-and-timing.md](../phases/03-voice-and-timing.md)) | Re-synthesize honoring `[PAUSE: Xs]`, normalize symbols, and snap cuts to `cut_word` / `>= 0.25s` pauses. |
| Unverified B-roll (`<7.0`), `trim=0`, bot-blocked doc PNGs, duplicates | **Phase 4** ([04-media-and-proof.md](../phases/04-media-and-proof.md)) | Re-scout with intent queries + 3-frame VLM score + `2d` fallback; re-capture docs with zoom-to-line animation. |
| Flat text slides, frozen >1.5s graphics, static stills | **Phase 5** ([05-graphics-and-3d.md](../phases/05-graphics-and-3d.md)) | Map data via `infographics.md`, stage `0.5–1.5s` micro-motion (`motion.md`), add `ken_burns` / `2.5D` parallax. |
| Missing midpoint re-hook, >15s interrupt gap | **Phase 6** ([06-storyboard.md](../phases/06-storyboard.md)) | Rebuild `retention-map.json` and split long holds or inject pattern interrupts before rendering. |
| Actual cuts <7.5/min, mono audio, unbound SFX, LUFS out of bounds | **Phase 7** ([07-mix-and-render.md](../phases/07-mix-and-render.md)) | Re-bind `sfx_cues.json` via `shot_id`, use distinct music stems per act, re-mix stereo (`-ac 2`) and re-encode. |
