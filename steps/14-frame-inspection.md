# Step 14: Visual Relevance & Frame Inspection

- **Phase:** Phase 3: Voice & Real Media
- **Subagent Role:** Media Inspector
- **Previous:** [B-Roll & Archival Search](13-broll-search.md)
- **Next:** [Rights & Attribution Logging](15-rights-logging.md)

## Inputs
- media/candidates.json

## Output
- `media/inspected.md`

## Required References
- [media-and-relevance.md](../references/media-and-relevance.md)

## Execution Instructions
Inspect start, middle, and end frames of every candidate clip to verify exact subject/model, era, geography, usable duration, literal action match, and absence of watermarks or baked-in clutter. If a corner watermark/logo requires cropping, test the exact crop factor and inspect the **cropped** frame—do not assume `1.08x` removes a corner mark. Also note whether clean ambient B-roll audio can be retained.

## Handoff Gate
Do not pass to the next step until `media/inspected.md` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
