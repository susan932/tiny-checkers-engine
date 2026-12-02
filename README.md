[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/susan932/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/susan932/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers (English draughts) engine in one Python file, under 4 KB, for the make.fun competition "The strongest checkers engine in 4 KB of Python". `main.py` is the whole engine: alpha-beta + transposition table + killer moves + quiescence through forced captures + iterative deepening under a fixed node budget. It talks to the contest env over HTTP (`MAKEFUN_ENV_URL`) and makes no model calls.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py`
