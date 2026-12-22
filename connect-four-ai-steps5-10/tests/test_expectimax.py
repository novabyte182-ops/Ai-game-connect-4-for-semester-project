import random

import pytest

from connect4.agent import PLAYER_ONE, empty_board, legal_moves
from connect4.game import drop, is_terminal, other
from connect4.players.expectimax_player import ExpectimaxPlayer
from connect4.players.factory import DIFFICULTY_DEPTH, KINDS, create_player
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.noisy_player import NoisyPlayer
from connect4.players.random_player import RandomPlayer


def random_position(seed, plies):
    rng = random.Random(seed)
    board, player = empty_board(), PLAYER_ONE
    for _ in range(plies):
        if is_terminal(board):
            break
        board = drop(board, rng.choice(legal_moves(board)), player)
        player = other(player)
    return board, player


def test_epsilon_zero_equals_minimax():
    for seed in range(10):
        board, player = random_position(seed, 5 + seed)
        if is_terminal(board):
            continue
        mm, ex = MinimaxPlayer(3), ExpectimaxPlayer(3, epsilon=0.0)
        assert mm.choose_move(board, player) == ex.choose_move(board, player)
        assert mm.last_score == ex.last_score


def test_bad_epsilon_rejected():
    with pytest.raises(ValueError):
        ExpectimaxPlayer(epsilon=1.5)


def test_expectimax_plays_legal_moves():
    board, player = random_position(2, 9)
    assert ExpectimaxPlayer(3, 0.5).choose_move(board, player) in legal_moves(board)


def test_noisy_player_is_repeatable_and_legal():
    board, player = random_position(4, 8)
    a = NoisyPlayer(MinimaxPlayer(2), 0.5, seed=1)
    b = NoisyPlayer(MinimaxPlayer(2), 0.5, seed=1)
    moves_a = [a.choose_move(board, player) for _ in range(10)]
    assert moves_a == [b.choose_move(board, player) for _ in range(10)]
    assert all(m in legal_moves(board) for m in moves_a)


def test_factory_builds_every_kind_and_difficulty():
    for kind in KINDS:
        for difficulty in DIFFICULTY_DEPTH:
            assert create_player(kind, difficulty, seed=1).choose_move(empty_board(), 1) in legal_moves(empty_board())


def test_factory_rejects_unknown_input():
    with pytest.raises(ValueError):
        create_player("magic")
    with pytest.raises(ValueError):
        create_player("alphabeta", "impossible")


def test_harder_difficulty_searches_deeper():
    assert create_player("alphabeta", "hard").depth > create_player("alphabeta", "easy").depth
