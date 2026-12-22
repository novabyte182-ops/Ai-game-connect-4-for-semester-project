"""Alpha-beta pruning: gives the SAME answer as minimax but skips branches that cannot matter.

alpha = the best score the maximiser can already guarantee
beta  = the best score the minimiser can already guarantee
If alpha >= beta, the rest of this branch cannot change the result, so we stop (cut off).
"""
from connect4.agent import Agent, Board, legal_moves, require_depth, require_moves
from connect4.evaluation import evaluate
from connect4.game import drop, other
from connect4.search_common import ordered_moves, terminal_score


class AlphaBetaPlayer(Agent):
    name = "alphabeta"

    def __init__(self, depth: int = 4, ordering: bool = True):
        self.depth = require_depth(depth)
        self.ordering = ordering  # try centre columns first (heuristic move ordering)
        self.states_explored = 0
        self.last_score = 0

    def _moves(self, board: Board) -> list[int]:
        return ordered_moves(board) if self.ordering else legal_moves(board)

    def choose_move(self, board: Board, player: int) -> int:
        require_moves(board)
        self.states_explored = 0
        alpha, beta = float("-inf"), float("inf")
        best_move, best_score = None, float("-inf")
        for col in self._moves(board):
            score = self._search(drop(board, col, player), self.depth - 1, alpha, beta, False, player)
            if score > best_score:
                best_move, best_score = col, score
            alpha = max(alpha, best_score)
        self.last_score = best_score
        return best_move

    def _search(self, board: Board, depth: int, alpha: float, beta: float, maximising: bool, me: int) -> float:
        self.states_explored += 1
        end = terminal_score(board, depth, me)
        if end is not None:
            return end
        if depth == 0:
            return evaluate(board, me)

        mover = me if maximising else other(me)
        if maximising:
            value = float("-inf")
            for col in self._moves(board):
                value = max(value, self._search(drop(board, col, mover), depth - 1, alpha, beta, False, me))
                alpha = max(alpha, value)
                if alpha >= beta:
                    break  # cut-off
            return value
        value = float("inf")
        for col in self._moves(board):
            value = min(value, self._search(drop(board, col, mover), depth - 1, alpha, beta, True, me))
            beta = min(beta, value)
            if alpha >= beta:
                break  # cut-off
        return value
