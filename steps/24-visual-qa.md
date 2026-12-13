# Step 24: Interactive & Phone-Size Visual QA

- **Phase:** Phase 5: Assembly, Audio & Export
- **Subagent Role:** QA Reviewer
- **Previous:** [Master Sequence Manifest](23-sequence-manifest.md)
- **Next:** [Final MP4 Export & Playback Inspection](25-final-export.md)

## Inputs
- sequence.json, graphics/2d/*.html, graphics/3d/*.html

## Output
- `qa/report.md`

## Required References
- [acceptance.md](../references/acceptance.md)
- [animation-engineering.md](../references/animation-engineering.md)

## Execution Instructions
Verify backward seeking renderAt(t), inspect busiest frames at 1920x1080 and 640x360, and check label collisions, chart units, contrast, and caption clearance.

## Handoff Gate
Do not pass to the next step until `qa/report.md` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
