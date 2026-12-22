#!/usr/bin/env python3
"""Write the houseplant's annual performance review of its owner."""

import os

ENTRY = (
    "Final rating: PIP. Employee left for ten days, told a neighbour to "
    "'just vibe-check' me, and came home surprised that vibes are not irrigation; "
    "two leaves resigned."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
