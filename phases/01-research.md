# Phase 1: Evidence, Style Profile & Claims

- **Subagent Role:** Investigative Researcher
- **Inputs:** User prompt / brief, any supplied sources
- **References:** [Palette & Layout](../references/palette-and-layout.md), [Craft Grammar](../references/craft-grammar.md)
- **Outputs:** `ideas.md`, `brief-ledger.md`, `research/findings.md`, `research/sources.csv`, `research/claims.csv`
- **Next:** [02 — Story & Shots](02-story-and-shots.md)

## Execution Instructions

1. **Angle & Idea Scouting (`ideas.md`) — Mandatory Search Gate:**
   - Run concrete searches (via `search_web`, `agent-reach`, or `ego-browser` per [Ask Protocol](../references/ask.md)) across **all 4 query patterns** before picking an angle:
     1. **Top Videos & Hooks:** `"{topic}" site:youtube.com` / YouTube search for top-performing videos on this topic; log their titles, hook premises, and structural gaps.
     2. **Audience Pain Points:** `"{topic}" site:reddit.com` and top YouTube comment themes — what viewers are confused by, angry about, or arguing over.
     3. **Last-30-Days News:** `"{topic}" news {current_month} {current_year}` — latest filings, rulings, suspensions, or reversals.
     4. **What Competitors Missed:** Primary filings, court orders, regulator notices, and unit-economics data skipped by surface-level explainers.
   - **Hard Rule:** If search tools are unavailable or return zero results, **stop and report the blocker loudly** — NEVER silently invent angles or fabricate URLs.
   - Write **`ideas.md`** with **at least 5 distinct angles**, each containing: `Angle Title`, `Hook Premise (Stakes + Open Loop)`, `Viewer Pain Point`, `What Competitors Missed`, and **full specific source URLs** (never bare domain roots like `https://example.com`). Select the strongest angle and record why.
2. **Lock `brief-ledger.md`:** Record:
   - Selected angle from `ideas.md`, topic, central causal question, audience, requested duration (`8–12 min` default unless overridden).
   - **Style Profile** (chosen from [Palette & Layout](../references/palette-and-layout.md) based on topic: *Clean Editorial & Forensic 3D*, *Dark Analytical*, *Archival & Industrial*, or *Warm Editorial*).
   - **Audio Profile:** Music strategy (*Dynamic Multi-Cue Bed* vs. *Sparse Cues + Dry Stretches*) and voice reference (`C:\Users\gearz\OneDrive\Desktop\video\narrator_9s.mp3` for Colab `f5-tts` unless user specifies another sample).
   - Caption mode (`.vtt` sidecar default; burned only if requested).
3. **Primary-Source Research via `/ask` (`mode: verify`):** Dispatch `/ask` subagents to follow secondary reporting back to primary filings, court orders, official datasets, and dated transcripts. Record unresolved gaps honestly rather than guessing.
4. **Write Structured Evidence Files:**
   - `research/sources.csv`: `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes` (every `url` MUST be a full specific page/filing URL, never a bare homepage)
   - `research/claims.csv`: `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`status`: `verified | disputed | gap`)
   - `research/findings.md`: Central question, chronology, causal mechanisms, competing explanations, and concrete visual leads (named entities, planes/ships/places, filings, numbers).

## Handoff Gate

Confirm `ideas.md` (>= 5 distinct angles with specific source URLs), `brief-ledger.md` (with Style Profile, Audio Profile, and Voice Ref), `research/sources.csv` (zero bare domain roots), `research/claims.csv`, and `research/findings.md` all exist, every consequential claim links to a valid `source_id`, and gaps are marked `gap` or `disputed`.
