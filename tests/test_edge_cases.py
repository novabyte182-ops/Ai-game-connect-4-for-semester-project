import os
import random

import pytest

from connect4.agent import COLS, EMPTY, PLAYER_ONE, PLAYER_TWO, ROWS, empty_board, legal_moves
from connect4.evaluation import WINDOWS
from connect4.game import drop, is_draw, is_terminal, other, winner, winning_line
from connect4.match import play_detailed
from connect4.players.alphabeta_player import AlphaBetaPlayer
from connect4.players.expectimax_player import ExpectimaxPlayer
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.noisy_player import NoisyPlayer
from connect4.players.random_player import RandomPlayer
from connect4.tournament import default_contestants, run_round_robin

DRAW_PATTERN = [[1, 1, 2, 2, 1, 1, 2],
                [2, 2, 1, 1, 2, 2, 1],
                [1, 1, 2, 2, 1, 1, 2],
                [2, 2, 1, 1, 2, 2, 1],
                [1, 1, 2, 2, 1, 1, 2],
                [2, 2, 1, 1, 2, 2, 1]]


def make(rows):
    return tuple(map(tuple, rows))


def all_players():
    return [RandomPlayer(1), GreedyPlayer(), MinimaxPlayer(2), AlphaBetaPlayer(2), ExpectimaxPlayer(2)]


# ---- rules at the edges of the board ----
@pytest.mark.parametrize("player", [PLAYER_ONE, PLAYER_TWO])
def test_every_possible_line_of_four_is_detected(player):
    """Cross-checks game.winner against the 69 windows built independently in evaluation.py."""
    assert len(WINDOWS) == 69
    for window in WINDOWS:
        grid = [[EMPTY] * COLS for _ in range(ROWS)]
        for row, col in window:
            grid[row][col] = player
        assert winner(make(grid)) == player
        assert sorted(winning_line(make(grid))) == sorted(window)


def test_three_of_a_window_is_never_a_win():
    for window in WINDOWS:
        grid = [[EMPTY] * COLS for _ in range(ROWS)]
        for row, col in window[:3]:
            grid[row][col] = PLAYER_ONE
        assert winner(make(grid)) == EMPTY


def test_win_on_the_very_last_move_is_a_win_not_a_draw():
    rows = [list(r) for r in DRAW_PATTERN]
    rows[0] = [1, 1, 1, 2, 2, 2, 0]
    board = make(rows)
    assert winner(board) == EMPTY and legal_moves(board) == [6]
    after = drop(board, 6, PLAYER_TWO)
    assert winner(after) == PLAYER_TWO
    assert not is_draw(after) and is_terminal(after)


def test_single_legal_move_is_always_chosen():
    rows = [list(r) for r in DRAW_PATTERN]
    rows[0][6] = 0
    board = make(rows)
    assert legal_moves(board) == [6]
    for player in all_players():
        assert player.choose_move(board, PLAYER_ONE) == 6


def test_negative_and_oversized_columns_are_rejected():
    for col in (-1, COLS, 99):
        with pytest.raises(ValueError):
            drop(empty_board(), col, PLAYER_ONE)


# ---- invalid input produces clear errors ----
def test_every_player_refuses_a_full_board():
    full = make(DRAW_PATTERN)
    for player in all_players():
        with pytest.raises(ValueError, match="board is full"):
            player.choose_move(full, PLAYER_ONE)


@pytest.mark.parametrize("depth", [0, -3])
def test_search_depth_below_one_is_rejected(depth):
    for build in (MinimaxPlayer, AlphaBetaPlayer, ExpectimaxPlayer):
        with pytest.raises(ValueError, match="depth"):
            build(depth)


def test_noise_rate_must_be_a_probability():
    for bad in (-0.1, 1.5):
        with pytest.raises(ValueError):
            NoisyPlayer(GreedyPlayer(), bad)


def test_tournament_rejects_impossible_settings():
    two = {k: v for k, v in default_contestants().items() if k in ("random", "greedy")}
    with pytest.raises(ValueError):
        run_round_robin(two, games_per_pair=0)
    with pytest.raises(ValueError):
        run_round_robin({"random": two["random"]}, games_per_pair=2)


def test_illegal_agent_move_names_the_culprit():
    class Cheater:
        name = "cheater"

        def choose_move(self, board, player):
            return None

    with pytest.raises(ValueError, match="cheater"):
        play_detailed(Cheater(), GreedyPlayer())


# ---- search correctness late in the game ----
def late_positions(count=8, seed=0):
    rng, found = random.Random(seed), []
    while len(found) < count:
        board, player = empty_board(), PLAYER_ONE
        for _ in range(rng.randint(24, 34)):
            if is_terminal(board):
                break
            board = drop(board, rng.choice(legal_moves(board)), player)
            player = other(player)
        if not is_terminal(board):
            found.append((board, player))
    return found


def test_alphabeta_and_expectimax_match_minimax_in_late_game():
    for board, player in late_positions():
        mm, ab, ex = MinimaxPlayer(3), AlphaBetaPlayer(3, ordering=True), ExpectimaxPlayer(3, epsilon=0.0)
        mm.choose_move(board, player)
        ab.choose_move(board, player)
        ex.choose_move(board, player)
        assert mm.last_score == ab.last_score == ex.last_score


# ---- screen: clicks that must do nothing ----
def test_screen_ignores_invalid_clicks():
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
    pygame = pytest.importorskip("pygame")
    from connect4.ui import BOARD_X, BOARD_Y, CELL, PANEL_X, App

    app = App()
    board_before = app.session.board
    click = lambda x: app.handle_click((x, BOARD_Y + 20))  # noqa: E731
    click(BOARD_X - 5)  # left of the board
    click(PANEL_X + 5)  # in the side panel area, outside the board
    assert app.anim is None and app.session.board == board_before

    app.ai_due = True  # AI is thinking: human clicks must be ignored
    click(BOARD_X + 3 * CELL + 10)
    assert app.anim is None and app.session.board == board_before
    app.ai_due = False

    column = [PLAYER_ONE, PLAYER_TWO] * 3  # fill column 0 without a win
    for player in column:
        app.session.board = drop(app.session.board, 0, player)
    app.shown_board = app.session.board
    click(BOARD_X + 10)  # full column
    assert app.anim is None

    won = empty_board()
    for col in range(4):
        won = drop(won, col, PLAYER_ONE)
    app.session.board, app.shown_board = won, won
    click(BOARD_X + 5 * CELL + 10)  # game already over
    assert app.anim is None and app.session.board == won
    pygame.quit()
