# Step 12: Cue-Word & Timestamp Alignment

- **Phase:** Phase 3: Voice & Real Media
- **Subagent Role:** Timing Aligner
- **Previous:** [Voiceover Production](11-voiceover-production.md)
- **Next:** [B-Roll & Archival Search](13-broll-search.md)

## Inputs
- audio/narration.wav, script.md

## Output
- `beat-timings.json`

## Required References
- [reference-synthesis.md](../references/reference-synthesis.md)
- [animation-engineering.md](../references/animation-engineering.md)

## Execution Instructions
Align beat boundaries and intra-shot graphic reveal cues to actual spoken word timestamps and breath pauses, overriding initial reading-rate estimates.

## Handoff Gate
Do not pass to the next step until `beat-timings.json` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
