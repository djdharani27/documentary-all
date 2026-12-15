# Phase 6: Pre-Render Complete Storyboard Gate

- **Subagent Role:** Editorial Director
- **Inputs:** `brief-ledger.md`, `shots.json`, `scenes/renders/*`, `qa/*_1080p.png`, `media/inspect/*_strip.jpg`, `media/docs/*.png`, `voice/timings.json`
- **Skills & References:** [Editing Skill](../skills/editing.md), [Infographics Skill](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md)
- **Outputs:** `storyboard.html`, `storyboard.jpg`, `retention-map.json`, `storyboard-review.md`
- **Next:** [07 — Mix, Render & QA](07-mix-and-render.md)

## Execution Instructions

1. **Generate Complete Visual Storyboard & Pre-Render Retention Map:**
   - Run `python scripts/retention_map.py --shots shots.json --script script.md --out retention-map.json --strict` to verify hook cut density (`>= 2` shots in `0–5s`), pattern interrupts (`<= 15s` max gap), midpoint re-hook (`40%–60%`), and `[LOOP: OPEN]` → `[LOOP: PAYOFF]` pairing before any final render.
   - Run `scripts/build_storyboard.py` **before** final video assembly/encoding to generate `storyboard.html` and `storyboard.jpg` covering every shot in order.
2. **Director's Pre-Render Audit (`storyboard-review.md`):**
   - Inspect `storyboard.jpg` (`read_file`) end-to-end and verify:
     - **Pacing:** `8.0–15.0 cuts/min`, Cold Open (`0:00–0:45`) cuts every `2–4s` across `8–15` varied shots, and zero static holds `> 6.5s`.
     - **No Sloppy Decks:** Zero multi-box PowerPoint cards, zero paragraph walls, and zero uncropped browser chrome on `doc_capture` shots.
     - **Visual & Media Variety:** `25+` distinct topic-specific clips/stills (`6m+`), zero consecutive duplicate `layout_archetype` cards, varied 3D camera angles, and Act-3 Visual Bookend.
     - **640×360 Legibility:** Zero corner watermarks or colliding labels.
3. **Present Storyboard:** Share clickable links to `storyboard.html` and `storyboard.jpg` with the user before Phase 7 unless autonomous end-to-end render was pre-authorized.

## Handoff Gate

Do not run Phase 7 until `storyboard.html`, `storyboard.jpg`, and `storyboard-review.md` pass all pacing, anti-PowerPoint, and visual variety checks.
