import pytest

from connect4.agent import COLS, EMPTY, PLAYER_ONE, PLAYER_TWO, ROWS, empty_board, legal_moves
from connect4.game import drop, is_draw, is_terminal, other, winner


def play(moves):
    """moves is a list of columns; players alternate starting with PLAYER_ONE."""
    board, player = empty_board(), PLAYER_ONE
    for col in moves:
        board = drop(board, col, player)
        player = other(player)
    return board


def test_disc_falls_to_bottom():
    board = drop(empty_board(), 3, PLAYER_ONE)
    assert board[ROWS - 1][3] == PLAYER_ONE


def test_discs_stack():
    board = drop(drop(empty_board(), 3, PLAYER_ONE), 3, PLAYER_TWO)
    assert board[ROWS - 1][3] == PLAYER_ONE and board[ROWS - 2][3] == PLAYER_TWO


def test_drop_does_not_change_original_board():
    original = empty_board()
    drop(original, 0, PLAYER_ONE)
    assert original == empty_board()


def test_full_column_raises_error():
    board = play([0, 0, 0, 0, 0, 0])
    assert 0 not in legal_moves(board)
    with pytest.raises(ValueError):
        drop(board, 0, PLAYER_ONE)


def test_horizontal_win():
    assert winner(play([0, 0, 1, 1, 2, 2, 3])) == PLAYER_ONE


def test_vertical_win():
    assert winner(play([0, 1, 0, 1, 0, 1, 0])) == PLAYER_ONE


def test_diagonal_down_right_win():
    # Four discs stepping down and to the right, placed directly on the board
    board = [[EMPTY] * COLS for _ in range(ROWS)]
    for i in range(4):
        board[i][i] = PLAYER_TWO
    assert winner(tuple(map(tuple, board))) == PLAYER_TWO


def test_diagonal_down_left_win():
    board = [[EMPTY] * COLS for _ in range(ROWS)]
    for i in range(4):
        board[i][6 - i] = PLAYER_ONE
    assert winner(tuple(map(tuple, board))) == PLAYER_ONE


def test_three_in_a_row_is_not_a_win():
    assert winner(play([0, 0, 1, 1, 2])) == EMPTY


def test_empty_board_not_terminal():
    assert not is_terminal(empty_board())


def test_draw_detected():
    # Rows alternate in blocks that never make four in a row
    pattern = [[1, 1, 2, 2, 1, 1, 2],
               [2, 2, 1, 1, 2, 2, 1],
               [1, 1, 2, 2, 1, 1, 2],
               [2, 2, 1, 1, 2, 2, 1],
               [1, 1, 2, 2, 1, 1, 2],
               [2, 2, 1, 1, 2, 2, 1]]
    board = tuple(map(tuple, pattern))
    assert winner(board) == EMPTY
    assert is_draw(board) and is_terminal(board)
