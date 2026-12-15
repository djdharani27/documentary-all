# 7-Channel Documentary Craft Grammar

Derived from direct frame, transcript, and audio inspection of `@hiddenindustrialgeo` (`QRR_RPbJCbU`, `8:37`), `@neueconomics` (`HyUjsfhX4-Y`, `9:13`), `@Micro-Econ-YT` (`0Gk61ginOqo`, `19:26`), `@fern-tv` (`aVA7aXOH1pk`, `6:11`), `@CaspianReport` (`OTWDzMjgsEY`, `15:35`), `@ColdFusion` (`5OLtteIwwNs`, `23:33`), and `@Wendoverproductions` (`c0pS3Zx7Fc8`, `11:53`).

**Core finding:** Across all 7 channels, visual inspection confirmed **0% AI-generated video** and **0% boxed PowerPoint slide decks**. Retention comes from real evidence, tight causal writing, bespoke visual metaphors, and deliberate audio-visual rhythm.

---

## 1. Narrative & Hook Architecture

- **Default Target Scale:** Aim for **8–12 minutes (`1,200–1,800` spoken words)** unless the user asks for a shorter or longer runtime. Shorten only if verified evidence cannot sustain it—never pad with filler.
- **Cold Open (`0:00–0:45`, `8–15` varied shots):** Start directly on the story's concrete anomaly, date/place, physical object, or sharp disproportion—omit channel/sponsor bumpers. Alternate **physical footage → orienting map/3D → turn/paradox** every `2–4s`.
- **Causal Spine (`But / Therefore` + Nested Open Loops):** Connect every act and paragraph with *"But..."* (reversal) or *"Therefore..."* (consequence) rather than flat *"And then..."* chronology. Open a sharper unresolved question every **`45–75s`** before closing the previous loop.
- **Scale Translation & Act-3 Bookend:** Ground every large number in tangible reality, and return to the opening map, prop, or 3D space in Act 3 with its meaning transformed by the evidence.

---

## 2. Two-Speed Rhythm & Hard Pacing Limits

- **Overall Cut Density (`8.0–15.0 cuts/min`, median `3.0–5.5s`):** Never allow a film to sag into `3–4 cuts/min`.
- **Max Static Hold (`<= 6.5s`):** Raw `broll` or `still` clips MUST NOT sit static for more than `6.5s`.
- **Pause-Aligned Cutting (`50%–83%`):** Anchor shot boundaries to `>= 0.25s` spoken pauses from `voice/timings.json`, using J/L-cuts (`0.2–0.5s`) across dramatic B-roll turns.
- **Two-Speed Alternation ("Anchor & Breather"):**
  1. **Analytical Anchors (`10–35s`):** Hold one clean map, diagram, or 2.5D chart steady **only** while internal elements evolve every **`1.5–3.5s`** (`~35%` opacity-dimming on prior steps, progressive curves, camera pushes).
  2. **Compression & Escalation Bursts (`0.4–2.5s`):** Compress multi-year recaps or cascades into rapid B-roll/photo/3D flashes (`ColdFusion`, `fern`, `CaspianReport`).

---

## 3. Topic-Specific Visual Evidence & Transition Grammar

- **Real Visuals (`30%–60%` of runtime, `25+` distinct clips/stills for 6–10m):** Source **topic-specific** archival footage, real entity photos, news clips, and high-res stills (e.g., actual aircraft/ships/places/people)—never pad primary proof shots with generic stock. Cap reuse at `<= 2×`.
- **Chrome-Stripped Primary-Source Captures:** Strip navbars/ads/sidebars, crop tightly to masthead + decisive quote, wash surrounding text to `~30–35%` opacity (`fern`), or sweep a crisp marker highlight (`neueconomics`, `CaspianReport`).
- **Transition Grammar:**
  - **Hard cuts (`55%–85%`):** Default within B-roll, graphic-to-B-roll, axial punch-ins, and photo-to-3D match cuts.
  - **Brisk cross-dissolves (`0.3–0.45s`):** Glue archival/stock clips and execute **hybrid prop bridges** (2D cutout stays opaque while background dissolves into live B-roll).
  - **Short directional/cross blur (`0.3–0.4s`):** Bridge busy textured B-roll cleanly onto a calm graphic canvas.
  - **White/black dips (`0.3–0.6s`):** Mark major conceptual pivots or chapter titles.

---

## 4. Sound Design, Pauses & Caption Policy

- **Dynamic Breathing Room (`25%–50%`):** Micro-pauses (`0.35–0.85s`) at turns and rare `1.5–3.5s` raw-footage or black pauses at emotional peaks.
- **Tone-Matched Music Architecture:** Either a **dynamic multi-cue bed** shifting energy across acts (ducked `-18 to -24 dB` under voice, with `1–3` brief `< -35 dB` dry drop-outs before key reveals), OR **sparse editorial cues + `< -35 dB` dry stretches** (`Wendover`, `Micro-Econ-YT`, `neueconomics`).
- **High-Density Foley SFX (`6–13/min`):** Place real foley/UI accents (`whoosh`, `pop`, `ding`, `paper`, `shutter`, `sub_hit`, `riser`) on **every** visible graphic reveal, map move, highlight sweep, and chapter turn. Preserve subtle **environmental B-roll audio (`-24 to -18 dB`)**.
- **Captions Policy:** Deliver **`.vtt`/`.srt` sidecar subtitles** by default; burn captions only if explicitly requested (`y >= 920px`).
