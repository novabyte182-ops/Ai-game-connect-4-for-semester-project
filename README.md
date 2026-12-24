# Connect Four AI

A Connect Four game with several AI players, a reproducible tournament runner, and a Pygame screen to play against the AI.
Built for the UMT *Introduction to AI* Complex Computing Problem (option B05: game-playing agent tournament).

**Problem:** play a two-player game well when the number of possible futures is huge, and measure which search strategy gives the best play for the least thinking.

## Features
- Full Connect Four rules, with win and draw detection
- Five players: random, greedy (one move ahead), minimax, alpha-beta, expectimax
- Difficulty levels (easy, medium, hard) that control how many moves the AI looks ahead
- Seeded round-robin tournament with win rate, time per move and positions checked
- Experiments with charts: pruning, tournament, and play against imperfect opponents
- Pygame screen showing how the AI thought (time, positions checked, score)

## Course concepts and where they live
| Course topic | Component | Evidence |
|---|---|---|
| Agents and environments (PEAS) | `connect4/agent.py`: every player gets a board and returns a column | `tests/test_agent.py`, all players share the interface |
| Adversarial search | `players/minimax_player.py`, `players/alphabeta_player.py` | Alpha-beta gives the same scores as minimax (`tests/test_alphabeta.py`, `results/pruning.json`) |
| Informed (heuristic) search | `evaluation.py` scores 69 four-cell windows; `search_common.ordered_moves` tries centre columns first | Move ordering cuts positions checked further (see results) |
| Rational decisions under uncertainty | `players/expectimax_player.py` models an opponent who sometimes plays randomly | `tests/test_expectimax.py`, `results/uncertainty.json` |

## Tools explored beyond the classroom
- **pytest**: unit tests for rules, players, tournament and screen (71 tests).
- **Pygame**: the interactive screen. Limitation: AI search runs on the main thread, so the window pauses while the AI thinks (see Hard-level timing below).
- **Matplotlib**: charts of the experiment results.

## Architecture
![architecture](docs/architecture.png)

## Install and run
Requires Python 3.10 or newer. Tested on Linux with Python 3.12.3, pytest 9.2.0, pygame 2.6.1 and matplotlib 3.11.2, starting from a fresh virtual environment. On Python 3.14 the game library `pygame` has no prebuilt package, so `requirements.txt` installs `pygame-ce` instead (a drop-in replacement with the same `import pygame`). The tests and the game screen were also run with pygame-ce 2.5.9 on Python 3.12.

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python -m pytest                                   # run all tests
    python -m connect4.ui                              # play against the AI (Pygame window)
    python -m connect4.demo --first alphabeta --second greedy --seed 1   # watch a game in the terminal
    python -m connect4.tournament --games 10 --seed 42 --out results
    python -m connect4.experiments pruning             # also: tournament, uncertainty, charts

## Results (all numbers come from the files in `results/`)

**1. Pruning gives the same answer with far less work.** On 12 seeded mid-game positions, minimax and alpha-beta returned identical scores at every depth from 2 to 5.

| Depth | Minimax positions | Alpha-beta | Alpha-beta + ordering | Minimax time | Ordered alpha-beta time |
|---|---|---|---|---|---|
| 4 | 2,675 | 782 | 313 | 126 ms | 20 ms |
| 5 | 18,041 | 3,353 | 1,303 | 921 ms | 64 ms |

![pruning](results/pruning_states.png)

**2. Tournament** (30 games per ordered pairing, seed 42, random 2-move openings; win = 1, draw = 0.5):

| Player | Score | ms per move |
|---|---|---|
| alphabeta (depth 4) | 0.894 | 16.3 |
| minimax (depth 3) | 0.690 | 17.0 |
| expectimax (depth 3, model 0.3) | 0.560 | 16.2 |
| greedy (baseline) | 0.348 | 0.3 |
| random (baseline) | 0.008 | 0.0 |

Alpha-beta beat greedy 60-0, minimax won 54-4-2 and expectimax won 36-17-7. Note that alpha-beta ran at depth 4 and minimax at depth 3, so that gap shows the value of searching deeper, which pruning makes affordable; it is not a difference in the algorithms' answers.

![tournament](results/tournament_scores.png)

**3. Expectimax against imperfect opponents** (40 games per row; opponent is alpha-beta depth 3 that plays a random move with the given probability; expectimax models a 0.5 random rate):

| Opponent random rate | Minimax score | Expectimax score |
|---|---|---|
| 0.00 | 0.525 | 0.275 |
| 0.25 | 0.750 | 0.675 |
| 0.50 | 0.900 | 0.875 |
| 0.75 | 0.950 | 0.975 |

![uncertainty](results/uncertainty.png)

## Limitations (honest summary)
- Expectimax did **not** beat minimax in our tests. Assuming mistakes that a strong opponent does not make cost it points (0.275 vs 0.525 against a perfect-style opponent), and the small gain at 0.75 is within noise for 40 games.
- The heuristic weights (5, 2, -6, -2, centre bonus 3) were chosen by hand, not tuned.
- Opponent model is one fixed random rate; a better model could learn the opponent's real behaviour.
- No transposition table or iterative deepening. Time per move is measured and reported but **not enforced** by a time limit. On Hard (depth 6), over 540 measured moves: mean 99 ms, median 80 ms, 95th percentile 273 ms, slowest 1.49 s.
- Deeper is not dramatically stronger: in 60 games with random openings, Hard (depth 6) scored 0.54 against Medium (depth 4), with 23 wins, 18 losses and 19 draws. The hand-made heuristic limits how much extra depth helps.
- The screen was checked with scripted tests and screenshots without a physical display; please play a few games on your own computer before the demo.

## Edge cases checked (`tests/test_edge_cases.py`)
- All 69 possible lines of four are detected for both players, and three in a line is never a win (cross-checked between `game.py` and `evaluation.py`)
- Winning with the very last disc counts as a win, not a draw
- A single legal column is always chosen; a full board gives a clear error from every player
- Search depth below 1, noise rates outside 0 to 1, tournaments with 0 games or fewer than 2 players, and illegal moves from an agent are rejected with clear messages
- Alpha-beta and expectimax (with no mistakes assumed) match minimax in late-game positions
- Screen clicks outside the board, in a full column, during AI thinking, or after the game ends do nothing

Bugs found and fixed on Day 11: search depth 0 or below made the search run until the game ended (it hung); a full board crashed or silently returned nothing depending on the player; a tournament with 0 games crashed with a division error.

## Sample inputs and outputs
- `examples/sample_game.txt`: full terminal game, alpha-beta (X) against greedy (O), seed 1
- `examples/sample_tournament_output.txt`: the tournament table produced from `results/tournament.json`
- `results/`: raw JSON and CSV for every experiment, and the charts used above

## Project documents
`DECISIONS.md` (why), `FLOW.md` (how data moves), `AGENTS.md` (instructions for AI coding agents), `AI_USAGE.md` (AI tool use), `CONTRIBUTING.md` (who built what), `REFLECTION.md` (challenges and lessons), `.env.example` (no secrets are needed).
