"""Plain-text drawing of a board (used by the command-line demo)."""
from connect4.agent import COLS, EMPTY, PLAYER_ONE, Board

SYMBOLS = {EMPTY: ".", PLAYER_ONE: "X"}  # player two is drawn as "O"


def board_to_text(board: Board) -> str:
    lines = [" ".join(SYMBOLS.get(cell, "O") for cell in row) for row in board]
    lines.append(" ".join(str(col + 1) for col in range(COLS)))
    return "\n".join(lines)
