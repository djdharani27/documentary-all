# Step 22: Music & Intra-Shot SFX Mixing

- **Phase:** Phase 5: Assembly, Audio & Export
- **Subagent Role:** Sound Designer
- **Previous:** [Pacing & Transition Assembly](21-pacing-transitions.md)
- **Next:** [Master Sequence Manifest](23-sequence-manifest.md)

## Inputs
- audio/narration.wav, edit/cuts.json

## Output
- `audio/mix.wav`

## Required References
- [reference-synthesis.md](../references/reference-synthesis.md)
- [acceptance.md](../references/acceptance.md)

## Execution Instructions
Source **real CC0/CC-BY royalty-free music & foley SFX** via `egolite` (e.g., Wikimedia Commons, Freesound, Incompetech, Pixabay Audio) and log them in `licenses.csv`. Layer a **continuous** textured music bed (or deliberate `Wendover`-style silent analytical stretches) smoothly sidechain-ducked `-18 to -24 dB` under voice (`loudnorm=I=-14:TP=-1.5:LRA=11`, `1.0–1.5s` act fades—**never** raw `math.sin` oscillator chords). Place varied **foley SFX** (`paper_rustle`, `shutter`, `soft_pop`, `whoosh`, `sub_hit`) strictly on visible intra-shot reveals (never a uniform sine-sweep beep), and **preserve real-world environmental/archival audio pockets** (`-24 to -18 dB`) from B-roll instead of stripping `-an` on every clip.

## Handoff Gate
Do not pass to the next step until `audio/mix.wav` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
