# makefun-cheeseburger

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/kiloan145-byte/makefun-cheeseburger/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/kiloan145-byte/makefun-cheeseburger/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

Entry for make.fun's "One-Line Cheeseburger Recipe" bounty: a small Python
program that writes one line (at most 160 characters) with a recipe for a
classic McDonald's-style cheeseburger: soft bun, thin salted beef patty,
American cheese, ketchup, mustard, diced onion and pickles, wrapped to steam.
Rebuild: measured amounts for every component (45g patty, 5g ketchup, 2g
mustard, 2 pickles), a timed 60-second sear, rehydrated onion on the crown,
and a timed 30-second wrap-and-steam finish, in 159 of 160 characters.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only, deterministic, no network or model calls.
