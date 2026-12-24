from connect4.agent import PLAYER_ONE, PLAYER_TWO, empty_board
from connect4.demo import play_and_print
from connect4.game import drop
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.random_player import RandomPlayer
from connect4.render import board_to_text


def test_empty_board_text():
    text = board_to_text(empty_board()).splitlines()
    assert text[0] == ". . . . . . ." and text[-1] == "1 2 3 4 5 6 7" and len(text) == 7


def test_discs_are_drawn_at_the_bottom():
    board = drop(drop(empty_board(), 0, PLAYER_ONE), 0, PLAYER_TWO)
    lines = board_to_text(board).splitlines()
    assert lines[5].startswith("X") and lines[4].startswith("O")


def test_demo_game_prints_a_result(capsys):
    champion = play_and_print(GreedyPlayer(), RandomPlayer(3), opening=[3, 3])
    out = capsys.readouterr().out
    assert champion in (0, 1, 2)
    assert "Winner:" in out or "Draw." in out
    assert "Random opening columns: [4, 4]" in out
