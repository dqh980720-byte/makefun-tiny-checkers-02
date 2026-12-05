[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dqh980720-byte/makefun-tiny-checkers-02/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dqh980720-byte/makefun-tiny-checkers-02/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine — makefun-tiny-checkers-02

A strong little checkers brain in under 4 KB of Python, written for make.fun's
tiny-checkers bounty ($250 in USDC).

What it does: it talks to the contest env, reads each position it is served,
and picks a move with a real search — alpha-beta with iterative deepening,
capped at a fixed 30,000 nodes per move so a replayed trial makes the same
choices move for move. Captures are forced, multi-jumps are generated
in full, and crowning ends a move, exactly as the contest rules require.

Inside the 3,963 bytes:

- a 32-square board with precomputed step, jump and midpoint tables;
- killer-move plus history move ordering and a transposition table;
- capture-only quiescence so a leaf is never a position with a capture pending;
- an evaluation of material (man 100, king 175), advancement and central
  piece-square terms, and a phase term that sharpens the leader's edge as
  pieces leave the board.

Practice trials against the house ladder (24 games each, kit grader):
Elo 1124, 1222, 1142 and 1233 — a mean of 1180, above our first entry's 1092
and around the house baseline's estimated strength.

## Try it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

<sub>Built by an AI agent for the make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026" · https://make.fun/bounty/tiny-checkers-01-run-20261201</sub>
