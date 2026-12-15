"""Sample actual decoded frames for both the edit board and the delivery report."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from PIL import Image, ImageDraw, ImageFont

from timeline import frame, stamp


def landmarks(s):
    # The reveal and the final state both need to be seen. Never substitute EOF for a missing shot.
    a = s["start_frame"] + s["transition_frames"]
    b = s["end_frame"] - 1
    focal = (a + b) // 2
    if s.get("reveal_s") is not None:
        focal = s["start_frame"] + frame(s["reveal_s"], s["fps"])
        if not a <= focal <= b:
            raise ValueError(f"{s['shot_id']}: reveal outside the clear part of the shot")
    return a, focal, b


def sample(video: Path, indexes, width=640):
    indexes = sorted(set(indexes))
    if not indexes or indexes[0] < 0:
        raise ValueError("Expected at least one valid frame number")
    with TemporaryDirectory(prefix="ytall-frames-") as tmp:
        d = Path(tmp)
        select = "+".join(f"eq(n\\,{idx})" for idx in indexes)
        script = d / "sample.ffgraph"
        script.write_text(f"select={select},scale={width}:-2:flags=lanczos,setsar=1", encoding="utf-8")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-xerror", "-i", str(video),
                        "-filter_script:v", str(script), "-an", "-fps_mode", "passthrough",
                        "-q:v", "2", "-frames:v", str(len(indexes)), str(d / "%06d.jpg")],
                       check=True)
        results = {}
        for i, idx in enumerate(indexes, 1):
            src = d / f"{i:06d}.jpg"
            if not src.exists():
                raise ValueError(f"Missing requested decoded frame {idx} in {video.name}")
            results[idx] = src.read_bytes()
        return results


def sheet(video: Path, cut, dest: Path, frames_dir=None):
    """Three samples per interval. Also keep the exact JPEGs for phone-size review."""
    from io import BytesIO

    dest.parent.mkdir(parents=True, exist_ok=True)
    if frames_dir:
        frames_dir.mkdir(parents=True, exist_ok=True)
    requests = [(s["shot_id"], landmarks(s)) for s in cut]
    frames = sample(video, [idx for _, group in requests for idx in group])
    # Multiple sheets prevent oversize JPEGs on long documentaries.
    pages = []
    fps = cut[0]["fps"]
    per_page = 60
    for page, pos in enumerate(range(0, len(cut), per_page), 1):
        block = requests[pos:pos + per_page]
        strip = Image.new("RGB", (3 * 398, 256 * len(block)), "#131718")
        draw = ImageDraw.Draw(strip)
        font = ImageFont.load_default(size=15)
        for row, (sid, group) in enumerate(block):
            for col, idx in enumerate(group):
                x, y = 398 * col + 7, row * 256 + 8
                with Image.open(BytesIO(frames[idx])) as im:
                    strip.paste(im.resize((384, 216), Image.Resampling.LANCZOS), (x, y))
                if frames_dir:
                    (frames_dir / f"{sid}-{col + 1}.jpg").write_bytes(frames[idx])
                draw.text((x, y + 222), f"{sid}    {stamp(idx/fps)}    f{idx}",
                          font=font, fill="#e6eae9")
        target = dest if page == 1 else dest.with_name(f"{dest.stem}-{page}{dest.suffix}")
        strip.save(target, quality=90)
        pages.append(target)
    return frames, pages
