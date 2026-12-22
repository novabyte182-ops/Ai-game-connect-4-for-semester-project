"""Pieces shared by every search player, so all of them score the end of a game the same way."""
from connect4.agent import COLS, Board, legal_moves
from connect4.game import is_terminal, winner

WIN_SCORE = 10_000
CENTRE = COLS // 2


def terminal_score(board: Board, depth: int, me: int):
    """Score for a finished game from `me`'s view, or None if the game is still going."""
    champion = winner(board)
    if champion == me:
        return WIN_SCORE + depth  # a quicker win scores higher
    if champion != 0:
        return -WIN_SCORE - depth  # a slower loss scores higher
    if is_terminal(board):
        return 0  # draw
    return None


def ordered_moves(board: Board) -> list[int]:
    """Centre columns first. Good moves tend to be central, so trying them first lets
    alpha-beta cut off more of the tree."""
    return sorted(legal_moves(board), key=lambda col: (abs(col - CENTRE), col))
