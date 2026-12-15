# Specialist Skill: ColdFusion Editing & Rhythm (`editing`)

**Role:** ColdFusion Editorial Director. Shape a two-speed documentary edit modeled directly on `5OLtteIwwNs.mp4` (`313` shots across `23:33` → `13.3` cuts/min overall)—balancing tense crisis bursts with calm technical clarity and emotional breathing room.

## 1. Learn & Scout Before Locking Cuts (`/ask` `mode: creative`)
Never settle for generic B-roll or repetitive text cards. For the Hook, major stage turns, hardest technical explanation, and Climax wait sequence, invoke **`/ask`** (`mode: creative`) to explore ColdFusion treatments:
- *"How can we explain this technical/financial trap with one clean light-canvas blueprint and a tactile physical metaphor?"*
- *"Where should the narrator stop talking so an archival clip or physical sound carries the suspense?"*

## 2. ColdFusion's Two-Speed Pacing Formula
- **Overall Cadence:** **`12–15` shots/min** (median shot `2.5–4.0s`, middle half `1.6–5.3s`).
- **Crisis & Opening Bursts (`15–19` shots/min, median `~2.1s`):** Use crisp `1.0–2.5s` cuts across archival photos, headlines, and physical close-ups (`shot_073` finger on switch → `shot_077` cutaway) when stakes spike.
- **Technical & Emotional Valleys (`8–11` shots/min, median `~3.5s`):** Give complex blueprints, maps, human testimony, and climax waits `7–25s` to land—**provided** evolving `light_blueprint`/`spatial_3d` scenes update their internal state every `1.5–3.5s` (progressive callouts, highlighted zones, subtle camera drift) or hold deliberately on `archival_lead`/`silent_beat` testimony.
- **No Dead Static Filler:** Unmoving `broll`/`still` shots without `archival_lead`/`silent_beat` purpose MUST NOT exceed `6.5s`.
- **Light-First Visual Balance:** Never chain `> 3` consecutive dark shots outside a dedicated dark space/climax sequence. Alternate bright daylight archival footage, warm newsprint, and crisp light-canvas blueprints.
- **Framing & Medium Flow:** Chaining `archival_footage → archival_footage` or `light_blueprint → light_blueprint` is natural when building a montage or mechanism—simply vary `shot_size` (`ECU | CU | MCU | MS | FS | WS`) or visual focus across cuts (`~79%` smooth pan/zoom, `~21%` urgent handheld/punch-in).

## 3. ColdFusion Transition Grammar
- **Hard Cut (`~55%`):** Default between archival interviews, crisp newsprint jumps, and physical-action-to-cutaway switches (`shot_073 → shot_077`).
- **Smooth Cross-Dissolve (`dissolve`, `0.35–0.9s`, `~20%`):** ColdFusion's signature glue between archival clips, aerials, emotional portraits, and **prop-to-3D match-dissolves** (`shot_156`: handwritten math paper dissolving smoothly into a 3D engine firing).
- **Act-Reset Fade (`fade` / `dip_black`, `0.5–1.0s`, `~8%`):** Enter/exit condensed uppercase chapter title cards (`THE MISSION`, `THE IMPOSSIBLE CHALLENGE`, `AFTERMATH`) and mark silent emotional pivots.
- **Subtle `blur` / `wipe` / `slide` (`0.25–0.4s`):** Used sparingly to bridge busy archival texture back onto clean light blueprints or move between timeline eras.
- **Sync Rule:** Every outgoing overlap transition (`dissolve`, `fade`, `dip_black`, `blur`, `wipe`) MUST pad the outgoing clip by `transition_dur_s` before FFmpeg `xfade` so A/V duration stays locked to `shots[-1].end_s`.
