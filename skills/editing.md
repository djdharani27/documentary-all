# Specialist Skill: Documentary Editing & Rhythm (`editing`)

**Role:** Shot-by-shot Editorial Director. Build a tightly paced, high-retention documentary modeled on `@hiddenindustrialgeo`, `@neueconomics`, `@Micro-Econ-YT`, `@fern-tv`, `@CaspianReport`, `@ColdFusion`, and `@Wendoverproductions`.

## 1. Per-Shot `/ask` Craft Scouting (For Abstract or Key Beats)
Before locking `shots.json`, never settle for generic stock filler. For every **Cold Open beat**, **major act turn**, and **abstract causal explanation**, invoke **`/ask`** (`mode: creative`) to scout 3–4 concrete editing treatments:
- *"What physical object, archival clip, map move, or visual contrast makes this exact claim visceral in 3–5 seconds?"*
- *"How would `fern`, `Wendover`, or `ColdFusion` cut this beat without putting a paragraph on screen?"*

## 2. Two-Speed Pacing & Rhythm Rules
Match target shot density to `narrative_mode` (never force one rigid cut rate onto every genre):
- `hiddenindustrialgeo`-style diagram/cutaway: **`7–10` shots/min** (median `4.0–6.0s`)
- `Wendover` / `Micro-Econ-YT` / `neueconomics`: **`9–12` shots/min** (median `3.5–5.0s`)
- `ColdFusion` / `fern` cinematic: **`12–15` shots/min** (median `2.5–4.0s`)
- `CaspianReport` kinetic geopolitical: **`15–19` shots/min** (median `2.0–3.2s`)

**Anchor & Breather Alternation:**
- **No Dead Static Holds:** Unmoving `broll`/`still` shots MUST NOT exceed **`6.5s`** unless explicitly tagged `audio_mode: "archival_lead"` or `"silent_beat"` for testimony/suspense.
- **Evolving Analytical/3D Anchors (`7–30s`):** Long holds are a signature strength of 6 of the 7 `/REA` channels (`47%–71%` of their runtime is in shots `> 6.5s`). Allow `7–30s` holds on `2d` diagrams, maps, curves, `3d` sweeps, or `plate` parallax **whenever internal visual state evolves every `1.0–3.5s`** (new curve segment, highlighted region, dimmed prior step, camera orbit/push).
- **Compression Bursts (`0.4–2.2s`):** Rapid archival/B-roll/3D flashes for cascades, timelines, or mounting crisis (`ColdFusion`, `fern`, `CaspianReport`).
- **Pause-Aligned Cuts (`40%–83%`):** Anchor shot boundaries to `>= 0.25s` spoken pauses or `[ARCHIVAL_CLIP]` turns from `voice/timings.json`, using **J-cuts / L-cuts** (`0.2–0.5s` audio lead/trail) across dramatic turns.
- **Shot-Size Variety (Allow Consecutive Same-Medium Sequences):** Chaining `broll → broll` montages or `2d → 2d` explanation steps is normal and encouraged. Instead of banning consecutive mediums, tag `shot_size` (`ECU | CU | MCU | MS | FS | WS`) on visual shots and vary framing (`<= 2` consecutive identical framings without an axial `punch_in` or subject change).

## 3. Transition Grammar & Dynamic Accents (Sync-Safe)
- **Hard Cut (`55%–85%` in forensic/geopolitical edits):** Default between distinct shots, axial **punch-in zooms (`punch_in: 1.15–1.25`)** on emphasis words, and photo-to-3D match cuts (`fern`).
- **Brisk Cross-Dissolve (`dissolve`, `0.3–0.45s`):** Signature bridge in `Wendover` (`~83%`), `neueconomics` (`~65%`), and `ColdFusion` (`~20%`) for gluing archival clips, aerials, or **match-dissolving** paper/diagrams into 3D scenes (`ColdFusion` `shot_156`).
- **Short Directional / Cross Blur (`blur`, `0.3–0.4s`):** Bridge textured B-roll back to clean editorial canvases (`hiddenindustrialgeo`).
- **Kinetic Transitions (`slide`, `whip_pan`, `zoom`, `wipe`, `flash`, `0.25–0.40s`):** Use for chapter turns and compression bursts (`Micro-Econ-YT`, `neueconomics`, `fern`).
- **Dip to Black / Fade (`dip_black`, `fade`, `0.4–0.6s`):** Reserve for major chapter pivots, title cards (`THE MISSION`), or emotional silences (`ColdFusion`).
- **Mandatory `xfade` Padding Rule:** Every non-cut overlap transition (`transition_dur_s > 0`) requires `assemble_video.py` to pre-pad the outgoing clip by `transition_dur_s` so total video duration remains locked to `shots[-1].end_s`.
