"""Create players by name, with difficulty levels (used by the tournament and the game screen)."""
from connect4.agent import Agent
from connect4.players.alphabeta_player import AlphaBetaPlayer
from connect4.players.expectimax_player import ExpectimaxPlayer
from connect4.players.greedy_player import GreedyPlayer
from connect4.players.minimax_player import MinimaxPlayer
from connect4.players.random_player import RandomPlayer

# Difficulty = how many moves ahead the AI searches.
DIFFICULTY_DEPTH = {"easy": 2, "medium": 4, "hard": 6}
KINDS = ("random", "greedy", "minimax", "alphabeta", "expectimax")


def create_player(kind: str, difficulty: str = "medium", seed: int | None = None) -> Agent:
    if difficulty not in DIFFICULTY_DEPTH:
        raise ValueError(f"difficulty must be one of {sorted(DIFFICULTY_DEPTH)}")
    depth = DIFFICULTY_DEPTH[difficulty]
    if kind == "random":
        return RandomPlayer(seed)
    if kind == "greedy":
        return GreedyPlayer()
    if kind == "minimax":
        return MinimaxPlayer(depth=min(depth, 4))  # plain minimax is slow beyond depth 4
    if kind == "alphabeta":
        return AlphaBetaPlayer(depth=depth)
    if kind == "expectimax":
        return ExpectimaxPlayer(depth=min(depth, 4))  # no pruning, so keep it shallower
    raise ValueError(f"unknown player kind '{kind}'; choose from {KINDS}")
