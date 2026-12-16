from connect4.agent import COLS, PLAYER_ONE, empty_board, legal_moves


def test_all_columns_open_on_empty_board():
    assert legal_moves(empty_board()) == list(range(COLS))


def test_full_column_is_not_legal():
    board = [list(row) for row in empty_board()]
    for row in board:
        row[3] = PLAYER_ONE
    assert 3 not in legal_moves(tuple(map(tuple, board)))
