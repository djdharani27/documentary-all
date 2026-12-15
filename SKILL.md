---
name: ytall
description: Use when producing an end-to-end YouTube documentary (research, script, voiceover, B-roll, 2D/3D graphics, pre-render storyboard, audio mix, and MP4 export) or running any single documentary production stage.
---

# YouTube Documentary Production (`ytall`)

Produce high-retention, evidence-led documentaries combining **topic-specific B-roll & archival stills**, **chrome-stripped primary-source captures**, **bespoke 2D/3D motion graphics**, and **high-density foley/music design** modeled on 7 top documentary channels (`@hiddenindustrialgeo`, `@neueconomics`, `@Micro-Econ-YT`, `@fern-tv`, `@CaspianReport`, `@ColdFusion`, `@Wendoverproductions`).

## Core Operating Rules

- **Topic-Adaptive Style (No Fixed Template):** Select the visual profile, palette, pacing tier, and music architecture in Phase 1 to fit the subject itself—never force every film into one rigid color scheme or PowerPoint slide layout.
- **External Brain When Stuck (`/ask`):** Whenever research hits a dead end, B-roll/3D asset scouting stalls, or a shot lacks a crisp visual metaphor, invoke **`ask`** (`ego-browser` / `ego-lite` + `Agent-Reach`) instead of inventing generic filler.
- **Stage Isolation (Anti-Rush):** Execute through the **7 phase-gated stages** below. Pass only the active phase file, its specialist skill(s), and upstream artifacts to each subagent.
- **Honesty & Visual Proof:** Separate verified observations, interpretations, and gaps. Never fabricate documents, quotes, clearances, or QA passes.

## Specialist Craft Skills & References

| Specialist / Reference | Purpose | File |
|---|---|---|
| **Scriptwriting Skill** | 30-rule high-retention curiosity & hook engineering (`>= 90/100` rubric) | [Scriptwriting Skill](skills/scriptwriting.md) |
| **Editing Skill** | Shot-by-shot `/ask` scouting, `8–15 cuts/min` pacing, J/L-cuts & transitions | [Editing Skill](skills/editing.md) |
| **Audio Skill** | Colab `f5-tts` voice cloning, tone-matched music beds, `6–13 SFX/min` | [Audio Skill](skills/audio.md) |
| **VFX Skill** | Chrome-stripped doc captures, highlight sweeps, B-roll grading & prop bridges | [VFX Skill](skills/vfx.md) |
| **Motion & 3D Skill** | GSAP/Three.js `renderAt(t)`, Sculta & web `.glb` 3D models, camera choreography | [Motion & 3D Skill](skills/motion.md) |
| **Infographics Skill** | Anti-PowerPoint 1-idea-per-cut grammar, `<= 6`-word callouts, `640×360` clarity | [Infographics Skill](skills/infographics.md) |
| **Craft Grammar** | 7-channel pacing benchmarks, cold opens, transitions & audio norms | [Craft Grammar](references/craft-grammar.md) |
| **Palette & Layout** | 4 topic-adaptive style profiles, semantic surfaces & 6 card-free archetypes | [Palette & Layout](references/palette-and-layout.md) |
| **Engineering & QA** | Colab `f5-tts`, Sculta/3D, Playwright, FFmpeg & hard-fail MP4 QA gates | [Engineering & QA](references/engineering-and-qa.md) |

## 7-Stage Production Pipeline

| Stage | Phase Guide | Primary Deliverable & Gate |
|---|---|---|
| **1. Evidence & Claims** | [01 — Research](phases/01-research.md) | `brief-ledger.md` (style + audio + voice profile), `research/{findings.md,claims.csv,sources.csv}` |
| **2. Story & Shot Architecture** | [02 — Story & Shots](phases/02-story-and-shots.md) | `story-architecture.md`, `script.md`, `shots.json` (`8–15 cuts/min`, `<= 6.5s` static holds) |
| **3. Voice & Pause Alignment** | [03 — Voice & Timing](phases/03-voice-and-timing.md) | Qwen3-TTS VoiceDesign (Colab) `voice/{narration.wav,narration.vtt,timings.json}` |
| **4. Media & Primary Captures** | [04 — Media & Proof](phases/04-media-and-proof.md) | `25+` topic-specific clips/stills (`6m+`), chrome-stripped docs, `media/licenses.csv` |
| **5. Bespoke 2D & 3D Scenes** | [05 — Graphics & 3D](phases/05-graphics-and-3d.md) | Card-free `graphics/{2d,3d}/*.html` + Sculta/`.glb` 3D (`window.renderAt(t)`) |
| **6. Pre-Render Storyboard Gate** | [06 — Storyboard Gate](phases/06-storyboard.md) | Complete `storyboard.html` + `storyboard.jpg` reviewed **before** final render |
| **7. Mix, Render & MP4 QA** | [07 — Mix, Render & QA](phases/07-mix-and-render.md) | Multi-cue `audio/master_mix.wav`, `final.mp4`, hard-fail `qa/report.md` |
