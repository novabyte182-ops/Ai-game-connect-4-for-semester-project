"""Baseline 2: looks ONE move ahead only.

Order of preference:
1. Win right now.
2. Block the opponent's immediate win.
3. Otherwise play the legal column closest to the centre.
"""
from connect4.agent import COLS, Agent, Board, require_moves
from connect4.game import drop, other, winner


class GreedyPlayer(Agent):
    name = "greedy"

    def choose_move(self, board: Board, player: int) -> int:
        moves = require_moves(board)
        for col in moves:
            if winner(drop(board, col, player)) == player:
                return col
        for col in moves:
            if winner(drop(board, col, other(player))) == other(player):
                return col
        centre = COLS // 2
        return min(moves, key=lambda col: (abs(col - centre), col))
