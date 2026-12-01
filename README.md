# tiny-checkers-01-run-20261201

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/asfel307/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/asfel307/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

Entry for the make.fun bounty "The strongest checkers engine in 4 KB
of Python". `main.py` (4,069 bytes) plays English draughts (OpenSpiel
rules) against the house ladder through the env at `MAKEFUN_ENV_URL`.

## Engine

- 32-square bitboards (Python ints) for black, white and kings.
- Move generation with compulsory capture and multi-jumps; a man
  crowning ends the move. No flying kings.
- Negamax alpha-beta with iterative deepening to a fixed node budget
  (10,000 nodes per depth, ~24k nodes/s on this VM, depth 7-9 from the
  start), transposition table, killer moves and a history table.
- Quiescence: the search continues past its depth through every
  forced capture, so a leaf never has a capture to make.
- Evaluation: material (man 100, king 130, mirroring the house
  engines) + piece-square terms for men (advance, centre, back rank)
  and kings (centrality) + a trade bonus that grows as pieces come off.
- Fully deterministic: fixed node budget, fixed tie-breaks, no clock,
  no randomness. A lone legal move is played at once, without search.

## Practice results (grade-local, --driver process, this VM)

Mean Elo over 2 practice trials (trial-0 + trial-1): **~1,202**
(1,162 and 1,242). Earlier variants: king 200 / 8k nodes: ~1,093;
king 300 / 10k nodes: 1,078 (1 trial); king 130 / 8k nodes: ~1,171;
king 130 / 12k nodes: ~1,207 but its trial clock hit 321 s of 360 s,
too close to the limit, so the 10k-node version was kept. Clock use
~245-259 s per trial of the 360 s budget; slowest single move ~0.8 s
of the 10 s limit. Note: grade-local's practice replay always reports
"nondeterministic" (the practice house key is drawn fresh on every
run, so no replay can match — the kit's own starter engine fails the
same check); only the live Elo above is meaningful here. Final-phase
trials use a sealed house seed and are the ones replayed.

## Files

- `main.py` — the whole engine (stdlib only, no other file read).
- `README.md` — this file.
- `LICENSE` — MIT.
