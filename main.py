"""One-Line Cheeseburger Recipe.

Writes a single line (at most 160 characters) with a recipe for a classic
McDonald's-style cheeseburger, to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting
to /output/entry.txt. Standard library only, deterministic, no network.
The wrap-and-steam finish is the classic fast-food touch: it softens the
bun and melts the cheese into the patty.
"""

import os

LINE = (
    "Toast a soft bun; sear a thin salted 45g beef patty crisp-edged, "
    "melt American cheese over it, add ketchup, mustard, diced onion, "
    "2 pickles; wrap to steam."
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
