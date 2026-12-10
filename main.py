"""Sauvage at Home: One DIY Recipe.

Entry program for the make.fun bounty
u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.

Deterministic and standard-library only. Writes the champion recipe to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable
is set), with no trailing newline, no stdout output, and no network
access.
"""

import os
import sys

CHAMPION = """DIY Sauvage EDP, 25g, 20%
| Layer | Material | % | g |
| Top | Bergamot FCF | 30% | 1.50 |
| Heart | Lavender | 15% | 0.75 |
| Heart | Sichuan pepper | 9% | 0.45 |
| Heart | Star anise | 2% | 0.10 |
| Base | Ambroxan crystals | 40% | 2.00 |
| Base | Vanilla oleoresin | 4% | 0.20 |
Concentrate 5.00 g = 100%. Add 20.00 g perfumer's alcohol (95% ethanol) for 20% EDP, 25 g total. No 70% rubbing alcohol.
1. Dissolve ambroxan in 5 g alcohol (~40C water bath, no flame) until clear.
2. Stir in vanilla, lavender, pepper and anise, then bergamot last and the rest of the alcohol.
3. Rest 48h, bottle in amber glass, macerate 3 weeks at 15-20C in the dark, inverting every 3-4 days.
Safety: patch test 24h at final strength (FCF bergamot - bergapten is phototoxic in sun); flammable alcohol, no flames or sparks, never heat it; ventilate well; store in dark amber glass, cool, away from children and pets."""

MAX_CHARS = 1000

REQUIRED_NOTES = (
    "bergamot",
    "pepper",
    "lavender",
    "anise",
    "ambroxan",
    "vanilla",
)

REQUIRED_SAFETY = ("patch", "flammab", "ventilat", "stor")


def validate(entry):
    """Check the entry against the competition gate."""
    if not entry or entry.strip() == "":
        return False
    if len(entry) > MAX_CHARS:
        return False
    lowered = entry.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            return False
    for key in REQUIRED_SAFETY:
        if key not in lowered:
            return False
    return True


def main():
    if not validate(CHAMPION):
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    data = CHAMPION.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            sys.exit(1)


if __name__ == "__main__":
    main()
