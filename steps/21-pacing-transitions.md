# Step 21: Pacing & Transition Assembly

- **Phase:** Phase 5: Assembly, Audio & Export
- **Subagent Role:** Picture Editor
- **Previous:** [Representative Sequence Prototype](20-prototype-sequence.md)
- **Next:** [Music & Intra-Shot SFX Mixing](22-audio-sfx-mixing.md)

## Inputs
- media/inspected.md, graphics/*, beat-timings.json

## Output
- `edit/cuts.json`

## Required References
- [reference-synthesis.md](../references/reference-synthesis.md)

## Execution Instructions
Apply two-speed anchor-and-breather rhythm: 15-33s steady holds for dense diagrams, rapid bursts for compression, clause-paced cuts, and 0.3-0.5s dissolves across archival clips.

## Handoff Gate
Do not pass to the next step until `edit/cuts.json` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
