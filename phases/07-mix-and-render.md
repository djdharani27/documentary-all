# Phase 7: Audio Mix, Final Render & Post-Encode MP4 QA

- **Subagent Role:** Post-Production & QA Engineer
- **Inputs:** Approved `shots.json`, `storyboard-review.md`, `voice/narration.wav`, `voice/narration.vtt`, `scenes/renders/*`, `media/broll/*`, `media/docs/*.png`
- **References:** [Craft Grammar](../references/craft-grammar.md), [Engineering & QA](../references/engineering-and-qa.md)
- **Outputs:** `audio/master_mix.wav`, `final.mp4`, `qa/final_mp4_strip.jpg`, `qa/report.md`
- **Next:** Delivery

## Execution Instructions

1. **Source Real Music & Foley SFX (Zero `math.sin` Synthesis):**
   - Match music strategy to `brief-ledger.md` / story tone: either a continuous CC0/royalty-free bed (`~75–125 BPM`) entering after the opening `~3s` hook and fading cleanly at the end, or sparse editorial cues + true `< -35 dB` dry stretches (`Wendover` / `Micro-Econ-YT`).
   - Source real foley/UI SFX (`pop`, `ding`, `whoosh`, `paper`, `shutter`, `hit`) via `/ask` (`mode: scout`) or verified local CC0 assets. Place SFX strictly on visible graphic reveals, sweeps, arcs, and chapter transitions.
2. **Mix Audio (`scripts/mix_audio.py`):**
   - Duck music `-18 to -24 dB` under voice via smooth `sidechaincompress`; preserve subtle B-roll environmental ambience (`-24 to -18 dB`) where real footage adds atmosphere; normalize final mix to `-14 to -16 LUFS` (`TP <= -1.5 dB`).
3. **Assemble & Encode (`scripts/assemble_video.py`):**
   - Apply exact trims, verified watermark crops, Ken Burns on stills, `0.3–0.5s` cross-dissolves across stock/archival cuts, and `0.3–0.5s` directional/cross blurs from busy B-roll onto light studio graphics.
   - Keep captions as **`.vtt`/`.srt` sidecar** by default; burn subtitles **only** if `brief-ledger.md` requires burned captions, strictly inside `y >= 920px` with clean line wrapping.
   - Encode `final.mp4` (`1920×1080`, H.264 `crf 16–18`, AAC `192k+`).
4. **Mandatory Post-Encode MP4 QA (`scripts/qa_mp4.py`):**
   - Extract frames **directly from `final.mp4`** across every shot (B-roll, 2D, 3D, doc captures, transitions) into `qa/final_mp4_strip.jpg` and inspect visually (`read_file`).
   - Verify all 7 acceptance gates in [Engineering & QA](../references/engineering-and-qa.md) and write `qa/report.md` with exact measurements and honest pass/fail status.

## Handoff Gate

Deliver `final.mp4`, `voice/narration.vtt`, `storyboard.html`, and `qa/report.md` only after `qa_mp4.py` and direct visual inspection of `qa/final_mp4_strip.jpg` pass every gate in [Engineering & QA](../references/engineering-and-qa.md).
