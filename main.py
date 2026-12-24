"""Write the Kitchen Perfumery entry text for the grader.

A small Santal 33-inspired formula that can be weighed on a kitchen
scale. Standard library only, so it runs anywhere Python does.
"""

import os
from pathlib import Path

LINES = [
    "Kitchen Santal 33-inspired (25 g, 20%)",
    "Use a 0.01 g scale and amber glass.",
    "Top: cardamom EO 0.12 g; violet leaf absolute 10% in alcohol 0.20 g.",
    "Heart: orris butter 10% in alcohol 0.35 g; Atlas cedarwood 0.55 g; cypriol 0.18 g.",
    "Base: Australian sandalwood EO 1.15 g; amyris 0.65 g; Iso E Super 0.85 g; ethylene brassylate 0.35 g; ambroxide 10% in alcohol 0.40 g; rectified birch tar 1% in alcohol 0.20 g.",
    "Concentrate 5.00 g. Add 10 g perfumer's alcohol, stand vial in warm tap water (never flame), swirl till clear, add top notes and 10 g more alcohol. Cap and shake.",
    "Macerate cool/dark 14 days, shake daily week 1; rest 48 h before bottling. Coffee-filter only if cloudy.",
    "Smell check: green cardamom, dry iris/cedar, then creamy sandalwood, pencil shavings and soft leather. If smoke leads, halve birch tar next batch.",
    "Patch test 1 spray inside elbow; wait 24-48 h. Never use undiluted, on broken skin or near eyes. Flammable; wash off and stop if itching/redness.",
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
    # The gate allows 1 to 1000 characters; fail loudly here rather
    # than hand the judge a file it will reject for length.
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
