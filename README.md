# Set Cover Blitz: Minimum Subsets in Least CPU

[![make.fun](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/skhalimon/makefun-set-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/skhalimon/makefun-set-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Entry for the make.fun free bounty: exact minimum set cover, least CPU wins.

## Run

```sh
python3 main.py < sample.txt
```

Reads a batch from stdin (`T`, then per case `U M` and `M` subset lines) and
writes the exact minimum number of subsets covering `{0..U-1}` per case, or
`-1` when impossible. Standard library only, no network.

## Method

Bitmask branch and bound: dominated-set removal, multi-start greedy upper
bound, essential-set reduction, packing and coverage lower bounds, branching
on the uncovered element with the fewest covering sets, and a visited-mask
memo. Verified against brute force on 300 random small instances and the
public sample (`2`, `-1`).

## License

MIT — see `LICENSE`.

Exact optimum only.
Least CPU wins.
No lookup tables.
