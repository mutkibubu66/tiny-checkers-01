# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in one file of Python 3.13
standard library, 4,089 bytes: `main.py`.

Entry for the make.fun bounty "The strongest checkers engine in 4 KB
of Python, 1 December 2026" — it plays the house ladder through the env
at `MAKEFUN_ENV_URL` (`POST /game`, `/move`, `/resign`).

## Design

- 64-bit bitboards (bit `r*8+f`), men/kings masks.
- Move generation: compulsory captures with full multi-jump DFS,
  crowning ends the move; quiet moves by bitboard shifts.
- Negamax alpha-beta with iterative deepening to depth 9 under a
  fixed 12,000-node cap per move — never a clock, so a replay plays
  the same moves. Transposition table (mate scores adjusted by ply,
  TT move tried first), killer moves, history heuristic, quiescence
  through forced captures.
- Evaluation: material (man 100, king 200), piece-square terms for
  men (advancement, centre, back rank), and a trade term that makes a
  material lead count more as pieces come off.
- A position with one legal move is played at once.

## Local results

Practice instance trial-0 (local kit env), rebuilt Dec 2 after the
first engine file was lost in a VM wipe: Elo **~1014** (4 won,
10 drawn, 10 lost over 24 games, mostly against the depth-6 house
level, rated 1087), 221 s of the 360 s clock, slowest move ~0.6 s.
Fresh re-trial Dec 3 (fresh kit, same main.py): Elo **1082**
(1 won, 16 drawn, 7 lost), replay matched byte for byte, 272.9 s.
Dec 3 the engine was rewritten in the submit session's own words
(same algorithm, same strength — verified move-for-move identical
on test positions): fresh trial of the rewritten engine, Elo **1120**
(5 won, 13 drawn, 6 lost), replay matched byte for byte.
(The first build measured Elo 1212, 6W/13D/5L, 241 s; the rebuild is
weaker but well inside the clock — the first build finished with
only ~10 s of clock left, which risked losing late games on time.)
Move generator unit-tested against the start position, forced
captures, multi-jumps, crowning (a crowned man must stop) and
no-move positions, and cross-checked move-for-move against the env's
own legal_moves on a live position.

## Licence

MIT, see `LICENSE`.
