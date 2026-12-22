from connect4.agent import COLS, PLAYER_ONE, PLAYER_TWO, empty_board, legal_moves
from connect4.game import drop
from connect4.match import play_game
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.random_player import RandomPlayer


def board_from(moves_by_player):
    board = empty_board()
    for col, player in moves_by_player:
        board = drop(board, col, player)
    return board


def test_random_player_only_plays_legal_moves():
    board = board_from([(0, PLAYER_ONE), (0, PLAYER_TWO)] * 3)  # column 0 is full
    player = RandomPlayer(seed=1)
    for _ in range(50):
        assert player.choose_move(board, PLAYER_ONE) in legal_moves(board)


def test_random_player_is_repeatable_with_same_seed():
    a, b = RandomPlayer(seed=7), RandomPlayer(seed=7)
    board = empty_board()
    assert [a.choose_move(board, 1) for _ in range(10)] == [b.choose_move(board, 1) for _ in range(10)]


def test_greedy_takes_immediate_win():
    board = board_from([(0, PLAYER_ONE), (1, PLAYER_ONE), (2, PLAYER_ONE), (6, PLAYER_TWO), (6, PLAYER_TWO)])
    assert GreedyPlayer().choose_move(board, PLAYER_ONE) == 3


def test_greedy_blocks_opponent_win():
    board = board_from([(0, PLAYER_TWO), (1, PLAYER_TWO), (2, PLAYER_TWO), (6, PLAYER_ONE)])
    assert GreedyPlayer().choose_move(board, PLAYER_ONE) == 3


def test_greedy_prefers_centre_on_empty_board():
    assert GreedyPlayer().choose_move(empty_board(), PLAYER_ONE) == COLS // 2


def test_greedy_never_picks_full_column():
    board = board_from([(3, PLAYER_ONE), (3, PLAYER_TWO)] * 3)  # centre column full
    assert GreedyPlayer().choose_move(board, PLAYER_ONE) != 3


def test_games_finish_and_greedy_beats_random():
    greedy_wins = 0
    for seed in range(20):
        if play_game(GreedyPlayer(), RandomPlayer(seed)) == PLAYER_ONE:
            greedy_wins += 1
    assert greedy_wins >= 15
