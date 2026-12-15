# Phase 2: Story, Shot Architecture & Pre-Production Plan Board

- **Subagent Role:** Documentary Director & Editor
- **Inputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/claims.csv`
- **Skills & References:** [Scriptwriting Skill](../skills/scriptwriting.md), [Editing Skill](../skills/editing.md), [Infographics Skill](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md), [Palette & Layout](../references/palette-and-layout.md), [Contracts](../references/contracts.md)
- **Outputs:** `story-architecture.md`, `script.md`, `shots.json`, `retention-map.json`, `storyboard-plan.html`
- **Next:** [03 — Voice & Timing](03-voice-and-timing.md)

## Execution Instructions

1. **Discover the Visual & Narrative Spine (`story-architecture.md`):**
   - Identify one recurring physical or human anchor (vessel, spacecraft, fleet, route, facility, engineer, balance sheet) that evolves across Acts 1–3 and returns in an **Act-3 Visual Bookend**.
   - Map the act structure using strict `But... / Therefore...` causal links, an explicit **Open-Loop Ledger** (`OPEN` → `PAYOFF` → `RE-OPEN` every `45–75s`, plus a midpoint re-hook), and—in `cinematic` or `hybrid` mode—**earned silence/archival moments** where testimony, radio, or visuals carry the beat without narration.
2. **Write High-Retention Narration (`script.md`) via `scriptwriting.md`:**
   - Calculate spoken word budget from `brief-ledger.md` using the real duration formula:
     - `target_words = target_minutes × speech_wpm × (1 − unvoiced_ratio)`
     - Example for an `8–12 min` film: at `150–165 WPM` speech rate and `20%–35%` unvoiced breathing space (`analytical`/`hybrid`), target **`950–1,400` spoken words**. For `cinematic` mode (`ColdFusion`/`fern` style with `35%–50%` unvoiced archival/visual breathing room), target **`750–1,150` spoken words**.
   - **Opening Engineering (Match `narrative_mode` & Thumbnail Promise):**
     - `analytical` default: Sentence 1 (`0–5s`, `<= 15` words) states concrete stakes + immediate open loop, paying off the working title/thumbnail.
     - `cinematic` / `scene_contrast` (`ColdFusion`, `Micro-Econ-YT`, `neueconomics`): Choose either a curiosity triad/paradox OR a vivid `15–35s` scene-setter (*Premise → Expectation*) that lands a sharp *Contradiction* turn by `<= 35s`. Zero banned AI fluff (`"Welcome back"`, `"In today's rapidly evolving world"`).
   - **Concrete Facts & Comparisons:** Replace vague quantifiers (*"hundreds of"*, *"large chunks"*) with exact names, dates, and figures from `research/claims.csv` paired with a tangible comparison.
   - **Inline Direction Tags:** Declare per beat/line:
     - `[VISUAL: medium | what must be on screen | why it proves/enhances this line]`
     - `[LOOP: OPEN|PAYOFF|RE-OPEN]` on loop boundaries
     - `[PAUSE: Xs]` for breath/reveal holds
     - `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]` whenever an archival video/radio/testimony clip takes the audio foreground (`narrator pauses`).
   - Run the **15-Point Retention Audit & `>= 90/100` Rubric** before locking `script.md`.
3. **Shot-by-Shot Direction (`shots.json`) via `editing.md` + `/ask`:**
   - Split every narrative beat into **`2–5` complementary shots** (`show / orient / prove / contrast / consequence / tension`).
   - Use **two-speed rhythm**: quick `1.5–4s` montages/compression bursts alternating with **`7–25s` evolving analytical anchors or atmospheric holds** (where internal state or camera evolves every `1.0–3.5s`, or a `cinematic` testimony/silent beat breathes deliberately). Target `6.5–18.0` shots/min depending on `narrative_mode` (`hiddenindustrialgeo` ~`8/min`, `Wendover`/`Micro-Econ-YT` ~`10/min`, `ColdFusion`/`fern` ~`13–14/min`, `CaspianReport` ~`16–19/min`).
   - Do **not** artificially ban consecutive shots of the same `medium` (`broll → broll` montages and `2d → 2d` sequences are natural); instead, vary `shot_size` (`CU | MCU | MS | FS | WS`) or subject focus across cuts.
   - For every Cold Open beat, major turn, or abstract line, invoke **`/ask` (`mode: creative`)** per `editing.md` before locking `shots.json`.
   - Use the **single unified schema** in [Contracts](../references/contracts.md) (populate `shot_id`, `beat_id`, `act`, `role`, `medium`, `shot_size`, `layout_archetype`, `data_shape`, `overlay_alpha`, `audio_mode`, `narration_text`, `visual_intent`, `transition`, `transition_dur_s`, `target_duration_s`).
4. **Generate Pre-Production Plan Board (`storyboard-plan.html`):**
   - Run `python scripts/build_storyboard.py --mode plan` to produce `storyboard-plan.html` (showing every beat, spoken line, archival audio cue, visual intent, medium, and layout archetype **before** spending time sourcing/rendering). Inspect and fix structural gaps now.

## Handoff Gate

Run `python scripts/validate_project.py --phase 2` to confirm `script.md` word count obeys the `target_words` duration formula, every consequential claim maps to `research/claims.csv`, `shots.json` matches [Contracts](../references/contracts.md) with zero consecutive duplicate `layout_archetype` static cards and zero unmotivated `> 6.5s` static holds, `retention-map.json` verifies open-loop closure + midpoint re-hook, and `storyboard-plan.html` exists.
