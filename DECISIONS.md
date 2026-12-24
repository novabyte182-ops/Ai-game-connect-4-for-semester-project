# Decisions

| # | Decision | Why | Alternative considered | Trade-off |
|---|---|---|---|---|
| 1 | Game: Connect Four | Simple rules, rich for adversarial search, easy to demo | Timetable optimizer | Less "real-world", but easier to measure and explain |
| 2 | Board stored as a tuple of tuples (immutable) | AI search tries moves without damaging the real board | List of lists | Slightly slower copying, far fewer bugs |
| 3 | `drop` returns a NEW board and raises an error on illegal moves | Search code stays simple and illegal moves cannot slip through silently | Changing the board in place | More memory used |
| 4 | Every player follows one `Agent` interface | Any two players can compete without changing game code (PEAS) | Separate code per player | Small amount of extra structure |
| 5 | Two baselines: random and greedy (one move ahead) | The brief requires comparison against a simpler method | Only a random player | Greedy is a harder, fairer baseline |
| 6 | Random player takes a seed | Tournaments must give repeatable results | Unseeded randomness | None worth noting |
| 7 | Minimax with a depth limit | Full game tree is far too large to search to the end | Searching to the end | Deeper = stronger but slower |
| 8 | Quicker wins score higher (win score plus remaining depth) | Stops the AI delaying a win it could take now | Equal score for any win | Slightly more code |
| 9 | Placeholder centre-weight evaluation | Needed so minimax can compare unfinished positions | Waiting for the final heuristic | Weak play at low depth until Day 6 |
| 10 | Alpha-beta kept separate from minimax | Minimax is the correctness reference; tests prove alpha-beta matches it | Replace minimax | Extra file, but a stronger viva story |
| 11 | Move ordering: centre columns first | Good moves cluster in the centre, so cut-offs happen sooner | Unordered | Ordering can change which of several equally good moves is picked; scores stay identical |
| 12 | Heuristic scores all 69 four-cell windows | Rewards open threes and twos, penalises opponent threats; cheap to compute | Centre-only score (first version) | Weights are hand-chosen, not tuned |
| 13 | Expectimax opponent model: random move with probability epsilon, else best move | One number covers minimax (0) to a random opponent (1) | Learning the opponent | Wrong epsilon costs points (seen in results) |
| 14 | Hard = depth 6, Medium = 4, Easy = 2 | Difficulty is simply how far ahead the AI looks | Adding random mistakes to easy | Easy is predictable |
| 15 | Tournament uses 2 random opening moves, same opening for both colours | Deterministic players would otherwise repeat one identical game | No openings | Openings are random, so some are unbalanced; both colours play each one |
| 16 | Game logic (`session.py`) separate from the screen (`ui.py`) | The rules can be tested without a window | One big UI file | Two files to understand |
| 17 | Pygame for the UI | Simple, runs locally, no server | Streamlit web page | AI thinking pauses the window |
| 18 | Reject bad input with clear errors (depth below 1, full board, bad noise rate, empty tournament) | Silent failures and hangs are worse than an error message | Letting Python's own errors surface | A few extra checks in each player |
| 19 | Report time per move, do not enforce a time limit | Fixed-depth search is predictable (Hard: median 80 ms, worst measured 1.49 s) | Iterative deepening with a clock | A very slow machine could make Hard feel slow |
| 20 | Command-line demo next to the Pygame screen | The brief accepts a CLI; it also works on any machine and is easy to record | Screen only | One more file to maintain |
| 21 | Architecture diagram drawn from code (matplotlib), saved as PNG | Always viewable in the ZIP and on GitHub, no extra tools | Hand-drawn or Mermaid | Must be redrawn if the structure changes |
| 22 | Personal sections of CONTRIBUTING.md and REFLECTION.md left for the student to write | The viva checks the student's own understanding and AI usage | Writing everything for the student | Must be completed before submission |
| 23 | Install `pygame-ce` on Python 3.14 and newer, using environment markers in requirements.txt | `pygame` 2.6.1 has no prebuilt package for Python 3.14 and fails to build, as seen in a GitHub Codespace | Pinning an older Python | pygame-ce is a community fork; it has the same API for everything this project uses |
