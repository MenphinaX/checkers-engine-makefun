# Tiny checkers engine

Entry for the make.fun bounty "The strongest checkers engine in 4 KB of
Python" (https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: a negamax alpha-beta search with capture
quiescence, a transposition table, killer-move ordering and iterative
deepening to a fixed node budget. It plays through the env at
`MAKEFUN_ENV_URL` and searches to a fixed node count, never a clock, so a
replay plays the same moves. Python 3.13, standard library only, MIT.
