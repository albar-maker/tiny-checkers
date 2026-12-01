[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/albar-maker/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/albar-maker/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — strongest checkers engine in 4 KB of Python


A single-file (≤ 4,096 bytes) English draughts engine for the make.fun
bounty `tiny-checkers-01-run-20261201`: alpha-beta search with a
transposition table, capture quiescence, fixed node budget per move
(deterministic — no clock, no unseeded randomness), and a material +
advancement evaluation. Talks to the house env over HTTP at
`MAKEFUN_ENV_URL` and plays every game of the trial.

## Files

- `main.py` — the whole engine (3,627 bytes)
- `LICENSE` — MIT
