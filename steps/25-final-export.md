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
Render the authoritative MP4 (delivering `.vtt`/`.srt` sidecar subtitles unless burned-in captions are explicitly requested) and **extract and inspect frames from the final encoded MP4** across B-roll, 2D graphics, 3D scenes, and transitions—checking B-roll corners for uncropped watermarks, graphic bottom zones for caption collisions, and continuous A/V playback for sync, missing frames, audio texture/clipping, end credits, and honest completion reporting.

## Handoff Gate
Do not pass to the next step until `export/film.mp4, credits.txt` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
