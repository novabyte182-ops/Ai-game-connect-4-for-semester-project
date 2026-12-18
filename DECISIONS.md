# Decisions

| # | Decision | Why | Alternative considered | Trade-off |
|---|---|---|---|---|
| 1 | Game: Connect Four | Simple rules, rich for adversarial search, easy to demo | Timetable optimizer | Less "real-world", but easier to measure and explain |
| 2 | Board stored as a tuple of tuples (immutable) | AI search tries moves without damaging the real board | List of lists | Slightly slower copying, far fewer bugs |
| 3 | `drop` returns a NEW board and raises an error on illegal moves | Search code stays simple and illegal moves cannot slip through silently | Changing the board in place | More memory used |
| 4 | Every player follows one `Agent` interface | Any two players can compete without changing game code (PEAS) | Separate code per player | Small amount of extra structure |
