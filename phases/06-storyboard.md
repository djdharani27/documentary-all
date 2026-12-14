# Phase 6: Pre-Render Complete Storyboard Gate

- **Subagent Role:** Editorial Director
- **Inputs:** `brief-ledger.md`, `shots.json`, `scenes/renders/*`, `qa/*_1080p.png`, `media/inspect/*_strip.jpg`, `media/docs/*.png`, `voice/timings.json`
- **References:** [Craft Grammar](../references/craft-grammar.md), [Palette & Layout](../references/palette-and-layout.md)
- **Outputs:** `storyboard.html`, `storyboard.jpg`, `storyboard-review.md`
- **Next:** [07 — Mix, Render & QA](07-mix-and-render.md)

## Execution Instructions

1. **Generate Complete Visual Storyboard (`scripts/build_storyboard.py`):**
   - Run `scripts/build_storyboard.py` **before** final video assembly/encoding.
   - Produce both:
     - `storyboard.html` — interactive full-timeline storyboard showing every shot (`shot_id`, timecode `start–end`, duration, role, layout archetype, transition, full narration text, cropped B-roll/doc/graphic preview frame, and SFX/music cues).
     - `storyboard.jpg` — high-resolution visual contact sheet covering every shot in order.
2. **Director's Pre-Render Audit (`storyboard-review.md`):**
   - Inspect `storyboard.jpg` (`read_file`) end-to-end and verify:
     - Cold Open (`0:00–0:45`) alternates concrete proof and spatial context across `6–15` shots.
     - Zero consecutive graphic shots repeat the same card/header layout.
     - Zero corner watermarks, action mismatches, or `640×360` text collisions appear in any thumbnail.
     - Act-3 Visual Bookend closes the opening visual thread.
3. **Present Complete Storyboard to User:**
   - Share clickable links to `storyboard.html` and `storyboard.jpg` (plus any flagged fixes) with the user **before** running Phase 7 final render, unless the user explicitly pre-authorized autonomous end-to-end render without pausing.

## Handoff Gate

Do not run Phase 7 final video assembly/encode until `storyboard.html`, `storyboard.jpg`, and `storyboard-review.md` are generated, visually inspected, and approved (or all flagged visual issues in Phase 4/5 are resolved and regenerated in `storyboard.jpg`).
