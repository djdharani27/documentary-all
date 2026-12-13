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
Break every 15–25s narrative beat into **2–5 distinct shots** (`Concept-Then-Artifact` alternation: graphic -> moving B-roll -> archival/document -> graphic/consequence). Target **8–14 cuts/min** overall (`3–7s` median shot length, with **6–12 shots in the first 35s** and **`0.5–1.8s` archival/B-roll compression bursts** at escalation points). Use `12–25s` graphic holds *only* when internal elements animate every `0.8–1.8s`. Apply **FFmpeg `xfade` `0.3–0.5s` cross-dissolves** across heterogeneous archival/stock clips, **`0.25–0.5s` audio J/L-cuts** into major act turns, and **visual match-cut bridges** where shape/direction connects real footage to diagrams.

## Handoff Gate
Do not pass to the next step until `edit/cuts.json` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
