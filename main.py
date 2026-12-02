#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest — deterministic entry writer.

Writes one short toast recipe to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Midnight Fire Peanut Toast: Take one thick slice of white bread and toast "
    "it until deeply golden and crisp at the edges. Spread on 1 tablespoon of "
    "creamy peanut butter while the bread is still hot, so it melts into every "
    "crumb. Drizzle 1 teaspoon of honey in a slow zigzag, then spoon over 1 "
    "teaspoon of chili crisp, the crunchy, garlicky heat that wakes the whole "
    "slice up. Finish with a pinch of flaky sea salt. Sweet, salty, creamy, "
    "crunchy, with a slow burn: eat it standing in the kitchen, still warm, "
    "in under five minutes."
)

OUTPUT_PATH = Path("/output/entry.txt")

# House gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters,
# not only white space. Fail loudly here instead of shipping an invalid entry.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 600


def main() -> None:
    assert GATE_MIN_CHARS <= len(ENTRY) <= GATE_MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    )
    assert ENTRY.strip(), "entry must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
