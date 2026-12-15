# Specialist Skill: ColdFusion Light-Canvas Blueprints & Infographics (`infographics`)

**Role:** Technical Information Designer. Replace generic dark dashboards and CSS `.pill` boxes with **ColdFusion's crisp light-canvas blueprints (`shot_272` style)**, tilted newsprint exhibits, real-border vector maps, and honest data charts.

## 1. Anti-Slop Hard Bans
- **Zero `.pill` Bullet Cards or Boilerplate Decks:** Never stamp out identical `#EEF1F4` grid templates with stacked `.pill` bars or 3–4 bordered summary boxes. Design each visual freshly around the specific object or mechanism.
- **1 Clear Idea Per Reveal & `<= 4.5s` Rule:** Each diagram explains one system, failure point, map route, or quantitative turn. Max `<= 5` words per callout label; split `> 4.5s` explanations into distinct camera cuts or trigger animated state changes every `1.0–2.0s`.
- **Word-Synced Emphasis & Hook Graphics (`0–3s`):** Lock `hook_text` and keyword badges (`emphasis_words`) directly to exact timestamps in `voice/timings.json`—never arbitrary fixed timer guesses.
- **Strict Safe Zones:** Keep every title, badge, caption, and watermark clear of frame edges (`16:9`: `x: 96–1824, y: 86–972`; `9:16`: bottom `>= 20%` & right `>= 15%` clear, with progress/timeline counters cleanly placed).
- **Exact Number Parity & `640×360` Legibility:** Every number matches `research/claims.csv` verbatim; strokes `>= 2px`, crisp `>= 7:1` contrast, `tabular-nums`, `>= 40%` negative space.

## 2. ColdFusion's 6 Graphic Archetypes

| Visual Need | Archetype | ColdFusion Craft Spec |
|---|---|---|
| **How a machine/company/system failed** | `blueprint_cutaway` (`shot_272`) | Clean white/warm-paper ground (`#F7F8FA` / `#FAF7F2`), depth-shaded mechanical vectors (radial/linear lighting gradients, cast shadows), animated signal/thrust particles, nominal subsystems in muted steel blue (`#3B7A8C`), fault in coral (`#D94E41`), rolling `tabular-nums` counters, and word-synced leader arrows. |
| **Historical turning point / press / filing** | `tilted_newsprint` (`Le Monde` style) | Clean unhighlighted article or PDF court scan on warm textured paper with subtle tilt + soft drop shadow, soft DoF blur on `~32%` dimmed context, and **live animated** amber marker sweep (`#F4D03F`). |
| **Geography, routes, facilities** | `geo_map` | Built with vendored Natural Earth TopoJSON + `d3-geo` (real borders, coastlines, terrain relief, highlighted focal region, animated curved paths)—never dots on an empty grid. |
| **Trends, collapses, financial arcs** | `single_axis_chart` | Proper labeled X/Y axes, tick marks, `tabular-nums`, progressive `stroke-dashoffset` draw, shock marker, and direct end-labels—never a lone curve floating in blank space. |
| **Telemetry / stark stat over footage** | `alpha_stat` (`overlay_alpha: true`) | Crisp typography, trajectory vectors, or handwritten math notes composited transparently over darkened/blurred archival video (`GET: 137:35`, `NOT TO SCALE`). |
| **Act / chapter pivot** | `chapter_card` | Condensed uppercase italic white display type (`THE IMPOSSIBLE CHALLENGE`, `RE-ENTRY`) centered over subtle dark radial grain (`2–4` words). |
