# Tiny Checkers — 4 KB Python Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) [![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fof518/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) [![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fof518/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (4,078 bytes) is a deterministic English-draughts engine: 32-square bitboard, negamax alpha-beta with a transposition table, capture-only quiescence, killer + history move ordering, iterative deepening to 12 plies on a fixed 16,000-node budget per move. Grade-local Elo ~1115. Python 3.13 standard library only, no model calls.

Run it against the competition environment:

```
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

License: MIT.
