import random

from connect4.agent import PLAYER_ONE, PLAYER_TWO, empty_board, legal_moves
from connect4.evaluation import WINDOWS, evaluate
from connect4.game import drop, is_terminal, other
from connect4.players.alphabeta_player import AlphaBetaPlayer
from connect4.players.minimax_player import MinimaxPlayer


def random_position(seed, plies):
    rng = random.Random(seed)
    board, player = empty_board(), PLAYER_ONE
    for _ in range(plies):
        if is_terminal(board):
            break
        board = drop(board, rng.choice(legal_moves(board)), player)
        player = other(player)
    return board, player


def test_there_are_69_windows():
    assert len(WINDOWS) == 69


def test_heuristic_is_symmetric():
    board, _ = random_position(3, 12)
    assert evaluate(board, PLAYER_ONE) == -evaluate(board, PLAYER_TWO)


def test_heuristic_likes_three_in_a_row_with_open_end():
    mine = drop(drop(drop(empty_board(), 0, 1), 1, 1), 2, 1)
    assert evaluate(mine, 1) > evaluate(empty_board(), 1)


def test_alphabeta_without_ordering_matches_minimax_exactly():
    for seed in range(15):
        board, player = random_position(seed, 6 + seed % 8)
        if is_terminal(board):
            continue
        mm, ab = MinimaxPlayer(depth=4), AlphaBetaPlayer(depth=4, ordering=False)
        assert mm.choose_move(board, player) == ab.choose_move(board, player)
        assert mm.last_score == ab.last_score


def test_ordering_keeps_the_same_score():
    for seed in range(15):
        board, player = random_position(seed + 100, 6 + seed % 8)
        if is_terminal(board):
            continue
        mm, ab = MinimaxPlayer(depth=4), AlphaBetaPlayer(depth=4, ordering=True)
        mm.choose_move(board, player)
        ab.choose_move(board, player)
        assert mm.last_score == ab.last_score


def test_pruning_explores_fewer_states():
    board, player = random_position(5, 10)
    mm, plain, ordered = MinimaxPlayer(4), AlphaBetaPlayer(4, ordering=False), AlphaBetaPlayer(4, ordering=True)
    for p in (mm, plain, ordered):
        p.choose_move(board, player)
    assert plain.states_explored < mm.states_explored
    assert ordered.states_explored <= plain.states_explored
