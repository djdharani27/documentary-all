# Phase 2: Story & Shot Architecture

- **Subagent Role:** Documentary Director & Editor
- **Inputs:** `brief-ledger.md`, `research/findings.md`, `research/claims.csv`
- **Skills & References:** [Scriptwriting Skill](../skills/scriptwriting.md), [Editing Skill](../skills/editing.md), [Infographics Skill](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md), [Palette & Layout](../references/palette-and-layout.md)
- **Outputs:** `story-architecture.md`, `script.md`, `shots.json`
- **Next:** [03 — Voice & Timing](03-voice-and-timing.md)

## Execution Instructions

1. **Discover the Visual Spine (`story-architecture.md`):** Identify one recurring physical anchor (vessel, fleet, route, facility, balance sheet, machine) that evolves across Acts 1–3 and returns in an **Act-3 Visual Bookend**. Map the act structure using strict `But... / Therefore...` causal links and **Nested Open Loops** every `45–75s`.
2. **Write High-Retention Narration (`script.md`) via `scriptwriting.md`:**
   - Apply the **30 Rules** and **6-Phase Master Scriptwriting Workflow** (`scriptwriting.md`), targeting **`1,200–1,800` spoken words** (`155–165 WPM`) for an `8–12 min` documentary (or match `brief-ledger.md`).
   - **Hook Engineering:** Open directly on the sharpest contradiction + immediate stakes (`Premise → Expectation → Contradiction → Stakes → Mystery → Escalating Questions`)—zero channel formalities or banned AI phrases.
   - **Pure TTS-Ready Output:** Write numbers, currencies, and percentages in naturally pronounceable form; keep `script.md` pure spoken narration with paragraph breaks for pauses (no camera/SFX directions inside `script.md`).
   - Run the **15-Point Retention Audit & `>= 90/100` Rubric** (using `/ask` if hooks or transitions feel flat) before locking `script.md`.
3. **Shot-by-Shot Direction (`shots.json`) via `editing.md` + `/ask`:**
   - Split every beat into **`2–5` complementary shots** (`show / prove / explain / orient / contrast / consequence`). Target **`8–15 cuts/min`** overall (`48–90+` shots for a `6–8m` film). Never hold a static `broll`/`still` shot `> 6.5s`.
   - For every Cold Open beat, major turn, or abstract line, invoke **`/ask` (`mode: creative`)** per `editing.md` to scout concrete editing treatments before locking `shots.json`.
   - Choose each shot's visual form per `infographics.md` based on what the information needs—**zero boxed PowerPoint summary slides**, max `<= 6`-word callouts.
   - Schema: `{shot_id, beat_id, act, role, medium ("broll"|"still"|"2d"|"3d"|"doc_capture"), layout_archetype, narration_text, visual_spec, sfx_cues, transition_in, target_duration_s}`.

## Handoff Gate

Verify `script.md` word count matches `brief-ledger.md`, every claim maps to `research/claims.csv`, `shots.json` hits **`8.0–15.0 cuts/min`** with zero static holds `> 6.5s`, zero consecutive duplicate `layout_archetype` cards, and `25%–60%` real `broll`/`still`/`doc_capture` share.
