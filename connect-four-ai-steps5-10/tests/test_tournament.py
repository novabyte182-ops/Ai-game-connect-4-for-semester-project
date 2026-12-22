from connect4.agent import PLAYER_ONE
from connect4.match import play_detailed, play_game, random_opening
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.random_player import RandomPlayer
from connect4.tournament import default_contestants, run_round_robin


def test_random_opening_is_repeatable_and_legal():
    assert random_opening(5, 4) == random_opening(5, 4)
    assert len(random_opening(5, 4)) == 4


def test_game_result_records_metrics():
    result = play_detailed(MinimaxPlayer(2), GreedyPlayer(), random_opening(1))
    assert result.moves > 0 and result.turns[PLAYER_ONE] > 0
    assert result.states[PLAYER_ONE] > 0 and result.seconds[PLAYER_ONE] > 0


def test_play_game_still_returns_winner_only():
    assert play_game(GreedyPlayer(), RandomPlayer(1)) in (0, 1, 2)


def test_tournament_is_reproducible():
    contestants = {k: v for k, v in default_contestants().items() if k in ("random", "greedy", "minimax-d3")}
    a = run_round_robin(contestants, games_per_pair=3, seed=7)
    b = run_round_robin(contestants, games_per_pair=3, seed=7)
    strip = lambda r: [(s["player"], s["wins"], s["losses"], s["draws"]) for s in r["standings"]]
    assert strip(a) == strip(b)


def test_tournament_counts_add_up():
    contestants = {k: v for k, v in default_contestants().items() if k in ("random", "greedy")}
    results = run_round_robin(contestants, games_per_pair=4, seed=3)
    for row in results["standings"]:
        assert row["wins"] + row["losses"] + row["draws"] == row["games"] == 8
    assert results["standings"][0]["player"] == "greedy"
