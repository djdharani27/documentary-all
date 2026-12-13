# Step 15: Rights & Attribution Logging

- **Phase:** Phase 3: Voice & Real Media
- **Subagent Role:** Rights Clearer
- **Previous:** [Visual Relevance & Frame Inspection](14-frame-inspection.md)
- **Next:** [Gap-Fallback Design](16-gap-fallbacks.md)

## Inputs
- media/inspected.md

## Output
- `licenses.csv`

## Required References
- [media-and-relevance.md](../references/media-and-relevance.md)

## Execution Instructions
Record asset path, original URL, creator, license/permission basis, conditions, and clearance status in licenses.csv. Keep unverified or uncleared items explicitly pending.

## Handoff Gate
Do not pass to the next step until `licenses.csv` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
