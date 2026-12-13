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
Verify backward seeking `renderAt(t)`, inspect busiest frames at `1920x1080` and downscaled `640x360`, and check label collisions, highlight-bar text containment (no overflowing words), chart units, contrast, composition diversity (no repeated slide-deck template), and caption clearance (`>= 56px` headlines, `>= 36px` labels, `>= 42px` captions at 1080p; prefer `.vtt`/`.srt` sidecar captions over burned-in boxes). **Audit pacing & mix:** fail QA if cut density is `< 7 cuts/min`, if any shot holds a bare/static Cream void `> 1.5s`, if moving video B-roll is `< 25%` of shots or reuses the same clip `> 2` times, if music/SFX use raw sine oscillators, or if the music bed chops in and out every few seconds.

## Handoff Gate
Do not pass to the next step until `qa/report.md` is written, verified against `brief-ledger.md` (if created), and any unresolved gaps are explicitly flagged.
