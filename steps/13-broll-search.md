# Step 13: B-Roll & Archival Search

- **Phase:** Phase 3: Voice & Real Media
- **Subagent Role:** Media Scout
- **Previous:** [Cue-Word & Timestamp Alignment](12-cue-alignment.md)
- **Next:** [Visual Relevance & Frame Inspection](14-frame-inspection.md)

## Inputs
- treatments.md, beat-roles.csv

## Output
- `media/candidates.json`

## Required References
- [media-and-relevance.md](../references/media-and-relevance.md)
- [web-search-and-reach.md](../references/web-search-and-reach.md)

## Execution Instructions
Use egolite browser (and Agent-Reach when platform extraction is required) to search exact subject + action + date/place for **real moving video B-roll** (Wikimedia Commons videos, Internet Archive, NASA/government public domain, Creative Commons / news / industry clips) plus original document captures. Target **30%–60% moving video coverage** across the film—do not settle for 3–4 static `.jpg` photos when real moving footage exists.

## Handoff Gate
Do not pass to the next step until `media/candidates.json` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
