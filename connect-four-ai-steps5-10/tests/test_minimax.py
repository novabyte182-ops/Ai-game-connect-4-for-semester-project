from connect4.agent import PLAYER_ONE, PLAYER_TWO, empty_board, legal_moves
from connect4.game import drop
from connect4.match import play_game
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.random_player import RandomPlayer


def board_from(moves):
    board = empty_board()
    for col, player in moves:
        board = drop(board, col, player)
    return board


def test_takes_immediate_win():
    board = board_from([(0, 1), (1, 1), (2, 1), (6, 2), (6, 2)])
    assert MinimaxPlayer(depth=2).choose_move(board, PLAYER_ONE) == 3


def test_blocks_opponent_win():
    board = board_from([(0, 2), (1, 2), (2, 2), (6, 1)])
    assert MinimaxPlayer(depth=2).choose_move(board, PLAYER_ONE) == 3


def test_finds_two_move_forced_win():
    # Player 1 has discs at columns 1 and 2 on the bottom row (columns 0 and 4 free,
    # both ends open): playing 3 or 0/4 creates two winning threats at once.
    board = board_from([(1, 1), (6, 2), (2, 1), (6, 2)])
    move = MinimaxPlayer(depth=4).choose_move(board, PLAYER_ONE)
    assert move in (0, 3)


def test_only_legal_moves_and_counts_states():
    board = board_from([(0, 1), (0, 2)] * 3)  # column 0 full
    player = MinimaxPlayer(depth=3)
    assert player.choose_move(board, PLAYER_ONE) in legal_moves(board)
    assert player.states_explored > 0


def test_same_position_gives_same_move():
    board = board_from([(3, 1), (3, 2), (2, 1)])
    assert MinimaxPlayer(depth=3).choose_move(board, PLAYER_TWO) == MinimaxPlayer(depth=3).choose_move(board, PLAYER_TWO)


def test_deeper_search_explores_more_states():
    shallow, deep = MinimaxPlayer(depth=2), MinimaxPlayer(depth=4)
    shallow.choose_move(empty_board(), PLAYER_ONE)
    deep.choose_move(empty_board(), PLAYER_ONE)
    assert deep.states_explored > shallow.states_explored


def test_minimax_beats_random():
    wins = sum(play_game(MinimaxPlayer(depth=3), RandomPlayer(seed)) == PLAYER_ONE for seed in range(10))
    assert wins == 10
