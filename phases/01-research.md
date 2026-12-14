# Phase 1: Evidence & Claims

- **Subagent Role:** Investigative Researcher
- **Inputs:** User prompt / brief, any supplied sources
- **Outputs:** `brief-ledger.md`, `research/findings.md`, `research/sources.csv`, `research/claims.csv`
- **Next:** [02 — Story & Shots](02-story-and-shots.md)

## Execution Instructions

1. **Lock `brief-ledger.md`:** Record target topic, central causal question, audience, requested duration (`8–12 min` default unless user specifies otherwise), caption mode (`.vtt` sidecar default; burned only if requested), audio profile, and hard constraints.
2. **Primary-Source Research via `/ask` (`mode: verify`):** Dispatch `/ask` subagents using `ego-browser` (`ego-lite`) + `Agent-Reach` to follow secondary reporting back to primary filings, court orders, official datasets, and dated transcripts. Record unresolved gaps honestly rather than guessing.
3. **Write Structured Evidence Files:**
   - `research/sources.csv`: `source_id,title,url,publisher,published_date,retrieved_date,source_type,reliability,notes`
   - `research/claims.csv`: `claim_id,claim_text,date_scope,units,source_id,locator,status,visual_lead` (`status`: `verified | disputed | gap`)
   - `research/findings.md`: Central question, chronology, causal mechanisms, competing explanations, and concrete visual leads (real places, objects, filings, numbers).

## Handoff Gate

Confirm `brief-ledger.md`, `research/sources.csv`, `research/claims.csv`, and `research/findings.md` all exist, every consequential claim in `claims.csv` links to a valid `source_id` in `sources.csv`, and any missing/disputed data is explicitly marked `gap` or `disputed`.
