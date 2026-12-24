"""An imperfect opponent: wraps any player and, with probability `epsilon`, plays a random move.

Used to test expectimax against the kind of mistakes it models.
"""
import random

from connect4.agent import Agent, Board, require_moves


class NoisyPlayer(Agent):
    def __init__(self, base: Agent, epsilon: float = 0.3, seed: int | None = None):
        if not 0.0 <= epsilon <= 1.0:
            raise ValueError("epsilon must be between 0 and 1")
        self.base = base
        self.epsilon = epsilon
        self.rng = random.Random(seed)
        self.name = f"noisy-{base.name}"

    def choose_move(self, board: Board, player: int) -> int:
        if self.rng.random() < self.epsilon:
            return self.rng.choice(require_moves(board))
        return self.base.choose_move(board, player)
