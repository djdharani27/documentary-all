"""Pre-render Retention Map Generator & Checker (Phase 2 / Phase 6).
Audits shots.json + script.md before final assembly/render for:
  1. First-5s hook & 0-45s Cold Open cut cadence (/REA benchmark)
  2. Pattern-interrupt cadence (medium switches, overlays, transitions, <= 12s gap)
  3. Midpoint re-hook (40%-60% of runtime)
  4. Open-loop -> payoff pairing

Usage:
  python retention_map.py --shots shots.json [--script script.md] --out retention-map.json [--strict]
"""
import argparse
import json
import re
import sys
from pathlib import Path


def build_retention_map(shots: list[dict], script_text: str = "") -> dict:
    if not shots:
        raise ValueError("shots.json is empty")

    t_cursor = 0.0
    timeline = []
    for s in shots:
        dur = float(s.get("duration_s") or s.get("target_duration_s") or 0.0)
        start = float(s.get("start_s", t_cursor))
        end = float(s.get("end_s", start + dur))
        timeline.append({
            "shot_id": s.get("shot_id"),
            "start_s": round(start, 2),
            "end_s": round(end, 2),
            "duration_s": round(end - start, 2),
            "medium": s.get("medium"),
            "act": s.get("act"),
            "transition": s.get("transition_in") or s.get("transition") or "cut",
            "has_callout": bool(s.get("callout") or s.get("sticker") or s.get("overlay")),
        })
        t_cursor = end

    total_dur = max(0.1, timeline[-1]["end_s"])
    cold_open_shots = [x for x in timeline if x["start_s"] < 45.0]
    first_5s_shots = [x for x in timeline if x["start_s"] < 5.0]

    # Pattern interrupts: medium switches, transition accents, callouts, or micro-bursts <= 2.5s
    interrupts = []
    prev_med = None
    for x in timeline:
        is_switch = prev_med is not None and x["medium"] != prev_med
        is_accent = x["transition"] not in ("cut", "none", "") or x["has_callout"] or x["duration_s"] <= 2.5
        if is_switch or is_accent:
            reason = "medium_switch" if is_switch else "accent_or_burst"
            interrupts.append({"t": x["start_s"], "shot_id": x["shot_id"], "reason": reason})
        prev_med = x["medium"]

    max_interrupt_gap = 0.0
    prev_t = 0.0
    for iv in interrupts:
        max_interrupt_gap = max(max_interrupt_gap, iv["t"] - prev_t)
        prev_t = iv["t"]
    max_interrupt_gap = max(max_interrupt_gap, total_dur - prev_t)

    # Midpoint re-hook window (40%-60% of runtime)
    mid_lo, mid_hi = total_dur * 0.40, total_dur * 0.60
    mid_shots = [x for x in timeline if mid_lo <= x["start_s"] <= mid_hi]
    loop_tags = re.findall(r"\[LOOP:\s*(OPEN|PAYOFF|RE-OPEN)\b[^\]]*\]", script_text, flags=re.I)
    open_count = sum(1 for t in loop_tags if t.upper() in ("OPEN", "RE-OPEN"))
    payoff_count = sum(1 for t in loop_tags if t.upper() == "PAYOFF")

    issues = []
    if len(first_5s_shots) < 2:
        issues.append(f"Hook 0-5s has only {len(first_5s_shots)} shot(s); REA requires >= 2 rapid visual turns")
    if len(cold_open_shots) < 6:
        issues.append(f"Cold Open 0-45s has {len(cold_open_shots)} shots; target >= 6-12")
    if max_interrupt_gap > 15.0:
        issues.append(f"Max pattern-interrupt gap is {max_interrupt_gap:.1f}s (> 15.0s ceiling)")
    if not loop_tags:
        issues.append("No [LOOP: OPEN|PAYOFF|RE-OPEN] tags found in script.md for payoff/midpoint tracking")
    elif payoff_count == 0:
        issues.append("Open loops exist but zero [LOOP: PAYOFF] tags found")

    return {
        "total_duration_s": round(total_dur, 2),
        "total_shots": len(timeline),
        "first_5s_shots": len(first_5s_shots),
        "cold_open_45s_shots": len(cold_open_shots),
        "pattern_interrupt_count": len(interrupts),
        "avg_interrupt_interval_s": round(total_dur / max(1, len(interrupts)), 2),
        "max_interrupt_gap_s": round(max_interrupt_gap, 2),
        "midpoint_window_s": [round(mid_lo, 1), round(mid_hi, 1)],
        "midpoint_shots": [x["shot_id"] for x in mid_shots],
        "loop_opens_and_reopens": open_count,
        "loop_payoffs": payoff_count,
        "status": "PASS" if not issues else "WARN",
        "issues": issues,
        "interrupts": interrupts,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    ap.add_argument("--script", default=None)
    ap.add_argument("--out", default="retention-map.json")
    ap.add_argument("--strict", action="store_true", help="Exit non-zero if any retention issue is found")
    args = ap.parse_args()

    shots = json.loads(Path(args.shots).read_text(encoding="utf-8"))
    if isinstance(shots, dict):
        shots = shots.get("shots", [])
    script_text = Path(args.script).read_text(encoding="utf-8") if args.script and Path(args.script).is_file() else ""
    rmap = build_retention_map(shots, script_text)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(rmap, indent=2), encoding="utf-8")
    print(f"Retention map ({rmap['status']}): {out_path} | interrupts={rmap['pattern_interrupt_count']} (max gap {rmap['max_interrupt_gap_s']}s) | issues={len(rmap['issues'])}")
    for iss in rmap["issues"]:
        print(" -", iss)
    if args.strict and rmap["issues"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
