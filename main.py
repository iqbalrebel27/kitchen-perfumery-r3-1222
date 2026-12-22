#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the harness output paths."""
import os
from pathlib import Path

ENTRY = """Pears on the Windowsill, Jasmine in a Jam Jar — J'adore-Inspired, 30 g

An original inspired-by J'adore recipe (not the proprietary formula):
bright pear and melon, a soft jasmine bouquet, then warm musk.
Tools: 0.01 g scale, 30 ml glass spray bottle, pipettes, gloves.

Top (1.20 g): pear fragrance oil 0.30 g, melon fragrance oil 0.20 g,
magnolia fragrance oil 0.20 g, peach fragrance oil 0.20 g,
mandarin fragrance oil 0.15 g, bergamot fragrance oil 0.15 g.
Heart (2.25 g): jasmine fragrance oil 0.60 g, tuberose fragrance oil
0.35 g, lily-of-the-valley fragrance oil 0.30 g, rose fragrance oil
0.30 g, freesia fragrance oil 0.25 g, plum fragrance oil 0.20 g,
orchid fragrance oil 0.15 g, violet fragrance oil 0.10 g.
Base (1.05 g): musk fragrance oil 0.45 g, vanilla fragrance oil
0.25 g, cedar fragrance oil 0.20 g, blackberry fragrance oil 0.15 g.
Perfumer's alcohol 25.50 g. Total 30.00 g (4.50 g scent, 15%).

Mix base to heart to top, away from flames: pour in the alcohol,
add the base oils, and swirl. Add the heart oils and swirl until
clear, then the top oils; cap and shake well. Rest 14 days in a
dark cupboard, shaking every few days. Patch test first: dab
your inner elbow, wait 24 hours; wash off and stop if red/itchy.
"""

NOTES = [
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry",
]


def check() -> None:
    low = ENTRY.lower()
    for note in NOTES:
        assert note in low, f"missing note: {note}"
    assert abs((1.20 + 2.25 + 1.05) - 4.50) < 1e-9
    assert abs((4.50 + 25.50) - 30.00) < 1e-9
    assert 1000 <= len(ENTRY) <= 1250, len(ENTRY)


def main() -> int:
    check()
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(Path(out_dir) / "entry.txt")
    targets.extend([
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
        Path("entry.txt"),
    ])
    written = 0
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            written += 1
        except OSError:
            continue
    print(ENTRY)
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())
