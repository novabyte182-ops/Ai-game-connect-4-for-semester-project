"""Watch two players play one game in the terminal.

Examples:
    python -m connect4.demo --first alphabeta --second greedy --seed 1
    python -m connect4.demo --first expectimax --second random --difficulty hard
Player one is drawn as X and moves first; player two is O.
"""
import argparse

from connect4.agent import PLAYER_ONE, PLAYER_TWO, empty_board
from connect4.game import drop, is_terminal, other, winner
from connect4.match import random_opening
from connect4.players.factory import DIFFICULTY_DEPTH, KINDS, create_player
from connect4.render import board_to_text


def play_and_print(first, second, opening=()):
    agents = {PLAYER_ONE: first, PLAYER_TWO: second}
    board, player, move_number = empty_board(), PLAYER_ONE, 0
    for col in opening:
        board = drop(board, col, player)
        player = other(player)
        move_number += 1
    if opening:
        print(f"Random opening columns: {[c + 1 for c in opening]}\n")
    print(board_to_text(board) + "\n")
    while not is_terminal(board):
        agent = agents[player]
        col = agent.choose_move(board, player)
        board = drop(board, col, player)
        move_number += 1
        symbol = "X" if player == PLAYER_ONE else "O"
        checked = getattr(agent, "states_explored", None)
        extra = f" (checked {checked} positions)" if checked else ""
        print(f"Move {move_number}: {agent.name} ({symbol}) plays column {col + 1}{extra}")
        print(board_to_text(board) + "\n")
        player = other(player)
    champion = winner(board)
    print("Draw." if champion == 0 else f"Winner: {agents[champion].name} ({'X' if champion == PLAYER_ONE else 'O'})")
    return champion


def main() -> None:
    parser = argparse.ArgumentParser(description="Watch two Connect Four players")
    parser.add_argument("--first", choices=KINDS, default="alphabeta")
    parser.add_argument("--second", choices=KINDS, default="greedy")
    parser.add_argument("--difficulty", choices=sorted(DIFFICULTY_DEPTH), default="medium")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--opening-plies", type=int, default=2)
    args = parser.parse_args()
    first = create_player(args.first, args.difficulty, args.seed)
    second = create_player(args.second, args.difficulty, args.seed + 1)
    play_and_print(first, second, random_opening(args.seed, args.opening_plies))


if __name__ == "__main__":
    main()
