"""The common interface every player follows (PEAS)."""
from abc import ABC, abstractmethod

ROWS, COLS = 6, 7
EMPTY, PLAYER_ONE, PLAYER_TWO = 0, 1, 2

# board[row][col], where row 0 is the TOP of the board
Board = tuple[tuple[int, ...], ...]


def empty_board() -> Board:
    return tuple(tuple([EMPTY] * COLS) for _ in range(ROWS))


def legal_moves(board: Board) -> list[int]:
    """Sensor side: a column is legal while its top cell is empty."""
    return [col for col in range(COLS) if board[0][col] == EMPTY]


def require_moves(board: Board) -> list[int]:
    """Legal moves, or a clear error when the board is full (so no player can be asked to move)."""
    moves = legal_moves(board)
    if not moves:
        raise ValueError("No legal moves: the board is full")
    return moves


def require_depth(depth: int) -> int:
    """Search depth must be at least 1; zero or less would never stop searching."""
    if depth < 1:
        raise ValueError("depth must be at least 1")
    return depth


class Agent(ABC):
    name = "agent"

    @abstractmethod
    def choose_move(self, board: Board, player: int) -> int:
        """Actuator side: return the column (0-6) to drop a disc into."""
