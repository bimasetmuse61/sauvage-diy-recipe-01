#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes one short, original inspired-by recipe that rebuilds the
Dior Sauvage scent at home from its public notes: Calabrian bergamot
on top, Sichuan pepper, lavender and star anise in the heart,
ambroxan and vanilla at the base. Every material carries a measurable
proportion, the mixing order is base-to-top, maceration and dilution
are timed steps, and the safety notes a home blender needs are
included. Output: /output/entry.txt (UTF-8, 1-1000 characters).
"""

import os
import sys

RECIPE = """Sauvage at Home - fresh-spicy inspired-by blend (10 ml EDP, ~18%)

CONCENTRATE - blend in an amber glass bottle, base to top:
Base: ambroxan 10% solution, 10 drops; vanilla absolute, 4 drops. Swirl.
Heart: lavender oil, 6 drops; Sichuan pepper oil, 3 drops; star anise oil, 2 drops. Swirl.
Top: Calabrian bergamot oil, 12 drops. Cap and shake 30 seconds.

MACERATE: rest the concentrate 14 days in a cool, dark cupboard, shaking gently once a day for the first week.

DILUTE: add 8 ml perfumer's alcohol to reach 10 ml total - about 18% fragrance, EDP strength. Rest 48 hours, chill 24 hours, then filter through a coffee filter if cloudy.

SAFETY: patch-test one drop on your inner arm and wait 24 hours before wearing. Bergamot can make skin sun-sensitive, so keep sprayed skin out of strong sun for 12 hours. Perfumer's alcohol is highly flammable - no flames, mix by an open window. Store upright, cool and dark, away from children and pets; use within 12 months."""


def output_path() -> str:
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        print(f"entry is {len(text)} chars, outside the 1-1000 gate", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {dest} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
