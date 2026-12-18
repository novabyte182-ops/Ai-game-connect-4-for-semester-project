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

## Step 3 additions
- `connect4/players/random_player.py`: random legal column (seeded)
- `connect4/players/greedy_player.py`: win now, else block, else centre-most column
- `connect4/match.py`: `play_game(first, second)` returns the winner (or 0 for a draw)

## Step 4 additions
- `connect4/evaluation.py`: scores an unfinished board (placeholder, improved on Day 6)
- `connect4/players/minimax_player.py`: depth-limited minimax; counts `states_explored`
