# AI usage

| Step | Tool | Prompt summary | What I checked or changed |
|---|---|---|---|
| 1 | Claude | Starter specification and agent interface | Ran both tests and reviewed the agent interface |
| 2 | Claude | Game rules, win/draw detection, tests, first documents | Reviewed `game.py` and the rule tests line by line; checked that board updates remain immutable and that wins, draws, and winning lines are handled correctly. |
| 3 | Claude | Random and greedy baseline players | Checked the agent interface, seeded randomness, legal move selection, and the greedy player's immediate win/block behaviour. |
| 4 | Claude | Depth-limited minimax | Reviewed terminal scoring and move ordering; ran the minimax tests and checked that depth limits, invalid depths, and full boards behave consistently. |
| 5-6 | Claude | Alpha-beta, move ordering, window-based heuristic | Compared alpha-beta answers with minimax on many positions, checked pruning statistics, and verified the 69-window heuristic and its test cases. |
| 7 | Claude | Expectimax, noisy opponent, difficulty factory | Reviewed the probability model and difficulty factory; checked that noise stays in the valid range and that the selected player has the expected depth and settings. |
| 8-9 | Claude | Tournament runner, experiments and charts | Ran the tournament and experiment commands; checked seeded repeatability, result tables, JSON/CSV output, and the generated charts against the recorded results. |
| 10 | Claude | Pygame screen and session logic | Reviewed the UI/session boundary and event flow; checked that user moves, AI turns, game-over handling, and immutable board updates work without a window in session tests. |
| 11 | Claude | Probing edge cases, fixing bugs, edge-case tests | Ran the full test suite and deliberately probed depth zero, full boards, illegal moves, bad noise rates, and zero-game tournaments; added or reviewed tests for each clear-error case. |
| 12 | Claude | Documents, architecture diagram, terminal demo | Checked that the README, decisions, flow, architecture, and terminal demo matched the code, then corrected wording and command examples where they disagreed. |
| 13 | Claude | Fresh-install test, video script | Verified the documented install and test commands in a fresh environment and reviewed the demo/video script for accurate, reproducible steps. |
