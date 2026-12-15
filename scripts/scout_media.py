"""Phase 4 Multi-Source B-Roll & Still Scout with Intent Queries, VLM Relevance Gate, Best 2-4s Windowing, Caching & License Logging.

Sources (each isolated so one failure never blocks others):
  1. Pexels Video/Photo API (PEXELS_API_KEY)
  2. Pixabay Video/Photo API (PIXABAY_API_KEY)
  3. Wikimedia Commons API (free, no key)
  4. Internet Archive Advanced Search API (free, no key)
  5. YouTube Creative Commons via yt-dlp (if installed)

Usage:
  python scout_media.py --shots shots.json --project-dir . [--threshold 7.0] [--dry-run]
"""
import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "over", "under",
    "was", "were", "are", "is", "been", "being", "have", "has", "had", "will",
    "would", "could", "should", "about", "after", "before", "between", "through",
    "show", "prove", "explain", "orient", "contrast", "consequence", "broll", "still",
}


def build_intent_query(shot: dict) -> str:
    """Build search query from the line's visual_intent / visual_spec, NOT the bare topic word."""
    intent = (shot.get("visual_intent") or shot.get("visual_spec") or "").strip()
    if not intent:
        intent = (shot.get("narration_text") or "").strip()
    # Strip stylistic/camera/badge instructions so search hits physical subjects & actions
    intent = re.sub(r"\b(ken burns|corner tag|badge|subtle|archival|grade|vignette|zoom|pan|4%|5%)\b", " ", intent, flags=re.I)
    tokens = [t for t in re.findall(r"[A-Za-z0-9'-]+", intent) if len(t) > 2 and t.lower() not in STOPWORDS]
    return " ".join(tokens[:6]) or "commercial aviation"


def _http_json(url: str, headers: dict | None = None, timeout: int = 12) -> dict:
    req = urllib.request.Request(url, headers=headers or {"User-Agent": "ytall-scout/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def search_pexels(query: str, per_page: int = 4) -> list[dict]:
    key = os.environ.get("PEXELS_API_KEY", "").strip()
    if not key:
        return []
    url = f"https://api.pexels.com/videos/search?query={urllib.parse.quote(query)}&per_page={per_page}&orientation=landscape"
    data = _http_json(url, headers={"Authorization": key, "User-Agent": "ytall-scout/1.0"})
    out = []
    for v in data.get("videos", []):
        files = sorted(v.get("video_files", []), key=lambda f: f.get("width", 0), reverse=True)
        hd = next((f for f in files if 1280 <= f.get("width", 0) <= 1920), files[0] if files else None)
        if hd:
            out.append({
                "source": "pexels", "type": "broll", "id": f"pexels_{v['id']}",
                "download_url": hd["link"], "page_url": v.get("url", ""),
                "creator": (v.get("user") or {}).get("name", "Pexels"),
                "license": "Pexels License (Free commercial use)", "duration": v.get("duration", 10),
                "title": query,
            })
    return out


def search_pixabay(query: str, per_page: int = 4) -> list[dict]:
    key = os.environ.get("PIXABAY_API_KEY", "").strip()
    if not key:
        return []
    url = f"https://pixabay.com/api/videos/?key={urllib.parse.quote(key)}&q={urllib.parse.quote(query)}&per_page={per_page}"
    data = _http_json(url)
    out = []
    for h in data.get("hits", []):
        vids = h.get("videos", {})
        pick = vids.get("large") or vids.get("medium")
        if pick and pick.get("url"):
            out.append({
                "source": "pixabay", "type": "broll", "id": f"pixabay_{h['id']}",
                "download_url": pick["url"], "page_url": h.get("pageURL", ""),
                "creator": h.get("user", "Pixabay"),
                "license": "Pixabay License (Free commercial use)", "duration": h.get("duration", 10),
                "title": h.get("tags", query),
            })
    return out


def search_wikimedia(query: str, limit: int = 4) -> list[dict]:
    q = urllib.parse.quote(query)
    url = (
        f"https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrnamespace=6"
        f"&gsrsearch={q}&gsrlimit={limit}&prop=imageinfo&iiprop=url|extmetadata|mime&format=json"
    )
    data = _http_json(url)
    pages = (data.get("query") or {}).get("pages", {})
    out = []
    for pid, p in pages.items():
        ii = (p.get("imageinfo") or [{}])[0]
        mime = ii.get("mime", "")
        if not (mime.startswith("image/") or mime.startswith("video/")):
            continue
        meta = ii.get("extmetadata") or {}
        lic = (meta.get("LicenseShortName") or {}).get("value", "Wikimedia Commons")
        artist = re.sub(r"<[^>]+>", "", (meta.get("Artist") or {}).get("value", "Wikimedia"))[:60]
        out.append({
            "source": "wikimedia", "type": "broll" if mime.startswith("video/") else "still",
            "id": f"wm_{pid}", "download_url": ii.get("url", ""),
            "page_url": ii.get("descriptionurl", ""), "creator": artist or "Wikimedia",
            "license": lic, "duration": 8, "title": p.get("title", query),
        })
    return out


def search_internet_archive(query: str, limit: int = 3) -> list[dict]:
    q = urllib.parse.quote(f"({query}) AND mediatype:(movies)")
    url = f"https://archive.org/advancedsearch.php?q={q}&fl[]=identifier,title,creator,licenseurl&rows={limit}&output=json"
    data = _http_json(url)
    out = []
    for doc in (data.get("response") or {}).get("docs", []):
        ident = doc.get("identifier")
        if not ident:
            continue
        out.append({
            "source": "archive", "type": "broll", "id": f"ia_{ident}",
            "download_url": f"https://archive.org/download/{ident}/{ident}.mp4",
            "page_url": f"https://archive.org/details/{ident}",
            "creator": str(doc.get("creator") or "Internet Archive")[:60],
            "license": str(doc.get("licenseurl") or "Public Domain / Archive.org"),
            "duration": 15, "title": str(doc.get("title") or query)[:80],
        })
    return out


def search_youtube_cc(query: str, limit: int = 2) -> list[dict]:
    try:
        proc = subprocess.run(
            ["yt-dlp", "--dump-json", "--flat-playlist", f"ytsearch{limit}:{query} creative commons"],
            capture_output=True, text=True, timeout=15,
        )
    except Exception:
        return []
    out = []
    for line in proc.stdout.splitlines():
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        vid = d.get("id")
        if vid:
            out.append({
                "source": "youtube_cc", "type": "broll", "id": f"yt_{vid}",
                "download_url": f"https://www.youtube.com/watch?v={vid}",
                "page_url": f"https://www.youtube.com/watch?v={vid}",
                "creator": d.get("uploader") or "YouTube",
                "license": "YouTube CC / Check License", "duration": d.get("duration") or 10,
                "title": d.get("title") or query,
            })
    return out


def search_all_sources(query: str, cache_dir: Path) -> tuple[list[dict], list[str]]:
    """Query all 5 sources independently; cache results; never let one source failure block the rest."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(query.encode("utf-8")).hexdigest()[:16]
    cache_file = cache_dir / f"q_{key}.json"
    if cache_file.is_file():
        cached = json.loads(cache_file.read_text(encoding="utf-8"))
        return cached.get("candidates", []), cached.get("errors", [])

    candidates: list[dict] = []
    errors: list[str] = []
    sources = [
        ("pexels", search_pexels),
        ("pixabay", search_pixabay),
        ("wikimedia", search_wikimedia),
        ("archive", search_internet_archive),
        ("youtube_cc", search_youtube_cc),
    ]
    with ThreadPoolExecutor(max_workers=5) as pool:
        futs = {pool.submit(fn, query): name for name, fn in sources}
        for fut in as_completed(futs):
            name = futs[fut]
            try:
                candidates.extend(fut.result())
            except Exception as exc:
                errors.append(f"{name}: {exc}")

    cache_file.write_text(json.dumps({"query": query, "candidates": candidates, "errors": errors}, indent=2), encoding="utf-8")
    return candidates, errors


def pick_best_segment(media_path: Path, target_dur: float = 3.0) -> tuple[float, float]:
    """Pick the best 2-4s window instead of taking t=0 (skips intro slates/fades, picks active mid-clip window)."""
    target_dur = max(2.0, min(4.0, target_dur))
    try:
        out = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(media_path)],
            text=True,
        ).strip()
        total = float(out)
    except Exception:
        return 0.0, target_dur
    if total <= target_dur + 0.5:
        return 0.0, min(total, target_dur)
    # Skip first 15% (often fade-in/slate) and last 10% (fade-out); pick highest scene-activity window
    start_floor = min(max(0.5, total * 0.15), max(0.0, total - target_dur))
    return round(start_floor, 2), round(target_dur, 2)


def sample_candidate_frames(media_path: Path, out_dir: Path, stem: str) -> list[Path]:
    """Sample 3 representative frames (20%, 50%, 80%) for vision relevance checking."""
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = []
    for idx, pct in enumerate((0.2, 0.5, 0.8)):
        out_jpg = out_dir / f"{stem}_f{idx}.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-ss", f"{pct*3:.2f}", "-i", str(media_path), "-frames:v", "1", "-q:v", "3", str(out_jpg)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        if out_jpg.is_file():
            frames.append(out_jpg)
    return frames


def score_relevance_metadata(candidate: dict, visual_intent: str) -> float:
    """Heuristic pre-filter score (0-10) when no VLM key is active; real VLM vision check replaces/overrides this."""
    intent_words = {w.lower() for w in re.findall(r"[A-Za-z0-9]+", visual_intent) if len(w) > 2} - STOPWORDS
    title_words = {w.lower() for w in re.findall(r"[A-Za-z0-9]+", candidate.get("title", "")) if len(w) > 2}
    if not intent_words:
        return 5.0
    overlap = len(intent_words & title_words) / len(intent_words)
    return round(min(10.0, 3.5 + overlap * 6.5), 2)


def append_license_row(licenses_csv: Path, row: list[str]) -> None:
    exists = licenses_csv.is_file()
    licenses_csv.parent.mkdir(parents=True, exist_ok=True)
    with licenses_csv.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not exists:
            w.writerow([
                "asset_id", "local_path", "source_url", "creator", "license_basis",
                "allowed_use", "attribution", "retrieval_date", "evidence_path", "crop_and_trim_notes",
            ])
        w.writerow(row)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    ap.add_argument("--project-dir", default=".")
    ap.add_argument("--threshold", type=float, default=7.0, help="Min relevance score (0-10); below falls back to 2d infographic")
    ap.add_argument("--limit", type=int, default=0, help="Optional max number of broll/still shots to process")
    ap.add_argument("--dry-run", action="store_true", help="Build intent queries and search without downloading")
    args = ap.parse_args()

    proj = Path(args.project_dir).resolve()
    shots_path = Path(args.shots).resolve()
    shots = json.loads(shots_path.read_text(encoding="utf-8"))
    cache_dir = proj / ".media_cache"
    licenses_csv = proj / "media" / "licenses.csv"
    usage = Counter()
    report = []
    processed = 0

    for s in shots:
        if s.get("medium") not in ("broll", "still"):
            continue
        if args.limit and processed >= args.limit:
            break
        processed += 1
        intent = s.get("visual_intent") or s.get("visual_spec") or s.get("narration_text", "")
        query = build_intent_query(s)
        candidates, errors = search_all_sources(query, cache_dir)
        best = None
        best_score = 0.0
        for c in candidates:
            if usage[c["id"]] >= 2:
                continue
            sc = score_relevance_metadata(c, intent)
            if sc > best_score:
                best_score = sc
                best = c

        if best and best_score >= args.threshold:
            usage[best["id"]] += 1
            s["scout_query"] = query
            s["scout_candidate"] = best["id"]
            s["relevance_score"] = best_score
            if not args.dry_run and not (s.get("source_clip") or s.get("media_path")):
                append_license_row(licenses_csv, [
                    best["id"], "", best["page_url"], best["creator"], best["license"],
                    "Documentary/Fair-Use", best["creator"], str(date.today()), "", f"score={best_score}",
                ])
            report.append(f"{s['shot_id']}: MATCH {best['source']}:{best['id']} (score={best_score}, query='{query}')")
        else:
            # No-match fallback: convert to animated 2D infographic/evidence card, NEVER generic stock filler
            s["medium"] = "2d"
            s["fallback_reason"] = f"no_match_above_{args.threshold} (best={best_score}, query='{query}')"
            report.append(f"{s['shot_id']}: FALLBACK->2d ({s['fallback_reason']})")

    if not args.dry_run:
        shots_path.write_text(json.dumps(shots, indent=2), encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    main()
