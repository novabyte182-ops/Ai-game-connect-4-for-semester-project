# Instructions for AI coding agents

- Python 3.10+, tests with pytest (`python -m pytest`).
- Boards are immutable tuples; never modify a board in place.
- Every player extends `Agent` in `connect4/agent.py`.
- Add or update tests with every change; keep functions small and readable.
- Record important choices in DECISIONS.md and prompts in AI_USAGE.md.
- Never commit API keys, passwords or virtual environments.

## Structure
- `connect4/` source code
- `tests/` pytest tests
