# Reflection

## What went wrong, and what we did about it
1. **The first minimax lost to the greedy player.** With a placeholder score (centre discs only), minimax at depth 3 and 4 lost to a player that looks only one move ahead. We replaced the score with a window-based heuristic (all 69 lines of four), after which minimax won as first and second player.
2. **Expectimax did not beat minimax.** We expected a model of opponent mistakes to help. Against a strong opponent it scored 0.275 versus minimax's 0.525; against very random opponents the difference (0.975 vs 0.95) is too small to trust with 40 games. A wrong assumption about the opponent costs points.
3. **Deeper search was only slightly stronger.** Hard (6 moves ahead) scored 0.54 against Medium (4 moves ahead) over 60 games. The heuristic, not the depth, is the limit.
4. **Day 11 testing found real bugs.** A search depth of 0 made the search run to the end of the game; a full board crashed or returned nothing depending on the player; a tournament with 0 games crashed. All now give clear errors and have tests.
5. **Deterministic players repeat the same game.** The tournament needed seeded random openings, otherwise 30 games would be one game 30 times.

## Limitations
- Heuristic weights are hand-chosen, not tuned.
- The opponent model in expectimax is one fixed random rate.
- No transposition table or iterative deepening; time per move is measured, not limited (Hard: median 80 ms, slowest measured 1.49 s).
- The Pygame screen pauses while the AI thinks, because search runs on the main thread.
- Results use small samples (30 to 60 games per comparison), so small differences are not reliable.

## Lessons learned
- Measure before claiming: three of our expectations were not confirmed by the data, and the README reports that.
- A strong test for an optimisation is "same answer, less work": alpha-beta is checked against minimax on many positions.
- Seeding every source of randomness makes experiments repeatable and debuggable.
- Keeping game logic separate from the screen made the rules and the AI testable without a window.

## Possible future improvements
- Tune the heuristic weights by self-play.
- Add a transposition table and iterative deepening with a real time limit.
- Learn the opponent's mistake rate during play instead of fixing it.
- Run the AI in a separate thread so the screen never freezes.
- Use bitboards for faster move generation.

## In my own words
The hardest part was debugging edge cases and deciding which experiment results were trustworthy. The AI-assisted workflow helped me produce a complete project quickly, but it also generated plausible assumptions that had to be tested; the minimax heuristic and expectimax opponent model were both cases where the initial idea did not match the evidence. I learned to verify every important claim with tests, reproducible seeds, and recorded results instead of relying on the generated explanation. If I repeated the project, I would define the test matrix and benchmark questions before implementing each feature.
