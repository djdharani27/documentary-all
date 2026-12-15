"""Validate the ytall skill package: frontmatter, links, 7 phases, 5 specialist skills, and offline HTML assets.
Usage: python scripts/validate_skill.py [skill_root]
"""
from pathlib import Path
import re
import sys


def validate(root: Path):
    errors = []
    entry = root / "SKILL.md"
    if not entry.is_file():
        return ["Missing root SKILL.md"]

    text = entry.read_text(encoding="utf-8-sig")
    match = re.match(r"^---\s*\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        errors.append("SKILL.md requires YAML frontmatter")
    else:
        fm = match.group(1)
        if not re.search(r"^name:\s*ytall\s*$", fm, re.M):
            errors.append("SKILL.md frontmatter name must be 'ytall'")
        if not re.search(r"^description:\s*\S", fm, re.M):
            errors.append("Missing frontmatter field: description")

    for name in ("craft-grammar.md", "palette-and-layout.md", "engineering-and-qa.md"):
        if not (root / "references" / name).is_file():
            errors.append("Missing reference: " + name)

    for name in ("scriptwriting.md", "editing.md", "audio.md", "vfx.md", "motion.md", "infographics.md"):
        if not (root / "skills" / name).is_file():
            errors.append("Missing specialist skill: " + name)

    for name in (
        "01-research.md", "02-story-and-shots.md", "03-voice-and-timing.md",
        "04-media-and-proof.md", "05-graphics-and-3d.md", "06-storyboard.md", "07-mix-and-render.md",
    ):
        if not (root / "phases" / name).is_file():
            errors.append("Missing phase: " + name)

    queue = [entry]
    seen = set()
    while queue:
        file = queue.pop()
        if file in seen:
            continue
        seen.add(file)
        content = file.read_text(encoding="utf-8-sig")
        for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", content):
            target = target.strip().strip("<>")
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            linked = (file.parent / target).resolve()
            if not linked.is_relative_to(root):
                errors.append(f"{file.relative_to(root)}: nonportable link {target}")
            elif not linked.exists():
                errors.append(f"{file.relative_to(root)}: broken link {target}")
            elif linked.suffix.lower() == ".md":
                queue.append(linked)
        for token in ("TODO:", "TBD:", "[INSERT ", "<YOUR_"):
            if token in content:
                errors.append(f"{file.relative_to(root)}: unfinished scaffold {token}")

    palette_doc = root / "references" / "palette-and-layout.md"
    if palette_doc.exists():
        content = palette_doc.read_text(encoding="utf-8")
        for token in ("Clean Editorial", "Dark Analytical", "Archival & Industrial", "Warm Editorial"):
            if token not in content:
                errors.append("Palette doc missing style profile: " + token)

    for asset_name in ("graphic-demo.html", "scene-kit.html"):
        asset = root / "assets" / asset_name
        if not asset.is_file():
            errors.append(f"Missing assets/{asset_name}")
            continue
        html = asset.read_text(encoding="utf-8")
        for token in ("window.renderAt", "window.ready"):
            if token.lower() not in html.lower():
                errors.append(f"{asset_name} missing {token}")
        if re.search(r'(?:src|href)=["\']https?://', html):
            errors.append(f"{asset_name} contains a remote dependency")
        if asset_name == "scene-kit.html":
            if "window.renderAt = function(tSeconds)" not in html:
                errors.append("scene-kit.html must expose 1-arg window.renderAt(tSeconds)")
            if "playBtn.addEventListener" not in html:
                errors.append("scene-kit.html #play-btn missing click handler")

    return errors


if __name__ == "__main__":
    root = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]).resolve()
    failures = validate(root)
    for failure in failures:
        print("FAIL:", failure)
    if failures:
        sys.exit(1)
    print("PASS: ytall frontmatter, 7 phases, 5 specialist skills, references, and offline HTML assets valid.")
