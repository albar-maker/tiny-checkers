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
