# Phase 8: Publishing, Growth & Post-Release Iteration (Stage 8 & Stage 9)

- **Subagent Role:** Growth & Retention Analyst
- **Inputs:** `brief-ledger.md`, `packaging.md`, `thumbnail.png`, `final.mp4`, platform analytics (after publish)
- **Skills & References:** [Contracts & Data Schemas](../references/contracts.md), [Review Loop](../references/review.md), [Packaging & Visual QA](../references/engineering-and-qa.md)
- **Outputs:** `packaging.md` (finalized launch kit), `iteration-log.md` (post-publish diagnostics & next-episode adjustments)
- **Next:** Feed validated wins and drop-offs back into [01 — Research, Brief & Series Bible](01-research.md) for the next episode.

## Stage 8 — Launch & Packaging Checklist

Before marking the release package complete alongside `final.mp4`:
1. **Master Thumbnail (`thumbnail.png`):** Rendered `1280×720` (for `16:9`) or clean selected cover frame (for `9:16`), matching ColdFusion's high-contrast dark obsidian/crimson/cyan/gold visual language—never raw auto-captured frames. Keep a **B-test variant (`thumbnail_b.png`)** ready when testing two visual hooks.
2. **Metadata & SEO:** Finalized primary title + `2–3` A/B test title alternatives (`45–60` chars, curiosity-gap phrasing), keyword-rich 2-paragraph description with cited primary sources and chapter timestamps, and curated tags/hashtags.
3. **Engagement Trigger:** Draft a **pinned comment question** tied directly to the story's core tension or moral/engineering dilemma to seed early discussion.
4. **Posting & Cross-Platform Adaptation:** Schedule at peak audience window; when repurposing `16:9` highlights for `9:16` Shorts / Reels / TikTok, re-compose at native `1080×1920` keeping all captions, callouts, and progress elements strictly inside the `15–20%` bottom/right safe margins (`y <= 1536`, `x <= 920`) and export clean unwatermarked masters.

## Stage 9 — Post-Publish Analysis & Iteration (`iteration-log.md`)

After publication (first 24h, 7d, and 30d checkpoints), record actual telemetry—never guess—in `iteration-log.md`:
1. **First 3-Second & 30-Second Retention:** Measure early swipe-away rate (`9:16`) or `0–30s` viewer drop (`16:9`). If the curve dips steeply before `t=3s`, tighten future visual hook motion and front-load bold proof in Phase 2/5.
2. **Average View Duration (AVD) & Valley Audit:** Pinpoint exact timestamps where retention flattens or drops (`shots.json` beats dragging > `4.5s` without a motion/camera change or missing pattern interrupts). Tighten `pacing` thresholds in Phase 2 (`valley` vs `crisis` CPM).
3. **Thumbnail CTR & Packaging A/B Tests:** Swap `thumbnail_b.png` / Title B if initial CTR underperforms series baseline; log winning framing/color contrast into the Series & Visual Bible in Phase 1.
4. **Saves, Shares, Comments & Video Replies:** Harvest top viewer questions or misconceptions for pinned follow-ups, Short spin-offs, or next-episode topic selection.
5. **Format Double-Down vs Drop:** Record one concrete **Keep / Double-Down** rule and one **Cut / Fix** rule in `iteration-log.md` so the next video starts smarter in Phase 1.
