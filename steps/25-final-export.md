# Step 25: Final MP4 Export & Playback Inspection

- **Phase:** Phase 5: Assembly, Audio & Export
- **Subagent Role:** Release Engineer
- **Previous:** [Interactive & Phone-Size Visual QA](24-visual-qa.md)
- **Next:** End of pipeline (Delivered MP4)

## Inputs
- sequence.json, audio/mix.wav

## Output
- `export/film.mp4, credits.txt`

## Required References
- [acceptance.md](../references/acceptance.md)

## Execution Instructions
Render the authoritative MP4 and inspect continuous playback end-to-end for A/V sync, missing frames, audio clipping, end credits, and honest completion reporting.

## Handoff Gate
Do not pass to the next step until `export/film.mp4, credits.txt` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
