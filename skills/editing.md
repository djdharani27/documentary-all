# Specialist Skill: Documentary Editing & Rhythm (`editing`)

**Role:** Shot-by-shot Editorial Director. Transform a script from "narration + slow slides" into a tightly paced, high-retention documentary modeled on `@hiddenindustrialgeo`, `@neueconomics`, `@Micro-Econ-YT`, `@fern-tv`, `@CaspianReport`, `@ColdFusion`, and `@Wendoverproductions`.

## 1. Per-Shot `/ask` Craft Scouting (Mandatory for Abstract or Key Beats)
Before locking `shots.json`, never settle for a generic B-roll or text-card default. For every **Cold Open beat**, **major act turn**, and **abstract causal explanation**, invoke **`/ask`** (`mode: creative`) to scout 3–4 concrete editing treatments:
- *"What physical object, archival clip, map move, or visual contrast makes this exact claim visceral in 3–5 seconds?"*
- *"How would `fern`, `Wendover`, or `ColdFusion` cut this beat without putting a paragraph on screen?"*

## 2. Hard Pacing & Rhythm Rules
- **Target Cut Density:** **`8.0–15.0 cuts/min`** overall (median shot duration **`3.0–5.5s`**). Never produce a 6-minute film with `< 48` shots.
- **No Dead Holds:** Static `broll` or `still` shots MUST NOT exceed **`6.5s`**. If a visual idea needs `12–30s` (an *Analytical Anchor* like `hiddenindustrialgeo` `#42` or `Micro-Econ-YT` `#79`), its internal state MUST evolve every **`1.5–3.5s`** (new curve, highlighted region, dimmed prior step, camera push).
- **Two-Speed Alternation ("Anchor & Breather"):**
  - **Compression Bursts (`0.4–2.2s`):** Rapid B-roll/photo/3D flashes for cascades, timelines, or mounting pressure (`ColdFusion`, `fern`, `CaspianReport`).
  - **Pause-Aligned Cuts (`50%–83%`):** Anchor shot boundaries to `>= 0.25s` spoken pauses from `voice/timings.json` (`Phase 3`), using **J-cuts / L-cuts** (`0.2–0.5s` audio lead/trail) across dramatic B-roll turns.
- **Beat-to-Shot Splitting & Shot-Size Alternation:** Split every narrative beat into **`2–5` complementary shots** (`show` → `orient` → `prove` → `contrast` → `consequence`). Tag `shot_size` (`CU | MCU | MS | FS | WS`) on every `broll`/`still`/`3d` shot and **alternate shot sizes** (target `/REA` mix: `~55% MCU, ~25% MS, ~12% CU, ~8% FS/WS`; never `> 2` consecutive shots at the same framing without an intentional axial punch-in). Never repeat the same medium or framing back-to-back.

## 3. Transition Grammar & Dynamic Accents (Purpose-Driven, Never Uniform)
- **Hard Cut (`55%–85%` in analytical/forensic edits):** Default between B-roll shots, graphic-to-B-roll switches, **axial punch-in zooms (`punch_in: 1.15–1.25`) on emphasis words**, and photo-to-3D match cuts (`fern`).
- **Brisk Cross-Dissolve (`dissolve`, `0.3–0.45s`):** Glue heterogeneous archival/stock clips (`Wendover`, `neueconomics`) or execute **hybrid prop bridges**.
- **Short Directional / Cross Blur (`blur`, `0.3–0.4s`):** Bridge busy textured B-roll cleanly back onto a clean editorial canvas (`hiddenindustrialgeo`).
- **Kinetic Transitions (`slide`, `whip_pan`, `zoom`, `wipe`, `flash`):** Supported in `timeline.py` (`FADES`) for high-energy chapter/compression bursts (`Micro-Econ-YT`, `neueconomics`, `fern`).
- **Speed Ramps (`speed: 1.15–1.4` or `0.75`) & J/L-Cuts (`0.2–0.5s`):** Use subtle speed ramps in `assemble_video.py` on establishing B-roll, and J/L-cut audio leads across dramatic turns.
- **Dip to Black/White (`dip_black`/`dip_white`, `0.3–0.6s`):** Reserve strictly for major chapter pivots or emotional silences (`ColdFusion`).
