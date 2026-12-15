# Independent Checks, Research & Craft Learning with `/ask`

Use the installed `ask` skill (`ask` / sibling `ask` directory) as your active collaborator throughout production—not only when stuck, but to **learn real editing/audio/VFX techniques**, **verify facts**, **scout authentic ColdFusion archival clips & sound**, and **review the storyboard/cut with fresh eyes**.

## Dispatch When a Decision Could Change

| Trigger | Mode | What to Request & Verify |
|---|---|---|
| Consequential figure, quote, date, technical mechanism, or causal link | `verify` | Exact primary record, date, locator, units, supporting extract, counterevidence, and uncertainty. Cross-check every claim into `research/claims.csv`. |
| Missing archival video/radio clip, human portrait, `.glb` 3D model, or electronic music/SFX cue | `scout` | Specific item page URL, creator, exact timecode range, frame contents, usable resolution (`>= 720p`), license/fair-use basis, and local inspection (`read_file`). |
| Hook rewrite, tactile analogy, light-canvas blueprint design, waiting crosscut, or match-dissolve idea | `creative` | Ask how ColdFusion would stage the beat without PowerPoint boxes or stock filler: 3–4 concrete treatments with first frame, visual change, reveal line, last frame, and sound design. |
| Broken Playwright DOM strip, TTS alignment mismatch, Three.js GLB lighting, or FFmpeg `xfade` sync bug | `unstick` | Smallest reproduction, root cause, tested fix, and verification check on this system. |

## Fresh-Eyes Editorial Review (Before Locking Phase 6 Storyboard)
When separate agents or `/ask` (`mode: creative`) are available, pass the **Cold Open (`0:00–0:45`), hardest Light Blueprint explanation, and Climax Wait sequence** *without* explaining your intent first. Ask:
1. Where does attention drop or confusion appear first?
2. Which visual fails to prove the spoken line or looks like generic stock/PowerPoint?
3. Does the pacing breathe naturally between crisis bursts and explanation valleys?

## Decide and Repair

1. Log every failure and upstream owner in `qa/decisions.md` (timestamp, file, expected vs observed).
2. Fix upstream at the owning phase rather than hiding defects in `qa/report.md`.
3. If an approach fails twice for the same reason (e.g., `403` website block or missing `.glb` model), switch cleanly to the sanctioned fallback (high-DPI official PDF render, light-canvas `2D` cutaway, or generated `2.5D` plate).
4. Never alter a threshold, invent a URL, or mark `qa/visual_audit.json` green without actually inspecting the rendered frames. If all external search tools are unavailable and no sources were supplied, **stop and report the blocker loudly**.
