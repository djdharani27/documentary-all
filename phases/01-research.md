# Phase 1: Evidence, Style Profile, Packaging Concept & Claims

- **Subagent Role:** Investigative Researcher
- **Inputs:** User prompt / brief, any supplied sources
- **References:** [Palette & Layout](../references/palette-and-layout.md), [Craft Grammar](../references/craft-grammar.md), [Contracts](../references/contracts.md)
- **Outputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/sources.csv`, `research/claims.csv`
- **Next:** [02 — Story & Shots](02-story-and-shots.md)

## Execution Instructions

1. **Angle & Idea Scouting (`ideas.md`) — Adaptive Search Gate:**
   - Run concrete searches (via `search_web`, `agent-reach`, or `ego-browser` per [Ask Protocol](../references/ask.md)) across applicable query patterns before picking an angle:
     1. **Top Videos & Hooks:** `"{topic}" site:youtube.com` / YouTube search for top-performing videos on this topic; log titles, hook premises, and structural gaps.
     2. **Audience Pain Points:** `"{topic}" site:reddit.com` or YouTube discussion themes — what viewers are confused by, skeptical of, or arguing over (skip if historical/niche with no forum presence, and log why).
     3. **Recent Developments:** `"{topic}" news {current_year}` (or historical archive search if evergreen/historical) — latest filings, rulings, reversals, or primary retrospectives.
     4. **What Competitors Missed:** Primary filings, court orders, regulator notices, technical postmortems, oral histories, and unit-economics data skipped by surface explainers.
   - **Hard Rule:** If ALL search tools are unavailable AND the user supplied no primary sources, **stop and report the blocker loudly** — NEVER silently invent angles or fabricate URLs.
   - Write **`ideas.md`** with **at least 5 distinct angles**, each containing: `Angle Title`, `Hook Premise (Stakes + Open Loop)`, `Viewer Pain Point`, `What Competitors Missed`, and **full specific source URLs** (never bare domain roots like `https://example.com`). Select the strongest angle and record why.
2. **Lock `brief-ledger.md` (with Early Title & Thumbnail Concept):** Record:
   - Selected angle from `ideas.md`, topic, central causal question, audience, requested duration (`8–12 min` default unless overridden).
   - **Narrative Mode** (chosen to match topic & brief):
     - `analytical` (`Wendover`, `Micro-Econ-YT`, `hiddenindustrialgeo`, `CaspianReport`): crisp puzzle/system explanation, dry analytical stretches, data/map driven.
     - `cinematic` (`ColdFusion`, `fern`, `neueconomics`): human-stakes storytelling, sensory scenes, foreground archival audio/testimony, atmospheric score, and dramatic chapter turns.
     - `hybrid`: analytical core framed inside a concrete human/physical narrative spine.
   - **Style Profile** (chosen from [Palette & Layout](../references/palette-and-layout.md): *Clean Editorial & Forensic 3D*, *Dark Analytical*, *Archival & Industrial*, or *Warm Editorial*).
   - **Audio Profile:**
     - Music strategy: *Dynamic Multi-Cue Bed*, *Cinematic Score + Diegetic Drops*, or *Sparse Cues + Dry Stretches*.
     - Voice profile (`warm_reflective` / `crisp_analytical` / `measured_forensic`) and optional cloning reference path (`assets/voice_ref.wav` or brief-supplied file — never hardcode a user-specific absolute path).
   - **Early Packaging Lock:** Draft 1 working title + 1 thumbnail visual concept (`<= 4` words) so Phase 2's Cold Open pays off the click immediately.
   - Caption mode (`.vtt` sidecar default; burned only if requested).
3. **Primary-Source Research via `/ask` (`mode: verify`):** Dispatch `/ask` subagents to trace secondary reporting back to primary filings, court orders, mission transcripts, official datasets, and dated interviews. Record unresolved gaps honestly rather than guessing.
4. **Write Structured Evidence Files:**
   - `research/sources.csv`: `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (full specific URLs only; zero bare homepages).
   - `research/claims.csv`: `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`status`: `verified | disputed | gap`).
   - `research/findings.md`: Central question, chronology, causal mechanisms, human/sensory turning points, competing explanations, and concrete visual & archival audio leads (named people, recordings, ships/aircraft/places, filings, numbers).

## Handoff Gate

Run `python scripts/validate_project.py --phase 1` (or verify manually against [Contracts](../references/contracts.md)) to confirm `ideas.md` (>= 5 distinct angles with specific URLs), `brief-ledger.md` (with Narrative Mode, Style Profile, Audio Profile, and early Title/Thumbnail lock), `research/sources.csv`, `research/claims.csv`, and `research/findings.md` all pass, with every consequential claim linked to a valid `source_id`.
