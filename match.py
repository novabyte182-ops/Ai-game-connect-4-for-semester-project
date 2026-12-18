"""Play one game between two agents."""
from connect4.agent import EMPTY, PLAYER_ONE, PLAYER_TWO, Agent, empty_board
from connect4.game import drop, is_terminal, other, winner


def play_game(first: Agent, second: Agent) -> int:
    """Return PLAYER_ONE, PLAYER_TWO, or EMPTY (0) for a draw. `first` moves first."""
    agents = {PLAYER_ONE: first, PLAYER_TWO: second}
    board, player = empty_board(), PLAYER_ONE
    while not is_terminal(board):
        board = drop(board, agents[player].choose_move(board, player), player)
        player = other(player)
    return winner(board)
