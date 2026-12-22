"""Baseline 1: picks any legal column at random."""
import random

from connect4.agent import Agent, Board, require_moves


class RandomPlayer(Agent):
    name = "random"

    def __init__(self, seed: int | None = None):
        self.rng = random.Random(seed)  # fixed seed -> repeatable results

    def choose_move(self, board: Board, player: int) -> int:
        return self.rng.choice(require_moves(board))
