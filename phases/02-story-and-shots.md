# Phase 2: ColdFusion 6-Stage Story, Script & Shot Architecture

- **Subagent Role:** Documentary Writer & Editorial Director
- **Inputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/claims.csv`
- **Skills & References:** [Scriptwriting](../skills/scriptwriting.md), [Editing](../skills/editing.md), [Infographics](../skills/infographics.md), [Craft Grammar](../references/craft-grammar.md), [Ask Protocol](../references/ask.md), [Contracts](../references/contracts.md)
- **Outputs:** `story-architecture.md`, `script.md`, `shots.json`, `retention-map.json`
- **Next:** [03 — Voice & Timing](03-voice-and-timing.md)

## Execution Instructions

1. **Map ColdFusion's 6-Stage Spine (`story-architecture.md`):**
   - Structure the film across ColdFusion's 6 signature stages:
     1. **Stop-Scroll Hook + Stinger (`0:00–0:20`):** Instant paradox, riddle, or shocking consequence backed by rapid proof cuts → brief channel title/stinger beat.
     2. **Setup & Human Stakes:** Era/origin → light-canvas system blueprint → humanize the key people before trouble hits → ironic complacency right before the crack.
     3. **Escalation & Trigger:** Foreshadowing clue → trigger event → **foreground archival broadcast/news proof** → cascading failure.
     4. **The Turn (Compounding Obstacles):** Tightening chain of impossible constraints where each attempted fix creates a worse crisis.
     5. **Climax & Forensic Payoff:** Razor-thin final test preceded by **silence / waiting crosscut** → relief or collapse → light-canvas root-cause diagram → deeper systemic takeaway.
     6. **Reflective Outro:** Calm takeaway reframing the opening + configurable channel sign-off.
   - Maintain an **Open-Loop Ledger** (`OPEN` → `PAYOFF` → `RE-OPEN`) and mark exact `[ARCHIVAL_CLIP]` windows where the narrator stops speaking so real broadcasts/radio/testimony lead.

2. **Write Narration (`script.md`) via `scriptwriting.md`:**
   - **Word & Breathing-Space Formula:**
     - `target_words = target_minutes × 150 × (1 − 0.40)`
     - Reserve **`35%–48%` unvoiced space** for archival broadcasts, music swells, and silence waits (`~1,080–1,980` spoken words for `12–22 min`; scale proportionally if the brief specifies `5–8 min`, e.g., `~450–720` words).
   - **ColdFusion Voice & Analogies:** Warm, unhurried, grounded storytelling (*"Contrary to popular belief..."*, *"Little did anyone know..."*, *"Unbeknownst to..."*). Translate every abstract technical/financial number from `research/claims.csv` into **exact figures + tactile physical analogies**. Zero vague quantifiers (*"hundreds of"*, *"dozens of"*, *"large chunks"*).
   - **Inline Direction Tags:** Tag every beat with `[VISUAL: visual_register | what must be shown | why]`, `[LOOP: OPEN|PAYOFF|RE-OPEN]`, `[PAUSE: Xs]`, and `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]`.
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
