"""One-Line Cheeseburger Recipe (rebuild).

Writes a single line (159 of 160 characters) with a recipe for a classic
McDonald's-style cheeseburger, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting
to /output/entry.txt. Standard library only, deterministic, no network.

Rebuild angle vs the incumbent (928/2020): the old line was a generic
ingredient list with no sauce amounts, no cooking times and no assembly
order. This line spends the full character budget on measured amounts for
every component (45g patty, 5g ketchup, 2g mustard, 2 pickles), a timed
60-second sear, the crown assembly, and a timed 30-second wrap-and-steam
finish that irreversibly softens the bun and melts the cheese.
"""

import os

LINE = (
    "Toast soft bun; smash 45g beef thin, salt, sear 60s, flip, "
    "melt American cheese; crown: 5g ketchup, 2g mustard, rehydrated onion, "
    "2 pickles; wrap 30s to steam!"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
