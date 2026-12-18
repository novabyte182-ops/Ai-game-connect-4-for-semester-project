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
