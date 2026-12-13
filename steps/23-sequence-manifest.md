# Step 23: Master Sequence Manifest

- **Phase:** Phase 5: Assembly, Audio & Export
- **Subagent Role:** Technical Producer
- **Previous:** [Music & Intra-Shot SFX Mixing](22-audio-sfx-mixing.md)
- **Next:** [Interactive & Phone-Size Visual QA](24-visual-qa.md)

## Inputs
- edit/cuts.json, audio/mix.wav, licenses.csv

## Output
- `sequence.json`

## Required References
- [acceptance.md](../references/acceptance.md)

## Execution Instructions
Lock all shot_id, beat_id, source trims, speeds, normalized highlight rectangles, and transitions onto one authoritative master clock with zero overlaps or gaps.

## Handoff Gate
Do not pass to the next step until `sequence.json` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
