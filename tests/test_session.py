from connect4.agent import PLAYER_ONE, PLAYER_TWO, empty_board
from connect4.game import drop, winning_line
from connect4.session import GameSession


def test_winning_line_finds_the_four_cells():
    board = empty_board()
    for col in range(4):
        board = drop(board, col, PLAYER_ONE)
    assert sorted(winning_line(board)) == [(5, 0), (5, 1), (5, 2), (5, 3)]
    assert winning_line(empty_board()) is None


def test_human_then_ai_take_turns():
    session = GameSession("easy")
    assert session.human_move(3)
    assert not session.human_move(3)  # not the human's turn any more
    move = session.ai_move()
    assert move is not None and session.turn == PLAYER_ONE
    assert move.states > 0 and move.depth == 2


def test_ai_cannot_move_out_of_turn():
    assert GameSession("easy").ai_move() is None


def test_illegal_column_is_rejected():
    session = GameSession("easy")
    assert not session.human_move(9)


def test_difficulty_changes_search_depth():
    session = GameSession("easy")
    assert session.depth == 2
    session.set_difficulty("hard")
    assert session.depth == 6 and session.ai.depth == 6


def test_reset_starts_a_fresh_game():
    session = GameSession("easy")
    session.human_move(0)
    session.ai_move()
    session.reset()
    assert session.board == empty_board() and session.last_ai_move is None


def test_full_game_ends_with_a_result():
    session = GameSession("easy")
    while not session.over:
        if session.turn == PLAYER_ONE:
            from connect4.agent import legal_moves
            session.human_move(legal_moves(session.board)[0])
        else:
            session.ai_move()
    assert session.result in ("human", "ai", "draw")
