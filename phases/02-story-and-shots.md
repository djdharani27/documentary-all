# Phase 2: Story & Shot Architecture

- **Subagent Role:** Documentary Director & Scriptwriter
- **Inputs:** `brief-ledger.md`, `research/findings.md`, `research/claims.csv`
- **References:** [Craft Grammar](../references/craft-grammar.md), [Palette & Layout](../references/palette-and-layout.md)
- **Outputs:** `story-architecture.md`, `script.md`, `shots.json`
- **Next:** [03 — Voice & Timing](03-voice-and-timing.md)

## Execution Instructions

1. **Discover the Visual Spine (`story-architecture.md`):** Identify one recurring physical anchor (vessel, fleet, route, facility, balance sheet, machine) that evolves across Acts 1–3 and returns in an **Act-3 Visual Bookend**. Map the act structure using strict `But... / Therefore...` causal links and **Nested Open Loops** every `45–75s`.
2. **Write the Narration (`script.md`):**
   - Target **`1,200–1,800` spoken words** for an `8–12 min` documentary (or match the user's requested duration in `brief-ledger.md`).
   - **Cold Open (`0:00–0:45`):** Open directly on a specific date, place, or physical anomaly, alternating real footage and spatial orientation across `6–15` shots into the central paradox.
   - Translate abstract numbers into tangible physical scale. Leave natural breathing room (`0.4–1.0s` pauses at key turns; occasional `2–5s` raw-footage moments).
3. **Break Beats into Varied Shots (`shots.json`) & Divergent Ideation (`/ask`):**
   - Split every beat into **`2–5` complementary shots** (`show / prove / explain / orient / contrast / consequence`).
   - Whenever an abstract line lacks an obvious physical visual, invoke **`/ask` (`mode: creative`)** to generate 4 non-generic visual treatments before locking `shots.json`.
   - Assign each shot an explicit layout archetype from [Palette & Layout](../references/palette-and-layout.md) so no two consecutive graphic shots repeat the same template.
   - Schema for `shots.json`: array of `{shot_id, beat_id, act, role, medium ("broll"|"still"|"2d"|"3d"|"doc_capture"), layout_archetype, narration_text, visual_spec, sfx_cues, transition_in, target_duration_s}`.

## Handoff Gate

Verify `script.md` word count matches `brief-ledger.md` scope, every factual claim in `script.md` maps to a `claim_id` in `research/claims.csv`, `shots.json` has zero consecutive duplicate `layout_archetype` cards, and `24%–60%` of planned runtime uses real `broll`/`still`/`doc_capture` evidence.
