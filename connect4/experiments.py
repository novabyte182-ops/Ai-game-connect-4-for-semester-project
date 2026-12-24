"""Experiments that produce the numbers and charts used in the report.

Run:  python -m connect4.experiments pruning
      python -m connect4.experiments tournament
      python -m connect4.experiments uncertainty
      python -m connect4.experiments charts
Results are written to results/ as JSON, charts as PNG.
"""
import json
import os
import random
import sys
import time

from connect4.agent import PLAYER_ONE, empty_board, legal_moves
from connect4.game import drop, is_terminal, other
from connect4.match import play_detailed, random_opening
from connect4.players.alphabeta_player import AlphaBetaPlayer
from connect4.players.expectimax_player import ExpectimaxPlayer
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.noisy_player import NoisyPlayer
from connect4.tournament import default_contestants, run_round_robin, save_results

OUT = "results"


def _save(name: str, data) -> None:
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(data, f, indent=2)


def _load(name: str):
    with open(os.path.join(OUT, name)) as f:
        return json.load(f)


def sample_positions(count: int = 12, seed: int = 1):
    """Unfinished mid-game positions made by seeded random play."""
    rng, positions = random.Random(seed), []
    while len(positions) < count:
        board, player = empty_board(), PLAYER_ONE
        for _ in range(rng.randint(8, 14)):
            if is_terminal(board):
                break
            board = drop(board, rng.choice(legal_moves(board)), player)
            player = other(player)
        if not is_terminal(board):
            positions.append((board, player))
    return positions


def pruning_experiment() -> dict:
    """Minimax vs alpha-beta vs alpha-beta with move ordering: same answer, fewer states?"""
    positions = sample_positions()
    rows = []
    for depth in (2, 3, 4, 5):
        row = {"depth": depth}
        for label, make in (
            ("minimax", lambda d: MinimaxPlayer(d)),
            ("alphabeta", lambda d: AlphaBetaPlayer(d, ordering=False)),
            ("alphabeta_ordered", lambda d: AlphaBetaPlayer(d, ordering=True)),
        ):
            states, seconds, scores = 0, 0.0, []
            for board, player in positions:
                p = make(depth)
                started = time.perf_counter()
                p.choose_move(board, player)
                seconds += time.perf_counter() - started
                states += p.states_explored
                scores.append(p.last_score)
            row[label] = {"avg_states": round(states / len(positions), 1),
                          "avg_ms": round(1000 * seconds / len(positions), 2)}
            row[label + "_scores"] = scores
        row["scores_identical"] = (row["minimax_scores"] == row["alphabeta_scores"] == row["alphabeta_ordered_scores"])
        for key in ("minimax_scores", "alphabeta_scores", "alphabeta_ordered_scores"):
            del row[key]
        rows.append(row)
    result = {"positions": len(positions), "rows": rows}
    _save("pruning.json", result)
    return result


def tournament_experiment(games: int = 30, seed: int = 42) -> dict:
    results = run_round_robin(default_contestants(), games, seed)
    save_results(results, OUT)
    return results


def uncertainty_experiment(games_per_color: int = 30, seed: int = 11) -> dict:
    """Minimax vs expectimax against opponents that sometimes play a random move."""
    rows = []
    for epsilon in (0.0, 0.25, 0.5, 0.75):
        row = {"opponent_random_rate": epsilon}
        for label, make in (("minimax", lambda: MinimaxPlayer(3)),
                            ("expectimax", lambda: ExpectimaxPlayer(3, epsilon=0.5))):
            points = games = 0
            for colour in (1, 2):
                for g in range(games_per_color):
                    game_seed = seed * 1000 + g
                    opening = random_opening(game_seed)
                    opponent = NoisyPlayer(AlphaBetaPlayer(3), epsilon, seed=game_seed)
                    me = make()
                    first, second = (me, opponent) if colour == 1 else (opponent, me)
                    winner = play_detailed(first, second, opening).winner
                    points += 1 if winner == colour else (0.5 if winner == 0 else 0)
                    games += 1
            row[label] = round(points / games, 3)
        rows.append(row)
    result = {"games_per_row": 2 * games_per_color, "opponent": "alphabeta-d3 with random moves",
              "expectimax_model_epsilon": 0.5, "rows": rows}
    _save("uncertainty.json", result)
    return result


def make_charts() -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    pruning = _load("pruning.json")
    depths = [r["depth"] for r in pruning["rows"]]
    fig, ax = plt.subplots(figsize=(7, 4))
    width = 0.27
    for i, (key, label) in enumerate((("minimax", "Minimax"), ("alphabeta", "Alpha-beta"),
                                      ("alphabeta_ordered", "Alpha-beta + move ordering"))):
        ax.bar([d + (i - 1) * width for d in depths], [r[key]["avg_states"] for r in pruning["rows"]],
               width, label=label)
    ax.set_yscale("log")
    ax.set_xticks(depths)
    ax.set_xlabel("Search depth (moves ahead)")
    ax.set_ylabel("Positions checked per move (log scale)")
    ax.set_title("Pruning checks far fewer positions for the same answer")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "pruning_states.png"), dpi=140)
    plt.close(fig)

    tournament = _load("tournament.json")
    names = [r["player"] for r in tournament["standings"]]
    scores = [r["win_rate"] for r in tournament["standings"]]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(names[::-1], scores[::-1], color="#3b6fb6")
    ax.set_xlim(0, 1)
    ax.set_xlabel("Score (win = 1, draw = 0.5)")
    ax.set_title(f"Round-robin tournament ({tournament['games_per_pair']} games per pairing)")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "tournament_scores.png"), dpi=140)
    plt.close(fig)

    unc = _load("uncertainty.json")
    eps = [r["opponent_random_rate"] for r in unc["rows"]]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(eps, [r["minimax"] for r in unc["rows"]], "o-", label="Minimax (assumes perfect opponent)")
    ax.plot(eps, [r["expectimax"] for r in unc["rows"]], "s-", label="Expectimax (models mistakes)")
    ax.set_ylim(0, 1)
    ax.set_xlabel("How often the opponent plays a random move")
    ax.set_ylabel("Score (win = 1, draw = 0.5)")
    ax.set_title("Minimax vs expectimax against imperfect opponents")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "uncertainty.png"), dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else "all"
    if step in ("pruning", "all"):
        print(json.dumps(pruning_experiment(), indent=1))
    if step in ("tournament", "all"):
        print(json.dumps(tournament_experiment()["standings"], indent=1))
    if step in ("uncertainty", "all"):
        print(json.dumps(uncertainty_experiment(), indent=1))
    if step in ("charts", "all"):
        make_charts()
