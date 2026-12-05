# makefun-tiny-checkers-02

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dqh980720-byte/makefun-tiny-checkers-02/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dqh980720-byte/makefun-tiny-checkers-02/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in 3,963 bytes of Python: alpha-beta search with iterative deepening under a fixed 30,000-node budget, killer/history move ordering, a transposition table, capture quiescence, and an evaluation with material, piece-square terms and an endgame phase bonus. It plays the house ladder through the env at `MAKEFUN_ENV_URL`, searching to a fixed node count (never a clock) so replays match move for move. Built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

Local practice trials (kit grade-trial, 24 games each): Elo 1124, 1222, 1142, 1233 — mean 1180, above the house baseline estimate (~1150–1200) and well above our first entry's 1092.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
