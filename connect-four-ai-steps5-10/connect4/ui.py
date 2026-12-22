"""Pygame screen: play Connect Four against the alpha-beta AI.

Run:  python -m connect4.ui
Click a column to drop a disc. Pick a difficulty on the right. The panel shows how the AI thought.
"""
import os

import pygame

from connect4.agent import COLS, EMPTY, ROWS
from connect4.game import winning_line
from connect4.players.factory import DIFFICULTY_DEPTH
from connect4.session import GameSession

CELL, BOARD_X, BOARD_Y = 96, 24, 170
PANEL_X = BOARD_X + COLS * CELL + 24
WIDTH, HEIGHT = PANEL_X + 270, BOARD_Y + ROWS * CELL + 24

BG, BOARD_BLUE, TEXT, MUTED = (16, 22, 40), (36, 88, 196), (236, 241, 252), (140, 153, 182)
HUMAN_COLOUR, AI_COLOUR, PANEL, ACCENT = (232, 72, 72), (250, 205, 62), (27, 36, 64), (70, 190, 140)
LEVELS = ("easy", "medium", "hard")


class App:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Connect Four vs AI")
        self.clock = pygame.time.Clock()
        self.title_font = pygame.font.Font(None, 54)
        self.font = pygame.font.Font(None, 30)
        self.small = pygame.font.Font(None, 25)
        self.session = GameSession("medium")
        self.anim = None  # falling disc: dict(col, row, player, y, vy, target_y)
        self.shown_board = self.session.board
        self.ai_due = False
        self.mouse_x = BOARD_X + CELL * 3
        self.buttons = {lvl: pygame.Rect(PANEL_X, 200 + i * 52, 250, 42) for i, lvl in enumerate(LEVELS)}
        self.new_button = pygame.Rect(PANEL_X, 380, 250, 46)

    # ---- helpers ----
    def column_at(self, x):
        col = (x - BOARD_X) // CELL
        return col if 0 <= col < COLS else None

    def start_fall(self, col, player, new_board):
        row = max(r for r in range(ROWS) if self.shown_board[r][col] == EMPTY)
        self.anim = {"col": col, "row": row, "player": player, "y": float(BOARD_Y - CELL),
                     "vy": 0.0, "target_y": BOARD_Y + row * CELL, "board": new_board}

    def colour(self, player):
        return HUMAN_COLOUR if player == self.session.HUMAN else AI_COLOUR

    # ---- input ----
    def handle_click(self, pos):
        for level, rect in self.buttons.items():
            if rect.collidepoint(pos):
                self.session.set_difficulty(level)
                return
        if self.new_button.collidepoint(pos):
            self.session.reset()
            self.shown_board, self.anim, self.ai_due = self.session.board, None, False
            return
        col = self.column_at(pos[0])
        if col is None or self.anim or self.ai_due or pos[1] < BOARD_Y - CELL:
            return
        if self.session.human_move(col):
            self.start_fall(col, self.session.HUMAN, self.session.board)

    # ---- update / draw ----
    def update(self):
        if self.anim:
            a = self.anim
            a["vy"] += 2.4
            a["y"] += a["vy"]
            if a["y"] >= a["target_y"]:
                self.shown_board, self.anim = a["board"], None
                if a["player"] == self.session.HUMAN and not self.session.over:
                    self.ai_due = True
        elif self.ai_due:
            self.draw()  # make sure "AI is thinking" is on screen before the search blocks
            pygame.display.flip()
            move = self.session.ai_move()
            self.ai_due = False
            if move:
                self.start_fall(move.column, self.session.AI, self.session.board)

    def status_text(self):
        result = self.session.result
        if result == "human":
            return "You win!", HUMAN_COLOUR
        if result == "ai":
            return "The AI wins", AI_COLOUR
        if result == "draw":
            return "It's a draw", TEXT
        if self.ai_due:
            return "AI is thinking...", AI_COLOUR
        return "Your turn: click a column", TEXT

    def draw(self):
        s = self.screen
        s.fill(BG)
        text, colour = self.status_text()
        s.blit(self.title_font.render(text, True, colour), (BOARD_X, 26))
        ghost_col = self.column_at(self.mouse_x)
        if ghost_col is not None and not self.anim and not self.ai_due and not self.session.over:
            cx = BOARD_X + ghost_col * CELL + CELL // 2
            pygame.draw.circle(s, HUMAN_COLOUR, (cx, BOARD_Y - CELL // 2), CELL // 2 - 8)
        if self.anim:
            a = self.anim
            cx = BOARD_X + a["col"] * CELL + CELL // 2
            pygame.draw.circle(s, self.colour(a["player"]), (cx, int(a["y"]) + CELL // 2), CELL // 2 - 8)
        pygame.draw.rect(s, BOARD_BLUE, (BOARD_X, BOARD_Y, COLS * CELL, ROWS * CELL), border_radius=18)
        line = winning_line(self.shown_board) if not self.anim else None
        for row in range(ROWS):
            for col in range(COLS):
                cx, cy = BOARD_X + col * CELL + CELL // 2, BOARD_Y + row * CELL + CELL // 2
                player = self.shown_board[row][col]
                pygame.draw.circle(s, BG if player == EMPTY else self.colour(player), (cx, cy), CELL // 2 - 8)
                if line and (row, col) in line:
                    pygame.draw.circle(s, TEXT, (cx, cy), CELL // 2 - 8, 5)
        self.draw_panel()

    def draw_panel(self):
        s = self.screen
        pygame.draw.rect(s, PANEL, (PANEL_X - 12, 24, 274, HEIGHT - 48), border_radius=14)
        s.blit(self.title_font.render("Connect Four", True, TEXT), (PANEL_X, 44))
        for i, (colour, name) in enumerate(((HUMAN_COLOUR, "You"), (AI_COLOUR, "AI"))):
            pygame.draw.circle(s, colour, (PANEL_X + 14 + i * 100, 112), 12)
            s.blit(self.small.render(name, True, TEXT), (PANEL_X + 34 + i * 100, 104))
        s.blit(self.font.render("AI difficulty", True, MUTED), (PANEL_X, 168))
        for level, rect in self.buttons.items():
            selected = level == self.session.difficulty
            pygame.draw.rect(s, ACCENT if selected else BG, rect, border_radius=10)
            label = f"{level.capitalize()}  ({DIFFICULTY_DEPTH[level]} moves ahead)"
            s.blit(self.small.render(label, True, BG if selected else TEXT), (rect.x + 14, rect.y + 11))
        pygame.draw.rect(s, BOARD_BLUE, self.new_button, border_radius=10)
        s.blit(self.font.render("New game", True, TEXT), (self.new_button.x + 80, self.new_button.y + 12))
        s.blit(self.font.render("How the AI thought", True, MUTED), (PANEL_X, 460))
        move = self.session.last_ai_move
        rows = ["No AI move yet"] if not move else [
            f"Chose column {move.column + 1}",
            f"Thinking time: {move.milliseconds:.0f} ms",
            f"Positions checked: {move.states:,}",
            f"Looked {move.depth} moves ahead",
            f"Position score: {move.score:+.0f}",
        ]
        for i, line_text in enumerate(rows):
            s.blit(self.small.render(line_text, True, TEXT), (PANEL_X, 496 + i * 30))

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEMOTION:
                    self.mouse_x = event.pos[0]
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_click(event.pos)
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()


def main():
    App().run()


if __name__ == "__main__":
    main()
