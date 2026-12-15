# Phase 2: Story & Shot Architecture

- **Subagent Role:** Documentary Director & Editor
- **Inputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/claims.csv`
- **Skills & References:** [Scriptwriting Skill](../skills/scriptwriting.md), [Editing Skill](../skills/editing.md), [Infographics Skill](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md), [Palette & Layout](../references/palette-and-layout.md)
- **Outputs:** `story-architecture.md`, `script.md`, `shots.json`, `retention-map.json`
- **Next:** [03 — Voice & Timing](03-voice-and-timing.md)

## Execution Instructions

1. **Discover the Visual Spine (`story-architecture.md`):** Identify one recurring physical anchor (vessel, fleet, route, facility, balance sheet, machine) that evolves across Acts 1–3 and returns in an **Act-3 Visual Bookend**. Map the act structure using strict `But... / Therefore...` causal links and an explicit **Open-Loop Ledger** (`OPEN` → `PAYOFF` → `RE-OPEN` every `45–75s`, plus a midpoint re-hook).
2. **Write High-Retention Narration (`script.md`) via `scriptwriting.md`:**
   - Apply the **30 Rules** and **6-Phase Master Scriptwriting Workflow** (`scriptwriting.md`), targeting **`1,200–1,800` spoken words** (`155–165 WPM`) for an `8–12 min` documentary, while reserving **`19%–53%` unvoiced visual/SFX breathing space** (`/REA` range) via `[PAUSE: Xs]` markers before/after key reveals.
   - **First-5s Hook Engineering:** Sentence 1 (`0–5s`, `<= 15` words) MUST state concrete stakes + an immediate open loop naming the subject—zero 10s market/scene-setting intros or banned AI phrases.
   - **Concrete Facts & Comparisons:** Replace every vague quantifier (*"hundreds of"*, *"large chunks"*, *"dozens"*) with exact names, dates, and figures from `research/claims.csv` plus a tangible comparison.
   - **Per-Line Visual Intent Tags:** Every spoken line/beat MUST declare `[VISUAL: medium | what must be on screen | why it proves this line]` and `[LOOP: OPEN|PAYOFF|RE-OPEN]` inline so visuals are never guessed later. (`scripts/tts_align.py` strips `[...]` tags before TTS.)
   - Run the **15-Point Retention Audit & `>= 90/100` Rubric** before locking `script.md`.
3. **Shot-by-Shot Direction (`shots.json`) via `editing.md` + `/ask`:**
   - Split every beat into **`2–5` complementary shots** (`show / prove / explain / orient / contrast / consequence`). Target **`8–15 cuts/min`** overall (`48–90+` shots for a `6–8m` film). Never hold a static `broll`/`still` shot `> 6.5s`.
   - For every Cold Open beat, major turn, or abstract line, invoke **`/ask` (`mode: creative`)** per `editing.md` to scout concrete editing treatments before locking `shots.json`.
   - Choose each shot's visual form per `infographics.md` based on what the information needs—**zero boxed PowerPoint summary slides**, max `<= 6`-word callouts.
   - Schema: `{shot_id, beat_id, act, role, medium ("broll"|"still"|"2d"|"3d"|"doc_capture"), layout_archetype, narration_text, visual_spec, sfx_cues, transition_in, target_duration_s}`.

## Handoff Gate

Verify `script.md` word count matches `brief-ledger.md`, every claim maps to `research/claims.csv`, `shots.json` hits **`8.0–15.0 cuts/min`** with zero static holds `> 6.5s`, zero consecutive duplicate `layout_archetype` cards, and `25%–60%` real `broll`/`still`/`doc_capture` share.
