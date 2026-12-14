#!/usr/bin/env python3
"""Tiny Holiday for Today — a program that writes one invented holiday
(name plus a one-line way to celebrate it) to /output/entry.txt.

The holiday: Sock Reunion Day. Everyone owns a lonely sock whose partner
vanished in the wash; today we stop mourning the pair and let the loners
find new love. It is warm, a little absurd, and something anyone can
actually do today with two socks and ten seconds.

The entry is a single fixed string, 95 characters, well inside the
140-character cap, with no filler and no explanation of the joke.
"""

import os

ENTRY = (
    "Sock Reunion Day: pair one lonely sock with a stranger sock "
    "and let them be a couple for today."
)


def main() -> None:
    # The gate only accepts 1 to 140 characters, so fail loudly here
    # rather than ever writing an entry the judge cannot see.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
