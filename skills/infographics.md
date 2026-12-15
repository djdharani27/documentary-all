# Specialist Skill: Visual Infographics & Data Storytelling (`infographics`)

**Role:** Information Designer. Replace "boxed PowerPoint dashboards" with crisp, `/REA`-grade visual metaphors where **every frame communicates one clear idea in < 2 seconds**.

## 1. Anti-PowerPoint Rules (Hard Bans)
- **Zero Multi-Box Summary Slides:** Never stack 3–4 bordered cards with headers, bullet paragraphs, and source footers onto one 16:9 frame.
- **1 Focal Idea Per Cut:** Each graphic shot visualizes **one** relationship (a route, a ratio, a curve, a physical mechanism, or a single stark number). If the script covers 3 points, cut across 3 focused visuals (or animate 1 evolving canvas) instead of cramming 3 boxes on screen.
- **Minimalist Text Budget:** Max **`1–2` short callout labels (`<= 6` words each)** per graphic shot. Let the voiceover carry the full sentence—never duplicate the script as paragraph text on screen.
- **No Unnecessary Headers/Footers:** Omit scene headlines whenever the map, cutaway, or chart speaks directly. Keep source tags discreet (`24–28px`, corner-aligned, `<= 4` words).

## 2. Deterministic Data-to-Visual Mapping (Never Plain Text)
Map every data point in `shots.json` (`data_shape`) to its exact visual form—never render raw text/bullet cards:

| Data Shape | Required Visual Form | Reference Channels |
|---|---|---|
| **Time series / trend / counterfactual** | **Clean Single-Axis Curve** (animated `stroke-dashoffset`, shock marker, shaded gap, direct end-labels) | `CaspianReport`, `Micro-Econ-YT` |
| **Ratio / share / fleet / headcount** | **Pictogram / Unit Array** (`25–100` domain silhouettes tinting progressively) | `Wendover`, `hiddenindustrialgeo` |
| **Geography / routes / chokepoints** | **Annotated Vector/Satellite Map** (highlighted region + animated curved arcs) | `hiddenindustrialgeo`, `CaspianReport`, `Wendover` |
| **Physical mechanism / money flow** | **Object-as-Chart / Cutaway** (proportional fill, valves, or cross-section with `~35%` dimmed inactive parts) | `Micro-Econ-YT`, `hiddenindustrialgeo` |
| **Single stark stat / chapter turn** | **Kinetic Type / Stat Over Motion** (`72–128px` `tabular-nums` over darkened/blurred B-roll or 3D) | `ColdFusion`, `fern`, `Wendover` |
| **Filing / article / quote / table** | **Zoomed Primary Document** (Playwright chrome-stripped capture + zoom-to-line & highlighter sweep) | `fern`, `neueconomics` |

## 3. Phone-Size (`640×360`) Legibility Test
Every graphic MUST remain instantly readable when downscaled to `640×360`: bold strokes (`>= 2.5px`), high-contrast label pairs, `tabular-nums`, and generous negative space (`>= 45%` uncluttered canvas).
