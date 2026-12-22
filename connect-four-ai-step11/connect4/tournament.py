"""Reproducible round-robin tournament.

Every contestant plays every other contestant, as both first and second player, over many
games. Each game starts from a seeded random opening (the same opening is used for both
colours, so the matchup is fair). Same seed -> same results.

Run:  python -m connect4.tournament --games 10 --seed 42 --out results
"""
import argparse
import csv
import json
import os
from collections import defaultdict
from itertools import permutations

from connect4.match import play_detailed, random_opening
from connect4.players.alphabeta_player import AlphaBetaPlayer
from connect4.players.expectimax_player import ExpectimaxPlayer
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.random_player import RandomPlayer


def default_contestants():
    """name -> function(seed) that builds a fresh player."""
    return {
        "random": lambda seed: RandomPlayer(seed),
        "greedy": lambda seed: GreedyPlayer(),
        "minimax-d3": lambda seed: MinimaxPlayer(depth=3),
        "alphabeta-d4": lambda seed: AlphaBetaPlayer(depth=4),
        "expectimax-d3": lambda seed: ExpectimaxPlayer(depth=3, epsilon=0.3),
    }


def run_round_robin(contestants: dict, games_per_pair: int = 10, seed: int = 42, opening_plies: int = 2) -> dict:
    """Return per-contestant standings and a head-to-head table."""
    if len(contestants) < 2:
        raise ValueError("a tournament needs at least 2 contestants")
    if games_per_pair < 1:
        raise ValueError("games_per_pair must be at least 1")
    stats = {name: defaultdict(float) for name in contestants}
    head_to_head = defaultdict(lambda: {"wins": 0, "losses": 0, "draws": 0})
    for first_name, second_name in permutations(contestants, 2):
        for game in range(games_per_pair):
            game_seed = seed * 1000 + game
            opening = random_opening(game_seed, opening_plies)
            first = contestants[first_name](game_seed)
            second = contestants[second_name](game_seed + 1)
            result = play_detailed(first, second, opening)
            for name, player_number in ((first_name, 1), (second_name, 2)):
                s = stats[name]
                s["games"] += 1
                s["seconds"] += result.seconds[player_number]
                s["states"] += result.states[player_number]
                s["turns"] += result.turns[player_number]
            if result.winner == 0:
                outcome = {first_name: "draws", second_name: "draws"}
            else:
                win, lose = (first_name, second_name) if result.winner == 1 else (second_name, first_name)
                outcome = {win: "wins", lose: "losses"}
            for name, kind in outcome.items():
                stats[name][kind] += 1
                other_name = second_name if name == first_name else first_name
                key = f"{name} vs {other_name}"
                head_to_head[key][{"wins": "wins", "losses": "losses", "draws": "draws"}[kind]] += 1
    standings = []
    for name, s in stats.items():
        games = int(s["games"])
        turns = max(s["turns"], 1)
        standings.append({
            "player": name,
            "games": games,
            "wins": int(s["wins"]),
            "losses": int(s["losses"]),
            "draws": int(s["draws"]),
            "win_rate": round((s["wins"] + 0.5 * s["draws"]) / games, 3),
            "avg_ms_per_move": round(1000 * s["seconds"] / turns, 3),
            "avg_states_per_move": round(s["states"] / turns, 1),
        })
    standings.sort(key=lambda row: row["win_rate"], reverse=True)
    return {"seed": seed, "games_per_pair": games_per_pair, "opening_plies": opening_plies,
            "standings": standings, "head_to_head": dict(head_to_head)}


def save_results(results: dict, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "tournament.json"), "w") as f:
        json.dump(results, f, indent=2)
    with open(os.path.join(out_dir, "tournament.csv"), "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(results["standings"][0]))
        writer.writeheader()
        writer.writerows(results["standings"])


def format_table(results: dict) -> str:
    header = f"{'player':<16}{'W':>5}{'L':>5}{'D':>5}{'score':>8}{'ms/move':>10}{'states/move':>13}"
    lines = [header, "-" * len(header)]
    for r in results["standings"]:
        lines.append(f"{r['player']:<16}{r['wins']:>5}{r['losses']:>5}{r['draws']:>5}"
                     f"{r['win_rate']:>8.3f}{r['avg_ms_per_move']:>10.2f}{r['avg_states_per_move']:>13.1f}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Connect Four round-robin tournament")
    parser.add_argument("--games", type=int, default=10, help="games per ordered pair of players")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    try:
        results = run_round_robin(default_contestants(), args.games, args.seed)
    except ValueError as error:
        parser.error(str(error))
    save_results(results, args.out)
    print(format_table(results))


if __name__ == "__main__":
    main()
