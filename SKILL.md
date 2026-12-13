---
name: documentary-all
description: End-to-end, subagent-delegatable YouTube documentary production skill inspired by 7 top-viewed reference channels. Covers all 25 steps from raw information and egolite/Agent-Reach web research through storytelling, script-matched B-roll, clean 2D/Three.js infographics in a fixed 60% Cream / 30% Gold / 10% Aubergine palette, audio mixing, and MP4 export.
---

# Documentary Production Skill (`/all`)

Build creative, evidence-led YouTube documentaries using **real script-matched B-roll**, **primary-source documents**, and **clean 2D/2.5D or Three.js infographics**, grounded in the reverse-engineered editorial grammar of 7 top-performing documentary channels (`@hiddenindustrialgeo`, `@neueconomics`, `@Micro-Econ-YT`, `@fern-tv`, `@CaspianReport`, `@ColdFusion`, `@Wendoverproductions`).

Preserve the user's simple concepts and insights before adding your own. Never generate generic "AI slop" (spinning globes, floating coins, unrelated city timelapses, decorative dashboards, or fake documents).

## Non-negotiable palette (60 / 30 / 10)

Apply this exact palette and balance to all authored graphics, maps, diagrams, titles, and overlays (preserve real documentary footage and archival document colors when they carry evidence):

- **60% — Warm Off-White / Cream (`#E9E1D6`, RGB `233, 225, 214`):** Dominant canvas, negative space, matte 3D terrain/structures.
- **30% — Muted Gold / Ochre (`#D2A24C`, RGB `210, 162, 76`):** Active subject, route, selected region, counterfactual wedge, highlighted claim.
- **10% — Deep Aubergine (`#231433`, RGB `35, 20, 51`):** Typography, outlines, axes, structural contrast.
- **Contrast rule:** Gold on Cream is `1.80:1` (low contrast). Always label Gold fills in Aubergine (`7.39:1`) or set reading text in Aubergine on Cream (`13.29:1`), and outline Gold routes/marks in Aubergine when needed.

## Web searching & platform extraction

- **Default for ALL web searching:** Use **`egolite` browser** for any web search, live page reading, primary-source verification, or visual/media discovery.
- **When multi-platform extraction is required:** Use **`Agent-Reach`** ([github.com/Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)) for zero-API-key search and extraction across YouTube (transcripts/metadata), X/Twitter threads, Reddit, GitHub, and other supported platforms.
- See [Web Search & Agent-Reach Guide](references/web-search-and-reach.md) before dispatching research subagents.

## Route the task (Progressive Disclosure)

Read only the references needed for the current stage or subagent assignment:

| Stage / Need | Reference |
|---|---|
| Delegate any of the 25 steps to subagents | [25-Step Pipeline](references/pipeline-25-steps.md) |
| Web search (`egolite`) & platform extraction (`Agent-Reach`) | [Web Search & Reach](references/web-search-and-reach.md) |
| 7-channel reverse-engineered techniques & pacing | [Reference Synthesis](references/reference-synthesis.md) |
| Storytelling, visual spine, 3 treatments & anti-slop | [Creative Development](references/creative-development.md) |
| Exact 60/30/10 palette, typography, pill labels & layout | [Art Direction](references/art-direction.md) |
| B-roll search, frame inspection, rights & gap fallbacks | [Media & Relevance](references/media-and-relevance.md) |
| Deterministic 2D (`SVG/Canvas/GSAP`) & `Three.js` scenes | [Animation Engineering](references/animation-engineering.md) |
| Visual QA, `640×360` check, audio sync & MP4 acceptance | [Acceptance](references/acceptance.md) |

## End-to-end 25-step workflow (Subagent-ready)

Execute sequentially or fan out independent subagents across these 5 phases (detailed per-step inputs, outputs, and pass criteria live in [references/pipeline-25-steps.md](references/pipeline-25-steps.md)):

1. **Information & Evidence (Steps 1–4):** Brief Ledger → Topic Scoping & Central Question → Primary Source Research (`egolite` + `Agent-Reach`) → Claims & Chronology (`claims.csv`, `sources.csv`).
2. **Content & Storytelling (Steps 5–10):** Visual Spine Discovery → Storytelling Architecture & Act Arc → Beat-by-Beat Scriptwriting → Shot Role Assignment (`show/prove/explain/orient/contrast/consequence`) → Creative Treatment Exploration → Anti-Slop Audit.
3. **Voice & Real Media (Steps 11–16):** Voiceover Production → Cue-Word & Timestamp Alignment → B-Roll & Archival Search (`egolite` + `Agent-Reach`) → Visual Relevance & Frame Inspection → Rights Logging (`licenses.csv`) → Gap-Fallback Design.
4. **Creative Graphics & Engineering (Steps 17–20):** Art Direction & 60/30/10 Mapping → 2D Infographic & Cartography Engineering (`window.renderAt(t)`) → 3D Spatial Scene Engineering (`Three.js`) → Representative Sequence Prototype.
5. **Assembly, Audio & Export (Steps 21–25):** Pacing & Transition Assembly (anchor-and-breather, clause-paced) → Music & Intra-Shot SFX Mixing → Master Sequence Manifest (`sequence.json`) → Interactive & Phone-Size (`640×360`) Visual QA → Final MP4 Export & Playback Inspection.

## Core non-negotiable guardrails

- **0% AI-slop, real moving B-roll required (diverse & action-matched):** None of the 7 top-performing reference films relied on AI-generated video, and none were 95% static slides. Target **30%–60% real moving video/archival footage** from **diverse sources** (at least `8–12` distinct clips for a `2–3m` piece, `20+` for `8m+`; never recycle the same clip more than twice, and never show a plane taking off when narration says flights stopped). Crop out all channel watermarks/logos and verify the **cropped** output.
- **No PowerPoint / slide-deck templates:** Never repeat a uniform "top-left pill + top-right source + bold header + rounded box" layout across scenes. Alternate full-bleed maps, 50/50 split-screen legends, object-as-chart silhouettes, contrast-gated **authentic** primary-source clippings (with inline `<mark>` highlights that never overflow), and 2.5D/3D spatial scenes.
- **1 Beat ≠ 1 Shot (8–14 cuts/min target):** Break each narrative beat into **2–5 shots** alternating graphics with moving B-roll/artifacts (`3–7s` median shot length; **6–12 shots in the first 35s In-Medias-Res Paradox Cold Open**). Use `12–25s` graphic holds *only* when internal elements animate every `1.5–3s`—never hold a static frame or empty Cream void.
- **Tactile canvas, mobile-readable type & clean captions:** Give Cream (`#E9E1D6`) canvases subtle paper/grid/contour texture. At 1080p, enforce `>= 56px` headlines, `>= 36px` labels, and `>= 42px` captions. **Do not burn opaque subtitle boxes over charts or documents**—deliver `.vtt`/`.srt` sidecar captions by default, or reserve a clear bottom safe band (`y >= 920px`) that no graphic element enters.
- **Real music, foley SFX & ambient audio pockets:** Never synthesize music from raw sine-wave oscillators (`math.sin` chords) or use single-tone sine-sweep beeps for SFX. Layer **real royalty-free/licensed music** (or deliberate `Wendover`-style silent analytical stretches) smoothly ducked under voice, varied **foley SFX** (`paper`, `shutter`, `pop`, `whoosh`, `boom`) strictly on visible reveals, and **preserve environmental B-roll audio** (`-24 to -18 dB`) instead of stripping `-an` on every clip.
- **Honesty & post-encode MP4 QA:** Keep observations, inferences, and proposals separate. Never fabricate documents, quotes, data, or clearances. Run `640×360` checks, cut-density checks (`>= 7 cuts/min`), and **inspect frames extracted from the final encoded MP4** (not just HTML previews) before accepting any export.
