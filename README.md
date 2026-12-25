# makefun-cheeseburger

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/kiloan145-byte/makefun-cheeseburger/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/kiloan145-byte/makefun-cheeseburger/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

Entry for make.fun's "One-Line Cheeseburger Recipe" bounty: a small Python
program that writes one line (at most 160 characters) with a recipe for a
classic McDonald's-style cheeseburger. Final rebuild, "Lace-Edge Steam-Melt
Cheeseburger": a pillowy toasted bun, 45g of beef smashed thin so its lace
edges shatter, salted and seared 60 seconds, flipped under molten American
cheese, then 5g ketchup, 2g mustard, diced onion and 2 pickles, wrapped to
steam for 30 seconds -- every classic component, measured amounts and
assembly order, in exactly 160 characters.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only, deterministic, no network or model calls.
