# Instructions for AI coding agents

- Python 3.10+, tests with pytest (`python -m pytest`, about 10 seconds).
- Boards are immutable tuples; never modify a board in place.
- Every player extends `Agent` in `connect4/agent.py`. Search players expose `states_explored` and `last_score`.
- Alpha-beta must always return the same score as minimax at the same depth; keep `tests/test_alphabeta.py` passing.
- Keep randomness seeded so tournaments are reproducible.
- Add or update tests with every change; keep functions small and readable.
- Record important choices in DECISIONS.md and prompts in AI_USAGE.md.
- Only claim results that exist in `results/`; regenerate them with `python -m connect4.experiments`.
- Never commit API keys, passwords or virtual environments.

## Structure
- `connect4/` source code (see FLOW.md for the file list)
- `tests/` pytest tests
- `results/` experiment output (JSON, CSV, PNG)
- `docs/` architecture diagram
- `examples/` sample game and tournament output
