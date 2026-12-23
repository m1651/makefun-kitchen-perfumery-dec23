"""Write a concise DIY fragrance formula inspired by Santal 33."""

import os

ENTRY_TEXT = """Santal 33-inspired perfume (not the original)
10.00 g concentrate; weigh to 0.01 g.
TOP: cardamom oil 0.35 g; violet leaf abs., 10% in DPG, 0.40 g.
HEART: alpha-isomethyl ionone (iris-violet) 0.75 g; Hedione 1.00 g; cypriol (papyrus smoke) 0.40 g.
BASE: Iso E Super 2.00 g; Polysantol (sandalwood) 1.75 g; sandalwood oil 0.90 g; Virginia cedarwood 0.90 g; isobutyl quinoline, 10% in DPG (leather), 0.25 g; Ambrox Super 0.30 g; ethylene brassylate musk 1.00 g.
Total 10.00 g; creamy sandalwood-led, violet opening, cedar-leather drydown.
METHOD: Add base, heart, top to amber vial; stir clear, cap, rest 7 days dark. Dilute 15% EDP: 1.50 g concentrate + 8.50 g perfumer's alcohol (SDA 40B). Macerate 3-4 weeks cool/dark, shake every few days; filter if cloudy.
SAFETY: Follow supplier SDS/IFRA limits; never use 10% materials neat. Patch-test finished spray, pea-sized amount on inner forearm; wait 24-48 h, stop if red/itchy. Avoid eyes/broken skin; keep from flames.
"""


def main() -> None:
    """Write the entry to /output, falling back to ./output locally."""
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY_TEXT)
            os.chmod(path, 0o644)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
