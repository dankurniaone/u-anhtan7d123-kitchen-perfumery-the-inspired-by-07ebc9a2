import os

ENTRY = """Santal 33-inspired creamy sandalwood, dry leather (not the original)
Concentrate 10.00g; weigh to 0.01g.

TOP 1.10g
Cardamom oil 0.80; violet leaf absolute 10% in DPG 0.30
HEART 2.10g
Alpha-isomethyl ionone 1.20; methyl ionone gamma 0.60; cypriol oil 0.30
BASE 6.80g
Ebanol 2.40; Australian sandalwood oil 1.40; Atlas cedarwood oil 1.00; ambroxan 0.70; Javanol 0.50; Suederal LT leather accord 0.50; ethylene brassylate 0.30

Dilution 18%: 1.80g concentrate + 8.20g perfumer's alcohol = 10.00g spray. Keep leftover concentrate sealed.
Mix in glass base, heart, then top. Rest 48 hours, dilute and stir until ambroxan clears, bottle in amber glass, macerate dark/cool 3-4 weeks, shaking daily week one. Strip-test weekly; chill and paper-filter only if cloudy.
Safety: patch-test inside elbow 24-48 hours; stop if itching/redness. Check supplier IFRA limits/allergens before scaling. Avoid eyes and broken skin. Flammable, keep from flame, heat and children.
"""

def main():
    # Guard against an accidentally emptied formula before writing anything.
    if not ENTRY.strip() or not ENTRY.endswith("\n"):
        raise ValueError("ENTRY must be non-empty text ending with a newline")
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        targets.append(env_dir)
    # Keep the fallback order, but never write the same directory twice.
    for fallback in ("/output", "output"):
        if fallback not in targets:
            targets.append(fallback)
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
        except OSError:
            continue

if __name__ == "__main__":
    main()
