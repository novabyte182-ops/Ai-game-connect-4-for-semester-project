"""Heuristic score for positions where nobody has won yet.

Every possible line of four cells (a "window") is scored:
  3 of mine + 1 empty -> good for me      3 of theirs + 1 empty -> bad for me (threat to block)
  2 of mine + 2 empty -> a little good    2 of theirs + 2 empty -> a little bad
A small bonus is added for owning the centre column.
"""
from connect4.agent import COLS, ROWS, Board

CENTRE = COLS // 2
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


def _build_windows():
    windows = []
    for row in range(ROWS):
        for col in range(COLS):
            for d_row, d_col in DIRECTIONS:
                end_row, end_col = row + 3 * d_row, col + 3 * d_col
                if 0 <= end_row < ROWS and 0 <= end_col < COLS:
                    windows.append(tuple((row + i * d_row, col + i * d_col) for i in range(4)))
    return windows


WINDOWS = _build_windows()  # 69 windows on a 7x6 board


def evaluate(board: Board, player: int) -> int:
    """Higher is better for `player`; lower is better for the opponent."""
    score = 0
    for window in WINDOWS:
        mine = theirs = 0
        for row, col in window:
            cell = board[row][col]
            if cell == player:
                mine += 1
            elif cell != 0:
                theirs += 1
        if mine and theirs:
            continue  # blocked line: worth nothing to either side
        if mine == 3:
            score += 5
        elif mine == 2:
            score += 2
        elif theirs == 3:
            score -= 6
        elif theirs == 2:
            score -= 2
    for row in range(ROWS):
        cell = board[row][CENTRE]
        if cell == player:
            score += 3
        elif cell != 0:
            score -= 3
    return score
