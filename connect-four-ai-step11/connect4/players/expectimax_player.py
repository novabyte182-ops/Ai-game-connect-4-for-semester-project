"""Expectimax: decide when the opponent may NOT play perfectly.

Minimax assumes the opponent always plays their best move. Expectimax uses a simple
opponent model instead: with probability `epsilon` the opponent plays a random legal
move, otherwise their best move. Their turn is therefore an average (a "chance node"):

    value = (1 - epsilon) * (opponent's best move for us = the minimum)
            +  epsilon    * (average over all their moves)

epsilon = 0 gives exactly minimax. epsilon = 1 means a purely random opponent.
We maximise the expected score, which is the rational choice under uncertainty.
"""
from connect4.agent import Agent, Board, legal_moves, require_depth, require_moves
from connect4.evaluation import evaluate
from connect4.game import drop, other
from connect4.search_common import terminal_score


class ExpectimaxPlayer(Agent):
    name = "expectimax"

    def __init__(self, depth: int = 3, epsilon: float = 0.3):
        if not 0.0 <= epsilon <= 1.0:
            raise ValueError("epsilon must be between 0 and 1")
        self.depth = require_depth(depth)
        self.epsilon = epsilon
        self.states_explored = 0
        self.last_score = 0.0

    def choose_move(self, board: Board, player: int) -> int:
        self.states_explored = 0
        best_move, best_score = None, float("-inf")
        for col in require_moves(board):
            score = self._value(drop(board, col, player), self.depth - 1, False, player)
            if score > best_score:
                best_move, best_score = col, score
        self.last_score = best_score
        return best_move

    def _value(self, board: Board, depth: int, maximising: bool, me: int) -> float:
        self.states_explored += 1
        end = terminal_score(board, depth, me)
        if end is not None:
            return end
        if depth == 0:
            return evaluate(board, me)

        mover = me if maximising else other(me)
        values = [self._value(drop(board, col, mover), depth - 1, not maximising, me) for col in legal_moves(board)]
        if maximising:
            return max(values)
        return (1 - self.epsilon) * min(values) + self.epsilon * (sum(values) / len(values))
