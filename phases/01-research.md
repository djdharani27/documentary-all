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
     3. **Primary Timeline & Opposing Views:** `"{topic}" timeline OR postmortem OR filing OR interview` — exact dates, technical failure modes, court/SEC/RBI/government data. For contested business/political topics, run separate searches for **each side** and for the **local/India viewer angle** if relevant.
     4. **Archival Audio & Newspaper Leads:** Historical news broadcasts, mission audio, hearings, press conferences, or famous front-page articles (*Le Monde*, WSJ, NYT) that can anchor the film's emotional beats.
   - **Hard Rule:** If search tools are unavailable AND the user supplied no primary sources, **stop and report the blocker loudly**—never fabricate URLs or invent angles.
   - Write **`ideas.md`** with **`>= 5` distinct Paradox / ColdFusion angles** (*Paradox*, *Hidden Machine*, *Reversal*, *History Rhymes*, *Scale Shock*, *Safeguards Quietly Breaking* / *Disaster-Crisis*), each condensed into **one crisp tension sentence**, `Working Title`, `Hook Paradox`, `Human/Sensory Core`, `What Competitors Missed`, and **full specific URLs** (never bare domain roots). Pick the strongest angle.

2. **Lock `brief-ledger.md` (with Series Bible, Mode, Title/Thumbnail & Asset Checklist):**
   - Selected angle (1 sentence), topic, central question, audience, `script_mode` (`coldfusion` default | `viral_case_study` | `hybrid` — see [Scriptwriting](../skills/scriptwriting.md)), language (`English` default; conversational Indian English / Hinglish / Hindi if requested), requested runtime (`12–22 min` ColdFusion default; `17–23 min` / `3,000–3,800` words if `viral_case_study`; `30–60s` teaser/Short if specified) and aspect (`16:9` default or `9:16`), plus optional `sponsor_slot` (`none` unless supplied).
   - **Series & Visual Bible:** Lock fonts, 3-register color tokens, lower-third/callout style, subtle LUT grade target, and optional channel brand/watermark slot (`watermark_text` — never copy `"ColdFusion TV"` or `"Dagogo"` unless asked).
   - **Title & Thumbnail Lock (+ A/B Alt):** Pick 1 primary ColdFusion title + 1 alt A/B title, and 1 high-contrast thumbnail visual concept (`<= 4` words, dramatic face/object contrast) so the opening pays off the click immediately.
   - **Audio Profile:** Warm calm grounded baritone (`warm_reflective`) + melodic electronic/chillstep multi-cue score (`~100 BPM`, never flat ambient drone wallpaper) + foreground `archival_lead` audio clips + layered risers/impacts/foley.
   - **Pre-Production Asset Checklist:** List required archival clips, AI video/plate shots, primary documents, `.glb` models, music stems, and SFX categories before moving forward.
   - **Approval Gate:** `storyboard_approved: false` (must become `true` from user at Phase 6 before Phase 7).

3. **Primary-Source & Arithmetic Verification via `/ask` (`mode: verify`):**
   - Dispatch `/ask` to build the **number sheet** (`research/claims.csv`): verify exact dates, figures, causal mechanisms, short quotes (`<= 20` words), opposing arguments, and competing explanations against primary records (filings, accident boards, RBI/court docs, academic studies).
   - **Check Every Sum Yourself:** Verify all worked ratios/conversions manually (e.g., `₹100 → ₹200 → ₹660`, `"9× more than it earns"`, `"~$X (₹Y lakh crore)"`). Mark unconfirmed items honestly as `gap` / `[VERIFY]` or omit them—never present contested allegations as settled fact.

4. **Write Structured Evidence Files:**
   - `research/sources.csv`: `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (**full specific item URLs only**—zero bare domain roots).
   - `research/claims.csv`: `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`verified | disputed | gap`).
   - `research/findings.md`: Central question, chronology, key human figures, sensory/emotional turning points, **2–4 tactile everyday analogies** (e.g. comparing hull thickness to *"layers of Reynolds Wrap"*), spoken archival audio leads, and exact numbers.

## Handoff Gate

Confirm `ideas.md` (>= 5 angles with specific URLs), `brief-ledger.md` (with ColdFusion title/thumbnail lock and `storyboard_approved: false`), `research/sources.csv` (zero bare domain roots), `research/claims.csv`, and `research/findings.md` all exist and every consequential figure links to a valid `source_id`.
