# Connect Four AI

Several AI players compete at Connect Four, and a tournament runner measures them.
Status: step 2 of 7 (game rules and win detection done).

## Specification
- **Input:** board state, chosen agent, difficulty (search depth)
- **Output:** chosen column, results, decision time, states explored
- **Constraints:** 7x6 board, legal moves only, move time limit, fixed random seed

## PEAS
| Part | Meaning here |
|---|---|
| Performance | Wins, decision time |
| Environment | 7x6 board and an opponent |
| Actuators | Drop a disc into a column |
| Sensors | The current board |

## Run the tests
    pip install -r requirements.txt
    python -m pytest
