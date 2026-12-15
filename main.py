#!/usr/bin/env python3
"""Write a short original DIY perfume recipe to /output/entry.txt."""

import os

ENTRY = """Sweet Iris — inspired by La Vie Est Belle's public notes (original blend, not the proprietary formula)

Makes 30.00 g. On a 0.01 g scale weigh these fragrance accords/oils:
Top: blackcurrant 0.60 g, pear 0.90 g
Heart: iris 1.20 g, jasmine 0.90 g, orange blossom 0.60 g
Base: praline 1.50 g, vanilla 1.20 g, patchouli 0.60 g, tonka bean 0.90 g
Perfumer's alcohol: 21.60 g

1) In a clean glass beaker add base, then heart, then top, swirling after each group. 2) Add alcohol, cap, shake 30 seconds. 3) Label and macerate 14 days in a cool dark cupboard, shaking daily the first week. 4) Rest 2 days, funnel into a spray bottle (filter through a paper coffee filter if hazy).

Safety: patch-test one spray on your inner forearm, wait 24 hours, and don't use it if skin itches, burns or reddens.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
