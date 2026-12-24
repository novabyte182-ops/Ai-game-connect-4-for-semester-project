# Flow

## Playing a game
    Agent.choose_move(board, player)  ->  column
         |
         v
    game.drop(board, column, player)  ->  new board
         |
         v
    game.winner / game.is_draw        ->  game over, or the other player's turn

## Inside a search player (minimax, alpha-beta, expectimax)
    for each legal column (centre first for alpha-beta):
        board' = drop(board, column)
        score  = search(board', depth - 1)
            terminal?  -> search_common.terminal_score (win / loss / draw)
            depth == 0 -> evaluation.evaluate (heuristic score of an unfinished board)
            else       -> recurse; maximise on our turn, minimise (or average, for expectimax) on theirs
    choose the column with the best score

## Tournament and experiments
    tournament.run_round_robin
        for every ordered pair of players, for each game:
            opening = match.random_opening(seed)        (same opening for both colours)
            match.play_detailed(first, second, opening) -> winner, seconds, positions checked
        -> standings (win rate, ms per move, positions per move)  ->  results/tournament.json + .csv
    experiments.py
        pruning     -> results/pruning.json
        uncertainty -> results/uncertainty.json
        charts      -> results/*.png

## Human vs AI screen
    ui.App (mouse clicks, drawing, falling-disc animation)
        -> session.GameSession.human_move / ai_move  -> same game and player code as above
        -> panel shows the AI's last move: time, positions checked, depth, score

## Files
- `connect4/agent.py`: board, legal moves, `Agent` interface
- `connect4/game.py`: drop, winner, draw, winning line
- `connect4/evaluation.py`: heuristic board score
- `connect4/search_common.py`: shared end-of-game scoring and move ordering
- `connect4/players/`: random, greedy, minimax, alpha-beta, expectimax, noisy opponent, factory
- `connect4/match.py`, `connect4/tournament.py`, `connect4/experiments.py`: measuring
- `connect4/session.py`, `connect4/ui.py`: playing against the AI in a window
- `connect4/demo.py`, `connect4/render.py`: watching a game in the terminal
- `docs/architecture.png`: architecture and course-concept diagram
