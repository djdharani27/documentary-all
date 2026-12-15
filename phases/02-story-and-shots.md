# Phase 2: ColdFusion 6-Stage Story, Script & Shot Architecture

- **Subagent Role:** Documentary Writer & Editorial Director
- **Inputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/claims.csv`
- **Skills & References:** [Scriptwriting](../skills/scriptwriting.md), [Editing](../skills/editing.md), [Infographics](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md), [Ask Protocol](../references/ask.md), [Contracts](../references/contracts.md)
- **Outputs:** `story-architecture.md`, `script.md`, `shots.json`, `retention-map.json`
- **Next:** [03 — Voice & Timing](03-voice-and-timing.md)

## Execution Instructions

1. **Map Story Spine & Retention Arc (`story-architecture.md`):**
   - Choose the arc matched to `script_mode` in `brief-ledger.md` (`coldfusion` default, or `viral_case_study` case-study playbook):
     1. **Stop-Scroll Hook + Stinger / Stakes (`0:00–0:20` / `0:30`):** Instant dated event + hard numbers (`<= 30s`), paradox/reversal/size-shock/flashback/cold-open alarm backed by rapid proof cuts → optional **"Question Stack"** (`3–5` rising questions ending on personal/national stakes) + stinger beat (or optional `[SPONSOR]` slot only if requested).
     2. **Mental-Model Primer + Setup:** Install one intuitive **everyday analogy + tiny worked round-number example** (testable by a smart 16-year-old) → light-canvas system blueprint → humanize real people/ordinary character scenario before trouble hits.
     3. **Escalation & Trigger:** Named mechanism (`"three-part trap"` / numbered stages) + "Why" Ladder down to root incentives → foreground archival broadcast/news proof → cascading failure (**max `120` spoken words without a number, question, or turn**; new open loop/twist every `<= 250` words).
     4. **The Turn (Compounding Obstacles):** Tightening chain of impossible constraints where each fix creates a worse crisis.
     5. **Climax, Counter-View & Forensic Payoff:** Razor-thin final test preceded by **silence / waiting crosscut** → dedicated **Devil's Advocate Counter-View** (strongest opposing argument with verified sources) → light-canvas root-cause diagram + `"what it means for you"` impact/opportunity lens.
     6. **Reflective Outro / Verdict:** Pay off every open loop, leave contested questions fairly to the viewer (`"you decide"`), add one comment-prompt question, and close calmly.
   - Maintain an **Open-Loop Ledger** (`OPEN` → `PAYOFF` → `RE-OPEN`) and mark exact `[ARCHIVAL_CLIP]` windows where the narrator stops speaking so real broadcasts/radio/testimony lead.

2. **Write Narration (`script.md`) via `scriptwriting.md`:**
   - **Word & Breathing-Space Formula:**
     - If `script_mode: coldfusion` (default): `target_words = target_minutes × 150 × (1 − 0.40)` (~`90` spoken WPM, reserving **`35%–48%` unvoiced space** for archival broadcasts, music swells, and silence waits; e.g., `1,080–1,980` words for `12–22 min`).
     - If `script_mode: viral_case_study`: scale for high-tempo spoken case study (`2,500–3,800` words for `17–23 min`; shorter `12–15 word` spoken sentences, explicit `"Do you realize"` scale comparisons, and named sources inline in speech) while still honoring `[ARCHIVAL_CLIP]` pauses.
   - **Verified Numbers, Arithmetic & Fairness:** Check every worked sum against `research/claims.csv`. Zero vague quantifiers, zero `[VERIFY]` items left in final locked speech (omit or verify first), zero fabricated quotes (`<= 20` words verbatim with `[ARCHIVAL_CLIP]`), and fair attribution of contested claims (`"critics say"`, `"the company denies"`).
   - **Inline Direction Tags:** Tag every beat with `[VISUAL: visual_register | what must be shown | why]` / `[GRAPHIC: ...]`, `[LOOP: OPEN|PAYOFF|RE-OPEN]`, `[PAUSE: Xs]`, and `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]`.
   - Run the **15-Point Retention Audit & `>= 90/100` Rubric** before locking `script.md`.

3. **Learn & Scout Creative Editing Treatments via `/ask` (`mode: creative`):**
   - Before locking `shots.json`, use `/ask` (`mode: creative`) on the Hook, hardest technical explanation, Escalation turn, and Climax wait sequence to brainstorm distinct ColdFusion visual treatments (e.g., light-canvas cutaway transitions, prop-to-3D match-dissolves, waiting crosscuts, newsprint reveals)—never fall back on generic stock or identical boxed text slides.

4. **Build Two-Speed Shot Plan (`shots.json`) with Full Per-Shot Motion, VFX & Audio Plan:**
   - **Two-Speed Rhythm:** Target **`12–15` shots/min** overall (`15–19/min` in hooks/crisis bursts; `8–11/min` in explanation/emotional valleys). Break any `> 4.5s` graphic/blueprint explanation into **internal camera shifts** (wide system → close-up punch-in) or visual changes every **`1.0–2.0s`**.
   - **Light-First Alternation:** Balance dark spatial/chapter shots with bright daylight archival footage, warm newsprint scans, and light-canvas technical diagrams so the film never turns into a monotonous dark screen.
   - **Word-Synced On-Screen Text Plan:** Tag `emphasis_words` and `hook_text` (`0–3s` bold hook visual callout) in `shots.json` so animated underlines, circles, arrows, and counters fire on the exact millisecond from `timings.json`.
   - **Per-Shot Motion, VFX & Audio Plan:** Populate `camera_move`, `motion_beats`, `vfx_stack` (grain, bloom, particles, light_leak, micro_shake, speed_ramp, highlight_sweep), and `audio_plan` (J/L-cut lead/trail, riser, impact, ambient bed) in `shots.json` per [Contracts](../references/contracts.md).

## Handoff Gate

Verify `script.md` obeys the `target_words` formula with zero vague quantifiers, every number matches `research/claims.csv` verbatim, `shots.json` hits ColdFusion's two-speed pacing + light-first alternation, and `retention-map.json` closes every open loop.
