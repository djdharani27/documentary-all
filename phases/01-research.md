# Phase 1: Evidence, Style Profile & Claims

- **Subagent Role:** Investigative Researcher
- **Inputs:** User prompt / brief, any supplied sources
- **References:** [Palette & Layout](../references/palette-and-layout.md), [Craft Grammar](../references/craft-grammar.md)
- **Outputs:** `brief-ledger.md`, `research/findings.md`, `research/sources.csv`, `research/claims.csv`
- **Next:** [02 — Story & Shots](02-story-and-shots.md)

## Execution Instructions

1. **Lock `brief-ledger.md`:** Record:
   - Topic, central causal question, audience, requested duration (`8–12 min` default unless overridden).
   - **Style Profile** (chosen from [Palette & Layout](../references/palette-and-layout.md) based on topic: *Clean Editorial & Forensic 3D*, *Dark Analytical*, *Archival & Industrial*, or *Warm Editorial*).
   - **Audio Profile:** Music strategy (*Dynamic Multi-Cue Bed* vs. *Sparse Cues + Dry Stretches*) and voice reference (`C:\Users\gearz\OneDrive\Desktop\video\narrator_9s.mp3` for Colab `f5-tts` unless user specifies another sample).
   - Caption mode (`.vtt` sidecar default; burned only if requested).
2. **Primary-Source Research via `/ask` (`mode: verify`):** Dispatch `/ask` subagents to follow secondary reporting back to primary filings, court orders, official datasets, and dated transcripts. Record unresolved gaps honestly rather than guessing.
3. **Write Structured Evidence Files:**
   - `research/sources.csv`: `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes`
   - `research/claims.csv`: `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`status`: `verified | disputed | gap`)
   - `research/findings.md`: Central question, chronology, causal mechanisms, competing explanations, and concrete visual leads (named entities, planes/ships/places, filings, numbers).

## Handoff Gate

Confirm `brief-ledger.md` (with Style Profile, Audio Profile, and Voice Ref), `research/sources.csv`, `research/claims.csv`, and `research/findings.md` all exist, every consequential claim links to a valid `source_id`, and gaps are marked `gap` or `disputed`.
