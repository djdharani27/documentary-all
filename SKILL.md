---
name: ytall
description: Use when producing an end-to-end YouTube documentary (research, script, voiceover, B-roll, 2D/3D graphics, pre-render storyboard, audio mix, and MP4 export) or running any single documentary production stage.
---

# YouTube Documentary Production (`ytall`)

Produce creative, evidence-led documentaries combining **script-matched B-roll**, **authentic primary-source captures**, and **bespoke 2D/3D motion graphics** modeled on the craft of 7 top documentary channels (`@hiddenindustrialgeo`, `@neueconomics`, `@Micro-Econ-YT`, `@fern-tv`, `@CaspianReport`, `@ColdFusion`, `@Wendoverproductions`).

## Core Operating Rules

- **Preserve user intent:** Keep the user's concepts, scope, and tone intact before adding editorial structure. Never force topic-specific templates—adapt every visual metaphor to the subject itself.
- **External brain when stuck (`/ask`):** Whenever research hits a dead end, B-roll scouting stalls, or visual ideas for narration feel repetitive, invoke the **`ask`** skill (`ego-browser` / `ego-lite` + `Agent-Reach`) with a fresh context instead of inventing generic filler. If `ego-browser` is missing, prompt the user to run `npx skills add citrolabs/ego-lite`.
- **Stage isolation (anti-rush):** Execute through the **7 phase-gated stages** below. When delegating a stage to a subagent, pass **only that phase file**, its listed references, and the upstream artifact paths—keep later phases out of the subagent's context until the current handoff gate passes.
- **Honesty & visual proof:** Separate verified observations, interpretations, and gaps. Never fabricate documents, quotes, clearances, or QA passes.

## Disclosed Reference Map

Read only the reference needed for the active phase:

| Need | File |
|---|---|
| 7-channel pacing, hooks, transitions, audio & craft patterns | [Craft Grammar](references/craft-grammar.md) |
| Fixed 60/30/10 palette, canvas textures, type scale & 8 layouts | [Palette & Layout](references/palette-and-layout.md) |
| `edge-tts` + `faster_whisper`, `window.renderAt(t)`, Three.js, FFmpeg & QA | [Engineering & QA](references/engineering-and-qa.md) |

## 7-Stage Production Pipeline

| Stage | Phase Guide | Primary Deliverable & Gate |
|---|---|---|
| **1. Evidence & Claims** | [01 — Research](phases/01-research.md) | `brief-ledger.md`, `research/{findings.md,claims.csv,sources.csv}` |
| **2. Story & Shot Architecture** | [02 — Story & Shots](phases/02-story-and-shots.md) | `story-architecture.md`, `script.md`, `shots.json` (`8–12 min` default) |
| **3. Voice & Pause Alignment** | [03 — Voice & Timing](phases/03-voice-and-timing.md) | `voice/{narration.wav,narration.vtt,timings.json}` |
| **4. Media & Primary Captures** | [04 — Media & Proof](phases/04-media-and-proof.md) | Inspected cropped B-roll strips, real doc PNGs, `media/licenses.csv` |
| **5. Bespoke 2D & 3D Scenes** | [05 — Graphics & 3D](phases/05-graphics-and-3d.md) | Deterministic `graphics/{2d,3d}/*.html` (`window.renderAt(t)`) |
| **6. Pre-Render Storyboard Gate** | [06 — Storyboard Gate](phases/06-storyboard.md) | Complete `storyboard.html` + `storyboard.jpg` reviewed **before** final render |
| **7. Mix, Render & MP4 QA** | [07 — Mix, Render & QA](phases/07-mix-and-render.md) | `audio/master_mix.wav`, `final.mp4`, `qa/report.md` from encoded MP4 frames |
