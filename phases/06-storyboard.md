# Phase 6: Pre-Render Complete Visual Storyboard Gate

- **Subagent Role:** Editorial Director
- **Inputs:** `brief-ledger.md`, `shots.json`, `scenes/renders/*`, `qa/*_1080p.png`, `media/inspect/*_strip.jpg`, `media/docs/*.png`, `voice/timings.json`
- **Skills & References:** [Editing Skill](../skills/editing.md), [Infographics Skill](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md)
- **Outputs:** `storyboard.html`, `storyboard.jpg`, `retention-map.json`, `storyboard-review.md`
- **Next:** [07 — Mix, Render & QA](07-mix-and-render.md)

## Execution Instructions

1. **Generate Full Visual Storyboard & Pre-Render Retention Map:**
   - Build `retention-map.json` verifying:
     - Opening engagement matches `narrative_mode` (`>= 2` visual changes or atmospheric hook beats in `0–5s`, `6–15` varied shots in `0–45s`),
     - Pattern-interrupt gap `<= 15s` (or evolving anchor change every `<= 3.5s`),
     - Active reversal/re-hook inside the `40%–60%` midpoint window,
     - **Act-3 climax acceleration & Visual Bookend payoff** in the final `15%`,
     - Every `[LOOP: OPEN]` paired with `[LOOP: PAYOFF]`.
   - Run `python scripts/build_storyboard.py --mode full` to generate the interactive offline `storyboard.html` and full contact sheet `storyboard.jpg` displaying **actual rendered frames** for every shot in order before final assembly.
2. **Director's Pre-Render Audit (`storyboard-review.md`):**
   - Inspect `storyboard.jpg` (`read_file`) end-to-end and verify:
     - **Two-Speed Pacing:** Matches `narrative_mode` shot density (`6.5–18.0` shots/min), Cold Open hits smoothly, zero unmoving static holds `> 6.5s` (unless marked `silent_beat` / `archival_lead` testimony), and evolving anchors progress visually every `<= 3.5s`.
     - **No Sloppy Decks:** Zero multi-box PowerPoint cards, zero paragraph walls, and zero uncropped browser chrome on `doc_capture` shots.
     - **Visual Variety & Cohesion:** Unified color/grade across real footage, plates, 2D overlays, and 3D; varied shot sizes & 3D camera angles; Act-3 Visual Bookend lands clearly.
     - **640×360 Legibility:** Zero corner watermarks or colliding labels.
3. **Present Storyboard:** Share clickable links to `storyboard.html` and `storyboard.jpg` with the user before Phase 7 unless autonomous end-to-end render was pre-authorized.

## Handoff Gate

Do not run Phase 7 until `storyboard.html`, `storyboard.jpg`, `retention-map.json`, and `storyboard-review.md` pass all pacing, anti-PowerPoint, legibility, and narrative-arc checks.
