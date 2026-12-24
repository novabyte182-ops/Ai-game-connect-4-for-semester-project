"""Connect Four rules: dropping discs, finding winners, detecting draws."""
from connect4.agent import (
    COLS, EMPTY, PLAYER_ONE, PLAYER_TWO, ROWS, Board, legal_moves,
)

# One step in each direction we check: right, down, diagonal down-right, diagonal down-left
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


def other(player: int) -> int:
    return PLAYER_TWO if player == PLAYER_ONE else PLAYER_ONE


def drop(board: Board, col: int, player: int) -> Board:
    """Return a NEW board with the disc dropped in `col` (gravity: lowest empty row)."""
    if col not in legal_moves(board):
        raise ValueError(f"Column {col} is not a legal move")
    rows = [list(row) for row in board]
    for row in range(ROWS - 1, -1, -1):
        if rows[row][col] == EMPTY:
            rows[row][col] = player
            break
    return tuple(tuple(row) for row in rows)


def winner(board: Board) -> int:
    """Return PLAYER_ONE or PLAYER_TWO if someone has four in a row, else EMPTY (0)."""
    for row in range(ROWS):
        for col in range(COLS):
            player = board[row][col]
            if player == EMPTY:
                continue
            for d_row, d_col in DIRECTIONS:
                end_row, end_col = row + 3 * d_row, col + 3 * d_col
                if not (0 <= end_row < ROWS and 0 <= end_col < COLS):
                    continue
                if all(board[row + i * d_row][col + i * d_col] == player for i in range(4)):
                    return player
    return EMPTY


def is_draw(board: Board) -> bool:
    return winner(board) == EMPTY and not legal_moves(board)


def is_terminal(board: Board) -> bool:
    return winner(board) != EMPTY or not legal_moves(board)


def winning_line(board: Board):
    """The four winning cells as [(row, col), ...], or None if nobody has won (used to highlight the win)."""
    for row in range(ROWS):
        for col in range(COLS):
            player = board[row][col]
            if player == EMPTY:
                continue
            for d_row, d_col in DIRECTIONS:
                cells = [(row + i * d_row, col + i * d_col) for i in range(4)]
                if all(0 <= r < ROWS and 0 <= c < COLS and board[r][c] == player for r, c in cells):
                    return cells
    return None
