"""Game logic for human-vs-AI play, kept separate from the screen so it can be tested."""
import time
from dataclasses import dataclass

from connect4.agent import PLAYER_ONE, PLAYER_TWO, empty_board, legal_moves
from connect4.game import drop, is_draw, other, winner
from connect4.players.factory import DIFFICULTY_DEPTH, create_player


@dataclass
class AIMove:
    column: int
    milliseconds: float
    states: int
    score: float
    depth: int


class GameSession:
    HUMAN, AI = PLAYER_ONE, PLAYER_TWO

    def __init__(self, difficulty: str = "medium"):
        self.set_difficulty(difficulty)
        self.reset()

    def set_difficulty(self, difficulty: str) -> None:
        self.difficulty = difficulty
        self.ai = create_player("alphabeta", difficulty)

    def reset(self) -> None:
        self.board = empty_board()
        self.turn = self.HUMAN
        self.last_ai_move = None

    @property
    def depth(self) -> int:
        return DIFFICULTY_DEPTH[self.difficulty]

    @property
    def over(self) -> bool:
        return winner(self.board) != 0 or is_draw(self.board)

    @property
    def result(self):
        """'human', 'ai', 'draw' or None while the game is still running."""
        champion = winner(self.board)
        if champion == self.HUMAN:
            return "human"
        if champion == self.AI:
            return "ai"
        return "draw" if is_draw(self.board) else None

    def human_move(self, col: int) -> bool:
        if self.over or self.turn != self.HUMAN or col not in legal_moves(self.board):
            return False
        self.board = drop(self.board, col, self.HUMAN)
        self.turn = other(self.HUMAN)
        return True

    def ai_move(self):
        if self.over or self.turn != self.AI:
            return None
        started = time.perf_counter()
        col = self.ai.choose_move(self.board, self.AI)
        millis = 1000 * (time.perf_counter() - started)
        self.board = drop(self.board, col, self.AI)
        self.turn = other(self.AI)
        self.last_ai_move = AIMove(col, millis, self.ai.states_explored, self.ai.last_score, self.ai.depth)
        return self.last_ai_move
