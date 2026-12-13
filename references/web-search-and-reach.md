# Web Searching (`egolite` Browser) & Platform Extraction (`Agent-Reach`)

All web research, primary-source verification, and media/document discovery in this skill must follow these routing rules so subagents retrieve live, verifiable evidence instead of guessing from memory.

## 1. Default for ALL Web Searching: `egolite` Browser

Whenever a task requires searching the web, opening an article/report, reading primary filings, or locating archival/stock footage:

- **Use `egolite` browser** as the primary web search and page-inspection tool.
- Follow citations inside secondary articles all the way to the original source page, PDF, or dataset in `egolite` browser before recording a claim in `claims.csv`.
- Capture exact source URLs, publication dates, page/section headers, and screenshots/extracts directly from the visited page.

## 2. Multi-Platform Extraction (When Required): `Agent-Reach`

When research or media scouting requires structured search or extraction across social/video/code platforms (such as YouTube transcripts/metadata, X/Twitter threads, Reddit discussions, GitHub repositories, Bilibili, etc.) without paid API keys:

- **Use `Agent-Reach`** ([github.com/Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)).
- Run `agent-reach doctor` first if environment/channel health is uncertain.
- Use `Agent-Reach` when:
  - Pulling YouTube video metadata, channel listings, or transcripts/subtitles for primary-source quotes or reference checks.
  - Extracting public X/Twitter threads, Reddit posts, or GitHub evidence that `egolite` browser alone cannot bulk-extract cleanly.
  - Cross-checking public commentary or primary announcements across multiple platforms.

## 3. Verification & Honesty Rules

- **Never fabricate URLs, quotes, or timestamps.** Every claim in `claims.csv` must come from an inspected `egolite` browser session or `Agent-Reach` output.
- **No scraping bypasses:** If a target site is gated by a CAPTCHA or login wall you do not have authorized access to, stop and log the gap rather than bypassing controls.
- **Rights check:** Finding a clip or image via `egolite` browser or `Agent-Reach` does not grant reuse rights. Log its URL, creator, and license basis in `licenses.csv` before marking it ready.
