# Flow

Current state (step 2). This file grows as components are added.

    Agent.choose_move(board, player)
            |
            v  column
    game.drop(board, column, player)  -> new board
            |
            v
    game.winner(board) / game.is_draw(board)  -> game over, or next player's turn

- `connect4/agent.py`: board representation, legal moves, `Agent` interface
- `connect4/game.py`: dropping discs, winner detection, draw detection
