import os
from pathlib import Path

ENTRY = """Kitchen Santal 33-inspired (25 g, 20%)
0.01 g scale, amber glass; % = in perfumer's alcohol.
Top: cardamom EO 0.12 g; violet leaf absolute 10% 0.20 g.
Heart: orris butter 10% 0.35 g; Atlas cedar 0.55 g; cypriol 0.18 g.
Base: Australian sandalwood EO 1.15 g; amyris 0.65 g; Iso E Super 0.85 g; ethylene brassylate 0.35 g; ambroxide 10% 0.40 g; rectified birch tar 1% 0.20 g.
Concentrate 5.00 g. Add 10 g alcohol, warm in tap water (never flame), swirl clear, add top notes + 10 g alcohol. Cap, shake.
Macerate cool/dark 14 days, shake daily week 1; rest 48 h, then bottle. Filter only if cloudy.
Wear check: 1 spray, judge at 2 h, alcohol gone: green cardamom, dry iris/cedar, then creamy sandalwood, pencil-shaving leather. Smoke still leading? Halve birch tar next batch, change nothing else.
Patch test first: 1 spray inside elbow, wait 24-48 h; check IFRA limits for birch tar/cardamom before scaling. Never undiluted, on broken skin or near eyes. Flammable; wash off, stop if it itches/reddens."""


def write_entry():
    text = ENTRY + "\n"
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(Path(out_dir) / "entry.txt")
    targets.append(Path("/output/entry.txt"))
    targets.append(Path("output/entry.txt"))
    seen = set()
    for target in targets:
        # Dedupe equivalent paths (e.g. MAKEFUN_OUTPUT_DIR=./output)
        # so the same file is not written twice.
        key = os.path.normcase(os.path.abspath(target))
        if key in seen:
            continue
        seen.add(key)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
