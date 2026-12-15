# Phase 6: Complete Visual Storyboard & Mandatory User Approval Gate

- **Subagent Role:** Editorial Director
- **Inputs:** `brief-ledger.md`, `script.md`, `shots.json`, `voice/timings.json`, `qa/*_1080p.png`, `media/inspect/*_strip.jpg`, `media/plates/*`, `media/docs/*.png`
- **Skills & References:** [Editing Skill](../skills/editing.md), [Infographics Skill](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md), [Ask Protocol](../references/ask.md)
- **Outputs:** `storyboard.html`, `storyboard.jpg`, `retention-map.json`, `storyboard-review.md`
- **Next:** **WAIT FOR USER APPROVAL** → then [07 — Mix, Render & QA](07-mix-and-render.md)

## Execution Instructions

1. **Build Pre-Render Retention Map (`retention-map.json`):**
   - Verify:
     - `0–3s` **Hook Text + Motion Payoff** and `0–20s` Hook + Stinger delivers an immediate paradox/shock + proof cuts,
     - **Zero dead static holds** (`> 4.5s` diagrams without `motion_beats` every `1.0–2.0s` or `> 6.5s` static stills without AI/3D/2.5D motion),
     - ColdFusion two-speed pacing (`12–15` shots/min overall, `15–19/min` in Crisis/Climax bursts, `8–11/min` in explanation/emotional valleys),
     - Light-vs-dark visual balance (`>= 35%` light-canvas diagrams, warm newsprint, or bright daylight archival footage—no monotonous dark stretches),
     - Safe zones respected (`>= 10%` bottom/side margins in `16:9`, `15–20%` bottom/right in `9:16`) and every source clip verified `>= 720p` post-crop (`hd_source_ok`),
     - Every `[LOOP: OPEN]` paired with `[LOOP: PAYOFF]`, midpoint turn active, and silence/waiting crosscut before the climax.

2. **Generate Complete Visual Storyboard (`storyboard.html` + `storyboard.jpg`):**
   - Build a clean, offline, interactive **`storyboard.html`** and full contact sheet **`storyboard.jpg`** covering **100% of shots in order**, grouped by ColdFusion's 6 stages / chapters, showing for every shot:
     - **Real visual frame preview** (the actual inspected archival trim, generated `plate_25d`, chrome-stripped newsprint crop, light-canvas diagram PNG, 3D keyframe, or chapter card),
     - Shot ID, timecode `[start_s – end_s]`, duration, `visual_register`, `shot_size`, and `transition`,
     - Exact narration line OR foreground `[ARCHIVAL_CLIP]` transcript,
     - Music cue / silence drop-out & sound-design note.

3. **Independent Director & `/ask` Review (`storyboard-review.md`):**
   - Inspect `storyboard.jpg` end-to-end (`read_file`), and optionally pass the opening, hardest blueprint, and climax sequence to `/ask` (`mode: creative`) for an unaided editorial read.
   - Verify zero mismatched stock logos/faces, zero raw browser navbars, zero black pillarbox bars, zero toy 3D primitives, zero PowerPoint pill-lists, and verbatim number parity with `research/claims.csv`.

4. **MANDATORY HARD STOP FOR USER APPROVAL:**
   - Give the user clickable `file://` links to `storyboard.html`, `storyboard.jpg`, `script.md`, and `storyboard-review.md`, plus a brief summary of runtime, visual mix, and audio/music plan.
   - **STOP HERE and wait for the user's explicit approval** (setting `storyboard_approved: true` in `brief-ledger.md`) **before** starting Phase 7 full video rendering—unless the user explicitly waived storyboard approval in their prompt.

## Handoff Gate

`storyboard.html`, `storyboard.jpg`, `retention-map.json`, and `storyboard-review.md` are complete and inspected, AND `brief-ledger.md` records `storyboard_approved: true` from the user before Phase 7 begins.
