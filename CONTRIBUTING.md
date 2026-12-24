# Contributions

This project was completed **individually** (solo work approved by the course instructor), so every component below was implemented by one student, Zain, using the AI coding assistant Claude as the development tool. See `AI_USAGE.md` for how the assistant was used and how its output was checked.

## Components
| Component | Files | Tests |
|---|---|---|
| Board, legal moves, `Agent` interface (PEAS) | `connect4/agent.py` | `tests/test_agent.py` |
| Game rules: drop, winner, draw, winning line | `connect4/game.py` | `tests/test_game.py`, `tests/test_edge_cases.py` |
| Baseline players: random, greedy | `connect4/players/random_player.py`, `greedy_player.py` | `tests/test_players.py` |
| Minimax | `connect4/players/minimax_player.py` | `tests/test_minimax.py` |
| Alpha-beta, move ordering, heuristic | `alphabeta_player.py`, `search_common.py`, `evaluation.py` | `tests/test_alphabeta.py` |
| Expectimax, noisy opponent, difficulty factory | `expectimax_player.py`, `noisy_player.py`, `factory.py` | `tests/test_expectimax.py` |
| Match runner, tournament, experiments, charts | `match.py`, `tournament.py`, `experiments.py` | `tests/test_tournament.py` |
| Pygame screen and game session | `ui.py`, `session.py` | `tests/test_session.py`, `tests/test_ui.py` |
| Command-line demo | `demo.py`, `render.py` | `tests/test_demo.py` |
| Documentation | `README.md`, `DECISIONS.md`, `FLOW.md`, `AGENTS.md`, `AI_USAGE.md`, `REFLECTION.md`, `docs/architecture.png` | n/a |

## Individual responsibility
Zain is responsible for the whole system and can explain any file, including the AI-generated parts.

The invalid-depth, full-board and zero-game tournament problems were found and fixed by the Claude assistant during AI-assisted development; see tests/test_edge_cases.py and REFLECTION.md.
[STUDENT TO COMPLETE: in your own words, which parts you reviewed, changed or can explain best]
