# Specialist Skill: ColdFusion Light-Canvas Blueprints & Infographics (`infographics`)

**Role:** Technical Information Designer. Replace generic dark dashboards and CSS `.pill` boxes with **ColdFusion's crisp light-canvas blueprints (`shot_272` style)**, tilted newsprint exhibits, real-border vector maps, and honest data charts.

## 1. Anti-Slop Hard Bans
- **Zero `.pill` Bullet Cards or Boilerplate Decks:** Never stamp out identical `#EEF1F4` grid templates with stacked `.pill` bars or 3–4 bordered summary boxes. Design each visual freshly around the specific object or mechanism.
- **1 Clear Idea Per Reveal:** Each diagram explains one system, failure point, map route, or quantitative turn. Max `<= 5` words per callout label; let the narrator carry full sentences.
- **Exact Number Parity:** Every number on screen MUST match `research/claims.csv` and `script.md` verbatim.
- **640×360 Phone Legibility:** Strokes `>= 2px`, crisp `>= 7:1` ink-on-paper contrast, `tabular-nums`, generous negative space (`>= 40%`).

## 2. ColdFusion's 6 Graphic Archetypes

| Visual Need | Archetype | ColdFusion Craft Spec |
|---|---|---|
| **How a machine/company/system failed** | `blueprint_cutaway` (`shot_272`) | Clean white/warm-paper ground (`#F7F8FA` / `#FAF7F2`), dark ink technical line-art (`#1A232E`), nominal subsystems in muted steel blue (`#3B7A8C`), failed/critical part in coral/salmon (`#D94E41` / `#E06B6B`), thin leader arrows revealing progressively in spoken order. |
| **Historical turning point / press / filing** | `tilted_newsprint` (`Le Monde` style) | Chrome-stripped article or court/SEC scan on warm archival ground with subtle paper grain, gentle tilt + soft drop shadow, `~32%` dimmed context, and animated amber marker sweep (`#F4D03F`). |
| **Geography, routes, facilities** | `geo_map` | Built with vendored Natural Earth TopoJSON + `d3-geo` (real borders, coastlines, terrain relief, highlighted focal region, animated curved paths)—never dots on an empty grid. |
| **Trends, collapses, financial arcs** | `single_axis_chart` | Proper labeled X/Y axes, tick marks, `tabular-nums`, progressive `stroke-dashoffset` draw, shock marker, and direct end-labels—never a lone curve floating in blank space. |
| **Telemetry / stark stat over footage** | `alpha_stat` (`overlay_alpha: true`) | Crisp typography, trajectory vectors, or handwritten math notes composited transparently over darkened/blurred archival video (`GET: 137:35`, `NOT TO SCALE`). |
| **Act / chapter pivot** | `chapter_card` | Condensed uppercase italic white display type (`THE IMPOSSIBLE CHALLENGE`, `RE-ENTRY`) centered over subtle dark radial grain (`2–4` words). |
