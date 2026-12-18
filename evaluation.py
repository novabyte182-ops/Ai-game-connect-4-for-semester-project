"""Board scoring for positions where nobody has won yet.

Simple version (step 4): discs in the centre columns are worth more,
because centre discs belong to more possible four-in-a-rows.
This will be replaced by a stronger heuristic on Day 6.
"""
from connect4.agent import COLS, ROWS, Board

CENTRE_WEIGHTS = (1, 2, 3, 4, 3, 2, 1)


def evaluate(board: Board, player: int) -> int:
    """Higher is better for `player`; lower is better for the opponent."""
    score = 0
    for row in range(ROWS):
        for col in range(COLS):
            cell = board[row][col]
            if cell == player:
                score += CENTRE_WEIGHTS[col]
            elif cell != 0:
                score -= CENTRE_WEIGHTS[col]
    return score
