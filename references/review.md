# Audit & Upstream Repair Procedure (`review`)

When auditing an existing film (`final.mp4`), storyboard, or failed QA run, trace every symptom back to its owning phase instead of patching only the symptoms on the surface.

## 1. Inspect the Export First
1. Run `python scripts/qa_mp4.py --mp4 build/candidate.mp4 --shots shots.json --project-dir .` (or on `final.mp4`).
2. Read `qa/report.md`, `qa/qa_routing.json`, and inspect `qa/final_mp4_strip.jpg` visually.
3. Compare measured metrics (`actual_cpm`, `max_actual_gap_s`, `silence_pct`, `channels`, `lufs`, `unverified_broll_count`) against the `/REA` benchmarks in [Craft Grammar](craft-grammar.md).

## 2. Route Failures Back to the Owning Phase

| Symptom / Failed Gate | Owning Phase | Upstream Repair |
|---|---|---|
| Bare domain URLs, missing `ideas.md`, weak angle | **Phase 1** ([01-research.md](../phases/01-research.md)) | Re-run concrete search queries (`youtube`, `reddit`, `news`, `filings`) and populate `ideas.md` + `research/sources.csv`. |
| Slow >5s intro, vague figures, missing `[VISUAL]` / `[LOOP]` tags | **Phase 2** ([02-story-and-shots.md](../phases/02-story-and-shots.md)) | Rewrite hook (`<=5s` stakes + open loop), inject concrete comparisons, and declare `[VISUAL]` + `[LOOP]` per line. |
| Uniform cut durations (`~5.4s`), missing pauses, mispronounced numbers | **Phase 3** ([03-voice-and-timing.md](../phases/03-voice-and-timing.md)) | Re-run `tts_align.py` (honoring `[PAUSE: Xs]`) and `lock_timeline.py` (`cut_word` / pause-snapped `cut_s`). |
| Unverified B-roll (`<7.0`), `trim=0`, bot-blocked doc PNGs, duplicates | **Phase 4** ([04-media-and-proof.md](../phases/04-media-and-proof.md)) | Re-run `scout_media.py` (intent queries + VLM score + `2d` fallback) and `capture_doc.py --animate-html`. |
| Flat text slides, frozen >1.5s graphics, static stills | **Phase 5** ([05-graphics-and-3d.md](../phases/05-graphics-and-3d.md)) | Map data via `infographics.md`, stage `0.5–1.5s` micro-motion (`motion.md`), add `ken_burns` / `2.5D` parallax. |
| Missing midpoint re-hook, >15s interrupt gap | **Phase 6** ([06-storyboard.md](../phases/06-storyboard.md)) | Run `retention_map.py --strict` and split long holds or inject pattern interrupts before rendering. |
| Actual cuts <7.5/min, mono audio, unbound SFX, LUFS out of bounds | **Phase 7** ([07-mix-and-render.md](../phases/07-mix-and-render.md)) | Re-bind `sfx_cues.json` via `shot_id`, use distinct music cues per act, re-run `mix_audio.py` + `assemble_video.py`. |
