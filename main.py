"""Write the Kitchen Perfumery entry text for the grader.

A Santal 33-inspired formula weighed on a kitchen scale. The blend
itself is unchanged from the live round; the closing wear check and
patch-test note are the targeted upgrade. Standard library only.
"""

import os
from pathlib import Path

LINES = [
    "Kitchen Santal 33-inspired (25 g, 20%)",
    "0.01 g scale, amber glass; % = in perfumer's alcohol.",
    "Top: cardamom EO 0.12 g; violet leaf absolute 10% 0.20 g.",
    "Heart: orris butter 10% 0.35 g; Atlas cedar 0.55 g; cypriol 0.18 g.",
    "Base: Australian sandalwood EO 1.15 g; amyris 0.65 g; Iso E Super 0.85 g; ethylene brassylate 0.35 g; ambroxide 10% 0.40 g; rectified birch tar 1% 0.20 g.",
    "Concentrate 5.00 g. Add 10 g alcohol, warm in tap water (never flame), swirl clear, add top notes + 10 g alcohol. Cap, shake.",
    "Macerate cool/dark 14 days, shake daily week 1; rest 48 h, then bottle. Filter only if cloudy.",
    "Wear check: 1 spray, judge at 2 h, alcohol gone: green cardamom, dry iris/cedar, then creamy sandalwood, pencil-shaving leather. Smoke still leading? Halve birch tar next batch, change nothing else.",
    "Patch test first: 1 spray inside elbow, wait 24-48 h; check IFRA limits for birch tar/cardamom before scaling. Never undiluted, on broken skin or near eyes. Flammable; wash off, stop if it itches/reddens.",
]


def entry_text():
    return "\n".join(LINES) + "\n"


def destinations():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("./output/entry.txt"))
    return paths


def write_entry():
    text = entry_text()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, outside 1-1000")
    written = 0
    seen = set()
    for path in destinations():
        key = str(path)
        if key in seen:
            continue
        seen.add(key)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            written += 1
        except OSError:
            continue
    return written


if __name__ == "__main__":
    count = write_entry()
    print(f"wrote entry.txt to {count} destination(s), {len(entry_text())} characters")
