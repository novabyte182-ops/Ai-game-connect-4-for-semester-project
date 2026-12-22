"""Minimax: look `depth` moves ahead, assuming the opponent also plays their best.

We (the maximiser) pick the move with the highest score.
The opponent (the minimiser) picks the move with the lowest score for us.
"""
from connect4.agent import Agent, Board, legal_moves, require_depth, require_moves
from connect4.evaluation import evaluate
from connect4.game import drop, other
from connect4.search_common import terminal_score


class MinimaxPlayer(Agent):
    name = "minimax"

    def __init__(self, depth: int = 4):
        self.depth = require_depth(depth)
        self.states_explored = 0  # counted for the comparison later
        self.last_score = 0

    def choose_move(self, board: Board, player: int) -> int:
        self.states_explored = 0
        best_move, best_score = None, float("-inf")
        for col in require_moves(board):
            score = self._minimax(drop(board, col, player), self.depth - 1, False, player)
            if score > best_score:  # strict ">" keeps the first best move: repeatable
                best_move, best_score = col, score
        self.last_score = best_score
        return best_move

    def _minimax(self, board: Board, depth: int, maximising: bool, me: int) -> float:
        self.states_explored += 1
        end = terminal_score(board, depth, me)
        if end is not None:
            return end
        if depth == 0:
            return evaluate(board, me)

        mover = me if maximising else other(me)
        scores = (
            self._minimax(drop(board, col, mover), depth - 1, not maximising, me)
            for col in legal_moves(board)
        )
        return max(scores) if maximising else min(scores)
