# Art direction: warm, precise, cinematic

## Authority and scope

The palette and its balance below are explicit user requirements. The layout, typography and motion guidance are production heuristics, not claims about any reference channel. Channel-derived observations belong in the evidence synthesis and must carry timestamps. Do not override this palette because a reference uses different colors.

## Required palette

| Token | Color | RGB | Share | Role |
|---|---|---|---|---|
| `cream` | `#E9E1D6` | 233, 225, 214 | 60% | Main field, negative space, quiet supporting forms |
| `gold` | `#D2A24C` | 210, 162, 76 | 30% | Main explanatory subject, route, selected data, active mechanism |
| `aubergine` | `#231433` | 35, 20, 51 | 10% | Typography, outlines, axes, structure and strongest contrast |

Use the 60/30/10 balance as the designed graphic composition's target: cream dominant, gold secondary, aubergine restrained. Do not reinterpret the ratio as 60% footage runtime, or swap gold and aubergine roles. Count broad fields and visual weight rather than every antialiased pixel. A text-only frame can vary locally when required for readability; return to the required balance across the graphic sequence and document any substantial exception. Do not enlarge decorative gold shapes simply to fill 30%: integrate gold into the actual subject, region or explanatory diagram. Preserve documentary footage and source-document colors as evidence; apply the palette to authored maps, diagrams, titles, overlays and framing. Do not recolor a real object in a way that changes its identity or evidentiary meaning.

Opaque sRGB contrast ratios calculated from these exact colors:

- Aubergine on cream: **13.29:1**.
- Aubergine on gold: **7.39:1**.
- Gold on cream: **1.80:1** — unsuitable for essential small text or thin data marks without a dark outline or another distinguishing treatment.

Use aubergine for reading text. Gold is a fill or emphasis region; label it in aubergine. Cream text on aubergine is suitable for a compact occasional inset. Do not put fine cream labels on gold. When translucent layers, grading, shadows or footage backgrounds alter contrast, inspect the actual composite rather than relying on these opaque ratios. Give gold routes an aubergine boundary when the cream ground otherwise makes them disappear. Pair categorical colors with labels, line patterns or shapes.

## Composition system

Design at the delivery aspect ratio, normally 1920×1080. Keep critical text and symbols inside a 5% safe inset; reserve the lower caption area when subtitles are present. **Never leave a bare, unstyled Cream void on screen:** give Cream (`#E9E1D6`) canvases a subtle tactile texture (2–4% opacity paper grain, fine architectural grid, or topographic contour lines as in `@neueconomics` and `@CaspianReport`) and subtle 2.5D camera drift or progressive element reveals every `1.5–3s` so the frame stays alive.

Establish an optical anchor: a map, object, chart or document. Place labels close to their referents rather than around the edges in a dashboard. Let empty cream space separate ideas without leaving >1.5s of near-empty screen before the visual appears. Keep sources discreet but legible; don't hide a source inside an unreadable decorative footer.

Use a consistent alignment grid, stroke weight and label treatment across the film. **Ban PowerPoint / slide-deck templates:** never repeat a uniform "top-left pill + top-right source + bold header + single rounded card" layout across consecutive scenes. Vary compositions intentionally across explanatory jobs: full-bleed map, 50/50 split-screen legend, object-as-chart silhouette, 2.5D tilted desk, authentic primary-source clipping, and spatial cutaway. Prefer direct labels over a distant legend. If multiple comparisons compete, sequence them or split the frame into clearly related panels. Avoid nested panels, ornamental corner brackets, decorative grids and faux control-room UI unless those things are themselves the subject.

**Document highlighting & overflow prevention:** Never wrap a highlight rectangle independently of the text it highlights. Use inline `<mark>` / measured `getBoundingClientRect()` or SVG `<tspan>` rects sized dynamically to the exact text run with `>= 12px` horizontal padding so highlight bars never stop mid-word or clip trailing characters. Prefer authentic primary-source screenshots or realistic editorial clippings (masthead, date, citation) over generic 3-bullet cards.

**Captions & safe zones:** Do **not** burn opaque closed-caption boxes over the bottom of 16:9 infographics (deliver `.vtt`/`.srt` sidecar subtitles by default, as the 7 reference channels do). Only burn captions if explicitly requested; when burned, reserve `y >= 920px` as an exclusive caption lane that no chart axis, label, or document border may enter.

**Minimum 1080p typography scale (mobile-legible at `640×360`):**
- **Headlines:** `64–88 px` bold.
- **Key labels / data values:** `38–56 px`.
- **Subtitles / captions (if burned):** `42–50 px` (never microscopic 18–24px pills that disappear on phones).
- **Secondary / source text:** `26–32 px`.

Adapt after actual inspection at 640×360. Use no more than two font families; one neutral sans family with several weights is enough. Enable tabular numerals for aligned data. Use mixed case for reading sentences and compact uppercase only for short locators. Real source material may need a tight crop or an honestly labeled typeset extract; shrinking an entire page into frame is not an explanation.

## Graphics by explanatory job

| Job | Preferred treatment | What makes it creative | What to avoid |
|---|---|---|---|
| Show location and connection | Map, route and a few direct labels | Reveal the route from the real constraint: coast, border, chokepoint or distance | A globe spin that hides the actual place |
| Compare magnitude | Bars, dots, paired values or properly scaled objects | Put the consequential comparison next to the real object or decision | 3D perspective changing apparent values |
| Explain a mechanism | Cutaway or staged diagram; Three.js if depth helps | Isolate the hidden interaction and reconnect it to footage | A rotating object with no causal explanation |
| Explain a sequence | Timeline or changing state of one scene | Keep a stable reference and show the meaningful change | Replacing the whole layout at every date |
| Explain a system | Small flow network with purposeful hierarchy | Follow one unit of cargo, money, energy or information | A dense network of unlabeled glowing lines |
| Establish documentary proof | Authentic capture plus focused annotation | Let the viewer discover the decisive passage or detail | A fake newspaper page or unreadable full document |

Use the same graphic form again when it makes comparisons easier. Creativity is not a requirement to find a new geometric metaphor for each statistic.

## Three.js and animation JavaScript

Use Three.js when spatial structure, occlusion, assembly, scale or a camera reveal adds understanding. Use SVG/Canvas/HTML with GSAP or a deterministic animation timeline for flat charts and labels. The engine is a production choice, not the visual concept.

For 3D, establish the object's silhouette and orientation before revealing internal parts. Keep a stable camera through the explanation unless moving it reveals otherwise hidden geometry. Use a simple cream environment, gold active parts, aubergine structure/labels, soft light and readable shadows. Match camera projection to the claim: orthographic or restrained perspective for dimensions and comparisons; perspective when spatial orientation is the point. Label schematics and reconstructions. Do not invent geometry or physical behavior to make a scene more dramatic.

Render crisp labels as screen-space HTML/SVG overlays or appropriately sized in-scene text. Anchors should follow the objects; labels should not flip, drift, overlap or pass behind unrelated geometry. Avoid excessive reflections, particles, bloom, glossy plastic and cinematic depth of field that reduces the clarity of the evidence.

Every move needs a verb describing its explanatory function: locate, reveal, separate, compare, connect, accumulate, reverse, isolate. Use stillness to let a relationship register. Start with meaningful state, transition on the relevant narration cue, then hold the conclusion long enough to read. Vary pace by information load, not by a fixed cut interval.

## Quality checks

Inspect the densest frame at full size and small playback size. Check label collisions, chart axes and units, map orientation, caption clearance, essential contrast and palette balance. Play the whole scene: a good end frame does not excuse a confusing reveal. Ask a reader to state the takeaway without production notes. If it differs from the narration's claim, revise the representation rather than adding decoration.

Verify the same frame is produced after seeking directly to a timestamp and playing to it. Freeze randomness or seed it; derive visual state from scene time; wait for fonts, textures and models before capture. Review the actual encoded output as well as the browser canvas.
