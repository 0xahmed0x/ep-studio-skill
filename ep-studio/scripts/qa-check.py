#!/usr/bin/env python3
"""Check an ep-studio output folder. Stdlib only.

Usage: python3 qa-check.py <ep-folder>
Exits 0 when every required file exists, is non-empty, and the cover is a
real PNG or JPEG. Prints one PASS/FAIL line per check plus a summary.
"""
import json
import sys
from pathlib import Path

REQUIRED = ["brief.json", "lyrics.md", "cover.png", "song.mp3", "teaser.mp4"]

MAGIC = {
    "png": bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A]),
    "jpeg": bytes([0xFF, 0xD8, 0xFF]),
}


def check_cover(path):
    """True when the file starts with a PNG or JPEG magic number."""
    head = path.read_bytes()[:8]
    return head.startswith(MAGIC["png"]) or head.startswith(MAGIC["jpeg"])


def main(folder):
    root = Path(folder)
    lines = []
    failed = 0
    for name in REQUIRED:
        path = root / name
        if not path.is_file():
            lines.append(f"FAIL {name}: missing")
            failed += 1
        elif path.stat().st_size == 0:
            lines.append(f"FAIL {name}: empty file")
            failed += 1
        else:
            lines.append(f"PASS {name}: {path.stat().st_size} bytes")
    cover = root / "cover.png"
    if cover.is_file() and cover.stat().st_size > 0:
        if check_cover(cover):
            lines.append("PASS cover.png: valid PNG/JPEG header")
        else:
            lines.append("FAIL cover.png: not a PNG or JPEG file")
            failed += 1
    brief = root / "brief.json"
    if brief.is_file() and brief.stat().st_size > 0:
        try:
            data = json.loads(brief.read_text())
            title = data.get("title", "?")
            lines.append(f'PASS brief.json: parses, title "{title}"')
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            lines.append(f"FAIL brief.json: invalid JSON ({exc})")
            failed += 1
    lyrics = root / "lyrics.md"
    if lyrics.is_file() and lyrics.stat().st_size > 0:
        text = lyrics.read_text(errors="ignore")
        sections = [s for s in ("[Verse]", "[Chorus]") if s in text]
        if sections:
            lines.append(f"PASS lyrics.md: has {' + '.join(sections)}")
        else:
            lines.append("FAIL lyrics.md: no [Verse] or [Chorus] section")
            failed += 1
    print("\n".join(lines))
    print(f"{'FAIL' if failed else 'PASS'}: {len(REQUIRED) - failed}/{len(REQUIRED)} files ok")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 qa-check.py <ep-folder>", file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
