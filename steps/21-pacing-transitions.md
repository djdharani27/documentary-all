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
Break every 15–25s narrative beat into **2–5 distinct shots** (`Concept-Then-Artifact` alternation: graphic -> moving B-roll -> archival/document -> graphic/consequence). Target **8–14 cuts/min** overall (`3–7s` median shot length, with **6–12 shots in the first 35s**). Use `12–25s` graphic holds *only* when internal elements animate every `1.5–3s` (never hold a static box or blank Cream void). Apply `0.3–0.5s` dissolves across heterogeneous archival/stock clips.

## Handoff Gate
Do not pass to the next step until `edit/cuts.json` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
