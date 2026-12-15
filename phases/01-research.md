# Phase 1: ColdFusion Angle, Title/Thumbnail Lock & Evidence

- **Subagent Role:** Investigative Researcher & Story Scout
- **Inputs:** User prompt / brief, any supplied sources
- **References:** [Craft Grammar](../references/craft-grammar.md), [Palette & Layout](../references/palette-and-layout.md), [Ask Protocol](../references/ask.md), [Contracts](../references/contracts.md)
- **Outputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/sources.csv`, `research/claims.csv`
- **Next:** [02 — Story & Shots](02-story-and-shots.md)

## Execution Instructions

1. **Angle & Hook Scouting (`ideas.md`) — Mandatory Search Gate:**
   - Run real searches (`search_web`, `agent-reach`, or `/ask`) across ColdFusion's discovery patterns before picking an angle:
     1. **Existing Coverage & Gaps:** `"{topic}" site:youtube.com` — what surface videos already cover and what deeper systemic root cause or human story they missed.
     2. **Audience Curiosity & Debate:** `"{topic}" site:reddit.com` / discussion threads — what viewers misunderstand, find shocking, or argue over.
     3. **Primary Timeline & Turning Points:** `"{topic}" timeline OR postmortem OR filing OR interview` — exact dates, technical failure modes, court/SEC/accident reports.
     4. **Archival Audio & Newspaper Leads:** Historical news broadcasts, mission audio, hearings, press conferences, or famous front-page articles (*Le Monde*, WSJ, NYT) that can anchor the film's emotional beats.
   - **Hard Rule:** If search tools are unavailable AND the user supplied no primary sources, **stop and report the blocker loudly**—never fabricate URLs or invent angles.
   - Write **`ideas.md`** with **`>= 5` distinct ColdFusion angles** (*Disaster / Crisis*, *Hidden Depth*, *Human Agency / Shock Feat*, *Systemic Collapse*, *Forgotten Origin*), each with `Angle Title`, `ColdFusion Working Title`, `Hook Paradox`, `Human/Sensory Core`, `What Competitors Missed`, and **full specific URLs** (never bare domain roots). Pick the strongest angle.

2. **Lock `brief-ledger.md` (with Title, Thumbnail & Brand Config):**
   - Selected angle, topic, central question, audience, requested runtime (`12–22 min` ColdFusion default unless the user specifies a shorter/longer runtime).
   - **Title & Thumbnail Lock:** Pick 1 ColdFusion-style title (*"The X Disaster is Deeper Than You Think"*, *"Why X is in Serious Crisis"*, *"How a X Year Old..."*, *"Inside the Collapse of..."*) + 1 high-contrast thumbnail visual concept (`<= 4` words, dramatic face/object contrast) so the opening pays off the click immediately.
   - **Visual Identity:** ColdFusion **Dual-Polarity** (Light-first paper/white technical blueprints + warm archival newsprint + dark spatial/chapter cards).
   - **Audio Profile:** Warm calm grounded baritone (`warm_reflective`) + atmospheric electronic/chillstep multi-cue score (`~100 BPM`) + foreground `archival_lead` audio clips + micro-SFX.
   - **Brand Slot:** Optional channel name / watermark / sign-off name from brief (default clean/customizable—never copy `"ColdFusion TV"` or `"Dagogo"` unless asked).
   - **Approval Gate:** `storyboard_approved: false` (must become `true` from user at Phase 6 before Phase 7).

3. **Primary-Source Verification via `/ask` (`mode: verify`):**
   - Dispatch `/ask` to verify dates, figures, causal mechanisms, quotes, and competing explanations against primary records (filings, accident boards, transcripts, official datasets). Mark unverified items honestly as `gap` or `disputed`.

4. **Write Structured Evidence Files:**
   - `research/sources.csv`: `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (**full specific item URLs only**—zero bare domain roots).
   - `research/claims.csv`: `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`verified | disputed | gap`).
   - `research/findings.md`: Central question, chronology, key human figures, sensory/emotional turning points, **2–4 tactile everyday analogies** (e.g. comparing hull thickness to *"layers of Reynolds Wrap"*), spoken archival audio leads, and exact numbers.

## Handoff Gate

Confirm `ideas.md` (>= 5 angles with specific URLs), `brief-ledger.md` (with ColdFusion title/thumbnail lock and `storyboard_approved: false`), `research/sources.csv` (zero bare domain roots), `research/claims.csv`, and `research/findings.md` all exist and every consequential figure links to a valid `source_id`.
