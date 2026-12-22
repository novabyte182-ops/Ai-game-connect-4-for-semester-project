"""Play games between two agents, recording who won and how much thinking each side did."""
import random
import time
from dataclasses import dataclass, field

from connect4.agent import EMPTY, PLAYER_ONE, PLAYER_TWO, Agent, empty_board, legal_moves
from connect4.game import drop, is_terminal, other, winner


@dataclass
class GameResult:
    winner: int  # PLAYER_ONE, PLAYER_TWO or EMPTY (draw)
    moves: int = 0
    seconds: dict = field(default_factory=lambda: {PLAYER_ONE: 0.0, PLAYER_TWO: 0.0})
    states: dict = field(default_factory=lambda: {PLAYER_ONE: 0, PLAYER_TWO: 0})
    turns: dict = field(default_factory=lambda: {PLAYER_ONE: 0, PLAYER_TWO: 0})


def random_opening(seed: int, plies: int = 2) -> list[int]:
    """A few random starting moves, so repeated games between fixed players are not all identical."""
    rng = random.Random(seed)
    board, opening = empty_board(), []
    for ply in range(plies):
        col = rng.choice(legal_moves(board))
        opening.append(col)
        board = drop(board, col, PLAYER_ONE if ply % 2 == 0 else PLAYER_TWO)
    return opening


def play_detailed(first: Agent, second: Agent, opening: list[int] | None = None) -> GameResult:
    """`first` plays PLAYER_ONE and moves first. `opening` columns are played before the agents take over."""
    agents = {PLAYER_ONE: first, PLAYER_TWO: second}
    board, player = empty_board(), PLAYER_ONE
    result = GameResult(winner=EMPTY)
    for col in opening or []:
        board = drop(board, col, player)
        player = other(player)
    while not is_terminal(board):
        agent = agents[player]
        started = time.perf_counter()
        col = agent.choose_move(board, player)
        result.seconds[player] += time.perf_counter() - started
        result.states[player] += getattr(agent, "states_explored", 0)
        result.turns[player] += 1
        if col not in legal_moves(board):
            raise ValueError(f"{agent.name} chose an illegal move: {col!r}")
        board = drop(board, col, player)
        result.moves += 1
        player = other(player)
    result.winner = winner(board)
    return result


def play_game(first: Agent, second: Agent) -> int:
    """Return PLAYER_ONE, PLAYER_TWO, or EMPTY (0) for a draw."""
    return play_detailed(first, second).winner
