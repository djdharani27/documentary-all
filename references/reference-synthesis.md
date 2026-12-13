# Reference synthesis: 7 top-viewed documentaries (`rea-video` + visual audit)

This synthesis documents what was actually observed across the #1 most-viewed public main upload on each of the seven target channels, processed with `rea-video decompose` (`--no-vlm --lang en --no-ocr --no-asr --no-speakers --no-stems`) and visually audited against `storyboard.jpg`, `video/timeline.md`, `video/rhythm.md`, `video/sound.md`, `video/packaging.md`, shot contact sheets (`shots/shot_XXX.jpg`), and transcripts (`.en.vtt` for 6/7).

> **Scope and honesty boundary:** Popularity (view count) explains why these seven videos were selected; it does not prove any single technique caused their success. Deterministic pixel-only `rea-video` labels (especially `ai_video` and `cg_3d` on 480p transcoded video) produced frequent false positives; all production classifications below are grounded in visual inspection of the extracted contact sheets.

## 1. The seven reference films (verified inventory)

| Channel | Video ID & Title | Views (snapshot) | Duration / Shots | Mean / Median Shot | Audio & Cut Driver |
|---|---|---|---|---|---|
| `@hiddenindustrialgeo` | `QRR_RPbJCbU` — *Why Only Three Companies Can Build a Jet Engine* | 2,406,146 | 517.0s / 69 | 7.49s / 5.50s | Voice 67%, music 73% (82 BPM); 13% beat-aligned (clause-led); 52 SFX |
| `@neueconomics` | `HyUjsfhX4-Y` — *The World's Largest Ship Graveyard* | 1,127,397 | 553.6s / 99 | 5.59s / 4.60s | Voice 70%, sparse music 12.5% (`tempo_bpm: null`); 64/99 dissolves; 91 SFX |
| `@Micro-Econ-YT` | `0Gk61ginOqo` — *Why Only Three Countries Bother Building Ships Anymore* | 3,382,208 | 1166.5s / 187 | 6.24s / 4.50s | 83% cuts in speech pauses (`tempo_bpm: null`); 57 dissolves; 202 SFX |
| `@fern-tv` | `aVA7aXOH1pk` — *Mapping the Trump Shooting* | 22,153,947 | 371.3s / 87 | 4.27s / ~3.6s | Voice 47%, music 56% (128 BPM); 67% cuts on speech breaths; 42 SFX |
| `@CaspianReport` | `OTWDzMjgsEY` — *How the UK is becoming a 'third-world' economy* | 4,293,220 | 935.8s / 298 | 3.14s / 2.20s | Voice 81%, music 61% (120 BPM); 19% beat-aligned (clause-led); 114 SFX |
| `@ColdFusion` | `5OLtteIwwNs` — *Three Men Lost in Space – The Apollo 13 Disaster* | 17,123,909 | 1413.7s / 313 | 4.52s / 3.20s | Voice 56%, music 56% (101 BPM); 16% beat-aligned; 61 dissolves; 305 SFX |
| `@Wendoverproductions` | `c0pS3Zx7Fc8` — *Cities at Sea: How Aircraft Carriers Work* | 14,162,720 | 714.0s / 118 | 6.05s / 4.70s | Voice 74%, sparse music 13% (`tempo_bpm: null`); 98/118 dissolves; 118 SFX |

## 2. Cross-channel findings (Observed vs. Transferable)

### A. Zero AI video; real evidence + purposeful abstraction
- **Observed:** Across all 7 films, visual inspection of contact sheets found **no AI-generated video** (`0%`). Even when pixel heuristics flagged `26%–55%` `ai_video` (`fern`, `CaspianReport`, `Micro-Econ-YT`, `ColdFusion`), the frames were real archival footage, citizen phone clips, museum/metallurgical photos, stock B-roll, or 2D/2.5D motion graphics.
- **Transferable principle:** Use real footage and primary artifacts for **observation and proof**; reserve 2D/2.5D graphics and 3D models strictly for **spatial orientation, quantitative comparison, and invisible mechanisms**.

### B. Clause-paced editing with two-speed rhythm ("Anchor & Breather")
- **Observed:** Every film edits to **narration syntax and breath pauses**, never to a musical beat grid (even with 82–128 BPM beds, beat alignment is 13%–24%, near random chance). All 7 alternate between:
  1. **Long analytical holds (`15–33s`+):** Static camera over a single clean canvas while internal elements animate sequentially (`hiddenindustrialgeo` `#12` 22.9s, `#42` 21.6s; `Wendover` `#50` 22.5s, `#68` 32.8s; `CaspianReport` `#130` 18.1s; `ColdFusion` `#151` 33.3s; `Micro-Econ-YT` `#79` 43.6s, `#110` 22.6s).
  2. **Rapid compression bursts (`0.1–2.5s`):** Micro-montages for escalation or historical recap (`fern` `#11–#15` 0.1–0.2s; `CaspianReport` `#28–#36` dual-panel archival frames; `Micro-Econ-YT` `#34–#45`; `ColdFusion` `03–06m` at 19.3 cuts/min).
- **Transferable principle:** Do not force a fixed cut interval. Hold the frame steady when a diagram teaches; compress with short B-roll or archival bursts when summarizing history or escalating stakes.

### C. Simplicity and restraint in infographics
Across all 7 channels, the cleanest, highest-clarity graphics share five habits:
1. **Micro-labeling ("Pill Typography")** (`hiddenindustrialgeo`, `neueconomics`, `Wendover`): Short `2–6 word` tags (`AIR IN`, `SQUEEZE`, `ONLY TWO CHOICES`, `1 MILLION TONNES/YR`) appear in sync with spoken cues instead of paragraphs.
2. **One persistent hero prop** (`neueconomics` `#06, #11, #25, #55`; `Micro-Econ-YT` `#19`): Reusing the same container-ship cutout to show aging (`ASSET → LIABILITY`), reflagging (`Germany → Comoros`), or cost share (`5% LABOUR COSTS` filled inside the hull) keeps visual continuity without inventing a new metaphor per stat.
3. **Contrast-gated document highlighting** (`fern` `#50, #77`; `neueconomics` `#70` `5:59–6:16.9`; `CaspianReport` `#09` `00:43`): Primary articles/reports dim unread text or sweep a single highlight bar across the decisive sentence.
4. **Counterfactual & progressive reveals** (`CaspianReport` `#14, #130, #199`; `Micro-Econ-YT` `#110`): Draw baseline → drop shock marker → reveal dashed counterfactual gap or next institutional node on the exact spoken cue.
5. **Split-screen legends & aspect containment** (`Wendover` `#12, #68` 32.8s 50/50 split pairing color-coded role cards with live deck footage; `fern` `#36` 9:16 phone video centered cleanly on a studio canvas).

### D. Strip photorealism for geometry; reserve 3D for spatial truth
- **Observed:** `fern` uses untextured matte-white 3D clay buildings/crowds with selective color-coding (red shooter/trajectory, black agents) to clarify sightlines (`00:30–00:35`, `02:16`); `ColdFusion` drops photorealism for glowing 2° re-entry arcs (`16:50`) and stark 2D circuit schematics (`20:12`); `CaspianReport` uses gentle 2.5D camera tilt on a unified textured desk (`#04, #130, #199`).
- **Transferable principle:** Use Three.js/3D when **depth, occlusion, or sightlines** clarify the claim (`fern` fairgrounds, `ColdFusion` orbital planes); use clean 2D SVG/Canvas/HTML for flat charts, maps, and documents. Never add 3D spin to simple numbers.

### E. Audio discipline and visual bookending
- **Observed:** Soft cross-dissolves (`0.3–0.6s`) glue heterogeneous archival/stock clips (`Wendover` 98/118, `neueconomics` 64/99, `ColdFusion` 61/313). Subtle `pop`, `ding`, and `whoosh` SFX cluster around **intra-shot graphic reveals**, not every cut. Raw live audio gets breathing room at emotional peaks (`fern` `#58–#59` 28.6s evacuation audio). `hiddenindustrialgeo` (`#4 → #68`) and `Wendover` (`#19 → #107`) return to opening maps/diagrams in Act 3 with updated meaning.

## 3. Mapping these techniques to the REA 60/30/10 palette

Do **not** adopt any reference channel's colors (e.g. slate blue, coral red, or dark charcoal). Translate their structural clarity into the required REA palette:

| Structural technique (source video) | Cream `#E9E1D6` (60%) | Gold `#D2A24C` (30%) | Aubergine `#231433` (10%) |
|---|---|---|---|
| **3D clay / spatial reconstruction** (`fern` `#1–#10`) | Matte cream terrain, buildings, crowd mass | Active route, trajectory, highlighted actor/zone | Key outlines, labels, dark structural contrast |
| **Micro-labeled schematic & cutaway** (`hiddenindustrialgeo` `#18, #23`) | Clean cream studio canvas | Highlighted component, flow, or bottleneck | Crisp vector linework, pill badges, callout text |
| **Document + highlighter sweep** (`neueconomics` `#70`, `CaspianReport` `#09`) | Paper/extract field | Animated highlighter sweep behind key line | Typeset extract text, source citation, frame |
| **Counterfactual chart & 2.5D desk** (`CaspianReport` `#14, #130`) | Dominant chart ground (or subtle contour) | Counterfactual gap wedge / active series | Axes, baseline curve, shock marker, units |
| **Split-screen legend** (`Wendover` `#68`) | Left legend panel ground | Active category card / icon fill | Panel divider, card labels, framing |
| **Object-as-chart / persistent prop** (`Micro-Econ-YT` `#19`, `neueconomics` `#55`) | Negative space around hero silhouette | Proportional fill / active flag / state | Silhouette outline, numeric callout, units |

## 4. The Combined 7-Channel Viral Formula ("The Sauce")

Synthesizing all 7 channels reveals **five interlocking mechanics** that drive retention—and why mechanical imitation without them produces lifeless slides:

1. **In-Medias-Res + Paradox Cold Open (0:00–0:45):** Never open with a generic thesis statement or encyclopedia summary. Anchor the first 10 seconds in a **specific date, place, or physical object** (`fern`: `"It's the 13th of July in Butler, Pennsylvania..."`; `Micro-Econ-YT`: `"In the late afternoon of June 30th, 2018..."`; `neueconomics`: `"Somewhere in the Indian Ocean..."`), then immediately introduce a **counter-intuitive paradox** (`6–12` rapid, varied shots in the first 35s).
2. **Concept-Then-Artifact Alternation (Evidence Loop):** Every abstract claim made on a 2D/3D graphic is immediately proven or given physical stakes by real moving footage, archival photography, or a **contrast-gated authentic primary-source screenshot** (`fern` `#18, #50`, `CaspianReport` `#09`, `neueconomics` `#70`). Never stack 3+ synthetic graphic cards in a row without real-world visual proof.
3. **Two-Speed Rhythm ("Anchor & Breather" + Escalation Bursts):** Do not edit at a flat `4–6s` metronome. Compress multi-year recaps and crisis cascades into **0.5–2.0s archival/B-roll bursts** (`ColdFusion`, `fern`), then **hold 12–25s** on a single stable diagram/map while internal elements animate sequentially every `1.5–2.5s` on spoken clauses (`Wendover`, `hiddenindustrialgeo`, `Micro-Econ-YT`).
4. **Object-as-Chart & Spatial Truth (Zero Slide-Deck Templates):** Replace generic rounded-rectangle cards with **subject-specific geometry**—a ship hull filled by cost share (`Micro-Econ-YT` `#19`), a 50/50 split-screen legend (`Wendover` `#68`), a 2.5D tilted desk (`CaspianReport` `#130`), or a matte-clay 3D sightline reconstruction (`fern` `#04`). Return to the opening map/object in Act 3 (**Visual Bookending**: `hiddenindustrialgeo` `#4 → #68`, `Wendover` `#19 → #107`).
5. **Textured Audio & Breathing Room:** Use real, textured music beds (or deliberate silence as in `Wendover`/`neueconomics`), varied foley SFX (`paper`, `shutter`, `pop`, `whoosh`, `hit`) tied to intra-shot reveals, and **live environmental audio pockets** (`fern` `#58–#59`)—never synthetic oscillator tones and never hard-burned closed-caption boxes covering chart axes.

## 5. `rea-video` audit notes (for future reference runs)

- Always visually inspect `storyboard.jpg` and `shots/shot_XXX.jpg` before trusting `ai_video` or `cg_3d` percentages from a `--no-vlm` run.
- Check `packaging/sticker_*.jpg` before reporting overlays: cropped mechanical details or map icons frequently trigger false-positive "sticker" detections.
- Verify `TTS voice-over` guesses against credits/sign-offs (`fern` `#87`, `CaspianReport` `15:12`, `ColdFusion` `23:02`).
